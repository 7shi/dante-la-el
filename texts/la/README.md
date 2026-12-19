# Serravalle's Translation and Commentary (1891)

*Fratris Iohannis de Serravalle Ordinis Minorum Episcopi et Principis Firmani Translatio et Comentum Totius Libri Dantis Aldigherii cum Textu Italico Fratris Bartholomaei a Colle*, edited by Fr. Marcellino da Civezza and Fr. Teofilo Domenichelli (Prato: Marcello Vestri, 1891). Each canto gives Serravalle's Latin summary (*Summarium*), the Italian text with his line-by-line Latin translation, his Latin commentary (*Comentum*), and an Italian essay by the editors.

These files are generated from the page transcriptions in [`ocr/la/`](../../ocr/la/) by [`convert_la.py`](../scripts/convert_la.py); see [`ocr/la/INDEX.md`](../../ocr/la/INDEX.md) for the volume and [`../PLAN.md`](../PLAN.md) for the full conventions. Do not edit them by hand: correct `ocr/la/` and run `uv run texts/scripts/convert_la.py`.

The whole volume is converted (scans `0007`–`1290`). Its transcription has been proofread against the print: the verse completed from the images, every disagreement with an independent OCR decided in the image, the line breaks and blank lines checked, the verse read again from the images, the italics marked, the rare forms near common ones decided in the image or read for their sense; text that both OCRs misread alike into a common word, or into a form that still gives a sense, may remain ([`ocr/la/PLAN.md`](../../ocr/la/PLAN.md) gives the method and its limits).

## The Italian text

The Italian verse is not a modern edition, nor a text adjusted to the Latin translation: it is the transcription of one manuscript, the *Commedia* written out by Fra Bartolommeo da Colle (Vatican Library, nos. 7566–7568, three volumes, finished in 1480 by its own statement). The editors explain the choice in the NOTIZIE PRELIMINARI ([`003-notizie-preliminari.md`](003-notizie-preliminari.md), pp. XXVI, XXX–XXXI):

- The Italian text that Serravalle translated could not be found. A Franciscan text seemed likely to come closer to it than the others, and taking a manuscript spared them choosing among the modern editions. Cesare Guasti decided them for Bartolommeo's text (p. XXVI).
- They find "singolari riscontri" between it and the text Serravalle used, too many to be chance and so a kinship of the manuscripts, though "senza dubbio" they differed in many other readings, and Bartolommeo's readings are often plainly wrong (pp. XXX–XXXI).
- As a sample they give six lines of Inferno I where the two agree against the common reading: 69 `O mantovani`, 80 `spandi`, 84 `fatto m'ha`, 89 `famoso o saggio`, 102 `con doglia`, 116 `Vedrai di quelli`.

The printed verse does not match all of these samples. 80, 84 and 102 agree (`Che spandi di parlar`, `Che fatto m'ha cercar el tuo volume`, `morir con dogla`), but 69 is printed `Mantovani per patria ambodui.` without `O`, 89 `famoso e saggio`, and 116 `Di quelli antichi spiriti dolenti` without `Vedrai`. The Latin agrees with the print in 69 (`Mantuani patria ambo`) and 89 (`famosus et sapiens`). Whether the samples were quoted from the manuscripts or the printed text was changed afterwards cannot be told from the book.

