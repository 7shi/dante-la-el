"""
Write the quote blocks of the commentaries (commentary/, grammar/) as
references to the line numbers, and expand them back.

A quote block is a run of lines starting with ">" that quotes numbered lines
of a source, each with its line translation or alone:

    > 1 Nel mezzo del cammin di nostra vita
    > (Στη μέση του δρόμου της ζωής μας)
    >
    > 2 mi ritrovai per una selva oscura,
    > (βρέθηκα μέσα σε ένα σκοτεινό δάσος,)

Its reference is one comment line, naming the source (as in source.py), the
lines (runs of consecutive numbers, comma-separated), and the directory of
verse/ holding the translation, if the lines have one:

    <!-- quote it 1-2 verse=el/it -->

Expanded, the lines are taken from the source and from
verse/<lang>/<source>/<canticle>/<NN>.txt, in the layout of
fix_quote_blocks.py: each original ends with the two-space hard break and is
followed by its translation in parentheses, the pairs separated by a bare
">"; lines without a translation follow one another. The canticle and the
canto come from the path of the commentary (inferno/01.md,
007-canto-01.md for a source of one canticle, 008-inferno-canto-01.md).

collapse: replace every quote block with its reference, if expanding the
reference gives the block back exactly; a block that does not is left as it
is and reported (run fix_quote_blocks.py first). The source of a block is
chosen among the given ones (-q): those with a translation for a block of
pairs, those without for a block of lines, and of these the one whose lines
are closest to the quoted ones.

expand: replace every reference with its quote block, writing the files
under -o (the same names, relative to the directory given). A translated
commentary (grammar/ja/) refers to the English prose printed with a source
(Carlyle's, the Temple Classics') with a comment of its own, followed by its
translation:

    <!-- quote en-oelsner 1-3 -->

    <!-- prose en-oelsner 1-3 -->

    人生の道の半ばで……

The English is that of the commentary translated, given with -e (the
directory of grammar/en/ with the same names): the paragraph after the
reference <!-- quote en-oelsner 1-3 --> there.

check: expand the references of every file and report the files whose
collapse would not give them back, and the blocks left as they are.
"""

import argparse
import re
import sys
from difflib import SequenceMatcher
from functools import cache
from pathlib import Path

from source import SOURCES, source_lines

VERSE_DIR = Path(__file__).resolve().parents[1]

ORIG_RE = re.compile(r"^> (\d+) (.*)  $")
TRANS_RE = re.compile(r"^> \((.*)\)$")
SEPARATOR = ">"
REF_RE = re.compile(r"^<!-- quote (\S+) (\d+(?:-\d+)?(?:,\d+(?:-\d+)?)*)"
                    r"(?: verse=(\S+))? -->$")
PROSE_REF_RE = re.compile(r"^<!-- prose (\S+) (\d+(?:-\d+)?(?:,\d+(?:-\d+)?)*) -->$")
PATH_RE = re.compile(r"(?:^|/)(inferno|purgatorio|paradiso)/(\d+)\.md$")
LA_NAME_RE = re.compile(r"-(inferno|purgatorio|paradiso)-canto-(\d+)\.md$")
TEXT_NAME_RE = re.compile(r"-canto-(\d+)\.md$")


def canto_of(path: Path, source: str) -> tuple[str, int]:
    """The canticle and the canto of a commentary, from its path."""
    if m := PATH_RE.search(path.as_posix()) or LA_NAME_RE.search(path.name):
        return m.group(1), int(m.group(2))
    if m := TEXT_NAME_RE.search(path.name):
        (canticle,) = SOURCES[source]["canticles"]
        return canticle, int(m.group(1))
    raise ValueError(f"{path}: can't resolve canticle/canto from the path")


@cache
def originals(source: str, canticle: str, canto: int) -> dict[int, str]:
    return {line.no: line.text for line in source_lines(source, canticle, canto)}


@cache
def translations(verse: str, canticle: str, canto: int) -> list[str]:
    path = VERSE_DIR / verse / canticle / f"{canto:02d}.txt"
    return path.read_text(encoding="utf-8").splitlines()


def format_spec(numbers: list[int]) -> str:
    runs: list[list[int]] = []
    for n in numbers:
        if runs and n == runs[-1][-1] + 1:
            runs[-1].append(n)
        else:
            runs.append([n])
    return ",".join(str(r[0]) if len(r) == 1 else f"{r[0]}-{r[-1]}" for r in runs)


