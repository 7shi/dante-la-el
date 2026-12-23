"""
Say which draft of the open models is used for every entry of the glossary.

- settle: checks the verdicts of review/ and writes, in evidence/,
  - settled-words.tsv and settled-entities.tsv, which `build` reads: the draft that
    is used for each entry, by review/2-redo/ (`open`, `redo`)
  - unsettled-words.tsv and unsettled-entities.tsv, which are to be drafted again:
    those of which no draft will do (`none`), the words of review/faulty-words.tsv,
    and the entries of dante-corpus without any draft, unless they are in corrections/
  - false-friends.tsv: the senses that need a `false_friend` by review/false-friend/,
    with the value of an open draft if one has a right value or one that means the
    same (review/false-friend/values.tsv), and
    unsettled-false-friends.tsv, the words without one

The verdicts were given with the help of a reference, evidence/*-reference.jsonl, by
commercial models; nothing of it goes into the tables or into a prompt.
"""

import argparse
import re
import sys
from collections import Counter
from pathlib import Path

import build_entities
import build_lexicon
import false_friends as modern_senses
import llm
from sources import EVIDENCE, GLOSSARY, read_tsv, write_tsv

FAULTY = GLOSSARY / "review" / "faulty-words.tsv"
KINDS = {
    "words": (build_lexicon, "lexicon", ("lemma", "pos")),
    "entities": (build_entities, "entities", ("canonical", "category")),
}
REDO = GLOSSARY / "review" / "2-redo"
REDO_COLUMNS = ("id", "name", "class", "verses", "open", "redo", "reference", "required", "verdict", "reason")
FALSE_FRIEND = GLOSSARY / "review" / "false-friend"
FALSE_FRIEND_COLUMNS = ("id", "name", "class", "verses", "senses", "candidates", "verdict", "answer", "reason")
# Values given as a gerund
FORMS = {"mocking": "mock", "informing": "inform", "comparing": "compare", "deciding": "decide",
         "compiling": "compile", "searching": "search", "congratulating": "congratulate",
         "beautifying": "beautify"}
# Words that dante-corpus corrected after they were judged
RENAMED = {("festino", "noun"): ("festino", "adjective"), ("lazzo", "noun"): ("lazzo", "adjective")}


def judged(path: Path, columns: tuple, faults: tuple, passed: tuple) -> dict[tuple, str]:
    """The verdicts beside `path`, if the reviewer has judged every row and changed nothing else."""
    answers = path.with_name(f"{path.stem}-judged.tsv")
    asked, rows = read_tsv(path), read_tsv(answers)
    if len(asked) != len(rows):
        sys.exit(f"{answers}: {len(rows)} rows, not {len(asked)}")
    bad = []
    for before, after in zip(asked, rows):
        if [before[c] for c in columns[:-2]] != [after.get(c) for c in columns[:-2]]:
            bad.append(f"{answers.name} {before['id']}: changed")
        elif after["verdict"] not in (*passed, *faults) or (after["verdict"] in faults) != bool(after["reason"]):
            bad.append(f"{answers.name} {before['id']}: {after['verdict']!r}, {after['reason']!r}")
    if bad:
        sys.exit("\n".join(bad))
    return {(row["name"], row["class"]): row["verdict"] for row in rows}


def false_friends(answer: dict) -> list[str]:
    return [f for s in answer.get("senses", []) for f in s["flags"] if f.startswith("false_friend:")]


def settle() -> None:
    for kind, (module, stem, columns) in KINDS.items():
        verdicts = judged(REDO / f"{kind}.tsv", REDO_COLUMNS, ("none",), ("redo", "open"))
        first, redone = (llm.read_draft(EVIDENCE / f"{stem}-{name}.jsonl") for name in ("open", "redo"))
        if bad := [key for key, verdict in verdicts.items() if verdict == "open" and key not in first]:
            sys.exit(f"{kind}: no open draft: {bad}")
        entries = module.load()
        lacking = {(row["name"], row["class"]) for row in read_tsv(FAULTY)} if kind == "words" else set()
        if gone := lacking - set(entries):
            sys.exit(f"{FAULTY}: not in the corpus: {sorted(gone)}")
        none = {key for key, verdict in verdicts.items() if verdict == "none" and key in entries}
        missing = set(entries) - set(first) - set(redone)
        corrected = {tuple(row[c] for c in columns) for row in read_tsv(module.CORRECTIONS)}
        open_ = (none | lacking | missing) - corrected
        write_tsv(EVIDENCE / f"unsettled-{kind}.tsv", columns, sorted(open_))
        print(f"{kind}: " + ", ".join(f"{n} {v}" for v, n in Counter(verdicts.values()).most_common())
              + f"; {len(corrected)} in corrections/; unsettled: {len(open_)}")
        used = {key: "redo" if verdicts.get(key) == "redo" else "open"
                for key in entries if key not in none | lacking | missing}
        write_tsv(EVIDENCE / f"settled-{kind}.tsv", (*columns, "draft"),
                  [(*key, draft) for key, draft in sorted(used.items())])
        if kind == "words":
            values = false_friend_values(first, redone, used)
            write_tsv(EVIDENCE / "false-friends.tsv", (*columns, "sense_id", "false_friend"), values)
            wanted = {(lemma, pos) for lemma, pos, _, value in values if not value}
            wanted |= {(row["lemma"], row["pos"]) for row in read_tsv(module.CORRECTIONS)
                       if "false_friend" in row["flags"].split(",")}
            write_tsv(EVIDENCE / "unsettled-false-friends.tsv", columns, sorted(wanted))
            print(f"settled words with a false friend: {len({v[:2] for v in values})}, "
                  f"without a value: {len(wanted)}")


