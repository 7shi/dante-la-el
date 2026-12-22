"""
Build build/entities.tsv, the English and Japanese names and a one-line gloss of
every (canonical, category) entity.

- join: writes evidence/entity_names.tsv: for every entity the names of the
  proper-name tables (texts/en-*/PROPER_NAMES.tsv with their Japanese in
  translations/ja/en-*/) that stand at its verses and resemble it, without a
  model. `settled` when one pair is left
- draft: asks a model for the entities that are not in
  evidence/entities-draft.jsonl yet, with the names joined, the verses, the
  facing English, and the notes of the Temple Classics
- show: prints the prompt of the first batch
- list: prints the entities left, numbered by their row in evidence/entities.tsv,
  with their names in the tables and their verses, to be written by hand
- import: takes rows `number<TAB>en<TAB>ja<TAB>gloss[<TAB>departure]` into the
  draft after the same checks
- build: writes build/entities.tsv from the draft and corrections/entities.tsv,
  and entity_evidence.tsv, which sets every name against the tables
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
                     page, parse_cite, read_tsv, write_tsv)
from build_lexicon import COMMENTARY_RE, sample
from compare_editions import plain  # noqa: E402  (editions/scripts)

DRAFT = EVIDENCE / "entities-draft.jsonl"
NAMES = EVIDENCE / "entity_names.tsv"
CORRECTIONS = GLOSSARY / "corrections" / "entities.tsv"
MAX_GLOSS = 160
RESEMBLANCE = 0.6
GENERIC = {"san", "santa", "monte", "della", "degli", "delle", "angelo", "maestro", "papa",
           "imperatore", "conte", "guido", "saint", "the", "and"}


def name_table() -> dict[tuple[str, int, int], list[tuple[str, str]]]:
    """(English, Japanese) names by (canticle, canto, first line of the tercet)."""
    table = defaultdict(list)
    for canticle, temple in TEMPLE.items():
        rows = [[row.split("\t") for row in (base / temple / "PROPER_NAMES.tsv").read_text().splitlines()]
                for base in (ROOT / "texts", ROOT / "translations" / "ja")]
        # a third column of the Japanese table gives a second form
        for (english, places), (same, *japanese) in zip(*rows, strict=True):
            if english != same:
                sys.exit(f"{temple}: {english} is {same} in the Japanese table")
            for place in places.split(","):
                canto, line = map(int, place.split(":"))
                table[(canticle, canto, line)] += [(english, form) for form in japanese]
    return table


def words(text: str) -> set[str]:
    return {w for w in re.findall(r"[a-z]+", plain(text).replace("æ", "ae").replace("œ", "oe"))
            if len(w) > 2 and w not in GENERIC}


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
            for pair in set(table[(canticle, canto, first)]):
                if resembles(pair[0], entity["names"]) >= RESEMBLANCE:
                    votes[pair] += 1
        japanese = {ja for _, ja in votes}
        status = "none" if not votes else "settled" if len(japanese) == 1 else "several"
        counts[status] += 1
        rows.append((*key, status, " | ".join(f"{en} = {ja} ({n})" for (en, ja), n in sorted(votes.items(), key=lambda v: (-v[1], v[0])))))
    write_tsv(NAMES, ("canonical", "category", "status", "names"), rows)
    print(dict(counts))


class Entity(BaseModel):
    n: int = Field(description="the number of the entry")
    en: str = Field(description="standard English name")
    ja: str = Field(description="Japanese name")
    gloss: str = Field(description="one-line identifying description in English, no final period")
    departure: str = Field(description="why the Japanese does not contain a name of the table, or empty")


class Answer(BaseModel):
    items: list[Entity]


SYSTEM = """You compile a glossary of the persons, places, groups, gods, creatures, heavenly bodies, and works named in Dante's Comedy. You are given numbered entries: a canonical Italian name with its category, the expressions of the poem that refer to it, and the names that the printed English translation (Temple Classics) and its Japanese translation use there (TABLE). Then the passages: the Italian, the facing English, and the printed notes.

