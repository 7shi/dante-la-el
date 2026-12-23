"""
Build build/lexicon.tsv, the numbered senses of every content (lemma, pos).

- draft: asks a model for the lemmas that are not in the output file yet, with
  the verses they stand in, the facing English of the Temple Classics, the
  analysis of the word in dante-corpus, Serravalle's commentary, his Latin verse
  and the printed notes (rare lemmas), and a warning where the English follows another Italian reading (variants.tsv).
  `--words` limits it to the words of a table, as trial/words.tsv
- show: prints the prompt of the first batch, and the number of batches and their
  size on the standard error
- list: prints the lemmas left with their verses in a compact form, to be glossed
  without the API, by hand or by a model that reads the repository
- import: takes such glosses into the draft, through the same checks
- build: writes build/lexicon.tsv from the drafts of the open models that are
  settled (evidence/settled-words.tsv), evidence/false-friends.tsv, and
  corrections/lexicon.tsv; `list` and `import` belong to the first draft, which
  is not read here
"""

import argparse
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

from dante_corpus.glossary import LEXICON_COLUMNS, flag_issues
from pydantic import BaseModel, Field

import llm
from sources import (BUILD, CANTICLES, EVIDENCE, GLOSSARY, analysis, attested, cite, page,
                     parse_cite, read_tsv, warnings, write_tsv)
from witnesses import comments_on, cut, printed_notes

DRAFT = EVIDENCE / "lexicon-draft.jsonl"
CORRECTIONS = GLOSSARY / "corrections" / "lexicon.tsv"

VERB_CLASSES = {
    "being": "existing, seeming, lasting, belonging, happening",
    "modal": "ability, will, need, being wont, daring",
    "aspect": "beginning, going on, ceasing, helping or letting something be done",
    "speech": "saying, asking, calling, praying, naming, writing",
    "sound": "sounding, singing, crying out without words",
    "perception": "seeing, hearing, feeling with the senses, looking, showing",
    "cognition": "thinking, knowing, learning, judging, remembering",
    "emotion": "loving, fearing, grieving, rejoicing, desiring",
    "motion": "going, coming, rising, falling, turning (oneself or a thing)",
    "guidance": "leading, sending, following, accompanying",
    "position": "standing, sitting, lying, staying, placing",
    "contact": "touching, holding, binding, covering, striking without combat",
    "possession": "having, giving, taking, losing, buying",
    "creation": "making, begetting, building, composing",
    "change": "becoming, growing, breaking, opening, closing, mixing",
    "conflict": "fighting, harming, killing, resisting, conquering",
    "body": "eating, sleeping, breathing, weeping, dying, being born",
    "light": "shining, burning, darkening, reflecting",
    "social": "ruling, serving, helping, honouring, sinning, punishing, religious acts",
}
# Words of a reading of the poem rather than of a dictionary
COMMENTARY_RE = re.compile(r"allegor|symboli[sz]|politically|represents|stands for|figure of|Papal See", re.I)
MAX_GLOSS = 110
MAX_SENSES = 6


class Sense(BaseModel):
    gloss_en: str = Field(description="concise English dictionary gloss, no final period")
    flags: list[str] = Field(description="flags that apply to this sense, or an empty list")


class Entry(BaseModel):
    n: int = Field(description="the number of the entry")
    senses: list[Sense] = Field(description="the senses, the most frequent in the poem first")


class Answer(BaseModel):
    items: list[Entry]