def false_friend_values(first: dict, redone: dict, used: dict) -> list[tuple]:
    """(lemma, pos, sense, value) for the senses of the used drafts that need a
    `false_friend`. The senses that were judged are those of the draft that was
    used then; where it is another now, false-friend/senses.tsv has the numbers."""
    others = {(row["name"], row["class"]): row for row in read_tsv(FALSE_FRIEND / "senses.tsv")}
    modern = [llm.read_draft(path) for path in modern_senses.DRAFTS]
    same = {(row["name"], row["class"]): row["value"] for row in read_tsv(FALSE_FRIEND / "values.tsv")}
    rows = []
    for row in false_friend_check():
        old = (row["name"], row["class"])
        key = RENAMED.get(old, old)
        if row["verdict"] == "no" or key not in used:
            continue
        answers = [re.fullmatch(r"(\d+)([a-h]?)", part).groups() for part in row["answer"].split(", ")]
        senses = sorted({int(number) for number, _ in answers})
        glosses = [s["gloss_en"] for s in (redone if used[key] == "redo" else first)[key]["senses"]]
        entry = " ".join(f"({n}) {gloss}" for n, gloss in enumerate(glosses, 1))
        if entry != row["senses"] and not (len(glosses) == 1 and "(2)" not in row["senses"]):
            if old not in others or others[old]["entry"] != entry:
                sys.exit(f"false-friend/senses.tsv: which senses of {old}? {entry}; "
                         f"judged: {row['senses']}: {row['answer']}")
            senses = [int(n) for n in others[old]["senses"].split(", ") if n]
        candidates = dict(re.findall(r"\(([a-h])\) ([^()]+)", row["candidates"]))
        right = {candidates[letter].strip().lower() for _, letter in answers if letter}
        found = [f.partition(":")[2].removeprefix("to ") for draft in (redone, first)
                 for f in false_friends(draft.get(key) or draft.get(old) or {})]
        found += [v for draft in modern if key in draft for v in draft[key]["senses"]]
        value = next((v for v in found if v.lower() in right), "") or same.get(key, "")
        if not value and key in same:  # given up: no open model knew the sense of today
            continue
        if value and value not in found:
            sys.exit(f"false-friend/values.tsv: {value!r} for {key} is in no open draft")
        rows += [(*key, sense, FORMS.get(value, value)) for sense in senses]
    return sorted(rows)


def false_friend_check() -> list[dict]:
    path = FALSE_FRIEND / "words.tsv"
    asked, rows = read_tsv(path), read_tsv(path.with_name("words-judged.tsv"))
    if len(asked) != len(rows):
        sys.exit(f"{len(rows)} rows, not {len(asked)}")
    bad = []
    for before, after in zip(asked, rows):
        senses = set(re.findall(r"\((\d+)\)", before["senses"]))
        values = set(re.findall(r"\(([a-h])\)", before["candidates"]))
        parts = after["answer"].split(", ") if after["answer"] else []
        pattern = {"yes": r"(\d+)([a-h])", "value": r"(\d+)()"}.get(after["verdict"])
        found = [re.fullmatch(pattern, part) for part in parts] if pattern else []
        if [before[c] for c in FALSE_FRIEND_COLUMNS[:6]] != [after.get(c) for c in FALSE_FRIEND_COLUMNS[:6]]:
            bad.append(f"{before['id']}: changed")
        elif (after["verdict"] not in ("yes", "value", "no") or bool(parts) != bool(pattern)
              or not all(m and m[1] in senses and (not m[2] or m[2] in values) for m in found)
              or len(set(parts)) != len(parts)
              or bool(after["reason"]) != (after["verdict"] != "yes")):
            bad.append(f"{before['id']}: {after['verdict']!r}, {after['answer']!r}, {after['reason']!r}")
    if bad:
        sys.exit("\n".join(bad))
    print("false friends: " + ", ".join(f"{n} {v}" for v, n in Counter(row["verdict"] for row in rows).most_common()))
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__.strip().splitlines()[0])
    modes = parser.add_subparsers(dest="mode", required=True)
    commands = {"settle": settle}
    for name in commands:
        modes.add_parser(name)
    commands[parser.parse_args().mode]()


if __name__ == "__main__":
    main()
