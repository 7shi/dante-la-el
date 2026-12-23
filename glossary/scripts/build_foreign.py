"""
Build build/foreign.tsv, the English of the passages that are not Italian.

foreign.tsv has the passages: `place` (Inf. 31:67), `tokens` (1-5), and `lang`.
The verbatim text of the tokens is taken from dante-corpus.

- draft: asks a model for the passages that are not in the output file yet, with
  the tercet, the facing English and the notes of the Temple Classics, and
  Serravalle's Latin
- show: prints the prompt of the first batch, and the number of batches and their
  size on the standard error
- build: writes build/foreign.tsv from evidence/foreign-nano.jsonl and
  corrections/foreign.tsv; the gloss of a
  passage without an answer is left empty
"""

import argparse
import re
import sys

from dante_corpus.entity import expected_span_text
from dante_corpus.glossary import FOREIGN_COLUMNS
from pydantic import BaseModel, Field

import llm
from sources import (BUILD, CANTICLES, EVIDENCE, GLOSSARY, attested, cite, page, parse_cite,
                     read_tsv, warnings, write_tsv)
from witnesses import comments_on, cut, printed_notes

DRAFT = EVIDENCE / "foreign-nano.jsonl"
CORRECTIONS = GLOSSARY / "corrections" / "foreign.tsv"
MAX_GLOSS = 160
LANGUAGES = {"la": "Latin", "pro": "Old Occitan (Provençal)", "und": "undetermined", "x-art": "invented"}


class Passage(BaseModel):
    n: int = Field(description="the number of the entry")
    gloss: str = Field(description="English translation of the passage, no final period")


class Answer(BaseModel):
    items: list[Passage]


SYSTEM = """You translate the passages of Dante's Comedy that are not Italian: Latin quotations, the Provençal verses of Arnaut Daniel, and words of no known language. You are given numbered entries, each a run of words within one verse, with the tercet it stands in, the printed English facing it (Temple Classics), the printed notes, and the medieval Latin version by Serravalle with his commentary of 1416 (Comment).

Rules for `gloss`:
- A plain, literal translation into modern English of exactly the words of the entry, not of the rest of the verse. If a sentence runs over several entries, translate the part that stands in this one, so that the parts can be read one after the other.
- If the words quote a known text, such as a psalm or a hymn, name it briefly in parentheses after the translation, only where it is certain.
- If the words belong to no known language, say so in a few words instead of translating them.
- One line, no final period, no quotation marks around the whole, no Italian, no markup. No interpretation of what the words stand for.
- WARNING lines mark a verse where the printed English follows another Italian reading."""


def load() -> dict[tuple, dict]:
    entries = {}
    for row in read_tsv(GLOSSARY / "foreign.tsv"):
        canticle, canto, line = parse_cite(row["place"])
        start, end = map(int, row["tokens"].split("-"))
        text = expected_span_text(page(canticle, canto).lines, line, start, line, end)
        if text is None:
            sys.exit(f"{row['place']}: no tokens {row['tokens']}")
        entries[(row["place"], row["tokens"])] = {
            "place": (canticle, canto, line), "tokens": (start, end), "text": text, "lang": row["lang"]}
    return entries


