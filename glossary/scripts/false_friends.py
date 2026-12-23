"""
The present-day sense of the settled words whose `false_friend` has no value yet
(evidence/unsettled-false-friends.tsv).

- draft: asks a model for the words that are not in the output file yet. The
  poem is not shown: the question is about Italian today
- show: prints the prompt of the first batch, and the number of batches and their
  size on the standard error

`review.py settle` takes over an answer that is a value judged right, or that
review/false-friend/values.tsv names, and leaves the word in the table otherwise.
"""

import argparse
import re
import sys

from pydantic import BaseModel, Field

import llm
from sources import EVIDENCE, read_tsv

DRAFTS = [EVIDENCE / f"false-friends-{name}.jsonl" for name in ("nano", "glimmer")]


class Word(BaseModel):
    n: int = Field(description="the number of the entry")
    senses: list[str] = Field(description="the main senses today, the most common first, each in one to three English words")


class Answer(BaseModel):
    items: list[Word]


SYSTEM = """You are given numbered Italian words with their part of speech. Say what an Italian of today first understands on reading each word, without any context.

Rules for `senses`:
- One to three senses that are common in present-day Italian, the most common first. No literary, obsolete, or rare senses, and no technical ones unless they are the main ones.
- Each is one to three plain English words, without a comma, an article, or an explanation; a verb without "to" (translate, not translating).
- Give the meaning of the Italian word, not that of an English word that looks like it.
- If the word is not in use in this form, give the sense of its present form (for instance of "domani" for "dimane"). If it is more common today as another part of speech or as the form of another word, give that sense."""


def prompt(keys, notes):
    rows = [f"{n}. {lemma} ({pos})" + (f"\n   Your last answer was rejected: {'; '.join(notes[(lemma, pos)])}"
                                       if notes.get((lemma, pos)) else "")
            for n, (lemma, pos) in enumerate(keys, 1)]
    return [SYSTEM, "Entries:\n\n" + "\n".join(rows) + f"\n\nGive the senses of all {len(keys)} entries."]


def problems(key, answer) -> list[str]:
    found = [] if 1 <= len(answer["senses"]) <= 3 else [f"{len(answer['senses'])} senses, one to three allowed"]
    for sense in answer["senses"]:
        if not sense or sense != sense.strip() or re.search(r"[\t\n*_,;.]", sense) or len(sense.split()) > 4:
            found.append(f"malformed sense {sense!r}")
    return found


def main():
    parser = argparse.ArgumentParser(description=__doc__.strip().splitlines()[0])
    modes = parser.add_subparsers(dest="mode", required=True)
    drafting = modes.add_parser("draft")
    llm.add_arguments(drafting)
    drafting.add_argument("-o", "--output", type=llm.Path, required=True,
                          help="JSONL file of the answers; what is in it is not asked again")
    showing = modes.add_parser("show")
    for mode in (drafting, showing):
        mode.add_argument("--size", type=int, default=50, help="words in a batch (default: 50)")
    args = parser.parse_args()
    done = llm.read_draft(args.output) if args.mode == "draft" else {}
    keys = [(row["lemma"], row["pos"]) for row in read_tsv(EVIDENCE / "unsettled-false-friends.tsv")]
    left = [key for key in keys if key not in done]
    todo = [left[i:i + args.size] for i in range(0, len(left), args.size)]
    if args.mode == "show":
        return llm.show(todo, prompt)
    with llm.total_usage(args.model):
        left = llm.draft(todo, prompt, Answer, problems, args.output, args)
    if left:
        sys.exit("some words are left; run draft again")


if __name__ == "__main__":
    main()
