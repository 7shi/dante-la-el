"""
Find the entries of the open draft that are wrong, by comparison with a reference.

The reference is the draft of a commercial model. It only serves to say which
entries are wrong: nothing of it goes into the tables, and what is wrong is
drafted again by another open model, which does not see it either.

A word also counts as wrong if the reference gives it a `false_friend` and the
open draft does not. That needs no reviewer.

- tables: writes review/1-open/words.tsv and entities.tsv for a reviewer,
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
- reference-tables: the reference itself against the draft of 2026-12-22
  (evidence/*-draft.jsonl), most of which is by another model. Writes
  review/reference/words.tsv, the words where one of the two seems to have a
  sense that the other lacks, and entities.tsv, all the entities that they do
  not describe in the same words. `entry` is the reference and `other` the old
  draft: the names are neutral so that the reviewer goes by the verses. The
  verdict is on `entry`: `ok`, `wrong`, or `lacks` for a sense that is missing
- reference-check: checks the answers as `collect` does and counts the verdicts
- redo-tables: what was drafted again (evidence/*-redo.jsonl), for the last
  verdict. Writes review/2-redo/words.tsv and entities.tsv with the verses, the
  open draft, the redone one, and the reference, each with its `false_friend`.
  `required` is `yes` if both the reference and the old draft have one. The
  verdict names the draft that is used: `redo`, `open` for the first one, or
  `none`, with a reason, if neither will do
- settle: checks the answers and writes evidence/unsettled-words.tsv and
  unsettled-entities.tsv: `none`, the words of which the reference lacks a
  sense, those of review/2-redo/added-words.tsv, and the entries of dante-corpus
  without any draft. What `build` reads: evidence/settled-words.tsv and
  settled-entities.tsv, the open draft that is used for each entry, and
  evidence/false-friends.tsv, the senses that need a `false_friend`, with the
  value of an open draft if one has a right value. The words without one are in
  evidence/unsettled-false-friends.tsv
- false-friend-table: every word to which any draft gives a `false_friend`, to
  decide from the verses and modern Italian whether it needs one. Writes
  review/false-friend/words.tsv with the senses of the open draft that is used
  (of the reference if the word is still open) and all the values, without
  saying whose they are. The verdict is `yes` with the senses and values in
  `answer` (`1a, 1c, 3a`: all the values that are right), `value` with the
  senses if none is right, or `no`
- false-friend-check: checks the answers and counts the verdicts
- senses-table: the words where the reference and the old draft say different
  things and that `reference-tables` had left out. Writes review/senses/words.tsv
  with the senses of the open draft that is used (`entry`) and those of both
  others, `other1` and `other2`. Neither is taken as correct; the verdict is on
  `entry`: `ok`, `wrong`, or `lacks`
- senses-check: checks the answers and counts the verdicts
"""

import argparse
import re
import sys
from collections import Counter
from pathlib import Path

import build_entities
import build_lexicon
import false_friends as modern_senses
import harvest
import llm
from sources import EVIDENCE, GLOSSARY, cite, page, read_tsv, warnings, write_tsv

OUTPUT = GLOSSARY / "review" / "1-open"
REFERENCE = GLOSSARY / "review" / "reference"
KINDS = {
    "words": (build_lexicon, "lexicon", ("lemma", "pos")),
    "entities": (build_entities, "entities", ("canonical", "category")),
}
COLUMNS = ("id", "name", "class", "verses", "draft", "reference", "verdict", "reason")
REFERENCE_COLUMNS = ("id", "name", "class", "verses", "entry", "other", "verdict", "reason")
REDO = GLOSSARY / "review" / "2-redo"
REDO_COLUMNS = ("id", "name", "class", "verses", "open", "redo", "reference", "required", "verdict", "reason")
FALSE_FRIEND = GLOSSARY / "review" / "false-friend"
FALSE_FRIEND_COLUMNS = ("id", "name", "class", "verses", "senses", "candidates", "verdict", "answer", "reason")
SENSES = GLOSSARY / "review" / "senses"
SENSES_COLUMNS = ("id", "name", "class", "verses", "entry", "other1", "other2", "verdict", "reason")
# Values given as a gerund
FORMS = {"mocking": "mock", "informing": "inform", "comparing": "compare", "deciding": "decide",
         "compiling": "compile", "searching": "search", "congratulating": "congratulate",
         "beautifying": "beautify"}
