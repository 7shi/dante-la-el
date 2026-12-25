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

## Line ranges

On 2026-12-20 the sections of all 300 commentaries were given the lines they cover (`<!-- lines 13-18 -->` under each heading but the closing one), so that the site sets each canto in the sections of its commentary, as dante-commentary does (see [templates/README.md](../templates/README.md)). The ranges were made by the rule of `scripts/line_ranges.py` (see [README.md](README.md#scriptsline_rangespy)); 40 quotes in 39 files were left out of the cores, as references to lines discussed in another section, and three sections start inside a tercet, each at a break of the sentence (`el/inferno/13` at 143, `eo/inferno/12` at 12, `eo/purgatorio/27` at 131). The prose was not changed; the structure was fixed where the rule needed it:

- Four commentaries had two sections in the order opposite to the lines they quote, and were swapped and numbered again: `eo/inferno/05` (6 and 7), `eo/inferno/10` (1 and 2), `eo/purgatorio/05` (4 and 5), and `el/inferno/30` (4 and 5).
- 24 commentaries had a second title under the first (17 as `##` in `el/` and `eo/`, 7 as `###` in `el/`), which repeated the title; it was deleted.
- The sections of `en/purgatorio/14` were numbered (1. to 10.), as in the others.

In the fixes of the Inferno after the review (2026-12-24, see [PLAN.md](PLAN.md#review)) the ranges of some sections were moved by hand to where their discussion begins and ends; one more section starts inside a tercet, at a break of the sentence (`en/inferno/01` at 44).

In the fixes of the Purgatorio (2026-12-25) the ranges were moved by hand in the same way; three more sections start inside a tercet, at a break of the sentence (`en/`, `el/` and `eo/purgatorio/28` at 134). `en/purgatorio/16` has a new section on ll. 127–132 (the sons of Levi), so that it has eleven.

In the fixes of the Paradiso (2026-12-25) the ranges were moved by hand in the same way; one more section starts inside a tercet, at a break of the sentence (`el/paradiso/22` at 68). Quotes that stood outside their section were moved into the section of their lines.

## Review against the printed commentaries

On 2026-12-24–25 all 100 cantos of `en/`, `el/`, and `eo/` (both the translations in `verse/<code>/it/` and the commentaries) were checked with LLM agents against the printed commentaries in [`texts/`](../texts/) (Carlyle and Oelsner for the *Inferno*, the Temple Classics for the *Purgatorio* and the *Paradiso*) and the base Italian of dante-corpus, with the findings recorded canto by canto in `<code>/<canticle>/MEMO.md` (see [PLAN.md](PLAN.md#review)). The commentaries of all three canticles were then revised by those findings in each language on its own: omitted lines and allusions were explained, errors of fact and reading were corrected (including the name of the ninth heaven in `el/` and `eo/`), misplaced quotes and section ranges were moved to what each section discusses, and proper names were aligned with the translations. The translations in `verse/` were left unchanged, to be fixed after the commentaries are merged.
