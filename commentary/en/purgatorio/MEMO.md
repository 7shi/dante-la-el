# Review Memo

Review notes on the AI-generated translation (`verse/en/it/purgatorio/*.txt`) and commentary (`commentary/en/purgatorio/*.md`), checked against an older scholarly edition, the Temple Classics *Purgatorio* (Okey's translation, Oelsner's text and notes). The commentary was fixed by them on 2026-12-25: each canto ends with a status of what was applied to it and what is still open. The translation (`verse/`) has not been changed. The findings describe the text before the fixes, with its section ranges.

Note: the reference edition is 100+ years old, so scholarly consensus may have shifted. A difference from it is not necessarily an error.

Base text: the translations are made from the Italian of [dante-corpus](https://github.com/7shi/dante-corpus) (Project Gutenberg ebook 1000), not from the text printed in the reference. Where the readings differ (see [glossary/variants.tsv](../../../glossary/variants.tsv)), the translation is judged by the base text. Punctuation that comes from the base text (`?».`, a lowercase letter after `?` or `!` within a sentence) is not listed as an error.

## Cross-canto points

Points that run through the whole canticle. They are matters of consistency, not errors of single lines, and mostly not repeated in the sections of the cantos.

Shared by the three languages:

- **Latin and Occitan**: nearly all the Latin of the base text (hymns, psalms, Beatitudes, *Aeneid*) is translated in the verse, so that the change of language is lost, and with it Dante's way of quoting (7:82, 10:40, 10:44, 12:110, 15:38, 16:19, 19:50, 19:73, 25:121, 27:8, 27:58, 29:3, 30:11–84, 31:98, 33:1–12). The Occitan of Arnaut Daniel (26:140–147) is translated as well. The practice is not uniform: `en/` keeps 28:80 (*Delectasti*), `eo/` keeps that and 8:13, 9:140, 23:11. One decision for the canticle would help, for example the original in the verse and the translation in the commentary.
- **The name of the terraces**: the commentaries use several words for the same thing (`en/` ledge, terrace; see the memos of `el/` and `eo/` for theirs).

`en/` only:

- **Closing quotation marks**: the full stop or comma stands outside the marks in some cantos (mostly 3, 7–9, 14, 17, 19–21, 25, 27, 31, 33), as in the base text, and inside in others (mostly 1, 2, 4, 5, 10–13, 15, 16, 18, 22–24, 28). Both occur in 4, 6, 15, 22, 26, 32 and 33.
- **Spelling**: American in most cantos ("color", "honor", "vapors"), British in 8 ("honours", "favour", "neighbouring"), 13 ("colour", "centre"), 21 ("vapour", "ardour", "labour") and 28 ("colours", "flavours"). Canto 9 has both ("coloured" and "colors"), and so has Canto 28 ("vapor").

## Canto 1

References:
- Temple Classics (Okey / Oelsner): [texts/en-purgatorio/002-canto-01.md](../../../texts/en-purgatorio/002-canto-01.md)

Targets:
- [verse/en/it/purgatorio/01.txt](../../../verse/en/it/purgatorio/01.txt)
- [commentary/en/purgatorio/01.md](01.md)

### Translation (`01.txt`)

#### Issues

- **l. 95 "a plain reed"** for *giunco schietto*: the same plant is "rushes" in l. 102. Okey has "smooth rush" and "rushes". *schietto* here means "smooth, without knots", which "plain" does not say. The commentary (§§9–10) also uses "reed" throughout, so the translation and the commentary disagree at l. 102.
- **ll. 22–23 "gave heed / at the other pole"**: "gave heed" takes "to". Okey: "set my mind on the other pole".
- **ll. 134–135 "for as he picked / the humble plant, so it sprang up again"**: *qual … cotal* means that the new plant was just like the plucked one (Okey: "such as he plucked … even such did it forthwith spring up"). "as … so" reads as manner. `el/` («όπως εκείνος διάλεξε … ένα ίδιο») and `eo/` («tian … tia») keep the sense. Minor.
- **ll. 126–127 "whereupon I, who understood his purpose, / I offered him"**: redundant "I". Minor.
- **l. 115 "the morning hour"** for *l'ora mattutina*: one of two accepted senses. Okey takes *ora* as "breeze" ("the breath of morn which fled before her"). A choice, shared by `el/` and `eo/`.

#### Variant readings (no problem; recorded for reference)

- l. 15 "of the air": the base text reads *del mezzo*. Oelsner reads *dell' aer*. `el/` («αιθέρα») and `eo/` («medio») also follow the base text.

#### Good points

- l. 60 "that very little time remained to run" agrees with Okey ("very short time there was to turn").

### Commentary (`01.md`)

#### Line ranges and gaps

- **§5 `lines 28-33` / §6 `lines 34-54`**: the face lit by the four stars (ll. 37–39) and Cato's challenge (ll. 40–48) are discussed in §5, but lie in the range of §6, which speaks only of Virgil's answer. The ranges would fit better as 28–48 and 49–54.
- **§10 `lines 106-136`**: ll. 106–120 (Cato's departure, the dawn, the "trembling of the sea") and ll. 130–132 (the shore that no one sailed and returned from) receive no discussion. The last is the clear echo of Ulysses (*Inf.* xxvi), which `el/` and `eo/` both explain.

#### Content

- **Venus in Pisces (ll. 19–21)**: Oelsner notes that Venus was not in Pisces in the spring of 1300, and that Dante probably follows a tradition on the planets at the Creation. None of the three commentaries mentions it.
- **Cato's place (ll. 31 ff.)**: the commentary leaves the reason open. Oelsner names the sources: *Aen.* viii. 670 (Cato as lawgiver to the righteous), Lucan, and the praise in the *Convito*, and compares the salvation of Ripheus (*Par.* xx). Shared omission.
- **Marcia (ll. 78–80)**: Oelsner cites *Conv.* iv. 28, where her return to Cato stands for the return of the noble soul to God. Shared omission.

#### Consistent with the references

- The Pierides and Calliope (Ovid, *Metam.* v)
- The four stars as the cardinal virtues, and the "first people" as Adam and Eve
- Cato of Utica, his death in 46 BCE, and liberty as the link with the pilgrim
- The "last evening" as spiritual death
- Acheron as the "evil river"

#### Priority

1. "reed" / "rushes" (l. 95 and the commentary).
2. The ranges of §5 and §6, and the missing Ulysses echo (ll. 130–132).
3. Optional: *Aen.* viii. 670 and *Conv.* iv. 28.

### Status (2026-12-25)

Applied to the commentary:
- ranges of §§5–6 (28–48, 49–54)
- "rush" for "reed" (§§9–10 and the epilogue), against *giunco* and l. 102; *schietto* explained
- added: Venus not in Pisces in 1300 (§3), the shore of ll. 130–132 and Ulysses (§10)

Not applied:
- the sources for Cato and Marcia (*Aen.* viii. 670, *Conv.* iv. 28; optional)

Still open:
- l. 95 "a plain reed" and the other translation points above (`verse/` is not changed)

## Canto 2

References:
- Temple Classics (Okey / Oelsner): [texts/en-purgatorio/003-canto-02.md](../../../texts/en-purgatorio/003-canto-02.md)

Targets:
- [verse/en/it/purgatorio/02.txt](../../../verse/en/it/purgatorio/02.txt)
- [commentary/en/purgatorio/02.md](02.md)

### Translation (`02.txt`)

#### Issues

- **l. 36 "which do not change like mortal hair"**: *si mutan* is said of moulting (Okey: "that are not mewed like mortal hair"). "change" is weaker. Shared by `el/` («δεν αλλάζουν») and `eo/` («ne ŝanĝiĝas»). Minor.
- **ll. 52–53 "The crowd that remained there, unfamiliar / seemed with the place"**: the Italian inversion is kept and is hard to read in English. Minor.
- **ll. 95–96 "if he who takes passengers when and whom he pleases, / has several times denied me"**: a comma between subject and verb. Minor.

#### Variant readings (no problem; recorded for reference)

- l. 13 "overtaken by the morning": *sorpreso dal mattino* (base text). Oelsner reads *sul presso del mattino* ("on the approach of morn"). Shared by `el/` and `eo/`.
- l. 44 "such that merely describing him would bring blessedness": *faria beato pur descripto*. Oelsner reads *parea beato per iscritto* ("blessedness seemed writ upon him"). Shared by `el/` and `eo/`.
- l. 108 "all my sorrows": *doglie*. Oelsner reads *voglie* ("my every desire"). Shared by `el/` and `eo/`.
- l. 131 "flee toward the slope": *fuggir*. Oelsner reads *gire in*. `eo/` has «kuri» and `el/` «να τρέχει».

#### Good points

- l. 6 "when she grows longer" makes *soverchia* clear, in agreement with Oelsner's note (the nights lengthen from the autumn equinox).

### Commentary (`02.md`)

#### Line ranges and gaps

All line ranges are contiguous and fit the discussion.

- ll. 13–18 (the light compared with Mars) and ll. 55–57 (the sun driving Capricorn from mid-heaven) are not explained. Oelsner annotates the second: Capricorn stands on the meridian when Aries rises. Shared omission.

#### Content

- **The Exodus psalm (ll. 46–48)**: the commentary gives the figural sense without its source. Oelsner cites Dante's own exposition (*Ep. ad Can Grande* § 7; *Conv.* ii. 1). Worth adding, as Dante himself chose this verse to explain allegory. Shared omission.
- **The Scales falling from the hand of Night (l. 6)**: the constellation is named, but the line is not explained. Shared omission.

#### Consistent with the references

- Sunset at Jerusalem, midnight at the Ganges, sunrise in Purgatory
- Casella as a musician and friend of Dante
- The three months as the time since the Jubilee
- The mouth of the Tiber as the port of Rome and the seat of the Church
- *Amor che nella mente mi ragiona* and the *Convito*

#### Priority

1. Dante's own exposition of the psalm (*Ep. ad Can Grande* § 7).
2. Optional: a word on ll. 55–57.

### Status (2026-12-25)

Applied to the commentary:
- added: the Scales of l. 6 (§1), Dante's own exposition of the psalm (letter to Can Grande § 7, *Convivio* II, 1; §3)

Not applied:
- ll. 13–18 and 55–57 (optional)

Still open:
- the minor translation points above (`verse/` is not changed)

## Canto 3

References:
- Temple Classics (Okey / Oelsner): [texts/en-purgatorio/004-canto-03.md](../../../texts/en-purgatorio/004-canto-03.md)

Targets:
- [verse/en/it/purgatorio/03.txt](../../../verse/en/it/purgatorio/03.txt)
- [commentary/en/purgatorio/03.md](03.md)

### Translation (`03.txt`)

#### Issues

- **l. 37 "Be content, human kind, with the that"**: hardly readable, and the commentary (§3) explains "the Latin *quia*", a word that the reader does not find in the translation. Okey keeps *quia*; so does `eo/` («pri la quia»). `el/` spells it out («στο ότι κάτι είναι»).
- **ll. 100–101 "and that worthy company / “Turn back”, said, “go ahead of us then”"**: the subject is cut off from its verb and the sentence does not read as English. Shared by `eo/` («kaj tiu digna anaro / «Returnu vin», diris»).
- **ll. 133–134 "Through their curse is not so lost, / that it cannot return, eternal love"**: the inversion makes the central sentence of the canto hard to follow. Okey: "By curse of theirs man is not so lost, that eternal love may not return".

#### Variant readings (no problem; recorded for reference)

- l. 28 "nothing is shaded": *s'aombra*. Oelsner reads *s'adombra*.
- l. 50 "the most broken rocky slope": *la più rotta ruina* (base text). Oelsner reads *la più romita via* ("the way … most solitary"). Shared by `el/` and `eo/`.
- l. 56 "examined": *essaminava*. Oelsner reads *esaminando*.
- l. 64 "He looked then": *Guardò allora*. Oelsner reads *Guardò a loro* ("looked at them"). Shared by `el/` and `eo/`.
- l. 126 "this page in God": *faccia* as "page", as in Okey. `el/` («όψη») and `eo/` («aspekton») take it as "face". Both senses are accepted.

### Commentary (`03.md`)

#### Line ranges and gaps

- **§6 `lines 79-84` / §7 `lines 85-114`**: the last paragraph of §6 (the souls recoil from the shadow, and Virgil reassures them) covers ll. 88–102, which lie in the range of §7. The ranges would fit better as 79–102 and 103–114.
- **§9 `lines 124-135`**: the "page in God" that the bishop did not read (ll. 124–126) is not discussed. `el/` and `eo/` make it the centre of their section.

#### Content

- **Manfred's history (l. 112)**: the commentary does not say that he took the crown over his nephew Conradin, nor why he was excommunicated. Oelsner gives both. Shared by `el/` and `eo/`. Minor.

#### Consistent with the references

- Virgil's body moved from Brindisi to Naples
- *quia* as the knowledge *that*, against the knowledge *why*
- The incarnation as the answer to the limits of reason
- Lerici and La Turbie as the ends of Liguria
- Manfred, Benevento (1266), Clement IV, the bishop of Cosenza, the Verde as the Garigliano
- Constance, wife of Peter III of Aragon

#### Priority

1. l. 37 "the that".
2. ll. 133–134 and 100–101 (word order).
3. The range of §6, and ll. 124–126.

### Status (2026-12-25)

Applied to the commentary:
- ranges of §§6–7 (79–102, 103–114)
- added: the "page in God" of ll. 124–126 (§9)

Not applied:
- Manfred's crown and excommunication (minor)

Still open:
- l. 37 "the that", ll. 100–101 and 133–134 (`verse/` is not changed)

## Canto 4

References:
- Temple Classics (Okey / Oelsner): [texts/en-purgatorio/005-canto-04.md](../../../texts/en-purgatorio/005-canto-04.md)

Targets:
- [verse/en/it/purgatorio/04.txt](../../../verse/en/it/purgatorio/04.txt)
- [commentary/en/purgatorio/04.md](04.md)

### Translation (`04.txt`)

#### Issues

- **l. 37 "Let none of your steps be wasted"** for *Nessun tuo passo caggia*: *caggia* is "fall", and the next line (*pur su*, "ever up") gives the contrast. Okey: "Let no step of thine descend". "wasted" loses the direction. Shared by `el/` («ας μην πάει χαμένο») and `eo/` («perdiĝu»).
- **l. 46 "pull yourself as far as here"** for *infin quivi*: Virgil points to a ledge a little higher up. Okey: "so far as there". `el/` has the same slip («ως εδώ πάνω»), `eo/` is right («ĝis tien»).

#### Variant readings (no problem; recorded for reference)

- l. 26 "one climbs up Bismantova and Cacume": *in Bismantova e 'n Cacume* (base text), with Cacume as a mountain. Oelsner reads *Bismantova in cacume* ("to its summit"). Shared by `el/` and `eo/`; the commentaries agree with the translation.
- l. 129 "the angel of God": *angel* (base text). Oelsner reads *uccel* ("God's winged angel" in Okey). Shared by `el/` and `eo/`.
- l. 12 "this one is as though bound, and that one free": literal for *questa … quella*. Okey refers them the other way ("the former … bound, the latter free"), and Oelsner's note defends this. The commentary does not say which faculty is meant. Shared by `el/` and `eo/`.

### Commentary (`04.md`)

#### Line ranges and gaps

- **§1 `lines 1-6`**: its last two paragraphs explain the fifty degrees of the sun (ll. 13–16), which lie in the range of §2 (`lines 7-24`), where they are not mentioned. The ranges would fit better as 1–18 and 19–24.
- **§6 `lines 73-96`**: ll. 73–84 (Dante restates the lesson: the equator lies between the sun and winter, and is seen to the north from here and to the south by the Hebrews) receive no discussion. ll. 61–66 (Castor and Pollux, the sun as a "mirror") are only touched on. Oelsner annotates both. Shared omission.

#### Content

- **§3 "Those places can be negotiated on foot"**: the commentary lists the four places without saying where they lie or why they were proverbial. Oelsner: Sanleo in the territory of Urbino, Noli on the Ligurian coast, Bismantova south of Reggio. Minor.

#### Consistent with the references

- The unity of the soul against the plurality of souls
- Fifty degrees as three hours and twenty minutes after sunrise
- Jerusalem and Purgatory as antipodes with one horizon
- The slope that grows easier
- Belacqua as a Florentine maker of instruments, already on the way to salvation
- Noon in Purgatory, nightfall in Morocco

#### Priority

1. l. 37 *caggia*.
2. l. 46 "here" for "there".
3. The range of §1, and the missing astronomy of ll. 73–84.

### Status (2026-12-25)

Applied to the commentary:
- ranges of §§1–2 (1–18, 19–24)
- added: Castor and Pollux and the sun as a "mirror" (§5), ll. 73–84 (§6)

Not applied:
- where the four places of ll. 25–26 lie (minor)

Still open:
- l. 37 *caggia*, l. 46 "here" and the other translation points above (`verse/` is not changed)

## Canto 5

References:
- Temple Classics (Okey / Oelsner): [texts/en-purgatorio/006-canto-05.md](../../../texts/en-purgatorio/006-canto-05.md)

Targets:
- [verse/en/it/purgatorio/05.txt](../../../verse/en/it/purgatorio/05.txt)
- [commentary/en/purgatorio/05.md](05.md)

### Translation (`05.txt`)

#### Issues

- **l. 97 "There where its name becomes in vain"** for *diventa vano*: "becomes in vain" is not English. Okey: "There where its name is lost". The Archiano loses its name where it joins the Arno.
- **l. 24 ‘Have mercy’**: the Latin *Miserere* of the base text is translated, while the commentary (§3) works with the Latin word and explains it. `eo/` keeps «Miserere»; `el/` gives the liturgical «Ελέησόν με». A choice, but the English loses the psalm's familiar title.
- **l. 48 "a little slow your step"**: awkward order ("slow your step a little"). Minor.

#### Variant readings (no problem; recorded for reference)

- l. 42 "a troop that rushes": *scorre* (base text). Oelsner reads *corre*.

### Commentary (`05.md`)

#### Line ranges and gaps

All line ranges are contiguous and fit the discussion.

- ll. 37–40 (the "fiery vapors") are not explained. Oelsner: medieval science derived both shooting stars and summer lightning from burning vapours. Shared omission.
- l. 75 "the Antenori": not explained in any of the three commentaries. Oelsner: the Paduans, from their reputed founder Antenor (cf. *Antenora*, *Inf.* xxxii. 88). As Antenor is Dante's type of the traitor, the name carries a hint of treachery.

#### Consistent with the references

- The *Miserere* (Ps. 50 / 51)
- Jacopo del Cassero of Fano, podestà of Bologna, killed near Oriaco in 1298 by order of Azzo VIII of Este
- Buonconte at Campaldino (1289), and Dante on the other side
- The contrast with Guido da Montefeltro (*Inf.* xxvii)
- The uncertain identity of Pia (Oelsner reports that the old identification with a Tolomei was refuted in 1886; the commentary calls it traditional and the details uncertain)

#### Priority

1. l. 97 "becomes in vain".
2. A note on the Antenori (l. 75).

### Status (2026-12-25)

Applied to the commentary:
- added: the fiery vapors of ll. 37–40 (§4), the Antenori of l. 75 (§6)

Still open:
- l. 97 "becomes in vain", l. 24 and l. 48 (`verse/` is not changed)

## Canto 6

References:
- Temple Classics (Okey / Oelsner): [texts/en-purgatorio/007-canto-06.md](../../../texts/en-purgatorio/007-canto-06.md)

Targets:
- [verse/en/it/purgatorio/06.txt](../../../verse/en/it/purgatorio/06.txt)
- [commentary/en/purgatorio/06.md](06.md)

### Translation (`06.txt`)

#### Issues

- **ll. 75, 80 "of your land", "its native land"** for *terra*: here the word means "city" (Okey: "of thy city", "the sweet name of his city"). The point is Mantua, and the next line has "its fellow citizen". `eo/` has the stronger «lando» ("country"); `el/` («τόπος») is neutral.
- **l. 15 "drowned while running in pursuit"**: *correndo in caccia* can mean chasing or being chased, and Oelsner reports both accounts of the drowning of Guccio de' Tarlati. `el/` takes the other side («έτρεχε να ξεφύγει από τους διώκτες του»). Both are accepted; the difference is only recorded.

#### Variant readings (no problem; recorded for reference)

- l. 48 "smiling and happy": *ridere e felice* (base text). Oelsner reads *ridente*. No difference in sense.
- l. 111 "how dark is Santafiora": *oscura* (base text). Oelsner reads *sicura* ("how secure it is", ironic). Shared by `el/` and `eo/`.
- l. 130 "and slowly it flies": *e tardi*. Oelsner reads *ma tardi*.

### Commentary (`06.md`)

#### Line ranges and gaps

- **§7 `lines 85-93` / §8 `lines 94-114`**: ll. 94–96 (the beast has grown wild since you laid your hand on the bridle) still address the churchmen of §7 (Oelsner: "91–96. These lines are addressed to the priests"). §8 begins with Albert at l. 97. The ranges would fit better as 85–96 and 97–114. `el/` has the same division; `eo/` is right.

#### Content

- **§10 "Exiled in 1202"**: a wrong date. Dante was exiled in 1302 (`el/` has 1302).
- **The souls of ll. 13–21** (the Aretine killed by Ghino di Tacco, the other who drowned, Federico Novello, the Pisan and "good Marzucco", Count Orso): none of them is named or explained; §2 speaks only of "victims of murder". Oelsner annotates each (Benincasa da Laterina, Guccio de' Tarlati, the Conti Guidi, the son of Marzucco Scornigiani, the feud of the Alberti of *Inf.* xxxii). Shared omission.
- **Sordello's lament for Blacatz**: Oelsner sees in this poem, which rebukes the princes of Europe, the reason for his role here and in Canto 7. The commentary here says only that he wrote "political and moral criticism"; the one on Canto 7 mentions "a celebrated lament that rebuked contemporary rulers", without its subject. `el/` and `eo/` do not mention it at all.
- **ll. 100–102 (the judgment on Albert's blood)**: Oelsner refers it to his murder in 1308 by his nephew, and the successor to Henry VII. `el/` mentions the murder; `en/` and `eo/` do not.
- **l. 125 "a Marcellus"**: not explained in any version. Oelsner: the consul who was one of Caesar's fiercest opponents, hence any opponent of the Empire.
- **ll. 106–107 (the four families)**: not explained. Oelsner takes them as two pairs of rivals, of Verona and of Orvieto.

#### Consistent with the references

- *Zara* as a dice game
- Pierre de la Brosse and Mary of Brabant
- Palinurus and the Sibyl (*Aen.* vi), prayer cut off from God
- Sordello of Mantua, a poet in Provençal
- Justinian's law as the bridle, the empty saddle as the missing Emperor
- Albert and Rudolf of Habsburg

#### Priority

1. "1202" → 1302 (§10).
2. The souls of ll. 13–21, and Marcellus.
3. *terra* in ll. 75, 80.
4. The ranges of §7 and §8.

### Status (2026-12-25)

Applied to the commentary:
- "1202" → 1302 (§10)
- ranges of §§7–8 (85–96, 97–114), with a sentence on ll. 94–96
- added: the souls of ll. 13–21 (§2), Sordello's lament for Blacatz (§5), Albert's murder and Henry VII (§8), the four families of ll. 106–107 (§8), Marcellus (§10)
- "a shared city" for "a shared homeland" (§5), as *terra* means here

Still open:
- *terra* in ll. 75, 80 (`verse/` is not changed); l. 15 is a choice

## Canto 7

References:
- Temple Classics (Okey / Oelsner): [texts/en-purgatorio/008-canto-07.md](../../../texts/en-purgatorio/008-canto-07.md)

Targets:
- [verse/en/it/purgatorio/07.txt](../../../verse/en/it/purgatorio/07.txt)
- [commentary/en/purgatorio/07.md](07.md)

### Translation (`07.txt`)

#### Issues

- **l. 114 "wore the cord girded with every kind of worth"**: *d'ogne valor portò cinta la corda* says that he was girt with the cord of every worth (Okey: "was begirt with the cord of every worth"). As written, the cord itself is girded with something.
- **l. 96 "so that only slowly through others is she revived"** for *tardi*: Okey has "so that too late through another is she succoured". The reproach is that Rudolf's chance was missed. `el/` («αργά πια») and `eo/` («malfrue») keep "late".
- **l. 82 ‘Hail, Queen’**: the Latin *Salve, Regina* of the base text is translated in all three versions, while the commentaries use the Latin title. Minor.
- **l. 97 "comforts him by his look"** for *ne la vista lui conforta*: Okey takes *vista* as Ottokar's appearance as Sordello sees it ("looks to be comforting him"). Shared by `el/` and `eo/`. A choice.

#### Variant readings (no problem; recorded for reference)

- l. 74 "indigo, wood bright and clear": *indaco, legno …* (base text, with a comma: two things). Oelsner reads *indico legno* ("Indian wood"). Shared by `el/` and `eo/`. The commentary (§4) rightly says that the wood is uncertain.
- l. 83 "from there": *quindi*. Oelsner reads *quivi* ("there"). Shared by `el/` and `eo/`.

### Commentary (`07.md`)

#### Line ranges and gaps

- **§4 `lines 58-78` / §5 `lines 79-90`**: ll. 79–81 (the thousand scents made into one) belong to the valley, but fall in the section on the *Salve Regina* and are not discussed. The ranges would fit better as 58–81 and 82–90. `el/` and `eo/` have these ranges and treat the scents.

#### Content

- **l. 96 "through others"**: the commentary does not say who is meant. Oelsner (on vi. 97 ff.) points to Henry VII of Luxemburg. Shared omission.
- **ll. 119–120 (James and Frederick without the better inheritance)**: this contradicts Manfred's "honor of Sicily and of Aragon" (iii. 116), a well-known difficulty that Oelsner discusses at length. None of the three commentaries mentions it.

#### Consistent with the references

- Sordello's embrace, and his lament for Blacatz as the reason for his role
- The sun as an image of God, and the law of the night
- Limbo, the three theological and the four cardinal virtues
- All the rulers: Rudolf, Ottokar and Wenceslaus, Philip III, Henry of Navarre, Peter III and Charles I, Alfonso, Charles II, the three wives, Henry III and Edward I, William of Montferrat

#### Priority

1. l. 114.
2. l. 96 *tardi*.
3. The scents (ll. 79–81), and iii. 116.

### Status (2026-12-25)

Applied to the commentary:
- ranges of §§4–5 (58–81, 82–90), with a sentence on the scents of ll. 79–81
- added: *tardi* and Henry VII for "others" (§6), the difficulty with iii. 116 (§8)

Still open:
- l. 114, l. 96 "slowly" and the other translation points above (`verse/` is not changed); l. 97 is a choice

## Canto 8

References:
- Temple Classics (Okey / Oelsner): [texts/en-purgatorio/009-canto-08.md](../../../texts/en-purgatorio/009-canto-08.md)

Targets:
- [verse/en/it/purgatorio/08.txt](../../../verse/en/it/purgatorio/08.txt)
- [commentary/en/purgatorio/08.md](08.md)

### Translation (`08.txt`)

#### Issues

- **l. 13 ‘Before the ending of the light’**: a translation of *Te lucis ante*, while the commentary (§2) quotes the Latin title. `el/` does the same; `eo/` keeps the Latin. Minor.
- **l. 114 "the highest enamel"** for *sommo smalto*: literal, and unclear without a note. Okey: "the enamelled summit". Oelsner gives two senses, the top of the mountain or the Empyrean. The commentary does not explain it.
- **Spelling**: this canto has British forms ("neighbouring" l. 116, "honours" l. 124, "honoured" l. 128, "favour" l. 130), against the American forms elsewhere ("honor" iii. 116, "color" vii. 77).

#### Variant readings (no problem; recorded for reference)

- l. 80 "the viper that leads the Milanese into the field": *che Melanesi accampa* read with the Milanese as object. Okey takes them as subject ("the viper that the Milanese blazons on his shield"). Both are accepted. Shared by `el/` and `eo/`.
- l. 117 "tell it to me": *dillo*. Oelsner reads *dilla*.

### Commentary (`08.md`)

#### Line ranges and gaps

- **§1 `lines 1-3` / §2 `lines 4-15`**: the bell and the new pilgrim (ll. 4–6) are discussed in §1. The ranges would fit better as 1–6 and 7–15, as in `el/`. `eo/` has the same division as `en/`.
- **§9 `lines 109-129`**: the lamp and the wax (ll. 112–114: grace needs the fuel of free will) receive no discussion. Oelsner explains the image, and `eo/` gives it a paragraph.
- **§10 `lines 130-139`**: ll. 130–132 (the "guilty head" that twists the world) are not discussed. Oelsner compares xvi. 94–112 (Rome and its bad government) and reports that some see Boniface VIII. Shared omission.

#### Content

- **§6 (Beatrice's new marriage)**: Oelsner notes that the wedding took place only in June 1300, after the date of the journey. `el/` mentions this; `en/` and `eo/` do not. Minor.

#### Consistent with the references

- *Te lucis ante terminum* at Compline
- Green as hope; pointless swords as justice with mercy
- Nino Visconti as judge of Gallura, Giovanna, Beatrice of Este, the viper and the cock
- The three stars as the theological virtues
- Currado the younger (d. 1294) and Dante's stay in Lunigiana in 1306

#### Priority

1. The lamp and the wax (ll. 112–114), with *sommo smalto*.
2. The "guilty head" (l. 131).
3. The ranges of §1 and §2.

### Status (2026-12-25)

Applied to the commentary:
- ranges of §§1–2 (1–6, 7–15)
- added: the lamp and the wax of ll. 112–114, with *sommo smalto* (§9), the "guilty head" of l. 131 (§10)

Not applied:
- the date of Beatrice d'Este's second marriage (minor)

Still open:
- l. 114 "the highest enamel", l. 13 and the British spellings (`verse/` is not changed)

## Canto 9

References:
- Temple Classics (Okey / Oelsner): [texts/en-purgatorio/010-canto-09.md](../../../texts/en-purgatorio/010-canto-09.md)

Targets:
- [verse/en/it/purgatorio/09.txt](../../../verse/en/it/purgatorio/09.txt)
- [commentary/en/purgatorio/09.md](09.md)

### Translation (`09.txt`)

#### Issues

- **l. 140 ‘We praise you, God’**: the Latin *Te Deum laudamus* of the base text is translated, while the commentary (§10) speaks of the *Te Deum*. `el/` does the same; `eo/` keeps the Latin. Minor.

#### Variant readings (no problem; recorded for reference)

- l. 52 "the dawn that precedes the day": base text *procede*, Oelsner *precede*, the same sense. Shared by `el/` and `eo/`.
- l. 58 "the other noble figures": *l'altre genti forme*. Oelsner has *gentil forme*, the same sense.

### Commentary (`09.md`)

#### Line ranges and gaps

- **§1 `lines 1-9`**: the pilgrim's sleep and "that of Adam" (ll. 10–12) are discussed here, but they lie in §2 (10–33). The ranges would fit better as 1–12 and 13–33, as in `el/`.
- **§5 `lines 64-84` / §6 `lines 85-102`**: the question of the angel and Virgil's answer (ll. 85–93) are discussed in §5. The ranges would fit better as 64–93 and 94–102. `eo/` has the same problem.

#### Content

- **ll. 1–3 "concubine"**: the section gives the lunar dawn as one reading, but not the reason for it: Tithonus's *wife* is the solar Aurora, so his *mistress* is a second, spurious one (Oelsner). Shared omission.
- **ll. 13–15 (the swallow's laments)**: the story of Procne and Philomela is not mentioned. `el/` explains it; `eo/` also leaves it out.
- **The first of three dreams**: Oelsner points out that Dante has a dream before dawn on each night of Purgatory (here, xix and xxvii), and that each foretells what follows. Shared omission.

#### Consistent with the references

- The eagle, Ganymede and the sphere of fire
- Achilles at Scyros after Statius
- Lucia and *Inf.* ii
- The three steps with the disputed order of contrition, confession and satisfaction
- The seven P's, the gold and silver keys, Peter's preference for mercy
- Metellus and Lucan, the *Te Deum*, the organ

#### Priority

1. The ranges of §1/§2 and §5/§6.
2. "Concubine", and the three dreams.

### Status (2026-12-25)

Applied to the commentary:
- ranges of §§1–2 (1–12, 13–33) and §§5–6 (64–93, 94–102)
- added: why the "concubine" is the lunar dawn (§1), the swallow and Procne (§2), the first of the three dreams (§2)

Still open:
- l. 140 (minor; `verse/` is not changed)

## Canto 10

References:
- Temple Classics (Okey / Oelsner): [texts/en-purgatorio/011-canto-10.md](../../../texts/en-purgatorio/011-canto-10.md)

Targets:
- [verse/en/it/purgatorio/10.txt](../../../verse/en/it/purgatorio/10.txt)
- [commentary/en/purgatorio/10.md](10.md)

### Translation (`10.txt`)

#### Issues

- **l. 128 "since you are but imperfect insects"**: *quasi* is lost (Okey: "since ye are as 'twere imperfect insects"). `el/` («σαν») and `eo/` («kvazaŭ») keep the comparison. Minor.
- **l. 30 "which offered no way of ascent"** for *che dritto di salita aveva manco*: the wall is upright and lacks an ascent (Okey: "being upright, lacked means of ascent"). "Upright" is lost. The line is a known crux (see `el/`).
- **ll. 40 and 44 ‘Hail!’, ‘Behold the handmaid of God’**: the Latin *Ave* and *Ecce ancilla Dei* are translated in all three versions. Minor.

### Commentary (`10.md`)

#### Line ranges and gaps

- **§4 `lines 46-66` / §5 `lines 67-93`**: Michal at the window (ll. 67–69) is discussed in the section on David. The ranges would fit better as 46–69 and 70–93. The same holds for §4/§5 in `eo/` and §5/§6 in `el/`.
- **§9 `lines 118-126`**: the imperfect insects (ll. 127–129) belong to the image of the worm and are touched on here ("the undeveloped creature"), but lie in §10. 118–129 would fit better, as in `el/` and `eo/`.

#### Content

- **ll. 13–16 (the waning moon)**: the hour given by the setting moon, some way into the morning of the second day, is not explained. Shared omission.
- **ll. 80–81 (the eagles "upon the gold")**: the moving Roman standards are not explained. Oelsner thinks of metal eagles. Shared omission. Minor.

#### Consistent with the references

- The gate disused by misguided love, and the ban on looking back
- Polyclitus, and art above nature
- The Annunciation as the first of the examples taken from Mary's life
- David, Uzzah and Michal after 2 Samuel 6
- Trajan, the widow, Gregory and *Par.* xx
- The angelic butterfly, the corbel figures

#### Priority

1. The ranges of §4 and §5 (Michal).
2. The waning moon.

### Status (2026-12-25)

Applied to the commentary:
- ranges of §§4–5 (46–69, 70–93) and §§9–10 (118–129, 130–139)
- added: the setting moon of ll. 13–16 and the hour (§2)

Not applied:
- the eagles of ll. 80–81 (minor)

Still open:
- the Latin of ll. 40 and 44 (`verse/` is not changed)

## Canto 11

References:
- Temple Classics (Okey / Oelsner): [texts/en-purgatorio/012-canto-11.md](../../../texts/en-purgatorio/012-canto-11.md)

Targets:
- [verse/en/it/purgatorio/11.txt](../../../verse/en/it/purgatorio/11.txt)
- [commentary/en/purgatorio/11.md](11.md)

### Translation (`11.txt`)

#### Issues

No major errors found.

- **l. 105 "your ‘num-nums’ and your ‘pennies’"** for *'pappo' e 'dindi'*: a fair rendering of the two nursery words (bread and money). Neither this commentary nor the others explain them. Minor.

#### Variant readings (no problem; recorded for reference)

- l. 103 "What greater fame": *voce*. Oelsner reads *fama*. The same sense.
- l. 129 "remains down here and does not ascend up here": *qua giù … qua sù*. Oelsner reads *laggiù … quassù*.

### Commentary (`11.md`)

#### Line ranges and gaps

- **§2 `lines 16-24` / §3 `lines 25-30` / §4 `lines 31-66`**: §2 quotes and discusses ll. 34–36 (prayer for the dead), and §3 discusses ll. 43–45 (the weight of Adam's flesh). Both lie in §4.
- **§5 `lines 67-90`**: Omberto speaks until l. 72, but his last lines fall in the section on Oderisi and are not discussed. The ranges would fit better as 16–24, 25–36, 37–72 and 73–90, as in `el/` and `eo/`.
- **§8 `lines 109-120`**: ll. 109–114 (the soul ahead, and Florence) are discussed only in part in §9, and ll. 115–117 (the color of grass, which the sun both brings out and fades) receive no discussion. `el/` and `eo/` explain the image.

#### Content

- **ll. 97–99 (the two Guidos)**: the usual reading (Guinizzelli, Cavalcanti, Dante) is given. Oelsner reports another, Guittone of Arezzo and Guinicelli, with the arguments on both sides. Shared omission. Minor.

#### Consistent with the references

- The Lord's Prayer, the manna, the last petition for the living
- Omberto (d. 1259 at Campagnatico), the common mother
- Oderisi and Franco Bolognese; Cimabue and Giotto
- Fame as wind, the slowest sphere
- Provenzano Salvani (Montaperti 1260, Colle 1269), his begging for a friend, and Dante's exile

#### Priority

1. The ranges of §2–§5.
2. The color of grass (ll. 115–117).

### Status (2026-12-25)

Applied to the commentary:
- the quote of ll. 34–36 and its discussion moved from §2 to §3, and ranges of §§3–5 (25–45, 46–72, 73–90): §3 also discusses Adam's flesh (ll. 43–45), so it ends at 45 rather than 36
- added: ll. 109–117, Florence and the color of grass (§8)

Not applied:
- the other reading of the two Guidos (minor)

Still open:
- ll. 103 and 129 (`verse/` is not changed)

## Canto 12

References:
- Temple Classics (Okey / Oelsner): [texts/en-purgatorio/013-canto-12.md](../../../texts/en-purgatorio/013-canto-12.md)

Targets:
- [verse/en/it/purgatorio/12.txt](../../../verse/en/it/purgatorio/12.txt)
- [commentary/en/purgatorio/12.md](12.md)

### Translation (`12.txt`)

#### Issues

- **l. 84 "Think that this day never dawns again!”**: a capital after the semicolon of l. 83 (*in suso; / pensa*). "think".
- **l. 90 "the morning star appears, trembling"** for *par tremolando mattutina stella*: the Italian has no article. Oelsner prefers "a star at morn", because the morning star is a planet and does not twinkle. `el/` has the same rendering; `eo/` («matena stelo») leaves it open. Minor.
- **l. 102 "the well-governed city above Rubaconte"**: reads as if the city stood above the bridge. The church dominates the city, on the far side of the bridge (Oelsner). `el/` is clear («πέρα από τη γέφυρα»); `eo/` has the same problem.
- **l. 110 “Blessed are the poor in spirit!”**: the Latin *Beati pauperes spiritu* is translated in all three versions. Minor.

#### Variant readings (no problem; recorded for reference)

- l. 5 "with wings and oars": *con l'ali e coi remi*. Oelsner reads *con la vela* ("with sail"). Shared by `el/` and `eo/`.
- l. 19 "often weeps anew": *si ripiagne*. Oelsner reads *se ne piagne*. Shared by `el/` and `eo/`.

#### Good points

- All thirteen examples of punished pride are identified, and the acrostic V-O-M ("man") is explained.

### Commentary (`12.md`)

#### Line ranges and gaps

- **§2 `lines 10-18` / §3 `lines 19-36`**: the grief before the tombs (ll. 19–24) still belongs to the comparison of §2, where it is discussed. The ranges would fit better as 10–24 and 25–36. Shared by `el/` and `eo/`.
- **§4 `lines 37-45` / §5 `lines 46-63`**: Rehoboam (ll. 46–48) is discussed in §4. 37–48 and 49–63 would fit better.
- **§9 `lines 100-111` / §10 `lines 112-136`**: the contrast with the entrances of Hell (ll. 112–114) is discussed in §9. 100–114 and 115–136 would fit better.

#### Consistent with the references

- Oderisi and the yoke
- Lucifer and Luke 10:18, Nimrod, Niobe, Arachne, Tomyris and Cyrus, Alcmaeon and Eriphyle, Holofernes, Troy
- Noon as the sixth handmaid, the angel and the first P
- San Miniato, the ironical "well-governed", the false records and measures

#### Priority

1. l. 102.
2. l. 84 (capital).
3. The ranges of §2–§5 and §9.

### Status (2026-12-25)

Applied to the commentary:
- ranges of §§2–5 (10–24, 25–36, 37–48, 49–63) and §§9–10 (100–114, 115–136)

Still open:
- l. 102 and l. 84 (`verse/` is not changed)

## Canto 13

References:
- Temple Classics (Okey / Oelsner): [texts/en-purgatorio/014-canto-13.md](../../../texts/en-purgatorio/014-canto-13.md)

Targets:
- [verse/en/it/purgatorio/13.txt](../../../verse/en/it/purgatorio/13.txt)
- [commentary/en/purgatorio/13.md](13.md)

### Translation (`13.txt`)

#### Issues

No major errors found.

- **l. 29 ‘They have no wine’**: the Latin *Vinum non habent* is translated in all three versions, and no commentary quotes it. Minor.

#### Variant readings (no problem; recorded for reference)

- l. 8 "the cliff appears bare, and bare appears the path": *parsi … parsi* ("shows itself"). Oelsner reads *par sì … par sì*. Shared by `el/` and `eo/`.
- l. 20 "urges otherwise": *ponta*. Oelsner reads *pronta*. Shared by `el/` and `eo/`.
- l. 107 "I mend my sinful life": *rimendo*. Oelsner reads *rimondo* ("do cleanse", Okey). Shared by `el/` and `eo/` (all three right).

### Commentary (`13.md`)

#### Line ranges and gaps

- **§3 `lines 22-36` / §4 `lines 37-60`**: the whip and the bridle (ll. 37–42) are discussed in §3, and the blind beggars (ll. 61–66) in §4.
- **§5 `lines 61-72` / §6 `lines 73-96`**: Dante's scruple about seeing unseen (ll. 73–75) is discussed in §5. The ranges would fit better as 22–42, 43–66, 67–75 and 76–96.

#### Content

- **ll. 115–120 (Colle)**: the battle is the one in which Provenzano Salvani, met on the terrace below (xi. 121 ff.), was killed. Oelsner makes the link; none of the three commentaries does.
- **l. 154 "the admirals"**: said to be debated. Oelsner reports the old explanation: contractors of the harbor works, many of whom died in the unhealthy place. Shared omission.

#### Consistent with the references

- Cana, Orestes and Pylades, the love of enemies
- The whip and the bit, the litany, the haircloth, the sewn eyelids and the hawk
- The true city, the wordplay on *savia* and Sapìa, the blackbird
- Pier Pettinaio, Dante's fear of the terrace of pride, Talamone and the Diana

#### Priority

1. The ranges of §3–§6.
2. Colle and Provenzano Salvani.

### Status (2026-12-25)

Applied to the commentary:
- ranges of §§3–6 (22–42, 43–66, 67–75, 76–96)
- added: Provenzano Salvani killed at Colle (§7), the old explanation of the admirals (§10)

Still open:
- the translation points above (`verse/` is not changed)

## Canto 14

References:
- Temple Classics (Okey / Oelsner): [texts/en-purgatorio/015-canto-14.md](../../../texts/en-purgatorio/015-canto-14.md)

Targets:
- [verse/en/it/purgatorio/14.txt](../../../verse/en/it/purgatorio/14.txt)
- [commentary/en/purgatorio/14.md](14.md)

### Translation (`14.txt`)

#### Issues

- **l. 58 "I see your nephew"** for *tuo nepote*: the Italian word covers "nephew" and "grandson". Okey has "grandson", and Oelsner calls Fulcieri Rinier's grandson. All three translations and commentaries have "nephew" without a word on the other sense.
- **l. 62 "like an old beast"** for *come antica belva*: old cattle led to slaughter (Okey: "like worn-out cattle"). Understandable, but unexplained. Minor.

#### Variant readings (no problem; recorded for reference)

- l. 141 "to the right, and not forward": *in destro*. Oelsner reads *indietro* ("a step back"). Shared by `el/` and `eo/` (all three right).

### Commentary (`14.md`)

#### Line ranges and gaps

- **§2 `lines 4-21` / §3 `lines 22-42`**: Rinieri's question about the hidden name (ll. 25–30) is discussed in §2. `el/` has the same problem. 4–30 and 31–42 would fit better.
- **§5 `lines 55-63` / §6 `lines 64-87`**: the end of the prophecy (ll. 64–66) and Rinieri's distress (ll. 67–72) belong to §5, where the distress is discussed. The ranges would fit better as 55–72 and 73–87. Shared by `el/` and `eo/` (§4 and §5).

#### Content

- **ll. 64–66 (the "dismal forest")**: Oelsner explains it as Florence. No commentary mentions the image. Shared omission.
- **ll. 97–123 (the families of Romagna)**: more than fifteen names, of which this commentary names four and explains none. A short note is needed on Fabbro, Bernardin di Fosco, the Traversari and Anastagi, and on Bertinoro, which is Guido del Duca's own town and lost its Ghibellines by exile (Oelsner). The "demon" of the Pagani (l. 118) is Mainardo Pagano, known from *Inf.* xxvii. 49–51. Shared omission, except that `el/` and `eo/` explain Bernardin di Fosco.

#### Consistent with the references

- The Arno and Falterona; Casentino, Arezzo, Florence and Pisa as pigs, curs, wolves and foxes; Circe
- Fulcieri as podestà in 1303
- Envy and goods that cannot be shared, taken up in Canto XV
- Cain (*Gen.* 4:14) and Aglauros (Ovid)
- The bit, the bait and the hook

#### Priority

1. "Nephew" or "grandson" (l. 58).
2. The families of Romagna, above all Bertinoro and the Pagani.
3. The "dismal forest", and the ranges of §5 and §6.

### Status (2026-12-25)

Applied to the commentary:
- ranges of §§2–3 (4–30, 31–42) and §§5–6 (55–72, 73–87)
- Fulcieri as Rinieri's grandson, with a word on *nepote* (§5)
- added: the "dismal forest" as Florence (§5), Fabbro, Bernardino di Fosco, the Traversari and Anastagi and Bertinoro (§7), the Pagani and their "demon" (§8)

Still open:
- l. 58 "nephew" and l. 62 (`verse/` is not changed)

## Canto 15

References:
- Temple Classics (Okey / Oelsner): [texts/en-purgatorio/016-canto-15.md](../../../texts/en-purgatorio/016-canto-15.md)

Targets:
- [verse/en/it/purgatorio/15.txt](../../../verse/en/it/purgatorio/15.txt)
- [commentary/en/purgatorio/15.md](15.md)

### Translation (`15.txt`)

#### Issues

- **l. 59 "than if nothing had been said to me before"** for *che se mi fosse pria taciuto*: Dante speaks of his own silence (Okey: "than if I had kept silent at first"; *tacersi*, "to keep silent"). `eo/` has the same reading; `el/` is right («παρά αν είχα σωπάσει πριν»).
- **l. 45 ‘sharing’** for *consorte*: Dante quotes Guido's words of xiv. 87, where the translation has "a fellow sharer". The quotation should repeat the same word. `el/` has the same problem; `eo/` («kunposedanton») matches.
- **l. 57 "and burns with more charity"**: in the Italian it is the charity that burns (*più di caritate arde*; Okey: "the more of love burneth in that cloister"). `eo/` has the same reading; `el/` is right. Minor.
- **l. 38 ‘Blessed are the merciful!’**: the Latin *Beati misericordes* is translated in all three versions. Minor.

### Commentary (`15.md`)

#### Line ranges and gaps

- **§9 `lines 115-132` / §10 `lines 133-145`**: the reason for Virgil's question (ll. 133–138) is discussed in §9. The ranges would fit better as 115–138 and 139–145.

#### Content

- **ll. 1–3 (the sphere that "plays like a child")**: the hour is explained, but not the image. Oelsner explains the changing course of the Zodiac above and below the horizon. Shared omission.
- **ll. 97–98 (the strife of the gods over a city's name)**: the contest of Minerva and Neptune for Athens is not explained. Shared omission.

#### Consistent with the references

- Three in the afternoon in Purgatory, midnight in Italy
- *rifratta* as reflection, with equal angles
- Goods that shrink and goods that grow by sharing
- The two P's removed, five left
- Mary (Luke 2), Pisistratus (Valerius Maximus), Stephen (Acts 7)
- The "not-false errors"

#### Priority

1. l. 59.
2. l. 45 (the word quoted from Canto XIV).
3. The contest for Athens (ll. 97–98).

### Status (2026-12-25)

Applied to the commentary:
- ranges of §§9–10 (115–138, 139–145)
- added: the Zodiac that "plays like a child" (§1), Minerva and Neptune for Athens (§7)

Still open:
- l. 59, l. 45 "sharing", l. 57 and l. 38 (`verse/` is not changed)

## Canto 16

References:
- Temple Classics (Okey / Oelsner): [texts/en-purgatorio/017-canto-16.md](../../../texts/en-purgatorio/017-canto-16.md)

Targets:
- [verse/en/it/purgatorio/16.txt](../../../verse/en/it/purgatorio/16.txt)
- [commentary/en/purgatorio/16.md](16.md)

### Translation (`16.txt`)

#### Issues

No major errors found.

- **l. 19 ‘Lamb of God’**: the Latin *Agnus Dei* is translated in all three versions, while the commentaries use the Latin. Minor.
- **l. 101 "that good for which they hunger"** (*ond' ella è ghiotta*): *ella* can be the people or the guide (*guida*). Okey and `el/` take the guide, `en/` and `eo/` the people. A choice.

#### Variant readings (no problem; recorded for reference)

- l. 68 "just as if": *pur come*. Oelsner reads *sì come*. The same sense.

### Commentary (`16.md`)

#### Line ranges and gaps

- **§8 `lines 100-114`**: quotes ll. 127–129 and discusses the sons of Levi (ll. 130–132). Both lie in §10 (127–145), which does not mention them. A separate section 127–132 would fit better, as in `el/` and `eo/`.
- **§7 `lines 94-99`**: the bad example of the shepherd (ll. 100–102) and its consequence (ll. 103–105) are discussed here. 94–105 and 106–114 would fit better. The same holds for `el/` and `eo/` (§6 and §7).

#### Content

- **l. 97 (laws without enforcement)**: this takes up vi. 88–90 (Justinian and the empty saddle), as Oelsner notes. Shared omission. Minor.

#### Consistent with the references

- The smoke as the blindness of wrath, the *Agnus Dei*
- Marco as a man of the courts of northern Italy
- The stars and free will, the soul as a child
- The cud and the divided hoof (*Lev.* 11), the two suns, the sword and the crook
- Frederick II, the three old men, Levi, Gherardo and the open question about Gaia

#### Priority

1. The place of ll. 127–132 in the sections.
2. The range of §7.

### Status (2026-12-25)

Applied to the commentary:
- the quote of ll. 127–129 and the sons of Levi moved from §8 to a new §10 (127–132); the old §10 is now §11 (133–145)
- ranges of §§7–8 (94–105, 106–114)

Not applied:
- l. 97 and vi. 88–90 (minor)

Still open:
- ll. 19, 68 and 101 (`verse/` is not changed)

## Canto 17

References:
- Temple Classics (Okey / Oelsner): [texts/en-purgatorio/018-canto-17.md](../../../texts/en-purgatorio/018-canto-17.md)

Targets:
- [verse/en/it/purgatorio/17.txt](../../../verse/en/it/purgatorio/17.txt)
- [commentary/en/purgatorio/17.md](17.md)

### Translation (`17.txt`)

#### Issues

No major errors found.

- **ll. 68–69 ‘Blessed the peacemakers …’**: the Latin *Beati pacifici* is translated in all three versions. Minor.

#### Variant readings (no problem; recorded for reference)

- l. 97 "toward the highest good": *nel primo ben*. Oelsner reads *ne' primi ben*. Shared by `el/` and `eo/`.
- l. 107 "turn its face": *volger viso*. Oelsner reads *torcer viso*.
- l. 111 "every effect is barred from hating him": *ogne effetto*. Oelsner reads *ogni affetto* ("every affection", Okey). Shared by `el/` and `eo/` (all three right).

### Commentary (`17.md`)

#### Line ranges and gaps

- **§5 `lines 61-69` / §6 `lines 70-87`**: nightfall and the failing legs (ll. 70–75) are discussed in §5. The ranges would fit better as 61–75 and 76–87.

#### Content

- **ll. 19–21 (Procne)**: rightly says that the traditions differ. It does not add that this decides the "swallow" of ix. 13–15: if Procne is the nightingale, the swallow is Philomela (Oelsner). Shared omission. Minor.

#### Consistent with the references

- The mist and the smoke; imagination moved from heaven
- Procne, Haman (Esther), Amata (*Aen.* xii)
- The angel, help before it is asked, "evil wrath"
- The two kinds of love, and the plan of the seven terraces: another's harm, too little love, too much love

#### Priority

1. The range of §5.

### Status (2026-12-25)

Applied to the commentary:
- ranges of §§5–6 (61–75, 76–87)

Not applied:
- Procne and the swallow of ix. 13–15 (minor)

Still open:
- the translation points above (`verse/` is not changed)

## Canto 18

References:
- Temple Classics (Okey / Oelsner): [texts/en-purgatorio/019-canto-18.md](../../../texts/en-purgatorio/019-canto-18.md)

Targets:
- [verse/en/it/purgatorio/18.txt](../../../verse/en/it/purgatorio/18.txt)
- [commentary/en/purgatorio/18.md](18.md)

### Translation (`18.txt`)

#### Issues

- **l. 78 "shaped like a bucket that glows all over"**: "all over" is Oelsner's reading (*che tutto arda*; Okey: "all burning"). The base text has *che tuttor arda*, "that is still burning". `el/` («ολόκληρος πυρώνει») makes the same change; `eo/` («senĉese ardas») follows the base text.
- **l. 83 "more than the city of Mantua"** for *più che villa mantoana*: Okey has "more renowned than any Mantuan town". Both readings are known. Shared by `el/` and `eo/`.
- **ll. 94–96 "it curves its stride, / from what I saw of those approaching"**: "it" has no clear noun; the throng of l. 98 is meant. Minor.

#### Variant readings (no problem; recorded for reference)

- l. 12 "distinguishes or describes": *parta*. Oelsner reads *porti* ("imports", Okey). Shared by `el/` and `eo/`.

### Commentary (`18.md`)

#### Line ranges and gaps

- **§5 `lines 61-72` / §6 `lines 73-96`**: Beatrice's name for the power (ll. 73–75) is discussed in §5. The ranges would fit better as 61–75 and 76–96. The same holds for §5/§6 (49–72, 73–78) in `el/`.

#### Content

- **ll. 49–54 (the "substantial form")**: neither the term (the human soul) nor its "specific power" is explained, although the argument for free will rests on them. Oelsner has a long note. Shared omission.
- **ll. 79–81 (Rome, Sardinia and Corsica)**: the place of the moon in the Zodiac is not explained. Shared omission.
- **l. 83 (Pietola)**: Virgil's birthplace, the ancient Andes near Mantua, is not identified, so the line cannot be understood. Shared omission.

#### Consistent with the references

- Perception, inclination, desire; the wax and the seal
- Reason and revelation; the bee; the threshold of assent
- Mary (Luke 1:39) and Caesar at Marseille and Ilerda
- The abbot (Gherardo), Barbarossa and Milan, Alberto della Scala and Giuseppe
- The Israelites, and the Trojans who stayed in Sicily

#### Priority

1. l. 78 *tuttor*.
2. Pietola (l. 83) and the "substantial form" (l. 49).
3. The range of §5.

### Status (2026-12-25)

Applied to the commentary:
- ranges of §§5–6 (61–75, 76–96)
- added: the "substantial form" and its "specific power" (§4), the moon's path of ll. 79–81 and Pietola (§6)

Still open:
- l. 78 "all over" for *tuttor*, l. 83 and ll. 94–96 (`verse/` is not changed)

## Canto 19

References:
- Temple Classics (Okey / Oelsner): [texts/en-purgatorio/020-canto-19.md](../../../texts/en-purgatorio/020-canto-19.md)

Targets:
- [verse/en/it/purgatorio/19.txt](../../../verse/en/it/purgatorio/19.txt)
- [commentary/en/purgatorio/19.md](19.md)

### Translation (`19.txt`)

#### Issues

No major errors found.

- **l. 84 "marked the speaker otherwise hidden"** for *avvisai l'altro nascosto*: a much-discussed line. Okey and Oelsner take "the other hidden thing" as what the words implied. All three versions make it the hidden speaker (`eo/`: «la alian kaŝitan»). A choice, but the commentaries do not mention the question (see below).
- **l. 116 "converted souls"** for *l'anime converse*: Okey has "down-turned". Both senses are known. Shared by `el/` and `eo/`.
- **l. 34 "I opened my eyes"** for *mossi li occhi*: "moved" (Okey: "turned"). Shared by `el/`; `eo/` has «movis». Minor.
- **ll. 50, 73, 99, 137**: the Latin of the base text (*Qui lugent*, *Adhaesit pavimento anima mea*, *scias quod ego fui successor Petri*, *Neque nubent*) is translated in all three versions, and nothing marks it as Latin. The commentaries speak of "Latin", which the reader of the translation cannot see.

#### Variant readings (no problem; recorded for reference)

- l. 34 "the good master": *'l buon maestro*. Oelsner reads *Virgilio*. Shared by `el/` and `eo/`.
- l. 85 "turned my eyes to the eyes of my lord": *volsi li occhi a li occhi al segnor mio*. Oelsner's text has only "turned mine eyes then to my Lord" (Okey). Shared by `el/` and `eo/` (all three right).

#### Good points

- §1 is alone in saying that this is the second of the three dreams of the *Purgatorio*.

### Commentary (`19.md`)

#### Line ranges and gaps

- **§6 `lines 64-75`**: quotes and discusses ll. 118–124 (the eye and the bound hands), which lie in §9 (`lines 112-138`), where they are not discussed. Either move the passage to a section 112–126 (as in `el/` and `eo/`) or say that it anticipates.
- **§5 `lines 34-63`**: the falcon (ll. 64–69) is discussed here. 34–69 and 70–75 would fit better. Shared by `el/` and `eo/`.

#### Content

- **ll. 79–84 (why "if you come exempt from lying")**: Oelsner stresses that this is the first sign that souls may pass through a terrace without its penalty, which prepares for Statius (xxi–xxii). Shared omission.
- **l. 22 (Ulysses)**: the usual source, Cicero, *De Finibus* v. 18, is not named. Shared. Minor.

#### Consistent with the references

- *Fortuna Maior*, the Siren and the three upper terraces, the lure
- The Beatitude (Matt. 5:4), Psalm 118/119
- Adrian V (Ottobuono Fieschi), July to August 1276; the mantle
- *Neque nubent* and Revelation; Alagia, wife of Moroello Malaspina

#### Priority

1. The place of the discussion of ll. 118–124 (§6 and §9).
2. ll. 79–84: passing a terrace without the penalty.

### Status (2026-12-25)

Applied to the commentary:
- §6 now says that its quotes of ll. 118–124 anticipate Adrian's words later in the canto (they lie in the range of §9)
- ranges of §§5–6 (34–69, 70–75)
- added: "if you come exempt from lying" as the first sign of passing a terrace without its penalty (§7)

Not applied:
- Cicero as the source of Ulysses and the Siren (minor)

Still open:
- ll. 84 and 116 and the Latin (`verse/` is not changed)

## Canto 20

References:
- Temple Classics (Okey / Oelsner): [texts/en-purgatorio/021-canto-20.md](../../../texts/en-purgatorio/021-canto-20.md)

Targets:
- [verse/en/it/purgatorio/20.txt](../../../verse/en/it/purgatorio/20.txt)
- [commentary/en/purgatorio/20.md](20.md)

### Translation (`20.txt`)

#### Issues

No major errors found.

- **l. 73 "without arms"** for *Sanz'arme*: Okey has "without an army". Charles entered Florence with 500 horsemen (Oelsner), so either sense needs a word in the commentary. Shared by `el/` and `eo/`. Minor.
- **l. 136 ‘Glory in the highest’ all ‘to God’**: the Latin *Gloria in excelsis Deo* is translated in all three versions, and the split of the Italian line is kept in `en/` and `eo/`, where it only disturbs. `el/` joins the two halves. Minor.

#### Variant readings (no problem; recorded for reference)

- l. 100 "it is a response to all our prayers": *tanto è risposto*. Shared by `el/` and `eo/`.
- l. 119 "spurs us to go": *ch'ad ir ci sprona*. Oelsner reads *a dir* ("to speak", Okey). Shared by `el/` and `eo/` (all three right).
- l. 139 "We stood motionless": *No' istavamo*. Oelsner reads *Noi ci restammo*.

#### Good points

- The commentary separates Dante's story from history: the butcher, Thomas Aquinas, the order of the conquests.

### Commentary (`20.md`)

#### Line ranges and gaps

- **§9 `lines 94-108` / §10 `lines 109-151`**: Achan, Sapphira, Heliodorus, Polymestor and Crassus (ll. 109–117) and Hugh's last words (ll. 118–123) are discussed in §9. The ranges would fit better as 94–123 and 124–151.
- **§6 `lines 70-75` / §7 `lines 76-81`**: ll. 76–78 still speak of Charles of Valois. 70–78 and 79–81 would fit better.

#### Content

- **ll. 46–48 (Douai, Lille, Ghent and Bruges)**: not explained. The vengeance is the battle of Courtrai (1302), after the treachery towards the Count of Flanders in 1299 (Oelsner). Also missing in `eo/`; `el/` explains it.
- **ll. 130–132 (Delos)**: Latona and the birth of Apollo and Diana are not mentioned. `el/` and `eo/` explain them.
- **l. 76 "not land"**: the play on Charles's nickname *Senzaterra* ("Lackland") is not mentioned. Shared omission.

#### Consistent with the references

- The she-wolf and the awaited deliverer
- Mary, Fabricius, Nicholas
- Hugh Capet, Charles of Anjou, Conradin, Charles of Valois, Charles II, Anagni, the Templars
- The seven examples of avarice; the earthquake and Statius

#### Priority

1. The ranges of §9 and §10.
2. The Flemish towns and Delos.

### Status (2026-12-25)

Applied to the commentary:
- ranges of §§6–7 (70–78, 79–81) and §§9–10 (94–123, 124–151)
- added: the Flemish towns and Courtrai (§4), *Senzaterra* in l. 76 (§6), Delos and Latona (§10)

Still open:
- ll. 73, 119 and 136 (`verse/` is not changed)

## Canto 21

References:
- Temple Classics (Okey / Oelsner): [texts/en-purgatorio/022-canto-21.md](../../../texts/en-purgatorio/022-canto-21.md)

Targets:
- [verse/en/it/purgatorio/21.txt](../../../verse/en/it/purgatorio/21.txt)
- [commentary/en/purgatorio/21.md](21.md)

### Translation (`21.txt`)

#### Issues

- **l. 85 "Under the name"**: a capital in the middle of the sentence (the clause goes on from l. 84 after a comma). Read "under the name".
- **l. 11 "guarding from his feet the throng"** for *dal piè guardando la turba*: understood as taking care not to tread on the souls. Okey has "gazing at its feet on the prostrate crowd". Both are known. Shared by `el/` and `eo/`.

#### Variant readings (no problem; recorded for reference)

- l. 77 "the net / that entangles you here": *'mpiglia*. Oelsner reads *piglia*.
- l. 126 "strength to sing of men and gods": *forte a cantar*. Oelsner reads *forza a cantar*. Shared by `el/` and `eo/`.

### Commentary (`21.md`)

#### Line ranges and gaps

- **§4 `lines 31-48` / §5 `lines 49-63` / §6 `lines 64-93`**: clouds, lightning, the rainbow and earthquakes from wind (ll. 49–57) are discussed in §4; the two wills and the more than five hundred years (ll. 64–72) in §5. The ranges would fit better as 31–57, 58–75 and 76–93.

#### Content

- **l. 1 (the natural thirst)**: Dante's *Convivio* opens with Aristotle's sentence that all men naturally desire to know (*Metaphysics* i. 1). Oelsner starts from this. Shared omission.
- **l. 85 ("the name that endures longest and most honours")**: nowhere explained. It is the name of poet (Oelsner). Shared omission.
- **ll. 22–24 (the marks the angel traces)**: Virgil proves by the P's that Dante belongs with the good. Not mentioned. Shared omission. Minor.
- **Spelling**: "ardour", "labour", "vapour", "honours" here, American spelling in most other cantos.

#### Consistent with the references

- The Samaritan woman, Emmaus, Virgil's exile, the Fates
- No weather above the three steps; the earthquake and the free will
- Titus, the *Thebaid* and the *Achilleid*, Toulouse for Naples
- One more year ("one sun"), the smile, *vanitate*

#### Priority

1. l. 85 "Under".
2. The name of poet (l. 85) and the *Convivio* (l. 1).
3. The ranges of §4–§6.

### Status (2026-12-25)

Applied to the commentary:
- ranges of §§4–6 (31–57, 58–75, 76–93)
- added: the *Convivio* and Aristotle for the natural thirst (§1), the name of poet (l. 85, §6)

Not applied:
- the marks of ll. 22–24 (minor); the British spellings of this canto are in the translation

Still open:
- l. 85 "Under", l. 11 (`verse/` is not changed)

## Canto 22

References:
- Temple Classics (Okey / Oelsner): [texts/en-purgatorio/023-canto-22.md](../../../texts/en-purgatorio/023-canto-22.md)

Targets:
- [verse/en/it/purgatorio/22.txt](../../../verse/en/it/purgatorio/22.txt)
- [commentary/en/purgatorio/22.md](22.md)

### Translation (`22.txt`)

#### Issues

No major errors found.

- **l. 6 ‘sitiunt’**: here alone `en/` keeps the Latin of the base text. `el/` («διψούν») and `eo/` («soifas») translate it, although both commentaries explain the Latin word.

#### Variant readings (no problem; recorded for reference)

- l. 38 "where you cry": *chiame*. Oelsner reads *esclame*. Shared by `el/` and `eo/`.
- l. 66 "and first enlightened me in following God": *e prima appresso Dio*. Oelsner reads *poi* ("then didst light me on to God", Okey). Shared by `el/` and `eo/` (all three right).

#### Good points

- The commentary sets Virgil's l. 10 against Francesca's words on love in *Inf.* v. So does `eo/`.

### Commentary (`22.md`)

#### Line ranges and gaps

- **§2 `lines 10-12` / §3 `lines 13-36` / §4 `lines 37-45` / §5 `lines 46-75`**: Juvenal's news (ll. 13–18) is discussed in §2, and ll. 49–54 (opposite sins purged together) are quoted and discussed in §3. The first two would fit better as 10–24 and 25–36, and the passage on ll. 49–54 belongs after §4 (or §3 should say that it anticipates). `eo/` has the same division.

#### Content

- **ll. 46–48 (the shorn hair)**: not explained. The prodigal rise with shorn hair, as in *Inf.* vii. 56–57. Shared omission.
- **ll. 97–108 (the poets)**: Terence, Caecilius, Plautus, Varro, Persius, Euripides, Antiphon, Simonides and Agathon are not introduced, and the conjecture *Vario* (Varius Rufus) for *Varro* is not mentioned (Oelsner). Shared omission.
- **ll. 118–120 (the handmaids of the day)**: the hour (past ten in the morning) is not explained. Shared omission.

#### Consistent with the references

- The Beatitude divided between two terraces
- Prodigality, *auri sacra fames*, the Fourth Eclogue
- Domitian, baptism in secret, the four hundred years of sloth
- Homer, Hypsipyle, the problem of Manto
- The inverted tree; Mary, the Roman women, Daniel, the Golden Age, John the Baptist

#### Priority

1. The place of the discussion of ll. 49–54.
2. The shorn hair, the poets and the hour.

### Status (2026-12-25)

Applied to the commentary:
- ranges of §§2–3 (10–24, 25–36); the quote of ll. 49–51 and its discussion moved from §3 to §5 (46–75)
- added: the shorn hair of ll. 46–48 (§5), the Roman and Greek poets of ll. 97–108 and the conjecture *Vario* (§7), the hour past ten (§8)

Still open:
- ll. 6 and 66 (`verse/` is not changed)

## Canto 23

References:
- Temple Classics (Okey / Oelsner): [texts/en-purgatorio/024-canto-23.md](../../../texts/en-purgatorio/024-canto-23.md)

Targets:
- [verse/en/it/purgatorio/23.txt](../../../verse/en/it/purgatorio/23.txt)
- [commentary/en/purgatorio/23.md](23.md)

### Translation (`23.txt`)

#### Issues

No major errors found.

- **l. 34 "the scent of an apple"** for *pomo*: "fruit" (Okey), as in l. 68 and in `el/` and `eo/`. The tree is not an apple tree.
- **l. 11 ‘My lips, Lord’**: the Latin *Labia mea, Domine* is translated here and in `el/`. `eo/` keeps it.
- **l. 74 "led Christ willingly"** for *lieto*: "glad" (Okey). The point is that joy and pain meet, as §6 of the commentary itself explains. The same applies to `el/` («πρόθυμα»). `eo/` has «ĝoje». Minor.

#### Variant readings (no problem; recorded for reference)

- l. 47 "the altered countenance": *cangiata*. Oelsner reads *cambiata*. The sense is the same.
- l. 80 "before the hour came": *sovvenisse*. Oelsner reads *sorvenisse*.

#### Good points

- The commentary reads the praise of Nella as an answer to the coarse sonnets of the *tenzone* (Oelsner). So do `el/` and `eo/`.

### Commentary (`23.md`)

#### Line ranges and gaps

- **§9 `lines 91-108` / §10 `lines 109-133`**: the term set for the punishment (ll. 109–111) is discussed in §9. 91–111 and 112–133 would fit better.

#### Content

- **ll. 119–121 (the moon)**: "the sister of that one", full "the other day", points back to the full moon of *Inf.* xx. 127–129 and dates the journey. Not explained. Shared omission.

#### Consistent with the references

- *Miserere*, Erysichthon, Mary of Jerusalem (Josephus), *omo*
- Forese (d. 1296), the prayers of Nella, Barbagia, the women of Florence
- "Eli", the shared past, Virgil and Beatrice

#### Priority

1. l. 34 "apple".
2. The range of §9.

### Status (2026-12-25)

Applied to the commentary:
- ranges of §§9–10 (91–111, 112–133)
- added: the full moon of ll. 119–121 and *Inf.* xx (§10)

Still open:
- l. 34 "apple" (`verse/` is not changed)

## Canto 24

References:
- Temple Classics (Okey / Oelsner): [texts/en-purgatorio/025-canto-24.md](../../../texts/en-purgatorio/025-canto-24.md)

Targets:
- [verse/en/it/purgatorio/24.txt](../../../verse/en/it/purgatorio/24.txt)
- [commentary/en/purgatorio/24.md](24.md)

### Translation (`24.txt`)

#### Issues

- **l. 8 "She goes upward perhaps more slowly"** for *Ella sen va sù*: *ella* is *quell'ombra*, the shade of Statius, just named at the end of Canto 23. "She" makes Statius a woman and leaves the reader looking for one. Okey has "he". Read "He" (or "It", for the shade). The commentary does not explain the line either. The same error is in `eo/` («Ŝi»); in `el/` «Εκείνη» agrees with «σκιά» and is right.
- **l. 59 "behind the dictator"** for *dittator*: today a political word. Okey has "him who dictates". The commentary has to correct the impression in §5.
- **ll. 17–18 "so drained is / our appearance away by the diet"**: hard to read. Perhaps "since our features are so wasted by abstinence".

#### Variant readings (no problem; recorded for reference)

- l. 61 "whoever sets himself to go any further": *a gradire oltre*. Oelsner reads *a guardar oltre* ("to search farther", Okey). *gradire* is not rendered in any of the three versions.

#### Good points

- §7 sets the speed of Forese against the speed of Corso.

### Commentary (`24.md`)

#### Line ranges and gaps

- **§5 `lines 46-60` / §6 `lines 61-81`**: Bonagiunta's last words on the two styles (ll. 61–63) belong to §5. 46–63 and 64–81 would fit better. The same holds for `el/` (§4/§5) and `eo/` (§5/§6).

#### Content

- **ll. 28–33 (Ubaldino della Pila, Boniface, Messer Marchese)**: not mentioned. The *rocco* of l. 30 (the staff of the archbishops of Ravenna) is not explained either. Shared omission.
- **ll. 8–9**: that Statius delays for Virgil's sake (Oelsner on xix. 84) is not mentioned. Shared omission.

#### Consistent with the references

- Piccarda, Martin IV, Gentucca and the *benda*
- The Notary (Giacomo da Lentini), Guittone, the *dolce stil novo*
- Corso Donati (d. 1308); the second tree and Eve
- The Centaurs, Gideon (Judges 7), the last Beatitude

#### Priority

1. **l. 8 "She" for Statius.**
2. l. 59 "dictator".
3. Ubaldino, Boniface and Marchese.

### Status (2026-12-25)

Applied to the commentary:
- ranges of §§5–6 (46–63, 64–81)
- added: Statius delaying for Virgil's sake (ll. 8–9, §2), Ubaldino della Pila, Boniface and the *rocco*, Messer Marchese (ll. 28–33, §4)

Still open:
- l. 8 "She" for Statius and l. 59 "dictator" (`verse/` is not changed); the commentary names Statius

## Canto 25

References:
- Temple Classics (Okey / Oelsner): [texts/en-purgatorio/026-canto-25.md](../../../texts/en-purgatorio/026-canto-25.md)

Targets:
- [verse/en/it/purgatorio/25.txt](../../../verse/en/it/purgatorio/25.txt)
- [commentary/en/purgatorio/25.md](25.md)

### Translation (`25.txt`)

#### Issues

No major errors found.

- **l. 131 "Elice"**: the Italian form. The English name is "Helice" (Okey); the commentary also writes "Elice".
- **ll. 94–96 "arranges itself / and in that form which upon it impresses"**: the "and" (*e*) has nothing to join and the sentence breaks. Perhaps "settles itself into that form / which the soul that has halted there / impresses upon it by its power". `eo/` has the same trouble, worse.
- **ll. 121, 128**: the Latin (*Summae Deus clementiae*, *Virum non cognosco*) is translated in all three versions.

#### Variant readings (no problem; recorded for reference)

- l. 36 "they will shed light for you": *ti fiero*. Oelsner reads *ti fieno*. The sense is the same.
- l. 56 "like a sea sponge": *come spungo marino*. Oelsner reads *fungo marino* ("sea-fungus", Okey). Shared by `el/` and `eo/`.
- l. 106 "According as desires afflict us": *ci affliggono*. Okey has "prick us".

#### Good points

- The commentary explains why the embryology is needed: the same formative power shapes the body before birth and the shade after death.
- §10 notes that Ovid's Callisto is a victim of violence. So do `el/` and `eo/`.

### Commentary (`25.md`)

#### Line ranges and gaps

- **§3 `lines 16-27`**: the call to Statius (ll. 28–30) is already discussed here. 16–33 would fit better.

#### Content

- **l. 121 (the hymn)**: the commentary speaks of "a Latin hymn" without its title. As the translation gives the first line in English, the reader cannot identify it. `eo/` names *Summae Deus clementiae*. The same gap is in `el/`.

#### Consistent with the references

- Two in the afternoon; Meleager and the mirror
- Aristotelian generation, the three souls, Averroes and the "possible intellect"
- Memory, understanding and will after death; Acheron and the Tiber
- The rainbow and the flame; Mary (Luke 1:34), Diana, chaste marriage

#### Priority

1. ll. 94–96.
2. The title of the hymn.
3. "Helice".

### Status (2026-12-25)

Applied to the commentary:
- ranges of §§3–4 (16–33, 34–48)
- the hymn named, *Summae Deus clementiae* (§10); "Helice" for "Elice" (§10)

Still open:
- ll. 94–96, l. 131 "Elice" and the Latin of ll. 121, 128 (`verse/` is not changed)

## Canto 26

References:
- Temple Classics (Okey / Oelsner): [texts/en-purgatorio/027-canto-26.md](../../../texts/en-purgatorio/027-canto-26.md)

Targets:
- [verse/en/it/purgatorio/26.txt](../../../verse/en/it/purgatorio/26.txt)
- [commentary/en/purgatorio/26.md](26.md)

### Translation (`26.txt`)

#### Issues

No major errors found.

- **l. 126 "until truth, with more than one poet, overcame him"** for *fin che l’ha vinto il ver con più persone*: Okey has "but truth has prevailed at length with most persons". The line is much discussed; `el/` agrees with `en/` in sense, `eo/` with Okey. A choice.
- **Quotation marks**: full stop inside in ll. 42, 93, 114, 132, outside elsewhere in the canto (ll. 24, 66, 111).
- **ll. 140–147**: Arnaut's Provençal is translated in all three versions, and nothing in the text marks the change of language. The commentaries explain it.

#### Variant readings (no problem; recorded for reference)

- l. 36 "perhaps to learn their route": *a spïar*. Oelsner reads *ad espiar*.
- l. 75 "to die a better death": *per morir meglio*. Oelsner reads *per viver meglio* ("for a holier life", Okey). Shared by `el/` and `eo/` (all three right).
- l. 144 "the joy I hope for": *lo joi*. Oelsner reads *lo jorn* ("the day", Okey). Shared by `el/` and `eo/`.

#### Good points

- §8 connects the judgement of poets by fame with the canto's theme of desire that needs direction.

### Commentary (`26.md`)

#### Line ranges and gaps

- **§4 `lines 37-42`**: quotes and discusses ll. 82–84 (the "hermaphrodite" sin), which lie in §6 (`lines 61-99`). Shared by `el/` (§6 is 61–93) and `eo/` (§5 is 61–99). Say that the passage anticipates, or move it.

#### Content

- **ll. 76–78 (Caesar called "Queen")**: not explained. The allusion is to Nicomedes of Bithynia (Suetonius; for Dante probably Uguccione da Pisa). Shared omission.
- **ll. 43–48 (the cranes)**: not mentioned. Shared omission. Minor.
- **l. 59 (the lady above)**: taken as Beatrice without discussion. Others think of the Virgin (Oelsner). Shared by `el/` and `eo/`. Minor.

#### Consistent with the references

- The shadow on the flames, the kiss, the ants
- Sodom and Pasiphaë; Guinizzelli and the *dolce stil novo*
- Hypsipyle's sons, Lethe, Arnaut Daniel, Giraut de Bornelh, Guittone
- The Paternoster, Occitan, *affina*

#### Priority

1. Caesar and "Regina" (l. 78).
2. The place of the passage on ll. 82–84.
3. The quotation marks.

### Status (2026-12-25)

Applied to the commentary:
- §4 now says that its quote of ll. 82–84 is taken from later in the canto (it lies in the range of §6)
- added: Caesar called "Queen" and Nicomedes (ll. 76–78, §6)

Not applied:
- the cranes of ll. 43–48 and the other reading of the lady of l. 59 (minor)

Still open:
- ll. 75, 126 and 144 and the quotation marks (`verse/` is not changed)

## Canto 27

References:
- Temple Classics (Okey / Oelsner): [texts/en-purgatorio/028-canto-27.md](../../../texts/en-purgatorio/028-canto-27.md)

Targets:
- [verse/en/it/purgatorio/27.txt](../../../verse/en/it/purgatorio/27.txt)
- [commentary/en/purgatorio/27.md](27.md)

### Translation (`27.txt`)

#### Issues

No major errors found.

- **ll. 8, 58**: the Latin (*Beati mundo corde*, *Venite, benedicti Patris mei*) is translated in all three versions.
- **l. 98 "through a meadow"** for *per una landa*: "plain" (Okey). `el/` and `eo/` have "plain". Minor.

#### Variant readings (no problem; recorded for reference)

- l. 32 "enter safely": *entra sicuro*. Oelsner reads *oltre sicuro* ("onward come securely", Okey).
- ll. 74–75 "had broken in us / the power to climb farther and the delight in it": *la possa del salir più e ’l diletto*. The printed edition has *più che il diletto* ("the power, rather than the desire", Okey). The difference is not listed in `variants.tsv`. Shared by `el/` and `eo/` (all three right).
- l. 81 "tends them in their rest": *di posa serve*. Oelsner reads *poggiato serve*.

#### Good points

- §9 explains the two senses of *arte* (ll. 130 and 132), and §7 names the three dreams. `el/` also counts the dreams; `eo/` does not.

### Commentary (`27.md`)

#### Line ranges and gaps

All line ranges are contiguous and fit the discussion.

#### Content

- **l. 6 (the angel)**: Oelsner supposes that this angel strikes off the last P, and sees in the flame also the wall of fire around Eden, through which every soul must pass (so Statius too). Not mentioned. Shared omission.
- **ll. 43–45 (Virgil's smile)**: that Dante answers the name of Beatrice with earthly love, and that Virgil smiles at this, is not mentioned. Shared omission. Minor.
- **l. 142 (crown and mitre)**: Oelsner's key is *De Monarchia* iii: in the state of innocence man needs neither Empire nor Church. The commentary has the two powers, but not this reason. Shared omission.

#### Consistent with the references

- Jerusalem, Ebro, Ganges and the Mount
- Matt. 5:8 and 25:34, Geryon, Pyramus and Thisbe
- Leah and Rachel; Matelda and Beatrice
- Temporal and eternal fire; the last words of Virgil

#### Priority

1. The reason for crown and mitre.
2. The last P and the wall of fire.

### Status (2026-12-25)

Applied to the commentary:
- added: the last P and the wall of fire around Eden (§2), the *De Monarchia* as the reason for crown and mitre (§10)

Not applied:
- Virgil's smile at ll. 43–45 (minor)

Still open:
- the Latin and ll. 74–75 (`verse/` is not changed)

## Canto 28

References:
- Temple Classics (Okey / Oelsner): [texts/en-purgatorio/029-canto-28.md](../../../texts/en-purgatorio/029-canto-28.md)

Targets:
- [verse/en/it/purgatorio/28.txt](../../../verse/en/it/purgatorio/28.txt)
- [commentary/en/purgatorio/28.md](28.md)

### Translation (`28.txt`)

#### Issues

No major errors found.

- **l. 67 "standing on the other bank"** for *da l’altra riva dritta*: Okey has "from the right bank opposite". Both are known. Shared by `el/` and `eo/`.
- **l. 112 "the other earth"** for *l’altra terra*: suggests another planet. "The other land" (Okey), the inhabited hemisphere. Minor.
- **l. 80 "Delectasti"**: kept in `en/` and `eo/`, translated in `el/` («Με εύφρανες»).

#### Variant readings (no problem; recorded for reference)

- l. 68 "handling many colours": *trattando più color*. Oelsner reads *traendo* ("gathering", Okey). Shared by `el/` and `eo/`.

#### Good points

- §1 sets the divine forest against the dark wood of *Inf.* i. So do `el/` and `eo/`.

### Commentary (`28.md`)

#### Line ranges and gaps

- **§6 `lines 76-93` / §7 `lines 94-111` / §8 `lines 112-129` / §9 `lines 130-144`**: the Fall (ll. 94–96) is discussed in §6, the seeds (ll. 112–120) in §7, Lethe and Eunoë (ll. 130–133) in §8. The ranges would fit better as 76–96, 97–120, 121–133 and 134–144. In `el/` and `eo/` the last three points apply as well (97–111, 112–132, 133–148).

#### Content

- **ll. 71–72 (Xerxes)**: not mentioned, although he is the "curb upon all human pride". `el/` and `eo/` explain him.
- **l. 40 (the lady)**: the commentary says only that historical identifications are uncertain. Oelsner, with the early commentators, takes her for Countess Matilda of Tuscany. `el/` names her, `eo/` does not.
- **Spelling**: "colours", "flavours", "practise" in the translation, American spelling in most other cantos.

#### Consistent with the references

- Classe and Aeolus, Lethe under the shade
- Leah and Matelda, Proserpina, Venus and Adonis, Hero and Leander
- *Delectasti* (Ps. 91/92), the air turned by the heavens, the seeds
- Lethe and Eunoë, the Golden Age, the smile of the poets

#### Priority

1. The ranges of §6–§9.
2. Xerxes.

### Status (2026-12-25)

Applied to the commentary:
- ranges of §§6–9 (76–96, 97–120, 121–133, 134–144)
- added: Countess Matilda as the early identification of the lady (§4), Xerxes at the Hellespont (§5)

Still open:
- l. 67 and the British spellings of the translation (`verse/` is not changed)

## Canto 29

References:
- Temple Classics (Okey / Oelsner): [texts/en-purgatorio/030-canto-29.md](../../../texts/en-purgatorio/030-canto-29.md)

Targets:
- [verse/en/it/purgatorio/29.txt](../../../verse/en/it/purgatorio/29.txt)
- [commentary/en/purgatorio/29.md](29.md)

### Translation (`29.txt`)

#### Issues

No major errors found.

- **ll. 3, 85**: the Latin (*Beati quorum tecta sunt peccata*, *Benedicta tue*) is translated in all three versions.
- **ll. 115–116 "Not that Rome with so fine a chariot / gladdened Africanus"** for *Non che Roma … rallegrasse*: the sense is "Rome not only never gladdened". "Not that" can be read as a correction. Okey: "Not only Africanus … e'er rejoiced Rome with a car so fair". Shared by `el/` and `eo/`. Minor.

#### Variant readings (no problem; recorded for reference)

- l. 62 "so with longing for the living lights": *sì ne l’affetto*. Oelsner reads *nell’ aspetto* ("only for the vision", Okey). All three right.
- l. 67 "The water caught the light": *imprendëa*. Oelsner reads *splendeva* ("Bright shone", Okey).
- l. 75 "trailing pennants": *tratti pennelli* is a known crux (pennons or brushes). `en/` and `eo/` have pennants, `el/` has brushes. All possible.

#### Good points

- Clear survey of the pageant, with a distinction between settled identifications and open ones (the two wheels).

### Commentary (`29.md`)

#### Line ranges and gaps

- **§3 quote of ll. 55–57**: outside the range of §3 (28–42). Virgil's wonder belongs to §4 (43–78). The same in `el/` (§3 `lines 25-42`). `eo/` has it in the right place.
- **§2 `lines 4-27` / §3 `lines 28-42`**: the thought of ll. 28–30 is discussed in §2 → 4–30, 31–42.
- **§6 `lines 88-96` / §7 `lines 97-114` / §8 `lines 115-132`**: Ezekiel and John (ll. 100–105) are discussed in §6, the Roman triumphs and the car of the Sun (ll. 115–120) in §7 → 88–105, 106–120, 121–132. The same in `el/`.
- **§9 `lines 133-144` / §10 `lines 145-154`**: the red crowns (ll. 145–150) are discussed in §9 → 133–150, 151–154.

#### Content

- **ll. 47–49 (the "common object")**: Aristotle's distinction of proper and common sensibles, the key to this passage (Oelsner), is not explained. Shared omission. Readers of all three translations meet "common object" without a note.
- **ll. 109–111 (the wings between the bands)**: not discussed. Shared omission. Oelsner gives Butler's reading, mercy and justice.
- **l. 93 (the green leaves of the creatures)**: hope, not mentioned. Shared omission. Minor.
- **l. 81 (ten paces) and l. 131 (purple)**: only `eo/` explains them.
- **l. 118 (Phaethon)**: "an inadequate charioteer" is mentioned but not named. `el/` names him.

#### Consistent with the references

- Ps. 31/32, the veil of Eve, Helicon and Urania
- The candlesticks and the seven gifts, Delia, the rainbow
- 24 elders, four creatures with Argus, chariot and griffin
- The seven virtues, Luke and Paul, the four Epistles, John asleep

#### Priority

1. The ranges of §2, §3 and §6–§10, with the quote of ll. 55–57.
2. The "common object".

### Status (2026-12-25)

Applied to the commentary:
- ranges of §§2–3 (4–30, 31–42), §§6–8 (88–105, 106–120, 121–132) and §§9–10 (133–150, 151–154)
- the quote of ll. 55–57 and Virgil's wonder moved from §3 to §4, whose range holds them
- added: the "common object" after Aristotle (§4), the wings between the bands (§7)

Not applied:
- the green leaves of l. 93 (minor)

Still open:
- the Latin and l. 116 (`verse/` is not changed)

## Canto 30

References:
- Temple Classics (Okey / Oelsner): [texts/en-purgatorio/031-canto-30.md](../../../texts/en-purgatorio/031-canto-30.md)

Targets:
- [verse/en/it/purgatorio/30.txt](../../../verse/en/it/purgatorio/30.txt)
- [commentary/en/purgatorio/30.md](30.md)

### Translation (`30.txt`)

#### Issues

No major errors found.

- **ll. 11, 17, 19, 21, 83–84**: all the Latin of the canto is translated in the three versions, so that the change of language, and the line of Virgil (*Manibus, oh, date lilïa plenis*) in his own words at the moment of his leaving, can no longer be seen. The commentaries explain the sources.
- **l. 19 "Blessed are you who come"**: the masculine *Benedictus*, said to Beatrice, cannot be seen in English, and the commentary does not mention it. `el/` keeps it («Ευλογημένος») and `eo/` explains it. Minor.
- **l. 115 "in his early life"** for *ne la sua vita nova*: shared by all three. Oelsner argues against it ("in his new life", Okey). A choice, and the commentary mentions the book.

#### Variant readings (no problem; recorded for reference)

- l. 72 "reserves the more burning words for later": *dietro reserva*. Oelsner prints *di retro serva*. No difference in sense.
- l. 73 "Look well here!": *Guardaci ben!* Oelsner reads *Guardami ben* ("Look at me well", Okey). `eo/` also follows the base text.
- l. 95 "as though they had said": *par che se detto avesser*. Oelsner reads *più che se* ("more than if", Okey). All three right.

#### Good points

- Distinguishes well between Dido's flame and Dante's, and between the tears for Virgil and the tears of repentance.

### Commentary (`30.md`)

#### Line ranges and gaps

All line ranges are contiguous and fit the discussion.

#### Content

- **ll. 124–135 (the "others" and the dream)**: Oelsner's references are missing: the *donna gentile* (who is Philosophy in the *Convivio*), the time with Forese (Canto 23), the last vision of the *Vita nuova* (l. 134). Shared omission.
- **l. 63 (the name "of necessity")**: the rule of *Conv.* i. 2, that a writer should not speak of himself without cause, is not given. Shared omission.
- **ll. 13–15 (the last trump) and 58–60 (the admiral)**: neither of the two similes is discussed. Shared omission.
- **l. 89 ("the land that loses shadow")**: Africa, not explained. Shared omission.
- **ll. 34–36, 42**: the ten years since her death and the ninth year of the first meeting are mentioned only in `el/`.

#### Consistent with the references

- The seven stars and the Empyrean, *Song of Songs* 4:8, *Æn.* vi and iv
- White, green, red; Minerva's olive
- The name of Dante, Ps. 30/31, the snow of the Apennines
- 1290, false images of good, *Inf.* ii, Lethe

#### Priority

1. The *donna gentile* and the dream.
2. The two similes.

### Status (2026-12-25)

Applied to the commentary:
- added: the last trump of ll. 13–15 (§2), the admiral of ll. 58–60 (§5), the *donna gentile* and the other readings of "another" (§8), the last vision of the *Vita Nuova* (§9)

Not applied:
- *Conv.* i. 2 for the name, Africa for l. 89, the ten years and the ninth year (minor)

Still open:
- the Latin of the canto (`verse/` is not changed)

## Canto 31

References:
- Temple Classics (Okey / Oelsner): [texts/en-purgatorio/032-canto-31.md](../../../texts/en-purgatorio/032-canto-31.md)

Targets:
- [verse/en/it/purgatorio/31.txt](../../../verse/en/it/purgatorio/31.txt)
- [commentary/en/purgatorio/31.md](31.md)

### Translation (`31.txt`)

#### Issues

No major errors found.

- **l. 98 "You will sprinkle me"**: the Latin *Asperges me* is translated in all three versions, with a future here, an imperative in `el/` («Ράντισέ με») and `eo/` («Aspergu min»).
- **l. 42 "the wheel turns itself against the cutting edge"**: it is a grindstone (*rota*, Okey "the grindstone"). The commentary explains it. Minor.

#### Variant readings (no problem; recorded for reference)

- l. 51 "scattered in the earth": *so’ ’n terra sparte*. Okey: "are scattered to dust".
- l. 60 "another novelty": *altra novità*. Oelsner reads *vanità* ("other vain thing", Okey). All three right.
- l. 96 "light as a skiff": *lieve come scola*. Oelsner reads *spola* ("as a shuttle", Okey). All three right.

#### Good points

- §10 rightly hears divine Wisdom, the radiance of everlasting light, in *isplendor di viva luce etterna*.

### Commentary (`31.md`)

#### Line ranges and gaps

- **§1 quote of ll. 40–42**: outside the range of §1 (1–9). These lines belong to §3 (37–57). `el/` and `eo/` have a section of their own for ll. 37–42.

#### Content

- **ll. 70–72 (Iarbas)**: neither the African king (*Æn.* iv. 196) nor the comparison with the oak is explained. Shared omission.
- **l. 77 (the "first-created beings")**: that these are the angels is not said. Shared omission.
- **l. 116 (the "emeralds")**: the eyes of Beatrice, called so for their brightness (Oelsner), are not explained. Shared omission.
- **ll. 128–129 (the food)**: explained well, but without the source, the words of Wisdom in *Ecclus.* xxiv. Shared by `eo/`. `el/` does not discuss these lines.

#### Consistent with the references

- Confession and the grindstone, the present things
- The first arrow, Prov. 1:17, the *pargoletta* left open
- The beard, the griffin with two natures, *Asperges me* (Ps. 50/51)
- Nymphs and stars (Canto 1), eyes and smile, Parnassus

#### Priority

1. The quote of ll. 40–42.
2. Iarbas, the angels, the emeralds.

### Status (2026-12-25)

Applied to the commentary:

- The quote of ll. 40–42 moved from §1 to §3 (37–57).
- Iarbas (the Libyan king, the south wind) and the angels as the *prime creature* (l. 77) added in §6; the emeralds (l. 116, for their brightness) added in §9, and the words of Wisdom in Ecclus. xxiv as the source of ll. 128–129.

## Canto 32

References:
- Temple Classics (Okey / Oelsner): [texts/en-purgatorio/033-canto-32.md](../../../texts/en-purgatorio/033-canto-32.md)

Targets:
- [verse/en/it/purgatorio/32.txt](../../../verse/en/it/purgatorio/32.txt)
- [commentary/en/purgatorio/32.md](32.md)

### Translation (`32.txt`)

#### Issues

No major errors found.

- **l. 105 "having returned to the world beyond"** for *ritornato di là*: seen from Eden, *di là* is the world of the living ("when returned yonder", Okey). In English "the world beyond" means the next life, so that Dante seems to be told to write after his death. "when you have returned to the other side", or simply "back there". `el/` has «εκεί κάτω», `eo/` «tien».
- **l. 48 "the seed of every righteous person"** for *d’ogne giusto*: "all righteousness" (Okey; so `el/` and `eo/`). The commentary itself speaks of "the preservation of righteousness". Minor.
- **l. 72 "Rise"**: the Latin *Surgi* (the word of Christ, *Matt.* 17:7) is not marked in any of the three versions. Minor.

#### Variant readings (no problem; recorded for reference)

- l. 23 "which went before us": *procedeva*. Oelsner reads *precedeva* ("in the van", Okey).
- l. 39 "stripped of leaves and other foliage": *di foglie e d’altra fronda*. Oelsner reads *di fiori* ("of flowers", Okey). All three right.
- l. 66 "whose constant watchfulness": *pur vegghiar*. Oelsner reads *più vegghiar* ("whose longer vigil", Okey).

#### Good points

- Keeps the disputed points open (the dragon, the glance of the woman), and separates the holy foundation from its corruption.

### Commentary (`32.md`)

#### Line ranges and gaps

- **§1 `lines 1-3` / §2 `lines 4-27` / §3 `lines 28-48`**: the warning of the virtues and the blinding (ll. 4–15) are discussed in §1, Dante, Statius and Matelda behind the wheel (ll. 28–33) in §2 → 1–15, 16–36, 37–48.
- **§5 `lines 61-81` / §6 `lines 82-105`**: Matelda at his side and the departure of the griffin (ll. 82–90) are discussed in §5 → 61–93, 94–105. The same in `eo/` (§4 `lines 61-78`).
- **§7 `lines 106-120` / §8 `lines 121-135`**: the flight of the fox (ll. 121–123) is discussed in §7 → 106–123, 124–135, as in `el/`. The same in `eo/` (§6, §7).

#### Content

- **ll. 73–75 (the apple tree)**: that the tree is Christ (*Song of Songs* 2:3) is not said, and without it the comparison with the Transfiguration has no beginning. Shared omission.
- **ll. 52–57 (spring under Aries, behind the Fishes)**: not explained. Shared omission.
- **ll. 40–42 (the trees of India)**: Virgil, *Georg.* ii, not mentioned. Shared omission. Minor.
- **ll. 136–141 (the second covering of feathers)**: the later gifts of Pippin and Charlemagne are not mentioned. Shared omission.
- **ll. 58–60 (the colour)**: `en/` and `eo/` give the blood of Christ. Only `el/` adds the purple of the Empire, which is Oelsner's explanation.

#### Consistent with the references

- Ten years, the griffin and the feather, Adam and the tree of justice
- Wood of the tree and of the Cross, Argus, the Transfiguration
- Rome in heaven, eagle, fox, second descent, dragon
- Seven heads and ten horns, harlot and giant, Avignon

#### Priority

1. l. 105 "the world beyond".
2. The apple tree.
3. The ranges of §1–§3 and §5–§8.

### Status (2026-12-25)

Applied to the commentary:

- Ranges → 1–15, 16–36, 37–48; 61–93, 94–105; 106–123, 124–135.
- The apple tree as Christ (Song of Songs 2:3) added in §5; spring under Aries, behind the Fishes (ll. 52–57) in §4; the later gifts of Pippin and Charlemagne (ll. 136–141) in §9.

Not applied:

- Virgil, *Georg.* ii for the trees of India (minor).

Still open (`verse/` is not changed):

- l. 105 "having returned to the world beyond"; the commentary does not use the phrase.

## Canto 33

References:
- Temple Classics (Okey / Oelsner): [texts/en-purgatorio/034-canto-33.md](../../../texts/en-purgatorio/034-canto-33.md)

Targets:
- [verse/en/it/purgatorio/33.txt](../../../verse/en/it/purgatorio/33.txt)
- [commentary/en/purgatorio/33.md](33.md)

### Translation (`33.txt`)

#### Issues

No major errors found.

- **ll. 1, 10–12**: the Latin (*Deus, venerunt gentes*, *Modicum, et non videbitis me*) is translated in all three versions. In ll. 10–12 the change between the words of Christ and Beatrice's own *sorelle mie dilette* is no longer visible.

#### Variant readings (no problem; recorded for reference)

- l. 74 "thus petrified": *impetrato*. Oelsner reads *impietrato*. No difference in sense.

#### Good points

- Good on the *Naiades* (the reading of the medieval Ovid), and careful with the "school" of l. 85.

### Commentary (`33.md`)

#### Line ranges and gaps

- **§3 quote of ll. 52–54**: outside the range of §3 (13–33). It belongs to §6 (52–63), which begins with these lines and does not discuss them.

#### Content

- **l. 57 ("twice despoiled")**: by Adam and by the giant (Oelsner). Not explained. Shared omission.
- **ll. 64–66 (the height and the inverted crown)**: not explained, nor the likeness to the trees of the gluttons (Canto 22). Shared omission.
- **l. 43 (DXV)**: no link with the *Veltro* of *Inf.* i. Shared omission.
- **l. 37 (the eagle without an heir)**: Oelsner's reference, *Conv.* iv. 3 on Frederick II as last emperor, is not given. Shared omission.
- **ll. 103–111 (noon, and the shade like that of the Alps)**: not discussed. Shared omission.
- **l. 112 (Euphrates and Tigris)**: Genesis only. Oelsner thinks of Boethius, who gives both rivers one source. Shared omission.
- **l. 119 (Matelda)**: that she is named here for the first and only time is not said. Shared omission. Commentaries on earlier cantos use the name already.

#### Consistent with the references

- Ps. 78/79, John 16:16, *Rev.* 17:8, the sops
- The eagle, DXV and *dux*, Themis and the Sphinx
- Five thousand years, the Elsa, Pyramus, the palmer's staff
- Lethe and Eunoë, the bridle of art, *stelle*

#### Priority

1. The quote of ll. 52–54.
2. "Twice despoiled".

### Status (2026-12-25)

Applied to the commentary:

- The quote of ll. 52–54 and its paragraphs moved from §3 to §6 (52–63).
- "Twice despoiled" (l. 57: Adam, then the giant) added in §6; Frederick II as last emperor (*Conv.* iv. 3) in §4; the Greyhound of *Inferno* i in §5; the height and the inverted crown (ll. 64–66, like the tree in Canto xxii) in §7; noon and the pale shade (ll. 103–111), Boethius for the one source (l. 112) and the first naming of Matelda (l. 119) in §9.