SYSTEM = """You are a lexicographer of fourteenth-century Tuscan compiling a small Italian-English glossary of Dante's Comedy. You are given numbered entries (lemma, part of speech) with places where they occur, and the passages: the Italian of the edition the glossary belongs to, the printed literal English facing it (Temple Classics), the grammatical analysis of the words to be glossed (features, and relations in the terms of Universal Dependencies), and, where helpful, the medieval Latin version by Serravalle, his Latin commentary of 1416 (Comment; “idest” and “scilicet” introduce what a word means), and printed notes (Note).

Rules for `gloss_en`:
- Gloss the Italian lemma, in the sense or senses it has in the poem, not in modern Italian. Ground every sense in the passages. The facing English is literal but may be free or archaic: write plain modern English.
- A lexical gloss, one line, lower case except for names: a word, or two or three near-synonyms separated by commas; a short definition only if no English word will do; a short qualifier in parentheses where needed. Verbs begin with "to". No final period, no Italian words, no citations, no markup.
- Give what the word means, never what it stands for: no moral, political, or allegorical interpretation, no commentary on the passage. A figurative sense is given only if the word itself has it, as "(figurative)".
- One sense by default. Number separate senses only if they are clearly distinct and both occur in the poem ("ground, earth" / "city"); never split near-synonyms, literary shades, or uses that differ only in English translation. An entry that occurs once has exactly one sense. Common words rarely need more than four.
- Gloss the entry in its part of speech, even if the word would be classed differently in another dictionary. A noun that is a proper name is glossed by what it names. A word in Latin or Provençal is glossed as a word of that language.
- The English, Serravalle and the notes decide what the word means in a verse, before your own knowledge of modern Italian. Take from them the meaning of the word only, not their allegories. A Comment may be about another word of the passage. Where they differ, choose what fits the Italian given here.
- Before you answer, go through all the places of the entry: every one of them must be covered by one of the senses, also those in a fixed phrase.
- WARNING lines mark a verse where the printed English follows another Italian reading. Then disregard the English for that word and gloss the word of the Italian given here.

Rules for `flags`, for each sense, only from this list, only where clearly true:
- archaic: the word, or this sense of it, is obsolete in modern Italian (not a mere old spelling or ending)
- latinism: taken over from Latin as a learned word, or used in its Latin sense
- poetic: belongs to the literary or poetic language
- gallicism: taken from French or Provençal
- false_friend:<modern sense>: a modern reader of Italian would take the word in another, wrong sense, which is given in one to three English words without a comma, as false_friend:boredom for noia "pain, torment". Not for words whose modern sense also fits, and not for English look-alikes.
- realm_term: a structural term of Dante's Hell, Purgatory, or Paradise (bolgia, girone, cornice), not any word for a place
- verb:<class>: on every sense of every verb exactly one, on nothing else. The classes: """ + \
    "; ".join(f"{name} ({what})" for name, what in VERB_CLASSES.items()) + "."


