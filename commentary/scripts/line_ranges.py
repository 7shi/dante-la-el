"""
Give each section of a commentary the lines it covers, as a comment under
its heading (`<!-- lines 13-18 -->`), so that the ranges tile the canto.
The closing section (headed with the `closing` word of LANGUAGES in
verse/scripts/translate.py) gets none.

The ranges follow the quote references of the sections
(`<!-- quote it 1-3 verse=el/it -->`): each section keeps a core of its
quotes, one at least, so that the cores ascend section by section, keeping
as many quotes as possible; the quotes left out are references to lines
discussed in another section. A section starts at the first tercet start
(line 1, 4, 7, ...) after the last line of the core before it, up to the
first line of its own core (or at that line, if no tercet starts in
between); the last section ends at the last line of the canto.

check: report the files without ranges, those whose ranges do not tile the
canto or leave out a line of a core, and those whose quotes give no ranges
(a section quoting nothing, or sections in an order no core can follow;
these are fixed by hand, e.g. by swapping the sections).

write: add the ranges to the files without them, and report the quotes left
out and the sections that start inside a tercet (to be checked by hand).
A file with ranges is left as it is.
"""

import argparse
import itertools
import re
import sys
from pathlib import Path

# The scripts of the line translations
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "verse" / "scripts"))

from quote_refs import PATH_RE, REF_RE, canto_of, originals, parse_spec  # noqa: E402
from translate import LANGUAGES  # noqa: E402

LINES_RE = re.compile(r"^<!-- lines (\d+)(?:-(\d+))? -->$")
CLOSINGS = tuple(language["closing"] for language in LANGUAGES.values())

Run = tuple[int, int]


def sections(text: str) -> list[tuple[int, list[Run], Run | None]]:
    """The sections but the closing one: the index of the heading line, the
    first and last line of each quote, and the range comment if any."""
    lines = text.split("\n")
    result = []
    for i, line in enumerate(lines):
        if not line.startswith("## ") or line[3:].startswith(CLOSINGS):
            continue
        end = next((j for j in range(i + 1, len(lines)) if lines[j].startswith("## ")),
                   len(lines))
        runs = []
        for body in lines[i + 1:end]:
            if m := REF_RE.match(body):
                numbers = parse_spec(m.group(2))
                runs.append((min(numbers), max(numbers)))
        rng = None
        if i + 1 < len(lines) and (m := LINES_RE.match(lines[i + 1])):
            rng = (int(m.group(1)), int(m.group(2) or m.group(1)))
        result.append((i, runs, rng))
    return result


def cores(secs: list[list[Run]]) -> list[tuple[Run, ...]] | None:
    """The core of each section, or None if there is none for some section."""
    # The best choices so far by the last line of the last core.
    states: dict[int, tuple[int, list[tuple[Run, ...]]]] = {0: (0, [])}
    for runs in secs:
        new: dict[int, tuple[int, list[tuple[Run, ...]]]] = {}
        for k in range(len(runs), 0, -1):
            for core in itertools.combinations(runs, k):
                first = min(r[0] for r in core)
                last = max(r[1] for r in core)
                for prev, (count, chosen) in states.items():
                    if first > prev and (last not in new or new[last][0] < count + k):
                        new[last] = (count + k, chosen + [core])
        states = new
        if not states:
            return None
    return max(states.values())[1]


def ranges(chosen: list[tuple[Run, ...]], total: int) -> list[Run]:
    starts = [1]
    for prev, cur in zip(chosen, chosen[1:]):
        after = max(r[1] for r in prev)
        first = min(r[0] for r in cur)
        starts.append(next((n for n in range(after + 1, first + 1) if n % 3 == 1), first))
    return list(zip(starts, [s - 1 for s in starts[1:]] + [total]))


def total_lines(path: Path) -> int:
    canticle, canto = canto_of(path, "it")
    return max(originals("it", canticle, canto))


def check(path: Path, name: str) -> bool:
    secs = sections(path.read_text(encoding="utf-8"))
    given = [rng for _, _, rng in secs]
    if not any(given):
        print(f"{name}: no ranges")
        return False
    if not all(given):
        print(f"{name}: a section without a range")
        return False
    if [r[0] for r in given] != [1] + [r[1] + 1 for r in given[:-1]] \
            or given[-1][1] != total_lines(path):
        print(f"{name}: the ranges do not tile the canto: {given}")
        return False
    chosen = cores([runs for _, runs, _ in secs])
    if chosen is None:
        print(f"{name}: the quotes give no ranges")
        return False
    for n, (core, (first, last)) in enumerate(zip(chosen, given), 1):
        if not all(first <= r[0] and r[1] <= last for r in core):
            print(f"{name}: section {n} ({first}-{last}) leaves out its core {list(core)}")
            return False
    return True


def write(path: Path, name: str) -> bool:
    text = path.read_text(encoding="utf-8")
    secs = sections(text)
    if any(rng for _, _, rng in secs):
        return True
    runs = [r for _, r, _ in secs]
    chosen = cores(runs)
    if chosen is None:
        print(f"{name}: the quotes give no ranges (left as it is)")
        return False
    given = ranges(chosen, total_lines(path))
    lines = text.split("\n")
    for (i, _, _), (first, last) in reversed(list(zip(secs, given))):
        lines.insert(i + 1, f"<!-- lines {first}-{last} -->" if first != last
                     else f"<!-- lines {first} -->")
    path.write_text("\n".join(lines), encoding="utf-8")
    left = [(n, r) for n, (rs, core) in enumerate(zip(runs, chosen), 1)
            for r in rs if r not in core]
    mid = [first for first, _ in given if first % 3 != 1]
    print(f"{name}: written" + (f"; left out (section, lines): {left}" if left else "")
          + (f"; starts inside a tercet: {mid}" if mid else ""))
    return True


def main():
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("command", choices=["check", "write"])
    parser.add_argument("-d", "--dir", type=Path, action="append", required=True,
                        help="a directory of commentaries <canticle>/<NN>.md (repeatable)")
    args = parser.parse_args()
    ok = True
    for directory in args.dir:
        for path in sorted(directory.glob("*/*.md")):
            if not PATH_RE.search(path.as_posix()):
                continue
            name = path.as_posix()
            ok &= (check if args.command == "check" else write)(path, name)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
