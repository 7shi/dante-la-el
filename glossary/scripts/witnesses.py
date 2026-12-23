"""
Everything the printed editions of this repository say on a verse, side by side.
No model is called.

- show PLACE… : the verse, its annotations, and the witnesses (`Inf. 15:65`)
- word LEMMA POS : the same for the verses of a word

The witnesses: the Temple Classics and Carlyle 1889 (English and notes), and
Serravalle's Latin verse and commentary; with --greek also Musurus.
Serravalle comments on a group of tercets after it, without verse numbers. Of the
commentary on the group, the passages that share the most words with the Latin and
the Italian of the verse are shown; --all shows all of it.
"""

import argparse
import re
import sys
from collections import Counter
from functools import cache

from sources import EVIDENCE, analysis, cite, page, parse_cite, read_tsv, source, warnings

SPLIT_RE = re.compile(r"(?<=[.?!:;]) +(?=[*A-ZÀ-Ý])")
MARK_RE = re.compile(r"\{\{([^{}]*)\}\}")


def stems(text: str) -> set[str]:
    """The words without their endings, for Latin and Italian alike."""
    return {word[:max(4, len(word) - 2)] for word in re.findall(r"[^\W\d_]+", text.lower()) if len(word) > 3}


@cache
def commentary(canticle: str, canto: int) -> list[tuple[int, int, list[str]]]:
    """(first verse, last verse, passages) of every group of tercets."""
    (path,) = source.LA_DIR.glob(f"*-{canticle}-canto-{canto:02d}.md")
    tercets = source.la_tercets(canticle, canto, "la")
    groups: list[tuple[int, int, list[str]]] = []
    prose: list[str] = []
    first = last = 0

    def close():
        if first and prose:
            groups.append((tercets[first - 1][0].no, tercets[last - 1][-1].no, SPLIT_RE.split(" ".join(prose))))

    for paragraph in re.split(r"\n\s*\n", source.fixed(path.read_text())):
        rows = [row for row in paragraph.strip("\n").splitlines() if row.strip() and not row.startswith("<!--")]
        if not rows or rows[0].startswith("#") or re.match(r"\(\d+\) ", rows[0]):
            continue
        match = source.TERCET_RE.match(rows[0])
        if (match and all(row.endswith("\\") for row in rows[:-1])
                and all(len(row) <= source.MAX_LA_VERSE for row in rows)):
            number = int(match[1])
            if prose or not first:
                close()
                prose, first = [], number
            last = number
        elif first:
            prose.append(" ".join(rows))
    close()
    return groups


def comments_on(canticle: str, canto: int, line: int, size: int = 3, word: str = "") -> list[str]:
    """The passages of Serravalle that are nearest to the verse, first those that
    have `word` itself."""
    p = page(canticle, canto)
    wanted = stems(f"{p.latin.get(line, '')} {p.lines[line]}")
    for first, last, passages in commentary(canticle, canto):
        if first <= line <= last:
            known = Counter(stem for passage in passages for stem in stems(passage))
            scores = [sum(1 / known[stem] for stem in stems(passage) & wanted) for passage in passages]
            if word:
                scores = [score + 2 * bool(re.search(rf"\b{re.escape(word)}\b", passage, re.I))
                          for score, passage in zip(scores, passages)]
            if not size:
                return passages
            best = sorted(range(len(passages)), key=lambda n: -scores[n])[:size]
            # what follows a passage often explains it
            chosen = {n for n in best if scores[n]} | {n + 1 for n in best[:1] if scores[n] and n + 1 < len(passages)}
            return [passages[n] for n in sorted(chosen)]
    return []


@cache
def carlyle(canto: int) -> tuple[list, dict[int, list[str]]]:
    """The blocks of the English, and the footnotes of every page by its verses."""
    notes: dict[int, list[str]] = {}
    text = source.fixed(source.text_path("en", canto).read_text())
    for number, _, paragraph in source.paragraphs(text):
        if paragraph.startswith("[^"):
            notes.setdefault(number, []).append(" ".join(paragraph.replace("\\\n", " ").split()))
    lines = {}
    for passage, number in zip(source.carlyle_passages(canto), verse_pages(text), strict=True):
        for line in passage.lines:
            lines[line.no] = notes.get(number, [])
    return source.carlyle_blocks(canto), lines


def cut(text: str, size: int) -> str:
    return text if len(text) <= size else text[:size].rsplit(" ", 1)[0] + " …"


def printed_notes(place, wanted, size: int = 600) -> list[str]:
    """The notes of the Temple Classics on the verse and those of Carlyle on its
    page for which wanted(note) is true."""
    canticle, canto, line = place
    notes = [note for note in page(canticle, canto).notes_on(line) if not note.startswith("![") and wanted(note)]
    if canticle == "inferno":
        notes += [note.partition(": ")[2] for note in carlyle(canto)[1].get(line, []) if wanted(note)]
    return [cut(note, size) for note in dict.fromkeys(notes)]


def verse_pages(text: str) -> list[int]:
    return list(dict.fromkeys(number for number, _, paragraph in source.paragraphs(text)
                              if source.verse_block(paragraph)))


def witnesses(place, key=None, greek=False, size=3) -> list[str]:
    canticle, canto, line = place
    p = page(canticle, canto)
    first = line - (line - 1) % 3
    out = [f"## {cite(place)} {p.lines[line]}",
           "Italian: " + " / ".join(p.lines[n] for n in range(first, first + 3) if n in p.lines)]
    if key:
        out += [f"Analysis: {row}" for row in analysis(place, key)]
    out += [f"WARNING: {warning}" for warning in warnings().get(place, [])]
    out.append(f"Temple: {p.english.get(line, '')}")
    out += [f"Temple note: {note}" for note in p.notes_on(line)]
    if canticle == "inferno":
        blocks, notes = carlyle(canto)
        out += [f"Carlyle: {block.english}" for block in blocks if block.start <= line <= block.end]
        out += [f"Carlyle note (same page): {note}" for note in notes.get(line, [])]
        if greek:
            out += [f"Musurus: {row.text}" for row in source.grc_lines(canto) if row.no == line]
    out.append(f"Serravalle: {p.latin.get(line, '')}")
    out += [f"Serravalle's comment: {passage}" for passage in comments_on(canticle, canto, line, size)]
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__.strip().splitlines()[0])
    parser.add_argument("--greek", action="store_true", help="also Musurus")
    parser.add_argument("--all", action="store_true", help="the whole commentary on the group of tercets")
    modes = parser.add_subparsers(dest="mode", required=True)
    modes.add_parser("show").add_argument("places", nargs="+")
    word = modes.add_parser("word")
    word.add_argument("lemma")
    word.add_argument("pos")
    args = parser.parse_args()
    key = None
    if args.mode == "word":
        key = (args.lemma, args.pos)
        found = [row for row in read_tsv(EVIDENCE / "lexicon.tsv") if (row["lemma"], row["pos"]) == key]
        if not found:
            sys.exit(f"not in the poem: {' '.join(key)}")
        places = found[0]["places"].split(", ")
    else:
        places = args.places
    for place in places:
        print("\n".join(witnesses(parse_cite(place), key, args.greek, 0 if args.all else 3)), end="\n\n")


if __name__ == "__main__":
    main()
