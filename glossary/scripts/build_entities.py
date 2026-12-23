"""
Build build/entities.tsv, the English name and a one-line gloss of every
(canonical, category) entity.

- join: writes evidence/entity_names.tsv: for every entity the names of the
  proper-name tables (texts/en-*/PROPER_NAMES.tsv) that stand at its verses and
  resemble it, without a model. `settled` when one name is left
- draft: asks a model for the entities that are not in the output file yet, with
  the names joined, the verses, the facing English, and the notes of the Temple
  Classics. `--words` limits it to the entities of a table, as trial/entities.tsv
- show: prints the prompt of the first batch, and the number of batches and their
  size on the standard error
- list: prints the entities left, numbered by their row in evidence/entities.tsv,
  with their names in the tables and their verses, to be written by hand
- import: takes rows `number<TAB>en<TAB>gloss` into the draft after the same
  checks
- build: writes build/entities.tsv from the drafts of the open models that are
  settled (evidence/settled-entities.tsv) and corrections/entities.tsv, and
  entity_evidence.tsv, which sets every name against the tables; `list` and
  `import` belong to the first draft, which is not read here
"""

import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from difflib import SequenceMatcher
from pathlib import Path

from dante_corpus.glossary import ENTITY_COLUMNS
from pydantic import BaseModel, Field

import llm
from sources import (BUILD, CANTICLES, EVIDENCE, GLOSSARY, ROOT, TEMPLE, attested, cite,
                     page, parse_cite, read_tsv, warnings, write_tsv)
from witnesses import comments_on, cut, printed_notes
from build_lexicon import COMMENTARY_RE, sample
from compare_editions import plain  # noqa: E402  (editions/scripts)

DRAFT = EVIDENCE / "entities-draft.jsonl"
NAMES = EVIDENCE / "entity_names.tsv"
CORRECTIONS = GLOSSARY / "corrections" / "entities.tsv"
MAX_GLOSS = 160
RESEMBLANCE = 0.6
GENERIC = {"san", "santa", "monte", "della", "degli", "delle", "angelo", "maestro", "papa",
           "imperatore", "conte", "guido", "saint", "the", "and"}


def name_table() -> dict[tuple[str, int, int], list[str]]:
    """English names by (canticle, canto, first line of the tercet)."""
    table = defaultdict(list)
    for canticle, temple in TEMPLE.items():
        for row in (ROOT / "texts" / temple / "PROPER_NAMES.tsv").read_text().splitlines():
            english, places = row.split("\t")
            for place in places.split(","):
                canto, line = map(int, place.split(":"))
                table[(canticle, canto, line)].append(english)
    return table


def words(text: str) -> set[str]:
    return {w for w in re.findall(r"[a-z]+", folded(text))
            if len(w) > 2 and w not in GENERIC}


def folded(name: str) -> str:
    """A name without accents, ligatures, and curly apostrophes, to set Æneid beside Aeneid."""
    return plain(name).replace("æ", "ae").replace("œ", "oe").replace("’", "'")


def resembles(english: str, names: set[str]) -> float:
    return max((SequenceMatcher(None, a, b, autojunk=False).ratio()
                for a in words(english) for b in names), default=0)


def load():
    entities = {}
    for row in read_tsv(EVIDENCE / "entities.tsv"):
        surfaces = [s.rsplit(" [", 1)[0] for s in row["surfaces"].split(" | ") if not s.endswith("[periphrasis]")]
        entities[(row["canonical"], row["category"])] = row | {
            "list": [parse_cite(p) for p in row["places"].split(", ")],
            "names": words(row["canonical"]) | set().union(*map(words, surfaces))}
    return entities


def join() -> None:
    table = name_table()
    rows, counts = [], Counter()
    for key, entity in load().items():
        votes = Counter()
        for canticle, canto, line in entity["list"]:
            first = line - (line - 1) % 3
            for name in set(table[(canticle, canto, first)]):
                if resembles(name, entity["names"]) >= RESEMBLANCE:
                    votes[name] += 1
        status = "none" if not votes else "settled" if len(votes) == 1 else "several"
        counts[status] += 1
        rows.append((*key, status, " | ".join(f"{en} ({n})" for en, n in sorted(votes.items(), key=lambda v: (-v[1], v[0])))))
    write_tsv(NAMES, ("canonical", "category", "status", "names"), rows)
    print(dict(counts))


class Entity(BaseModel):
    n: int = Field(description="the number of the entry")
    en: str = Field(description="standard English name")
    gloss: str = Field(description="one-line identifying description in English, no final period")


class Answer(BaseModel):
    items: list[Entity]