For each entry give:
- `en`: the standard English name of exactly this entity, enough to identify it as the canonical name does ("Charles I of Anjou", not "Charles"; "Sextus Pompey"). Keep the English name of the TABLE as the base where there is one, but in its usual modern spelling (Aeneid, not Æneid). For a group, the usual plural ("the Florentines" is given as "Florentines"). For an entry with a descriptive canonical name, the plain English equivalent ("Gate of Purgatory"). If the canonical name has a disambiguator in parentheses, keep one.
- `ja`: the Japanese name, in the same scope. It must contain the Japanese name of the TABLE unchanged where the TABLE names this entity, extended where the canonical name says more. Without a TABLE name, follow the same conventions: Greek and Latin names in their classical form, without ー unless it is conventional (アキレウス, アンキセス, but カトー, ブルートゥス); medieval Italian names by Italian pronunciation, with ー on the stressed open syllable (コッラード, ウゴリーノ, ヤーコポ, グイド); others by the language of their country (シャルル, アンリ); popes and Latin authors in Latin form (ボニファティウス8世, ニコラウス3世); biblical names as customary in Japanese (モーセ, アブラハム). Arabic numerals in regnal names (フィリップ4世), never kanji or Roman numerals. ・ between the parts of a name. Rivers end in 川, families in 家, peoples in 人. A saint is 聖 + name. A work title without 『』 or 「」.
- `gloss`: one line in English that says who, where, or what it is, in historical, geographical, mythological, biblical, or astronomical terms, with the dates of historical persons where they are certain ("king of France 1285–1314, son of Philip III"). For a character or place of the otherworld, say what it is in the poem's fiction ("ferryman of the Acheron, who carries the damned"). Neutral and objective: never what the entity stands for, no moral, political, or allegorical interpretation, even if the notes give one. No final period, no citations of verses, at most 25 words. Do not merely repeat the name. Heavenly bodies as in Ptolemaic astronomy.
- `departure`: empty, unless the Japanese name does not contain one of the TABLE; then the reason in a few words (for example that the TABLE names another entity standing in the same verse).