# Words that dante-corpus corrected after they were judged
RENAMED = {("festino", "noun"): ("festino", "adjective"), ("lazzo", "noun"): ("lazzo", "adjective")}
REFERENCE_VERDICTS = {"words": ("wrong", "lacks"), "entities": ("wrong",)}
# Words of a gloss that say nothing about its meaning
EMPTY = set("to of the a an in and or be by from for with on who as his at is one".split())


def shown(kind: str, answer: dict) -> str:
    """The meaning only; the flags are not reviewed."""
    if kind == "entities":
        return f"{answer['en']}: {answer['gloss']}"
    glosses = [s["gloss_en"] for s in answer["senses"]]
    return glosses[0] if len(glosses) == 1 else " ".join(f"({n}) {g}" for n, g in enumerate(glosses, 1))


def drafts(stem: str, names=("open", "reference")) -> tuple[dict, dict]:
    return tuple(llm.read_draft(EVIDENCE / f"{stem}-{name}.jsonl") for name in names)


def quoted(places: list, size: int) -> str:
    return " / ".join(f"{cite(place)} {page(*place[:2]).lines[place[2]]}"
                      + "".join(f" [{w}]" for w in warnings().get(place, []))
                      for place in build_lexicon.sample(places, size))


def lacks_false_friend(draft: dict, reference: dict) -> bool:
    return bool(false_friends(reference)) and not false_friends(draft)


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
        rows = [(n, *key, quoted(entries[key]["list"], 4), shown(kind, draft[key]),
                 shown(kind, reference[key]), "", "") for n, key in enumerate(keys, 1)]
        write_tsv(OUTPUT / f"{kind}.tsv", COLUMNS, rows)
        print(f"{kind}: {len(both)} in both drafts, {len(lacking)} without their false friend, "
              f"{len(rest) - len(keys)} the same, {len(keys)} to review")


def judged(path: Path, columns=COLUMNS, faults=("wrong",), passed=("ok",)) -> dict[tuple, str]:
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


def collect() -> None:
    done = [kind for kind in KINDS if (OUTPUT / f"{kind}-judged.tsv").exists()]
    if left := [kind for kind in KINDS if kind not in done]:
        print(f"not judged yet: {', '.join(left)}", file=sys.stderr)
    wrong = {kind: {key for key, verdict in judged(OUTPUT / f"{kind}.tsv").items() if verdict == "wrong"}
             for kind in done}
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


def lacks_sense(one: dict, other: dict) -> bool:
    """Whether a sense of `one` shares no word with any sense of `other`, by the first five letters."""
    def stems(glosses):
        return {w[:5] for gloss in glosses for w in re.findall(r"[a-z]+", gloss.lower()) if w not in EMPTY}
    known = stems(s["gloss_en"] for s in other["senses"])
    return any(not stems([s["gloss_en"]]) & known for s in one["senses"])


def reference_tables() -> None:
    if found := [path.name for kind in KINDS if (path := REFERENCE / f"{kind}.tsv").exists()]:
        sys.exit(f"already in {REFERENCE}: {', '.join(found)}")
    for kind, (module, stem, _) in KINDS.items():
        entries = module.load()
        reference, old = drafts(stem, ("reference", "draft"))
        both = [key for key in entries if key in reference and key in old]
        if kind == "words":
            keys = [key for key in both if lacks_sense(reference[key], old[key]) or lacks_sense(old[key], reference[key])]
        else:
            keys = [key for key in both if not same(kind, reference[key], old[key])]
        write_tsv(REFERENCE / f"{kind}.tsv", REFERENCE_COLUMNS,
                  [(n, *key, quoted(entries[key]["list"], 12 if kind == "words" else 4),
                    shown(kind, reference[key]), shown(kind, old[key]), "", "") for n, key in enumerate(keys, 1)])
        print(f"{kind}: {len(both)} in both, {len(keys)} to review")


