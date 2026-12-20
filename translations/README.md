# translations

New translations of the books transcribed in [`texts/`](../texts/): into Japanese, the four English editions of the *Comedy*; into English and Japanese, Musurus's Greek *Inferno* and Serravalle's Latin *Comedy* with its commentary.

> [!NOTE]
> The translations are machine-generated (delegated to LLM agents, then checked and reviewed as recorded in [DONE.md](DONE.md)) and have not been reviewed by translators or scholars.

The workflow, which can be reused for other OCR-checked books, is in [GUIDE.md](GUIDE.md); the conventions of this project and the steps left are in [PLAN.md](PLAN.md), and the work done in [DONE.md](DONE.md).

## Structure

`<lang>/<dir>/` translates `texts/<dir>/` into `<lang>`, file for file, under the same names:

| directory | source | files |
|---|---|---|
| `ja/en/` | Carlyle's *Inferno* (1889): the Italian text's English prose translation, notes, and front matter | 41 |
| `ja/en-oelsner/` | The Temple Classics *Inferno* (1903) | 41 |
| `ja/en-purgatorio/` | The Temple Classics *Purgatorio* (1904) | 40 |
| `ja/en-paradiso/` | The Temple Classics *Paradiso* (1899) | 39 |
| `en/grc/`, `ja/grc/` | Musurus's Greek verse translation of the *Inferno* (1882) | 38 |
| `en/la/`, `ja/la/` | Serravalle's Latin verse translation and commentary (1416, printed 1891) | 110 |

Each file holds the translation only, keeping the structure of its source one to one: the page comments (`<!-- p. N (NNN) -->`), the headings, the paragraphs, the footnote IDs, and the images. A paragraph that runs over a page is joined into the page where it begins, and the page comment it ran over is followed by `<!-- first paragraph joined to p. N (NNN) -->`. The source and the translation can then be set side by side, paragraph by paragraph.

[`ja/README.md`](ja/README.md) and `ja/<dir>/README.md` are not translations of files but the Japanese of the website's landing and contents pages (see [../templates/README.md](../templates/README.md)): the opening and the Source section of the root README, and the description of each book in its README.

The Italian verse is not translated: the English volumes have their own English beside it, and `la` prints the Italian tercets beside the Latin. The verse translations of `grc` and `la` are translated line for line, as reading aids beside the Greek and the Latin, not in place of them.

## Verse references

The verse of the cantos of `grc` and `la` is the line-by-line translation of [`verse/`](../verse/) (`verse/<lang>/grc/`, `verse/<lang>/la-la/`), which is the reference. The files of this directory do not copy it: each run of it is a comment `<!-- verse N-M -->`, lines N to M for `grc` (cut where the page changes), tercets N to M for `la`. [`scripts/verse_refs.py`](scripts/verse_refs.py) puts the verse in, in the layout of the source (the line numbers and line-end backslashes of `texts/grc/`; the tercets of the Latin of `texts/la/`):

```bash
uv run python translations/scripts/verse_refs.py expand -d translations/en/grc -d translations/ja/grc -o build
uv run python translations/scripts/verse_refs.py check -d translations/en/la
```

`expand` writes `build/<lang>/<dir>/` (not committed). `check` reports the files that are not as `collapse` writes them. A fix of the verse is made in `verse/` only. The verse of the front and back matter (the title pages and the end of `grc`, the verse quoted in the commentary of `la`) is written out.

## Records

- `ja/<dir>/PROPER_NAMES.tsv`, beside `texts/<dir>/PROPER_NAMES.tsv`, and [`ja/en/PROPER_NAMES.md`](ja/en/PROPER_NAMES.md): the Japanese forms of the proper names, shared by the volumes.
- `ja/<dir>/misprints.tsv` (`file`, `page`, `text`, `reason`): the misprints of the source and the author's errors, checked in the page images, with how they are translated.
- [`for-main.tsv`](for-main.tsv) (`file`, `page`, `part`, `text`, `change`): what is to be fixed in `ocr/` and `texts/`; applied together when the translations are done.
- [`joins.tsv`](joins.tsv) (`file`, `page`, `join`, `note`): the page breaks where `pages.py` cannot tell whether a paragraph runs over, decided in the image.

## Scripts

Run from the top of the repository with `uv run python translations/scripts/<script> …`:

- [`pages.py`](scripts/pages.py): `prepare` gives a file of `texts/` to the translator, with the paragraphs joined over the pages; `finish` adds the comments of the joins to the translation; `check` compares the structure of a translation with its source (`--skip-italian-tercets` for `la`, `--keep-verse` for verse translated line for line). See [GUIDE.md](GUIDE.md).
- [`la_prose.py`](scripts/la_prose.py): the prose of `texts/la/` without its verse, for the translator: `split` cuts it into parts with `<!-- verse N-M -->` in place of the tercets, `check` compares a translated part with its input, and `assemble` joins the parts of a file and adds the comments of `pages.py finish`.
- [`verse_refs.py`](scripts/verse_refs.py): the verse references above.
- [`proper_names.py`](scripts/proper_names.py): the proper names of an *Inferno* canto, with their Japanese forms, for a translation prompt.