def parse_spec(spec: str) -> list[int]:
    numbers = []
    for run in spec.split(","):
        first, _, last = run.partition("-")
        numbers.extend(range(int(first), int(last or first) + 1))
    return numbers


def render(source: str, numbers: list[int], verse: str | None,
           canticle: str, canto: int) -> list[str]:
    """The quote block of a reference."""
    texts = originals(source, canticle, canto)
    block = []
    for n in numbers:
        if verse:
            if block:
                block.append(SEPARATOR)
            block.append(f"> {n} {texts[n]}  ")
            block.append(f"> ({translations(verse, canticle, canto)[n - 1]})")
        else:
            block.append(f"> {n} {texts[n]}  ")
    return block


def find_blocks(lines: list[str]) -> list[tuple[int, int]]:
    """[start, end) index ranges of maximal runs of lines starting with '>'."""
    blocks = []
    i = 0
    while i < len(lines):
        if lines[i].startswith(">"):
            j = i
            while j < len(lines) and lines[j].startswith(">"):
                j += 1
            blocks.append((i, j))
            i = j
        else:
            i += 1
    return blocks


def collapse_block(block: list[str], quotes: list[tuple[str, str | None]],
                   canticle: str, canto: int) -> str | None:
    """The reference of a quote block, or None if none gives it back."""
    quoted = [(int(m.group(1)), m.group(2)) for m in map(ORIG_RE.match, block) if m]
    if not quoted:
        return None
    paired = any(TRANS_RE.match(row) for row in block)
    candidates = [(s, v) for s, v in quotes if bool(v) == paired]
    if not candidates:
        return None

    def closeness(quote):
        texts = originals(quote[0], canticle, canto)
        return sum(SequenceMatcher(None, text, texts.get(n, "")).ratio()
                   for n, text in quoted)

    source, verse = max(candidates, key=closeness)
    numbers = [n for n, _ in quoted]
    try:
        if render(source, numbers, verse, canticle, canto) != block:
            return None
    except (KeyError, IndexError):
        return None
    spec = format_spec(numbers)
    return f"<!-- quote {source} {spec}" + (f" verse={verse}" if verse else "") + " -->"


def collapse_lines(path: Path, lines: list[str], quotes: list[tuple[str, str | None]],
                   report=True) -> list[str]:
    canticle, canto = canto_of(path, quotes[0][0])
    out = list(lines)
    for start, end in reversed(find_blocks(lines)):
        ref = collapse_block(lines[start:end], quotes, canticle, canto)
        if ref is None:
            if report:
                print(f"{path}:{start + 1}: quote block left as it is", file=sys.stderr)
            continue
        out[start:end] = [ref]
    return out


def paragraph_after(lines: list[str], i: int) -> list[str]:
    """The lines of the paragraph after line i (past the blank lines), up to
    a blank line, a comment, a bullet, or a heading."""
    j = i + 1
    while j < len(lines) and not lines[j]:
        j += 1
    k = j
    while k < len(lines) and lines[k] and not lines[k].startswith(("<!--", "- ", "#")):
        k += 1
    return lines[j:k]


def is_prose_ref(line: str) -> bool:
    """Whether line is a reference to a source printed with a prose
    translation, whose paragraph after it is the prose."""
    return bool((m := REF_RE.match(line)) and "prose" in SOURCES.get(m.group(1), {}))


def prose_paragraphs(lines: list[str]) -> list[tuple[str, list[str]]]:
    """(reference, the paragraph after it) of every reference to a source
    printed with a prose translation."""
    return [(line, paragraph_after(lines, i))
            for i, line in enumerate(lines) if is_prose_ref(line)]


def expand_lines(path: Path, lines: list[str],
                 english: dict[str, list[str]] | None = None) -> list[str]:
    """lines with their references expanded; a prose reference takes its
    English from english (prose_paragraphs of the commentary translated,
    keyed by the quote reference)."""
    out = []
    for i, line in enumerate(lines):
        if m := REF_RE.match(line):
            source, spec, verse = m.groups()
            canticle, canto = canto_of(path, source)
            try:
                out.extend(render(source, parse_spec(spec), verse, canticle, canto))
            except (KeyError, IndexError):
                raise ValueError(f"{path}:{i + 1}: line out of range in {line}")
        elif m := PROSE_REF_RE.match(line):
            key = f"<!-- quote {m.group(1)} {m.group(2)} -->"
            if english is None:
                raise ValueError(f"{path}:{i + 1}: {line} needs the English commentary (-e)")
            if key not in english:
                raise ValueError(f"{path}:{i + 1}: {line}: no {key} in the English commentary")
            out.extend(english[key])
        else:
            out.append(line)
    return out