def reference_check() -> None:
    for kind, faults in REFERENCE_VERDICTS.items():
        if (REFERENCE / f"{kind}-judged.tsv").exists():
            verdicts = Counter(judged(REFERENCE / f"{kind}.tsv", REFERENCE_COLUMNS, faults).values())
            print(f"{kind}: " + ", ".join(f"{n} {verdict}" for verdict, n in verdicts.most_common()))
        else:
            print(f"{kind}: not judged yet")


def false_friends(answer: dict) -> list[str]:
    return [f for s in answer.get("senses", []) for f in s["flags"] if f.startswith("false_friend:")]


def redo_tables() -> None:
    if found := [path.name for kind in KINDS if (path := REDO / f"{kind}.tsv").exists()]:
        sys.exit(f"already in {REDO}: {', '.join(found)}")
    for kind, (module, stem, _) in KINDS.items():
        entries = module.load()
        first, redone, reference, old = drafts(stem, ("open", "redo", "reference", "draft"))

        def cell(answer):
            return "; ".join([shown(kind, answer), *false_friends(answer)]) if answer else "-"
        rows = []
        for key in entries:
            if key in redone:
                required = false_friends(reference[key]) and key in old and false_friends(old[key])
                rows.append((len(rows) + 1, *key, quoted(entries[key]["list"], 4), cell(first.get(key)),
                             cell(redone[key]), cell(reference[key]), "yes" if required else "", "", ""))
        write_tsv(REDO / f"{kind}.tsv", REDO_COLUMNS, rows)
        print(f"{kind}: {len(rows)}")


def settle() -> None:
    for kind, (module, stem, columns) in KINDS.items():
        verdicts = judged(REDO / f"{kind}.tsv", REDO_COLUMNS, ("none",), ("redo", "open"))
        first, redone = drafts(stem, ("open", "redo"))
        if bad := [key for key, verdict in verdicts.items() if verdict == "open" and key not in first]:
            sys.exit(f"{kind}: no open draft: {bad}")
        lacking = {key for key, verdict in
                   judged(REFERENCE / f"{kind}.tsv", REFERENCE_COLUMNS, REFERENCE_VERDICTS[kind]).items()
                   if verdict == "lacks"}
        if kind == "words":
            lacking |= {(row["name"], row["class"]) for row in read_tsv(REDO / "added-words.tsv")}
        entries = module.load()
        if kind == "words":
            found = judged(SENSES / "words.tsv", SENSES_COLUMNS, REFERENCE_VERDICTS["words"])
            # what the editions show goes before the verdict of the reviewer
            found |= {(row["name"], row["class"]): row["verdict"] for row in read_tsv(SENSES / "editions.tsv")}
            faulty = {key for key, verdict in found.items() if verdict != "ok"}
            lacking |= faulty & set(entries)
        none = {key for key, verdict in verdicts.items() if verdict == "none" and key in entries}
        missing = set(entries) - set(first) - set(redone)
        write_tsv(EVIDENCE / f"unsettled-{kind}.tsv", columns, sorted(none | lacking | missing))
        print(f"{kind}: " + ", ".join(f"{n} {v}" for v, n in Counter(verdicts.values()).most_common())
              + f"; unsettled: {len(none | lacking | missing)}, with {len(lacking)} with a wrong or missing sense "
                f"and {len(missing)} without a draft")
        used = {key: "redo" if verdicts.get(key) == "redo" else "open"
                for key in entries if key not in none | lacking | missing}
        write_tsv(EVIDENCE / f"settled-{kind}.tsv", (*columns, "draft"),
                  [(*key, draft) for key, draft in sorted(used.items())])
        if kind == "words":
            values = false_friend_values(first, redone, used)
            write_tsv(EVIDENCE / "false-friends.tsv", (*columns, "sense_id", "false_friend"), values)
            wanted = {(lemma, pos) for lemma, pos, _, value in values if not value}
            write_tsv(EVIDENCE / "unsettled-false-friends.tsv", columns, sorted(wanted))
            print(f"settled words with a false friend: {len({v[:2] for v in values})}, "
                  f"without a value: {len(wanted)}")