SYSTEM = """You compile a glossary of the persons, places, groups, gods, creatures, heavenly bodies, and works named in Dante's Comedy. You are given numbered entries: a canonical Italian name with its category, the expressions of the poem that refer to it, and the names that the printed English translation (Temple Classics) uses there (TABLE). Then the passages: the Italian, the facing English, the printed notes, and what Serravalle says there in his Latin commentary of 1416 (Comment).

For each entry give:
- `en`: the standard English name of exactly this entity, enough to identify it as the canonical name does ("Charles I of Anjou", not "Charles"; "Sextus Pompey"). Keep the English name of the TABLE as the base where it names this entity, but in its usual modern spelling (Aeneid, not Æneid); the TABLE may also have the name of another entity that stands in the same verses, which is not to be used. For a group, the usual plural ("the Florentines" is given as "Florentines"). For an entry with a descriptive canonical name, the plain English equivalent ("Gate of Purgatory"). If the canonical name has a disambiguator in parentheses, keep one.
- `gloss`: one line in English that says who, where, or what it is, in historical, geographical, mythological, biblical, or astronomical terms, with the dates of historical persons where they are certain ("king of France 1285–1314, son of Philip III"). For a character or place of the otherworld, say what it is in the poem's fiction ("ferryman of the Acheron, who carries the damned"). Neutral and objective: never what the entity stands for, no moral, political, or allegorical interpretation, even if the notes give one. No final period, no citations of verses, at most 25 words. Do not merely repeat the name. Heavenly bodies as in Ptolemaic astronomy.

Beware of homonyms: the category and the verses decide who is meant. The notes and Serravalle tell who is meant in the verse. If they contradict what is established in history, follow what is established. WARNING lines mark a verse where the printed English follows another Italian reading: then the Italian given here decides, also against the TABLE. If an identification is uncertain, say "probably"."""


def names_of(row: dict) -> list[str]:
    return [re.sub(r" \(\d+\)$", "", n) for n in row["names"].split(" | ") if n]


def make_prompt(entities, names):
    nearby = name_table()

    def prompt(keys, notes):
        passages, rows, printed = {}, [], {}
        for n, key in enumerate(keys, 1):
            entity = entities[key]
            chosen = sample(entity["list"], 5)
            table = "; ".join(names_of(names[key]))
            if not table:  # Libra for Bilancia: too unlike to be joined without reading
                others = dict.fromkeys(name for c, k, line in chosen
                                       for name in nearby[(c, k, line - (line - 1) % 3)])
                table = "none; names in the same verses, to be used if one is this entity: " \
                    + ("; ".join(others) or "none")
            row = (f"{n}. {key[0]} ({key[1]})\n   in the poem: {entity['surfaces'][:200]}\n"
                   f"   at: {', '.join(map(cite, chosen))}\n   TABLE: {table}")
            if notes.get(key):
                row += f"\n   Your last answer was rejected: {'; '.join(notes[key])}"
            rows.append(row)
            for canticle, canto, line in chosen:
                p = page(canticle, canto)
                first = min(line - (line - 1) % 3, len(p.lines) - 3)
                passages[(canticle, canto, first)] = None
                # the notes a name stands in, and in any case the only one
                only = len(p.notes_on(line)) == 1
                for note in printed_notes((canticle, canto, line), lambda note: entity["names"] & words(note)
                                          or only and note in p.notes_on(line), 900):
                    printed[(canticle, canto, note)] = None
                for comment in comments_on(canticle, canto, line, 2)[:3]:
                    printed[(canticle, canto, f"Comment on verse {line}: {cut(comment, 500)}")] = None
        order = list(CANTICLES.values())
        blocks = []
        for canticle, canto, first in sorted(passages, key=lambda k: (order.index(k[0]), *k[1:])):
            p = page(canticle, canto)
            last = len(p.lines) if first + 3 >= len(p.lines) else first + 2
            blocks.append(f"[{cite((canticle, canto, first))}-{last}]\n"
                          + "\n".join(p.lines[no] for no in range(first, last + 1))
                          + f"\nEnglish: {p.english[first][:900]}"
                          + "".join(f"\nWARNING, verse {no}: {w}" for no in range(first, last + 1)
                                    for w in warnings().get((canticle, canto, no), [])))
        remarks = [f"[{cite((canticle, canto, 0)).split(':')[0]}] {note}"
                   for canticle, canto, note in printed]
        return [SYSTEM, "Passages:\n\n" + "\n\n".join(blocks),
                "Printed notes and comments:\n\n" + ("\n\n".join(remarks) or "none"),
                "Entries:\n\n" + "\n".join(rows) + f"\n\nGive all {len(keys)} entries."]
    return prompt


def problems(key, answer) -> list[str]:
    found = []
    for column in ("en", "gloss"):
        value = answer[column]
        if not value or value != value.strip() or re.search(r"[\t\n*_]", value) or value.endswith("."):
            found.append(f"malformed {column}: {value!r}")
    if len(answer["gloss"]) > MAX_GLOSS:
        found.append(f"gloss longer than {MAX_GLOSS} characters")
    if COMMENTARY_RE.search(answer["gloss"]):
        found.append(f"interpretation in the gloss: {answer['gloss']!r}")
    return found


def list_left(entities, names, left) -> None:
    nearby = name_table()
    for n, (key, entity) in enumerate(entities.items(), 1):
        if key not in left:
            continue
        chosen = sample(entity["list"], 2)
        table = "; ".join(names_of(names[key])) or "? " + "; ".join(dict.fromkeys(
            name for c, k, line in chosen for name in nearby[(c, k, line - (line - 1) % 3)]))
        print(f"{n} {key[0]} ({key[1]}) ×{entity['count']} [{entity['surfaces'][:90]}] {{{table}}}")
        for place in chosen:
            print(f"   {cite(place)} {page(*place[:2]).lines[place[2]]}"
                  + "".join(f" [VARIANT {w}]" for w in warnings().get(place, [])))


