"""
Find the entries of the open draft that are wrong, by comparison with a reference.

The reference is the draft of a commercial model. It only serves to say which
entries are wrong: nothing of it goes into the tables, and what is wrong is
drafted again by another open model, which does not see it either.

A word also counts as wrong if the reference gives it a `false_friend` and the
open draft does not. That needs no reviewer.

- tables: writes tmp/glossary-review/words.tsv and entities.tsv for a reviewer,
  one row per entry with verses, the open draft and the reference, and leaves
  out the entries where both say the same and those without their false friend.
  The reviewer fills in the column `verdict` with `ok` or `wrong`, and `reason`
  for the wrong ones; the results come back as words-judged.tsv and
  entities-judged.tsv in the same directory
- collect: checks that nothing else was changed, adds the words without their
  false friend and the entries that the open draft lacks, and writes
  evidence/redo-words.tsv and evidence/redo-entities.tsv (only the kinds that
  are judged already), the tables for
  `draft --words`; the reasons stay where they are, as they may quote the reference
"""

import argparse
import re
import sys

import build_entities
import build_lexicon
import llm
from sources import EVIDENCE, ROOT, cite, page, read_tsv, warnings, write_tsv

OUTPUT = ROOT / "tmp" / "glossary-review"
KINDS = {
    "words": (build_lexicon, "lexicon", ("lemma", "pos")),
    "entities": (build_entities, "entities", ("canonical", "category")),
}
COLUMNS = ("id", "name", "class", "verses", "draft", "reference", "verdict", "reason")


def shown(kind: str, answer: dict) -> str:
    """The meaning only; the flags are not reviewed."""
    if kind == "entities":
        return f"{answer['en']}: {answer['gloss']}"
    glosses = [s["gloss_en"] for s in answer["senses"]]
    return glosses[0] if len(glosses) == 1 else " ".join(f"({n}) {g}" for n, g in enumerate(glosses, 1))


def drafts(stem: str) -> tuple[dict, dict]:
    return tuple(llm.read_draft(EVIDENCE / f"{stem}-{name}.jsonl") for name in ("open", "reference"))


def lacks_false_friend(draft: dict, reference: dict) -> bool:
    def has(answer):
        return any(f.startswith("false_friend:") for s in answer.get("senses", []) for f in s["flags"])
    return has(reference) and not has(draft)


def same(kind: str, one: dict, other: dict) -> bool:
    def parts(answer):
        return set(re.split(r"[,;:]\s*|\s*\(\d\)\s*", re.sub(r"\bto ", "", shown(kind, answer).lower())))
    return parts(one) == parts(other)


def tables() -> None:
    if found := [path.name for kind in KINDS if (path := OUTPUT / f"{kind}.tsv").exists()]:
        sys.exit(f"already in {OUTPUT}: {', '.join(found)}")
    OUTPUT.mkdir(parents=True, exist_ok=True)
    for kind, (module, stem, _) in KINDS.items():
        entries = module.load()
        draft, reference = drafts(stem)
        for name, found in (("open", draft), ("reference", reference)):
            if missing := len(set(entries) - set(found)):
                print(f"{stem}-{name}.jsonl: {missing} entries missing", file=sys.stderr)
        both = [key for key in entries if key in draft and key in reference]
        lacking = {key for key in both if lacks_false_friend(draft[key], reference[key])}
        rest = [key for key in both if key not in lacking]
        keys = [key for key in rest if not same(kind, draft[key], reference[key])]
        rows = []
        for n, key in enumerate(keys, 1):
            verses = [f"{cite(place)} {page(*place[:2]).lines[place[2]]}"
                      + "".join(f" [{w}]" for w in warnings().get(place, []))
                      for place in build_lexicon.sample(entries[key]["list"], 4)]
            rows.append((n, *key, " / ".join(verses), shown(kind, draft[key]),
                         shown(kind, reference[key]), "", ""))
        write_tsv(OUTPUT / f"{kind}.tsv", COLUMNS, rows)
        print(f"{kind}: {len(both)} in both drafts, {len(lacking)} without their false friend, "
              f"{len(rest) - len(keys)} the same, {len(keys)} to review")


def judged(kind: str) -> set[tuple]:
    """The wrong entries, if the reviewer has judged every row and changed nothing else."""
    path = OUTPUT / f"{kind}-judged.tsv"
    asked, rows = read_tsv(OUTPUT / f"{kind}.tsv"), read_tsv(path)
    if len(asked) != len(rows):
        sys.exit(f"{path}: {len(rows)} rows, not {len(asked)}")
    bad = []
    for before, after in zip(asked, rows):
        if [before[c] for c in COLUMNS[:6]] != [after.get(c) for c in COLUMNS[:6]]:
            bad.append(f"{path.name} {before['id']}: changed")
        elif after["verdict"] not in ("ok", "wrong") or (after["verdict"] == "wrong") != bool(after["reason"]):
            bad.append(f"{path.name} {before['id']}: {after['verdict']!r}, {after['reason']!r}")
    if bad:
        sys.exit("\n".join(bad))
    return {(row["name"], row["class"]) for row in rows if row["verdict"] == "wrong"}


def collect() -> None:
    done = [kind for kind in KINDS if (OUTPUT / f"{kind}-judged.tsv").exists()]
    if left := [kind for kind in KINDS if kind not in done]:
        print(f"not judged yet: {', '.join(left)}", file=sys.stderr)
    wrong = {kind: judged(kind) for kind in done}
    for kind in done:
        module, stem, columns = KINDS[kind]
        draft, reference = drafts(stem)
        entries = module.load()
        missing = set(entries) - set(draft)
        lacking = {key for key in entries if key in draft and key in reference
                   and lacks_false_friend(draft[key], reference[key])}
        redo = wrong[kind] | lacking | missing
        write_tsv(EVIDENCE / f"redo-{kind}.tsv", columns, sorted(redo))
        print(f"redo-{kind}.tsv: {len(redo)}: {len(wrong[kind])} wrong, "
              f"{len(lacking)} without their false friend, {len(missing)} not in the open draft")


def main():
    parser = argparse.ArgumentParser(description=__doc__.strip().splitlines()[0])
    modes = parser.add_subparsers(dest="mode", required=True)
    modes.add_parser("tables")
    modes.add_parser("collect")
    return {"tables": tables, "collect": collect}[parser.parse_args().mode]()


if __name__ == "__main__":
    main()
