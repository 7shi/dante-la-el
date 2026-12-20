"""Write the verse of the cantos of translations/ as references to its lines, and expand them back.

The verse of a canto is the line-by-line translation of verse/, which is the reference; the
files of translations/ hold `<!-- verse N-M -->` in its place, and the verse is put in when
they are expanded, in the layout of the text translated:

- grc (Musurus's Greek Inferno, translations/<lang>/grc/NNN-canto-NN.md): N-M are line
  numbers; line n is line n of verse/<lang>/grc/inferno/NN.txt, with the number and the
  line-end backslash of line n of texts/grc. A run of lines is cut where the text has a page
  comment, as texts/grc is.
- la (Serravalle's Latin, translations/<lang>/la/NNN-<canticle>-canto-NN.md): N-M are tercet
  numbers, as `la_prose.py split` writes them; tercet n is a paragraph with the lines of the
  Latin tercet n of texts/la (its number before the first line, `&emsp;` before the others,
  a backslash after all but the last), taken from verse/<lang>/la-la/<canticle>/NN.txt. The
  Italian tercets are not put in.

The other files (title pages, prologue, contents, the end) are kept as they are.

collapse: replace the verse of every canto with references. A file whose verse differs
from verse/ is reported and left as it is, unless --force is given (verse/ is the
reference: a fix is made there first).

expand: write every file under -o with its references expanded.

check: report the files that are not collapsed, or whose expansion would not collapse to
them again.
"""

import argparse
import re
import sys
from functools import cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "verse" / "scripts"))
from source import END_MARKS, GRC_DIR, fixed, la_tercets  # noqa: E402

VERSE_DIR = ROOT / "verse"
REF_RE = re.compile(r"^<!-- verse (\d+)-(\d+) -->$")
GRC_NAME_RE = re.compile(r"-canto-(\d+)\.md$")
LA_NAME_RE = re.compile(r"-(inferno|purgatorio|paradiso)-canto-(\d+)\.md$")
NUMBER_RE = re.compile(r"\s+\d+$")
TERCET_RE = re.compile(r"^(\d{1,2}) ")


def grc_positions(rows: list[str]) -> list[int]:
    """The indexes of the verse lines of a canto in the layout of texts/grc: every
    line after the heading and the argument but comments and the end mark."""
    positions = []
    heading = argument = False
    for i, raw in enumerate(rows):
        text = raw.rstrip("\\").strip()
        if not text or text.startswith("<!--"):
            continue
        if not heading:
            heading = text.startswith("# ")
            continue
        if not argument:
            argument = True  # the first paragraph after the heading
            continue
        if text in END_MARKS:
            continue
        positions.append(i)
    return positions


@cache
def grc_layout(canto: int) -> list[tuple[str, bool]]:
    """(number, backslash) of every verse line of a canto of texts/grc: the number
    printed at its end, with its space ("" if none), and whether it ends with a backslash."""
    (path,) = GRC_DIR.glob(f"*-canto-{canto:02d}.md")
    rows = fixed(path.read_text()).split("\n")
    layout = []
    for i in grc_positions(rows):
        text = rows[i].removesuffix("\\")
        m = NUMBER_RE.search(text)
        layout.append((m.group(0) if m else "", rows[i].endswith("\\")))
    return layout


@cache
def verse_lines(lang: str, source: str, canticle: str, canto: int) -> list[str]:
    path = VERSE_DIR / lang / source / canticle / f"{canto:02d}.txt"
    return path.read_text(encoding="utf-8").splitlines()


def grc_expand(lang: str, canto: int, first: int, last: int) -> list[str]:
    layout = grc_layout(canto)
    texts = verse_lines(lang, "grc", "inferno", canto)
    return [texts[n - 1] + layout[n - 1][0] + ("\\" if layout[n - 1][1] else "")
            for n in range(first, last + 1)]


def grc_collapse(rows: list[str]) -> list[str]:
    positions = set(grc_positions(rows))
    out, i, n = [], 0, 0
    while i < len(rows):
        if i in positions:
            first = n + 1
            while i in positions:
                i += 1
                n += 1
            out.append(f"<!-- verse {first}-{n} -->")
        else:
            out.append(rows[i])
            i += 1
    return out


def la_expand(lang: str, canticle: str, canto: int, first: int, last: int) -> list[str]:
    tercets = la_tercets(canticle, canto, "la")
    texts = verse_lines(lang, "la-la", canticle, canto)
    out = []
    for n in range(first, last + 1):
        if out:
            out.append("")
        lines = tercets[n - 1]
        for k, line in enumerate(lines):
            text = texts[line.no - 1]
            out.append((f"{n} " if k == 0 else "&emsp;") + text
                       + ("\\" if k < len(lines) - 1 else ""))
    return out


