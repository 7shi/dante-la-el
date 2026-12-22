"""
Find the entries of the open draft that are wrong, by comparison with a reference.

The reference is the draft of a commercial model. It only serves to say which
entries are wrong: nothing of it goes into the tables, and what is wrong is
drafted again by another open model, which does not see it either.

A word also counts as wrong if the reference gives it a `false_friend` and the
open draft does not. That needs no reviewer.

- sheets: writes the entries as numbered sheets for a reviewer, each with
  verses, the open draft (DRAFT) and the reference (REFERENCE), and leaves out
  the entries where both say the same and those without their false friend. The reviewer answers sheet NNN.md with
  NNN.tsv beside it, the columns `n` and `reason`, one row for every wrong entry
- collect: checks the answers, adds the words without their false friend, and writes evidence/redo-words.tsv and
  evidence/redo-entities.tsv, the tables for `draft --words`; the reasons stay
  in the sheets' directory, as they may quote the reference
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
TASK = """# Sheet {name}

Each entry has verses of the Comedy, a DRAFT, and a REFERENCE. Take the REFERENCE as correct and find the entries whose DRAFT is wrong: {wrong}. Another wording of the same meaning, fewer or more synonyms, and a different division into senses are not wrong.

Write the file `{name}.tsv` beside this one: tab-separated, the header `n` and `reason`, and one row for every wrong entry, with its number and the reason in a few words. If none is wrong, write the header only. Change no other file.
"""
WRONG = {
    "words": "a sense that the word does not have, or a sense missing that the REFERENCE has and the verses need",
    "entities": "another person, place, or thing, or a false statement about it (dates, family, position)",
}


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


def sheets(args) -> None:
    if any(OUTPUT.glob("*")):
        sys.exit(f"{OUTPUT} is not empty")
    OUTPUT.mkdir(parents=True, exist_ok=True)
    index = []
    for kind, (module, stem, _) in KINDS.items():
        entries = module.load()
        draft, reference = drafts(stem)
        for name, found in (("open", draft), ("reference", reference)):
            if missing := len(set(entries) - set(found)):
                print(f"{stem}-{name}.jsonl: {missing} entries missing", file=sys.stderr)
        both = [key for key in entries if key in draft and key in reference]
        lacking = [key for key in both if lacks_false_friend(draft[key], reference[key])]
        rest = [key for key in both if key not in set(lacking)]
        keys = [key for key in rest if not same(kind, draft[key], reference[key])]
        for start in range(0, len(keys), args.size):
            name = f"{len({row[0] for row in index}) + 1:03}"
            out = [TASK.format(name=name, wrong=WRONG[kind])]
            for n, key in enumerate(keys[start:start + args.size], 1):
                index.append((name, n, kind, *key))
                out.append(f"## {n}. {key[0]} ({key[1]})\n")
                for place in build_lexicon.sample(entries[key]["list"], 4):
                    out.append(f"- {cite(place)} *{page(*place[:2]).lines[place[2]]}*"
                               + "".join(f" [{w}]" for w in warnings().get(place, [])))
                out.append(f"- DRAFT: {shown(kind, draft[key])}\n- REFERENCE: {shown(kind, reference[key])}\n")
            (OUTPUT / f"{name}.md").write_text("\n".join(out))
        print(f"{kind}: {len(both)} in both drafts, {len(lacking)} without their false friend, "
              f"{len(rest) - len(keys)} the same, {len(keys)} to review")
    write_tsv(OUTPUT / "index.tsv", ("sheet", "n", "kind", "name", "class"), index)
    print(f"{OUTPUT}: {len({row[0] for row in index})} sheets")


def collect() -> None:
    index = {(row["sheet"], row["n"]): row for row in read_tsv(OUTPUT / "index.tsv")}
    names = sorted({sheet for sheet, _ in index})
    if left := [name for name in names if not (OUTPUT / f"{name}.tsv").exists()]:
        sys.exit(f"no answer to {len(left)} of {len(names)} sheets: {', '.join(left)}")
    wrong, bad = {kind: set() for kind in KINDS}, []
    for name in names:
        for row in read_tsv(OUTPUT / f"{name}.tsv"):
            entry = index.get((name, row.get("n")))
            if entry is None or not row.get("reason"):
                bad.append(f"{name}.tsv: {row}")
                continue
            wrong[entry["kind"]].add((entry["name"], entry["class"]))
    if bad:
        sys.exit("\n".join(bad))
    for kind, (module, stem, columns) in KINDS.items():
        draft, reference = drafts(stem)
        lacking = {key for key in module.load() if key in draft and key in reference
                   and lacks_false_friend(draft[key], reference[key])}
        write_tsv(EVIDENCE / f"redo-{kind}.tsv", columns, sorted(wrong[kind] | lacking))
        print(f"redo-{kind}.tsv: {len(wrong[kind] | lacking)}, {len(lacking)} of them without their false friend")


def main():
    parser = argparse.ArgumentParser(description=__doc__.strip().splitlines()[0])
    modes = parser.add_subparsers(dest="mode", required=True)
    writing = modes.add_parser("sheets")
    writing.add_argument("--size", type=int, default=200, help="entries in a sheet (default: 200)")
    modes.add_parser("collect")
    args = parser.parse_args()
    return sheets(args) if args.mode == "sheets" else collect()


if __name__ == "__main__":
    main()
