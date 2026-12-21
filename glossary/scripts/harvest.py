"""
Collect what the glossary has to cover and where to look it up, without a model.

- all: writes variants.tsv, evidence/entities.tsv, and evidence/lexicon.tsv
- differences: prints every difference in words between the Italian of
  dante-corpus and Oelsner's, from which judge-temple.txt was made by hand

The population comes from dante_corpus.glossary (Attested, content_lemmas); the
script stops if what it lists is not exactly that.
"""

import argparse
import sys
from collections import Counter, defaultdict
from difflib import SequenceMatcher

import dante_corpus as dc
from dante_corpus.glossary import content_lemmas

from sources import (CANTICLES, EVIDENCE, GLOSSARY, ROOT, attested, cite, page, pages,
                     source, write_tsv)
from compare_editions import it_words  # noqa: E402  (editions/scripts)

VARIANT_COLUMNS = ("canticle", "canto", "line", "witness", "corpus_words", "witness_words",
                   "corpus_lemmas", "corpus_text", "witness_text")


def line_differences(rows, text: str):
    """(corpus words, witness words, morph rows of the corpus words) of every
    difference between a line of dante-corpus, given by its morph rows, and
    another edition's, but for word division."""
    words, owners = [], []
    for row in rows:
        for word in it_words(row.word):
            words.append(word)
            owners.append(row)
    other = it_words(text)
    if "".join(words) == "".join(other):
        return
    for op, i1, i2, j1, j2 in SequenceMatcher(None, words, other, autojunk=False).get_opcodes():
        if op != "equal" and "".join(words[i1:i2]) != "".join(other[j1:j2]):
            yield " ".join(words[i1:i2]), " ".join(other[j1:j2]), owners[i1:i2]


def read_judgments(path) -> dict[str, list[tuple[int, int]]]:
    """`label: canto:line canto:line …` rows."""
    result = {}
    for row in path.read_text().splitlines():
        if row and not row.startswith("#"):
            name, places = row.split(": ")
            result[name] = [tuple(map(int, p.split(":"))) for p in places.split()]
    return result


def variants() -> list[tuple]:
    """The lines judged to have another word in Oelsner's Italian
    (judge-temple.txt), and in the Inferno in Carlyle's (`content` of
    editions/judge-it.txt)."""
    judged = [("oelsner", canticle, n, no)
              for canticle, places in read_judgments(GLOSSARY / "judge-temple.txt").items()
              for n, no in places]
    judged += [("carlyle", "inferno", n, no) for n, no in
               read_judgments(ROOT / "editions" / "judge-it.txt")["content"]]
    order = list(CANTICLES.values())
    rows = []
    for witness, canticle, n, no in sorted(judged, key=lambda j: (order.index(j[1]), j[2], j[3], j[0])):
        p = page(canticle, n)
        text = p.temple[no] if witness == "oelsner" else carlyle(n)[no]
        differences = list(line_differences(p.canto.morph()[no], text))
        if not differences:
            sys.exit(f"{witness} {canticle} {n}:{no}: judged a variant, but the words are the same")
        lemmas = dict.fromkeys(f"{lemma} ({pos})" for _, _, owners in differences
                               for row in owners for lemma, pos in content_lemmas(row))
        rows.append((canticle, n, no, witness,
                     " | ".join(a or "-" for a, _, _ in differences),
                     " | ".join(b or "-" for _, b, _ in differences),
                     ", ".join(lemmas), p.lines[no], text))
    return rows


_carlyle: dict[int, dict[int, str]] = {}


def carlyle(canto: int) -> dict[int, str]:
    if canto not in _carlyle:
        _carlyle[canto] = {line.no: line.text for line in source.carlyle_lines(canto)}
    return _carlyle[canto]


def differences(out) -> None:
    for p in pages():
        for no, rows in p.canto.morph().items():
            for a, b, _ in line_differences(rows, p.temple[no]):
                print(f"{cite((p.canticle, p.number, no))}\t{a or '-'} / {b or '-'}", file=out)


def entities() -> list[tuple]:
    places, surfaces = defaultdict(list), defaultdict(Counter)
    for p in pages():
        for m in p.canto.entities():
            key = (m.canonical, m.category)
            places[key].append(cite((p.canticle, p.number, m.start_line)))
            surfaces[key][f"{m.text} [{m.mention_type}]"] += 1
    check(set(places), attested().entities, "entities")
    return [(*key, len(places[key]), ", ".join(dict.fromkeys(places[key])),
             " | ".join(s for s, _ in surfaces[key].most_common())) for key in places]


def lexicon() -> list[tuple]:
    places, forms = defaultdict(list), defaultdict(Counter)
    for p in pages():
        for no, rows in p.canto.morph().items():
            for row in rows:
                for key in content_lemmas(row):
                    places[key].append(cite((p.canticle, p.number, no)))
                    forms[key][row.word.lower().strip("«»‘’“”'.,;:!?()")] += 1
    check(set(places), attested().lemmas, "lemmas")
    return [(*key, len(places[key]), ", ".join(dict.fromkeys(places[key])),
             ", ".join(f for f, _ in forms[key].most_common())) for key in places]


def check(found: set, wanted: set, what: str) -> None:
    if found != wanted:
        sys.exit(f"{what}: {len(found - wanted)} not attested, {len(wanted - found)} missing")
    print(f"{what}: {len(found)}")


def main():
    parser = argparse.ArgumentParser(description=__doc__.strip().splitlines()[0])
    parser.add_argument("mode", choices=["all", "differences"], nargs="?", default="all")
    parser.add_argument("-o", "--output", type=argparse.FileType("w"), default=sys.stdout,
                        help="output of `differences` (default: standard output)")
    args = parser.parse_args()
    if args.mode == "differences":
        return differences(args.output)
    rows = variants()
    write_tsv(GLOSSARY / "variants.tsv", VARIANT_COLUMNS, rows)
    print(f"variants: {len(rows)} in {len({r[:3] for r in rows})} verses")
    write_tsv(EVIDENCE / "entities.tsv",
              ("canonical", "category", "count", "places", "surfaces"), entities())
    write_tsv(EVIDENCE / "lexicon.tsv", ("lemma", "pos", "count", "places", "forms"), lexicon())
    print(f"FOREIGN tokens: {len(attested().foreign)} in {len(dc.canticles())} canticles")


if __name__ == "__main__":
    main()