def collapse_text(path: Path, text: str, quotes: list[tuple[str, str | None]],
                  report=True) -> str:
    # split, not splitlines: a file without a final newline is kept so
    return "\n".join(collapse_lines(path, text.split("\n"), quotes, report))


def expand_text(path: Path, text: str, english: Path | None = None) -> str:
    """text with its references expanded; with english (the commentary
    translated in text), its prose references too (expand_lines)."""
    paragraphs = None
    if english is not None:
        paragraphs = dict(prose_paragraphs(english.read_text(encoding="utf-8").split("\n")))
    return "\n".join(expand_lines(path, text.split("\n"), paragraphs))


def parse_quote(arg: str) -> tuple[str, str | None]:
    source, _, verse = arg.partition(":")
    if source not in SOURCES:
        raise argparse.ArgumentTypeError(f"unknown source {source}")
    return source, verse or None


def commentaries(dirs: list[Path]) -> list[tuple[Path, Path]]:
    """(directory, path) of every commentary under the directories."""
    return [(d, path) for d in dirs for path in sorted(d.rglob("*.md"))
            if PATH_RE.search(path.as_posix()) or TEXT_NAME_RE.search(path.name)]


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[1])
    parser.add_argument("command", choices=["collapse", "expand", "check"])
    parser.add_argument("-d", "--dir", dest="dirs", action="append", type=Path,
                        required=True, metavar="DIR",
                        help="Directory of commentaries (repeatable)")
    parser.add_argument("-q", "--quote", dest="quotes", action="append", type=parse_quote,
                        metavar="SOURCE[:VERSE]",
                        help="A source quoted, with the directory of verse/ holding "
                             "its translation (e.g. it:el/it, en-oelsner); "
                             "repeatable; required by collapse and check")
    parser.add_argument("-o", "--output", type=Path,
                        help="expand: the directory to write to (required)")
    parser.add_argument("-e", "--english", type=Path, metavar="DIR",
                        help="expand: the directory of the commentaries translated "
                             "(e.g. grammar/en/en-oelsner), whose English prose the "
                             "prose references take")
    parser.add_argument("-n", "--dry-run", action="store_true",
                        help="collapse: report without writing")
    args = parser.parse_args()
    if args.command != "expand" and not args.quotes:
        parser.error(f"{args.command} needs -q")
    if args.command == "expand" and not args.output:
        parser.error("expand needs -o")
    if args.english and (args.command != "expand" or len(args.dirs) != 1):
        parser.error("-e is for expand, with one -d")

    paths = commentaries(args.dirs)
    if not paths:
        parser.error("no commentaries found under the given directories")
    changed = failed = 0
    for base, path in paths:
        text = path.read_text(encoding="utf-8")
        if args.command == "expand":
            out = args.output / path.relative_to(base)
            out.parent.mkdir(parents=True, exist_ok=True)
            english = args.english / path.relative_to(base) if args.english else None
            out.write_text(expand_text(path, text, english), encoding="utf-8")
            changed += 1
            continue
        expanded = expand_text(path, text)
        collapsed = collapse_text(path, expanded, args.quotes,
                                  report=args.command == "collapse")
        if expand_text(path, collapsed) != expanded:
            print(f"{path}: expanding the collapsed file does not give it back",
                  file=sys.stderr)
            failed += 1
            continue
        if args.command == "check":
            if collapsed != text:
                print(f"{path}: not collapsed as it would be")
                failed += 1
            continue
        if collapsed != text:
            changed += 1
            if not args.dry_run:
                path.write_text(collapsed, encoding="utf-8")
    verb = {"expand": "expanded", "collapse": "would change" if args.dry_run
            else "collapsed", "check": "failed"}[args.command]
    count = failed if args.command == "check" else changed
    print(f"{count} file(s) {verb} out of {len(paths)}"
          + (f", {failed} failed" if failed and args.command == "collapse" else ""))
    if failed:
        sys.exit(1)


if __name__ == "__main__":
    main()
