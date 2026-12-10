# The Temple Classics Inferno (1903)

*The Inferno of Dante Alighieri*, The Temple Classics (London: J. M. Dent & Co., 1903), with the Italian text edited by H. Oelsner and the English prose translation of John Aitken Carlyle, revised by Oelsner. The Italian and the English face each other tercet by tercet; each canto has an argument, the editor's marginal labels, and notes, and some cantos are followed by maps, plates, or genealogical tables.

These files are generated from the proofread page transcriptions in [`ocr/en-oelsner/`](../../ocr/en-oelsner/) by [`convert_en_oelsner.py`](../scripts/convert_en_oelsner.py); see [`ocr/en-oelsner/README.md`](../../ocr/en-oelsner/README.md) for the source and [`../PLAN.md`](../PLAN.md) for the full conventions. Do not edit them by hand: correct `ocr/en-oelsner/` and run `uv run texts/scripts/convert_en_oelsner.py`.

## Reading the files

- **Pages**: every printed page starts with a comment such as `<!-- p. 3 (015) -->`: the printed page number and the scan, `ocr/en-oelsner/015.png`.
- **Spreads**: the Italian is on the left-hand page and the English on the right-hand page. A spread is read band by band: what is printed across the top of both pages (the argument), then the Italian page, then the English page, then what is printed across the bottom of both pages (the notes). A page that appears again in a later band gets its marker again with the band named, e.g. `<!-- p. 2 (014), text -->`, `<!-- p. 10 (022), notes -->`.
- **Headings**: `## Argument` and `## Notes` are added; the book prints no heading for them.
- **Verse**: tercets with the second and third lines indented; the first line of each tercet ends with its number, as printed (`… fianco 4`). The canto's last line, printed alone, is translated in the last English paragraph.
- **English**: one paragraph per tercet, as printed. Words in square brackets (`I [came to] myself`) are Oelsner's revisions of Carlyle's text.
- **Marginal labels**: the editor's sidenotes (`Proemio`, `Cerchio VIII. Bolgia 3` beside the Italian; `Dante`, `The Leopard` beside the English) are comments at the end of the line or paragraph they stand beside: `<!-- label: Il Colle -->`.
- **Notes**: keyed to verse numbers (`73-75. …`), as plain paragraphs. A note continued on the next page is joined to its start.
- **Frontispiece**: the photogravure of the bronze bust is shown as an image cut from our own scan (`images/010.jpg`), above its caption.
- **Maps, plates, tables**: kept where they are printed, with their text line by line. The maps, diagrams and plates are shown as images cut from the scans of the Fifth Edition (1904), which prints them without show-through (`images/NNN.jpg`, NNN the scan), above their text; the diagram in the note on Canto XXIV 34-40 follows the note. The genealogical tables are text only.
- **The two plates (pp. 399–400)** are those of the Fifth Edition, which rewrote these two pages (see [`ocr/en-oelsner/README.md`](../../ocr/en-oelsner/README.md), "Layout"): Fig. I and Fig. II, each with its explanation as paragraphs, its marginal label in bold at the start (`**Fig. I. (on this page).**`). The explanation of Fig. II runs from the foot of p. 399 onto p. 400, so it makes the second file with the rest of p. 399; its figure is printed after it, on p. 400.
- **Not transcribed**: the physical copy's covers, bookplate, blank pages, library stamps and loan slips, and pencil notes.

## Contents

| File | Section | Pages |
|---|---|---|
| [001-title-page.md](001-title-page.md) | Series half-title, publishing history, frontispiece, title page, epigraph | — |

### The Inferno

