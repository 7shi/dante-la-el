# Site templates

Jinja2 templates and static assets used by [build.py](build.py) to
generate the static site published to GitHub Pages.  The site follows
the design of ilias-latina, with the contents in a sidebar on the left,
and is built in stages.  At present it publishes the transcriptions of
[../texts/](../texts/README.md), and from
[../translations/](../translations/README.md) the English and Japanese
translations of Musurus's Greek and Serravalle's Latin and the Japanese
translations of the English books.  Every page is in English or in
Japanese (`-ja.html`, `index-ja.html`), with the wording of the site in
its language (`UI` in build.py).

file|description
----|----
[base.html](base.html) | page skeleton shared by all pages: sidebar, main column and footer (with the link to the repository on GitHub)
[_lang_tabs.html](_lang_tabs.html), [_alternates.html](_alternates.html) | the tabs (English, Japanese) and the `hreflang` alternates of the landing page, the Temple Classics and the volumes, which link each page to the other language
[_sidebar.html](_sidebar.html) | sidebar, in the language of the page, linking to the pages in it: the four books, always shown; under the current book its files, grouped by the parts of its README (the volumes first for the Temple Classics): the cantos as tiles of their numbers in Arabic numerals (the title of each in the tooltip), the other files by name, and the printed pages of the current file under its name, or under the tiles for a canto
[index.html](index.html) | landing page (`index.html`, `index-ja.html`): the three opening paragraphs of the root [README.md](../README.md), the books, and the license (CC0 1.0, as in [../LICENSE](../LICENSE)), which places no restriction on the transcriptions and translations
[book.html](book.html) | the Temple Classics (`texts/temple/index.html`, `index-ja.html`): their part of the Source section of the root README without its list, and their three volumes
[volume.html](volume.html) | a book, or a volume of the Temple Classics (`texts/en/index.html`, `texts/temple/inferno/index.html`): the first paragraph of its README (the book), its source (its part of the Source section of the root README; for a volume of the Temple Classics, its item of their list), the other sections of the README but the notes on the files, and its contents, which link to the transcriptions (a line above them says that each file has translations, linked from its tabs)
[text.html](text.html) | a section file (`texts/en/007-canto-01.html`), or a translation of it (`texts/grc/004-canto-01-en.html`, `texts/grc/004-canto-01-ja.html`, `texts/en/007-canto-01-ja.html`), or the grammar commentary of a canto (`texts/grc/004-canto-01-en-grammar.html`), with the pager to the previous and next files of its volume in the same variant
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

- **Japanese pages**: the Japanese of the landing page, of the Source
  section of the root README and of the volume pages is in
  [../translations/ja/README.md](../translations/ja/README.md) (its
  heading is the Japanese site title; its sections このサイトについて and
  底本, the latter split by book as the English) and in
  `translations/ja/DIR/README.md` (its heading the name of the volume;
  after the paragraph that tells what it is, the description of the
  book and the sections, as in the English).  The name of the Temple
  Classics, the short names of its volumes, the parts of the Contents
  and the heads of their tables are in build.py (`BOOK_NAMES_JA`,
  `SHORT_JA`, `PARTS_JA`, `HEADS_JA`).  The Contents of a Japanese
  volume page link to the Japanese pages, with their titles in the first
  column; the other cells are as in the README.
- **Translations**: each section file has a page for each of its
  translations in `translations/LANG/DIR/` (`004-canto-01-en.html`,
  `004-canto-01-ja.html`).  Tabs under the title link the pages (Greek
  or Latin, English, Japanese; English, Japanese), and a small
  script carries the printed page in view over as the anchor (`#p-5`),
  since they share the page marks; the `hreflang` alternates name all.
  On a translation the sidebar and the pager link to the translations
  of the files, under titles in their language: a canto is "Canto I" or
  第1歌, and the other files have the heading of their translation, or a
  name in `LABELS_EN` or `LABELS_JA` in build.py.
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
  does not translate.  The Japanese pages take the verse from
  `verse/ja/`.  On a narrow screen the translation goes under each line.
