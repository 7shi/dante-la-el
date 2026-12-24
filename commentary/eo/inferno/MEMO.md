# Review Memo

Review notes on the AI-generated Esperanto translation (`verse/eo/it/inferno/*.txt`) and commentary (`commentary/eo/inferno/*.md`), checked against older scholarly editions. The commentary was fixed by them on 2026-12-24: each canto ends with a status of what was applied to it and what is still open. The translation (`verse/`) has not been changed. The findings describe the text before the fixes, with its section ranges.

Note: the reference editions are 100+ years old, so scholarly consensus may have shifted. A difference from them is not necessarily an error.

Base text: the translations are made from the Italian of [dante-corpus](https://github.com/7shi/dante-corpus) (Project Gutenberg ebook 1000), not from the text printed in the references. Where the readings differ (see [glossary/variants.tsv](../../../glossary/variants.tsv)), the translation is judged by the base text. The following also come from the base text and are not listed as errors: a period or comma after `?` / `!` and a closing quotation mark (`?».`, `?”,`), a lowercase letter after `?` or `!` within a sentence, `!;` (Inf. xxxiv. 66), and `—:` (Inf. xxi. 15).

## Canto 1

References:
- Carlyle: [texts/en/007-canto-01.md](../../../texts/en/007-canto-01.md)
- Oelsner (Temple Classics): [texts/en-oelsner/002-canto-01.md](../../../texts/en-oelsner/002-canto-01.md)

Targets:
- [verse/eo/it/inferno/01.txt](../../../verse/eo/it/inferno/01.txt)
- [commentary/eo/inferno/01.md](01.md)

See also the English memo, [commentary/en/inferno/MEMO.md](../../en/inferno/MEMO.md). Many points are shared.

### Translation (`01.txt`)

#### Issues

- **l. 105 «inter feltro kaj feltro»**: this follows the base text, which prints *tra feltro e feltro* in lowercase. Both references print *Feltro e Feltro* with capitals, and Oelsner prefers the geographical reading (Feltre and Montefeltro, i.e. Verona / Can Grande); Carlyle reports the "felt" (humble cloth) reading in a note (Ottimo, Boccaccio). Not an error.
  - The commentary (§8) presents both readings as open. The translation has to choose one; whether to say so (e.g. that the capitals of the older editions point to place names) is optional.
- **Name spelling: «Virgilio» (l. 79) vs. «Vergilio» (commentary §5, §6 and elsewhere)**: the translation and the commentary disagree. «Vergilio» is the usual Esperanto form (PIV).
- **The pronoun for the she-wolf is inconsistent**:
  - ll. 53, 58–60 and 89–102 use «ĝi/ĝia/ĝin».
  - ll. 109–111 switch to «ŝin».
  - The commentary consistently uses «ŝi».
- **l. 107 «la virgulino Kamilo»**: «Kamilo» reads like the masculine name Camillus. «Kamila» would be clearer for Camilla; check the usual Esperanto form of the name.
- **ll. 58–60 «la senpaca besto, / kiu, venante renkonte al mi, iom post iom / ĝi repuŝis min»**: the redundant «ĝi» after the relative «kiu» is an anacoluthon. «kiu … repuŝis min» would be correct.
- **ll. 97–98 «ĝi havas naturon tiel malican kaj fian, / kiu neniam plenigas…»**: the Italian *che* here is consecutive ("so … that"). «ke ĝi neniam plenigas…» would be correct; as written, «kiu» seems to refer to «naturon».
- **l. 32 «linkeca besto»** (lynx-like beast): the references translate *lonza* as "Leopard". Its zoological identity is debated, and the commentary says «oni ofte imagas leopardon aŭ linkosimilan beston». The choice is defensible, but a lynx is not the obvious "spotted" animal, so it is worth reconsidering (e.g. «leopardo»).
- **l. 103 «stano»** (tin) for *peltro*: this is literal (pewter is a tin alloy), but the word stands for money or wealth (Carlyle: "pelf"). The commentary glosses it as «metalo … riĉaĵon».
- **l. 117 «ĉiu krias por la dua morto»**: «por» leans toward "longs for (annihilation)". The original can also mean "bewails the second death (= damnation)" (Oelsner cites Rev. xx. 14). Not wrong, but the ambiguity is worth noting.

#### Variant readings (no problem; recorded for reference)

- l. 28 «iom»: *posato un poco* (Oelsner / Petrocchi).
- ll. 42–43: *alla gaietta pelle* (Oelsner): the hope concerns the beast.
- l. 48 «tremas»: *tremesse* (Carlyle / Petrocchi). Oelsner reads *temesse*.
- l. 84 «kiu igis min» (singular): follows *m'ha fatto* (Oelsner / Petrocchi). Carlyle's text has *m'han fatto*.

#### Good points

- l. 131 «ne konis» correctly renders the past tense *conoscesti* (Oelsner's "knowest not" is inaccurate).
- l. 135 «prezentas tiel malĝojaj» agrees with Carlyle's note ("whom Virgil describes as so sad").

### Commentary (`01.md`)

#### Line ranges and gaps

The section ranges are broad, but large parts of the canto receive no discussion:

- **§2 `lines 4-18`**: only ll. 16–18 are quoted. ll. 4–12 are not discussed: bitterness like death, sleep, "abandoned the true way". The other language versions discuss the sleep motif.
- **§3 `lines 19-48`**: not discussed:
  - the "lake of the heart" (l. 20)
  - the whole shipwreck simile (ll. 22–27)
  - the "firm foot" (l. 30)
  - the spring sky, Aries and the Creation (ll. 37–43). Both references note this, and the `en/` version discusses it.
- **§5 `lines 61-75`**: Virgil's appearance and *fioco* (ll. 61–63) are not discussed. Both references explain *fioco* as the long neglect of Virgil's works. «kvankam estis malfrue» (l. 70) is not explained either.
- **§8 `lines 100-111`**: *umile Italia* and Camilla, Euryalus, Turnus and Nisus (ll. 106–108) are not discussed.
- **§9 `lines 112-123`**: the "second death" (l. 117) is not discussed.
- **§10 `lines 124-136`**: only l. 136 is quoted. Not discussed:
  - God as "Emperor" and his city
  - Virgil's "rebellion" (l. 125), which is important for understanding Virgil's position (Limbo, Inf. iv)
  - "the God whom thou knewest not"
  - the "gate of St Peter" (l. 134). The references identify it as the gate of Purgatory; some read it as the gate of Paradise.

#### Content

- **Points omitted that the references stress** (same as the English version):
  - Jeremiah v. 6 as the source of the three beasts.
  - The political allegory: leopard = Florence, lion = Royal House of France, she-wolf = Papal Curia. The commentary only mentions «la politika mondo de Dante» in general terms.
  - Candidates for the Greyhound: no names are given, not even Can Grande della Scala (the references' preferred candidate), Uguccione della Faggiuola or Benedict XI.
- **§3 heading «La linkeca besto»**: it follows the translation's «linkeca». If the translation changes, change the heading too.
- **§5 «sub Julio»**: the explanation is reasonable. Note, however, that Dante regarded Caesar as the first emperor (Carlyle cites *Convito* iv. 4–5 and *De Monarchia*).
- **§3 *lonza* = «volupto»** (lust): the references say "Worldly Pleasure". «volupto» is acceptable as the modern common reading.

#### Good points

- §1: the mention of 1300 as a Jubilee year is accurate and not in the references.
- §6: the explanation of «mia aŭtoro» as authority agrees with *Convito* iv. 6 (cited by Carlyle).
- §8: *invidia* as the devil's envy agrees with Oelsner (Wisdom ii. 24).
- The commentary is also consistent with the references on:
  - Virgil's dates (70–19 BCE)
  - Aeneas's descent in *Aeneid* vi
  - the Purgatory souls
  - Beatrice

#### Priority

1. Internal consistency of the translation: Virgilio/Vergilio, the ĝi/ŝi pronoun for the she-wolf, and «Kamilo».
2. Grammar in ll. 58–60 (redundant «ĝi») and ll. 97–98 («kiu» → «ke ĝi»).
3. The commentary has many undiscussed passages (ll. 4–12, 19–43, 61–63, 106–108, 117, 124–135). The omission of Virgil's "rebellion" and of the spring/Creation passage is the most significant.
4. Additions to consider: Jeremiah v. 6, the political allegory, Can Grande.
5. Optional: a word in the commentary on the printed *Feltro e Feltro* (l. 105).

### Status (2026-12-24)

Applied to the commentary:
- ranges of §§1–3 (1–12, 13–30, 31–48)
- added: ll. 4–12 (§1), ll. 19–30 (§2), Jeremiah v. 6, the political reading and the spring sky (§3), *fioco* and l. 70 (§5), Can Grande and the other candidates, ll. 106–108 (§8), the second death (§9), the Emperor and his city, Virgil's "rebellion" and the gate of St Peter (§10)
- the commentary writes «Kamila» for Camilla

Not applied:
- the heading of §3 («linkeca») follows the translation and stays with it
- the printed *Feltro e Feltro* (optional)

Still open:
- the translation points above, first the pronoun of the she-wolf, «Virgilio», «Kamilo» and ll. 58–60, 97–98 (`verse/` is not changed)

## Canto 2

References:
- Carlyle: [texts/en/008-canto-02.md](../../../texts/en/008-canto-02.md)
- Oelsner: [texts/en-oelsner/003-canto-02.md](../../../texts/en-oelsner/003-canto-02.md)

Targets:
- [verse/eo/it/inferno/02.txt](../../../verse/eo/it/inferno/02.txt)
- [commentary/eo/inferno/02.md](02.md)

See also the `## Canto 2` section of the English memo, [commentary/en/inferno/MEMO.md](../../en/inferno/MEMO.md), for the shared points:
- l. 18 *il chi e il quale* («kiu kaj kia li estis»)
- the variant of l. 81 («vi bezonas nur malkaŝi al mi vian deziron»)
- l. 60 *mondo*
- l. 55 *stella*

### Translation (`02.txt`)

#### Issues

- **l. 35 «freneza»** for *folle*: «freneza» means "insane". In Dante *folle* means rash or presumptuous (cf. Ulysses' *folle volo*, Inf. xxvi; Carlyle: "foolish"). «malsaĝa» or «aroganta» may fit better. Minor.
- **l. 113 «honesta parolo»**: the Italian *onesto* means "dignified, noble" (Carlyle: "noble speech"), while Esperanto «honesta» means "honest". Consider «nobla» or «digna».
- **l. 48 «kiam ĝi ektimas pro ombro»**: *ombra* here is a verb, "shies" (Carlyle's note: "takes fright, is startled"). «pro ombro» adds a literal shadow. It is defensible etymologically, but it makes the line more concrete than the original. Minor.

#### Good points

- l. 22 «kiuj ambaŭ» and l. 102 «kie mi sidis kun la antikva Raĥel» are clear and correct.
- The name «Vergilio» does not occur in this canto, so the Virgilio/Vergilio issue of Canto 1 does not arise here.

### Commentary (`02.md`)

#### Line ranges and gaps

- **§3 `lines 10-30`**: ll. 22–27 are only touched on. In particular, Aeneas's "victory and the papal mantle" (ll. 25–27) is not discussed; Oelsner stresses there the complementary relation of Empire and Papacy (*De Monarchia*).
- **§7 `lines 73-93`**: ll. 76–78 (Beatrice, through whom alone mankind exceeds everything within the Moon's heaven) are not discussed. Both references annotate them.
- **§9 `lines 106-117`**: the "death on the river where the sea has no boast" (ll. 107–108) is not discussed. Carlyle: the rivers of Hell do not reach the sea. Oelsner: *la morte* = the dark wood, *la fiumana* = the three beasts.
- **§10 `lines 118-142`**: the "three blessed ladies" in the court of heaven (ll. 124–126) are not discussed directly.

#### Content

- **§3 Paul**: only 2 Cor. xii is cited. Oelsner holds that the reference is "obviously" to the medieval *Vision of St Paul* (a descent to Hell); the `en/` and `el/` commentaries mention both. Consider adding it.
- **§8 Lucia**: the commentary gives her as spiritual illumination but does not explain *il tuo fedele*. Oelsner links it to Lucy as patroness of eyesight and to Dante's eye trouble (Vita Nuova § 40; Conv. iii. 9).
- **§6 Limbo «noblaj paganaj animoj»**: Limbo also holds unbaptized infants (Inf. iv). This is a slight simplification. Minor.

#### Good points

- §8 identifies Rachel with the contemplative life, in agreement with both references (Purg. xxvii. 104). The `en/` and `el/` commentaries leave this out.
- §10 explains the three titles "gvidanto, sinjoro, instruisto" (l. 140) well.
- The commentary is also consistent with the references on:
  - the evening of the first day
  - Aeneas, *Aeneid* vi
  - *sensibilmente* = in the body
  - Rome and the seat of Peter as providential
  - the "chosen vessel" (Acts)
  - *viltade*
  - the flower simile

#### Priority

1. The shared translation points in the English memo (l. 18, l. 81).
2. l. 113 «honesta» (false friend).
3. The commentary gaps: ll. 25–27, 76–78, 107–108; the *Vision of Paul*; Lucia and Dante's eyes.

### Status (2026-12-24)

Applied to the commentary:
- added: ll. 25–27 and the *Vision of Paul* (§3), ll. 76–78 (§7), the reason for *il tuo fedele* (§8), ll. 107–108 (§9), ll. 121–126 (§10)

Not applied:
- «noblaj paganaj animoj» for Limbo (§6, minor)

Still open:
- the translation points above, first l. 113 «honesta» (`verse/` is not changed)

## Canto 3

References:
- Carlyle: [texts/en/009-canto-03.md](../../../texts/en/009-canto-03.md)
- Oelsner: [texts/en-oelsner/004-canto-03.md](../../../texts/en-oelsner/004-canto-03.md)

Targets:
- [verse/eo/it/inferno/03.txt](../../../verse/eo/it/inferno/03.txt)
- [commentary/eo/inferno/03.md](03.md)

See also the `## Canto 3` section of the English memo, [commentary/en/inferno/MEMO.md](../../en/inferno/MEMO.md), for the shared variant readings (l. 30 *turbo*, l. 31 *error*, l. 59 *vidi e conobbi*, l. 134 *che balenò*) and shared commentary points.

### Translation (`03.txt`)

#### Issues

- **l. 130 «Finite ĉi tio, la malluma ebenaĵo...»**: using the adverbial participle «Finite» with its own subject «ĉi tio» is unidiomatic/ungrammatical in standard Esperanto (prefer e.g. «Kiam tio finiĝis» or «Post kiam li finis tion»).
- **l. 12 «ilia senco estas por mi malfacila»**: «malfacila» leans toward "difficult to understand", whereas Carlyle notes *duro* means "bitter, fearful". «peza» or «dura» would preserve the harshness better. Minor.
- **ll. 134–135 «kiu ekfulmigis … kiu venkis»**: minor repetition of «kiu».

#### Good points

- Names «Aĥerono» and «Karono» are consistent between the translation and the commentary.
- l. 14 «ĉian timan heziton» renders *sospetto* well and matches §2.
- l. 37 «malnobla ĥoro» renders *cattivo coro* accurately ("ignoble/base").
- l. 117 «logvoko» (lure-call) is an apt rendering of *richiamo*.

### Commentary (`03.md`)

#### Line ranges and gaps

- **§6 `lines 61-69` quotes ll. 52–54 (mismatch)**: §6's first quote is `<!-- quote it 52-54 verse=eo/it -->` (the banner), which lies *outside* §6's own line range (in §5's `lines 52-60`).
- **§3 `lines 22-27` / §4 `lines 28-51`**: the split cuts a single sentence in half—ll. 25–27 are the subject of «faris tumulton» in l. 28. §3 should run to l. 30.
- **§2 `lines 10-21`**: **l. 18** (*il ben dello intelletto* — "the good of the intellect", Carlyle: knowledge of God, *Conv.* ii. 14) is not discussed, unlike in `en/` and `el/`.
- **§1 `lines 1-9`**: ll. 7–8 ("eternal things" — Oelsner: first matter, angels, heavens) are not discussed (shared with `en/`).
- **§4 `lines 28-51`**: ll. 40–48 (why deep Hell does not receive them, no hope of death) are not discussed.

#### Good points

- §2 discusses ll. 19–21 (Virgil's hand and cheerful face), which `en/` and `el/` skip.
- §5 notes that Celestine V was later canonised (matching Carlyle's note) and mentions Pontius Pilate.
- §6 discusses ll. 67–69 (blood, tears, worms), which `en/` and `el/` skip.
- §7–§10 have clean, accurate line-range boundaries (`70-93`, `94-96`, `97-129`, `130-136`).

#### Consistent with the references

- Trinity (Power, Wisdom, Love)
- Neutral angels not in the Bible
- Celestine V (1294, Boniface VIII, later canonised)
- *kontrapaso* and the banner
- Acheron, Charon and the autumn leaves from *Aen.* vi
- Fear turning into desire under divine justice (ll. 124–127)

#### Priority

1. Fix the grammar of l. 130 («Finite ĉi tio»).
2. Fix the line-range/quote mismatches: §6 quoting ll. 52–54 outside its range, and §3/§4 splitting the sentence at l. 27/28.
3. Additions to consider: l. 18 (*il ben dello intelletto*), ll. 7–8 ("eternal things"), and ll. 40–48.

### Status (2026-12-24)

Applied to the commentary:
- ranges of §§3–4 (22–30, 31–51)
- §6 now says that the banner of ll. 52–54 was seen just before (the quote refers back to §5)
- added: ll. 7–8 (§1), l. 18 (§2), ll. 28–30 (§3), ll. 40–48 (§4)

Still open:
- l. 130 «Finite ĉi tio» and the other translation points above (`verse/` is not changed)

## Canto 4

References:
- Carlyle: [texts/en/010-canto-04.md](../../../texts/en/010-canto-04.md)
- Oelsner: [texts/en-oelsner/005-canto-04.md](../../../texts/en-oelsner/005-canto-04.md)

Targets:
- [verse/eo/it/inferno/04.txt](../../../verse/eo/it/inferno/04.txt)
- [commentary/eo/inferno/04.md](04.md)

See also the `## Canto 4` section of the English memo, [commentary/en/inferno/MEMO.md](../../en/inferno/MEMO.md), for the shared variant readings (l. 36 *porta*, l. 68 *di qua dal sonno*, l. 95 *di quel signor*, l. 141 *Lino*).

### Translation (`04.txt`)

#### Issues

No major errors found.

- **l. 68 «ĉi-flanke de la dormo»**: very literal for *di qua dal sonno* ("since my sleep"). Minor.

#### Good points

- l. 124 «Kamilan» uses the feminine form «Kamila» (fixing the masculine-looking «Kamilo» used in Canto 1 l. 107).

### Commentary (`04.md`)

#### Line ranges and gaps

All line ranges (`1-12` through `145-151`) are clean and contiguous.

- **§7**: omits Eloquence as the traditional reading of the stream (both references).
- **§8**: focuses on Brutus, the Roman women and Saladin, skipping Electra, Hector, Aeneas and Caesar. Minor.

#### Good points

- §7 lists both the seven moral/intellectual virtues and the seven liberal arts (matching Oelsner).
- §8 clearly distinguishes Lucius Junius Brutus from Caesar's assassin.

#### Consistent with the references

- Harrowing of Hell, Limbo's desire without hope, Homer and the four poets, Saladin, Aristotle, Avicenna, Averroes.

#### Priority

No urgent issues.

### Status (2026-12-24)

Applied to the commentary:
- added: the stream as eloquence (§7)

Not applied:
- Electra, Hector, Aeneas and Caesar in §8 (minor)

Still open:
- l. 68 (minor; `verse/` is not changed)

## Canto 5

References:
- Carlyle: [texts/en/011-canto-05.md](../../../texts/en/011-canto-05.md)
- Oelsner: [texts/en-oelsner/006-canto-05.md](../../../texts/en-oelsner/006-canto-05.md)

Targets:
- [verse/eo/it/inferno/05.txt](../../../verse/eo/it/inferno/05.txt)
- [commentary/eo/inferno/05.md](05.md)

See also the `## Canto 5` section of the English memo, [commentary/en/inferno/MEMO.md](../../en/inferno/MEMO.md), for the shared variant readings (ll. 64–67 *vedi*, l. 83 *alzate*, l. 96 *ci tace*) and l. 104 *piacer*.

### Translation (`05.txt`)

#### Issues

- **l. 107 «Kaino atendas tiun»** for *Caina attende*: renders *Caina* (the zone in Circle IX) as «Kaino» (the biblical person Cain), making the line read as "Cain awaits him". Commentary §7 has to explain «La nomo *Caina*, ĉi tie Kaino, indikas la regionon...». Consider «Kaina» or «Kainejo».
- **l. 89 «malhelblua aero»** ("dark-blue air") for *aer perso*: Dante defines *perso* (*Conv.* iv. 20, cited by Carlyle) as a mix of purple and black with black prevailing. «malhelblua» shifts the color to blue. Minor.
- **l. 72 «mi preskaŭ perdis la konscion»** ("I almost lost consciousness") for *fui quasi smarrito* ("I was almost bewildered"): slightly too strong, anticipating the actual faint at l. 141. Minor.
- **l. 116 «Francesca»**: kept in Italian spelling while other names are Esperantized (`Minoso`, `Semiramiso`, `Kleopatro`, `Lanceloto`, `Galeoto`). Consistent with the commentary; minor.

### Commentary (`05.md`)

#### Line ranges and gaps

- **§4 `lines 40-57` / §5 `lines 58-84` (mismatch)**:
  - §4's range includes the starlings and cranes (ll. 40–49), which are not discussed in §4 but in §5.
  - §4 discusses Dido, Cleopatra, Helen, Achilles, Paris and Tristan (ll. 61–67), which fall in §5's range (`58-84`).
  - Better boundaries would put the birds and famous lovers in aligned sections (e.g. §4 `40-72`, §5 `73-84`).
- §6 (`85-105`) skips ll. 88–99 (Francesca's courteous greeting and the Po/Ravenna geography, though §7 names Ravenna). Minor.

#### Consistent with the references

- Minos, *kontrapaso*, Semiramis (*libito/licito*), Ravenna and Guido da Polenta, Gianciotto Malatesta, Caina, Boethius and Virgil, Lancelot and Galeotto.

#### Priority

1. Fix the §4/§5 line-range mismatch (`40-57` / `58-84`).
2. Reconsider «Kaino» for *Caina* in l. 107 (and §7).

### Status (2026-12-24)

Applied to the commentary:
- ranges of §§4–6 (40–72, 73–87, 88–105), so that the birds and the famous lovers stand with §4 and the simile of the doves (ll. 82–87) stays whole
- added: ll. 40–49 and 70–72 (§4), ll. 88–99 (§6)

Still open:
- l. 107 «Kaino» for *Caina* (§7 explains the form and stays with it), ll. 72, 89 and 116 (`verse/` is not changed)

## Canto 6

References:
- Carlyle: [texts/en/012-canto-06.md](../../../texts/en/012-canto-06.md)
- Oelsner: [texts/en-oelsner/007-canto-06.md](../../../texts/en-oelsner/007-canto-06.md)

Targets:
- [verse/eo/it/inferno/06.txt](../../../verse/eo/it/inferno/06.txt)
- [commentary/eo/inferno/06.md](06.md)

See also the `## Canto 6` section of the English memo, [commentary/en/inferno/MEMO.md](../../en/inferno/MEMO.md), for the shared variant readings (l. 18 *scuoia*, l. 88 *quando tu sarai*, l. 115 *Pluto*).

### Translation (`06.txt`)

#### Issues

No major errors found. The translation is clean and accurate, and the Florentine names are consistent with the commentary.

### Commentary (`06.md`)

#### Line ranges and gaps

- **§8 `lines 91-108` / §9 `lines 109-115` (mismatch)**: §8 discusses ll. 109–111 (that the damned never reach true perfection), which fall in §9's range ("Pluto"). The boundary should be `91-111` and `112-115`.

#### Good points

- §4 discusses ll. 34–36 (empty shades that look like bodies, preparing the resurrection theme), which `en/` and `el/` skip.
- §8 explicitly names Christ as Judge for l. 96 (matching Oelsner's note).

#### Consistent with the references

- Cerberus and *Aeneid* vi (Sibyl's cake replaced by earth), Ciacco, White/Black Guelfs (Cerchi), Boniface VIII and Charles of Valois, Farinata/Tegghiaio/Rusticucci/Mosca/Arrigo, Aristotelian-scholastic perfection after resurrection, Pluto/Plutus.

#### Priority

1. Adjust the §8/§9 line-range boundary (`91-111` / `112-115`).

### Status (2026-12-24)

Applied to the commentary:
- ranges of §§8–9 (91–111, 112–115)

## Canto 7

References:
- Carlyle: [texts/en/013-canto-07.md](../../../texts/en/013-canto-07.md)
- Oelsner: [texts/en-oelsner/008-canto-07.md](../../../texts/en-oelsner/008-canto-07.md)

Targets:
- [verse/eo/it/inferno/07.txt](../../../verse/eo/it/inferno/07.txt)
- [commentary/eo/inferno/07.md](07.md)

See also the `## Canto 7` section of the English memo, [commentary/en/inferno/MEMO.md](../../en/inferno/MEMO.md), for the shared variant readings (l. 6 *non ci torrà*, l. 12 *strupo*, l. 106 *In la palude va*).

### Translation (`07.txt`)

#### Issues

- **ll. 91–92 «kiun oni tiel krucumas / ĝuste fare de tiuj» (grammar error)**: mixes active «oni … krucumas» with passive agent «fare de tiuj». Should be passive («kiu estas tiel krucumata / ĝuste fare de tiuj») or active without «fare de» («kiun tiel krucumas / ĝuste tiuj»).

### Commentary (`07.md`)

#### Line ranges and gaps

All line ranges (`1-9` through `118-130`) are clean and contiguous.

- Minor omissions: §3 (`13-30`) skips the sails simile (ll. 13–15); ll. 98–99 (stars sinking = past midnight) are not mentioned.

#### Good points

- §7 explains «aliaj dioj» (l. 87) as the heavenly intelligences (matching Carlyle's note citing *Conv.* ii. 5) and §8 explains «unuaj kreaĵoj» (l. 95) as angels.

#### Consistent with the references

- *Pape Satàn*, Plutus/Pluto, Archangel Michael (*Rev.* xii), Charybdis, Aristotelian moderation, clerical avarice, closed fist vs. shorn hair, Fortune (Boethius), Styx, wrathful vs. *accidioso fummo*.

#### Priority

1. Fix the active/passive grammar clash in ll. 91–92.

### Status (2026-12-24)

Applied to the commentary:
- the accusative «Danten»

Not applied:
- ll. 13–15 and 98–99 (minor)

Still open:
- ll. 91–92 «kiun oni … fare de tiuj» (`verse/` is not changed)

## Canto 8

References:
- Carlyle: [texts/en/014-canto-08.md](../../../texts/en/014-canto-08.md)
- Oelsner: [texts/en-oelsner/009-canto-08.md](../../../texts/en-oelsner/009-canto-08.md)

Targets:
- [verse/eo/it/inferno/08.txt](../../../verse/eo/it/inferno/08.txt)
- [commentary/eo/inferno/08.md](08.md)

### Translation (`08.txt`)

#### Issues

- **l. 74 «kiu interne ĝin ardigas, montras ilin ruĝaj» (high priority grammar error)**: «ĝin» (singular) disagrees with «ĝiajn moskeojn» (l. 70, plural) and with «ilin ruĝaj» in the same line. Should be «kiu interne **ilin** ardigas».
- **ll. 103–104 «Kaj tiu sinjoro, kiu kondukis min tien, / li diris al mi»**: redundant «li» after the subject «tiu sinjoro» (anacoluthon).
- **l. 91 «laŭ la freneza vojo»** for *per la folle strada*: same *folle* = "rash/presumptuous" nuance as Canto 2 l. 35. Minor.
- **l. 127 «la skribon pri morto»** for *la scritta morta*: both references have "dead inscription". Minor.

### Commentary (`08.md`)

#### Line ranges and gaps

- **§8 `lines 76-87` / §9 `lines 88-117` (minor overlap)**: §8 discusses the demons' proposal to separate Virgil and Dante (ll. 89–93), which falls in §9's range.

#### Consistent with the references

- Tower signals, Phlegyas (Apollo and Coronis), living body in the boat, Filippo Argenti (Adimari), Luke 11:27, Dis and *meschite*, fallen angels, Harrowing of Hell and unbarred gate, coming messenger.

#### Priority

1. Fix pronoun number in l. 74 («ĝin» → «ilin»).
2. Remove redundant «li» in l. 104.

### Status (2026-12-24)

Applied to the commentary:
- ranges of §§8–9 (76–93, 94–117)

Still open:
- l. 74 «ĝin», ll. 103–104 «li» and the other translation points above (`verse/` is not changed)

## Canto 9

References:
- Carlyle: [texts/en/015-canto-09.md](../../../texts/en/015-canto-09.md)
- Oelsner: [texts/en-oelsner/010-canto-09.md](../../../texts/en-oelsner/010-canto-09.md)

Targets:
- [verse/eo/it/inferno/09.txt](../../../verse/eo/it/inferno/09.txt)
- [commentary/eo/inferno/09.md](09.md)

See also the `## Canto 9` section of the English memo, [commentary/en/inferno/MEMO.md](../../en/inferno/MEMO.md), for the shared variant readings (l. 54 *mal non vengiammo*, l. 80 *al passo*).

### Translation (`09.txt`)

#### Issues

- **l. 41 «korne vipurojn» (grammar error)**: adverb «korne» modifying noun «vipurojn» for *ceraste* ("horned serpents"). Should be «kornajn vipurojn» or «kornovipurojn».
- **Name inconsistencies between translation and commentary**:
  - l. 48 «Tizifono» vs. commentary §4 «Tesifono».
  - ll. 112–113 «Arlo», «Polo» vs. commentary §10 «Arles», «Pola».
- **l. 115 «diversa»** for *varo* ("uneven"): slightly flat. Minor.

### Commentary (`09.md`)

#### Line ranges and gaps

- **§4 `lines 34-42` / §5 `lines 43-57` (minor overlap)**: §4 already names the Furies and their self-mutilation (ll. 43–51), which fall in §5's range ("Medusa").
- **Cross-canto name inconsistency**: Canto 8 and Canto 10 use «Dito» (matching `verse/eo/it/inferno/08.txt`), while Canto 9 switches to «Diso». Also, Canto 9 switches to «Danton» (from «Dante» / «Dante-n» in earlier cantos).

#### Consistent with the references

- Erichtho (*Pharsalia*), Furies, Proserpina, Medusa, Theseus and Pirithous, address to the reader, heavenly messenger, Hercules and Cerberus, Arles and Pola, heresiarchs.

#### Priority

1. Fix «korne vipurojn» in l. 41.
2. Unify name spellings (Tizifono/Tesifono, Arlo/Arles, Polo/Pola, Dito/Diso).

### Status (2026-12-24)

Applied to the commentary:
- ranges of §§4–5 (34–51, 52–57)
- names as in the translation: «Dito», «Tizifono», «Arlo», «Polo»; «Dante», accusative «Danten», in all cantos of the canticle, for «Danto» and «Danton»

Still open:
- l. 41 «korne vipurojn» and l. 115 (`verse/` is not changed)

## Canto 10

References:
- Carlyle: [texts/en/016-canto-10.md](../../../texts/en/016-canto-10.md)
- Oelsner: [texts/en-oelsner/011-canto-10.md](../../../texts/en-oelsner/011-canto-10.md)

Targets:
- [verse/eo/it/inferno/10.txt](../../../verse/eo/it/inferno/10.txt)
- [commentary/eo/inferno/10.md](10.md)

See also the `## Canto 10` section of the English memo, [commentary/en/inferno/MEMO.md](../../en/inferno/MEMO.md), for l. 1 *secreto calle* and l. 63 *cui*.

### Translation (`10.txt`)

#### Issues

- **l. 11 «kiam el Josafat ĉi tien revenos» (grammar error)**: missing subject «ili» ("when *they* return here from Jehoshaphat").
- **l. 32 «Vidu tie Farinata, kiu rektiĝis» (grammar error)**: missing accusative ending on «Farinata» (direct object of «Vidu»; e.g. «Farinata-n» or «Farinaton»).
- **l. 104 «se iu alia ne alportas al ni»**: transitive «alportas» lacks a direct object (e.g. «tion» or «novaĵojn»). Minor.
- **ll. 127–128 «kion aŭdinta / vi estas»**: awkward participle split mirroring the Italian enjambment. Minor.

### Commentary (`10.md`)

#### Line ranges and gaps

- **§10 (`lines 109-136`) gap**: does not mention **Emperor Frederick II** or **Cardinal Ottaviano degli Ubaldini** (ll. 119–120), which both references annotate at length.
- **§9 `lines 94-108` / §10 `lines 109-136` (minor overlap)**: §9 ends by discussing Dante's request to tell Cavalcante that Guido is alive (ll. 109–111), which falls in §10's range.

#### Good points

- §3 notes Farinata's death in 1264 and posthumous heresy condemnation in 1283; §6 notes Guido's death in August 1300 (matching Oelsner).

#### Consistent with the references

- Epicurus and denial of immortality, Jehoshaphat, Farinata (1248, 1260, Benevento 1266, Montaperti, Empoli), Cavalcante and Guido, Proserpina = Moon / 50 months / 1304, foresight vs. ignorance of the present, Beatrice and Cacciaguida (*Par.* xvii).

#### Priority

1. Fix the grammar errors in l. 11 (missing «ili») and l. 32 (missing accusative on «Farinata»).
2. Add discussion of Frederick II and the Cardinal (ll. 119–120) in §10.

### Status (2026-12-24)

Applied to the commentary:
- ranges of §§9–10 (94–114, 115–136), so that Dante's request (ll. 109–114) stands with §9
- added: Frederick II and the Cardinal (§10)

Still open:
- l. 11, the missing «ili»; l. 32 «Farinata»; ll. 104 and 127–128 (`verse/` is not changed)

## Canto 11

References:
- Carlyle: [texts/en/017-canto-11.md](../../../texts/en/017-canto-11.md)
- Oelsner: [texts/en-oelsner/012-canto-11.md](../../../texts/en-oelsner/012-canto-11.md)

Targets:
- [verse/eo/it/inferno/11.txt](../../../verse/eo/it/inferno/11.txt)
- [commentary/eo/inferno/11.md](11.md)

See also the `## Canto 11` section of the English memo, [commentary/en/inferno/MEMO.md](../../en/inferno/MEMO.md), for l. 90 *vendetta* and the *Coro* note.

### Translation (`11.txt`)

#### Issues

- **ll. 82–83 «nekontinentecon … nekontinenteco»**: unusual coinage in Esperanto (normally *senmodereco* / *malmodereco*; *kontinenta* means "continental"). Consistent with commentary §8, but worth reconsidering.
- **l. 115 «la krutaĵo tie pli fore estas malsuprenirata»**: passive form of normally intransitive *malsupreniri* is awkward (prefer e.g. «tie pli fore oni malsupreniras la krutaĵon»). Minor.

### Commentary (`11.md`)

#### Line ranges and gaps

All line ranges (`1-6` through `112-115`) are clean and contiguous.

- Minor: §10 explains «Coro», while l. 114 translates it as «la nordokcidento».

#### Consistent with the references

- Pope Anastasius II (496–498) and Photinus, three rings of violence, Sodom and Cahors, simple fraud vs. treachery, Aristotle's *Ethics* and *Physics*, Genesis, usury, Pisces and Wain.

#### Priority

1. Reconsider «nekontinenteco» (ll. 82–83 and §8) and the passive in l. 115.

### Status (2026-12-24)

Applied to the commentary:
- *Coro* given as the Italian word (§10)

Still open:
- «nekontinenteco» (ll. 82–83, and §8 with them) and l. 115 (`verse/` is not changed)

## Canto 12

References:
- Carlyle: [texts/en/018-canto-12.md](../../../texts/en/018-canto-12.md)
- Oelsner: [texts/en-oelsner/013-canto-12.md](../../../texts/en-oelsner/013-canto-12.md)

Targets:
- [verse/eo/it/inferno/12.txt](../../../verse/eo/it/inferno/12.txt)
- [commentary/eo/inferno/12.md](12.md)

See also the `## Canto 12` section of the English memo, [commentary/en/inferno/MEMO.md](../../en/inferno/MEMO.md), for l. 49 and l. 125 *cocea*.

### Translation (`12.txt`)

#### Issues

No major errors found.

- **l. 110 «Azzolino» vs. commentary §8 «Ezzelino la III-a da Romano»**: minor name form difference.

### Commentary (`12.md`)

#### Line ranges and gaps

All line ranges (`1-11` through `121-139`) are clean and contiguous.

- Minor: §10 (`121-139`) does not discuss Attila, Pyrrhus, or Sextus (ll. 134–135).

#### Consistent with the references

- Slavini di Marco, Minotaur/Pasiphaë/Ariadne, Christ's earthquake and Empedocles, Phlegethon, Nessus/Chiron/Pholus, Alexander/Dionysius/Ezzelino/Obizzo, Guy de Montfort and Henry of Almain, two Riniers.

#### Priority

No urgent issues.

### Status (2026-12-24)

Applied to the commentary:
- §8 gives the form «Azzolino» of the translation beside «Ezzelino»

Not applied:
- Attila, Pyrrhus and Sextus in §10 (minor)

## Canto 13

References:
- Carlyle: [texts/en/019-canto-13.md](../../../texts/en/019-canto-13.md)
- Oelsner: [texts/en-oelsner/014-canto-13.md](../../../texts/en-oelsner/014-canto-13.md)

Targets:
- [verse/eo/it/inferno/13.txt](../../../verse/eo/it/inferno/13.txt)
- [commentary/eo/inferno/13.md](13.md)

See also the `## Canto 13` section of the English memo, [commentary/en/inferno/MEMO.md](../../en/inferno/MEMO.md), for l. 21 *torrien fede* and l. 108 *molesta*.

### Translation (`13.txt`)

#### Issues

- **ll. 120–121 «Kaj la alia, al kiu ŝajnis, ke li tro malrapidas, / li kriis»**: redundant «li» after «la alia» (anacoluthon).
- **Name inconsistencies**:
  - l. 96 «Minoo» vs. commentary §8 «Minoso» (and Canto 5 «Minoso»).
  - l. 133 «Jakopo … de Santo Andrea» vs. commentary §9 «Iacopo da Sant’Andrea».
- **ll. 139–140 «kiuj venintaj / estas»**: stiff participle split mirroring Italian. Minor.

### Commentary (`13.md`)

#### Line ranges and gaps

All line ranges (`1-6` through `130-151`) are clean and contiguous (minor: §7 `70-75` mentions Pier's request in ll. 76–78).

- **§9 grammar**: «kaptas Iacopo» lacks accusative (`Iacopo-n`). Minor.

#### Consistent with the references

- Harpies and Polydorus (*Aen.* iii), Pier della Vigna (1249), Envy, resurrection without reunion, Lano (Toppo, 1288) and Iacopo da Sant'Andrea, anonymous Florentine suicide, Mars vs. John the Baptist and Attila legend.

#### Priority

1. Remove redundant «li» in l. 121 and unify «Minoo/Minoso» and «Jakopo/Iacopo».

### Status (2026-12-24)

Applied to the commentary:
- ranges of §§7–8 (70–78, 79–108)
- «Jakopo de Santo Andrea» as in the translation, with the accusative «Jakopon» (§9)

Still open:
- l. 96 «Minoo» (Canto 5 and the commentary have «Minoso»), ll. 120–121 «li», ll. 139–140 (`verse/` is not changed)

## Canto 14

References:
- Carlyle: [texts/en/020-canto-14.md](../../../texts/en/020-canto-14.md)
- Oelsner: [texts/en-oelsner/015-canto-14.md](../../../texts/en-oelsner/015-canto-14.md)

Targets:
- [verse/eo/it/inferno/14.txt](../../../verse/eo/it/inferno/14.txt)
- [commentary/eo/inferno/14.md](14.md)

See also the `## Canto 14` section of the English memo, [commentary/en/inferno/MEMO.md](../../en/inferno/MEMO.md), for l. 48 *marturi*.

### Translation (`14.txt`)

#### Issues

- **ll. 50–51 «Kaj tiu sama, kiu ekrimarkis, / ... / li kriis»**: redundant «li» after «tiu sama» (anacoluthon).
- **l. 59 «kaj li fulmofrapu min»**: switches from conditional («Se Jupitero lacigus… aŭ se li lacigus…», ll. 52, 55) to volitive «fulmofrapu» (should be «fulmofrapus»).

### Commentary (`14.md`)

#### Line ranges and gaps

- **§9 `lines 112-117` / §10 `lines 118-142` (minor overlap)**: §9 mentions Cocytus (ll. 118–119, in §10's range).

#### Consistent with the references

- Cato (*Pharsalia*), three postures, Alexander in India, Capaneus (*Thebaid*), Bulicame, Crete/Saturn/Rhea/Ida, Old Man of Crete (*Daniel* ii, Damietta to Rome), infernal rivers, Lethe in Purgatory.

#### Priority

1. Remove redundant «li» in l. 51 and fix «fulmofrapu» → «fulmofrapus» in l. 59.

### Status (2026-12-24)

Applied to the commentary:
- ranges of §§9–10 (112–120, 121–142)

Still open:
- ll. 50–51 «li» and l. 59 «fulmofrapu» (`verse/` is not changed)

## Canto 15

References:
- Carlyle: [texts/en/021-canto-15.md](../../../texts/en/021-canto-15.md)
- Oelsner: [texts/en-oelsner/016-canto-15.md](../../../texts/en-oelsner/016-canto-15.md)

Targets:
- [verse/eo/it/inferno/15.txt](../../../verse/eo/it/inferno/15.txt)
- [commentary/eo/inferno/15.md](15.md)

See also the `## Canto 15` section of the English memo, [commentary/en/inferno/MEMO.md](../../en/inferno/MEMO.md), for l. 4 *Guizzante*, l. 29 *chinando la mano*, and l. 72 *becco*.

### Translation (`15.txt`)

#### Issues

No major errors found.

- **ll. 26–27**: repeats «vizaĝo» in two consecutive lines (Italian: *aspetto* / *viso*). Minor.
- **l. 9 «Carentana»**: kept in Italian form (vs. *Karintio*). Minor.

### Commentary (`15.md`)

#### Line ranges and gaps

- **§8–§9 gap**: does not identify **Bishop Andrea de' Mozzi** (ll. 112–114, transferred from Arno to Bacchiglione by Boniface VIII), which both references annotate (and `el/` §9 covers).
- **§1 `lines 1-3` / §2 `lines 4-30` (minor overlap)**: §1 discusses the Flemish and Paduan dikes (ll. 4–12, in §2's range).
- **Style note**: uses uninflected «Dante» as direct object (`rekonas Dante`, `helpas Dante`, `prezentas Dante`), whereas earlier cantos used `Dante-n` or `Danton`.

#### Consistent with the references

- Brunetto Latini (d. 1294, *Trésor*), Fiesole vs. Rome, White/Black Guelfs, Priscian and Francesco d'Accorso, Verona green-cloth race.

#### Priority

1. Add identification of Bishop Andrea de' Mozzi (ll. 112–114) in §8/§9.

### Status (2026-12-24)

Applied to the commentary:
- ranges of §§1–2 (1–12, 13–30) and §§8–9 (97–114, 115–124)
- added: Andrea de' Mozzi (§8)
- the accusative «Danten», here and in Cantos 1, 4, 5 and 7

Still open:
- ll. 9 and 26–27 (minor; `verse/` is not changed)

## Canto 16

References:
- Carlyle: [texts/en/022-canto-16.md](../../../texts/en/022-canto-16.md)
- Oelsner: [texts/en-oelsner/017-canto-16.md](../../../texts/en-oelsner/017-canto-16.md)

Targets:
- [verse/eo/it/inferno/16.txt](../../../verse/eo/it/inferno/16.txt)
- [commentary/eo/inferno/16.md](16.md)

See also the `## Canto 16` section of the English memo, [commentary/en/inferno/MEMO.md](../../en/inferno/MEMO.md), for shared variant readings (l. 30 *tinto*, l. 70 *Guiglielmo*, l. 81 *se sì parli*).

### Translation (`16.txt`)

#### Issues

- **l. 102 «kie ĝi devus esti ricevata de mil»**: «de mil» ("by a thousand") is hard to understand without a note. The line *ove dovea per mille esser recetto* is disputed. Both references take *recetto* as a noun, "where for a thousand there should be refuge" (the abbey, or a planned village); the other reading takes it of the water, which falls in one leap where it should be received in a thousand (falls). The translation follows the latter. Not an error, but the choice is worth confirming. Shared with `en/` and `el/`.

### Commentary (`16.md`)

#### Line ranges and gaps

All line ranges (`1-3` through `115-136`) are clean and contiguous.

#### Consistent with the references

- Sodomites as violent against nature, wrestlers simile, Guido Guerra, Tegghiaio Aldobrandi (Montaperti 1260), Iacopo Rusticucci, Guiglielmo Borsiere, Florence's *gente nuova* and *sùbiti guadagni*, Acquacheta/Montone above San Benedetto, cord and *lonza* (rightly noting disputed symbolism), *comedìa*, Geryon rising like a diver.

#### Priority

1. Confirm the reading of l. 102 (*recetto*), and consider a note in the commentary.

### Status (2026-12-24)

Applied to the commentary:
- added: the two readings of l. 102 (§8)

Still open:
- the reading of l. 102 is a choice, now explained in §8

## Canto 17

References:
- Carlyle: [texts/en/023-canto-17.md](../../../texts/en/023-canto-17.md)
- Oelsner: [texts/en-oelsner/018-canto-17.md](../../../texts/en-oelsner/018-canto-17.md)

Targets:
- [verse/eo/it/inferno/17.txt](../../../verse/eo/it/inferno/17.txt)
- [commentary/eo/inferno/17.md](17.md)

See also the `## Canto 17` section of the English memo, [commentary/en/inferno/MEMO.md](../../en/inferno/MEMO.md), for shared variant readings (l. 14 *lo dosso*, l. 62 *come sangue rossa*, l. 89 *vergogna*, l. 95 *forse*, l. 121 *stoscio*).

### Translation (`17.txt`)

#### Issues

No major errors found.

- **Pronoun shift for Geryon**: alternates between `ĝi` (ll. 5, 13, 15, 34, 42, 101–105, 115–116) and `li`/`lia` (ll. 10–12, 25, 136). Minor.

### Commentary (`17.md`)

#### Line ranges and gaps

- **§2 `lines 4-12` quotes ll. 25–27 (mismatch)**: §2's second quote (`<!-- quote it 25-27 verse=eo/it -->`) falls outside §2's line range (inside §4's `lines 19-57`).

#### Consistent with the references

- Classical vs. Dantean Geryon, Tartars/Turks and Arachne, usury as violence against art (Canto 11), Gianfigliazzi, Ubriachi, Reginaldo degli Scrovegni, Giovanni Buiamonte dei Becchi, Phaethon and Milky Way, Icarus, falconry simile (*cocca*).

#### Priority

1. Align §2's line range with its quote of ll. 25–27.

### Status (2026-12-24)

Applied to the commentary:
- ranges of §§3–4 (13–27, 28–57), with a paragraph on ll. 19–24 (§3)
- §2 now says that the tail of ll. 25–27 is described a little later (the quote refers forward to §3)

Still open:
- the pronouns for Geryon (minor; `verse/` is not changed)

## Canto 18

References:
- Carlyle: [texts/en/024-canto-18.md](../../../texts/en/024-canto-18.md)
- Oelsner: [texts/en-oelsner/019-canto-18.md](../../../texts/en-oelsner/019-canto-18.md)

Targets:
- [verse/eo/it/inferno/18.txt](../../../verse/eo/it/inferno/18.txt)
- [commentary/eo/inferno/18.md](18.md)

See also the `## Canto 18` section of the English memo, [commentary/en/inferno/MEMO.md](../../en/inferno/MEMO.md), for shared variant readings (l. 55 *Ghisolabella*, l. 66 *da conio*, l. 104 *scuffa*).

### Translation (`18.txt`)

#### Issues

- **l. 124 typo**: `batante al si la kapkuk urbon:` — stray space splitting «kapkukurbon» (*zucca*).
- **l. 3 «la ĉirkaŭmuro, kiu ĉirkaŭe ĝin ĉirkaŭas»**: triple repetition of `ĉirkaŭ-` in one line. Minor.

### Commentary (`18.md`)

#### Line ranges and gaps

All line ranges (`1-9` through `127-136`) are clean and contiguous.

- **§10 typo**: `al la soldato Tras ono` — stray space splitting «Trasono» (Thraso).
- **Style note**: switches back to `Dante` (Cantos 16–17 used `Danto`). Minor.

#### Consistent with the references

- Malebolge geography, 1300 Jubilee on Ponte Sant'Angelo, panders and seducers, Venedico Caccianemico (noting death in 1302), Ghisolabella and Obizzo II d'Este, Bologna (*sipa*, Savena and Reno), Jason (Golden Fleece, Lemnos/Hypsipyle, Medea), flatterers in excrement, Alessio Interminei/Antelminelli of Lucca, Thais (Terence's *Eunuchus* / Gnatho and Cicero's *De Amicitia*).

#### Priority

1. Fix the two broken-word typos: `kapkuk urbon` (`18.txt` l. 124) and `Tras ono` (`18.md` §10).

### Status (2026-12-24)

Applied to the commentary:
- the typo «Tras ono» (§10)

Still open:
- l. 124 «kapkuk urbon» and l. 3 (`verse/` is not changed)

## Canto 19

References:
- Carlyle: [texts/en/025-canto-19.md](../../../texts/en/025-canto-19.md)
- Oelsner: [texts/en-oelsner/020-canto-19.md](../../../texts/en-oelsner/020-canto-19.md)

Targets:
- [verse/eo/it/inferno/19.txt](../../../verse/eo/it/inferno/19.txt)
- [commentary/eo/inferno/19.md](19.md)

See also the `## Canto 19` section of the English memo, [commentary/en/inferno/MEMO.md](../../en/inferno/MEMO.md), for shared variant readings (l. 94 *tolsero*, ll. 130–131 *soave per*) and the shared omission of Charles I of Anjou (l. 99).

### Translation (`19.txt`)

#### Issues

No major errors found.

- **ll. 113–114 «la idolanoj, / krom ke ili unu»**: shifts singular *l'idolatre*/*egli* to plural. Minor.

### Commentary (`19.md`)

#### Line ranges and gaps

All line ranges (`1-6` through `115-133`) are clean and contiguous.

- **§2 grammar**: `memorigas Dante pri la baptujo` lacks accusative ending on `Dante` (e.g. `Danten`/`Dante-n`). Minor.
- Minor omission (shared with `en/` and `el/`): does not gloss "against Charles" (l. 99).

#### Consistent with the references

- Simon Magus (*Acts* 8), Baptistery of San Giovanni and Dante's rescue incident, *propagginare*, Boniface VIII (d. 1303, Celestine V), Nicholas III (Orsini, 1277–1280), Clement V (1305–1314, Avignon, Philip IV), Jason in 2 Maccabees, Peter's keys and Matthias (*Acts* 1), Revelation 17, Donation of Constantine.

#### Priority

No urgent issues.

### Status (2026-12-24)

Applied to the commentary:
- ranges of §§8–9 (88–105, 106–114)
- added: Charles of Anjou, l. 99 (§8)
- the accusative «Danten» (§2)

Still open:
- ll. 113–114 (minor; `verse/` is not changed)

## Canto 20

References:
- Carlyle: [texts/en/026-canto-20.md](../../../texts/en/026-canto-20.md)
- Oelsner: [texts/en-oelsner/021-canto-20.md](../../../texts/en-oelsner/021-canto-20.md)

Targets:
- [verse/eo/it/inferno/20.txt](../../../verse/eo/it/inferno/20.txt)
- [commentary/eo/inferno/20.md](20.md)

See also the `## Canto 20` section of the English memo, [commentary/en/inferno/MEMO.md](../../en/inferno/MEMO.md), for shared variant readings (l. 30 *compassion*, l. 65 *e Pennino*, l. 78 *Governolo*) and the *Purgatorio* XXII Manto note.

### Translation (`20.txt`)

#### Issues

- **l. 55 capitalization & grammar (anacoluthon)**: `kaj havas aliflanke la tutan harplenan haŭton, / Ŝi estis Manto,` — capital `Ŝi` immediately after a comma, creating a redundant subject after `Kaj tiu, kiu…` (l. 52). Should simply be `estis Manto,`.
- **l. 118 «Vidu Guido Bonatti; vidu Asdente,» (grammar error)**: missing accusative `-n` on proper names after «Vidu» (compare «Vidu Tirezion» in l. 40).
- **Name inconsistencies between translation and commentary**:
  - l. 77 «Minĉo» vs. commentary §6 «Mincio».
  - l. 110 «Kalkanto» vs. commentary §7 «Kalĥaso».

### Commentary (`20.md`)

#### Line ranges and gaps

All line ranges (`1-9` through `124-130`) are clean and contiguous.

#### Consistent with the references

- Litany processions, *pietà* pun, Amphiaraus (*Thebaid*), Tiresias (*Metam.*), Aruns (Lucan's *Pharsalia*, Luni/Carrara), Manto and Mantua's geography (Benaco/Garda, Peschiera, Mincio) and revision of *Aeneid* x, Casalodi and Pinamonte, Eurypylus and *Aeneid* ii discrepancy, Michael Scot, Guido Bonatti, Asdente of Parma, anonymous witches, Cain and the thorns (moon setting).

#### Priority

1. Fix l. 55 (`Ŝi estis Manto` → `estis Manto`) and add accusative endings in l. 118.
2. Unify «Minĉo/Mincio» and «Kalkanto/Kalĥaso».

### Status (2026-12-24)

Applied to the commentary:
- «Minĉo» and «Kalkanto» as in the translation (§§6–7)

Still open:
- l. 55 «Ŝi estis» and l. 118 (`verse/` is not changed)

## Canto 21

References:
- Carlyle: [texts/en/027-canto-21.md](../../../texts/en/027-canto-21.md)
- Oelsner: [texts/en-oelsner/022-canto-21.md](../../../texts/en-oelsner/022-canto-21.md)

Targets:
- [verse/eo/it/inferno/21.txt](../../../verse/eo/it/inferno/21.txt)
- [commentary/eo/inferno/21.md](21.md)

See also the `## Canto 21` section of the English memo, [commentary/en/inferno/MEMO.md](../../en/inferno/MEMO.md), for shared variant readings (l. 40, l. 46 *convolto*, l. 135 *lessi*, l. 139 *del cul*).

### Translation (`21.txt`)

#### Issues

- **l. 32 character typo**: `laŭgestе,` contains a Cyrillic `е` (U+0435) instead of Latin `e`.
- **ll. 47–48 `"sed la demonoj, kiujn la ponto kovris, / ili kriis:"`**: redundant `ili` (anacoluthon). Also ll. 52–53 comma splice (`Poste ili mordis lin..., / ili diris:`). Minor.

### Commentary (`21.md`)

#### Line ranges and gaps

- **§9 `lines 136-139` quotes ll. 118–120 (mismatch)**: §9's first quote (`<!-- quote it 118-120 verse=eo/it -->`) falls outside §9's line range (inside §8's `lines 115-135`).
- **§4 character typo**: `damnito­n` contains an invisible soft hyphen (U+00AD). Minor.

#### Consistent with the references

- Venetian Arsenal, barrators and Dante's 1302 charges, Santa Zita (Lucca), Bonturo Dati, *Volto Santo* and Serchio, Caprona (1289), Malacoda's lie and 1,266-year Crucifixion earthquake dating (1300 / Holy Saturday), the ten Malebranche, Barbariccia's trumpet.

#### Priority

1. Fix the Cyrillic `е` in `21.txt` l. 32, remove redundant `ili` in l. 48, and align §9's line range in `21.md`.

### Status (2026-12-24)

Applied to the commentary:
- §9 now says that the roll call of ll. 118–123 came a little before (the quote refers back to §8)
- the soft hyphen in «damnito» (§4)

Still open:
- l. 32 «laŭgeste» with a Cyrillic letter, ll. 47–48 «ili» and ll. 52–53 (`verse/` is not changed)

## Canto 22

References:
- Carlyle: [texts/en/028-canto-22.md](../../../texts/en/028-canto-22.md)
- Oelsner: [texts/en-oelsner/023-canto-22.md](../../../texts/en-oelsner/023-canto-22.md)

Targets:
- [verse/eo/it/inferno/22.txt](../../../verse/eo/it/inferno/22.txt)
- [commentary/eo/inferno/22.md](22.md)

See also the `## Canto 22` section of the English memo, [commentary/en/inferno/MEMO.md](../../en/inferno/MEMO.md), for shared variant readings (l. 123 *proposto*, l. 124 *di colpa*).

### Translation (`22.txt`)

#### Issues

- **ll. 34–35 `"kaj Graffiacan, kiu estis plej rekte kontraŭ li, / li hokprenis"`**: redundant `li` (anacoluthon).
- **l. 55 `Cirïatto`**: unusual diaeresis on `ï` (Canto 21 uses `Ciriatto`). Minor.
- **l. 119 `Ĉiu`**: capitalized immediately after a colon (`nova ludo:`). Minor.
- **l. 127 «antaŭi»** for *avanzar* ("outstrip"): normally means "be in front of"; *superi* or *antaŭiĝi* would be clearer. Minor.

### Commentary (`22.md`)

#### Line ranges and gaps

All line ranges (`1-12` through `133-151`) are clean and contiguous.

- **§10 grammar**: `atakas Alichino` lacks accusative ending (`Alichino-n`). Minor.

#### Consistent with the references

- Campaldino (1289) and Aretines, Barbariccia's signal, dolphins and frogs, Ciampolo (noting name is traditional), King Theobald II of Navarre (1253–1270), *famiglia* = royal household, Friar Gomita of Gallura (Nino Visconti), Michel Zanche of Logodoro, Cagnazzo/Alichino/Calcabrina, duck and falcon.

#### Priority

1. Remove redundant `li` in l. 35.

### Status (2026-12-24)

Applied to the commentary:
- the accusative «Alichinon» (§10)

Still open:
- ll. 34–35 «li» and ll. 55, 119 and 127 (`verse/` is not changed)

## Canto 23

References:
- Carlyle: [texts/en/029-canto-23.md](../../../texts/en/029-canto-23.md)
- Oelsner: [texts/en-oelsner/024-canto-23.md](../../../texts/en-oelsner/024-canto-23.md)

Targets:
- [verse/eo/it/inferno/23.txt](../../../verse/eo/it/inferno/23.txt)
- [commentary/eo/inferno/23.md](23.md)

See also the `## Canto 23` section of the English memo, [commentary/en/inferno/MEMO.md](../../en/inferno/MEMO.md), for shared variant readings (l. 63 *Clugnì*, l. 109 *mali*).

### Translation (`23.txt`)

#### Issues

- **l. 42 «tiom, ke ŝi surhavu nur ĉemizon»**: loses the link with «ne haltas» ("does not pause *even long enough* to put on a single shift"), reading instead like "so much that she wears only a shirt". (Same slip in `el/`.)
- **l. 124 «Virgilon»**: uses `Virgilo` here vs. `Vergilio` in commentary `23.md` (and earlier `eo/` cantos). Minor.

#### Good points

- l. 141 «ĉi-flanke» follows the base text, *di qua*. Both references read *di là* ("yonder"), and `en/` and `el/` follow them.

### Commentary (`23.md`)

#### Line ranges and gaps

All line ranges (`1-6` through `139-148`) are clean and contiguous.

#### Consistent with the references

- Friars Minor, Aesop's frog and mouse fable, lead-backed mirror, maternal rescue, gilded lead cloaks (Frederick II legend), Catalano dei Malavolti and Loderingo degli Andalò (1266, Gardingo / Uberti), Caiaphas and Annas, broken bridge from Christ's earthquake, Malacoda's lie (*John* viii. 44).

#### Priority

1. Clarify l. 42.

### Status (2026-12-24)

Nothing in the commentary needed a fix.

Still open:
- l. 42 «tiom, ke …» (the commentary, §3, has the right sense) and l. 124 «Virgilon» (`verse/` is not changed)

## Canto 24

References:
- Carlyle: [texts/en/030-canto-24.md](../../../texts/en/030-canto-24.md)
- Oelsner: [texts/en-oelsner/025-canto-24.md](../../../texts/en-oelsner/025-canto-24.md)

Targets:
- [verse/eo/it/inferno/24.txt](../../../verse/eo/it/inferno/24.txt)
- [commentary/eo/inferno/24.md](24.md)

See also the `## Canto 24` section of the English memo, [commentary/en/inferno/MEMO.md](../../en/inferno/MEMO.md), for shared variant readings (l. 104 *polver*, l. 119 *potenza di Dio*).

### Translation (`24.txt`)

#### Issues

No major errors found.

- **l. 88 «nek tiom da plagoj nek tiel malbonaj»**: slightly awkward case agreement on «malbonaj» modifying object «tiom da plagoj» (`malbonajn`). Minor.

### Commentary (`24.md`)

#### Line ranges and gaps

All line ranges (`1-18` through `142-151`) are clean and contiguous.

- **§9 grammar**: `ne liberigas Vanni` lacks accusative ending (`Vanni-n`). Minor.
- **Style note**: mixes `Dante` (nominative) with `Danton` (accusative). Minor.

#### Consistent with the references

- Aquarius / hoar-frost simile, Malebolge geometry, Virgil's exhortation on fame, Lucan's Libyan serpents, heliotrope stone, phoenix (*Metam.*), Vanni Fucci (San Jacopo sacristy theft), White/Black Guelfs (1301–1302), Moroello Malaspina and *Campo Picen* / Serravalle.

#### Priority

No urgent issues.

### Status (2026-12-24)

Applied to the commentary:
- the accusative «Vanni-n» (§9)

Still open:
- l. 88 (minor; `verse/` is not changed)

## Canto 25

References:
- Carlyle: [texts/en/031-canto-25.md](../../../texts/en/031-canto-25.md)
- Oelsner: [texts/en-oelsner/026-canto-25.md](../../../texts/en-oelsner/026-canto-25.md)

Targets:
- [verse/eo/it/inferno/25.txt](../../../verse/eo/it/inferno/25.txt)
- [commentary/eo/inferno/25.md](25.md)

See also the `## Canto 25` section of the English memo, [commentary/en/inferno/MEMO.md](../../en/inferno/MEMO.md), for l. 144 *la penna*.

### Translation (`25.txt`)

#### Issues

- **l. 148 «ke mi ne klare rekonus Puccio Sciancato;» (grammar error)**: missing accusative ending on direct object `Puccio Sciancato` (`Puccio Sciancato-n`).

### Commentary (`25.md`)

#### Line ranges and gaps

All line ranges (`1-6` through `142-151`) are clean and contiguous.

- **Style note**: uses `Virgilio` and `Danto` (vs. `Vergilio` and `Dante` in Cantos 23–24). Minor.

#### Consistent with the references

- Vanni Fucci's *fiche*, Pistoia and Catiline legend, Capaneus, Cacus (*Aen.* viii, reshaped as centaur), Cianfa Donati and Agnello Brunelleschi, Lucan (Sabellus/Nasidius) and Ovid (Cadmus/Arethusa), Buoso (noting disputed identity), Puccio Sciancato, Francesco Cavalcanti and Gaville.

#### Priority

1. Add accusative ending to `Puccio Sciancato` in l. 148.

### Status (2026-12-24)

Applied to the commentary:
- «Vergilio» and «Dante» throughout, as in the other cantos

Still open:
- l. 148 «Puccio Sciancato» (`verse/` is not changed)

## Canto 26

References:
- Carlyle: [texts/en/032-canto-26.md](../../../texts/en/032-canto-26.md)
- Oelsner: [texts/en-oelsner/027-canto-26.md](../../../texts/en-oelsner/027-canto-26.md)

Targets:
- [verse/eo/it/inferno/26.txt](../../../verse/eo/it/inferno/26.txt)
- [commentary/eo/inferno/26.md](26.md)

See also the `## Canto 26` section of the English memo, [commentary/en/inferno/MEMO.md](../../en/inferno/MEMO.md), for shared variant readings (l. 115 *nostri sensi*, ll. 127–128 *vedea la notte*).

### Translation (`26.txt`)

#### Issues

No major errors found.

- **l. 91 «Circeo»** for *Circe*: unusual form (usually *Circe* or *Kirko*; *Circeo* is the promontory). Minor.
- **Name inconsistency**: l. 62 «Deidamio» vs. commentary §4 «Dejdamio». Minor.

### Commentary (`26.md`)

#### Line ranges and gaps

All line ranges (`1-9` through `127-142`) are clean and contiguous.

#### Consistent with the references

- Invective against Florence, morning dreams, Prato, Elisha and Elijah, Ulysses and Diomedes (Trojan Horse, Deidamia/Achilles, Palladium), Virgil mediating for Greeks (noting Dante did not read Homer in Greek), Pillars of Hercules, *orazion picciola*, Mount Purgatory and shipwreck.

#### Priority

No urgent issues.

### Status (2026-12-24)

Applied to the commentary:
- «Deidamio» as in the translation (§4)

Still open:
- l. 91 «Circeo» (minor; `verse/` is not changed)

## Canto 27

References:
- Carlyle: [texts/en/033-canto-27.md](../../../texts/en/033-canto-27.md)
- Oelsner: [texts/en-oelsner/028-canto-27.md](../../../texts/en-oelsner/028-canto-27.md)

Targets:
- [verse/eo/it/inferno/27.txt](../../../verse/eo/it/inferno/27.txt)
- [commentary/eo/inferno/27.md](27.md)

### Translation (`27.txt`)

#### Issues

- **ll. 42, 102 missing accusative endings on place names**: `kovras Cervia` (l. 42), `teren ĵetu Palestrina` (l. 102) — should take `-n` (`Cervia-n`, `Palestrina-n`).
- **ll. 36–37 capitalization typo**: `tie malsupre kaŝita, / Via Romanjo` — capital `Via` after a comma (same in `en/` and `el/`).

#### Good points

- Nested quotation marks in ll. 100–127 (`“...”` inside `«...»`) are handled cleanly, unlike `en/` and `el/`.

### Commentary (`27.md`)

#### Line ranges and gaps

All line ranges (`1-15` through `124-136`) are clean and contiguous.

#### Consistent with the references

- Sicilian bull (Phalaris and Perillus), Romagna in 1300 (Polenta, Ordelaffi, Malatesta/Verrucchio/Montagna, Maghinardo Pagani), Guido da Montefeltro (Franciscan 1296, d. 1298), Boniface VIII and Colonna / Palestrina (1298, noting Guido's secret counsel is not independently verified), Celestine V, St. Francis vs. black cherub's logic, Minos (8 turns = 8th circle).

#### Priority

1. Add accusative endings in ll. 42, 102 and fix capitalization in l. 37.

### Status (2026-12-24)

Nothing in the commentary needed a fix.

Still open:
- ll. 42 «Cervia», 102 «Palestrina» and 37 «Via» (`verse/` is not changed)

## Canto 28

### References
- `texts/en/034-canto-28.md` (Carlyle)
- `texts/en-oelsner/029-canto-28.md` (Oelsner / Temple Classics)

### Targets
- `verse/eo/it/inferno/28.txt`
- `commentary/eo/inferno/28.md`

See also the `## Canto 28` section of the English memo (`commentary/en/inferno/MEMO.md`) for shared textual variants and cross-language notes.

### 1. Issues in `verse/eo/it/inferno/28.txt`
- **ll. 73, 106 — missing accusative `-n` on proper names**: `memoru Pier da Medicina` (l. 73) and `Vi memoros ankaŭ Mosca` (l. 106) omit the accusative ending (minor; common with unadapted Italian names, though `28.md` adapts/declines others).
- **ll. 103–106 — redundant pronoun**: `Kaj unu, ... / li kriis:` (resumptive `li`, minor).
- **Name inconsistency with `28.md`**: `Roberto Giskardo` (`28.txt` l. 14) vs. `Roberto Gviskardo` (`28.md` §1).

### 2. Issues in `commentary/eo/inferno/28.md`
- No factual or structural errors found. Section line ranges (`1-21` through `127-142`) are contiguous and all quoted lines fall within their section ranges.

### 3. Points consistent with the references
- Accurately covers Livy / Cannae, Robert Guiscard, Ceprano / Benevento (1266), Tagliacozzo / Alardo (1268), Muhammad and Ali (with appropriate historical nuance), Fra Dolcino, Pier da Medicina, Guido del Cassero and Angiolello / Malatestino, Curio, Mosca dei Lamberti / Buondelmonte, and Bertran de Born / Henry the Young King / Ahithophel / *contrapasso*.

### 4. Priority list
- **Low**: Drop redundant `li` in `28.txt` l. 106, and optionally harmonize `Giskardo` / `Gviskardo` and accusative endings in ll. 73, 106.

### Status (2026-12-24)

Applied to the commentary:
- «Giskardo» as in the translation (§1)

Still open:
- ll. 73, 103–106 (minor; `verse/` is not changed)

## Canto 29

### References
- `texts/en/035-canto-29.md` (Carlyle)
- `texts/en-oelsner/030-canto-29.md` (Oelsner / Temple Classics)

### Targets
- `verse/eo/it/inferno/29.txt`
- `commentary/eo/inferno/29.md`

See also the `## Canto 29` section of the English memo (`commentary/en/inferno/MEMO.md`) for shared textual variants and cross-language notes.

### 1. Issues in `verse/eo/it/inferno/29.txt`
- **l. 24 — nonstandard plural**: `aliojn` ("other things"); `alio` is normally singular (`alion` or `aliajn aferojn`, minor).
- **ll. 125, 127 — missing accusative `-n` on proper names**: `Esceptu ... Stricca, ... / kaj Niccolò` (minor).

### 2. Issues in `commentary/eo/inferno/29.md`
- No factual or structural errors found. Section line ranges (`1-3` through `127-139`) are contiguous and all quoted lines fall within their section ranges.

### 3. Points consistent with the references
- Accurately covers Geri del Bello, Valdichiana / Maremma / Sardinia, the plague of Aegina, Griffolino d'Arezzo and Albero of Siena, the Sienese *brigata spendereccia*, and Capocchio.

### 4. Priority list
- **Low**: Replace `aliojn` with `alion` / `aliajn aferojn` in `29.txt` l. 24; optionally add accusatives in ll. 125, 127.

### Status (2026-12-24)

Applied to the commentary:
- the names «Dante» and «Vergilio», as in the other cantos

Still open:
- l. 24 «aliojn» and ll. 125, 127 (minor; `verse/` is not changed)

## Canto 30

### References
- `texts/en/036-canto-30.md` (Carlyle)
- `texts/en-oelsner/031-canto-30.md` (Oelsner / Temple Classics)

### Targets
- `verse/eo/it/inferno/30.txt`
- `commentary/eo/inferno/30.md`

See also the `## Canto 30` section of the English memo (`commentary/en/inferno/MEMO.md`) for shared textual variants and cross-language notes.

### 1. Issues in `verse/eo/it/inferno/30.txt`
- **l. 67 — redundant pronoun**: `La riveretoj ... / ĉiam ili staras antaŭ mi` (resumptive `ili`, minor).
- **l. 115 — literal calque**: `Se mi mensogis, kaj vi falsigis` preserves Italian parataxis (*S'io dissi falso, e tu falsasti*) literally (minor; `Se mi mensogis, vi ja falsigis` is more idiomatic).

### 2. Issues in `commentary/eo/inferno/30.md`
- **§5 (`lines 70-75`) — quote outside section range**: Quotes ll. 89–90 (`<!-- quote it 89-90 verse=eo/it -->`), which fall in §7 (`lines 79-99`).
- **§2 — missing accusative `-n`**: `kaptas Capocchio` (missing `-n` on `Capocchio`, minor).
- Section line ranges (`1-21` through `130-148`) are contiguous.

### 3. Points consistent with the references
- Accurately covers Athamas / Ino / Learchus, Hecuba / Polyxena / Polydorus, Gianni Schicchi and Buoso Donati, Myrrha, Master Adam of Brescia (Romena, Counts Guidi, Fonte Branda debate), Potiphar's wife and Sinon, the mirror of Narcissus, and Virgil's rebuke.

### 4. Priority list
- **Medium**: Resolve the out-of-range quote (ll. 89–90) in `30.md` §5 (`lines 70-75`).
- **Low**: Drop redundant `ili` in `30.txt` l. 67, optionally smooth l. 115, and add accusative `-n` in `30.md` §2 (`Capocchio-n`).

### Status (2026-12-24)

Applied to the commentary:
- §5 now says that ll. 89–90 come a little later (the quote refers forward to §7)
- the accusative «Capocchion» (§2)

Still open:
- l. 67 «ili» and l. 115 (minor; `verse/` is not changed)

## Canto 31

### References
- `texts/en/037-canto-31.md` (Carlyle)
- `texts/en-oelsner/032-canto-31.md` (Oelsner / Temple Classics)

### Targets
- `verse/eo/it/inferno/31.txt`
- `commentary/eo/inferno/31.md`

See also the `## Canto 31` section of the English memo (`commentary/en/inferno/MEMO.md`) for shared textual variants and cross-language notes.

### 1. Issues in `verse/eo/it/inferno/31.txt`
- **ll. 4–5 — split word order**: `ke la lanco kutimis / de Aĥilo kaj de lia patro esti kaŭzo` (very literal Italianate hyperbaton, minor).
- **l. 132 — awkward preposition**: `etendis la manojn kaj prenis mian gvidanton, / per kiuj Heraklo iam sentis fortan premon` (`per kiuj` for *ond'* is slightly awkward; `de kiuj` / `pro kiuj` is clearer).
- **Name inconsistency with `31.md`**: `Efialto` (`31.txt` ll. 94, 108) vs. `Fialto` (`31.md` §§6–7, Epilogue; §6 notes "Fialto, la mita Efialto"). Also `Karizenda` (`31.txt` l. 136), which `31.md` §10 helpfully notes is today usually called `Garisenda`.

### 2. Issues in `commentary/eo/inferno/31.md`
- No factual or structural errors found. Section line ranges (`1-3` through `136-145`) are contiguous and all quoted lines fall within their section ranges.

### 3. Points consistent with the references
- Accurately covers Achilles' spear / Telephus, Roland at Roncevaux, Monteriggioni, elephants and whales / *argomento della mente*, Nimrod and Babel, Ephialtes and Briareus, Antaeus (Lucan, Scipio and Hannibal, Hercules), the Garisenda tower, and Lucifer with Judas.

### 4. Priority list
- **Low**: Smooth `per kiuj` in `31.txt` l. 132 (and optionally ll. 4–5) and harmonize `Efialto` / `Fialto` between `31.txt` and `31.md`.

### Status (2026-12-24)

Applied to the commentary:
- «Efialto» as in the translation, for «Fialto» (§§6–7 and the closing section)

Still open:
- ll. 4–5 and 132 (minor; `verse/` is not changed)

## Canto 32

### References
- `texts/en/038-canto-32.md` (Carlyle)
- `texts/en-oelsner/033-canto-32.md` (Oelsner / Temple Classics)

### Targets
- `verse/eo/it/inferno/32.txt`
- `commentary/eo/inferno/32.md`

See also the `## Canto 32` section of the English memo (`commentary/en/inferno/MEMO.md`) for shared textual variants and cross-language notes.

### 1. Issues in `verse/eo/it/inferno/32.txt`
- **l. 90 — grammatical person of *se fossi vivo***: Renders *se fossi vivo* as 1st person (`se mi estus viva`, "if I were alive") rather than 2nd person (`se vi estus viva`, "if you were alive"). Although Italian *fossi* is morphologically ambiguous and both readings exist in scholarship, Dante's immediate reply *"Vivo son io"* ("I am alive", l. 91) strongly favors 2nd person (as in Carlyle, Oelsner, `en/`, and `el/`).
- **l. 69 — missing accusative `-n`**: `mi atendas Carlin` (`Carlin-on` / `Karlinon`, minor).
- **Name inconsistency with `32.md`**: `Tanaiso` (`32.txt` l. 27) vs. `Dono` (`32.md` §2).

### 2. Issues in `commentary/eo/inferno/32.md`
- **§6 — unnecessary accusative after preposition**: `kontraŭ la portanton` should be `kontraŭ la portanto`.
- **§7 — missing accusative `-n`**: `kaptas Bocca` and `turmentas Bocca` omit `-n` (`Bocca-n`, minor).
- Section line ranges (`1-12` through `133-139`) are contiguous and all quoted lines fall within their section ranges.

### 3. Points consistent with the references
- Accurately covers Amphion / Thebes, Cocytus, Caina, the Alberti brothers, Camiscion and Carlino de' Pazzi (1302), Antenora, Montaperti (1260) and Bocca degli Abati, Buoso da Duera, Soldanieri, Ganelon, Tebaldello (1280), Ugolino and Ruggieri, and Tydeus and Menalippus. Note that l. 70 renders *visi cagnazzi* as `malhelbluajn vizaĝojn` ("dark-blue faces"), a well-established scholarly alternative to "doglike."

### 4. Priority list
- **Medium**: Reconsider 1st-person `se mi estus viva` in `32.txt` l. 90 in favor of 2nd-person `se vi estus viva`; fix `kontraŭ la portanton` -> `kontraŭ la portanto` in `32.md` §6.
- **Low**: Normalize accusative endings on proper names (`32.txt` l. 69, `32.md` §7).

### Status (2026-12-24)

Applied to the commentary:
- «kontraŭ la portanto» (§6) and the accusatives «Bocca-n» (§7)
- «Tanaiso», as in the translation, beside «Dono» (§2)

Still open:
- l. 90 «se mi estus viva» and l. 69 (`verse/` is not changed)

## Canto 33

### References
- `texts/en/039-canto-33.md` (Carlyle)
- `texts/en-oelsner/034-canto-33.md` (Oelsner / Temple Classics)

### Targets
- `verse/eo/it/inferno/33.txt`
- `commentary/eo/inferno/33.md`

See also the `## Canto 33` section of the English memo (`commentary/en/inferno/MEMO.md`) for shared textual variants and cross-language notes.

### 1. Issues in `verse/eo/it/inferno/33.txt`
- **l. 89 — missing accusative `-n`**: `Uguiccione kaj Brigata` has no `-n`, whereas `la aliajn du` (l. 90) does (minor; names left unadapted). `Senkulpaj` (l. 88) is a predicate of the object and rightly has no `-n`.
- **l. 146 — slightly loose syntax**: Renders *e d'un suo prossimano* ("and [in the body] of one of his kinsmen") as `kaj unu lia parenco` (making the kinsman a second subject rather than the owner of the second body; meaning is almost the same, minor).

### 2. Issues in `commentary/eo/inferno/33.md`
- **§10 (`lines 142-157`) — quote outside section range**: Quotes ll. 115–117 (`<!-- quote it 115-117 verse=eo/it -->`), which fall in §8 (`lines 106-120`), to cross-reference Dante's earlier promise when discussing his refusal in ll. 149–150.
- **§7 — missing accusative `-n`**: `surprizas Dante` should be `surprizas Danton` / `Dante-n`.
- Section line ranges (`1-15` through `142-157`) are contiguous.

### 3. Points consistent with the references
- Accurately covers Ugolino and Archbishop Ruggieri (1288–1289), Monte Pisano, the Muda / Tower of Hunger, the two sons and two grandsons, the ambiguity of l. 75, Pisa, Tolomea (1 Maccabees), Fra Alberigo (1285), Atropos, Branca Doria and Michele Zanche, Dante's refusal, and the invective against Genoa.

### 4. Priority list
- **Medium**: Resolve the out-of-range quote (ll. 115–117) in `33.md` §10 (`lines 142-157`).
- **Low**: Optionally add the accusatives in `33.txt` l. 89; fix `surprizas Dante` in `33.md` §7 and tighten `33.txt` l. 146.

### Status (2026-12-24)

Applied to the commentary:
- the accusative «Danten» (§7)

Not applied:
- the quote of ll. 115–117 in §10 stays: the text already presents it as a reference back to §8

Still open:
- ll. 89 and 146 (minor; `verse/` is not changed)

## Canto 34

### References
- `texts/en/040-canto-34.md` (Carlyle)
- `texts/en-oelsner/035-canto-34.md` (Oelsner / Temple Classics)

### Targets
- `verse/eo/it/inferno/34.txt`
- `commentary/eo/inferno/34.md`

See also the `## Canto 34` section of the English memo (`commentary/en/inferno/MEMO.md`) for shared textual variants and cross-language notes.

### 1. Issues in `verse/eo/it/inferno/34.txt`
- **ll. 113–114 — reversed subject and object (shared across all three languages)**: Renders *opposto a quel che la gran secca / coverchia* as `kontraŭan al tiu, kiun la granda seka tero / kovras` ("opposite to that which the great dry land covers"), reversing the Italian subject (*quel*, the northern celestial hemisphere) and direct object (*la gran secca*, the great dry land); see the English memo.

### 2. Issues in `commentary/eo/inferno/34.md`
- No factual or structural errors found. Section line ranges (`1-3` through `127-139`) are contiguous and all quoted lines fall within their section ranges.

### 3. Points consistent with the references
- Accurately covers Venantius Fortunatus's hymn, Judecca, Dis / Lucifer, three faces, six batlike wings, Judas / Brutus / Cassius, climbing down and turning at the center of gravity, spherical Earth cosmology, the fall of Lucifer and Purgatory, the hidden stream, and *stelle*.

### 4. Priority list
- **Medium**: Correct the reversed subject/object in `34.txt` ll. 113–114.

### Status (2026-12-24)

Applied to the commentary:
- the name «Dante», as in the other cantos

Still open:
- ll. 113–114, the reversed subject and object (`verse/` is not changed; the commentary does not quote or paraphrase these lines)