def false_friend_values(first: dict, redone: dict, used: dict) -> list[tuple]:
    """(lemma, pos, sense, value) for the senses of the used drafts that need a
    `false_friend`. The senses that were judged are those of the draft that was
    used then; where it is another now, false-friend/senses.tsv has the numbers."""
    others = {(row["name"], row["class"]): row for row in read_tsv(FALSE_FRIEND / "senses.tsv")}
    modern = llm.read_draft(modern_senses.DRAFT)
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
        found += modern[key]["senses"] if key in modern else []
        value = next((v for v in found if v.lower() in right), "")
        rows += [(*key, sense, FORMS.get(value, value)) for sense in senses]
    return sorted(rows)


def settled(key: tuple, redone: dict, lacking: set) -> str:
    """The draft whose senses stand for the word now."""
    if key in lacking:
        return "reference"
    return {"redo": "redo", "none": "reference"}.get(redone.get(key), "open")


def false_friend_table() -> None:
    path = FALSE_FRIEND / "words.tsv"
    if path.exists():
        sys.exit(f"already there: {path}")
    names = ("open", "reference", "draft", "redo")
    found = dict(zip(names, drafts("lexicon", names)))
    redone = judged(REDO / "words.tsv", REDO_COLUMNS, ("none",), ("redo", "open"))
    lacking = {key for key, verdict in
               judged(REFERENCE / "words.tsv", REFERENCE_COLUMNS, REFERENCE_VERDICTS["words"]).items()
               if verdict == "lacks"}
    rows, sources = [], Counter()
    for lemma, pos, _, places, _ in harvest.lexicon():
        key = (lemma, pos)
        values = {}
        for draft in found.values():
            for flag in false_friends(draft.get(key, {})):
                value = flag.partition(":")[2].removeprefix("to ")
                values.setdefault(value.lower(), value)
        if not values:
            continue
        source = settled(key, redone, lacking)
        sources[source] += 1
        senses = " ".join(f"({n}) {s['gloss_en']}" for n, s in enumerate(found[source][key]["senses"], 1))
        candidates = " ".join(f"({letter}) {values[v]}" for letter, v in zip("abcdefgh", sorted(values), strict=False))
        rows.append((len(rows) + 1, *key, quoted([build_lexicon.parse_cite(p) for p in places.split(", ")], 12),
                     senses, candidates, "", "", ""))
    write_tsv(path, FALSE_FRIEND_COLUMNS, rows)
    print(f"{len(rows)} words; senses: " + ", ".join(f"{n} {s}" for s, n in sources.most_common()))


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


def senses_table() -> None:
    path = SENSES / "words.tsv"
    if path.exists():
        sys.exit(f"already there: {path}")
    first, redone, reference, old = drafts("lexicon", ("open", "redo", "reference", "draft"))
    verdicts = judged(REDO / "words.tsv", REDO_COLUMNS, ("none",), ("redo", "open"))
    unsettled = {(row["lemma"], row["pos"]) for row in read_tsv(EVIDENCE / "unsettled-words.tsv")}
    done = {(row["name"], row["class"]) for row in read_tsv(REFERENCE / "words.tsv")}
    rows = []
    for key, entry in build_lexicon.load().items():
        if (key not in reference or key not in old or key in done or key in unsettled
                or same("words", reference[key], old[key])):
            continue
        draft = redone if verdicts.get(key) == "redo" else first
        rows.append((len(rows) + 1, *key, quoted(entry["list"], 12), shown("words", draft[key]),
                     shown("words", reference[key]), shown("words", old[key]), "", ""))
    write_tsv(path, SENSES_COLUMNS, rows)
    print(f"{len(rows)} words")


def senses_check() -> None:
    verdicts = Counter(judged(SENSES / "words.tsv", SENSES_COLUMNS, REFERENCE_VERDICTS["words"]).values())
    print(", ".join(f"{n} {verdict}" for verdict, n in verdicts.most_common()))


def main():
    parser = argparse.ArgumentParser(description=__doc__.strip().splitlines()[0])
    modes = parser.add_subparsers(dest="mode", required=True)
    commands = {"tables": tables, "collect": collect,
                "reference-tables": reference_tables, "reference-check": reference_check,
                "redo-tables": redo_tables, "settle": settle,
                "false-friend-table": false_friend_table, "false-friend-check": false_friend_check,
                "senses-table": senses_table, "senses-check": senses_check}
    for name in commands:
        modes.add_parser(name)
    commands[parser.parse_args().mode]()


if __name__ == "__main__":
    main()