def import_draft(path, model: str, entities, names) -> None:
    keys, done = list(entities), llm.read_draft(DRAFT)
    records, bad = [], 0
    for row in path.read_text().splitlines():
        if not row or row.startswith("#"):
            continue
        number, en, gloss = row.split("\t")
        key = keys[int(number) - 1]
        answer = {"en": en, "gloss": gloss}
        found = ["already drafted"] if key in done else problems(key, answer)
        if found:
            bad += 1
            print(f"{number} {key[0]}: {'; '.join(found)} {names[key]['names']}", file=sys.stderr)
        else:
            done[key] = answer
            records.append(json.dumps({"key": list(key), "model": model, **answer}, ensure_ascii=False))
    with DRAFT.open("a") as out:
        out.writelines(record + "\n" for record in records)
    print(f"{len(records)} taken, {bad} refused, {len(set(entities) - set(done))} left")


def build() -> None:
    """The settled drafts with the corrections, in which an empty cell keeps the draft's."""
    entries = {key: {c: record[c] for c in ("en", "gloss")}
               for key, record in llm.settled_drafts("entities", "entities").items() if key in attested().entities}
    corrected = {}
    if CORRECTIONS.exists():
        for row in read_tsv(CORRECTIONS):
            key = (row["canonical"], row["category"])
            if key not in attested().entities:
                sys.exit(f"{CORRECTIONS}: not in the corpus: {key}")
            corrected[key] = row
            entries.setdefault(key, dict.fromkeys(("en", "gloss"), ""))
            entries[key] |= {c: row[c] for c in ("en", "gloss") if row[c]}
    for entry in entries.values():
        gloss = re.sub(r'"([^"]*)"', r"“\1”", entry["gloss"]).replace("’", "'")
        entry["gloss"] = gloss[0].upper() + gloss[1:]
        en = entry["en"].replace("’", "'")
        entry["en"] = en[0].upper() + en[1:]
    write_tsv(BUILD / "entities.tsv", ENTITY_COLUMNS,
              [(*key, e["en"], e["gloss"]) for key, e in sorted(entries.items())])
    names = {(r["canonical"], r["category"]): r for r in read_tsv(NAMES)}
    evidence, kinds = [], Counter()
    for key, entity in load().items():
        if key not in entries:
            continue
        e, table = entries[key], names_of(names[key])
        used = [name for name in table if folded(name) in folded(e["en"])]
        source = ("table" if folded(e["en"]) in map(folded, used) else "table, extended") if used else \
            "other than the table" if table else "no table name"
        kinds[source] += 1
        others = [name for name in table if name not in used]
        evidence.append((*key, e["en"], source, " | ".join(others),
                         "yes" if key in corrected else "", entity["places"], entity["surfaces"]))
    write_tsv(GLOSSARY / "entity_evidence.tsv",
              ("canonical", "category", "en", "source", "alternatives", "corrected",
               "places", "surfaces"), evidence)
    print(f"{len(entries)} entities, {len(corrected)} corrected; "
          f"{len(attested().entities - set(entries))} left; {dict(kinds)}")


def main():
    parser = argparse.ArgumentParser(description=__doc__.strip().splitlines()[0])
    modes = parser.add_subparsers(dest="mode", required=True)
    modes.add_parser("join")
    drafting = modes.add_parser("draft")
    llm.add_arguments(drafting)
    for mode in (drafting, modes.add_parser("show")):
        llm.add_selection(mode, mode is drafting)
        mode.add_argument("--size", type=int, default=15, help="entities in a batch (default: 15)")
    modes.add_parser("list")
    importer = modes.add_parser("import")
    importer.add_argument("file", type=Path)
    importer.add_argument("-m", "--model", required=True, help="who wrote the rows")
    modes.add_parser("build")
    args = parser.parse_args()
    if args.mode in ("join", "build"):
        return {"join": join, "build": build}[args.mode]()
    entities = load()
    names = {(r["canonical"], r["category"]): r for r in read_tsv(NAMES)}
    if args.mode == "list":
        return list_left(entities, names, set(entities) - set(llm.read_draft(DRAFT)))
    if args.mode == "import":
        return import_draft(args.file, args.model, entities, names)
    done = llm.read_draft(args.output) if args.output else {}
    left = [key for key in llm.selected(entities, args.words, ("canonical", "category")) if key not in done]
    todo = [left[i:i + args.size] for i in range(0, len(left), args.size)]
    prompt = make_prompt(entities, names)
    if args.mode == "show":
        return llm.show(todo, prompt)
    with llm.total_usage(args.model):
        left = llm.draft(todo, prompt, Answer, problems, args.output, args)
    if left:
        sys.exit("some entities are left; run draft again")



if __name__ == "__main__":
    main()
