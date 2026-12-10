# Done

The commentaries of [PLAN.md](PLAN.md) that are done.

## el, eo, en

The scripts were copied from [dante-commentary](https://github.com/7shi/dante-commentary) (as of commit `cf5a3ab`), a prototype that generates the same kind of commentary in Japanese, written so that a translation consistent with the commentary could be made, and adapted here. They generated, for each canto, the commentary from the Italian of dante-corpus, and with it the translation of every line: the lines the commentary quoted seeded the translation, and the model filled in the rest. The quote blocks were then rebuilt from dante-corpus and the translation (`fix_quote_blocks.py`), the quote marks of the translations checked (`check_quotes.py`), and the translations checked line by line by the model (`check_lines.py`), with the fixes reviewed and applied, and the commentaries synced with them again. All with `gpt-6-astra`:

- `el/`: Modern Greek, all 100 cantos (2026-11-03–04, aligned line by line again 2026-11-08).
- `eo/`: Esperanto, all 100 cantos (2026-11-05–08).
- `en/`: English, all 100 cantos (2026-11-10–12; four rounds of line-by-line checks).

The same scripts then made line-by-line translations without a commentary: `el-grc/`, `en-grc/`, `en-la-la/`, and `en-la-it/` (see [verse/DONE.md](../verse/DONE.md)).

## The split into verse/

On 2026-12-10 the line-by-line translations were moved to [`verse/`](../verse/), as `verse/<lang>/<source>/`: the translations of the Italian (`el/`, `eo/`, `en/`, `<canticle>/<NN>.txt`) to `verse/el/it/`, `verse/eo/it/`, and `verse/en/it/`, and `el-grc/`, `en-grc/`, `en-la-la/`, and `en-la-it/` to `verse/el/grc/`, `verse/en/grc/`, `verse/en/la-la/`, and `verse/en/la-it/`, with the scripts of the translations and their checks (`source.py`, `generate.py` as `translate.py`, `check_quotes.py`, `check_lines.py`, `fix_quote_blocks.py`) and the plan and records of the translations. The order of generation was made one way: the translation of the whole canto is made first in `verse/`, and `scripts/generate.py`, written anew, writes the commentary quoting it. The commentaries done were not generated again.

## Quote references

On 2026-12-10 the quote blocks of all 300 commentaries were written as references to their lines, one comment line each (`<!-- quote it 1-3 verse=el/it -->`), with `quote_refs.py collapse` of [`verse/scripts/`](../verse/scripts/), after checking that expanding every file gives it back exactly; `make fix-quotes` was replaced by `make expand`, and `scripts/generate.py` writes its answers as references.