Beware of homonyms: the category and the verses decide who is meant. If the printed notes contradict what is established, follow what is established. If an identification is uncertain, say "probably"."""


def names_of(row: dict) -> list[tuple[str, str]]:
    return [tuple(re.sub(r" \(\d+\)$", "", n).split(" = ")) for n in row["names"].split(" | ") if n]


def make_prompt(entities, names):
    nearby = name_table()

    def prompt(keys, notes):
        passages, rows, printed = {}, [], {}
        for n, key in enumerate(keys, 1):
            entity = entities[key]
            chosen = sample(entity["list"], 5)
            pairs = names_of(names[key])
            table = "; ".join(f"{en} = {ja}" for en, ja in pairs)
            if not pairs:  # Libra for Bilancia: too unlike to be joined without reading
                pairs = dict.fromkeys(pair for c, k, line in chosen
                                      for pair in nearby[(c, k, line - (line - 1) % 3)])
                table = "none; names in the same verses, to be used if one is this entity: " \
                    + ("; ".join(f"{en} = {ja}" for en, ja in pairs) or "none")
            row = (f"{n}. {key[0]} ({key[1]})\n   in the poem: {entity['surfaces'][:200]}\n"
                   f"   at: {', '.join(map(cite, chosen))}\n   TABLE: {table}")
            if notes.get(key):
                row += f"\n   Your last answer was rejected: {'; '.join(notes[key])}"
            rows.append(row)
            for canticle, canto, line in chosen:
                p = page(canticle, canto)
                first = min(line - (line - 1) % 3, len(p.lines) - 3)
                passages[(canticle, canto, first)] = None
                for note in p.notes_on(line):
                    # the notes a name stands in, and in any case the first
                    if entity["names"] & words(note) or len(p.notes_on(line)) == 1:
                        printed[(canticle, canto, note)] = None
        order = list(CANTICLES.values())
        blocks = []
        for canticle, canto, first in sorted(passages, key=lambda k: (order.index(k[0]), *k[1:])):
            p = page(canticle, canto)
            last = len(p.lines) if first + 3 >= len(p.lines) else first + 2
            blocks.append(f"[{cite((canticle, canto, first))}-{last}]\n"
                          + "\n".join(p.lines[no] for no in range(first, last + 1))
                          + f"\nEnglish: {p.english[first][:900]}")
        remarks = [f"[{cite((canticle, canto, 0)).split(':')[0]}] {note[:900]}"
                   for canticle, canto, note in printed]
        return [SYSTEM, "Passages:\n\n" + "\n\n".join(blocks),
                "Printed notes:\n\n" + ("\n\n".join(remarks) or "none"),
                "Entries:\n\n" + "\n".join(rows) + f"\n\nGive all {len(keys)} entries."]
    return prompt


JAPANESE_RE = re.compile(r"[ぁ-んァ-ヶ一-龥]")


def make_problems(names):
    def problems(key, answer) -> list[str]:
        found = []
        for column in ("en", "ja", "gloss"):
            value = answer[column]
            if not value or value != value.strip() or re.search(r"[\t\n*_]", value) or value.endswith((".", "。")):
                found.append(f"malformed {column}: {value!r}")
        if not JAPANESE_RE.search(answer["ja"]) or re.search(r"[『』「」=＝]|[ⅠⅡⅢⅣⅤIVX]+世|[一二三四五六七八九十]世", answer["ja"]):
            found.append(f"ja against the conventions: {answer['ja']!r}")
        if len(answer["gloss"]) > MAX_GLOSS:
            found.append(f"gloss longer than {MAX_GLOSS} characters")
        if COMMENTARY_RE.search(answer["gloss"]):
            found.append(f"interpretation in the gloss: {answer['gloss']!r}")
        table = names_of(names[key])
        if table and not answer["departure"] and not any(ja in answer["ja"] for _, ja in table):
            found.append(f"ja {answer['ja']!r} does not contain a name of the TABLE, and no departure is given")
        return found
    return problems


def list_left(entities, names, left) -> None:
    nearby = name_table()
    for n, (key, entity) in enumerate(entities.items(), 1):
        if key not in left:
            continue
        chosen, pairs = sample(entity["list"], 2), names_of(names[key])
        table = "; ".join(f"{en}={ja}" for en, ja in pairs) or "? " + "; ".join(dict.fromkeys(
            f"{en}={ja}" for c, k, line in chosen for en, ja in nearby[(c, k, line - (line - 1) % 3)]))
        print(f"{n} {key[0]} ({key[1]}) ×{entity['count']} [{entity['surfaces'][:90]}] {{{table}}}")
        for place in chosen:
            print(f"   {cite(place)} {page(*place[:2]).lines[place[2]]}")


def import_draft(path, model: str, entities, names) -> None:
    keys, done = list(entities), llm.read_draft(DRAFT)
    problems, records, bad = make_problems(names), [], 0
    for row in path.read_text().splitlines():
        if not row or row.startswith("#"):
            continue
        number, en, ja, gloss, *departure = row.split("\t")
        key = keys[int(number) - 1]
        answer = {"en": en, "ja": ja, "gloss": gloss, "departure": departure[0] if departure else ""}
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
    """The draft with the corrections, in which an empty cell keeps the draft's
    and "-" clears its departure."""
    entries = {key: {c: record[c] for c in ("en", "ja", "gloss")} | {"departure": record["departure"]}
               for key, record in llm.read_draft(DRAFT).items() if key in attested().entities}
    corrected = {}
    if CORRECTIONS.exists():
        for row in read_tsv(CORRECTIONS):
            key = (row["canonical"], row["category"])
            if key not in attested().entities:
                sys.exit(f"{CORRECTIONS}: not in the corpus: {key}")
            corrected[key] = row
            entries.setdefault(key, dict.fromkeys(("en", "ja", "gloss", "departure"), ""))
            entries[key] |= {c: row[c] for c in ("en", "ja", "gloss") if row[c]}
            if row["departure"]:
                entries[key]["departure"] = row["departure"].strip("-")
    for entry in entries.values():
        gloss = re.sub(r'"([^"]*)"', r"“\1”", entry["gloss"]).replace("’", "'")
        entry["gloss"] = gloss[0].upper() + gloss[1:]
        entry["en"] = entry["en"].replace("’", "'")
    write_tsv(BUILD / "entities.tsv", ENTITY_COLUMNS,
              [(*key, e["en"], e["ja"], e["gloss"]) for key, e in sorted(entries.items())])
    names = {(r["canonical"], r["category"]): r for r in read_tsv(NAMES)}
    evidence, kinds = [], Counter()
    for key, entity in load().items():
        if key not in entries:
            continue
        e, table = entries[key], names_of(names[key])
        used = [ja for _, ja in table if ja in e["ja"]]
        source = ("table" if e["ja"] in used else "table, extended") if used else \
            "other than the table" if table else "no table name"
        kinds[source] += 1
        others = [f"{en} = {ja}" for en, ja in table if ja not in e["ja"]]
        evidence.append((*key, e["en"], e["ja"], source, " | ".join(others), e["departure"],
                         "yes" if key in corrected else "", entity["places"], entity["surfaces"]))
    write_tsv(GLOSSARY / "entity_evidence.tsv",
              ("canonical", "category", "en", "ja", "source", "alternatives", "departure",
               "corrected", "places", "surfaces"), evidence)
    print(f"{len(entries)} entities, {len(corrected)} corrected; "
          f"{len(attested().entities - set(entries))} left; {dict(kinds)}")


def main():
    parser = argparse.ArgumentParser(description=__doc__.strip().splitlines()[0])
    modes = parser.add_subparsers(dest="mode", required=True)
    modes.add_parser("join")
    llm.add_arguments(modes.add_parser("draft"))
    modes.add_parser("show")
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
    done = llm.read_draft(DRAFT)
    left = [key for key in entities if key not in done]
    if args.mode == "list":
        return list_left(entities, names, set(left))
    if args.mode == "import":
        return import_draft(args.file, args.model, entities, names)
    todo = [left[i:i + 15] for i in range(0, len(left), 15)]
    prompt = make_prompt(entities, names)
    if args.mode == "show":
        print("\n\n".join(prompt(todo[0], {})) if todo else "nothing left")
        return
    if llm.draft(todo, prompt, Answer, make_problems(names), DRAFT, args):
        sys.exit("some entities are left; run draft again")


if __name__ == "__main__":
    main()