def la_tercet_at(rows: list[str], i: int) -> tuple[int, int] | None:
    """(tercet number, index after it) of a tercet paragraph starting at rows[i]."""
    if (i > 0 and rows[i - 1].strip()) or not (m := TERCET_RE.match(rows[i])):
        return None
    j = i
    while j < len(rows) and rows[j].endswith("\\"):
        j += 1
    if j - i < 2:  # a tercet has three or four lines (a paragraph may open with a number)
        return None
    if j >= len(rows) or not rows[j].strip() or (j + 1 < len(rows) and rows[j + 1].strip()):
        return None
    if any(not row.startswith("&emsp;") for row in rows[i + 1:j + 1]):
        return None
    return int(m.group(1)), j + 1


def la_collapse(rows: list[str]) -> list[str]:
    out, i = [], 0
    while i < len(rows):
        if found := la_tercet_at(rows, i):
            first = last = found[0]
            i = found[1]
            # the next tercet after one blank line belongs to the same run
            while i + 1 < len(rows) and not rows[i].strip() \
                    and (more := la_tercet_at(rows, i + 1)) and more[0] == last + 1:
                last, i = more
            out.append(f"<!-- verse {first}-{last} -->")
        else:
            out.append(rows[i])
            i += 1
    return out


def canto_of(path: Path) -> tuple[str, str, int] | None:
    """(source, canticle, canto) of a canto of translations/<lang>/<source>/, or None."""
    source = path.parent.name
    if source == "la" and (m := LA_NAME_RE.search(path.name)):
        return source, m.group(1), int(m.group(2))
    if source == "grc" and (m := GRC_NAME_RE.search(path.name)):
        return source, "inferno", int(m.group(1))
    return None


def expand_text(path: Path, text: str) -> str:
    if not (where := canto_of(path)):
        return text
    source, canticle, canto = where
    lang = path.parent.parent.name
    out = []
    for row in text.split("\n"):
        if m := REF_RE.match(row):
            first, last = int(m.group(1)), int(m.group(2))
            if source == "grc":
                out.extend(grc_expand(lang, canto, first, last))
            else:
                out.extend(la_expand(lang, canticle, canto, first, last))
        else:
            out.append(row)
    return "\n".join(out)


def collapse_text(path: Path, text: str) -> str:
    if not (where := canto_of(path)):
        return text
    rows = text.split("\n")
    return "\n".join(grc_collapse(rows) if where[0] == "grc" else la_collapse(rows))


def files(dirs: list[Path]) -> list[tuple[Path, Path]]:
    return [(d, path) for d in dirs for path in sorted(d.glob("*.md"))]


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("command", choices=["collapse", "expand", "check"])
    parser.add_argument("-d", "--dir", dest="dirs", action="append", type=Path,
                        required=True, metavar="DIR",
                        help="A directory translations/<lang>/<grc|la>/ (repeatable)")
    parser.add_argument("-o", "--output", type=Path,
                        help="expand: the directory to write to, as <output>/<lang>/<source>/")
    parser.add_argument("-n", "--dry-run", action="store_true",
                        help="collapse: report without writing")
    parser.add_argument("--force", action="store_true",
                        help="collapse: also a file whose verse differs from verse/")
    args = parser.parse_args()
    if args.command == "expand" and not args.output:
        parser.error("expand needs -o")

    count = failed = 0
    for base, path in files(args.dirs):
        text = path.read_text(encoding="utf-8")
        lang_source = Path(base.resolve().parent.name) / base.resolve().name
        if args.command == "expand":
            out = args.output / lang_source / path.name
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(expand_text(path, text), encoding="utf-8")
            count += 1
            continue
        if not canto_of(path):
            continue
        if args.command == "check":
            expanded = expand_text(path, text)
            if collapse_text(path, expanded) != text or not re.search(REF_RE.pattern, text, re.M):
                print(f"{path}: not collapsed, or not given back by expanding it")
                failed += 1
            continue
        collapsed = collapse_text(path, text)
        if collapsed == text:
            continue
        if expand_text(path, collapsed) != text:
            print(f"{path}: the verse differs from verse/"
                  + ("; collapsed (--force)" if args.force else "; left as it is"),
                  file=sys.stderr)
            failed += 1
            if not args.force:
                continue
        count += 1
        if not args.dry_run:
            path.write_text(collapsed, encoding="utf-8")
    if args.command == "check":
        print(f"{failed} file(s) failed")
    else:
        verb = "expanded" if args.command == "expand" else \
            "would change" if args.dry_run else "collapsed"
        print(f"{count} file(s) {verb}"
              + (f", {failed} differ from verse/" if failed else ""))
    if failed and args.command == "check":
        sys.exit(1)


if __name__ == "__main__":
    main()
