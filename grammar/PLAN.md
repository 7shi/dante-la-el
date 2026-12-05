# Plan

The grammar commentaries still to be made, in this order; step 1 (`grammar/en/`), step 2 (`grammar/en-oelsner/`, `grammar/en-purgatorio/`, `grammar/en-paradiso/`), step 3 (`grammar/grc/`), step 4 (`grammar/el-grc/`, the Inferno), and the Inferno of step 5 (`grammar/la/`) are done (see [DONE.md](DONE.md)). Each is written in English by [scripts/grammar.py](README.md#scriptsgrammarpy); the user runs the model, and each set is reviewed once all its cantos are done. The translations they need from `commentary/` are done (see [commentary/DONE.md](../commentary/DONE.md)), and what remains on the reports of `editions/` in [editions/PLAN.md](../editions/PLAN.md).

| Step | Output | Source | Explained against | Canticles |
|---|---|---|---|---|
| 5 | `grammar/la/` | Serravalle's Latin (`texts/la/`) | the Italian of the same edition; both with a new English translation | Inferno, Purgatorio, Paradiso |

## Sync with main

The `el`, `commentary`, and `la` branches have been merged into `main` (see [DONE.md](DONE.md)), and work now continues on `main`, with no branch. If `translations` or other work on `main` changes `texts/en*`, run `fix_quote_blocks.py`, check any affected English quotes and bullets in `grammar/`, and check the reports as [editions/PLAN.md](../editions/PLAN.md) says.

## 5. grammar/la

Serravalle's Latin translation (`texts/la/`) of all three canticles, printed line by line beside the Italian of Bartolommeo da Colle's manuscript. The aim is much the same as with Musurus's Greek in step 3: to let learners of Italian and of Latin follow a medieval translation of the poem. So both sides get an English translation, and the Latin is explained against the Italian:

- **(it, en)**: the Italian of this edition with a new English translation of it, line by line. The Italian differs widely from the modern text and from Oelsner's (see [texts/la/README.md](../texts/la/README.md)), so no existing English renders it: `commentary/en-la-it/`.
- **(la, en)**: the Latin with a literal English translation of it, `commentary/en-la-la/`.
- The two sources of `commentary/scripts/source.py` and both English translations are made and checked first (see [commentary/DONE.md](../commentary/DONE.md)): the sources are in place, and `commentary/en-la-la/` has been taken from a draft for all three canticles and checked with `check-lines`; `commentary/en-la-it/` has been generated for all three canticles and checked with `check-lines` in the same way. This step can begin with the Inferno.
- The mode of `grammar.py` follows the one made for `grammar/grc/` in step 3: `make grammar CANTICLE=inferno SOURCE=la-la`, into `la/` (see [README.md](README.md#scriptsgrammarpy)). The Italian and the Latin are attached block by block (about 12 lines, cut where a sentence of the Italian ends), each line with its literal English; the model writes ranges `[a–b]` with bullets on how the Latin renders the Italian and on the grammar of the Latin, and the script writes both quote blocks. It is first tried on Inferno 1; the prompt is tuned there before the rest of the Inferno.
- The Purgatorio and the Paradiso are done as in step 2: the Inferno first, then the other two canticles. The Inferno is done (see [DONE.md](DONE.md#5-grammarla-inferno)); the Purgatorio and the Paradiso, generated with it, are reviewed next in the same way: the English corrected from their translation notes, the cantos generated again, and the notes left weighed.

## Later

Decided after the English commentaries are done, up to `grammar/la/`:

- **Whether `commentary/` is published**: the commentaries of `commentary/` are made by the model with no printed source, so whether they are published as HTML is open; `grammar/el-it/` is decided with it. Musurus translated only the Inferno, so `commentary/el-grc/` (and `grammar/el-grc/`) has no Purgatorio or Paradiso. In their place, `commentary/el/purgatorio/` and `commentary/el/paradiso/` (the model's Modern Greek translation of the Italian of dante-corpus) could serve, with the existing it mode of `grammar.py` (`make grammar CANTICLE=purgatorio`, with `LANG=el`, into `grammar/el-it/`); but there the text explained would be the model's translation, which has no printed source, whereas every other commentary here explains a printed text taken from the page images.
- **A commentary for speakers of Modern Greek**: the natural audience of Musurus's Greek explained against Modern Greek. As all commentaries here are in English, a commentary in another language would add a level for the language of the commentary, as in `translations/<lang>/<source>/`: `grammar/<lang>/<source>/` (`grammar/en/grc/`, `grammar/el/grc/`, …; `grammar/scripts/` and the documents stay at the top). With it, `translations/el/grc/` would be made as `translations/en/grc/` was: a Modern Greek translation to accompany the Greek, in the layout of `texts/grc/` (front matter, arguments, and notes translated anew; the verse taken from `commentary/el-grc/`, which would then be its verse taken out line by line, as `commentary/en-grc/` is). That belongs to `translations/PLAN.md` on `main`.
