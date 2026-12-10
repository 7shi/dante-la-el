"""
Take the verse of a translation of Musurus's Greek Inferno in translations/
(translations/<lang>/grc/, which renders the Greek line for line in the layout
of texts/grc/) out into <dir>/inferno/<NN>.txt, one line per line of the Greek.

The line-by-line translation of verse/ is the reference: a fix is made there
first and copied into the verse of translations/ by hand. With --check,
nothing is written: the lines where the two differ are reported, so that
they can be kept the same. The model is not called.
"""

import argparse
import sys
from pathlib import Path

from dante_corpus.api import CANTO_SPEC_HELP, check_canto_spec, select_cantos
from source import grc_lines, source_lines

TRANSLATIONS_DIR = Path(__file__).resolve().parents[2] / "translations"
CANTICLE = "inferno"


def extract(lang: str, canto: int) -> list[str]:
    """The verse of one canto of translations/<lang>/grc/, checked against
    the line count of the Greek."""
    lines = [line.text for line in grc_lines(canto, TRANSLATIONS_DIR / lang / "grc")]
    count = len(source_lines("grc", CANTICLE, canto))
    if len(lines) != count:
        raise ValueError(f"canto {canto}: {len(lines)} lines, the Greek has {count}")
    if missing := [i for i, text in enumerate(lines, 1) if not text]:
        raise ValueError(f"canto {canto}: empty lines {missing}")
    return lines


def main():
    parser = argparse.ArgumentParser(description=__doc__.strip().splitlines()[0])
    parser.add_argument("-l", "--lang-code", required=True,
                        help="Language of the translation in translations/ (e.g. ja)")
    parser.add_argument("-d", "--dir", type=Path, required=True,
                        help="Directory for <canticle>/<NN>.txt (e.g. ja/grc)")
    parser.add_argument("-c", "--canto", help=CANTO_SPEC_HELP)
    parser.add_argument("--check", action="store_true",
                        help="Report the lines that differ from <dir>, without writing")
    args = parser.parse_args()
    if err := check_canto_spec([CANTICLE], args.canto):
        parser.error(err)

    written = differ = 0
    for canto in select_cantos(CANTICLE, args.canto):
        lines = extract(args.lang_code, canto)
        path = args.dir / CANTICLE / f"{canto:02d}.txt"
        content = "\n".join(lines) + "\n"
        if args.check:
            saved = path.read_text().splitlines() if path.exists() else []
            if saved == lines:
                continue
            if len(saved) != len(lines):
                print(f"{path}: {len(saved)} lines, translations/ has {len(lines)}")
            for no, (a, b) in enumerate(zip(saved, lines), 1):
                if a != b:
                    print(f"{path}:{no}\n  - {a}\n  + {b}")
            differ += 1
        elif not path.exists() or path.read_text() != content:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content)
            print(f"Wrote {path}")
            written += 1
    if args.check:
        print(f"\n{differ} canto(s) differ")
        sys.exit(1 if differ else 0)
    print(f"\n{written} file(s) written")


if __name__ == "__main__":
    main()
