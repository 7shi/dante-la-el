"""
What the scripts of glossary/ read, canto by canto: the verse and the
annotations of dante-corpus, and beside each verse the printed witnesses of
this repository.

- english: the paragraph of the Temple Classics that renders the tercet
  (Carlyle revised by Oelsner, Okey, Wicksteed), printed one paragraph per
  tercet facing the Italian. On the few spreads where the paragraphs are not as
  many as the tercets, every tercet gets the English of the whole spread.
- notes: the paragraphs of the canto's `## Notes`, by the verses they cite
- latin: the line of Serravalle's Latin verse

analysis() gives what dante-corpus annotates on a word in one verse.

The population is never counted here on its own: attested() is
dante_corpus.glossary.Attested over all the cantos, and the lemmas of a token
are those of dante_corpus.glossary.content_lemmas.
"""

import re
import sys
from collections import defaultdict
from dataclasses import dataclass, field
from functools import cache
from pathlib import Path

import dante_corpus as dc
from dante_corpus.glossary import Attested, content_lemmas

ROOT = Path(__file__).resolve().parents[2]
GLOSSARY = ROOT / "glossary"
EVIDENCE = GLOSSARY / "evidence"
BUILD = GLOSSARY / "build"
sys.path.insert(0, str(ROOT / "verse" / "scripts"))
sys.path.insert(0, str(ROOT / "editions" / "scripts"))
import source  # noqa: E402

TEMPLE = {"inferno": "en-oelsner", "purgatorio": "en-purgatorio", "paradiso": "en-paradiso"}
ABBREVIATIONS = {"inferno": "Inf.", "purgatorio": "Purg.", "paradiso": "Par."}
CANTICLES = {short: canticle for canticle, short in ABBREVIATIONS.items()}

# A place in the poem: (canticle, canto, line)
Place = tuple[str, int, int]


def cite(place: Place) -> str:
    """`Inf. 1:32`"""
    return f"{ABBREVIATIONS[place[0]]} {place[1]}:{place[2]}"


def parse_cite(text: str) -> Place:
    short, reference = text.split(" ")
    canto, line = reference.split(":")
    return CANTICLES[short], int(canto), int(line)


@dataclass
class Page:
    """One canto with its witnesses, every dict keyed by the line number."""
    canticle: str
    number: int
    canto: object
    lines: dict[int, str]
    temple: dict[int, str]                      # Oelsner's Italian
    english: dict[int, str] = field(default_factory=dict)
    notes: list[tuple[int, int, str]] = field(default_factory=list)
    latin: dict[int, str] = field(default_factory=dict)

    def notes_on(self, line: int) -> list[str]:
        return [text for start, end, text in self.notes if start <= line <= end]


# The verses a note opens with: `38-40.`, `13, 14.`, `28-30, 40-42.`, `58 *sqq.*`, `17\.`
NOTE_RE = re.compile(r"^\(?(\d+(?:\s*[-–,&]\s*\d+)*)(\s*\*?sqq?)?")


def note_ranges(opening: re.Match) -> list[tuple[int, int]]:
    ranges = []
    for part in re.split(r"\s*[,&]\s*", opening.group(1)):
        numbers = [int(n) for n in re.split(r"\s*[-–]\s*", part)]
        start, end = numbers[0], numbers[-1]
        if end < start:  # `133-5`
            digits = len(str(end))
            end = start - start % 10**digits + end
        ranges.append((start, end + (5 if opening.group(2) else 0)))
    return ranges


def read_notes(path: Path) -> list[tuple[int, int, str]]:
    """(first verse, last verse, text) of every note; one that opens without a
    number goes on with the verses of the note before it."""
    text = path.read_text()
    if "\n## Notes\n" not in text:
        return []
    notes: list[tuple[int, int, str]] = []
    ranges: list[tuple[int, int]] = []
    for paragraph in re.split(r"\n\s*\n", text.split("\n## Notes\n")[1]):
        paragraph = " ".join(source.COMMENT_RE.sub("", paragraph).split())
        if not paragraph or paragraph.startswith("#"):
            continue
        if match := NOTE_RE.match(paragraph):
            ranges = note_ranges(match)
        notes += [(start, end, paragraph) for start, end in ranges]
    return notes