| File | Canto | Pages | First line | After the notes |
|---|---|---|---|---|
| [002-canto-01.md](002-canto-01.md) | I | 2–13 | Nel mezzo del cammin di nostra vita | Map: Dante's geographical description |
| [003-canto-02.md](003-canto-02.md) | II | 14–25 | Lo giorno se n’ andava, e l’ aer bruno | Map of Hell |
| [004-canto-03.md](004-canto-03.md) | III | 26–35 | “Per me si va nella città dolente; | |
| [005-canto-04.md](005-canto-04.md) | IV | 36–47 | Ruppemi l' alto sonno nella testa | |
| [006-canto-05.md](006-canto-05.md) | V | 48–59 | Così discesi del cerchio primaio | |
| [007-canto-06.md](007-canto-06.md) | VI | 60–69 | Al tornar della mente, che si chiuse | |
| [008-canto-07.md](008-canto-07.md) | VII | 70–79 | “Pape Satan, pape Satan aleppe,” | |
| [009-canto-08.md](009-canto-08.md) | VIII | 80–89 | Io dico seguitando, ch' assai prima | |
| [010-canto-09.md](010-canto-09.md) | IX | 90–99 | Quel color che viltà di fuor mi pinse, | |
| [011-canto-10.md](011-canto-10.md) | X | 100–111 | Ora sen va per un secreto calle, | |
| [012-canto-11.md](012-canto-11.md) | XI | 112–121 | In su l' estremità d' un' alta ripa, | Diagram: the rising of the signs of the Zodiac |
| [013-canto-12.md](013-canto-12.md) | XII | 122–133 | Era lo loco, ove a scender la riva | |
| [014-canto-13.md](014-canto-13.md) | XIII | 134–145 | Non era ancor di là Nesso arrivato, | |
| [015-canto-14.md](015-canto-14.md) | XIV | 146–157 | Poichè la carità del natio loco | |
| [016-canto-15.md](016-canto-15.md) | XV | 158–167 | Ora cen porta l' un de' duri margini, | |
| [017-canto-16.md](017-canto-16.md) | XVI | 168–179 | Già era in loco ove s' udia il rimbombo | Map: the rivers of Romagna |
| [018-canto-17.md](018-canto-17.md) | XVII | 180–189 | “Ecco la fiera con la coda aguzza, | |
| [019-canto-18.md](019-canto-18.md) | XVIII | 190–201 | Loco è in inferno detto Malebolge, | |
| [020-canto-19.md](020-canto-19.md) | XIX | 202–213 | O Simon mago, o miseri seguaci, | |
| [021-canto-20.md](021-canto-20.md) | XX | 214–225 | Di nuova pena mi convien far versi, | |
| [022-canto-21.md](022-canto-21.md) | XXI | 226–237 | Così di ponte in ponte altro parlando, | Table: the House of Este |
| [023-canto-22.md](023-canto-22.md) | XXII | 238–249 | Io vidi già cavalier muover campo, | |
| [024-canto-23.md](024-canto-23.md) | XXIII | 250–261 | Taciti, soli e senza compagnia | |
| [025-canto-24.md](025-canto-24.md) | XXIV | 262–273 | In quella parte del giovinetto anno, | (diagram in the notes: Section of Malebolge) |
| [026-canto-25.md](026-canto-25.md) | XXV | 274–285 | Al fine delle sue parole il ladro | |
| [027-canto-26.md](027-canto-26.md) | XXVI | 286–297 | Godi, Fiorenza, poi che sei sì grande, | |
| [028-canto-27.md](028-canto-27.md) | XXVII | 298–309 | Già era dritta in su la fiamma e queta | Table: the Malatesta family |
| [029-canto-28.md](029-canto-28.md) | XXVIII | 310–321 | Chi poria mai pur con parole sciolte | |
| [030-canto-29.md](030-canto-29.md) | XXIX | 322–333 | La molta gente e le diverse piaghe | Table: the Della Scala family |
| [031-canto-30.md](031-canto-30.md) | XXX | 334–345 | Nel tempo che Giunone era crucciata | |
| [032-canto-31.md](032-canto-31.md) | XXXI | 346–357 | Una medesma lingua pria mi morse, | |
| [033-canto-32.md](033-canto-32.md) | XXXII | 358–369 | S' io avessi le rime aspre e chiocce, | |
| [034-canto-33.md](034-canto-33.md) | XXXIII | 370–381 | La bocca sollevò dal fiero pasto | |
| [035-canto-34.md](035-canto-34.md) | XXXIV | 382–392 | “*Vexilla regis prodeunt inferni* | |

### Back matter

| File | Section | Pages |
|---|---|---|
| [036-note-on-dantes-hell.md](036-note-on-dantes-hell.md) | Note on Dante's Hell | 393–395 |
| [037-the-chronology-of-the-inferno.md](037-the-chronology-of-the-inferno.md) | The Chronology of the “Inferno” | 396–398 |
| [038-plan-of-concentric-spheres.md](038-plan-of-concentric-spheres.md) | Plate: Fig. I, plan of concentric spheres (Fifth Edition) | 399 |
| [039-section-of-the-universe.md](039-section-of-the-universe.md) | Plate: Fig. II, section of the eight revolving heavens (Fifth Edition) | 399–400 |
| [040-editorial-note.md](040-editorial-note.md) | General Editorial Note | 401 |
| [041-index-to-maps-plates-and-tables.md](041-index-to-maps-plates-and-tables.md) | Index to Maps, Plates and Tables | 402 |
