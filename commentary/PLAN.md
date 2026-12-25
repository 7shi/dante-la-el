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
  | Inferno 3 | reviewed | reviewed | reviewed |
  | Inferno 4 | reviewed | reviewed | reviewed |
  | Inferno 5 | reviewed | reviewed | reviewed |
  | Inferno 6 | reviewed | reviewed | reviewed |
  | Inferno 7 | reviewed | reviewed | reviewed |
  | Inferno 8 | reviewed | reviewed | reviewed |
  | Inferno 9 | reviewed | reviewed | reviewed |
  | Inferno 10 | reviewed | reviewed | reviewed |
  | Inferno 11 | reviewed | reviewed | reviewed |
  | Inferno 12 | reviewed | reviewed | reviewed |
  | Inferno 13 | reviewed | reviewed | reviewed |
  | Inferno 14 | reviewed | reviewed | reviewed |
  | Inferno 15 | reviewed | reviewed | reviewed |
  | Inferno 16 | reviewed | reviewed | reviewed |
  | Inferno 17 | reviewed | reviewed | reviewed |
  | Inferno 18 | reviewed | reviewed | reviewed |
  | Inferno 19 | reviewed | reviewed | reviewed |
  | Inferno 20 | reviewed | reviewed | reviewed |
  | Inferno 21 | reviewed | reviewed | reviewed |
  | Inferno 22 | reviewed | reviewed | reviewed |
  | Inferno 23 | reviewed | reviewed | reviewed |
  | Inferno 24 | reviewed | reviewed | reviewed |
  | Inferno 25 | reviewed | reviewed | reviewed |
  | Inferno 26 | reviewed | reviewed | reviewed |
  | Inferno 27 | reviewed | reviewed | reviewed |
  | Inferno 28 | reviewed | reviewed | reviewed |
  | Inferno 29 | reviewed | reviewed | reviewed |
  | Inferno 30 | reviewed | reviewed | reviewed |
  | Inferno 31 | reviewed | reviewed | reviewed |
  | Inferno 32 | reviewed | reviewed | reviewed |
  | Inferno 33 | reviewed | reviewed | reviewed |
  | Inferno 34 | reviewed | reviewed | reviewed |
  | Purgatorio 1 | merged | merged | merged |
  | Purgatorio 2 | merged | merged | merged |
  | Purgatorio 3 | reviewed | reviewed | reviewed |
  | Purgatorio 4 | reviewed | reviewed | reviewed |
  | Purgatorio 5 | reviewed | reviewed | reviewed |
  | Purgatorio 6 | reviewed | reviewed | reviewed |
  | Purgatorio 7 | reviewed | reviewed | reviewed |
  | Purgatorio 8 | reviewed | reviewed | reviewed |
  | Purgatorio 9 | reviewed | reviewed | reviewed |
  | Purgatorio 10 | reviewed | reviewed | reviewed |
  | Purgatorio 11 | reviewed | reviewed | reviewed |
  | Purgatorio 12 | reviewed | reviewed | reviewed |
  | Purgatorio 13 | reviewed | reviewed | reviewed |
  | Purgatorio 14 | reviewed | reviewed | reviewed |
  | Purgatorio 15 | reviewed | reviewed | reviewed |
  | Purgatorio 16 | reviewed | reviewed | reviewed |
  | Purgatorio 17 | reviewed | reviewed | reviewed |
  | Purgatorio 18 | reviewed | reviewed | reviewed |
  | Purgatorio 19 | reviewed | reviewed | reviewed |
  | Purgatorio 20 | reviewed | reviewed | reviewed |
  | Purgatorio 21 | reviewed | reviewed | reviewed |
  | Purgatorio 22 | reviewed | reviewed | reviewed |
  | Purgatorio 23 | reviewed | reviewed | reviewed |
  | Purgatorio 24 | reviewed | reviewed | reviewed |
  | Purgatorio 25 | reviewed | reviewed | reviewed |
  | Purgatorio 26 | reviewed | reviewed | reviewed |
  | Purgatorio 27 | reviewed | reviewed | reviewed |
  | Purgatorio 28 | reviewed | reviewed | reviewed |
  | Purgatorio 29 | reviewed | reviewed | reviewed |
  | Purgatorio 30 | reviewed | reviewed | reviewed |
  | Purgatorio 31 | reviewed | reviewed | reviewed |
  | Purgatorio 32 | reviewed | reviewed | reviewed |
  | Purgatorio 33 | reviewed | reviewed | reviewed |
| Paradiso 1 | merged | merged | merged |
| Paradiso 2 | merged | merged | merged |
| Paradiso 3 | reviewed | reviewed | reviewed |
| Paradiso 4 | reviewed | reviewed | reviewed |
| Paradiso 5 | reviewed | reviewed | reviewed |
| Paradiso 6 | reviewed | reviewed | reviewed |
| Paradiso 7 | reviewed | reviewed | reviewed |
| Paradiso 8 | reviewed | reviewed | reviewed |
| Paradiso 9 | reviewed | reviewed | reviewed |
| Paradiso 10 | reviewed | reviewed | reviewed |
| Paradiso 11 | reviewed | reviewed | reviewed |
| Paradiso 12 | reviewed | reviewed | reviewed |
| Paradiso 13 | reviewed | reviewed | reviewed |
| Paradiso 14 | reviewed | reviewed | reviewed |
| Paradiso 15 | reviewed | reviewed | reviewed |
| Paradiso 16 | reviewed | reviewed | reviewed |
| Paradiso 17 | reviewed | reviewed | reviewed |
| Paradiso 18 | reviewed | reviewed | reviewed |
| Paradiso 19 | reviewed | reviewed | reviewed |
| Paradiso 20 | reviewed | reviewed | reviewed |
| Paradiso 21 | reviewed | reviewed | reviewed |
| Paradiso 22 | reviewed | reviewed | reviewed |
| Paradiso 23 | reviewed | reviewed | reviewed |
| Paradiso 24 | reviewed | reviewed | reviewed |
| Paradiso 25 | reviewed | reviewed | reviewed |
| Paradiso 26 | reviewed | reviewed | reviewed |
| Paradiso 27 | reviewed | reviewed | reviewed |
| Paradiso 28 | reviewed | reviewed | reviewed |
| Paradiso 29 | reviewed | reviewed | reviewed |
| Paradiso 30 | reviewed | reviewed | reviewed |
| Paradiso 31 | reviewed | reviewed | reviewed |
| Paradiso 32 | reviewed | reviewed | reviewed |
| Paradiso 33 | reviewed | reviewed | reviewed |

  All 34 cantos of Inferno, all 33 cantos of Purgatorio and all 33 cantos of Paradiso have been reviewed, and the commentaries of all three canticles have been fixed. Inferno 1–2, Purgatorio 1–2 and Paradiso 1–2 have been merged across `en/`, `el/`, `eo/` and `dante-commentary/astra/`, with their paired verse translations aligned.

## Open

- **`en/`**: the English commentaries, with the translation of `verse/en/it/`, were made while the Temple Classics gave no English beyond the Inferno. With the printed English of the Purgatorio and the Paradiso (`texts/en-purgatorio/`, `texts/en-paradiso/`) they are no longer needed for that, but they are kept, as they cost much to generate, and published in the appendix of the site with the others; any further use is open.
