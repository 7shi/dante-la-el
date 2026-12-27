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

In the fixes of the Inferno after the review (see [below](#review-against-the-printed-commentaries)) the ranges of some sections were moved by hand to where their discussion begins and ends; one more section starts inside a tercet, at a break of the sentence (`en/inferno/01` at 44).

In the fixes of the Purgatorio the ranges were moved by hand in the same way; three more sections start inside a tercet, at a break of the sentence (`en/`, `el/` and `eo/purgatorio/28` at 134). `en/purgatorio/16` has a new section on ll. 127–132 (the sons of Levi), so that it has eleven.

In the fixes of the Paradiso the ranges were moved by hand in the same way; one more section starts inside a tercet, at a break of the sentence (`el/paradiso/22` at 68). Quotes that stood outside their section were moved into the section of their lines.

## Review against the printed commentaries

All 100 cantos of `en/`, `el/`, and `eo/` (both the translations in `verse/<code>/it/` and the commentaries) were checked against the printed commentaries in [`texts/`](../texts/) (Carlyle and Oelsner for the *Inferno*, the Temple Classics for the *Purgatorio* and the *Paradiso*) and the base Italian of dante-corpus, with the findings recorded canto by canto in `<code>/<canticle>/MEMO.md`:

- **Memos**: Inferno 1 was reviewed with Claude Opus 5.5 (`6ac989c3`) and Inferno 2–34 with Gemini 4 Neon (`a78d8012`); Claude Opus 5.6 corrected the Inferno memos against the base text (`f5748468`) and wrote the memos for Purgatorio 1–33 (`bb4faef2`) and Paradiso 1–33 (`102e4526`).
- **Per-language fixes**: Claude Opus 5.6 revised the commentaries of all three canticles in each language on its own (`2b641e87`, `736217f0`, `a8ac0514`): omitted lines and allusions were explained, errors of fact and reading were corrected (including the name of the ninth heaven in `el/` and `eo/`), misplaced quotes and section ranges were moved to what each section discusses, and proper names were aligned with the translations. Gemini 4 Carbon updated `line_ranges.py` and `fix_quote_blocks.py` to skip non-canto files (`6259b4ae`) and added the revision notes to the site and READMEs (`c896b25e`).

## Four-language merge

After the Japanese commentary of [dante-commentary](https://github.com/7shi/dante-commentary) (`astra/`) was reviewed and revised against the same printed commentaries, all 100 cantos were merged across the four languages (`en/`, `el/`, `eo/`, and `dante-commentary/astra/`): the best points of all four were synthesized in `en/` as the master and translated into `el/`, `eo/`, and Japanese with identical section ranges (`<!-- lines ... -->`), quote references (`<!-- quote it ... -->`), and paragraph structure. At the same time, the paired verse translations in `verse/<code>/it/` (see [verse/DONE.md](../verse/DONE.md#revisions-to-enit-elit-and-eoit)) and `dante-commentary/astra/*.txt` were aligned for proper names and fixed wherever they contradicted the commentary or had clear errors:

- **Inferno 1–2**: merged by Gemini 4 Carbon (`cbe65b09`, `d59ff6fe`); proper-name rule and paired verse alignment by Gemini 4 Neon (`6d09daa2`, `28d3210c`).
- **Inferno 3–34**: merged and aligned by Gemini 4 Neon (`74dbc63c`, `1b80435b`, `6adcb83c`, `b1f5236e`).
- **Purgatorio 1–33**: merged and aligned by Gemini 4 Neon (`9f737ada`, `61072265`, `32424de9`, `f39f5d3e`, `6419d0e9`).
- **Paradiso 1–33**: merged and aligned by Gemini 4 Neon (`2d1b2b65`, `77868aac`, `fa53ca4f`, `66ca1a22`).

## Per-canto review of the merged text

After each canticle was merged, Claude Opus 5.6 reviewed all 100 cantos of the merged commentaries and paired verse translations canto by canto across all four languages, replacing each canticle's `MEMO.md` files with the review of the merged text and applying the fixes to both commentaries and translations:

- **Inferno**: review memos (`8e7e49ee`) and fixes (`96fb3fdf`).
- **Purgatorio**: review memos (`2fe7ee8a`) and fixes (`9ee48fee`).
- **Paradiso**: review memos (`9e5b1df9`) and fixes (`d7841ee6`).

## Cross-canto consistency pass

Following the `Cross-canto points` recorded by Claude Opus 5.6 in the twelve `MEMO.md` files (9 here and 3 in `dante-commentary`), Gemini 4 Neon carried out a cross-canto pass across all 100 cantos (checking Greek and Esperanto forms against Wiktionary) and recorded the resolution of every item in the memos:

- Titles, Arabic canto/book numerals, punctuation, and capitalization rules (`497f2eaf`).
- Latin and Hebrew handling in `verse/{en,el,eo}/it/` against the base Italian (`0226acaa`).
- Greek and Esperanto terminology, proper names, and inflection across all three canticles (`172018ad`).