def make_prompt(entries):
    def prompt(keys, notes):
        passages, printed, rows = {}, {}, []
        for n, key in enumerate(keys, 1):
            entry = entries[key]
            canticle, canto, line = entry["place"]
            p = page(canticle, canto)
            passages[(canticle, canto, min(line - (line - 1) % 3, len(p.lines) - 3))] = None
            printed |= dict.fromkeys((canticle, canto, note) for note in printed_notes(entry["place"], lambda _: True, 900))
            printed |= dict.fromkeys((canticle, canto, f"Comment on verse {line}: {cut(comment, 500)}")
                                     for comment in comments_on(canticle, canto, line, 2)[:3])
            row = f"{n}. {key[0]} ({LANGUAGES[entry['lang']]}): {entry['text']}"
            if notes.get(key):
                row += f"\n   Your last answer was rejected: {'; '.join(notes[key])}"
            rows.append(row)
        blocks = []
        for canticle, canto, first in passages:
            p = page(canticle, canto)
            verses = range(first, (len(p.lines) if first + 3 >= len(p.lines) else first + 2) + 1)
            blocks.append("\n".join(
                [f"[{cite((canticle, canto, first))}-{verses[-1]}]", *(f"{no}: {p.lines[no]}" for no in verses),
                 f"English: {p.english[first][:900]}", *(f"Latin {no}: {p.latin[no]}" for no in verses),
                 *(f"WARNING, verse {no}: {w}" for no in verses for w in warnings().get((canticle, canto, no), []))]))
        remarks = [f"[{cite((canticle, canto, 0)).split(':')[0]}] {note}" for canticle, canto, note in printed]
        return [SYSTEM, "Passages:\n\n" + "\n\n".join(blocks),
                "Printed notes and comments:\n\n" + ("\n\n".join(remarks) or "none"),
                "Entries:\n\n" + "\n".join(rows) + f"\n\nTranslate all {len(keys)} entries."]
    return prompt


def problems(key, answer) -> list[str]:
    gloss = answer["gloss"]
    found = []
    if not gloss or gloss != gloss.strip() or re.search(r"[\t\n*_]", gloss) or gloss.endswith("."):
        found.append(f"malformed gloss {gloss!r}")
    if len(gloss) > MAX_GLOSS:
        found.append(f"gloss longer than {MAX_GLOSS} characters")
    return found


def build() -> None:
    entries, answers = load(), llm.read_draft(DRAFT)
    corrected = {row["key"]: row["gloss"] for row in read_tsv(CORRECTIONS)}
    rows, covered = [], set()
    for key, entry in entries.items():
        (canticle, canto, line), (start, end) = entry["place"], entry["tokens"]
        covered |= {(canticle, canto, line, i) for i in range(start, end + 1)}
        gloss = corrected.get(" ".join(key)) or (answers[key]["gloss"] if key in answers else "")
        gloss = gloss.replace("’", "'")
        rows.append((canticle, canto, line, start, end, entry["text"], entry["lang"], gloss))
    order = list(CANTICLES.values())
    rows.sort(key=lambda r: (order.index(r[0]), *r[1:4]))
    write_tsv(BUILD / "foreign.tsv", FOREIGN_COLUMNS, rows)
    wanted = attested().foreign
    print(f"{len(rows)} passages, {sum(not r[-1] for r in rows)} without a gloss; "
          f"FOREIGN tokens covered: {len(wanted & covered)} of {len(wanted)}")


def main():
    parser = argparse.ArgumentParser(description=__doc__.strip().splitlines()[0])
    modes = parser.add_subparsers(dest="mode", required=True)
    drafting = modes.add_parser("draft")
    llm.add_arguments(drafting)
    drafting.add_argument("-o", "--output", type=llm.Path, default=DRAFT,
                          help="JSONL file of the answers; what is in it is not asked again (default: evidence/foreign-nano.jsonl)")
    showing = modes.add_parser("show")
    for mode in (drafting, showing):
        mode.add_argument("--size", type=int, default=35, help="passages in a batch (default: 35)")
    modes.add_parser("build")
    args = parser.parse_args()
    if args.mode == "build":
        return build()
    entries = load()
    done = llm.read_draft(args.output if args.mode == "draft" else DRAFT)
    left = [key for key in entries if key not in done]
    todo = [left[i:i + args.size] for i in range(0, len(left), args.size)]
    if args.mode == "show":
        return llm.show(todo, make_prompt(entries))
    with llm.total_usage(args.model):
        left = llm.draft(todo, make_prompt(entries), Answer, problems, args.output, args)
    if left:
        sys.exit("some passages are left; run draft again")


if __name__ == "__main__":
    main()
