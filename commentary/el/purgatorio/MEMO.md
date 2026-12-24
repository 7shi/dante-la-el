# Review Memo

Review notes on the AI-generated Greek translation (`verse/el/it/purgatorio/*.txt`) and commentary (`commentary/el/purgatorio/*.md`), checked against an older scholarly edition, the Temple Classics *Purgatorio* (Okey's translation, Oelsner's text and notes). The commentary was fixed by them on 2026-12-25: each canto ends with a status of what was applied to it and what is still open. The translation (`verse/`) has not been changed. The findings describe the text before the fixes, with its section ranges.

Note: the reference edition is 100+ years old, so scholarly consensus may have shifted. A difference from it is not necessarily an error.

Base text: the translations are made from the Italian of [dante-corpus](https://github.com/7shi/dante-corpus) (Project Gutenberg ebook 1000), not from the text printed in the reference. Where the readings differ (see [glossary/variants.tsv](../../../glossary/variants.tsv)), the translation is judged by the base text. Punctuation that comes from the base text (`?».`, a lowercase letter after `?` or `!` within a sentence) is not listed as an error.

## Cross-canto points

Points that run through the whole canticle. For the Latin and Occitan of the base text, see the same section of the English memo. `el/` translates also 28:80 (*Delectasti*).

- **Full stop before a small letter**: the sentence goes on in the next line, and the base text has a comma, a colon or a semicolon (1:3, 4:27, 6:3, 6:39, 10:90, 12:6, 15:70, 16:7, 18:78, 20:1, 21:69, 25:3, 25:123, 27:12, 33:3). «·» or «,» is wanted. (24:133 looks the same but follows the base text.)
- **No full stop after «;»» and «!»»**: most cantos write «;».» as the base text does (*?».*), but it is missing in 1:41, 1:48, 5:6, 5:93, 5:108, 12:84, 12:96, 12:120, 13:34, 13:122, 13:132, 13:140, 14:3, 15:27, 15:45, 15:63, 15:105, 15:108, 15:123, 17:69, 20:19, 20:117, 22:24, 22:41, 22:63, 23:13, 23:30, 23:42, 23:54, 27:8, 29:3, 29:21, 29:63, 29:87. In a few of these the base text has no full stop either; the point is only that the cantos differ.
- **Capital letter in the middle of a sentence**: 15:4, 22:4, 26:85, 29:113, 32:58, 32:76.
- **Apostrophes**: straight (') in Cantos 2, 3, 4, 8, 9, 10 and 26, «’» elsewhere.
- **The name of the terraces**: διάζωμα (10–12, 15, 21), εξώστης (13), κύκλος (19, 24, 25), αναβαθμίδα (22, 23), βαθμίδα (17, 18, 20, 26, 27).
- **Spelling of names**: Στάτιου / Στατίου, Γκουινιτσέλι (11) / Γκουινιτσέλλι (24, 26), Μάντοβα (7, 18) / Μάντουα (6), Νάπολη (3) / Νεάπολη (21), Εμπύριος (30) / Εμπύρειο (33).

## Canto 1

References:
- Temple Classics (Okey / Oelsner): [texts/en-purgatorio/002-canto-01.md](../../../texts/en-purgatorio/002-canto-01.md)

Targets:
- [verse/el/it/purgatorio/01.txt](../../../verse/el/it/purgatorio/01.txt)
- [commentary/el/purgatorio/01.md](01.md)

See also the `## Canto 1` section of the English memo, [commentary/en/purgatorio/MEMO.md](../../en/purgatorio/MEMO.md), for the shared points (Venus in Pisces, the sources for Cato, Marcia in the *Convito*, *ora* in l. 115).

### Translation (`01.txt`)

#### Issues

- **l. 3 «σκληρή.»**: a period before a lowercase «και» (l. 4). The base text has a semicolon (*sì crudele;*), so «·» is wanted.
- **ll. 53, 91 «μια γυναίκα»** for *donna*: Okey has "a lady". The word loses the courtly tone that Virgil uses of Beatrice. Minor.

#### Variant readings (no problem; recorded for reference)

- l. 15 «του αιθέρα»: *del mezzo* (base text); Oelsner reads *dell' aer*.

### Commentary (`01.md`)

#### Line ranges and gaps

- **§2 `lines 10-21`**: ll. 10–12 (the magpies, the Pierides) belong to the invocation in §1 and receive no discussion at all. `en/` and `eo/` explain the myth, and Oelsner annotates it.
- **§5 `lines 43-60`**: ll. 43–48 (the rest of Cato's questions) belong with §4, which discusses them.

#### Content

- **§7 «τη Μαρκία, σύζυγο του Κάτωνα, η οποία βρίσκεται μαζί του στο Λίμπο»**: «μαζί του» seems to refer to Cato. It is Virgil who shares Limbo with her.

#### Consistent with the references

- The four cardinal virtues, Adam and Eve, Cato and the resurrection of his body, Marcia and the Acheron
- The echo of Ulysses (*Inf.* xxvi) at ll. 130–132, which `en/` does not mention

#### Priority

1. Punctuation in l. 3.
2. Add the Pierides (ll. 10–12).
3. «μαζί του» in §7.

### Status (2026-12-25)

Applied to the commentary:
- ranges of §§1–2 (1–12, 13–21) and §§4–5 (28–48, 49–60)
- added: the Pierides (§1), Venus not in Pisces in 1300 (§2)
- «μαζί του» in §7 now says that Marcia is in Limbo with Virgil

Not applied:
- the sources for Cato and Marcia (optional; see the English memo)

Still open:
- l. 3 «σκληρή.» and the other translation points above (`verse/` is not changed)

## Canto 2

References:
- Temple Classics (Okey / Oelsner): [texts/en-purgatorio/003-canto-02.md](../../../texts/en-purgatorio/003-canto-02.md)

Targets:
- [verse/el/it/purgatorio/02.txt](../../../verse/el/it/purgatorio/02.txt)
- [commentary/el/purgatorio/02.md](02.md)

See also the `## Canto 2` section of the English memo, [commentary/en/purgatorio/MEMO.md](../../en/purgatorio/MEMO.md), for the shared variant readings (ll. 13, 44, 108, 131) and the shared omissions (*Ep. ad Can Grande* § 7, ll. 6 and 55–57).

### Translation (`02.txt`)

#### Issues

No major errors found.

- l. 36 «δεν αλλάζουν»: the sense of moulting is lost (see `en/`). Minor.

### Commentary (`02.md`)

#### Line ranges and gaps

All line ranges are contiguous and fit the discussion.

#### Consistent with the references

- The antipodes of Jerusalem and the Ganges
- The psalm of the Exodus (113 in the Vulgate)
- The Jubilee of 1300, the Tiber and Rome
- Dante's canzone and the *Convito*

#### Priority

No urgent issues.

### Status (2026-12-25)

Applied to the commentary:
- added: the Scales of l. 6 (§1), Dante's own exposition of the psalm (§4), the shared omissions of the English memo

Not applied:
- ll. 55–57 (optional; see the English memo)

Still open:
- l. 36 «δεν αλλάζουν» (minor; `verse/` is not changed)

## Canto 3

References:
- Temple Classics (Okey / Oelsner): [texts/en-purgatorio/004-canto-03.md](../../../texts/en-purgatorio/004-canto-03.md)

Targets:
- [verse/el/it/purgatorio/03.txt](../../../verse/el/it/purgatorio/03.txt)
- [commentary/el/purgatorio/03.md](03.md)

See also the `## Canto 3` section of the English memo, [commentary/en/purgatorio/MEMO.md](../../en/purgatorio/MEMO.md), for the shared variant readings (ll. 50, 64, 126) and Manfred's history.

### Translation (`03.txt`)

#### Issues

- **ll. 105, 145 «εκεί πάνω»** for *di là*: this means the world of the living, the other hemisphere (Oelsner on *Purg.* i. 86). "Up there" suggests heaven or the top of the mountain. Canto 1 (l. 86) has the clear «στον κόσμο των ζωντανών».
- **l. 49 «Τουρμπία» vs. commentary §4 «Τουρμπί»**: two forms of the same name.

### Commentary (`03.md`)

#### Line ranges and gaps

- **§4 `lines 46-54`**: its last paragraph (Dante sees the souls and proposes to ask them) covers ll. 58–63, in the range of §5.
- **§5 `lines 55-84`**: Virgil's address to the souls (ll. 73–78) is not discussed, nor the maxim that lost time grieves most the one who knows most (l. 78). `en/` gives it a section of its own.

#### Consistent with the references

- Virgil's tomb at Naples, *quia*, the Incarnation, the philosophers in Limbo
- Manfred, Benevento, the bishop (named here as Bartolomeo Pignatelli) and Clement IV, the Verde
- The thirtyfold waiting and the help of prayer

#### Priority

1. «εκεί πάνω» (ll. 105, 145).
2. «Τουρμπία» / «Τουρμπί».
3. The maxim of l. 78.

### Status (2026-12-25)

Applied to the commentary:
- ranges of §§4–5 (46–63, 64–84)
- «Τουρμπία» for «Τουρμπί» (§4), as in l. 49 of the translation
- added: Virgil's address and the maxim of l. 78 (§5)

Not applied:
- Manfred's history (minor; see the English memo)

Still open:
- «εκεί πάνω» in ll. 105, 145 (`verse/` is not changed)

## Canto 4

References:
- Temple Classics (Okey / Oelsner): [texts/en-purgatorio/005-canto-04.md](../../../texts/en-purgatorio/005-canto-04.md)

Targets:
- [verse/el/it/purgatorio/04.txt](../../../verse/el/it/purgatorio/04.txt)
- [commentary/el/purgatorio/04.md](04.md)

See also the `## Canto 4` section of the English memo, [commentary/en/purgatorio/MEMO.md](../../en/purgatorio/MEMO.md), for the shared points (l. 37 *caggia*, l. 12 *questa … quella*, the variant readings of ll. 26 and 129, the omission of ll. 73–84).

### Translation (`04.txt`)

#### Issues

- **l. 27 «να πετάξει.»**: a period before the lowercase «εννοώ» (l. 28). The base text has a semicolon (*voli;*), so «·» is wanted.
- **l. 46 «ως εδώ πάνω»** for *infin quivi*: "so far as there" (Okey).
- **l. 104 «στέκονταν στη σκιά»**: reads as "were standing", against l. 105 («όπως κάθεται κανείς») and the commentary («ψυχές καθισμένες στη σκιά»). *si stavano* means "were lounging, resting". Minor.

### Commentary (`04.md`)

#### Line ranges and gaps

- **§2 `lines 7-9`**: it discusses Manfred, the fifty degrees and the time since sunrise, which are ll. 13–16, in the range of §3 (`lines 10-30`). The ranges would fit better as 7–18 and 19–30.

#### Consistent with the references

- The unity of the soul, the fifty degrees, the antipodes, the slope that grows easier
- Belacqua, not to be confused with the souls that purge sloth
- The help of prayer from a heart in grace

#### Priority

1. Punctuation in l. 27.
2. l. 37 (shared) and l. 46.
3. The ranges of §2 and §3.

### Status (2026-12-25)

Applied to the commentary:
- ranges of §§2–3 (7–18, 19–30)
- added: Castor and Pollux and the sun as a "mirror" (§5), ll. 73–84 (§6)

Still open:
- l. 27 «να πετάξει.», l. 37, l. 46 «ως εδώ πάνω» and l. 104 (`verse/` is not changed)

## Canto 5

References:
- Temple Classics (Okey / Oelsner): [texts/en-purgatorio/006-canto-05.md](../../../texts/en-purgatorio/006-canto-05.md)

Targets:
- [verse/el/it/purgatorio/05.txt](../../../verse/el/it/purgatorio/05.txt)
- [commentary/el/purgatorio/05.md](05.md)

See also the `## Canto 5` section of the English memo, [commentary/en/purgatorio/MEMO.md](../../en/purgatorio/MEMO.md), for the shared omissions (the fiery vapours, the Antenori).

### Translation (`05.txt`)

#### Issues

No major errors found.

#### Variant readings (no problem; recorded for reference)

- l. 42: *scorre* (base text); Oelsner reads *corre*.

### Commentary (`05.md`)

#### Line ranges and gaps

All line ranges are contiguous and fit the discussion.

#### Content

- **Name**: «Οριάκο» in l. 80, «Οριάγκο» in §6 of the commentary.

#### Consistent with the references

- The psalm, Jacopo del Cassero, Azzo VIII, Buonconte and Campaldino, Guido (*Inf.* xxvii)
- The warning that the later stories on Pia are not in the poem

#### Priority

1. «Οριάκο» / «Οριάγκο».

### Status (2026-12-25)

Applied to the commentary:
- «Οριάκο» for «Οριάγκο» (§6), as in l. 80 of the translation
- added: the fiery vapours of ll. 37–40 (§4), the Antenori of l. 75 (§6)

## Canto 6

References:
- Temple Classics (Okey / Oelsner): [texts/en-purgatorio/007-canto-06.md](../../../texts/en-purgatorio/007-canto-06.md)

Targets:
- [verse/el/it/purgatorio/06.txt](../../../verse/el/it/purgatorio/06.txt)
- [commentary/el/purgatorio/06.md](06.md)

See also the `## Canto 6` section of the English memo, [commentary/en/purgatorio/MEMO.md](../../en/purgatorio/MEMO.md), for the shared points (l. 15 *in caccia*, l. 111 *oscura*, the ranges of §7 and §8, and the unexplained names: ll. 13–21, 106–107, 125, Blacatz).

### Translation (`06.txt`)

#### Issues

- **ll. 3, 39**: periods before a lowercase continuation («λύπη του. / με τον άλλον», «περιμένει εδώ. / κι εκεί»). The base text has semicolons in both places (*impara;*, *s'astalla;*), so «·» is wanted.

#### Variant readings (no problem; recorded for reference)

- l. 111 «σε τι σκοτάδι»: *oscura* (base text); Oelsner reads *sicura*.

### Commentary (`06.md`)

#### Line ranges and gaps

- **§7 `lines 85-93` / §8 `lines 94-114`**: ll. 94–96 belong to §7 (see `en/`).

#### Consistent with the references

- Pierre de la Brosse, the *Aeneid* and prayer, Sordello, Justinian, Albert and his murder in 1308, the exile of 1302

#### Priority

1. Punctuation in ll. 3 and 39.
2. The names of ll. 13–21.
3. The ranges of §7 and §8.

### Status (2026-12-25)

Applied to the commentary:
- ranges of §§7–8 (85–96, 97–114), with a sentence on ll. 94–96
- added: the souls of ll. 13–21 (§2), Sordello's lament for Blacatz (§5), the four families of ll. 106–107 (§8), Marcellus (§10)

Still open:
- the stops of ll. 3 and 39 (`verse/` is not changed); l. 15 is a choice

## Canto 7

References:
- Temple Classics (Okey / Oelsner): [texts/en-purgatorio/008-canto-07.md](../../../texts/en-purgatorio/008-canto-07.md)

Targets:
- [verse/el/it/purgatorio/07.txt](../../../verse/el/it/purgatorio/07.txt)
- [commentary/el/purgatorio/07.md](07.md)

See also the `## Canto 7` section of the English memo, [commentary/en/purgatorio/MEMO.md](../../en/purgatorio/MEMO.md), for the shared points (l. 82 *Salve, Regina*, l. 97 *vista*, ll. 74 and 83, Henry VII, the contradiction with iii. 116).

### Translation (`07.txt`)

#### Issues

No major errors found.

- **Names**: «Σορδέλλος» in this canto (translation and commentary), but «Σορντέλλο» in Cantos 6 and 8. The commentary has «Μάντοβα» where Canto 6 has «Μάντουα» (and here l. 86 «Μαντουανός»).

#### Variant readings (no problem; recorded for reference)

- l. 74 «λουλάκι, ξύλο …» and l. 83 «από εκεί»: both follow the base text (see `en/`).

### Commentary (`07.md`)

#### Line ranges and gaps

All line ranges are contiguous and fit the discussion.

#### Consistent with the references

- The rulers and their descent, the law of the night, the *Salve Regina* as a song of exiles
- The reconciliation of former enemies

#### Priority

1. «Σορδέλλος» / «Σορντέλλο», «Μάντοβα» / «Μάντουα» across Cantos 6–8.

### Status (2026-12-25)

Applied to the commentary:
- «Μάντουα» for «Μάντοβα» (the opening), as in l. 72 of Canto 6
- added: Henry VII (§6), the difficulty with iii. 116 (§8)

Still open:
- «Σορδέλλος» in the translation of Cantos 7 and 9 against «Σορντέλλο» in Cantos 6 and 8; the commentary follows the translation of each canto (`verse/` is not changed)

## Canto 8

References:
- Temple Classics (Okey / Oelsner): [texts/en-purgatorio/009-canto-08.md](../../../texts/en-purgatorio/009-canto-08.md)

Targets:
- [verse/el/it/purgatorio/08.txt](../../../verse/el/it/purgatorio/08.txt)
- [commentary/el/purgatorio/08.md](08.md)

See also the `## Canto 8` section of the English memo, [commentary/en/purgatorio/MEMO.md](../../en/purgatorio/MEMO.md), for the shared points (ll. 13, 80, 114 and the omission of l. 131).

### Translation (`08.txt`)

#### Issues

- **ll. 101–102 «γυρίζοντας πότε πότε το κεφάλι και τη ράχη της / γλείφοντας»**: without a comma after «κεφάλι» the snake seems to turn both its head and its back. The base text has one (*la testa, e 'l dosso / leccando*).
- **l. 114 «τον ανθισμένο ουράνιο λειμώνα»** for *sommo smalto*: a free rendering that settles the sense on heaven. Oelsner leaves it open. Minor.

### Commentary (`08.md`)

#### Line ranges and gaps

- **§9 `lines 109-129`**: the lamp and the wax (ll. 112–114) receive no discussion (see `en/`).

#### Content

- **Name**: «Σορντέλλο» here, «Σορδέλλος» in Canto 7.

#### Consistent with the references

- The hymn of Compline, the angels, Nino and Gallura, the three stars, the Malaspina and Lunigiana
- The date of Beatrice's second marriage

#### Priority

1. The comma in l. 101.
2. The lamp and the wax (ll. 112–114).

### Status (2026-12-25)

Applied to the commentary:
- added: the lamp and the wax of ll. 112–114, with *sommo smalto* (§9), the "guilty head" of l. 131 (§10)

Still open:
- the comma in l. 101 and l. 114 «ανθισμένο ουράνιο λειμώνα» for *sommo smalto* (`verse/` is not changed); «Σορντέλλο» follows the translation of this canto (see Canto 7)

## Canto 9

References:
- Temple Classics (Okey / Oelsner): [texts/en-purgatorio/010-canto-09.md](../../../texts/en-purgatorio/010-canto-09.md)

Targets:
- [verse/el/it/purgatorio/09.txt](../../../verse/el/it/purgatorio/09.txt)
- [commentary/el/purgatorio/09.md](09.md)

See also the `## Canto 9` section of the English memo, [commentary/en/purgatorio/MEMO.md](../../en/purgatorio/MEMO.md), for the shared points (*concubina*, the three dreams, l. 52).

### Translation (`09.txt`)

#### Issues

- **l. 112 «Επτά Π»**: the angel draws seven Latin P's, for *peccatum*. The commentary (§7) says «Το λατινικό γράμμα **P**», so the reader finds two different letters. The Greek Π has no such meaning («αμαρτία»). The same «Π» returns in xii. 121. Either P in the verse, or a note that Π stands for the Latin letter.
- **l. 140 «Εσένα, Θεέ, υμνούμε»**: translated from the Latin (see `en/`). Minor.

### Commentary (`09.md`)

#### Line ranges and gaps

All line ranges are contiguous and fit the discussion.

#### Content

- **Names**: «Σορδέλλος» in l. 58, as in Canto 7, but «Σορντέλλο» in Cantos 6 and 8. «Προκαθαρτήριο» in the introduction, but «Αντικαθαρτήριο» in Cantos 3–6 and 11.

#### Consistent with the references

- The lunar dawn, the swallow and Procne, Ganymede, Achilles, Lucia
- The steps, the keys, Metellus, the *Te Deum*

#### Priority

1. «Π» / «P».
2. The names.

### Status (2026-12-25)

Applied to the commentary:
- «Αντικαθαρτήριο» for «Προκαθαρτήριο» (the opening), as in Cantos 3–6 and 11
- §7 now says that the «Π» of the translation stands for the Latin P
- added: why the «παλλακίδα» is the lunar dawn (§1), the first of the three dreams (§2)

Still open:
- l. 112 «Επτά Π» (also xii. 121) and l. 140 (`verse/` is not changed); «Σορδέλλος» follows the translation of this canto (see Canto 7)

## Canto 10

References:
- Temple Classics (Okey / Oelsner): [texts/en-purgatorio/011-canto-10.md](../../../texts/en-purgatorio/011-canto-10.md)

Targets:
- [verse/el/it/purgatorio/10.txt](../../../verse/el/it/purgatorio/10.txt)
- [commentary/el/purgatorio/10.md](10.md)

See also the `## Canto 10` section of the English memo, [commentary/en/purgatorio/MEMO.md](../../en/purgatorio/MEMO.md), for the shared points (ll. 40 and 44, the ranges for Michal, the moon and the eagles).

### Translation (`10.txt`)

#### Issues

- **l. 30 «που η ανηφοριά του ήταν λιγότερο απότομη»**: *manco* read as "less", so that the foot of the wall is less steep. Okey (and `en/`, `eo/`) read "lacked". Both readings are known, so this is a choice. It sits uneasily beside «του ψηλού βράχου που συνεχίζει να υψώνεται» (l. 23), and the commentary does not mention it.
- **l. 120 «χτυπά τον εαυτό του»** for *si picchia*: the gesture is the beating of the breast (Okey). «χτυπά το στήθος του» would make it clear. Minor.

### Commentary (`10.md`)

#### Line ranges and gaps

- **§5 `lines 46-66` / §6 `lines 67-93`**: Michal (ll. 67–69) is discussed in §5. The ranges would fit better as 46–69 and 70–93.

#### Consistent with the references

- The gate and misguided love, the winding cleft, the three reliefs, the visible speech
- The salvation of Trajan by his return to life
- The butterfly, and the caryatids

#### Priority

1. l. 30, with a word in the commentary.
2. The ranges of §5 and §6.

### Status (2026-12-25)

Applied to the commentary:
- ranges of §§5–6 (46–69, 70–93)
- added: the setting moon of ll. 13–16 and the hour, and a word on *manco* in l. 30 (§3)

Not applied:
- the eagles of ll. 80–81 (minor)

Still open:
- l. 30 is a choice; l. 120 «χτυπά τον εαυτό του» (minor; `verse/` is not changed)

## Canto 11

References:
- Temple Classics (Okey / Oelsner): [texts/en-purgatorio/012-canto-11.md](../../../texts/en-purgatorio/012-canto-11.md)

Targets:
- [verse/el/it/purgatorio/11.txt](../../../verse/el/it/purgatorio/11.txt)
- [commentary/el/purgatorio/11.md](11.md)

See also the `## Canto 11` section of the English memo, [commentary/en/purgatorio/MEMO.md](../../en/purgatorio/MEMO.md), for the shared points (ll. 97–99, 103 and 129).

### Translation (`11.txt`)

#### Issues

- **l. 105 «μαμ» και «νάνι»**: *dindi* is a child's word for money; «νάνι» is "sleep". A free adaptation. Minor.
- **l. 65 «πέθανα εξαιτίας της»**: the feminine pronoun has no noun near it («περιφρόνησα» is a verb). «γι' αυτό πέθανα» would be clear. Minor.

### Commentary (`11.md`)

#### Line ranges and gaps

- **§7 `lines 100-102` / §8 `lines 103-117`**: §7 discusses ll. 103–108 (the text itself says «Στους στίχους 103–108»), which lie in §8. §8 quotes ll. 121–123, which lie in §9 (118–132). The ranges would fit better as 100–108, 109–126 and 127–132, with Dante's "swelling" (ll. 118–120) in the second.

#### Content

- **Names**: «Γκουλιέλμο» in l. 59, «Γουλιέλμου» in the commentary (§4). «Γκουινιτσέλι» here, «Γκουινιτσέλλι» in Cantos 24 and 26. «Αντικαθαρτήριο» again, against «Προκαθαρτήριο» in Cantos 7–9.

#### Consistent with the references

- The prayer, the manna, the wish *ramogna*, the three forms of pride
- Florence, once proud and now corrupt (ll. 112–114)
- Provenzano's thirty-one years since his death

#### Priority

1. The ranges of §7–§9.
2. The names.

### Status (2026-12-25)

Applied to the commentary:
- the quote of ll. 118–119 and its discussion moved from §9 to §8, and ranges of §§7–9 (100–108, 109–126, 127–132); §9 has a new title for what is left in it, the wait of the late repentant
- «Γκουλιέλμο» for «Γουλιέλμου» (§4), as in l. 59 of the translation
- «Αντικαθαρτήριο» in Canto 7 as well (see Canto 9)

Not applied:
- the other reading of the two Guidos (minor; see the English memo)

Still open:
- «Γκουινιτσέλι» here against «Γκουινιτσέλλι» in Cantos 24 and 26; the commentary follows the translation of each canto (`verse/` is not changed)

## Canto 12

References:
- Temple Classics (Okey / Oelsner): [texts/en-purgatorio/013-canto-12.md](../../../texts/en-purgatorio/013-canto-12.md)

Targets:
- [verse/el/it/purgatorio/12.txt](../../../verse/el/it/purgatorio/12.txt)
- [commentary/el/purgatorio/12.md](12.md)

See also the `## Canto 12` section of the English memo, [commentary/en/purgatorio/MEMO.md](../../en/purgatorio/MEMO.md), for the shared points (ll. 5, 19, 90, 110 and the range of §2/§3).

### Translation (`12.txt`)

#### Issues

- **ll. 6–7 «όσο περισσότερο μπορεί». / ξαναέγινα ίσιος**: the full stop cuts the sentence that begins in l. 4 («Μα όταν είπε …»). The base text has a semicolon (*sua barca»;*), so «μπορεί»·».
- **ll. 84, 96, 120 «ξανά!»», «άνεμο;»», «βαδίζω;»»**: the closing full stop of the base text (*raggiorna!».*, *cadi?».*, *riceve?».*) is missing, while other cantos keep it. Minor.
- **l. 121 «τα Π»**: the commentary has the Latin **P** (see Canto 9).

#### Good points

- Gives the fullest account of Alcmaeon, Eriphyle and Amphiaraus, and explains the acrostic V-O-M.

### Commentary (`12.md`)

#### Line ranges and gaps

- **§2 `lines 7-18` / §3 `lines 19-36`**: the grief before the tombs (ll. 19–24) is discussed in §2.
- **§4 `lines 37-51` / §5 `lines 52-57` / §6 `lines 58-72`**: §5 quotes ll. 40–42 (Saul) and discusses Rehoboam (ll. 46–48), which lie in §4, and Holofernes (ll. 58–60), which lies in §6.
- **§9 `lines 100-111`**: the entrances of Hell (ll. 112–114) are discussed here; 100–114 would fit better.

#### Consistent with the references

- The examples, the angel, the first P, the falsified registers and measures

#### Priority

1. The full stop in l. 6.
2. The ranges of §4–§6.

### Status (2026-12-25)

Applied to the commentary:
- ranges of §§2–3 (7–24, 25–36), §§5–6 (52–60, 61–72) and §§9–10 (100–114, 115–136)

Not applied:
- Saul and Rehoboam (ll. 40–48) stay in §5, which groups the kings: the quote of ll. 40–42 refers back to §4, whose range holds them

Still open:
- the full stop in l. 6 and the shared points of the English memo (`verse/` is not changed)

## Canto 13

References:
- Temple Classics (Okey / Oelsner): [texts/en-purgatorio/014-canto-13.md](../../../texts/en-purgatorio/014-canto-13.md)

Targets:
- [verse/el/it/purgatorio/13.txt](../../../verse/el/it/purgatorio/13.txt)
- [commentary/el/purgatorio/13.md](13.md)

See also the `## Canto 13` section of the English memo, [commentary/en/purgatorio/MEMO.md](../../en/purgatorio/MEMO.md), for the shared points (ll. 8, 20, 29, 107, Colle and Provenzano, the admirals).

### Translation (`13.txt`)

#### Issues

- **ll. 34, 132, 140 «αυτές;»», «ανασαίνοντας;»», «ξανακατέβεις;»»**: the closing full stop of the base text (*?».*) is missing, and so is the comma after «δεν σε φοβάμαι!» (l. 122, *temo!”,*). See Canto 12. Minor.

### Commentary (`13.md`)

#### Line ranges and gaps

- **§2 `lines 10-18` / §3 `lines 19-36`**: the address to the sun runs to l. 21. The ranges would fit better as 10–21 and 22–36.

#### Consistent with the references

- The three voices, the whip and the bridle, the hawk, the true city, Sapìa
- Colle in 1269, the blackbird, Pier Pettinaio, Talamone and the Diana

#### Priority

1. The ranges of §2 and §3.
2. The missing full stops.

### Status (2026-12-25)

Applied to the commentary:
- ranges of §§2–3 (10–21, 22–36)
- added: Provenzano Salvani killed at Colle (§7), the old explanation of the admirals (§10)

Still open:
- the missing full stops and the shared points of the English memo (`verse/` is not changed)

## Canto 14

References:
- Temple Classics (Okey / Oelsner): [texts/en-purgatorio/015-canto-14.md](../../../texts/en-purgatorio/015-canto-14.md)

Targets:
- [verse/el/it/purgatorio/14.txt](../../../verse/el/it/purgatorio/14.txt)
- [commentary/el/purgatorio/14.md](14.md)

See also the `## Canto 14` section of the English memo, [commentary/en/purgatorio/MEMO.md](../../en/purgatorio/MEMO.md), for the shared points (l. 58 *nepote*, l. 141, the dismal forest, the families of Romagna).

### Translation (`14.txt`)

#### Issues

- **l. 58 «τον ανιψιό σου»**: "nephew"; Oelsner has "grandson" («εγγονός»). See `en/`.
- **l. 62 «σαν παλιό θηρίο»**: "an old (long-used) beast". «γέρικο ζώο» is the sense (Okey: "worn-out cattle"). Minor.

### Commentary (`14.md`)

#### Line ranges and gaps

- **§1 `lines 1-3` / §2 `lines 4-21` / §3 `lines 22-42`**: §1 discusses ll. 10–15 (the request for consolation), and §2 discusses ll. 25–30. 1–15, 16–30 and 31–42 would fit better.
- **§5 `lines 55-63` / §6 `lines 64-87`**: Rinieri's distress (ll. 67–72) is discussed in §5 (see `en/`).

#### Consistent with the references

- The Arno, Circe, the four animals, Fulcieri, Guido's confession
- The reference forward to Canto XV; Cain, Aglauros, the bait

#### Priority

1. l. 58.
2. The families of Romagna.

### Status (2026-12-25)

Applied to the commentary:
- ranges of §§1–3 (1–15, 16–30, 31–42) and §§5–6 (55–72, 73–87)
- Fulcieri as Rinieri's grandson, with a word on *nepote* (§5)
- added: the "dismal forest" as Florence (§5), Fabbro, the Traversari and Anastagi, Bertinoro and the Pagani (§8)

Still open:
- l. 58 and l. 141 (`verse/` is not changed)

## Canto 15

References:
- Temple Classics (Okey / Oelsner): [texts/en-purgatorio/016-canto-15.md](../../../texts/en-purgatorio/016-canto-15.md)

Targets:
- [verse/el/it/purgatorio/15.txt](../../../verse/el/it/purgatorio/15.txt)
- [commentary/el/purgatorio/15.md](15.md)

See also the `## Canto 15` section of the English memo, [commentary/en/purgatorio/MEMO.md](../../en/purgatorio/MEMO.md), for the shared points (l. 38, the sphere, the contest for Athens).

### Translation (`15.txt`)

#### Issues

- **l. 45 «“αποκλεισμό” και “συντροφιά”»**: Dante quotes xiv. 87, where the translation has «να αποκλείσεις όποιον θα τα μοιραζόταν». «συντροφιά» does not occur there, and it means "company", not "partner in possession".
- **l. 4 «Τόσο φαινόταν πια»**: a capital after the comma of l. 3 (*scherza, / tanto pareva*). «τόσο».
- **l. 70 «θέρμη αγάπης. / έτσι»**: a full stop before a small letter. The base text has a semicolon (*d'ardore;*), so «αγάπης·».
- **ll. 27, 45, 63, 105, 108, 123**: the closing full stop or comma of the base text after «;»» and «!»» is missing. See Canto 12. Minor.

### Commentary (`15.md`)

#### Line ranges and gaps

All line ranges are contiguous and fit the discussion.

#### Consistent with the references

- The hour, the angel, the Beatitude, the goods that grow by sharing
- The seven P's, the three visions of meekness, the smoke

#### Priority

1. l. 45.
2. ll. 4 and 70 (capital, full stop).

### Status (2026-12-25)

Applied to the commentary:
- added: the Zodiac that "plays like a child" (§1), Minerva and Neptune for Athens (§8)

Still open:
- l. 45 «συντροφιά», ll. 4 and 70 and the missing full stops (`verse/` is not changed)

## Canto 16

References:
- Temple Classics (Okey / Oelsner): [texts/en-purgatorio/017-canto-16.md](../../../texts/en-purgatorio/017-canto-16.md)

Targets:
- [verse/el/it/purgatorio/16.txt](../../../verse/el/it/purgatorio/16.txt)
- [commentary/el/purgatorio/16.md](16.md)

See also the `## Canto 16` section of the English memo, [commentary/en/purgatorio/MEMO.md](../../en/purgatorio/MEMO.md), for the shared points (ll. 19, 68, 101 and the range of §6/§7).

### Translation (`16.txt`)

#### Issues

- **l. 7 «να μείνει ανοιχτό. / γι’ αυτό»**: a full stop before a small letter. The base text has a semicolon (*sofferse;*), so «ανοιχτό·».

### Commentary (`16.md`)

#### Line ranges and gaps

All other line ranges fit the discussion.

#### Content

- **§5, title «Η άπειρη ψυχή»**: «άπειρη» is meant as "inexperienced", but is read first as "infinite". «Η αμάθητη ψυχή» avoids it. Minor.

#### Consistent with the references

- The canto as the fiftieth of the hundred, the *Agnus Dei*, free will
- The hooves, the two suns and the *Monarchia*, the Levites, Gaia

#### Priority

1. l. 7 (full stop).
2. The range of §6.

### Status (2026-12-25)

Applied to the commentary:
- ranges of §§6–7 (97–105, 106–114)

Not applied:
- the title of §5 «Η άπειρη ψυχή» (minor)

Still open:
- l. 7 (full stop) and the shared points of the English memo (`verse/` is not changed)

## Canto 17

References:
- Temple Classics (Okey / Oelsner): [texts/en-purgatorio/018-canto-17.md](../../../texts/en-purgatorio/018-canto-17.md)

Targets:
- [verse/el/it/purgatorio/17.txt](../../../verse/el/it/purgatorio/17.txt)
- [commentary/el/purgatorio/17.md](17.md)

See also the `## Canto 17` section of the English memo, [commentary/en/purgatorio/MEMO.md](../../en/purgatorio/MEMO.md), for the shared points (ll. 68, 97, 107 and 111, Procne and the swallow).

### Translation (`17.txt`)

#### Issues

No major errors found.

### Commentary (`17.md`)

#### Line ranges and gaps

- **§4 `lines 22-27` / §5 `lines 28-39`**: Ahasuerus, Esther and Mordecai (ll. 28–30) stand around Haman and are discussed in §4. The ranges would fit better as 22–30 and 31–39. `eo/` has the same division.

#### Consistent with the references

- Imagination, the three visions, the angel of peace, sloth
- The two kinds of love and the plan of the terraces

#### Priority

1. The ranges of §4 and §5.

### Status (2026-12-25)

Applied to the commentary:
- ranges of §§4–5 (22–30, 31–39)

Not applied:
- Procne and the swallow of ix. 13–15 (minor; see the English memo)

Still open:
- ll. 68, 97, 107 and 111 (`verse/` is not changed)

## Canto 18

References:
- Temple Classics (Okey / Oelsner): [texts/en-purgatorio/019-canto-18.md](../../../texts/en-purgatorio/019-canto-18.md)

Targets:
- [verse/el/it/purgatorio/18.txt](../../../verse/el/it/purgatorio/18.txt)
- [commentary/el/purgatorio/18.md](18.md)

See also the `## Canto 18` section of the English memo, [commentary/en/purgatorio/MEMO.md](../../en/purgatorio/MEMO.md), for the shared points (ll. 12 and 83, the "substantial form", the moon's path, Pietola).

### Translation (`18.txt`)

#### Issues

- **l. 78 «που ολόκληρος πυρώνει»**: Oelsner's *tutto*; the base text has *tuttor* ("still"). See `en/`.
- **l. 78 «πυρώνει. / και έτρεχε»**: a full stop before a small letter. The base text has a semicolon (*arda;*), so «πυρώνει·».

### Commentary (`18.md`)

#### Line ranges and gaps

- **§5 `lines 49-72` / §6 `lines 73-78`**: ll. 73–75 are discussed in §5 (see `en/`).

#### Content

- **Name**: «Μάντοβα» in l. 83, «Μάντουα» in Canto 6.

#### Consistent with the references

- The birth of love, desire as motion, the threshold of assent, freedom
- Sloth as too little love, Mary and Caesar, the abbot, the two failed journeys

#### Priority

1. l. 78 (reading and full stop).
2. Pietola.

### Status (2026-12-25)

Applied to the commentary:
- ranges of §§5–6 (49–75, 76–78)
- added: the «ουσιώδης μορφή» and its «ιδιαίτερη δύναμη» (§5), the moon's path of ll. 79–81 and Pietola (§7)

Still open:
- l. 78 (reading and full stop), «Μάντοβα» in l. 83 against «Μάντουα» in Canto 6 (`verse/` is not changed)

## Canto 19

References:
- Temple Classics (Okey / Oelsner): [texts/en-purgatorio/020-canto-19.md](../../../texts/en-purgatorio/020-canto-19.md)

Targets:
- [verse/el/it/purgatorio/19.txt](../../../verse/el/it/purgatorio/19.txt)
- [commentary/el/purgatorio/19.md](19.md)

See also the `## Canto 19` section of the English memo, [commentary/en/purgatorio/MEMO.md](../../en/purgatorio/MEMO.md), for the shared points (ll. 84 and 116, the Latin, the range of the falcon, ll. 79–84).

### Translation (`19.txt`)

#### Issues

No major errors found.

### Commentary (`19.md`)

#### Line ranges and gaps

- **§5 `lines 52-63` / §6 `lines 64-75`**: the falcon (ll. 64–69) is discussed in §5 (see `en/`).

#### Content

- The three dreams of the *Purgatorio* (ix, xix, xxvii) are not named as a series. `eo/` neither.

#### Consistent with the references

- *Fortuna maior*, the Siren, the holy woman, the lure
- Adrian V, the mantle, the *contrapasso*, "fellow servant", *Neque nubent*, Alagia

#### Priority

No urgent issues.

### Status (2026-12-25)

Applied to the commentary:
- ranges of §§5–6 (52–69, 70–75)
- added: the second of the three dreams (§1), passing a terrace without its penalty (ll. 79–84, §7)

Still open:
- the shared points of the English memo (`verse/` is not changed)

## Canto 20

References:
- Temple Classics (Okey / Oelsner): [texts/en-purgatorio/021-canto-20.md](../../../texts/en-purgatorio/021-canto-20.md)

Targets:
- [verse/el/it/purgatorio/20.txt](../../../verse/el/it/purgatorio/20.txt)
- [commentary/el/purgatorio/20.md](20.md)

See also the `## Canto 20` section of the English memo, [commentary/en/purgatorio/MEMO.md](../../en/purgatorio/MEMO.md), for the shared points (ll. 73, 119 and 136, *Senzaterra*).

### Translation (`20.txt`)

#### Issues

No major errors found.

- **ll. 41, 49 «εκεί πάνω»** for *di là*: "up there" sounds like heaven, but Hugh means the world of the living, on the other side of the earth. «εκεί πέρα» or «στον κόσμο των ζωντανών».
- **l. 1 «αντιμάχεται. / γι’ αυτό»**: a full stop before a small letter. The base text has a semicolon (*pugna;*).
- **l. 117 «το χρυσάφι;»**: the closing quotation mark of the inner speech has no full stop after it (*l'oro?”.*), and the inner speech has the same marks «» as the outer one. Minor.

#### Good points

- §4 explains the Flemish towns by the defeat at Courtrai. `en/` and `eo/` do not.

### Commentary (`20.md`)

#### Line ranges and gaps

- **§2 `lines 4-12` / §3 `lines 13-33`**: the appeal to heaven (ll. 13–15) is discussed in §2. 4–15 and 16–33 would fit better.

#### Consistent with the references

- The sponge, the she-wolf, the three examples of poverty and generosity
- The Capetians, Anagni, the Templars, the examples of avarice, Delos

#### Priority

1. l. 1 (full stop) and «εκεί πάνω».
2. The range of §2.

### Status (2026-12-25)

Applied to the commentary:
- ranges of §§2–3 (4–15, 16–33)
- added: *Senzaterra* in l. 76 (§6)

Still open:
- l. 1 (full stop), «εκεί πάνω» and the shared points of the English memo (`verse/` is not changed)

## Canto 21

References:
- Temple Classics (Okey / Oelsner): [texts/en-purgatorio/022-canto-21.md](../../../texts/en-purgatorio/022-canto-21.md)

Targets:
- [verse/el/it/purgatorio/21.txt](../../../verse/el/it/purgatorio/21.txt)
- [commentary/el/purgatorio/21.md](21.md)

See also the `## Canto 21` section of the English memo, [commentary/en/purgatorio/MEMO.md](../../en/purgatorio/MEMO.md), for the shared points (ll. 11 and 126, the *Convivio*, the name of poet, the marks).

### Translation (`21.txt`)

#### Issues

- **l. 69 «σε καλύτερο τόπο. / γι’ αυτό»**: a full stop before a small letter. The base text has a colon (*soglia:*).
- **l. 70 «άκουσες τον σεισμό»** for *sentisti il tremoto*: "heard the earthquake". «ένιωσες», or «ένιωσες τον σεισμό και άκουσες …» for both objects. Minor.

### Commentary (`21.md`)

#### Line ranges and gaps

- **§4 `lines 31-45` / §5 `lines 46-66`**: rain, snow, clouds, lightning and earthquakes from wind (ll. 46–57) are discussed in §4. 31–57 and 58–66 would fit better.
- **§6 `lines 67-69` / §7 `lines 70-93`**: the praise of the other souls (ll. 70–72) is discussed in §6. 67–72 would fit better.

#### Content

- **l. 50 (the daughter of Thaumas)**: Iris, the rainbow, is not explained. `eo/` neither.
- **§10**: quotes «κενότητα», but the translation of l. 135 has «είμαστε άυλοι». The reader cannot find the word.

#### Consistent with the references

- The Samaritan woman, Emmaus, Limbo, the thread of life
- The earthquake and the will, Titus, the works of Statius, the *Aeneid*, the embrace

#### Priority

1. l. 69 (full stop).
2. The name of poet and Iris.

### Status (2026-12-25)

Applied to the commentary:
- ranges of §§4–7 (31–57, 58–66, 67–72, 73–93)
- §10 now quotes «άυλοι», as in l. 135 of the translation, with the Italian *vanitate*
- added: the *Convivio* (§1), Iris (§4), the name of poet (§7)

Not applied:
- the marks of ll. 22–24 (minor; see the English memo)

Still open:
- l. 69 (full stop), ll. 11 and 126 (`verse/` is not changed)

## Canto 22

References:
- Temple Classics (Okey / Oelsner): [texts/en-purgatorio/023-canto-22.md](../../../texts/en-purgatorio/023-canto-22.md)

Targets:
- [verse/el/it/purgatorio/22.txt](../../../verse/el/it/purgatorio/22.txt)
- [commentary/el/purgatorio/22.md](22.md)

See also the `## Canto 22` section of the English memo, [commentary/en/purgatorio/MEMO.md](../../en/purgatorio/MEMO.md), for the shared points (ll. 6 and 66, the shorn hair, the poets, the hour).

### Translation (`22.txt`)

#### Issues

- **ll. 24, 41, 63 «αποκτήσει;»», «θνητών;»», «ψαρά;»»**: the full stop or comma after the closing quotation mark is missing (*pieno?».*, *mortali?',*, *vele?».*). See "Cross-canto points".
- **l. 4 «Κι εκείνους»**: a capital after a raised dot (l. 3 «πρόσωπο·»; base text *raso;* / *e quei*). Read «κι εκείνους».

### Commentary (`22.md`)

#### Line ranges and gaps

- **§2 `lines 7-12` / §3 `lines 13-51`**: Juvenal's news (ll. 13–18) is discussed in §2. 7–24 and 25–54 would fit better.
- **§7 `lines 94-105` / §8 `lines 106-129`**: the other Greek poets and the heroines (ll. 106–114) are touched on in §7. 94–114 and 115–129 would fit better.

#### Content

- **ll. 112–114**: Hypsipyle, Thetis, Deidamia and the problem of Manto (placed among the diviners in *Inf.* xx) are not mentioned. `en/` and `eo/` discuss them.
- **Names**: «Γιουβενάλης» in the translation (l. 14), «Ιουβενάλης» in the commentary. «Στατίου» here, «Στάτιου» in Canto 21.

#### Consistent with the references

- The Beatitude, prodigality, *auri sacra fames*, the Fourth Eclogue
- The secret faith, Limbo, the tree, the examples of temperance

#### Priority

1. Manto and Hypsipyle.
2. Γιουβενάλης / Ιουβενάλης.

### Status (2026-12-25)

Applied to the commentary:
- ranges of §§2–4 (7–24, 25–54, 55–69) and §§7–8 (94–114, 115–129)
- «Γιουβενάλη» for «Ιουβενάλη» (§2), as in l. 14 of the translation
- added: the shorn hair (§3), the poets of ll. 97–108, Hypsipyle, Thetis, Deidamia and the problem of Manto (§7), the hour past ten (§8)

Not applied:
- «Στατίου» against «Στάτιου» in Canto 21 (minor)

Still open:
- ll. 6 and 66 (`verse/` is not changed)

## Canto 23

References:
- Temple Classics (Okey / Oelsner): [texts/en-purgatorio/024-canto-23.md](../../../texts/en-purgatorio/024-canto-23.md)

Targets:
- [verse/el/it/purgatorio/23.txt](../../../verse/el/it/purgatorio/23.txt)
- [commentary/el/purgatorio/23.md](23.md)

See also the `## Canto 23` section of the English memo, [commentary/en/purgatorio/MEMO.md](../../en/purgatorio/MEMO.md), for the shared points (ll. 11 and 74, the moon).

### Translation (`23.txt`)

#### Issues

- **l. 17 «συναντούν»** for *giugnendo*: "overtaking" (Okey). The souls come up from behind and pass (l. 20), so «προφταίνουν» is more exact. The same applies to `eo/` «renkontante». Minor.
- **l. 54 «μη διστάζεις να μου μιλήσεις!»»**: the full stop after the closing quotation mark is missing. See "Cross-canto points".

#### Good points

- §4 warns that the Mary of l. 30 is not the Virgin, and that the victims of the siege are not put on a level with the gluttonous.

### Commentary (`23.md`)

#### Line ranges and gaps

- **§3 `lines 13-24` / §5 `lines 31-45`**: the word *omo* (ll. 31–33) is quoted and discussed in §3, before §4 (`lines 25-30`). Either move the passage to §5 or divide 13–24, 25–30, 31–33, 34–45.

#### Consistent with the references

- *Miserere*, Erysichthon, Josephus, *omo*
- Forese and the *tenzone*, Nella, Barbagia, the prophecy

#### Priority

1. The place of the passage on *omo*.

### Status (2026-12-25)

Applied to the commentary:
- the quote of ll. 31–33 and its discussion of *omo* moved from §3 to §5, whose range holds them; the titles of §3 and §5 follow the move
- added: the full moon of ll. 119–121 and *Inf.* xx (§10)

Still open:
- ll. 11 and 74 (`verse/` is not changed)

## Canto 24

References:
- Temple Classics (Okey / Oelsner): [texts/en-purgatorio/025-canto-24.md](../../../texts/en-purgatorio/025-canto-24.md)

Targets:
- [verse/el/it/purgatorio/24.txt](../../../verse/el/it/purgatorio/24.txt)
- [commentary/el/purgatorio/24.md](24.md)

See also the `## Canto 24` section of the English memo, [commentary/en/purgatorio/MEMO.md](../../en/purgatorio/MEMO.md), for the shared points (l. 61, the ranges of §4 and §5, ll. 8–9 and 28–33).

### Translation (`24.txt`)

#### Issues

No major errors found.

#### Good points

- §2 explains why the souls are glad to be named (ll. 25–27).

### Commentary (`24.md`)

#### Line ranges and gaps

All line ranges are contiguous and fit the discussion.

#### Content

- **Names**: «Γκουινιτσέλλι» here, «Γκουινιτσέλι» in Canto 11.

#### Consistent with the references

- Piccarda, Martin IV, Gentucca, the *dolce stil novo*
- Corso, the second tree, the Centaurs, Gideon, the breath of the angel

#### Priority

No urgent issues.

### Status (2026-12-25)

Applied to the commentary:
- ranges of §§4–5 (46–63, 64–81)
- added: Statius delaying for Virgil's sake (ll. 8–9, §1), Ubaldino della Pila, Boniface and the *rocco*, Messer Marchese (ll. 28–33, §3)

Still open:
- l. 8 «Εκείνη» for Statius and l. 61 (`verse/` is not changed); «Γκουινιτσέλλι» against «Γκουινιτσέλι» in Canto 11 follows the translation of each canto

## Canto 25

References:
- Temple Classics (Okey / Oelsner): [texts/en-purgatorio/026-canto-25.md](../../../texts/en-purgatorio/026-canto-25.md)

Targets:
- [verse/el/it/purgatorio/25.txt](../../../verse/el/it/purgatorio/25.txt)
- [commentary/el/purgatorio/25.md](25.md)

See also the `## Canto 25` section of the English memo, [commentary/en/purgatorio/MEMO.md](../../en/purgatorio/MEMO.md), for the shared points (l. 56, the Latin, the title of the hymn).

### Translation (`25.txt`)

#### Issues

- **l. 3 «στον Σκορπιό. / γι’ αυτό»** and **l. 123 «το βλέμμα. / και είδα»**: a full stop before a small letter. The base text has a colon (*Scorpio:*) and a semicolon (*non meno;*).

### Commentary (`25.md`)

#### Line ranges and gaps

- **§2 `lines 4-12` / §3 `lines 13-24` / §4 `lines 25-54` / §5 `lines 55-75`**: the bow of speech (ll. 16–18) is discussed in §2, the mirror and Statius (ll. 25–33) in §3, the sea sponge (ll. 55–57) in §4. The ranges would fit better as 4–18, 19–33, 34–60 and 61–75.

#### Consistent with the references

- The hour, the young stork, Meleager and the mirror
- Medieval physiology, Averroes, the single soul, the aerial body
- The two shores; Mary, Artemis, marriage

#### Priority

1. ll. 3 and 123 (full stops).
2. The ranges of §2–§5.

### Status (2026-12-25)

Applied to the commentary:
- ranges of §§2–5 (4–18, 19–33, 34–60, 61–75)
- the hymn named, *Summae Deus clementiae* (§9)

Still open:
- ll. 3 and 123 (full stops), l. 56 (`verse/` is not changed)

## Canto 26

References:
- Temple Classics (Okey / Oelsner): [texts/en-purgatorio/027-canto-26.md](../../../texts/en-purgatorio/027-canto-26.md)

Targets:
- [verse/el/it/purgatorio/26.txt](../../../verse/el/it/purgatorio/26.txt)
- [commentary/el/purgatorio/26.md](26.md)

See also the `## Canto 26` section of the English memo, [commentary/en/purgatorio/MEMO.md](../../en/purgatorio/MEMO.md), for the shared points (ll. 75, 126 and 144, the place of ll. 82–84, Caesar, the cranes, the lady).

### Translation (`26.txt`)

#### Issues

- **l. 85 «Για δικό μας όνειδος»**: a capital after a comma (l. 84 «την όρεξη,»). Read «για».
- **Apostrophes**: straight ones (') in nine lines, «’» in most cantos. See "Cross-canto points".

### Commentary (`26.md`)

#### Line ranges and gaps

All line ranges are contiguous and fit the discussion.

#### Content

- **ll. 94–95 (the sorrow of Lycurgus)**: Hypsipyle and her two sons are not explained. `en/` explains them, `eo/` does not.
- **Name**: «Γκουιττόνε» in l. 124, «Γκουιτόνε» in the commentary.

#### Consistent with the references

- The shadow, the thirst, the kiss, the two groups
- Guinizzelli, «uso moderno», Arnaut, Giraut, the prayer, the refining fire

#### Priority

1. l. 85 (capital).
2. Hypsipyle and Caesar.

### Status (2026-12-25)

Applied to the commentary:
- §4 now says that its quote of ll. 82–84 is taken from later in the canto (it lies in the range of §6)
- «Γκουιττόνε» for «Γκουιτόνε», as in l. 124 of the translation
- added: Caesar called "Queen" (§6), Hypsipyle and her sons (ll. 94–95, §7)

Not applied:
- the cranes and the lady of l. 59 (minor; see the English memo)

Still open:
- l. 85 (capital) and the shared points of the English memo (`verse/` is not changed)

## Canto 27

References:
- Temple Classics (Okey / Oelsner): [texts/en-purgatorio/028-canto-27.md](../../../texts/en-purgatorio/028-canto-27.md)

Targets:
- [verse/el/it/purgatorio/27.txt](../../../verse/el/it/purgatorio/27.txt)
- [commentary/el/purgatorio/27.md](27.md)

See also the `## Canto 27` section of the English memo, [commentary/en/purgatorio/MEMO.md](../../en/purgatorio/MEMO.md), for the shared points (the Latin, ll. 74–75, the last P, the smile, *De Monarchia*).

### Translation (`27.txt`)

#### Issues

- **l. 12 «από την άλλη πλευρά». / μας είπε»**: a full stop before a small letter. The base text has a comma (*sorde», / ci disse*).
- **l. 72 «απλώσει όλα της τα πέπλα»** for *avesse tutte sue dispense*: "spread all her veils" is a new image. Okey: "held all her dominion". Minor.

#### Good points

- §9 connects the garden with the Golden Age, which Canto 28 names.

### Commentary (`27.md`)

#### Line ranges and gaps

- **§3 `lines 34-39` / §4 `lines 40-60`**: the effect of the name of Beatrice (ll. 40–42) belongs to the comparison with Pyramus. 34–45 and 46–60 would fit better.

#### Consistent with the references

- The hour, the Beatitude, Geryon, Pyramus and Thisbe
- The night, the third dream, Leah and Rachel
- The limit of Virgil, crown and mitre

#### Priority

1. l. 12 (full stop).

### Status (2026-12-25)

Applied to the commentary:
- ranges of §§3–4 (34–45, 46–60)
- added: the last P and the wall of fire around Eden (§1), the *De Monarchia* as the reason for crown and mitre (§10)

Not applied:
- Virgil's smile at ll. 43–45 (minor; see the English memo)

Still open:
- l. 12 (full stop) and the shared points of the English memo (`verse/` is not changed)

## Canto 28

References:
- Temple Classics (Okey / Oelsner): [texts/en-purgatorio/029-canto-28.md](../../../texts/en-purgatorio/029-canto-28.md)

Targets:
- [verse/el/it/purgatorio/28.txt](../../../verse/el/it/purgatorio/28.txt)
- [commentary/el/purgatorio/28.md](28.md)

See also the `## Canto 28` section of the English memo, [commentary/en/purgatorio/MEMO.md](../../en/purgatorio/MEMO.md), for the shared points (l. 67, the ranges of §8–§10).

### Translation (`28.txt`)

#### Issues

No major errors found.

- **l. 136 «ένα συμπέρασμα»** for *un corollario*: Greek has the exact term, «πόρισμα» (Euclid's word, of which *corollarium* is the Latin equivalent). Minor.

#### Good points

- l. 18 «κρατούσαν το ίσο» for *tenevan bordone*: the word of Byzantine chant fits exactly, and the commentary explains it.
- The only commentary that names Matilda of Canossa.

### Commentary (`28.md`)

#### Line ranges and gaps

All line ranges are contiguous and fit the discussion.

#### Consistent with the references

- The two forests, Classe, the river as a limit
- Persephone, Aphrodite, Leander and Xerxes, *Delectasti*
- The pledge («αρραβώνας») of peace, the breeze, Lethe and Eunoë, the Golden Age

#### Priority

No urgent issues.

### Status (2026-12-25)

Applied to the commentary:
- ranges of §§8–10 (97–120, 121–133, 134–148), as in the English memo

Still open:
- l. 67 (`verse/` is not changed)

## Canto 29

References:
- Temple Classics (Okey / Oelsner): [texts/en-purgatorio/030-canto-29.md](../../../texts/en-purgatorio/030-canto-29.md)

Targets:
- [verse/el/it/purgatorio/29.txt](../../../verse/el/it/purgatorio/29.txt)
- [commentary/el/purgatorio/29.md](29.md)

See also the `## Canto 29` section of the English memo, [commentary/en/purgatorio/MEMO.md](../../en/purgatorio/MEMO.md), for the shared points (the Latin, l. 116, the ranges of §3, §6 and §7, the common object, the wings).

### Translation (`29.txt`)

#### Issues

No major errors found.

- **l. 113 «Είχε χρυσά τα μέλη του»**: capital letter after the semicolon «φαίνονταν·» of l. 112. The base text has *viste; / le membra*. «είχε».
- **l. 116 «τίμησε»** for *rallegrasse*: "honoured", not "gladdened". Minor.
- **ll. 3, 21, 63, 87**: no full stop after the closing quotation mark, against the use of most cantos.

#### Good points

- Names the four symbols of the Evangelists (man, lion, ox, eagle), which the others leave out, and Phaethon.

### Commentary (`29.md`)

#### Line ranges and gaps

- **§2 `lines 4-24` / §3 `lines 25-42`**: the sentence about Eve (ll. 22–30) is cut. The veil (l. 27) and ll. 28–30 are discussed in §2 → 4–30, 31–42.

#### Content

- **ll. 145–150 (the red crowns)**: not discussed, though §5 explains the white lilies.
- **l. 92**: «ζωντανά πλάσματα» in the translation, «ζώα» in the commentary.

#### Consistent with the references

- Ps. 31/32, Eve, the Muses, the candlesticks, Delia
- 24 elders (Jerome), the four creatures, the griffin with the *Song of Songs*
- Virtues, Acts, Paul, the Epistles, the Apocalypse

#### Priority

1. The ranges of §2 and §3.
2. The red crowns.

### Status (2026-12-25)

Applied to the commentary:
- ranges of §§2–3 (4–30, 31–42) and §§6–8 (88–105, 106–120, 121–132)
- the quote of ll. 55–57 and Virgil's wonder moved from §3 to §4, whose range holds them
- added: the "common object" after Aristotle (§4), the wings between the bands (§7), the red crowns of ll. 145–150 (§10)

Not applied:
- «ζώα» in the commentary against «ζωντανά πλάσματα» in l. 92: it is the word of the Greek Apocalypse (a choice)

Still open:
- the Latin and l. 116 (`verse/` is not changed)

## Canto 30

References:
- Temple Classics (Okey / Oelsner): [texts/en-purgatorio/031-canto-30.md](../../../texts/en-purgatorio/031-canto-30.md)

Targets:
- [verse/el/it/purgatorio/30.txt](../../../verse/el/it/purgatorio/30.txt)
- [commentary/el/purgatorio/30.md](30.md)

See also the `## Canto 30` section of the English memo, [commentary/en/purgatorio/MEMO.md](../../en/purgatorio/MEMO.md), for the shared points (the Latin, *vita nova*, *donna gentile*, the name, the similes).

### Translation (`30.txt`)

#### Issues

No major errors found.

- **l. 73 «Κοίταξέ με καλά!»**: this is *Guardami* (Oelsner, Okey). The base text has *Guardaci*, "look here" or, with a plural of majesty, "look at us". Minor.
- **l. 58 «από την πρύμνη στην πλώρη / πηγαινοέρχεται»**: "goes back and forth from stern to prow". Dante: comes to stern and prow. Minor.

#### Good points

- Notes the masculine *Benedictus*, the ninth year of the *Vita nuova* and the years between 1290 and the journey.

### Commentary (`30.md`)

#### Line ranges and gaps

- **§1 `lines 1-3` / §2 `lines 4-21`**: the first sentence (ll. 1–9) is cut, and §1 explains ll. 4–9 (the stars that guide the helmsman, the procession turning to the chariot) → 1–9, 10–21.

#### Consistent with the references

- The Empyrean, not the Moon, as "first heaven"
- The bride, Marcellus, Dido
- The three colours, Virgil's absence, the other sword
- Ps. 30/31, the melting ice, false images of good, Lethe

#### Priority

1. The ranges of §1 and §2.
2. l. 73.

### Status (2026-12-25)

Applied to the commentary:
- ranges of §§1–2 (1–9, 10–21)
- added: the last trump (§2), the admiral (§6), the *donna gentile* and the other readings of "another" (§9), the last vision of the *Vita Nuova* (§10)

Still open:
- l. 73 and the Latin (`verse/` is not changed)

## Canto 31

References:
- Temple Classics (Okey / Oelsner): [texts/en-purgatorio/032-canto-31.md](../../../texts/en-purgatorio/032-canto-31.md)

Targets:
- [verse/el/it/purgatorio/31.txt](../../../verse/el/it/purgatorio/31.txt)
- [commentary/el/purgatorio/31.md](31.md)

See also the `## Canto 31` section of the English memo, [commentary/en/purgatorio/MEMO.md](../../en/purgatorio/MEMO.md), for the shared points (*Asperges me*, Iarbas, the angels, the emeralds).

### Translation (`31.txt`)

#### Issues

- **ll. 86–87 «εκείνο που με απέσπασε / περισσότερο από την αγάπη της»** for *qual mi torse / più nel suo amor*: "what drew me away most from her love". *suo* is the love of that thing: "that which turned me most to love of it" (Okey; so `en/` and `eo/`). «εκείνο που με έστρεψε περισσότερο στην αγάπη του».
- **l. 77 «εκείνα τα πρωτόπλαστα όντα»** for *quelle prime creature*: in Greek the *πρωτόπλαστοι* are Adam and Eve, and the reader in Eden will think of them. The angels are meant. «εκείνα τα πρώτα πλάσματα».
- **l. 67 «Αφού, / πονάς ακούγοντας»**: the comma after «Αφού» separates the conjunction from its clause. The base text has none (*Quando / per udir se’ dolente*).

#### Good points

- l. 36 «το πρόσωπό σας»: keeps the *voi* of Dante to Beatrice against her *tu*, which `en/` and `eo/` cannot show.

### Commentary (`31.md`)

#### Line ranges and gaps

- **§4 `lines 43-57` / §5 `lines 58-69`**: the *pargoletta* (ll. 58–60) is discussed in §4 → 43–63, 64–69.

#### Content

- **ll. 61–63 (the birds)**: the comparison and its source, Prov. 1:17, are not mentioned.
- **ll. 127–129 (the food that causes thirst)**: not discussed, though in the range of §10.
- **ll. 16–21 (the crossbow)**: not discussed.
- **l. 98**: «Ράντισέ με» in the translation, «θα με ραντίσεις» in the commentary.

#### Consistent with the references

- Judgment and healing, the present things, the grindstone
- The first arrow, the beard, the nettle
- Matelda, the bath in Lethe, the virtues, the griffin, the smile

#### Priority

1. **ll. 86–87 («από την αγάπη της»).**
2. l. 77 «πρωτόπλαστα».
3. The missing comparisons (birds, food).

### Status (2026-12-25)

Applied to the commentary:

- Ranges §4/§5 → 43–63, 64–69.
- The birds of ll. 61–63 and Prov. 1:17 added; Iarbas and the angels (*prime creature*) added; the prose on ll. 86–87 now follows the Italian (what turned him most to love of it); the emeralds added in §9; the food that causes thirst (ll. 127–129) and its source in Sirach 24 added in §10.

Not applied:

- The crossbow (ll. 16–21), not in the Priority list; «θα με ραντίσεις» (l. 98) renders the Latin future and is kept.

Still open (`verse/` is not changed):

- ll. 86–87 «από την αγάπη της» and l. 77 «πρωτόπλαστα» in the translation.

## Canto 32

References:
- Temple Classics (Okey / Oelsner): [texts/en-purgatorio/033-canto-32.md](../../../texts/en-purgatorio/033-canto-32.md)

Targets:
- [verse/el/it/purgatorio/32.txt](../../../verse/el/it/purgatorio/32.txt)
- [commentary/el/purgatorio/32.md](32.md)

See also the `## Canto 32` section of the English memo, [commentary/en/purgatorio/MEMO.md](../../en/purgatorio/MEMO.md), for the shared points (the apple tree, Aries, India, Pippin).

### Translation (`32.txt`)

#### Issues

No major errors found.

- **l. 58 «Λιγότερο έντονο»**: capital letter after the semicolon «άστρο·». The base text has *stella; / men che di rose*. «λιγότερο».
- **l. 76 «Ο Πέτρος»**: capital article after the comma of l. 75. «ο Πέτρος».

#### Good points

- §4 gives both readings of the colour, the Passion and the purple of the Empire.
- §10 on the prophecy after the event.

### Commentary (`32.md`)

#### Line ranges and gaps

- **§2 `lines 10-27` / §3 `lines 28-45`**: the blinding (ll. 10–15) is not discussed, and belongs to §1 (1–9) → 1–15, 16–36, 37–45.

#### Content

- **ll. 64–66 (Argus and Syrinx)**: not explained. The "merciless eyes" of the translation stay without a name (`en/` and `eo/` explain them).

#### Consistent with the references

- Ten years, the seven virtues, the griffin
- Adam, the tree, the Cross, the Transfiguration
- Eagle, fox, Donation, dragon
- The beast, Philip the Fair, Anagni, Avignon

#### Priority

1. Argus and Syrinx.
2. The capital letters of ll. 58 and 76.

### Status (2026-12-25)

Applied to the commentary:

- Ranges §1–§3 → 1–15, 16–36, 37–45.
- Argus and Syrinx (ll. 64–66) added in §5; the apple tree as Christ (Song of Songs 2:3), spring under Aries and the gifts of Pippin and Charlemagne added.

Still open (`verse/` is not changed):

- The capital letters of ll. 58 and 76.

## Canto 33

References:
- Temple Classics (Okey / Oelsner): [texts/en-purgatorio/034-canto-33.md](../../../texts/en-purgatorio/034-canto-33.md)

Targets:
- [verse/el/it/purgatorio/33.txt](../../../verse/el/it/purgatorio/33.txt)
- [commentary/el/purgatorio/33.md](33.md)

See also the `## Canto 33` section of the English memo, [commentary/en/purgatorio/MEMO.md](../../en/purgatorio/MEMO.md), for the shared points (the Latin, l. 57, the inverted crown, the *Veltro*, noon, Boethius, the name of Matelda).

### Translation (`33.txt`)

#### Issues

- **l. 36 «δεν φοβάται τις σούπες»** for *non teme suppe*: *suppe* are pieces of bread dipped in wine ("sops", Okey and `en/`). "Soups" is comic in this place, and the commentary, which explains the bread in wine, has to call the word strange. «βουτηγμένο ψωμί».
- **l. 3 «δάκρυα. / και η Βεατρίκη»**: a full stop before a small letter. The base text has a semicolon (*lagrimando;*).
- **l. 140 «γι’ αυτό το δεύτερο άσμα»** for *questa cantica seconda*: «άσμα» is the word of the commentaries for a single canto. "This second canto" is wrong at the end of the *Purgatorio*. «δεύτερη ωδή», «δεύτερο μέρος».

#### Good points

- §8 names the Primum Mobile and Isaiah 55:9.
- §4 on the emperors of 1300, who did not come to Italy.

### Commentary (`33.md`)

#### Line ranges and gaps

- **§1 `lines 1-3` / §2 `lines 4-12`**: the grief of Beatrice and Mary (ll. 4–6) is discussed in §1 → 1–6, 7–12.
- **§10 `lines 100-145`**: 46 lines in one section. `en/` and `eo/` divide at l. 129/130.

#### Content

- **ll. 136–141 (the full pages and the bridle of art)**: not discussed, though in the range of §10. It is one of the few places where Dante speaks of the plan of the poem.

#### Consistent with the references

- Ps. 78/79, John 16:16, the Apocalypse, the eagle
- DXV, the Naiads, Adam's five thousand years
- The Elsa and Pyramus, Lethe and Eunoë, the stars

#### Priority

1. **l. 36 «σούπες».**
2. l. 140 «άσμα».
3. The bridle of art.

### Status (2026-12-25)

Applied to the commentary:

- Ranges §1/§2 → 1–6, 7–12.
- The prose on l. 36 now says that *suppe* are pieces of bread dipped in wine, instead of calling the word strange.
- Added: "twice despoiled" (l. 57), Frederick II and the *Convivio* (l. 37), the hound of *Inferno* I (l. 43), the height and the inverted crown (ll. 64–66), noon and the shade (ll. 103–111), Boethius (l. 112), the first naming of Matelda (l. 119), and the full pages and the bridle of art (ll. 136–141).

Not applied:

- The division of §10 (100–145) at l. 129/130: the section discusses its lines, and the length is a choice.

Still open (`verse/` is not changed):

- l. 36 «σούπες» and l. 140 «άσμα» in the translation.
