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
- **Progress**:

  | Canto | `en/` | `el/` | `eo/` |
  |---|---|---|---|
  | Inferno 1 | reviewed | reviewed | reviewed |

  The other cantos are not reviewed yet. No fixes have been made.

## Open

- **`en/`**: the English commentaries, with the translation of `verse/en/it/`, were made while the Temple Classics gave no English beyond the Inferno. With the printed English of the Purgatorio and the Paradiso (`texts/en-purgatorio/`, `texts/en-paradiso/`) they are no longer needed for that, but they are kept, as they cost much to generate, and published in the appendix of the site with the others; any further use is open.
