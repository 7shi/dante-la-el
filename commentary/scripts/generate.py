"""
Explain a canto of the Divina Commedia in a target language, quoting the
line-by-line translation of verse/<lang>/it/.
The Italian of dante_corpus, every line with its number and followed by its
translation, is sent as its own message, followed by the instructions in
PROMPT. The translation must be complete (one line per line of the Italian,
see verse/scripts/translate.py); a canto with lines missing is skipped. The
commentary is saved as <dir>/<canticle>/<NN>.md, and its quote blocks are
then rebuilt from the Italian and the translation (fix_quote_blocks.py), so
that they quote both exactly, and written as references to their lines
(quote_refs.py, `<!-- quote it 1-3 verse=el/it -->`). An existing commentary
is left as it is.
"""

import argparse
import sys
from pathlib import Path

from dante_corpus.api import CANTO_SPEC_HELP, check_canto_spec, select_cantos
from llm7shi import Client
from llm7shi.usage import append_usage, find_usage_file, print_today_totals

# The scripts of the line translations
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "verse" / "scripts"))

from fix_quote_blocks import normalize_file  # noqa: E402
from quote_refs import collapse_text  # noqa: E402
from source import source_lines  # noqa: E402
from translate import CANTICLE_NAMES, LANGUAGES  # noqa: E402

VERSE_DIR = Path(__file__).resolve().parents[2] / "verse"

PROMPT = """
Read the attached Italian text of canto {number} of Dante's Divine Comedy, {canticle}, each line followed by its translation into {lang} in parentheses, and write an article in Markdown, in {lang}, that explains its allegory and background.

- Give a heading to each scene or theme, and under each heading quote the lines that form the core of that passage. Aim for about ten headings.
- Quote each line as `> line-number original`, followed on the next line by `> (translation)`, copying the original and the translation attached; do not translate the lines anew.
- Put consecutive lines together in a single quote block, separated by lines containing only `>`. Do not open a separate block for each line.
- After each quote, explain the allegory and background of those lines in prose.
- Quote only the lines you actually discuss. There is no need to quote every line.
- Even under one heading, alternate quotes and prose for each point you discuss. Do not quote the whole range of a heading first and then discuss it.
- End with a section headed `## {closing} — <a title summing up the content>`, briefly summing up what the canto as a whole means.
- Write the whole article in {lang}.{note}
""".strip()

# Set the path only when usage should be recorded
USAGE_PATH = None


def canto_text(lines, translations: list[str]) -> str:
    """Every line of the Italian with its number, followed by its translation."""
    return "\n".join(
        f"{line.no} {line.text}\n({trans})" for line, trans in zip(lines, translations)
    )


def generate(client: Client, canticle: str, canto: int, args: argparse.Namespace) -> bool:
    """Write <dir>/<canticle>/<NN>.md; False if the translation is not complete."""
    out_path = args.dir / canticle / f"{canto:02d}.md"
    if out_path.exists():
        print(f"Skipped (already exists): {out_path}")
        return True
    lines = source_lines("it", canticle, canto)
    trans_path = args.translations / canticle / f"{canto:02d}.txt"
    translations = trans_path.read_text().splitlines() if trans_path.exists() else []
    if len(translations) != len(lines) or not all(translations):
        print(f"{trans_path}: not one translation per line of the Italian, skipped "
              f"(make generate in verse/ first)", file=sys.stderr)
        return False

    language = LANGUAGES[args.lang_code]
    note = language.get("note", "")
    prompt = PROMPT.format(
        canticle=CANTICLE_NAMES[canticle], number=canto, lang=language["name"],
        closing=language["closing"], note=f" {note}" if note else "",
    )
    response = client([canto_text(lines, translations), prompt])
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(response.text)
    print(f"\nSaved to {out_path}")
    if normalize_file(out_path, "it", args.translations, dry_run=False):
        print(f"Rebuilt the quote blocks of {out_path}")
    verse = args.translations.resolve().relative_to(VERSE_DIR).as_posix()
    out_path.write_text(collapse_text(out_path, out_path.read_text(), [("it", verse)]))
    return True


def main():
    global USAGE_PATH
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "canticle",
        choices=list(CANTICLE_NAMES),
        help="Canticle name: inferno, purgatorio, or paradiso",
    )
    parser.add_argument(
        "-c", "--canto",
        help=CANTO_SPEC_HELP,
    )
    parser.add_argument(
        "-m", "--model",
        required=True,
        help="Model name with optional vendor prefix (e.g. gpt-6.2-astra)",
    )
    parser.add_argument(
        "-l", "--lang-code",
        required=True,
        choices=list(LANGUAGES),
        help="Language code of the target language (e.g. el)",
    )
    parser.add_argument(
        "-d", "--dir",
        type=Path,
        required=True,
        help="Output directory holding <canticle>/<NN>.md (e.g. el)",
    )
    parser.add_argument(
        "-t", "--translations",
        type=Path,
        help="Directory holding the translations <canticle>/<NN>.txt "
             "(default: verse/<lang>/it/)",
    )
    parser.add_argument(
        "--no-think",
        action="store_true",
        help="Disable thinking output (include_thoughts=False)",
    )
    parser.add_argument(
        "--save-usage",
        action="store_true",
        help="Record usage regardless of model name",
    )
    args = parser.parse_args()

    if err := check_canto_spec([args.canticle], args.canto):
        parser.error(err)
    if args.translations is None:
        args.translations = VERSE_DIR / args.lang_code / "it"

    if args.model.startswith(("openai:", "gpt-")) or args.save_usage:
        USAGE_PATH = find_usage_file()

    client = Client(
        model=args.model,
        include_thoughts=not args.no_think,
        show_params=False,
        keep_history=False,
        show_usage=True,
    )

    skipped = []
    try:
        for canto in select_cantos(args.canticle, args.canto):
            if not generate(client, args.canticle, canto, args):
                skipped.append(canto)
    finally:
        # Record silently so an interrupted run still logs what it consumed;
        # the report below is printed only on normal completion
        if client.usages and USAGE_PATH is not None:
            append_usage(sum(client.usages), args.model, USAGE_PATH)

    if client.usages:
        print(f"\n--- Total Usage ---\n{sum(client.usages)}")
        if USAGE_PATH is not None:
            print()
            print_today_totals(USAGE_PATH, models=[args.model])
    if skipped:
        print(f"\nskipped (translation not complete): {skipped}", file=sys.stderr)


if __name__ == "__main__":
    main()
