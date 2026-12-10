# Plan

The grammar commentaries of this plan are done: step 1 (`grammar/en/en/`), step 2 (`grammar/en/en-oelsner/`, `grammar/en/en-purgatorio/`, `grammar/en/en-paradiso/`), step 3 (`grammar/en/grc/`), step 4 (`grammar/en/el-grc/`, the Inferno), and step 5 (`grammar/en/la/`, all three canticles) (see [DONE.md](DONE.md)). Each is written in English, under `grammar/en/`, by [scripts/grammar.py](README.md#scriptsgrammarpy); the user runs the model, and each set was reviewed once all its cantos were done. The translations they quote, in `verse/`, are done (see [verse/DONE.md](../verse/DONE.md)), and what remains on the reports of `editions/` in [editions/PLAN.md](../editions/PLAN.md).

## Sync with main

The `el`, `commentary`, and `la` branches have been merged into `main` (see [DONE.md](DONE.md)), and work now continues on `main`, with no branch. If `translations` or other work on `main` changes `texts/en*`, run `fix_quote_blocks.py`, check any affected English quotes and bullets in `grammar/`, and check the reports as [editions/PLAN.md](../editions/PLAN.md) says.

## Later

To be decided now that the English commentaries are done, up to `grammar/en/la/`:

- **Whether `commentary/` is published**: the commentaries of `commentary/` (and the translations of `verse/el/it/` and the like that they quote) are made by the model with no printed source, so whether they are published as HTML is open; `grammar/en/el-it/` is decided with it. Musurus translated only the Inferno, so `verse/el/grc/` (and `grammar/en/el-grc/`) has no Purgatorio or Paradiso. In their place, `verse/el/it/purgatorio/` and `verse/el/it/paradiso/` (the model's Modern Greek translation of the Italian of dante-corpus) could serve, with the existing it mode of `grammar.py` (`make grammar CANTICLE=purgatorio`, with `LANG=el`, into `grammar/en/el-it/`); but there the text explained would be the model's translation, which has no printed source, whereas every other commentary here explains a printed text taken from the page images.
- **A commentary for speakers of Modern Greek**: the natural audience of Musurus's Greek explained against Modern Greek. The commentaries are kept under the language they are written in (`grammar/<lang>/<source>/`), so a commentary in Modern Greek would go to `grammar/el/grc/`, beside `grammar/en/grc/`; `grammar.py` writes English only, and its prompts would be needed in Modern Greek. With it, `translations/el/grc/` would be made as `translations/en/grc/` was: a Modern Greek translation to accompany the Greek, in the layout of `texts/grc/` (front matter, arguments, and notes translated anew; the verse taken from `verse/el/grc/`, which would then be its verse taken out line by line, as `verse/en/grc/` is). That belongs to `translations/PLAN.md` on `main`.
