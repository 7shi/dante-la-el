# Plan

The line-by-line translations of this directory, for the grammar commentaries of [`grammar/`](../grammar/) (see [grammar/PLAN.md](../grammar/PLAN.md), which gives the order) and the translations of [`translations/`](../translations/). Each is generated with `make generate`, or, for a literal English translation of a printed translation (`en/grc/`, `en/la-la/`), converted from an English translation made in [`translations/en/`](../translations/en/), and checked with `check-quotes` and `check-lines` before it is used; the user runs the model. This directory is the reference for such a translation: the fixes of `check-lines` are reflected in the verse of `translations/en/`, so that the two stay the same.

All those planned are done: `en/grc/`, `ja/grc/`, `en/la-la/`, `en/la-it/`, `ja/la-la/`, and `ja/la-it/` (see [DONE.md](DONE.md)). What remains is below.

## The Italian and the Latin of texts/la

- The work is done on `main`, with no branch (the `la` branch, from `main` at `8e162c88`, was merged on 2026-11-28), together with the `la` prose of `translations/` (see [translations/PLAN.md](../translations/PLAN.md)); anything to fix in `ocr/` or `texts/` found in the prose is still recorded in `translations/for-main.tsv` until the prose translation is done, to be applied together (the lines of the verse found for `en/la-it/` were fixed in `ocr/` directly, after a check in the image).
- Once a canticle of `en/la-la/` is checked, the verse of `translations/en/la/` is taken from it as it is, without gloss markers, as the Latin has none (see [translations/PLAN.md](../translations/PLAN.md)); a fix found later is made here first and reflected there.
- A fix found later in `ocr/la` that changes a line of the verse blanks or changes the line of `en/la-la/` or `en/la-it/` as well, and the line is generated again or changed by hand.

## The second person in ja/

- Since 2026-12-21 the second person of `ja/` follows [translations/PLAN.md](../translations/PLAN.md): あなた for the singular (`tu`, and the respectful `voi` addressed to one), あなたがた for the plural. お前, おまえ, あなた方, and あなたたち were replaced throughout `ja/grc/`, `ja/la-it/`, and `ja/la-la/`.
- Kept on purpose: お前 in three rough speeches of `ja/grc/inferno/`, where it goes with 俺, こいつ, or a curse: the devils at the gate of Dis (`08.txt` lines 89–93), Alichino (`22.txt` lines 113–117), and Dante to Bocca (`32.txt` lines 109–111). Each speech uses お前 throughout.
- A new or regenerated line uses あなた / あなたがた; never お前 outside those speeches.
