"""
Normalize the Japanese commentaries of ja/<source>/ in place, outside the
words in italics (`*…*`) and the English in double quotation marks (“…”),
and leaving alone the quote references and the paragraph after a prose
reference (`<!-- prose en-oelsner 1-3 -->`, the Japanese of the English prose):

- the labels of a form are put in the Japanese order of their terms: gender,
  number, case for a noun or adjective (男性単数主格); voice, mood, tense,
  person, gender, number, case for a verb, a participle, or a pronoun
  (能動態直説法完了3人称単数, 完了男性単数対格, 3人称複数属格);
- a single ellipsis 「…」 becomes 「……」.

With -n, only the counts are printed.
"""

import argparse
import re
from pathlib import Path

GENDER = ["男性", "女性", "中性"]
NUMBER = ["単数", "複数", "双数"]
CASE = ["主格", "属格", "与格", "対格", "奪格", "呼格"]
VOICE = ["能動態", "受動態", "中動態"]
MOOD = ["直説法", "接続法", "希求法", "命令法", "条件法"]
TENSE = ["未来完了", "過去完了", "未完了過去", "遠過去", "現在", "未来", "完了", "アオリスト"]
PERSON = ["1人称", "2人称", "3人称"]

NOMINAL = [GENDER, NUMBER, CASE]
VERBAL = [VOICE, MOOD, TENSE, PERSON, GENDER, NUMBER, CASE]

TERM = "|".join(sorted(map(re.escape, GENDER + NUMBER + CASE + VOICE + MOOD + TENSE + PERSON),
                       key=len, reverse=True))
RUN = re.compile(f"(?:{TERM}){{2,}}")
ONE = re.compile(TERM)
KEEP = re.compile(r"(\*[^*\n]+\*|“[^”\n]*”)")
ELLIPSIS = re.compile(r"(?<!…)…(?!…)")
# A reference to the English prose, followed by its Japanese (translate_ja.py)
PROSE_REF = re.compile(r"^<!-- prose ")


def order(terms):
    """The terms sorted by their group, in the Japanese order."""
    verbal = any(t in VOICE + MOOD + TENSE + PERSON for t in terms)
    groups = VERBAL if verbal else NOMINAL
    return sorted(terms, key=lambda t: next(i for i, g in enumerate(groups) if t in g))


def fix_text(text, counts):
    def fix_run(m):
        new = "".join(order(ONE.findall(m.group())))
        if new != m.group():
            counts["terms"] += 1
        return new

    text = RUN.sub(fix_run, text)
    counts["ellipsis"] += len(ELLIPSIS.findall(text))
    return ELLIPSIS.sub("……", text)


def fix_line(line, counts):
    if line.startswith("<!--"):
        return line
    parts = KEEP.split(line)
    for i in range(0, len(parts), 2):
        parts[i] = fix_text(parts[i], counts)
    return "".join(parts)


def main():
    parser = argparse.ArgumentParser(description=__doc__.strip().splitlines()[0])
    parser.add_argument("paths", nargs="+", type=Path,
                        help="Markdown files, or directories (searched recursively)")
    parser.add_argument("-n", "--dry-run", action="store_true",
                        help="only print the counts")
    args = parser.parse_args()

    files = []
    for p in args.paths:
        files += sorted(p.rglob("*.md")) if p.is_dir() else [p]
    total = {"terms": 0, "ellipsis": 0, "files": 0}
    for path in files:
        counts = {"terms": 0, "ellipsis": 0}
        old = path.read_text(encoding="utf-8")
        rows, prose = [], None  # "ref": after a prose reference, "text": in its Japanese
        for line in old.splitlines(keepends=True):
            if PROSE_REF.match(line):
                prose = "ref"
            elif not line.strip():
                prose = None if prose == "text" else prose
            elif prose and not line.startswith(("<!--", "- ", "#")):
                prose = "text"
                rows.append(line)  # the prose, up to the next blank line
                continue
            else:
                prose = None
            rows.append(fix_line(line, counts))
        new = "".join(rows)
        if new != old:
            total["files"] += 1
            if not args.dry_run:
                path.write_text(new, encoding="utf-8")
            print(f"{path}: {counts['terms']} labels, {counts['ellipsis']} ellipses")
        total["terms"] += counts["terms"]
        total["ellipsis"] += counts["ellipsis"]
    verb = "to change" if args.dry_run else "changed"
    print(f"{total['files']} file(s) {verb}: {total['terms']} labels, {total['ellipsis']} ellipses")


if __name__ == "__main__":
    main()
