# Musurus's Greek Inferno (1882)

*Δάντου ὁ ᾍδης. Μετάφρασις Κωνσταντίνου Μουσούρου* (*Dante's Inferno, Translated into Greek Verse by Musurus Pasha*; London: Williams and Norgate, 1882): a line-for-line translation in twelve-syllable verse, with a prologue, a table of contents that repeats the argument of every canto, two lists of corrigenda, and a section of notes at the end of the book. The text follows the corrigenda (below), and the lists themselves are not included.

These files are generated from the proofread page transcriptions in [`ocr/grc/`](../../ocr/grc/) by [`convert_grc.py`](../scripts/convert_grc.py); see [`ocr/grc/README.md`](../../ocr/grc/README.md) and [`ocr/grc/INDEX.md`](../../ocr/grc/INDEX.md) for the source and [`../PLAN.md`](../PLAN.md) for the full conventions. Do not edit them by hand: correct `ocr/grc/` and run `uv run texts/scripts/convert_grc.py`.

## Reading the files

- **Pages**: every printed page starts with a comment such as `<!-- p. 2 (022) -->`: the printed page number and the scan, `ocr/grc/022.png`. Unnumbered pages have the number in brackets (`[1]`); the front matter is numbered in Greek numerals (`ε΄`); the title pages have only the scan number.
- **Cantos**: the printed heading (`ΩΔΗ Α΄.` → `# ᾨδὴ Α΄`), the argument as a plain paragraph, then the verse.
- **Verse**: twelve-syllable lines, one per line, not in tercets. The translation is line for line, so Greek line *n* renders Italian verse *n* and every canto has the verse count of the Italian. Every fifth line ends with its number (`… στυγήρης, 5`), counted by the script; the book prints the numbers at the line start. A long line whose end the book sets on the next line is joined.
- **Notes**: one file, as printed, under `# Σημειώσεις`; the notes to each canto start with `## Εἰς ᾨδὴν Α΄`, often in the middle of a page. Each note is a paragraph keyed to a line number (`105\. …`); a note continued on the next page is joined to its start. Quotations in verse keep their printed lines. The two asterisk footnotes are `[^269-1]` and `[^323-1]`, after the printed page.
- **Front matter**: the title pages and the place and date of the prologue line by line; the table of contents one entry per paragraph, ending with the page (`. . . 1`).
- **Corrigenda**: the book's two lists (`ocr/grc/014`, and `015`–`018` paginated 1–4) correct misprints and revise some lines and the end of a note (IX 133). The text has their corrections, of the misprints and of the translator's revisions alike, marked with the printed reading and the list, `{{Ἀλύσει|2|Ἁλύσει}}` ([../README.md](../README.md)); where the lists differ, it follows the second. The printed readings are kept in `ocr/grc/` too, and every entry is listed, with the two not applied, in [`ocr/grc/corrigenda.tsv`](../../ocr/grc/corrigenda.tsv). Misprints the lists do not give are corrected too ([`ocr/grc/misprints.tsv`](../../ocr/grc/misprints.tsv)).
- **Not transcribed**: blank pages and the library stamps.

## Contents

| File | Section | Pages |
|---|---|---|
| [001-title-page.md](001-title-page.md) | English title page, imprint, Greek title page | — |
| [002-prologos.md](002-prologos.md) | Πρόλογος | ε΄–ζ΄ |
| [003-table-of-contents.md](003-table-of-contents.md) | Πίναξ τῶν ἐν ἑκάστῃ ᾠδῇ περιεχομένων | θ΄–ιγ΄ |

### The Inferno

The half-title `ΔΑΝΤΟΥ Ο ΑΔΗΣ.` opens canto I.

| File | Canto | Pages | First line |
|---|---|---|---|
| [004-canto-01.md](004-canto-01.md) | Α΄ (I) | 1–8 | Ἐν τῷ μέσῳ τῆς τρίβου τοῦ βίου τούτου |
| [005-canto-02.md](005-canto-02.md) | Β΄ (II) | 9–16 | Ἡ μὲν ἡμέρα παρήρχετο, καὶ πάντα |
| [006-canto-03.md](006-canto-03.md) | Γ΄ (III) | 17–24 | Ἐνθάδ᾽ αἱ πύλαι τῆς πόλεως τῶν γόων· |
| [007-canto-04.md](007-canto-04.md) | Δ΄ (IV) | 25–32 | Ἀπέσεισ᾽ ἀπὸ κρατὸς τὸν βαθὺν ὕπνον |
| [008-canto-05.md](008-canto-05.md) | Ε΄ (V) | 33–40 | Οὕτως ἐκ κύκλου κατέβημεν τοῦ πρώτου |
| [009-canto-06.md](009-canto-06.md) | ΣΤ΄ (VI) | 41–47 | Ὡς δ’ ἀνέλαβον τὰς ταραχθείσας φρένας |
| [010-canto-07.md](010-canto-07.md) | Ζ΄ (VII) | 48–54 | “Ἂ! παπαὶ Σατάν, παπαὶ Σατάν, Ἀλέππε!” |
| [011-canto-08.md](011-canto-08.md) | Η΄ (VIII) | 55–61 | Λέγω κεθεξῆς, ὅτι, πρὶν ἀφικέσθαι |
| [012-canto-09.md](012-canto-09.md) | Θ΄ (IX) | 62–68 | Ἡ τὴν ὄψιν μου μεταβαλοῦσ’ ὠχρότης |
| [013-canto-10.md](013-canto-10.md) | Ι΄ (X) | 69–76 | Νῦν διὰ στενοῦ προβαίνει μονοπάτου |
| [014-canto-11.md](014-canto-11.md) | ΙΑ΄ (XI) | 77–83 | Ἐπ᾽ ἄκρας ὄχθης ὑψηλῆς, συγκειμένης |
| [015-canto-12.md](015-canto-12.md) | ΙΒ΄ (XII) | 84–91 | Ὁ τόπος, ἔνθ᾽ ἤλθομεν τοῦ καταβῆναι |
| [016-canto-13.md](016-canto-13.md) | ΙΓ΄ (XIII) | 92–99 | Οὐκ ἔφθη Νέσσος ἐπανακάμψας πέραν, |
| [017-canto-14.md](017-canto-14.md) | ΙΔ΄ (XIV) | 100–107 | Ἐκ συμπαθείας πρὸς τὴν φίλην πατρίδα |
| [018-canto-15.md](018-canto-15.md) | ΙΕ΄ (XV) | 108–114 | Νῦν δὲ βαίνομεν ἐφ᾽ ἑνὸς τῶν λιθίνων |
| [019-canto-16.md](019-canto-16.md) | ΙΣΤ΄ (XVI) | 115–122 | Ἐν τόπῳ δ᾽ ἦμεν, ἔνθεν ἠκούετ᾽ ἦχος |
| [020-canto-17.md](020-canto-17.md) | ΙΖ΄ (XVII) | 123–130 | “Ἰδοὺ τὸ τέρας τὴν οὐρὰν ὀξυτόμον, |
| [021-canto-18.md](021-canto-18.md) | ΙΗ΄ (XVIII) | 131–138 | Κακόβοθρου τοὔνομα τόπος ἐν ᾍδου |
| [022-canto-19.md](022-canto-19.md) | ΙΘ΄ (XIX) | 139–145 | Ὦ μάγε Σίμων, ὦ συνοπαδοὶ φαῦλοι, |
| [023-canto-20.md](023-canto-20.md) | Κ΄ (XX) | 146–152 | Νέας στιχουργεῖν προσήκει μοι βασάνους, |
| [024-canto-21.md](024-canto-21.md) | ΚΑ΄ (XXI) | 153–160 | Ἀπὸ γεφύρας εἰς γέφυραν ἰόντες, |
| [025-canto-22.md](025-canto-22.md) | ΚΒ΄ (XXII) | 161–168 | Εἶδον ἱππεῖς ἐν τάξει πορευομένους |
| [026-canto-23.md](026-canto-23.md) | ΚΓ΄ (XXIII) | 169–176 | Σιγηλοί, μόνοι καὶ χωρὶς συνοδίας |
| [027-canto-24.md](027-canto-24.md) | ΚΔ΄ (XXIV) | 177–184 | Καθ᾽ ἣν ἐποχὴν τοῦ νεάζοντος ἔτους |
| [028-canto-25.md](028-canto-25.md) | ΚΕ΄ (XXV) | 185–192 | Περᾶνας δὲ τοὺς λόγους τούτους ὁ κλέπτης |
| [029-canto-26.md](029-canto-26.md) | ΚΣΤ΄ (XXVI) | 193–200 | Χαίροις, ὦ Φλωρεντία· σοῦ γὰρ τὸ κλέος |
| [030-canto-27.md](030-canto-27.md) | ΚΖ΄ (XXVII) | 201–208 | Ἡ φλὸξ ὄρθιος καὶ μὴ σαλεύουσ᾽ ἔτι |
| [031-canto-28.md](031-canto-28.md) | ΚΗ΄ (XXVIII) | 209–216 | Τίς ποτ᾽ ἂν εἴποι καὶ δι᾽ ἀῤῥύθμων λόγων, |
| [032-canto-29.md](032-canto-29.md) | ΚΘ΄ (XXIX) | 217–224 | Πληγῶν παντοίων καὶ πλήθους πολλοῦ θέα |
| [033-canto-30.md](033-canto-30.md) | Λ΄ (XXX) | 225–232 | Ἐν καιρῷ, καθ᾽ ὃν Ἥρα δι᾽ ὀργῆς εἶχεν |
| [034-canto-31.md](034-canto-31.md) | ΛΑ΄ (XXXI) | 233–240 | Ἡ γλῶσσ᾽, ἥτις μοι πληγὴν ἔδωκε πρῶτον, |
| [035-canto-32.md](035-canto-32.md) | ΛΒ΄ (XXXII) | 241–248 | Εἰ τοὺς στίχους βραγχώδεις καὶ στρυφνοὺς εἶχον, |
| [036-canto-33.md](036-canto-33.md) | ΛΓ΄ (XXXIII) | 249–257 | Ὁ δ᾽ ἁμαρτωλὸς τὸ στόμ᾽ ἐκ τῆς φρικώδους |
| [037-canto-34.md](037-canto-34.md) | ΛΔ΄ (XXXIV) | 258–265 | “Ἄνακτος ᾍδου σήματ᾿ ἔξεισι πρόσω |

### Notes

| File | Section | Pages |
|---|---|---|
| [038-notes.md](038-notes.md) | Σημειώσεις, with half-title, to the printer's line | 267–331 |