def sample(places: list, size: int) -> list:
    """Up to `size` places, spread evenly over the three canticles, and in each
    over its cantos."""
    if len(places) <= size:
        return places
    groups = [g for c in CANTICLES.values() if (g := [p for p in places if p[0] == c])]
    shares = [0] * len(groups)
    while sum(shares) < size:
        for i, group in enumerate(groups):
            if shares[i] < len(group) and sum(shares) < size:
                shares[i] += 1
    return [group[i * len(group) // share] for group, share in zip(groups, shares)
            for i in range(share)]


def load():
    return {(e["lemma"], e["pos"]): e | {"list": [parse_cite(p) for p in e["places"].split(", ")]}
            for e in read_tsv(EVIDENCE / "lexicon.tsv")}


def evidence_size(count: int) -> int:
    return min(count, 20)


def make_prompt(entries):
    def prompt(keys, notes):
        passages: dict[tuple, dict] = {}
        rows = []
        for n, key in enumerate(keys, 1):
            entry = entries[key]
            chosen = sample(entry["list"], evidence_size(len(entry["list"])))
            for canticle, canto, line in chosen:
                p = page(canticle, canto)
                first = min(line - (line - 1) % 3, len(p.lines) - 3)
                passage = passages.setdefault((canticle, canto, first), {"analysis": {}, "latin": {}, "comments": {}})
                for found in analysis((canticle, canto, line), key):
                    passage["analysis"][(line, found)] = None
                word = found.split(":")[0]
                rare = len(entry["list"]) <= 4
                for comment in comments_on(canticle, canto, line, 2 if rare else 1, word)[:3 if rare else 1]:
                    passage["comments"][f"Comment: {cut(comment, 450 if rare else 250)}"] = None
                if rare:
                    about = re.compile(rf"\b({re.escape(word)}|{re.escape(key[0])})\b", re.I)
                    for note in printed_notes((canticle, canto, line), lambda note: len(note) < 300 or about.search(note)):
                        passage["comments"][f"Note: {note}"] = None
                if len(entry["list"]) <= 4:
                    passage["latin"][line] = p.latin[line]
            row = (f"{n}. {key[0]} ({key[1]}): {entry['count']} time(s), as {entry['forms'][:80]}: "
                   + ", ".join(map(cite, chosen)))
            if notes.get(key):
                row += f"\n   Your last answer was rejected: {'; '.join(notes[key])}"
            rows.append(row)
        order = list(CANTICLES.values())
        blocks = []
        for (canticle, canto, first), extra in sorted(
                passages.items(), key=lambda i: (order.index(i[0][0]), *i[0][1:])):
            p = page(canticle, canto)
            last = len(p.lines) if first + 3 >= len(p.lines) else first + 2
            block = [f"[{cite((canticle, canto, first))}-{last}]"]
            block += [f"{no}: {p.lines[no]}" for no in range(first, last + 1)]
            english = p.english[first]
            block.append(f"English: {english if len(english) < 900 else english[:900] + ' …'}")
            block += [f"Analysis {no}: {found}" for no, found in sorted(extra["analysis"])]
            block += [f"Latin {no}: {text}" for no, text in sorted(extra["latin"].items())]
            block += extra["comments"]
            block += [f"WARNING, verse {no}: {w}" for no in range(first, last + 1)
                      for w in warnings().get((canticle, canto, no), [])]
            blocks.append("\n".join(block))
        return [SYSTEM, "Passages:\n\n" + "\n\n".join(blocks), "Entries:\n\n" + "\n".join(rows)
                + f"\n\nGive the senses of all {len(keys)} entries."]
    return prompt


def make_problems(entries):
    def problems(key, answer) -> list[str]:
        senses, found = answer["senses"], []
        if not senses:
            return ["no senses"]
        limit = 1 if len(entries[key]["list"]) == 1 and entries[key]["count"] == "1" else MAX_SENSES
        if len(senses) > limit:
            found.append(f"{len(senses)} senses, at most {limit} allowed")
        glosses = [s["gloss_en"] for s in senses]
        if len(set(glosses)) < len(glosses):
            found.append("the same gloss twice")
        for sense in senses:
            gloss, flags = sense["gloss_en"], sense["flags"]
            if not gloss or gloss != gloss.strip() or re.search(r"[\t\n*_]", gloss) or gloss.endswith("."):
                found.append(f"malformed gloss {gloss!r}")
            if len(gloss) > MAX_GLOSS:
                found.append(f"gloss longer than {MAX_GLOSS} characters: {gloss!r}")
            if COMMENTARY_RE.search(gloss):
                found.append(f"interpretation in the gloss: {gloss!r}")
            found += flag_issues(key[1], flags)
            if any("," in f for f in flags):
                found.append("comma in a flag")
            classes = [f.partition(":")[2] for f in flags if f.startswith("verb:")]
            if key[1] == "verb" and (len(classes) != 1 or classes[0] not in VERB_CLASSES):
                found.append(f"needs exactly one verb:<class> of the list, has {classes}")
        return found
    return problems


def batches(entries, left: list[tuple], only: str | None = None, sizes=(12, 30)) -> list[list[tuple]]:
    """The rare lemmas (under 5 times) in the order of the poem, so that a batch
    shares its passages; the frequent ones in smaller batches. sizes: the
    lemmas in a batch of frequent and of rare ones."""
    rare = [k for k in left if int(entries[k]["count"]) < 5]
    frequent = [k for k in left if int(entries[k]["count"]) >= 5]
    if only:
        rare, frequent = (rare, []) if only == "rare" else ([], frequent)
    return [keys[i:i + size] for keys, size in zip((frequent, rare), sizes)
            for i in range(0, len(keys), size)]


POS = {"n": "noun", "v": "verb", "a": "adjective", "d": "adverb"}
LETTERS = {"A": "archaic", "L": "latinism", "P": "poetic", "G": "gallicism", "R": "realm_term"}


def list_left(entries, keys) -> None:
    """The verses in the order of the poem, each with the lemmas that first occur
    in it (`lemma.n`) and their other verses."""
    letters = {pos: letter for letter, pos in POS.items()}
    shown = None
    for key in keys:
        entry = entries[key]
        chosen = sample(entry["list"], 4)
        lines = []
        for place in chosen:
            p = page(*place[:2])
            text = f"{cite(place)} {p.lines[place[2]]}"
            if place in warnings():
                text += f" [VARIANT {'; '.join(warnings()[place])}]"
            lines.append(text)
        if lines[0] != shown:
            shown = lines[0]
            print(shown)
        count = f" ×{entry['count']}" if int(entry["count"]) > 1 else ""
        print(f" > {key[0]}.{letters[key[1]]}{count}" + "".join(f" | {line}" for line in lines[1:]))


SENSE_RE = re.compile(r"^(.*?)(?: \{([^}]*)\})?$")


def import_draft(path, model: str, entries) -> None:
    """Rows of `lemma.n<TAB>gloss {A,verb-class,FF:modern sense} / gloss`."""
    problems, done, bad = make_problems(entries), llm.read_draft(DRAFT), 0
    records = []
    for row in path.read_text().splitlines():
        if not row or row.startswith("#"):
            continue
        name, senses = row.split("\t")
        lemma, letter = name.rsplit(".", 1)
        key, answer = (lemma, POS[letter]), {"senses": []}
        for sense in senses.split(" / "):
            gloss, flags = SENSE_RE.match(sense).groups()
            answer["senses"].append({"gloss_en": gloss, "flags": [
                LETTERS.get(f) or (f"false_friend:{f[3:]}" if f.startswith("FF:") else f"verb:{f}")
                for f in (flags.split(",") if flags else [])]})
        if key not in entries:
            found = ["not in the corpus"]
        else:
            found = ["already drafted"] if key in done else problems(key, answer)
        if found:
            bad += 1
            print(f"{name}: {'; '.join(found)}", file=sys.stderr)
        else:
            done[key] = answer
            records.append(json.dumps({"key": list(key), "model": model, **answer}, ensure_ascii=False))
    with DRAFT.open("a") as out:
        out.writelines(record + "\n" for record in records)
    print(f"{len(records)} taken, {bad} refused, {len(set(entries) - set(done))} left")


# Names that a draft may write in lower case
NAMES_RE = re.compile(r"\b(abel|aquarius|athamas|byzantine|cain|christians?|daedalus|english|florentines?|french|"
                      r"gallic|germans?|greeks?|hebrews?|hell|indus|italians?|jews?|latin|lombards?|malebolge|moses|"
                      r"paradise|persians?|purgatory|romans?|saint(?= thomas)|sardinians?|sicilians?|siena|sienese|"
                      r"syrinx|thebans?|thebes|thomas|trojans?|tuscans?|ursa)\b")
FLAG_ORDER = ["archaic", "latinism", "poetic", "gallicism", "realm_term", "false_friend", "verb"]


def build() -> None:
    """The settled drafts with the corrections: every row of a corrected (lemma, pos)
    replaces all the senses of the draft. A `false_friend` of the draft itself is
    dropped: evidence/false-friends.tsv has those that were judged right."""
    friends = {(row["lemma"], row["pos"], int(row["sense_id"])): row["false_friend"]
               for row in read_tsv(EVIDENCE / "false-friends.tsv")}
    senses = {}
    for key, record in llm.settled_drafts("words", "lexicon").items():
        if key not in attested().lemmas:
            continue
        senses[key] = []
        for number, sense in enumerate(record["senses"], 1):
            flags = [f for f in sense["flags"] if not f.startswith("false_friend:")]
            if value := friends.get((*key, number)):
                flags.append(f"false_friend:{value}")
            senses[key].append((sense["gloss_en"], flags))
    corrected = defaultdict(list)
    if CORRECTIONS.exists():
        for row in read_tsv(CORRECTIONS):
            corrected[(row["lemma"], row["pos"])].append(
                (row["gloss_en"], row["flags"].split(",") if row["flags"] else []))
    if unknown := set(corrected) - attested().lemmas:
        sys.exit(f"{CORRECTIONS}: not in the corpus: {sorted(unknown)}")
    senses |= corrected
    rows = []
    for (lemma, pos), items in sorted(senses.items()):
        for number, (gloss, flags) in enumerate(items, 1):
            flags = sorted(set(flags), key=lambda f: (FLAG_ORDER.index(f.partition(":")[0]), f))
            gloss = NAMES_RE.sub(lambda m: m[0].capitalize(), gloss.replace("’", "'"))
            rows.append((lemma, pos, number, gloss, ",".join(flags)))
    write_tsv(BUILD / "lexicon.tsv", LEXICON_COLUMNS, rows)
    # a gloss that names its form was written for a word that the lemma does not fit
    evidence = load()
    write_tsv(EVIDENCE / "lemma_doubts.tsv", ("lemma", "pos", "gloss_en", "places", "forms"),
              [(lemma, pos, gloss, evidence[(lemma, pos)]["places"], evidence[(lemma, pos)]["forms"])
               for lemma, pos, _, gloss, _ in rows if re.search(r"\bforms? (“|of “)", gloss)])
    print(f"{len(rows)} senses of {len(senses)} lemmas; {len(corrected)} corrected; "
          f"{len(attested().lemmas - set(senses))} left")


def main():
    parser = argparse.ArgumentParser(description=__doc__.strip().splitlines()[0])
    modes = parser.add_subparsers(dest="mode", required=True)
    drafting = modes.add_parser("draft")
    llm.add_arguments(drafting)
    showing = modes.add_parser("show")
    for mode in (drafting, showing):
        llm.add_selection(mode, mode is drafting)
        mode.add_argument("--only", choices=["frequent", "rare"],
                          help="only the lemmas that occur 5 times or more, or only the others")
        mode.add_argument("--sizes", type=int, nargs=2, default=(12, 30), metavar=("FREQUENT", "RARE"),
                          help="lemmas in a batch (default: 12 30)")
    listing = modes.add_parser("list")
    listing.add_argument("--only", choices=["frequent", "rare"])
    listing.add_argument("-n", "--limit", type=int, help="at most this many lemmas")
    importing = modes.add_parser("import")
    importing.add_argument("file", type=Path)
    importing.add_argument("-m", "--model", required=True, help="who wrote the glosses")
    modes.add_parser("build")
    args = parser.parse_args()
    if args.mode == "build":
        return build()
    entries = load()
    if args.mode == "import":
        return import_draft(args.file, args.model, entries)
    if args.mode == "list":
        done = llm.read_draft(DRAFT)
        todo = batches(entries, [key for key in entries if key not in done], args.only)
        return list_left(entries, [key for batch in todo for key in batch][: args.limit])
    done = llm.read_draft(args.output) if args.output else {}
    left = [key for key in llm.selected(entries, args.words, ("lemma", "pos")) if key not in done]
    todo = batches(entries, left, args.only, args.sizes)
    prompt = make_prompt(entries)
    if args.mode == "show":
        return llm.show(todo, prompt)
    with llm.total_usage(args.model):
        left = llm.draft(todo, prompt, Answer, make_problems(entries), args.output, args)
    if left:
        sys.exit("some lemmas are left; run draft again")



if __name__ == "__main__":
    main()