- **The Japanese of the English books** (Carlyle and the Temple
  Classics, `007-canto-01-ja.html`) is a page of the Japanese
  translation, like the others, but for the poem, which stays as in the
  book: the Italian verse, and the English translation of it, each
  paragraph followed by its Japanese (`.beside`).  The front and back
  matter, the arguments, the notes and the footnotes are in Japanese
  only, as in ilias-latina.  The English of the poem is the prose of a
  canto after its argument (in the Temple Classics from the first band
  of text of a spread, `<!-- p. 2 (014), text -->`) up to its Notes,
  but for the notes at the foot of a spread of the Temple Classics
  (`, notes`) and Carlyle's short notes on lines (`130\. ...`).  To
  find the English and the Italian, the Japanese is paired with the
  English: the Japanese keeps the blocks of the English with the
  paragraphs joined over the pages and leaves out the Italian verse (see
  [../translations/README.md](../translations/README.md)), so the
  English is joined as `translations/scripts/pages.py prepare` joins it
  and the blocks are paired page by page by their kinds (page comment,
  heading, footnote, image, verse, paragraph); where the kinds differ,
  as on the title pages, verse and paragraphs pair as they stand.  The
  Italian verse that the Japanese leaves out (also when quoted in the
  front matter) stays in its place.
- **Grammar commentaries**: a canto with a grammar commentary in
  `grammar/en/DIR/` and `grammar/ja/DIR/` (see
  [../grammar/README.md](../grammar/README.md)) has a page for each
  (`004-canto-01-en-grammar.html`, `004-canto-01-ja-grammar.html`), as
  tabs after the page in its language, as in ilias-latina (English,
  English grammar, Japanese, Japanese grammar, after the Greek or the
  Latin).  The commentaries of Musurus's Greek against the Modern Greek
  translation of `verse/el/grc/` (`grammar/en/el-grc/inferno/NN.md`
  and `grammar/ja/el-grc/inferno/NN.md`, found by the number of the
  canto) are pages of their own (`004-canto-01-en-grammar-el.html`),
  each after the other commentary in its language.  A qualifier in
  parentheses in the name of a tab (`英語（文法解説）`) goes on a
  second line (`tab_label`), to keep the tabs narrow.  Its quote references are expanded
  as `make expand` and `make expand-ja` in grammar/ do (`expand_text`
  of [../verse/scripts/quote_refs.py](../verse/scripts/quote_refs.py)),
  from the sources and `verse/`, and in Japanese the prose references
  with the English of the commentary in English, set with its Japanese
  (the paragraph after the reference) as on the Japanese pages of the
  English books (`.beside`).  A quote of lines with their translation
  (`verse=`: Musurus's Greek, and Serravalle's Latin and the Italian
  printed with it) becomes a table of the lines and their translations,
  as on the pages of the translations (`.verse-pair`, without the
  anchors); the Italian quoted alone stays a quote.  A quote of the
  `el-grc` commentaries is a table of the Greek and the Modern Greek,
  with a table of the translations of the Greek below it
  (`.verse-gloss`): the English (`verse/en/grc/`), and on the Japanese
  pages the English and the Japanese (`verse/ja/grc/`).  The heading of the
  canto is dropped, since the page has its title.  A line under the
  tabs says that the commentary is generated by an LLM, with a link to
  grammar/DONE.md (on the `el-grc` pages, also that the Modern Greek is
  generated by an LLM with no printed source, with a link to
  verse/DONE.md), and a line above the contents of the volume says
  that the cantos have them.  The sidebar and the pager of a commentary
  link to the commentaries of the other cantos, and the files without
  one to their translation into the language of the commentary (or to
  the transcription).

Links to a file published on the site (a README or section file of
`texts/`, or a file of `translations/LANG/` published as a translation)
are rewritten to its page; on a Japanese page, to its Japanese page
where it has one.  Links to any other file of the
repository point to it on GitHub on the landing page and are dropped
elsewhere, keeping their text.

## Build and deploy

Run in the root of the repository ([../Makefile](../Makefile)):

```bash
make build       # build the pages into dist/
make build-home  # only the landing page and the contents pages
make build-grc   # only a book (build-en, build-temple, build-grc, build-la)
make serve       # serve dist/ at http://localhost:8000
make deploy      # build, then push dist/ to the gh-pages branch
make clean-dist  # remove dist/
```

`make build` empties dist/ and builds the whole site, which takes some
minutes (most of it the text pages, the grammar commentaries above all).
The `build-*` targets write only their part over the dist/ there is
(`build.py home grc` takes several parts), to check a change quickly;
the sidebar of the pages not built stays as it was, so a change that
shows on every page needs `make build`.

`deploy.sh` checks out the `gh-pages` branch into `.gh-pages-worktree/`
via `git worktree`, replaces its contents with `dist/`, and commits and
pushes.  It is a no-op when there is nothing to deploy.  The branch is
created on the first `make deploy`; then, in **Settings → Pages** on
GitHub, set **Source** to `Deploy from a branch` and **Branch** to
`gh-pages` / `/ (root)`.
