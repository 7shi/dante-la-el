# Site templates

Jinja2 templates and static assets used by [build.py](build.py) to
generate the static site published to GitHub Pages.  The site follows
the design of ilias-latina, with the contents in a sidebar on the left,
and is built in stages.  At present it publishes the transcriptions of
[../texts/](../texts/README.md), and the English translations of
Musurus's Greek and Serravalle's Latin from
[../translations/](../translations/README.md).

file|description
----|----
[base.html](base.html) | page skeleton shared by all pages: sidebar, main column and footer (with the link to the repository on GitHub)
[_sidebar.html](_sidebar.html) | sidebar: the four books, always shown; under the current book its files, grouped by the parts of its README (the volumes first for the Temple Classics): the cantos as tiles of their numbers in Arabic numerals (the title of each in the tooltip), the other files by name, and the printed pages of the current file under its name, or under the tiles for a canto
[index.html](index.html) | landing page (`index.html`): the opening line of the root [README.md](../README.md), the books, and the license (CC0 1.0, as in [../LICENSE](../LICENSE)), which places no restriction on the transcriptions and translations
[book.html](book.html) | the Temple Classics (`texts/temple/index.html`): their part of the Source section of the root README without its list, and their three volumes
[volume.html](volume.html) | a book, or a volume of the Temple Classics (`texts/en/index.html`, `texts/temple/inferno/index.html`): the first paragraph of its README (the book), its source (its part of the Source section of the root README; for a volume of the Temple Classics, its item of their list), the other sections of the README but the notes on the files, and its contents, which link to the transcriptions (a line above them says that each file has an English translation, where it has)
[text.html](text.html) | a section file (`texts/en/007-canto-01.html`), or its English translation (`texts/grc/004-canto-01-en.html`), with the pager to the previous and next files of its volume in the same variant
[static/](static/) | CSS copied as-is into `dist/assets/`
[deploy.sh](deploy.sh) | publishes `dist/` to the `gh-pages` branch

## What build.py reads

- **Books**: four, in the order of `BOOKS` in build.py, each a
  directory of the site:

  | Site | texts/ |
  |---|---|
  | `texts/en/` | `en/` (Carlyle's *Inferno*) |
  | `texts/temple/inferno/` | `en-oelsner/` |
  | `texts/temple/purgatorio/` | `en-purgatorio/` |
  | `texts/temple/paradiso/` | `en-paradiso/` |
  | `texts/grc/` | `grc/` (Musurus) |
  | `texts/la/` | `la/` (Serravalle) |

  A book is named by the heading of its README; the Temple Classics are
  one book of three volumes, named in build.py.
- **Contents**: the tables of the Contents section of each README, under
  their headings (`### The Inferno`), give the files and their order.
  The title of a file is "Canto I" (ᾨδὴ Α΄ in Musurus) for a row of
  canto tables, and otherwise its Section, or a shorter name in `LABELS`
  where the Section describes the file rather than names it; the full
  Section is shown under the title.  The page of a volume shows the
  tables without the File column, each row linked to its page, and
  without the paragraphs between them, which describe the Markdown.
- **Volume pages**: the README's first paragraph (the book) and its
  sections other than "Reading the files" and "Contents" (Serravalle's
  "The Italian text"), with the source of the book between them; the
  paragraph on how the files are generated is left out.  The links of
  the source, such as `ocr/en/` and `texts/en/`, name folders of the
  repository and go to GitHub.
- **Text pages**: the section files `NNN-*.md` as they are; their
  headings come one level down, under the title of the page, and a
  heading that repeats the title (`# Canto I`) is dropped.
  - `<!-- p. N (NNN) -->` becomes a page mark with the anchor `#p-N`
    (`#p-2`, `#p-xiii`; `[1]` is `#p-1`), listed in the sidebar.  A page
    met again in a band of a spread of the Temple Classics
    (`<!-- p. 2 (014), text -->`) has the anchor `#p-2-text` and is not
    listed again.  `<!-- (NNN) -->`, a scan without a printed page, is
    dropped.
  - A line ending in a backslash is a line break of the print.  The
    verse numbers of a canto, as printed (every fifth line in Carlyle
    and Musurus, the first line of each tercet in the Temple Classics),
    stand in the right margin with the anchor `#v` and the number
    (`#v5`), and link to it.  Serravalle numbers the tercets at the start
    of their first line, the Italian and then the Latin; the number
    stays there, with the anchor `#t` and the number at the Italian
    (`#t1`).
  - The marginal labels of the Temple Classics
    (`<!-- label: Il Colle -->`) float in the right margin: beside their
    line of verse, or at the start of the English paragraph at whose end
    they are written.
  - Footnotes (`[^2-1]`) keep their place at the foot of their page and
    the printed number (1), linked both ways (`#fn-2-1`, `#fnref-2-1`).
  - Images (`images/NNN.jpg`) are copied with their volume.  The words
    printed on a map or diagram, transcribed in the block of lines after
    it, are left to the image; a caption at the end of that block stays
    (`FIGURE_CAPTIONS` in build.py gives its lines).

- **Translations**: each section file of `grc` and `la` has one more
  page, its English translation from `translations/en/DIR/`
  (`004-canto-01-en.html`).  Tabs under the title link the two pages
  (Greek or Latin, English), and a small script carries the printed page
  in view over as the anchor (`#p-5`), since the two share the page
  marks; the `hreflang` alternates name both.  On a translation the
  sidebar and the pager link to the translations of the files, under
  English titles: a canto is "Canto I", and the other files have the
  heading of their translation, or a name in `LABELS_EN` in build.py.
  A line under the tabs says that the translation is machine-generated
  and has not been reviewed by translators or scholars, as the README
  of translations/ does, with a link to its DONE.md on GitHub; it
  replaces the full Section under the title.  A translation is
  processed like its original (page marks, footnotes, the heading that
  repeats the title), and the mark of a paragraph joined to the page
  where it begins (`<!-- first paragraph joined to p. 2 (022) -->`) is
  dropped.  Its verse, written as references to the lines
  (`<!-- verse 1-8 -->`, see
  [../translations/scripts/verse_refs.py](../translations/scripts/verse_refs.py)),
  becomes a table of the original and its translation, line for line,
  from `texts/` and `verse/en/`: Musurus's lines with the numbers
  printed in them (`#v5`, with `verse/en/grc/`), or Serravalle's
  tercets with their numbers, each in the Italian of the manuscript
  (with its gloss markers, and the anchor `#t1`; with `verse/en/la-it/`)
  and then in the Latin (with `verse/en/la-la/`), as printed; the
  translation files leave out the Italian tercets, which `translations/`
  does not translate.  On a narrow screen the
  translation goes under each line.

Links to a file published on the site (a README or section file of
`texts/`, or a file of `translations/en/` published as a translation)
are rewritten to its page.  Links to any other file of the
repository point to it on GitHub on the landing page and are dropped
elsewhere, keeping their text.

## Build and deploy

Run in the root of the repository ([../Makefile](../Makefile)):

```bash
make build       # build the pages into dist/
make serve       # serve dist/ at http://localhost:8000
make deploy      # build, then push dist/ to the gh-pages branch
make clean-dist  # remove dist/
```

`deploy.sh` checks out the `gh-pages` branch into `.gh-pages-worktree/`
via `git worktree`, replaces its contents with `dist/`, and commits and
pushes.  It is a no-op when there is nothing to deploy.  The branch is
created on the first `make deploy`; then, in **Settings → Pages** on
GitHub, set **Source** to `Deploy from a branch` and **Branch** to
`gh-pages` / `/ (root)`.