So the Italian differs widely from modern editions. In the first three cantos, 320 of 414 lines differ in some word from the text of [dante-corpus](https://github.com/7shi/dante-corpus) (capitals aside): the manuscript's spellings (`huomo`, `camin`, `havea`) and its own readings (`Mi trovai`, `Et quanto dir`). A comparison with a modern edition therefore cannot tell a misreading from a variant; the transcription follows the print, checked in the images, and keeps its spellings and misprints.

## Reading the files

- **Pages**: every printed page starts with a comment such as `<!-- p. 26 (0080) -->`: the printed page number (`[25]` if not printed) and the scan, `ocr/la/0080.png`.
- **Headings**: as printed: `# Capituli Primi Summarium`, `# Capitulum Primum`, and the essay's title (`# La divina commedia`).
- **Verse**: the Italian and the Latin columns interleaved per tercet, each starting with its number in plain digits (`1`), the second and third lines indented. The numbers are counted, not copied: the print omits two on p. 45 (Italian tercets 32 and 33 of canto II) and misnumbers four: on p. [296] (Italian tercet 2 of Inferno XXIV printed as 3), p. 704 (Italian tercet 38 of Purgatorio XXIV printed as 37), p. 756 (Latin tercet 46 of Purgatorio XXVIII printed as 45) and p. 1128 (Italian tercet 47 of Paradiso XXVI printed as 57); the tercet that the editors added in brackets (Purgatorio VI 19–21, p. 491) keeps its brackets. A line too long for its column, printed at the right of the next line (`[togle.`), is joined to its line; the gloss line under the verse (`(1) costui. — (2) sarà.`) follows the verse of its page. The Italian text is this edition's, which often differs from modern editions.
- **Commentary**: the left column, then the right one, one printed paragraph per line. Paragraph ends are not marked in the transcription; a line that ends a sentence well short of the column width is taken as one, so a paragraph whose last line happens to be full runs on into the next. The short rules between the glosses are not reproduced. A paragraph that runs over a page is left split at the page marker; a word hyphenated across the page break is joined on the earlier page.
- **Essays**: one paragraph per line, verse quotations line by line.
- **Indented quotations**: a quotation set apart and indented in the print, in the commentary (the opening words of a part, in the Italian and then literally in the Latin: `Per me si va ne la città dolente;`) and in the essays (verse of the poem), is a block quote, `> `, with the line breaks of the print: the two lines of a part's opening words (`Per correre meglior acqua;` and `Propter currere meliorem aquam.`), and each line of verse; lines printed together are one block quote, split only where the print leaves a gap. The lines are marked in `ocr/la/` with `> ` at their start. Where the print runs a sentence through a quotation, the words set flush between its lines stay prose paragraphs of their own (`… al capo dell'arcivescovo Ruggiero` / `> Là 've 'l cervel s'aggiunge con la nuca;` / `e poi` / `> La bocca sollevar dal fiero pasto, …`), and the text after a quotation starts a paragraph in lower case. A short phrase of the poem worked into a sentence is not a quotation and stays in its paragraph. The scribe's closing verses (`Qui scripsit scribat …`) are set large, not as a quotation, and stay as verse.
- **Italics**: as printed, in `*…*`: in the commentary the lemmas (the verse quoted before its gloss, Italian or Latin) and Serravalle's Latin retelling of a passage; in the essays and the front matter titles, quotations and emphasis. Marked from the slant of the print, with the doubtful lines decided in the image; the punctuation at a run's edge follows a rule rather than the print (a stop that ends a lemma stays outside). Small capitals are not italic, and the dedication, printed wholly in italic, is not marked.
- **Not transcribed**: the ornaments and the physical copy's blank pages.

## Contents

### Front matter

| File | Section | Pages |
|---|---|---|
| [001-title-page.md](001-title-page.md) | Half-title, title page, imprimatur | [I]–[IV] |
| [002-dedication-to-leo-xiii.md](002-dedication-to-leo-xiii.md) | The editors' dedication to Leo XIII | [V]–[VIII] |
| [003-notizie-preliminari.md](003-notizie-preliminari.md) | NOTIZIE PRELIMINARI, the editors' introduction | [IX]–XXXVI |
| [004-documenta.md](004-documenta.md) | DOCUMENTA: the half-title and documents 1–38 | [XXXVII]–XLVIII |
| [005-dedicatio.md](005-dedicatio.md) | The COMENTUM half-title and the heading of the commentary (`IN NOMINE SANCTE …`) | [1]–[3] |
| [006-epistola.md](006-epistola.md) | Serravalle's letter to Cardinal Amideus and the English bishops | [5]–6 |
| [007-preambula.md](007-preambula.md) | PREAMBULA to the whole work | [7]–22 |

Roman page numbers are written as printed (`<!-- p. XL (0046) -->`), the unnumbered ones counted (`[IX]`). Title pages are kept line by line, in capitals as printed. The notes at the page foot of the introduction are footnotes (`[^0016-1]`); each document starts with a heading `## Doc. 1.`, then its date.

### The Inferno

The cantica's half-title (p. [23]) opens the file of the first canto.

| File | Canto | Pages | First line | Essay |
|---|---|---|---|---|
| [008-inferno-canto-01.md](008-inferno-canto-01.md) | I | [23]–[38] | Nel mezzo del camin di nostra vita | *La divina commedia* |
| [009-inferno-canto-02.md](009-inferno-canto-02.md) | II | [39]–[48] | Lo giorno se n'andava, e l'aer bruno | *Roma nel concetto di Dante* |
| [010-inferno-canto-03.md](010-inferno-canto-03.md) | III | [49]–[60] | Per me si va ne la città dolente, | *L'inferno e l'amor divino* |
| [011-inferno-canto-04.md](011-inferno-canto-04.md) | IV | [61]–[73] | Ruppemi l'alto sonno ne la testa | *La fede di Dante* |
| [012-inferno-canto-05.md](012-inferno-canto-05.md) | V | [75]–[85] | Così discesi del cerchio primaio | *Minosse e la rea coscienza nell'eternità* |
| [013-inferno-canto-06.md](013-inferno-canto-06.md) | VI | [87]–[96] | Al tornar de la mente, che si chiuse | *La risurrezione dei corpi* |
| [014-inferno-canto-07.md](014-inferno-canto-07.md) | VII | [97]–[107] | Pape Satan, pape Satan aleppe, | *Il peccato degli angioli* |
| [015-inferno-canto-08.md](015-inferno-canto-08.md) | VIII | [109]–[117] | Io dico, seguitando, ch'assai prima | *Il simbolismo nelle visioni* |
| [016-inferno-canto-09.md](016-inferno-canto-09.md) | IX | [119]–130 | Quel color che viltà di fuor mi pinse, | *Gli angioli buoni e cattivi* |
| [017-inferno-canto-10.md](017-inferno-canto-10.md) | X | [131]–[142] | Hora sen va per un secreto calle | *La selva in cui si smarrì l'Alighieri* |
| [018-inferno-canto-11.md](018-inferno-canto-11.md) | XI | [143]–[152] | In su l'extremità d'un'alta ripa, | *L'arte divina e l'arte umana* |
| [019-inferno-canto-12.md](019-inferno-canto-12.md) | XII | [153]–[166] | Era lo loco, ov'a scender la riva | *I prodigi nella morte di Cristo* |
| [020-inferno-canto-13.md](020-inferno-canto-13.md) | XIII | [167]–[178] | Non era ancor di là Nesso arrivato, | *Federico II* |
| [021-inferno-canto-14.md](021-inferno-canto-14.md) | XIV | [179]–[189] | Poi che la carità del natio loco | *Il valore delle favole* |
| [022-inferno-canto-15.md](022-inferno-canto-15.md) | XV | [191]–[201] | Hora cen porta l'un de' duri margini, | *Integrezza del sentimento morale in Dante* |
| [023-inferno-canto-16.md](023-inferno-canto-16.md) | XVI | [203]–[213] | Già era in loco ove s'udia'l rimbombo | *Il cingolo di Dante* |
| [024-inferno-canto-17.md](024-inferno-canto-17.md) | XVII | [215]–[225] | Ecco la fiera colla coda aguzza, | *La fiera descritta dal Poeta in questo canto* |
| [025-inferno-canto-18.md](025-inferno-canto-18.md) | XVIII | [227]–[237] | Luogo è in Inferno, decto Malebolge, | *Seguita l'argomento della frode* |
| [026-inferno-canto-19.md](026-inferno-canto-19.md) | XIX | [239]–250 | O Symon Mago, o miseri seguaci, | *Veri sentimenti dell'Alighieri rispetto a' pontefici vicarii di Gesù Cristo* |
| [027-inferno-canto-20.md](027-inferno-canto-20.md) | XX | [251]–[260] | Di nuova pena mi convien far versi, | *Lo spiritismo* |
| [028-inferno-canto-21.md](028-inferno-canto-21.md) | XXI | [261]–271 | Così di ponte in ponte, altro parlando | *Se sia possibile la diminuzione progressiva delle pene eterne* |
| [029-inferno-canto-22.md](029-inferno-canto-22.md) | XXII | [273]–[282] | Io vidi già cavalier muover campo, | *Natura degli spiriti infernali* |
| [030-inferno-canto-23.md](030-inferno-canto-23.md) | XXIII | [283]–[293] | Taciti, soli, e senza compagnia, | *L'ipocrisia* |
| [031-inferno-canto-24.md](031-inferno-canto-24.md) | XXIV | [295]–[305] | In quella parte del giovinetto anno, | *La vera gloria dell'uomo* |
| [032-inferno-canto-25.md](032-inferno-canto-25.md) | XXV | [307]–[316] | Al fin delle parole sue el ladro | *Una considerazione sopra le prime due terzine di questo canto* |
| [033-inferno-canto-26.md](033-inferno-canto-26.md) | XXVI | [317]–[328] | Ghode, Firenze, poi che se'sì grande, | *L'America* |
| [034-inferno-canto-27.md](034-inferno-canto-27.md) | XXVII | [329]–[340] | Già era dricta in su la fiamma e queta, | *L'accentramento dello spirito in sè stesso nell'Inferno e Frate Guido da Montefeltro* |
| [035-inferno-canto-28.md](035-inferno-canto-28.md) | XXVIII | [341]–[353] | Chi porria mai pur con parole sciolte | *L'unità del cattolicismo e la punizione delle scissure che lacerarono la Chiesa* |
| [036-inferno-canto-29.md](036-inferno-canto-29.md) | XXIX | [355]–[364] | La molta gente e le diverse piaghe | *L'alchimia* |
| [037-inferno-canto-30.md](037-inferno-canto-30.md) | XXX | [365]–[375] | Nel tempo che Iunone era crucciata | *I sogni* |
| [038-inferno-canto-31.md](038-inferno-canto-31.md) | XXXI | [377]–[386] | Una medesma lingua pria mi morse, | *I giganti e la confusione delle lingue* |
| [039-inferno-canto-32.md](039-inferno-canto-32.md) | XXXII | [387]–[397] | S'io avessi le rime aspre e chiocce, | *Il ghiaccio in fondo all'inferno* |
| [040-inferno-canto-33.md](040-inferno-canto-33.md) | XXXIII | [399]–410 | La bocca sollevò dal fiero pasto | *I traditori* |
| [041-inferno-canto-34.md](041-inferno-canto-34.md) | XXXIV | [411]–422 | Vexilla Regis prodeunt Inferni | *Satana* |

### The Purgatorio

The cantica opens with its half-title and Serravalle's *Preambula* to it, one column of prose (`042`). Its last page (p. 814) has `FINIT FELICITER PURGATORIUM.` under the Italian verse and `EXPLICIT PURGATORIUM DANTIS.` under the Latin, given after the last tercet, and ends with the scribe's verses (`Qui scripsit scribat …`), kept line by line with their gloss line.

| File | Canto | Pages | First line | Essay |
|---|---|---|---|---|
| [042-purgatorio-preambula.md](042-purgatorio-preambula.md) | *Preambula* | [423]–432 | | |
| [043-purgatorio-canto-01.md](043-purgatorio-canto-01.md) | I | [433]–444 | Per correr meglior acqua alza le vele | *Il purgatorio nel concetto di Dante* |
| [044-purgatorio-canto-02.md](044-purgatorio-canto-02.md) | II | [445]–[454] | Già era 'l sol all'orizzonte giunto, | *L'episodio di Casella e stato vero delle anime nel Purgatorio* |
| [045-purgatorio-canto-03.md](045-purgatorio-canto-03.md) | III | [455]–466 | Advegna che la subitana fuga | *La nostra scienza e Gesù Cristo* |
| [046-purgatorio-canto-04.md](046-purgatorio-canto-04.md) | IV | [467]–[477] | Quando per dilectanze over per dogle, | *L'unità sostanziale dell'anima umana* |
| [047-purgatorio-canto-05.md](047-purgatorio-canto-05.md) | V | [479]–[488] | Io ero già da quell'ombre partito, | *Relazioni che restano tra l'anima e il corpo dopo morte* |
| [048-purgatorio-canto-06.md](048-purgatorio-canto-06.md) | VI | [489]–[499] | Quando si parte 'l giuoco de la zara, | *Permanenza di affettuose relazioni fra noi e il Purgatorio* |
| [049-purgatorio-canto-07.md](049-purgatorio-canto-07.md) | VII | [501]–[510] | Posciachè l'accoglienze honeste e liete | *La grazia* |
| [050-purgatorio-canto-08.md](050-purgatorio-canto-08.md) | VIII | [511]–[520] | Era già l'hora che volge 'l desio | *L'Ave Maria della sera e il De Profundis* |
| [051-purgatorio-canto-09.md](051-purgatorio-canto-09.md) | IX | [521]–[532] | La concubina di Tytone antico | *La misericordia divina supremo principio di salute* |
| [052-purgatorio-canto-10.md](052-purgatorio-canto-10.md) | X | [533]–[542] | Poi fummo dentro al soglo de la porta | *Corrispondenza tra la colpa e l'espiazione* |
| [053-purgatorio-canto-11.md](053-purgatorio-canto-11.md) | XI | [543]–[553] | O Padre nostro, che ne'cieli stai, | *L'umana mestizia e il nostro sospiro all'Infinito* |
| [054-purgatorio-canto-12.md](054-purgatorio-canto-12.md) | XII | [555]–[565] | Di pari, come buoi che vanno a giogo, | *L'umiltà principio d'ogni grandezza* |
| [055-purgatorio-canto-13.md](055-purgatorio-canto-13.md) | XIII | [567]–[576] | Noi eravamo al sommo de la scala, | *Dolore, preghiera e amore nel Purgatorio* |
| [056-purgatorio-canto-14.md](056-purgatorio-canto-14.md) | XIV | [577]–[589] | Chi è costui che 'l nostro monte cerchia, | *I beni terreni ed il bene eterno* |
| [057-purgatorio-canto-15.md](057-purgatorio-canto-15.md) | XV | [591]–602 | Quanto, tra l'ultimar dell'hora terza | *Miserabile punizione che il Poeta dà al vizio dell'ira e profondo insegnamento che v'inchiuse* |
| [058-purgatorio-canto-16.md](058-purgatorio-canto-16.md) | XVI | [603]–[614] | Buio d'inferno, e di nocte privata | *La libertà umana e la suprema sua legge* |
| [059-purgatorio-canto-17.md](059-purgatorio-canto-17.md) | XVII | [615]–[625] | Ricorditi, lector, se mai nell'alpe | *L'amore vita dell'universo* |
| [060-purgatorio-canto-18.md](060-purgatorio-canto-18.md) | XVIII | [627]–[637] | Posto havea fine al suo ragionamento | *Il cuore radice del pensiero* |
| [061-purgatorio-canto-19.md](061-purgatorio-canto-19.md) | XIX | [639]–[649] | Nell'hora che non può 'l calor diurno | *Bassezza del vizio dell'accidia e sublimità del suo contrapposto, la fatica e il dolore* |
| [062-purgatorio-canto-20.md](062-purgatorio-canto-20.md) | XX | [651]–[663] | Contra miglor voler, voler mal pugna; | *La salita delle anime al cielo* |
| [063-purgatorio-canto-21.md](063-purgatorio-canto-21.md) | XXI | [665]–[674] | La sete natural che mai non satia, | *Nesso fra l'ordine di natura e il soprannaturale* |
| [064-purgatorio-canto-22.md](064-purgatorio-canto-22.md) | XXII | [675]–[685] | Già era l'angel dietro a noi rimaso, | *La virtù della giustizia* |
| [065-purgatorio-canto-23.md](065-purgatorio-canto-23.md) | XXIII | [687]–[696] | Mentre che gl'ochi per le frondi verde | *La pietà verso gli estinti, specialmente nella vera donna cristiana* |
| [066-purgatorio-canto-24.md](066-purgatorio-canto-24.md) | XXIV | [697]–708 | Nè 'l dir l'andar, nè l'andar lui più lento | *Piccarda Donati e l'eroismo della verginità* |
| [067-purgatorio-canto-25.md](067-purgatorio-canto-25.md) | XXV | [709]–720 | Or' era onde 'l salir non volea storpio, | *L'apparizione degli spiriti* |
| [068-purgatorio-canto-26.md](068-purgatorio-canto-26.md) | XXVI | [721]–[731] | Mentre che sì per l'orlo, un anzi all'altro, | *La pena del fuoco a purgazione delle colpe del senso* |
| [069-purgatorio-canto-27.md](069-purgatorio-canto-27.md) | XXVII | [733]–[743] | Sì come quando e primi raggi vibra | *L'Eden in cima alla montagna dantesca del Purgatorio* |
| [070-purgatorio-canto-28.md](070-purgatorio-canto-28.md) | XXVIII | [745]–[758] | Vago già di cerchar dentro e dintorno | *La fontana dell'Eden* |
| [071-purgatorio-canto-29.md](071-purgatorio-canto-29.md) | XXIX | [759]–[769] | Cantando come donna innamorata, | *Il carro immaginato dal Poeta in questo canto e la Chiesa* |
| [072-purgatorio-canto-30.md](072-purgatorio-canto-30.md) | XXX | [771]–[780] | Quando'l septentrion del primo cielo, | *La visione di Beatrice* |
| [073-purgatorio-canto-31.md](073-purgatorio-canto-31.md) | XXXI | [781]–[791] | O tu, che se' di là dal fiume sacro, | *La confessione* |
| [074-purgatorio-canto-32.md](074-purgatorio-canto-32.md) | XXXII | [793]–[804] | Tant'eran gl'ochi miei fixi et attenti | *La scienza del bene e del male* |
| [075-purgatorio-canto-33.md](075-purgatorio-canto-33.md) | XXXIII | [805]–[815] | Deus, venerunt gentes, alternando, | *Il trionfo finale del bene* |

### The Paradiso

The cantica's half-title (p. [817]) opens the file of the first canto, whose first page has the heading *Incipit Paradisus* above the *Summarium*.

| File | Canto | Pages | First line | Essay |
|---|---|---|---|---|
| [076-paradiso-canto-01.md](076-paradiso-canto-01.md) | I | [817]–[833] | La gloria di colui, che tutto move, | *Il Paradiso* |
| [077-paradiso-canto-02.md](077-paradiso-canto-02.md) | II | [835]–848 | O voi che sete in piccoletta barca, | *L'idea divina nell'universo* |
| [078-paradiso-canto-03.md](078-paradiso-canto-03.md) | III | [849]–[858] | Quel sol, che pria d'amor mi scaldò 'l pecto, | *Il formale del gaudio eterno nella carità* |
| [079-paradiso-canto-04.md](079-paradiso-canto-04.md) | IV | [859]–[870] | Intra duo cibi, distanti e moventi | *Il dubbio e la certezza* |
| [080-paradiso-canto-05.md](080-paradiso-canto-05.md) | V | [871]–[880] | S'io ti fiammeggio nel caldo d'amore | *Il voto e la libertà* |
| [081-paradiso-canto-06.md](081-paradiso-canto-06.md) | VI | [881]–[894] | Poscia che Constantin l'aquila volse | *Giustiniano e le leggi* |
| [082-paradiso-canto-07.md](082-paradiso-canto-07.md) | VII | [895]–[905] | Osanna, sanctus Deus Sabbaoth, | *La creazione e la redenzione* |
| [083-paradiso-canto-08.md](083-paradiso-canto-08.md) | VIII | [907]–[918] | Solea creder lo mondo in suo periclo, | *La società e gli individui* |
| [084-paradiso-canto-09.md](084-paradiso-canto-09.md) | IX | [919]–[930] | Da poi che Karlo tuo, bella Clemenza, | *Il pianeta di venere* |
| [085-paradiso-canto-10.md](085-paradiso-canto-10.md) | X | [931]–[942] | Guardando nel suo Figlo coll'Amore, | *L'unità divina e l'unità della scienza* |
| [086-paradiso-canto-11.md](086-paradiso-canto-11.md) | XI | [943]–955 | O insensata cura de' mortali, | *San Francesco e San Domenico e le loro instituzioni* |
| [087-paradiso-canto-12.md](087-paradiso-canto-12.md) | XII | [957]–[969] | Sì tosto come l'ultima parola | *La scienza e i due Ordini di San Domenico e di San Francesco* |
| [088-paradiso-canto-13.md](088-paradiso-canto-13.md) | XIII | [971]–982 | Imagini, chi ben intender cupe | *La generazione eterna del Verbo e la Teologia* |
| [089-paradiso-canto-14.md](089-paradiso-canto-14.md) | XIV | [983]–[993] | Dal centro al cerchio, e dal cerchio al centro, | *Se l'uomo avrà accrescimento di gaudio per la riassunzione del proprio corpo nel dì novissimo* |
| [090-paradiso-canto-15.md](090-paradiso-canto-15.md) | XV | [995]–1006 | Benigna volontà, in che si liqua | *La donna nella società cristiana* |
| [091-paradiso-canto-16.md](091-paradiso-canto-16.md) | XVI | [1007]–[1018] | O poca nostra nobiltà di sangue, | *Le anime veramente grandi* |
| [092-paradiso-canto-17.md](092-paradiso-canto-17.md) | XVII | [1019]–[1029] | Qual venne a Clymene, per accertarsi | *La prescienza divina e la libertà umana* |
| [093-paradiso-canto-18.md](093-paradiso-canto-18.md) | XVIII | [1031]–[1041] | Già si ghodea solo del suo verbo | *L'umana perfettibilità* |
| [094-paradiso-canto-19.md](094-paradiso-canto-19.md) | XIX | [1043]–[1054] | Parea dinanzi a me coll'hale aperte | *L'unità di volere nel cuore de'giusti* |
| [095-paradiso-canto-20.md](095-paradiso-canto-20.md) | XX | [1055]–[1065] | Quando colui che tutto 'l mondo alluma | *La fede e l'imputazione* |
| [096-paradiso-canto-21.md](096-paradiso-canto-21.md) | XXI | [1067]–[1076] | Già eran gl'ochi miei refixi al volto | *Il riso de'beati in cielo* |
| [097-paradiso-canto-22.md](097-paradiso-canto-22.md) | XXII | [1077]–[1086] | Oppresso da stupor a la mia guida | *San Benedetto* |
| [098-paradiso-canto-23.md](098-paradiso-canto-23.md) | XXIII | [1087]–[1095] | Come l'augello, intra l'amate fronde, | *La Vergine Madre* |
| [099-paradiso-canto-24.md](099-paradiso-canto-24.md) | XXIV | [1097]–[1107] | O sodalitio electo a la gran cena | *Fede e ragione* |
| [100-paradiso-canto-25.md](100-paradiso-canto-25.md) | XXV | [1109]–[1118] | Se mai continga che 'l poema sacro, | *Genesi e natura della speranza* |
| [101-paradiso-canto-26.md](101-paradiso-canto-26.md) | XXVI | [1119]–[1129] | Mentr' io dubbiava per lo viso spento, | *La parola nell'uomo* |
| [102-paradiso-canto-27.md](102-paradiso-canto-27.md) | XXVII | [1131]–[1142] | Al Padre, al Figlo, allo Spirito Sancto | *Il canto nel cielo e la musica* |
| [103-paradiso-canto-28.md](103-paradiso-canto-28.md) | XXVIII | [1143]–[1154] | Poscia che contra a la vita presente | *Il moto e la quiete e l'immensità divina* |
| [104-paradiso-canto-29.md](104-paradiso-canto-29.md) | XXIX | [1155]–[1166] | Quand'amendue e figli di Latona, | *La predicazione* |
| [105-paradiso-canto-30.md](105-paradiso-canto-30.md) | XXX | [1167]–[1177] | Forse se' milia migla di lontano | *Il lume di gloria* |
| [106-paradiso-canto-31.md](106-paradiso-canto-31.md) | XXXI | [1179]–[1189] | In forma dunque di candida rosa | *La visione in cielo* |
| [107-paradiso-canto-32.md](107-paradiso-canto-32.md) | XXXII | [1191]–[1201] | Refecto a suo piacer quel contemplante, | *Innocenza, merito e premio* |
| [108-paradiso-canto-33.md](108-paradiso-canto-33.md) | XXXIII | [1203]–[1216] | Vergine Madre, figla del tuo Figlo, | *La preghiera* |

Canto XXXII has two figures of the heavenly rose (pp. [1191] and 1193): each is given as a `[figure]` line followed by its printed labels, one per line. Canto XXXIII ends with the closing notes of the manuscripts (`[CONCLUSIO …]`, the editors' headings in brackets) and the scribe's verses, kept line by line with their gloss line.

### Appendix and index

| File | Section | Pages |
|---|---|---|
| [109-appendix.md](109-appendix.md) | *Fragmenta commentarii super Comoediam Dantis Aldigherii* by Bartholomaeus a Colle: the half-title, then his commentary on Paradiso I–III in two columns | [1217]–1233 |
| [110-index.md](110-index.md) | INDEX, the printed table of contents: one entry per line as printed, with its dot leaders and page reference | [1235]–1236 |

The fragments' two notes at the page foot are footnotes (`[^1274-1]`).