def read_english(canto: int, temple: str, last: int) -> dict[int, str]:
    lines, italian, english_pages = source.read_oelsner(canto, temple)
    closing = lines[-1].no
    result: dict[int, str] = {}
    for page, verse in italian.items():
        firsts = [line.no for line in verse if line.no % 3 == 1 and line.no != closing]
        paragraphs = english_pages.get(page + 1, [])
        for index, first in enumerate(firsts):
            text = paragraphs[index] if len(paragraphs) == len(firsts) else " ".join(paragraphs)
            end = last if first + 3 >= last else first + 2
            result.update(dict.fromkeys(range(first, end + 1), text))
    return result


@cache
def page(canticle: str, number: int) -> Page:
    canto = dc.canto(canticle, number)
    temple = TEMPLE[canticle]
    path = source.text_path(temple, number)
    lines = {line.no: line.text for line in canto.lines()}
    return Page(
        canticle, number, canto, lines,
        temple={line.no: line.text for line in source.oelsner_lines(number, temple)},
        english=read_english(number, temple, len(lines)),
        notes=read_notes(path),
        latin={line.no: line.text for line in source.la_lines(canticle, number, "la")},
    )


@cache
def pages() -> tuple[Page, ...]:
    return tuple(page(canticle, number) for canticle in dc.canticles()
                 for number in dc.cantos(canticle))


@cache
def attested() -> Attested:
    result = Attested()
    for p in pages():
        result.add(p.canto)
    return result



# Dependents that show how a verb is used: whom, to whom, reflexive
VERB_DEPENDENTS = ("nsubj", "nsubj:pass", "obj", "iobj", "expl", "xcomp", "ccomp", "obl")


def analysis(place: Place, key: tuple[str, str]) -> list[str]:
    """For every token of the verse with the lemma and part of speech: its form,
    features, relation to its head, and, for a verb, its main dependents."""
    canticle, number, line = place
    canto = page(canticle, number).canto
    morph, dep = canto.morph(), canto.dep()
    rows = []
    for index, row in enumerate(morph[line]):
        if key not in content_lemmas(row):
            continue
        parts = [row.pos if row.lemma == key[0] else f"{row.pos} ({row.lemma})"]
        parts += [value for value in (row.gender, row.number, row.person and f"person {row.person}",
                                      row.tense, row.mood, row.note) if value]
        node = dep[line][index]
        if node.head_line:
            parts.append(f"{node.deprel} of “{morph[node.head_line][node.head_token - 1].word}”")
        if key[1] == "verb":
            parts += [f"{other.deprel} “{other.word}”"
                      for no in range(max(1, line - 3), min(len(dep), line + 3) + 1) for other in dep[no]
                      if (other.head_line, other.head_token) == (line, node.token)
                      and other.deprel in VERB_DEPENDENTS]
        rows.append(f"{row.word}: {', '.join(parts)}")
    return rows


def read_tsv(path: Path) -> list[dict[str, str]]:
    header, *rows = path.read_text().removesuffix("\n").split("\n")
    names = header.split("\t")
    return [dict(zip(names, row.split("\t"), strict=True)) for row in rows]



@cache
def warnings() -> dict[Place, list[str]]:
    """For the prompts: the verses whose printed English may render another
    Italian word than that of dante-corpus (variants.tsv)."""
    result = defaultdict(list)
    for v in read_tsv(GLOSSARY / "variants.tsv"):
        if v["english"]:
            pairs = list(zip(v["corpus_words"].split(" | "), v["witness_words"].split(" | "), strict=True))
            moved = {a for a, b in pairs if b == "-"} & {b for a, b in pairs if a == "-"}
            changes = [f"adds “{b}”" if a == "-" else f"lacks “{a}”" if b == "-" else f"has “{b}” for “{a}”"
                       for a, b in pairs if not (moved & {a, b} and "-" in (a, b))]
            warning = "the Italian the English follows " + ", ".join(changes)
            place = (v["canticle"], int(v["canto"]), int(v["line"]))
            if changes and warning not in result[place]:
                result[place].append(warning)
    return dict(result)


def write_tsv(path: Path, columns, rows) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    out = ["\t".join(columns)]
    out += ["\t".join(str(row[c]) for c in columns) if isinstance(row, dict)
            else "\t".join(map(str, row)) for row in rows]
    path.write_text("\n".join(out) + "\n")
