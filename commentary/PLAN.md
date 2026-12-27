# Plan

The commentaries of `el/`, `eo/`, and `en/` are done for all three canticles (see [DONE.md](DONE.md)); no more are planned. A new commentary is written after its translation in [`verse/`](../verse/) (see [README.md](README.md)), whose plan is in [verse/PLAN.md](../verse/PLAN.md).

## Published

The commentaries are published on the site as an appendix after the books, since they are made by the model with no printed source (the user, 2026-12-20): each canto sets the whole canto in the Italian and the translation of `verse/<code>/it/`, in the sections of the commentary, in the design of dante-commentary (see [templates/README.md](../templates/README.md) and the line ranges in [DONE.md](DONE.md#line-ranges)).

## On hold

- **The new order of generation** (the translation made first in `verse/`, then `scripts/generate.py` writing the commentary that quotes it) has not been tried with the model. No commentary is planned for now, so it is held (the user, 2026-12-10) until a language is wanted; it is then tried on that language first, and the scripts are fixed as needed.

## Review

The model-made translations (`verse/<code>/it/`) and commentaries are checked canto by canto against the printed commentaries in [`texts/`](../texts/), at low urgency, from time to time (the user, 2026-12-24).

- **References**:
  - Inferno: Carlyle (`texts/en/`) and the Temple Classics (Oelsner, `texts/en-oelsner/`).
  - Purgatorio and Paradiso: `texts/en-purgatorio/` and `texts/en-paradiso/`.

  They are more than a hundred years old, so the received view may have changed since. A difference from them is a point to weigh, not an error in itself.
- **Scope**: each commentary is checked with the translation it quotes (`el/` with `verse/el/it/`, not `verse/el/grc/`). The points to check:
  - the translation against the references (readings, renderings, variants of the Italian text);
  - the commentary against the references (facts, interpretations, points they stress that the commentary leaves out);
  - the line-range comments against what each section discusses;
  - the agreement of the translation and the commentary with each other.
- **Memo first, no fixes**: the findings are written in English in `MEMO.md` in each `<code>/<canticle>/` directory (e.g. [en/inferno/MEMO.md](en/inferno/MEMO.md)), with one `## Canto N` section per canto, with N in Arabic numerals (e.g. `## Canto 1`). Each section has:
  - the references and targets;
  - the issues in the translation and in the commentary;
  - the variant readings that are not issues;
  - the points that agree with the references;
  - a short priority list.

  Points shared by the languages are written fully in the `en/` memo, and the other memos refer to it. The files are not changed during the review. The fixes are made later, when the user decides.
- **Fixes**: the findings on the commentaries of the Inferno were applied on 2026-12-24, those of the Purgatorio and the Paradiso on 2026-12-25, to each language on its own; the end of each canto in the memos says what was applied and what is open.
- **Merge**: the three commentaries here (`en/`, `el/`, `eo/`) and the Japanese commentary of `dante-commentary/astra/` (also reviewed and fixed in the same way on 2026-12-25) are being merged canto by canto into the same content, synthesizing the best points of all four in `en/` as the master and translating it into `el/`, `eo/`, and `dante-commentary/astra/` with the same section ranges (`<!-- lines ... -->`), quote references (`<!-- quote it ... -->`), and paragraphs (the user, 2026-12-25). Katakana spellings of proper names in the Japanese commentary and its paired translation follow `translations/ja/en-oelsner/PROPER_NAMES.tsv` (and the `en-purgatorio`/`en-paradiso` tables for those canticles). As each canto is merged, its paired translations in `verse/<code>/it/` and `dante-commentary/astra/*.txt` are also aligned for proper names and fixed wherever they contradict the commentary or have clear errors.
- **Progress**:

  | Canto | `en/` | `el/` | `eo/` |
  |---|---|---|---|
  | Inferno 1 | merged | merged | merged |
  | Inferno 2 | merged | merged | merged |
  | Inferno 3 | merged | merged | merged |
  | Inferno 4 | merged | merged | merged |
  | Inferno 5 | merged | merged | merged |
  | Inferno 6 | merged | merged | merged |
  | Inferno 7 | merged | merged | merged |
  | Inferno 8 | merged | merged | merged |
  | Inferno 9 | merged | merged | merged |
  | Inferno 10 | merged | merged | merged |
  | Inferno 11 | merged | merged | merged |
  | Inferno 12 | merged | merged | merged |
  | Inferno 13 | merged | merged | merged |
  | Inferno 14 | merged | merged | merged |
  | Inferno 15 | merged | merged | merged |
  | Inferno 16 | merged | merged | merged |
  | Inferno 17 | merged | merged | merged |
  | Inferno 18 | merged | merged | merged |
  | Inferno 19 | merged | merged | merged |
  | Inferno 20 | merged | merged | merged |
  | Inferno 21 | merged | merged | merged |
  | Inferno 22 | merged | merged | merged |
  | Inferno 23 | merged | merged | merged |
  | Inferno 24 | merged | merged | merged |
  | Inferno 25 | merged | merged | merged |
  | Inferno 26 | merged | merged | merged |
  | Inferno 27 | merged | merged | merged |
  | Inferno 28 | merged | merged | merged |
  | Inferno 29 | merged | merged | merged |
  | Inferno 30 | merged | merged | merged |
  | Inferno 31 | merged | merged | merged |
  | Inferno 32 | merged | merged | merged |
  | Inferno 33 | merged | merged | merged |
  | Inferno 34 | merged | merged | merged |
  | Purgatorio 1 | merged | merged | merged |
  | Purgatorio 2 | merged | merged | merged |
  | Purgatorio 3 | merged | merged | merged |
  | Purgatorio 4 | merged | merged | merged |
  | Purgatorio 5 | merged | merged | merged |
  | Purgatorio 6 | merged | merged | merged |
  | Purgatorio 7 | merged | merged | merged |
  | Purgatorio 8 | merged | merged | merged |
  | Purgatorio 9 | merged | merged | merged |
  | Purgatorio 10 | merged | merged | merged |
  | Purgatorio 11 | merged | merged | merged |
  | Purgatorio 12 | merged | merged | merged |
  | Purgatorio 13 | merged | merged | merged |
  | Purgatorio 14 | merged | merged | merged |
  | Purgatorio 15 | merged | merged | merged |
  | Purgatorio 16 | merged | merged | merged |
  | Purgatorio 17 | merged | merged | merged |
  | Purgatorio 18 | merged | merged | merged |
  | Purgatorio 19 | merged | merged | merged |
  | Purgatorio 20 | merged | merged | merged |
  | Purgatorio 21 | merged | merged | merged |
  | Purgatorio 22 | merged | merged | merged |
  | Purgatorio 23 | merged | merged | merged |
  | Purgatorio 24 | merged | merged | merged |
  | Purgatorio 25 | merged | merged | merged |
  | Purgatorio 26 | merged | merged | merged |
  | Purgatorio 27 | merged | merged | merged |
  | Purgatorio 28 | merged | merged | merged |
  | Purgatorio 29 | merged | merged | merged |
  | Purgatorio 30 | merged | merged | merged |
  | Purgatorio 31 | merged | merged | merged |
  | Purgatorio 32 | merged | merged | merged |
  | Purgatorio 33 | merged | merged | merged |
| Paradiso 1 | merged | merged | merged |
| Paradiso 2 | merged | merged | merged |
| Paradiso 3 | merged | merged | merged |
| Paradiso 4 | merged | merged | merged |
| Paradiso 5 | merged | merged | merged |
| Paradiso 6 | merged | merged | merged |
| Paradiso 7 | merged | merged | merged |
| Paradiso 8 | merged | merged | merged |
| Paradiso 9 | merged | merged | merged |
| Paradiso 10 | merged | merged | merged |
| Paradiso 11 | merged | merged | merged |
| Paradiso 12 | merged | merged | merged |
| Paradiso 13 | merged | merged | merged |
| Paradiso 14 | merged | merged | merged |
| Paradiso 15 | merged | merged | merged |
| Paradiso 16 | merged | merged | merged |
| Paradiso 17 | merged | merged | merged |
| Paradiso 18 | merged | merged | merged |
| Paradiso 19 | merged | merged | merged |
| Paradiso 20 | merged | merged | merged |
| Paradiso 21 | merged | merged | merged |
| Paradiso 22 | merged | merged | merged |
| Paradiso 23 | merged | merged | merged |
| Paradiso 24 | merged | merged | merged |
| Paradiso 25 | merged | merged | merged |
| Paradiso 26 | merged | merged | merged |
| Paradiso 27 | merged | merged | merged |
| Paradiso 28 | merged | merged | merged |
| Paradiso 29 | merged | merged | merged |
| Paradiso 30 | merged | merged | merged |
| Paradiso 31 | merged | merged | merged |
| Paradiso 32 | merged | merged | merged |
| Paradiso 33 | merged | merged | merged |

  All 34 cantos of Inferno, all 33 cantos of Purgatorio and all 33 cantos of Paradiso have been reviewed, and the commentaries of all three canticles have been fixed. All 100 cantos — Inferno 1–34, Purgatorio 1–33 and Paradiso 1–33 — have been merged across `en/`, `el/`, `eo/` and `dante-commentary/astra/`, with their paired verse translations aligned.
- **Cross-canto pass**: after the per-canto reviews of all three canticles were applied (`d7841ee6` / `1867b1c`), a cross-canto consistency pass across all 100 cantos began on 2026-12-27 (unifying titles, Arabic canto/book numerals, punctuation, Latin rendering, terminology, and Japanese speaker register; see each canticle's `MEMO.md` and `dante-commentary/PLAN.md`).

## Open

- **`en/`**: the English commentaries, with the translation of `verse/en/it/`, were made while the Temple Classics gave no English beyond the Inferno. With the printed English of the Purgatorio and the Paradiso (`texts/en-purgatorio/`, `texts/en-paradiso/`) they are no longer needed for that, but they are kept, as they cost much to generate, and published in the appendix of the site with the others; any further use is open.
