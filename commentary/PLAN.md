# Plan

The commentaries of `el/`, `eo/`, and `en/` are done for all three canticles — including the review against the printed commentaries, the four-language merge with `dante-commentary/astra/`, the per-canto review of all 100 merged cantos, and the cross-canto consistency pass (see [DONE.md](DONE.md)); no more are planned. A new commentary is written after its translation in [`verse/`](../verse/) (see [README.md](README.md)), whose plan is in [verse/PLAN.md](../verse/PLAN.md).

## Published

The commentaries are published on the site as an appendix after the books, since they are made by the model with no printed source (the user, 2026-12-20): each canto sets the whole canto in the Italian and the translation of `verse/<code>/it/`, in the sections of the commentary, in the design of dante-commentary (see [templates/README.md](../templates/README.md) and the line ranges in [DONE.md](DONE.md#line-ranges)).

## On hold

- **The new order of generation** (the translation made first in `verse/`, then `scripts/generate.py` writing the commentary that quotes it) has not been tried with the model. No commentary is planned for now, so it is held (the user, 2026-12-10) until a language is wanted; it is then tried on that language first, and the scripts are fixed as needed.

## Open

- **`en/`**: the English commentaries, with the translation of `verse/en/it/`, were made while the Temple Classics gave no English beyond the Inferno. With the printed English of the Purgatorio and the Paradiso (`texts/en-purgatorio/`, `texts/en-paradiso/`) they are no longer needed for that, but they are kept, as they cost much to generate, and published in the appendix of the site with the others; any further use is open.
