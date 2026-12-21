"""
Build build/foreign.tsv from foreign.tsv, the glosses written by hand from the
Temple Classics and Serravalle: `place` (Inf. 31:67), `tokens` (1-5), `lang`,
`gloss_en`, and `source` (what the gloss rests on). The verbatim text of the
tokens is taken from dante-corpus.
"""

import sys

from dante_corpus.entity import expected_span_text
from dante_corpus.glossary import FOREIGN_COLUMNS

from sources import BUILD, CANTICLES, GLOSSARY, attested, page, parse_cite, read_tsv, write_tsv


def main():
    rows, covered = [], set()
    for entry in read_tsv(GLOSSARY / "foreign.tsv"):
        canticle, canto, line = parse_cite(entry["place"])
        start, end = map(int, entry["tokens"].split("-"))
        text = expected_span_text(page(canticle, canto).lines, line, start, line, end)
        if text is None:
            sys.exit(f"{entry['place']}: no tokens {start}-{end}")
        covered |= {(canticle, canto, line, i) for i in range(start, end + 1)}
        rows.append((canticle, canto, line, start, end, text, entry["lang"], entry["gloss_en"]))
    order = list(CANTICLES.values())
    rows.sort(key=lambda r: (order.index(r[0]), *r[1:4]))
    write_tsv(BUILD / "foreign.tsv", FOREIGN_COLUMNS, rows)
    wanted = attested().foreign
    print(f"{len(rows)} spans; FOREIGN tokens covered: {len(wanted & covered)} of {len(wanted)}")


if __name__ == "__main__":
    main()
