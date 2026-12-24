# Review Memo

Review notes on the AI-generated Greek translation (`verse/el/it/inferno/*.txt`) and commentary (`commentary/el/inferno/*.md`), checked against older scholarly editions. The commentary was fixed by them on 2026-12-24: each canto ends with a status of what was applied to it and what is still open. The translation (`verse/`) has not been changed. The findings describe the text before the fixes, with its section ranges.

Note: the reference editions are 100+ years old, so scholarly consensus may have shifted. A difference from them is not necessarily an error.

Base text: the translations are made from the Italian of [dante-corpus](https://github.com/7shi/dante-corpus) (Project Gutenberg ebook 1000), not from the text printed in the references. Where the readings differ (see [glossary/variants.tsv](../../../glossary/variants.tsv)), the translation is judged by the base text. The following also come from the base text and are not listed as errors: a period or comma after `?` / `!` and a closing quotation mark (`?».`, `?”,`), a lowercase letter after `?` or `!` within a sentence, `!;` (Inf. xxxiv. 66), and `—:` (Inf. xxi. 15).

## Canto 1

References:
- Carlyle: [texts/en/007-canto-01.md](../../../texts/en/007-canto-01.md)
- Oelsner (Temple Classics): [texts/en-oelsner/002-canto-01.md](../../../texts/en-oelsner/002-canto-01.md)

Targets:
- [verse/el/it/inferno/01.txt](../../../verse/el/it/inferno/01.txt)
- [commentary/el/inferno/01.md](01.md)

See also the English memo, [commentary/en/inferno/MEMO.md](../../en/inferno/MEMO.md). Many points are shared.

### Translation (`01.txt`)

#### Issues

- **l. 105 «ανάμεσα σε τσόχα και τσόχα»**: this follows the base text, which prints *tra feltro e feltro* in lowercase. Both references print *Feltro e Feltro* with capitals, and Oelsner prefers the geographical reading (Feltre and Montefeltro, i.e. Verona / Can Grande); Carlyle reports the "felt" (humble cloth) reading in a note (Ottimo, Boccaccio). Not an error.
  - The commentary (§7) presents both readings as open. The translation has to choose one; whether to say so (e.g. that the capitals of the older editions point to place names) is optional.
- **l. 101 «και περισσότεροι ακόμη θα γίνουν»**: This is a grammatical agreement error. The subject is ζώα (neuter plural, l. 100), so it should be «περισσότερα».
- **ll. 32–33**: «παρδαλό αιλουροειδές» (l. 32) and «κηλιδωτό τρίχωμα» (l. 33) are redundant: "spotted" is said twice. The Italian has "spotted" only in l. 33 (*pel maculato*).
  - The references translate *lonza* as "Leopard". The generic «αιλουροειδές» (feline) is defensible, since the zoological identity of *lonza* is debated, but it is worth reconsidering.
- **l. 63 «έμοιαζε άφωνος»**: *fioco* means "faint, hoarse, weak" (Carlyle: "hoarse"). «άφωνος» (voiceless, mute) is stronger than the original.
- **l. 126 «δεν θέλει να φτάνει κανείς στην πόλη του με οδηγό εμένα»**: This adopts one specific reading of *per me si vegna*, "that anyone come by my guidance". Carlyle reads "wills not that I come into his city". The rendering is defensible, but it is interpretive.
- **l. 80 «εκείνη η πηγή / που σκορπάς»**: the second-person verb in a relative clause whose antecedent is «πηγή» is slightly awkward. Minor.
- **l. 85 «η αυθεντία μου»** for *autore*: this follows the Convito sense ("authority", cited by Carlyle). It is acceptable, but it loses the literary sense of "author". Minor.

#### Variant readings (no problem; recorded for reference)

- l. 28 «λίγο»: *posato un poco* (Oelsner / Petrocchi).
- ll. 42–43: *alla gaietta pelle* (Oelsner): the hope concerns the beast.
- l. 48 «να τρέμει»: *tremesse* (Carlyle / Petrocchi). Oelsner reads *temesse*.

#### Good points

- l. 117 «θα φωνάζει για τον δεύτερο θάνατο» keeps the ambiguity of the original (bewailing vs. longing for annihilation), and the commentary (§8) explains both readings.
- l. 131 «δεν γνώρισες» correctly renders the past tense *conoscesti* (Oelsner's "knowest not" is inaccurate).
- l. 135 «περιγράφεις» agrees with Carlyle's note.

### Commentary (`01.md`)

#### Line ranges and gaps

- **The simile is split across sections**: the simile of ll. 22–27 is divided between §2 (`lines 13-24`) and §3 (`lines 25-51`). ll. 25–27 (the soul turning back) and ll. 28–30 are not discussed.
- **§5 `lines 64-87`**: ll. 70–72 (*sub Julio*, "though it was late", Augustus, false gods) receive no discussion.
- **§8 `lines 106-120`**: ll. 106–114 receive no discussion:
  - *umile Italia*: "low-lying" or "humble"? (Oelsner)
  - Camilla, Euryalus, Turnus, Nisus: figures from the *Aeneid*.
  - *invidia prima*: the devil's envy (Wisdom ii. 24, cited by Oelsner).
  - Virgil's offer to guide Dante (ll. 112–114).
- **§10**: the "gate of St Peter" (l. 134) is not discussed. The references identify it as the gate of Purgatory; some read it as the gate of Paradise.

#### Content

- **§3 lion: «ο αέρας μοιάζει να υποχωρεί μπροστά του»** ("the air seems to retreat"). The text (l. 48) says the air *trembles* («να τρέμει»), so the commentary paraphrase does not match the translation.
- **§4 *fioco* / long silence**: the commentary links the silence to the poet's death and to weakened reason. It does not mention the long neglect of Virgil's works, which both references give.
- **Points omitted that the references stress** (same as the English version):
  - Jeremiah v. 6 as the source of the three beasts.
  - The political allegory: leopard = Florence, lion = Royal House of France, she-wolf = Papal Curia. The commentary only says generally that greed corrupts "political and ecclesiastical life".
  - Candidates for the Greyhound: no names are given, not even Can Grande della Scala (the references' preferred candidate), Uguccione della Faggiuola or Benedict XI.
- **§3 *lonza* = «λαγνεία»** (lust): the references say "Worldly Pleasure". "Lust" is acceptable as the modern common reading.

#### Consistent with the references

- Spring 1300 / Easter, Dante born 1265 and aged 35
- Half of the biblical 70 years
- The sun as a "planet" in medieval cosmology
- The creation in spring (implied)
- *Aeneid* / Aeneas, son of Anchises
- Purgatory souls "content" in the fire
- Beatrice as the worthier guide
- Virgil's "rebellion" not meaning conscious rejection of Christ

#### Priority

1. The grammar error in l. 101 («περισσότεροι» → «περισσότερα»).
2. The lion's air paraphrase (§3) and the commentary gaps (ll. 25–30, 70–72, 106–114, 134).
3. Additions to consider: Jeremiah v. 6, the political allegory, Can Grande, the neglect of Virgil's works.
4. Optional: a word in the commentary on the printed *Feltro e Feltro* (l. 105).

### Status (2026-12-24)

Applied to the commentary:
- ranges of §§2–3 (13–30, 31–51) and of §§7–8 (100–111, 112–120)
- the lion's air now trembles, as in the translation (§3)
- added: ll. 25–30 (§2), Jeremiah v. 6, the political reading and the spring sky of ll. 37–43 (§3), the neglect of Virgil's works (§4), ll. 70–72 (§5), Can Grande and the other candidates, ll. 106–111 (§7), Virgil's offer (§8), the gate of St Peter (§10)

Not applied:
- the printed *Feltro e Feltro* (optional)

Still open:
- the translation points above, first l. 101 «περισσότεροι» (`verse/` is not changed)

## Canto 2

References:
- Carlyle: [texts/en/008-canto-02.md](../../../texts/en/008-canto-02.md)
- Oelsner: [texts/en-oelsner/003-canto-02.md](../../../texts/en-oelsner/003-canto-02.md)

Targets:
- [verse/el/it/inferno/02.txt](../../../verse/el/it/inferno/02.txt)
- [commentary/el/inferno/02.md](02.md)

See also the `## Canto 2` section of the English memo, [commentary/en/inferno/MEMO.md](../../en/inferno/MEMO.md), for the shared points:
- l. 18 *il chi e il quale* («ποιος ήταν και τι λογής»)
- the variant of l. 81
- l. 60 *mondo*
- l. 55 *stella*

### Translation (`02.txt`)

#### Issues

- **l. 139 «μία είναι η θέληση κι των δυο μας»**: «κι» is used only before a vowel, so this should be «και των δυο μας». The same typo is quoted in the commentary's epilogue.
- **l. 61 «ο φίλος μου, κι όχι της καλής μου τύχης»**: the Italian is *l'amico mio, e non della ventura*, "my friend, and not (the friend) of fortune" (Carlyle: "he who is dear to me, though … driven about by fortune"). Adding «μου» to «καλής τύχης» changes the sense to "not of *my* good fortune". «κι όχι της τύχης» would be closer.
- **l. 96 «κάμπτει … την αυστηρή κρίση»**: *frange* means "breaks" (Carlyle: "breaks the sharp judgment"). «κάμπτει» ("bends") softens the image, and the commentary (§8) quotes it as «κάμπτει».
- **l. 57 «με τούτα τα λόγια»** for *in sua favella* ("in her own speech / language"): the possessive sense is lost. Minor.
- **l. 35 «τρέλα»** for *folle*: «τρέλα» means "madness". In Dante *folle* means rash or presumptuous (cf. Ulysses' *folle volo*, Inf. xxvi; Carlyle: "foolish"). Something like «αποκοτιά» or «ανοησία» may fit better. Minor.

#### Good points

- l. 108 «που ούτε η θάλασσα δεν τον ξεπερνά» gives a clear reading of *ove il mar non ha vanto*, in line with Oelsner (life as stormy as the sea).
- l. 102 «καθισμένη πλάι στην αρχαία Ραχήλ» correctly refers to Beatrice, the speaker.

### Commentary (`02.md`)

#### Line ranges and gaps

- **§4 `lines 25-33`**: ll. 25–27 (Aeneas's victory and the papal mantle) are not discussed. They still concern Aeneas, so §3 could run to l. 27. Note that §3 already discusses the relation of Empire and Church well.
- **§7 `lines 73-93`**: ll. 76–78 (Beatrice, through whom alone mankind exceeds everything within the Moon's heaven) are not discussed. Both references annotate them; Oelsner: Divine Wisdom raises mankind above all on earth.
- **§8 `lines 94-105`**: Rachel (l. 102) is not mentioned. Both references identify her as the Contemplative Life.
- **§9 `lines 106-126`**: the "death on the river where the sea has no boast" (ll. 107–108) is not discussed. Carlyle: the rivers of Hell do not reach the sea. Oelsner: *la morte* = the dark wood, *la fiumana* = the three beasts.

#### Content

- **§8 Lucia**: the commentary rightly links her to eyesight (as Oelsner does). It could add that this explains *il tuo fedele*, since Dante suffered from his eyes (Oelsner: Vita Nuova § 40; Conv. iii. 9).
- **§8 «κάμπτει την αυστηρή κρίση»**: if l. 96 is changed to "breaks", change the quotation too.
- **Epilogue «κι των δυο μας»**: fix it together with l. 139.

#### Consistent with the references

- Evening of the first day, Easter 1300
- Aeneas, father of Silvius, *Aeneid* vi
- *sensibilmente* = in the body
- The Empyrean
- Rome and the Empire for the seat of Peter, without subjecting the Empire to the Papacy (Oelsner: they supplement each other)
- Paul as the "chosen vessel" (2 Cor. and the medieval visions)
- Limbo
- Beatrice Portinari (d. 1290)
- Mary, Lucia and Beatrice
- The flower simile
- The three titles (l. 140)

#### Priority

1. The typo «κι των» (l. 139 and the epilogue).
2. l. 61 «της καλής μου τύχης», and l. 96 «κάμπτει» (with §8).
3. The shared translation points in the English memo (l. 18, l. 81).
4. The commentary gaps: ll. 25–27, 76–78, 102 (Rachel), 107–108.

### Status (2026-12-24)

Applied to the commentary:
- ranges of §§3–4 (10–27, 28–33)
- added: ll. 25–27 (§3), ll. 76–78 (§7), Rachel and the reason for *il tuo fedele* (§8), ll. 107–108 (§9)
- the typo «κι των» in the closing section, against l. 139 of the translation

Still open:
- l. 139 «κι των δυο μας» and the other translation points above (`verse/` is not changed); «κάμπτει» in §8 follows l. 96 and changes with it

## Canto 3

References:
- Carlyle: [texts/en/009-canto-03.md](../../../texts/en/009-canto-03.md)
- Oelsner: [texts/en-oelsner/004-canto-03.md](../../../texts/en-oelsner/004-canto-03.md)

Targets:
- [verse/el/it/inferno/03.txt](../../../verse/el/it/inferno/03.txt)
- [commentary/el/inferno/03.md](03.md)

See also the `## Canto 3` section of the English memo, [commentary/en/inferno/MEMO.md](../../en/inferno/MEMO.md), for the shared variant readings (l. 30 *turbo*, l. 31 *error*, l. 59 *vidi e conobbi*) and shared commentary points.

### Translation (`03.txt`)

#### Issues

- **l. 27–28 punctuation error (high priority)**: l. 27 ends with a period (`...χτύποι χεριών.`), while l. 28 starts with lowercase `έκαναν μια ταραχή...`. Lines 25–27 are the subject of `έκαναν`, so the period should be a comma (or removed).
- **l. 37 «δειλό χορό» / l. 62 «συντροφιά των δειλών»** for *cattivo coro* / *setta d'i cattivi*: narrows *cattivo* ("wretched, base") to "cowardly" (same as `en/`). Minor.
- **l. 134 «κι άστραψε ένα κατακόκκινο φως»**: uses «κι» ("and", matching Carlyle's *E balenò*), whereas Oelsner and Petrocchi read *che balenò* ("which flashed"). Minor.

#### Good points

- l. 12 «το νόημά τους με βαραίνει» captures the painful/grievous sense of *duro* (Carlyle's note).
- l. 14 «κάθε φόβο» for *sospetto* agrees with the commentary (§2).
- l. 54 «δεν καταδεχόταν καμιά στάση» matches Carlyle's "scorn all pause".
- l. 111 «όποια αργοπορεί» correctly agrees in gender with ψυχές.

### Commentary (`03.md`)

#### Line ranges and gaps

- **§6 `lines 61-66` quotes ll. 52–53 (mismatch)**: §6's first quote is `<!-- quote it 52-53 verse=el/it -->` (the banner), which lies *outside* §6's own line range (in §5's `lines 40-60`).
- **§3 `lines 19-27` / §4 `lines 28-39`**: the split cuts a single sentence in half—ll. 25–27 are the subject of `έκαναν` in l. 28 (tumult / whirlwind). §3 should run to l. 30.
- **§5 `lines 40-60`**: ll. 40–51 (why deep Hell does not receive them, no hope of death, *non ragioniam di lor*) are not discussed at all.
- **§7 `lines 67-93`**: ll. 67–69 (blood, tears, worms) belong to §6, and ll. 70–81 (approaching Acheron, Dante's silence) are not discussed.
- **§10 `lines 127-136`**: ll. 127–129 (Virgil explaining Charon's complaint) belong to §9, not §10, and are not discussed.
- **§1 `lines 1-9`**: ll. 7–8 ("eternal things" — Oelsner: first matter, angels, heavens) are not discussed (shared with `en/`).

#### Consistent with the references

- Trinity (Power, Wisdom, Love)
- *il ben dello intelletto* = God as truth
- Neutral angels not in the Bible
- Celestine V (1294, Boniface VIII), plus Pontius Pilate as another candidate
- *contrappasso* and the banner
- Acheron, Charon and the autumn leaves from *Aen.* vi
- Fear turning into desire under divine justice

#### Priority

1. Fix the punctuation typo at the end of l. 27 (`χεριών.` → `χεριών,`).
2. Fix the line-range/quote mismatches: §6 quoting ll. 52–53 outside its range, §3/§4 splitting the sentence at l. 27/28, ll. 67–69 in §7, and ll. 127–129 in §10.
3. Additions to consider: ll. 7–8 ("eternal things"), ll. 40–51 (especially *non ragioniam di lor* and l. 42), ll. 67–69 (blood, tears, worms).

### Status (2026-12-24)

Applied to the commentary:
- ranges of §§3–4, 6–7 and 9–10 (19–30, 31–39, 61–69, 70–93, 97–129, 130–136)
- §6 now says that the banner of ll. 52–53 was seen a little earlier (the quote refers back to §5)
- added: ll. 7–8 (§1), ll. 28–30 (§3), ll. 40–51 (§5), ll. 67–69 (§6), ll. 70–81 (§7), ll. 127–129 (§9)

Still open:
- l. 27 «χεριών.» and the other translation points above (`verse/` is not changed)

## Canto 4

References:
- Carlyle: [texts/en/010-canto-04.md](../../../texts/en/010-canto-04.md)
- Oelsner: [texts/en-oelsner/005-canto-04.md](../../../texts/en-oelsner/005-canto-04.md)

Targets:
- [verse/el/it/inferno/04.txt](../../../verse/el/it/inferno/04.txt)
- [commentary/el/inferno/04.md](04.md)

See also the `## Canto 4` section of the English memo, [commentary/en/inferno/MEMO.md](../../en/inferno/MEMO.md), for the shared variant readings (l. 36 *porta*, l. 68 *di qua dal sonno*, l. 95 *di quel signor*, l. 141 *Lino*).

### Translation (`04.txt`)

#### Issues

- **l. 118 «Εκεί, καθώς στεκόμουν όρθιος» ("There, as I stood upright") for *Colà diritto* (high priority)**: misreads *diritto* ("straight ahead / directly opposite", Carlyle: "There direct") as "standing upright".
- **Punctuation errors (periods before lowercase continuation)**:
  - l. 3–4: `με τη βία.` / `και το ξεκούραστο...`
  - l. 36–37: `την οποία πιστεύεις.` / `κι αν έζησαν...`
  - l. 109–110: `στερεό έδαφος.` / `από επτά πύλες...`
  These periods should be `·` (ano teleia) or `,`.

### Commentary (`04.md`)

#### Line ranges and gaps

- **§1 `lines 1-3` / §2 `lines 4-21` (mismatch)**: §1 discusses the dark, deep, misty abyss (ll. 10–12), which falls in §2's range, while §2 only discusses Virgil's pallor (ll. 13–21). The boundary should be `1-12` and `13-21`.
- **§7**: omits Eloquence as the traditional reading of the stream (both references).
- **§10**: treats the "trembling air" (l. 150) as the shift to Circle 2's terror; Carlyle notes it is the air of outer Limbo trembling with sighs (l. 27).

#### Good points

- §8 clearly specifies that Electra is the mother of Dardanus, not Agamemnon's daughter.

#### Consistent with the references

- Harrowing of Hell, Limbo's desire without hope, Homer and the four poets, seven liberal arts / virtues, Saladin, Aristotle, Avicenna, Averroes.

#### Priority

1. Fix l. 118 («καθώς στεκόμουν όρθιος» → "straight ahead / directly opposite").
2. Fix the three punctuation typos (ll. 3, 36, 109).
3. Adjust the §1/§2 line-range boundary (`1-12` / `13-21`).

### Status (2026-12-24)

Applied to the commentary:
- ranges of §§1–2 (1–12, 13–21), with a sentence on ll. 4–9
- added: the stream as eloquence (§7), the trembling air of l. 150 as that of Limbo in l. 27 (§10)

Still open:
- l. 118 «καθώς στεκόμουν όρθιος» and the stops of ll. 3, 36 and 109 (`verse/` is not changed)

## Canto 5

References:
- Carlyle: [texts/en/011-canto-05.md](../../../texts/en/011-canto-05.md)
- Oelsner: [texts/en-oelsner/006-canto-05.md](../../../texts/en-oelsner/006-canto-05.md)

Targets:
- [verse/el/it/inferno/05.txt](../../../verse/el/it/inferno/05.txt)
- [commentary/el/inferno/05.md](05.md)

See also the `## Canto 5` section of the English memo, [commentary/en/inferno/MEMO.md](../../en/inferno/MEMO.md), for the shared variant readings (ll. 64–67 *vedi*, l. 83 *alzate*, l. 96 *ci tace*) and l. 104 *piacer*.

### Translation (`05.txt`)

#### Issues

No major errors found. The Greek is clean and accurate.

- l. 67 «Δες τον Πάρη» switches from indicative «Βλέπεις» (ll. 64–65) to imperative «Δες» (Italian has *vedi* three times). Acceptable stylistically. Minor.

### Commentary (`05.md`)

#### Line ranges and gaps

All line ranges (`1-12` through `139-142`) are clean and contiguous.

- §3 skips *la ruina* (l. 34); §4/§5 skips the cranes simile (ll. 46–49). Minor.

#### Consistent with the references

- Minos, *contrappasso*, Semiramis (*libito/licito*), Ravenna and Guido da Polenta, Gianciotto Malatesta, Caina, Boethius and Virgil, Lancelot and Galeotto.

#### Priority

No urgent issues.

### Status (2026-12-24)

Nothing in the commentary needed a fix.

Not applied:
- *la ruina* of l. 34 and the cranes of ll. 46–49 (minor)

Still open:
- l. 67 «Δες» (minor; `verse/` is not changed)

## Canto 6

References:
- Carlyle: [texts/en/012-canto-06.md](../../../texts/en/012-canto-06.md)
- Oelsner: [texts/en-oelsner/007-canto-06.md](../../../texts/en-oelsner/007-canto-06.md)

Targets:
- [verse/el/it/inferno/06.txt](../../../verse/el/it/inferno/06.txt)
- [commentary/el/inferno/06.md](06.md)

See also the `## Canto 6` section of the English memo, [commentary/en/inferno/MEMO.md](../../en/inferno/MEMO.md), for the shared variant readings (l. 18 *scuoia*, l. 88 *quando tu sarai*, l. 115 *Pluto*).

### Translation (`06.txt`)

#### Issues

- **l. 68 «μέσα σε τρία χρόνια» ("within three years")** for *infra tre soli*: flattens the metaphor "three suns", and causes a mismatch with the commentary (§6), which explicitly quotes «τρεις ήλιοι» ("three suns").

### Commentary (`06.md`)

#### Line ranges and gaps

All line ranges (`1-3` through `100-115`) are clean and contiguous.

- **§6 «Οι «τρεις ήλιοι» σημαίνουν τρία χρόνια»**: quotes «τρεις ήλιοι», which does not appear in `verse/el/it/inferno/06.txt` l. 68 («τρία χρόνια»). Either keep «τρεις ήλιους» in the translation or adjust the commentary wording.
- §4 (`19-27`) skips ll. 19–21 (howling like dogs, turning sides); §5 (`28-60`) skips ll. 34–36 (empty shades); §9 does not explicitly name Christ for *la nimica podesta* (l. 96). Minor.

#### Consistent with the references

- Cerberus and *Aeneid* vi (Sibyl's cake replaced by earth), Ciacco, White/Black Guelfs (Cerchi), Boniface VIII and Charles of Valois, Farinata/Tegghiaio/Rusticucci/Mosca/Arrigo, Aristotelian-scholastic perfection after resurrection, Pluto.

#### Priority

1. Reconcile l. 68 («τρία χρόνια») with commentary §6 («τρεις ήλιοι»).

### Status (2026-12-24)

Applied to the commentary:
- §6 explains *tre soli* from the Italian and no longer quotes «τρεις ήλιοι», which the translation does not have

Not applied:
- ll. 19–21, 34–36 and 96 (minor)

Still open:
- l. 68 «τρία χρόνια» loses the metaphor (`verse/` is not changed)

## Canto 7

References:
- Carlyle: [texts/en/013-canto-07.md](../../../texts/en/013-canto-07.md)
- Oelsner: [texts/en-oelsner/008-canto-07.md](../../../texts/en-oelsner/008-canto-07.md)

Targets:
- [verse/el/it/inferno/07.txt](../../../verse/el/it/inferno/07.txt)
- [commentary/el/inferno/07.md](07.md)

See also the `## Canto 7` section of the English memo, [commentary/en/inferno/MEMO.md](../../en/inferno/MEMO.md), for the shared variant readings (l. 6 *non ci torrà*, l. 12 *strupo*, l. 106 *In la palude va*).

### Translation (`07.txt`)

#### Issues

- **Punctuation errors (periods before lowercase continuation)**:
  - l. 2–3: `με τη βραχνή φωνή του.` / `κι εκείνος ο ευγενικός σοφός...`
  - l. 93–94: `ψόγο και κακή φήμη.` / `μα εκείνη είναι μακάρια...`
  These periods should be `·` (ano teleia) or `,`.
- **l. 40 «τυφλοί … στον νου»** ("blind in mind") for *guerci de la mente* ("squint-eyed in mind"): slightly stronger than the original. Minor.

### Commentary (`07.md`)

#### Line ranges and gaps

All line ranges (`1-3` through `115-130`) are clean and contiguous.

- Minor omissions (shared with `en/`): ll. 98–99 (stars sinking = past midnight) and l. 87 (*gli altri Dei* = angelic Intelligences).

#### Consistent with the references

- *Pape Satàn*, Plutus/Pluto, Archangel Michael (*Rev.* xii), Aristotelian moderation, clerical avarice, closed fist vs. shorn hair, Fortune (Boethius, heavenly movers), Styx, wrathful vs. *acedia*.

#### Priority

1. Fix the two punctuation typos (ll. 2, 93).

### Status (2026-12-24)

Nothing in the commentary needed a fix.

Not applied:
- ll. 98–99, the sinking stars, and l. 87 *gli altri dèi* (minor)

Still open:
- the stops of ll. 2 and 93, and l. 40 (`verse/` is not changed)

## Canto 8

References:
- Carlyle: [texts/en/014-canto-08.md](../../../texts/en/014-canto-08.md)
- Oelsner: [texts/en-oelsner/009-canto-08.md](../../../texts/en-oelsner/009-canto-08.md)

Targets:
- [verse/el/it/inferno/08.txt](../../../verse/el/it/inferno/08.txt)
- [commentary/el/inferno/08.md](08.md)

### Translation (`08.txt`)

#### Issues

No major errors found.

- **l. 91 «από τον τρελό δρόμο»** for *per la folle strada*: same *folle* = "rash/presumptuous" nuance as Canto 2 l. 35. Minor.

#### Good points

- l. 70 borrows *meschite* as «μεσκίτες», and commentary §6 helpfully glosses it as «δηλαδή τζαμιά».
- l. 96 «δεν θα γυρνούσα ποτέ πίσω» and l. 127 «τη νεκρική επιγραφή» are clear and accurate.

### Commentary (`08.md`)

#### Line ranges and gaps

- **§7 `lines 79-87` / §8 `lines 88-105` (minor overlap)**: §7 discusses the demons' proposal to separate Virgil and Dante (ll. 89–93), which falls in §8's range.

#### Consistent with the references

- Tower signals, Phlegyas (Apollo and Coronis), living body in the boat, Filippo Argenti (Adimari), Luke 11:27, Dis and *meschite*, fallen angels, Harrowing of Hell and the unbarred gate, coming messenger.

#### Priority

No urgent issues.

### Status (2026-12-24)

Applied to the commentary:
- ranges of §§7–8 (79–93, 94–105)

Still open:
- l. 91 (minor; `verse/` is not changed)

## Canto 9

References:
- Carlyle: [texts/en/015-canto-09.md](../../../texts/en/015-canto-09.md)
- Oelsner: [texts/en-oelsner/010-canto-09.md](../../../texts/en-oelsner/010-canto-09.md)

Targets:
- [verse/el/it/inferno/09.txt](../../../verse/el/it/inferno/09.txt)
- [commentary/el/inferno/09.md](09.md)

See also the `## Canto 9` section of the English memo, [commentary/en/inferno/MEMO.md](../../en/inferno/MEMO.md), for the shared variant readings (l. 54 *mal non vengiammo*, l. 80 *al passo*).

### Translation (`09.txt`)

#### Issues

- **l. 3 «το νέο χρώμα του το έκανε πιο γρήγορα να υποχωρήσει μέσα μου» (high priority mistranslation)**: «μέσα **μου**» ("within **me**") reverses the meaning. Dante's paleness made Virgil's new color retreat within **him** (Virgil), so it must be «μέσα **του**».
- **l. 29–30 capitalization typo**: l. 29 ends with ano teleia (`τα πάντα·`), l. 30 starts with capital `Ξέρω`. Minor.

### Commentary (`09.md`)

#### Line ranges and gaps

- **§3 `lines 31-42` / §4 `lines 43-57` (minor overlap)**: §3 already names the three Furies and their self-mutilation (ll. 43–51), which fall in §4's range ("Medusa"). `31-51` / `52-57` would align better.

#### Consistent with the references

- Erichtho (*Pharsalia*), Megaera/Alecto/Tisiphone, Proserpina, Medusa, Theseus and Pirithous, address to the reader, heavenly messenger, Hercules and Cerberus, Arles and Pola (Quarnero), heresiarchs.

#### Priority

1. Fix l. 3 («μέσα μου» → «μέσα του»).
2. Fix capitalization in l. 30 (`Ξέρω` → `ξέρω`).

### Status (2026-12-24)

Applied to the commentary:
- ranges of §§3–4 (31–51, 52–57)

Still open:
- l. 3 «μέσα μου» and l. 30 «Ξέρω» (`verse/` is not changed)

## Canto 10

References:
- Carlyle: [texts/en/016-canto-10.md](../../../texts/en/016-canto-10.md)
- Oelsner: [texts/en-oelsner/011-canto-10.md](../../../texts/en-oelsner/011-canto-10.md)

Targets:
- [verse/el/it/inferno/10.txt](../../../verse/el/it/inferno/10.txt)
- [commentary/el/inferno/10.md](10.md)

See also the `## Canto 10` section of the English memo, [commentary/en/inferno/MEMO.md](../../en/inferno/MEMO.md), for l. 1 *secreto calle*.

### Translation (`10.txt`)

#### Issues

No major errors found.

- **l. 63 «ίσως προς εκείνη που ο δικός σας Γκουίντο είχε περιφρονήσει»**: adopts the Beatrice reading directly in the translation (both references refer *cui* to Virgil). Commentary §5 explicitly notes this choice and mentions the Virgil reading as well, so translation and commentary are consistent.
- **ll. 127–128 «όσα ακουσμένα / έχεις»**: slightly stiff periphrasis mirroring the Italian enjambment. Minor.

### Commentary (`10.md`)

#### Line ranges and gaps

All line ranges (`1-3` through `109-136`) are clean and contiguous.

- **§10 (`lines 109-136`) gap**: does not mention **Emperor Frederick II** or **Cardinal Ottaviano degli Ubaldini** (ll. 119–120), which both references annotate at length.
- **Cross-canto name inconsistency**: Cantos 8–9 use «Δίτης» / «της Δίτης», whereas Canto 10 switches to «του Ντίτε». Minor.

#### Consistent with the references

- Epicurus and denial of immortality, Jehoshaphat, Farinata (1248, 1260, Montaperti, Empoli), Cavalcante and Guido (d. 1300), Proserpina = Moon / 50 months / 1304, foresight vs. ignorance of the present, Beatrice and Cacciaguida (*Par.* xvii).

#### Priority

1. Add discussion of Frederick II and the Cardinal (ll. 119–120) in §10.
2. Unify «Δίτης» vs. «Ντίτε» across Cantos 8–10.

### Status (2026-12-24)

Applied to the commentary:
- added: Frederick II and the Cardinal (§10)
- «του Δίτη», as in the translation, for «του Ντίτε» here and «της Δίτης» in Canto 9

Still open:
- ll. 127–128 (minor; `verse/` is not changed); l. 63 is an interpretation that §5 explains

## Canto 11

References:
- Carlyle: [texts/en/017-canto-11.md](../../../texts/en/017-canto-11.md)
- Oelsner: [texts/en-oelsner/012-canto-11.md](../../../texts/en-oelsner/012-canto-11.md)

Targets:
- [verse/el/it/inferno/11.txt](../../../verse/el/it/inferno/11.txt)
- [commentary/el/inferno/11.md](11.md)

See also the `## Canto 11` section of the English memo, [commentary/en/inferno/MEMO.md](../../en/inferno/MEMO.md), for l. 90 *vendetta* and the *Coro* note.

### Translation (`11.txt`)

#### Issues

- **ll. 82–83 case mismatch**: `τις τρεις διαθέσεις ... : / η ακράτεια, η κακία και η παράφρονη / θηριωδία;` — «τις τρεις διαθέσεις» is accusative, so the appositive list should also be accusative (`την ακράτεια, την κακία και την παράφρονη θηριωδία`).

### Commentary (`11.md`)

#### Line ranges and gaps

- **§7 `lines 52-63` / §8 `lines 64-84` (minor overlap)**: §7 discusses Lucifer/Dis at the center of the universe (ll. 64–66, in §8's range).
- **§10 «Κόρος»**: mentions «Κόρος» while l. 114 translates it as «τη βορειοδυτική μεριά». Minor.

#### Consistent with the references

- Pope Anastasius II (496–498) and Photinus (including possible confusion with Emperor Anastasius I), Cicero, three rings of violence, Sodom and Cahors, simple fraud vs. treachery, Aristotle's *Ethics* and *Physics*, Genesis, usury, Pisces and Wain.

#### Priority

1. Fix the accusative case agreement in ll. 82–83.

### Status (2026-12-24)

Applied to the commentary:
- ranges of §§7–8 (52–66, 67–84)
- *Coro* given as the Italian word (§10)

Still open:
- the cases of ll. 82–83 (`verse/` is not changed)

## Canto 12

References:
- Carlyle: [texts/en/018-canto-12.md](../../../texts/en/018-canto-12.md)
- Oelsner: [texts/en-oelsner/013-canto-12.md](../../../texts/en-oelsner/013-canto-12.md)

Targets:
- [verse/el/it/inferno/12.txt](../../../verse/el/it/inferno/12.txt)
- [commentary/el/inferno/12.md](12.md)

See also the `## Canto 12` section of the English memo, [commentary/en/inferno/MEMO.md](../../en/inferno/MEMO.md), for l. 49 and l. 125 *cocea*.

### Translation (`12.txt`)

#### Issues

No major errors found.

- **l. 110 «Ατζολίνο» vs. commentary §8 «Ετσελίνο Γ΄ ντα Ρομάνο»**: minor name form difference.
- **l. 39 «από τον Άδη»** for *a Dite*: renders *Dite* as «Άδη» instead of «Δίτη» (used in Cantos 8, 9, 11). Minor.

### Commentary (`12.md`)

#### Line ranges and gaps

- **§3 `lines 16-21` / §4 `lines 22-45` (minor overlap)**: §3 mentions the Minotaur's rage allowing them to pass (ll. 22–27, in §4's range). `16-27` / `28-45` would align better.

#### Consistent with the references

- Slavini di Marco, Minotaur/Pasiphaë/Ariadne, Christ's earthquake and Empedocles, Phlegethon, Nessus/Chiron/Pholus, Alexander/Dionysius/Ezzelino/Obizzo, Guy de Montfort and Henry of Almain, Attila/Pyrrhus/Sextus/two Riniers.

#### Priority

No urgent issues.

### Status (2026-12-24)

Applied to the commentary:
- ranges of §§3–4 (16–27, 28–45)
- §8 gives the form «Ατζολίνο» of the translation beside «Ετσελίνο»

Still open:
- l. 39 «από τον Άδη» for *a Dite* (`verse/` is not changed)

## Canto 13

References:
- Carlyle: [texts/en/019-canto-13.md](../../../texts/en/019-canto-13.md)
- Oelsner: [texts/en-oelsner/014-canto-13.md](../../../texts/en-oelsner/014-canto-13.md)

Targets:
- [verse/el/it/inferno/13.txt](../../../verse/el/it/inferno/13.txt)
- [commentary/el/inferno/13.md](13.md)

See also the `## Canto 13` section of the English memo, [commentary/en/inferno/MEMO.md](../../en/inferno/MEMO.md), for l. 21 *torrien fede* and l. 108 *molesta*.

### Translation (`13.txt`)

#### Issues

- **Punctuation errors (five stray periods before lowercase continuation)**:
  - l. 25–26: `ότι εγώ νόμιζα.` / `πως τόσες φωνές...`
  - l. 37–38: `έχουμε γίνει θάμνοι.` / `κι αλήθεια...`
  - l. 60–61: `τόσο απαλά.` / `που απέκλεισα...`
  - l. 66–67: `ελάττωμα των αυλών.` / `φλόγισε εναντίον μου...`
  - l. 145–146: `στη δυστυχία.` / `κι αν δεν ήταν...`
  These periods should be `,` or `·`.
- **l. 95 grammar**: `από το σώμα που η ίδια ξερίζωσε τον εαυτό της` lacks «από το οποίο» or «απ’ όπου» ("from which").
- **ll. 139–140 «που φτασμένες / είστε»**: stiff calque of Italian *che giunte siete*. Minor.

### Commentary (`13.md`)

#### Line ranges and gaps

- **Minor boundary overlaps**:
  - §1 (`1-6`) discusses Cecina and Corneto (ll. 7–9, in §2).
  - §3 (`13-39`) discusses Polydorus in *Aen.* iii (ll. 46–48, in §4).
  - §7 (`85-105`) discusses hanging bodies on the trees (ll. 106–108, in §8).

#### Good points

- §10 accurately notes the medieval confusion between Attila and Totila (matching Oelsner).

#### Consistent with the references

- Maremma, Harpies and Polydorus (*Aen.* iii), Pier della Vigna (1249), Envy, resurrection without reunion, Lano (Toppo, 1288) and Iacopo da Sant'Andrea, anonymous Florentine suicide, Mars vs. John the Baptist.

#### Priority

1. Fix the five punctuation typos (ll. 25, 37, 60, 66, 145) and the relative clause in l. 95.

### Status (2026-12-24)

Applied to the commentary:
- ranges of §§1–4 (1–9, 10–12, 13–48, 49–60) and §§7–8 (85–108, 109–129)

Still open:
- the stops of ll. 25, 37, 60, 66 and 145, and ll. 95 and 139–140 (`verse/` is not changed)

## Canto 14

References:
- Carlyle: [texts/en/020-canto-14.md](../../../texts/en/020-canto-14.md)
- Oelsner: [texts/en-oelsner/015-canto-14.md](../../../texts/en-oelsner/015-canto-14.md)

Targets:
- [verse/el/it/inferno/14.txt](../../../verse/el/it/inferno/14.txt)
- [commentary/el/inferno/14.md](14.md)

See also the `## Canto 14` section of the English memo, [commentary/en/inferno/MEMO.md](../../en/inferno/MEMO.md), for l. 48 *marturi*.

### Translation (`14.txt`)

#### Issues

No errors found.

### Commentary (`14.md`)

#### Line ranges and gaps

- **§4 `lines 31-39` / §5 `lines 40-66` (minor overlap)**: §4 discusses the ceaseless dance of hands (ll. 40–42, in §5's range).

#### Consistent with the references

- Cato (*Pharsalia*), three postures, Alexander in India, Capaneus (*Thebaid*), Bulicame, Crete/Saturn/Rhea/Ida, Old Man of Crete (*Daniel* ii, Damietta to Rome), infernal rivers, Lethe in Purgatory.

#### Priority

No urgent issues.

### Status (2026-12-24)

Applied to the commentary:
- ranges of §§4–5 (31–42, 43–66)

## Canto 15

References:
- Carlyle: [texts/en/021-canto-15.md](../../../texts/en/021-canto-15.md)
- Oelsner: [texts/en-oelsner/016-canto-15.md](../../../texts/en-oelsner/016-canto-15.md)

Targets:
- [verse/el/it/inferno/15.txt](../../../verse/el/it/inferno/15.txt)
- [commentary/el/inferno/15.md](15.md)

See also the `## Canto 15` section of the English memo, [commentary/en/inferno/MEMO.md](../../en/inferno/MEMO.md), for l. 4 *Guizzante* and l. 29 *chinando la mano*.

### Translation (`15.txt`)

#### Issues

- **Punctuation errors (two stray periods before lowercase continuation)**:
  - l. 57–58: `επίγεια ζωή.` / `κι αν δεν είχα πεθάνει...`
  - l. 85–86: `γίνεται αθάνατος.` / `και πόση ευγνωμοσύνη...`
  These periods should be `·` or `,`.
- **l. 113 «Μπακιλιόνε» vs. commentary §9 «Βακκιλιόνε»**: minor transliteration inconsistency.

### Commentary (`15.md`)

#### Line ranges and gaps

- **Minor boundary overlaps**:
  - §1 (`1-3`) discusses the Flemish and Paduan dikes (ll. 4–12, in §2).
  - §9 (`97-108`) discusses Priscian, Francesco d'Accorso, and Andrea de' Mozzi (ll. 109–114, in §10).

#### Good points

- §9 accurately identifies Bishop Andrea de' Mozzi (transferred from Florence to Vicenza), which `en/` and `eo/` omit.

#### Consistent with the references

- Brunetto Latini (d. 1294, *Tresor*), Fiesole vs. Rome, White/Black Guelfs, Priscian, Francesco d'Accorso, Andrea de' Mozzi, Verona green-cloth race.

#### Priority

1. Fix the two punctuation typos (ll. 57, 85).

### Status (2026-12-24)

Applied to the commentary:
- ranges of §§1–2 (1–12, 13–30) and §§9–10 (97–114, 115–124)
- «Μπακιλιόνε» as in the translation (§9)

Still open:
- the stops of ll. 57 and 85 (`verse/` is not changed)

## Canto 16

References:
- Carlyle: [texts/en/022-canto-16.md](../../../texts/en/022-canto-16.md)
- Oelsner: [texts/en-oelsner/017-canto-16.md](../../../texts/en-oelsner/017-canto-16.md)

Targets:
- [verse/el/it/inferno/16.txt](../../../verse/el/it/inferno/16.txt)
- [commentary/el/inferno/16.md](16.md)

See also the `## Canto 16` section of the English memo, [commentary/en/inferno/MEMO.md](../../en/inferno/MEMO.md), for shared variant readings (l. 30 *tinto*, l. 81 *se sì parli*).

### Translation (`16.txt`)

#### Issues

- **l. 102 «εκεί που θα έπρεπε να το δέχονται χίλιες κοίτες»**: «κοίτες» ("beds") is added to make the sense clear. The line *ove dovea per mille esser recetto* is disputed. Both references take *recetto* as a noun, "where for a thousand there should be refuge" (the abbey, or a planned village); the other reading takes it of the water, which falls in one leap where it should be received in a thousand (falls). The translation follows the latter. Not an error, but the choice is worth confirming. Shared with `en/` and `eo/`.

### Commentary (`16.md`)

#### Line ranges and gaps

All line ranges (`1-9` through `121-136`) are clean and contiguous.

#### Consistent with the references

- Sodomites as violent against nature, wrestlers simile, Guido Guerra (Guidi, Gualdrada), Tegghiaio Aldobrandi (Montaperti 1260), Iacopo Rusticucci, Guiglielmo Borsiere, Florence's *gente nuova* and *sùbiti guadagni*, Acquacheta/San Benedetto, cord and leopard (rightly noting disputed symbolism), *comedìa*, Geryon rising like a diver.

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
- [verse/el/it/inferno/17.txt](../../../verse/el/it/inferno/17.txt)
- [commentary/el/inferno/17.md](17.md)

See also the `## Canto 17` section of the English memo, [commentary/en/inferno/MEMO.md](../../en/inferno/MEMO.md), for shared variant readings (l. 14 *lo dosso*, l. 62 *come sangue rossa*, l. 89 *vergogna*, l. 95 *forse*, l. 121 *stoscio*).

### Translation (`17.txt`)

#### Issues

- **l. 61 capitalization typo**: `ύστερα, καθώς το άρμα του βλέμματός μου προχωρούσε παραπέρα,` starts with lowercase `ύστερα` after the period at the end of l. 60.
- **l. 3 «αυτή»**: feminine pronoun (calquing Italian *colei*/*fiera*), whereas l. 5 onward uses neuter «το θηρίο»/«του» and masculine «ο Γηρυόνης». Minor.

### Commentary (`17.md`)

#### Line ranges and gaps

All line ranges (`1-3` through `127-136`) are clean and contiguous.

#### Consistent with the references

- Classical vs. Dantean Geryon, Tartars/Turks and Arachne, usury as violence against art (Canto 11), Gianfigliazzi, Ubriachi, Reginaldo degli Scrovegni (Enrico and Giotto's chapel), Vitaliano (noting uncertain identification), Giovanni di Buiamonte dei Becchi, Phaethon and Milky Way, Icarus, falconry simile (*logoro*).

#### Priority

1. Capitalize `Ύστερα` in l. 61.

### Status (2026-12-24)

Nothing in the commentary needed a fix.

Still open:
- l. 61 «ύστερα» and l. 3 «αυτή» (`verse/` is not changed)

## Canto 18

References:
- Carlyle: [texts/en/024-canto-18.md](../../../texts/en/024-canto-18.md)
- Oelsner: [texts/en-oelsner/019-canto-18.md](../../../texts/en-oelsner/019-canto-18.md)

Targets:
- [verse/el/it/inferno/18.txt](../../../verse/el/it/inferno/18.txt)
- [commentary/el/inferno/18.md](18.md)

See also the `## Canto 18` section of the English memo, [commentary/en/inferno/MEMO.md](../../en/inferno/MEMO.md), for shared variant readings (l. 55 *Ghisolabella*, l. 66 *da conio*, l. 104 *scuffa*).

### Translation (`18.txt`)

#### Issues

- **Excessive, syntactically disruptive line-final commas (high priority)**: over twenty lines end with spurious commas that break tight grammatical constituents—such as subject–verb (ll. 16 `πέτρινες ράχες, / ξεκινούσαν`, 20 `ο ποιητής, / τράβηξε`, 89 `γυναίκες, / είχαν θανατώσει`, 100 `μονοπάτι, / διασταυρώνεται`), adjective–noun (l. 109 `κατάλληλο, / σημείο`), noun–genitive (ll. 19 `τη ράχη, / του Γηρυόνη`, 110 `στη ράχη, / του τόξου`, 129 `το πρόσωπο, / εκείνης`), and verb–object/complement (ll. 31, 37, 38, 40, 60, 64, 68, 73, 86, 103, 118, 133).
- **Name inconsistency**: l. 50 «Βενέντικο Κατσιανέμικο» vs. commentary §4–§5 «Βενέδικο Κατσανέμικο».

### Commentary (`18.md`)

#### Line ranges and gaps

- **§4 `lines 37-57` quotes ll. 65–66 (mismatch)**: §4's second quote (`<!-- quote it 65-66 verse=el/it -->`) falls outside §4's line range (in §6's `lines 64-87`).

#### Consistent with the references

- Malebolge geography, 1300 Jubilee on Ponte Sant'Angelo, panders and seducers, Venedico Caccianemico, Ghisolabella and Obizzo II d'Este, Bologna (*sipa*, Savena and Reno), Jason (Golden Fleece, Lemnos/Hypsipyle/Thoas, Medea), flatterers in excrement, Alessio Interminei of Lucca, Thais (Terence's *Eunuchus* / Gnatho and Cicero's *De Amicitia*).

#### Priority

1. Remove the spurious line-final commas throughout `18.txt`.
2. Unify «Βενέντικο Κατσιανέμικο» / «Βενέδικο Κατσανέμικο» and fix §4's line-range boundary for ll. 65–66.

### Status (2026-12-24)

Applied to the commentary:
- «Βενέντικο Κατσιανέμικο» as in the translation (§§4–5)
- §4 now says that the blow of ll. 65–66 comes a little later (the quote refers forward to §6)

Still open:
- the line-final commas (`verse/` is not changed)

## Canto 19

References:
- Carlyle: [texts/en/025-canto-19.md](../../../texts/en/025-canto-19.md)
- Oelsner: [texts/en-oelsner/020-canto-19.md](../../../texts/en-oelsner/020-canto-19.md)

Targets:
- [verse/el/it/inferno/19.txt](../../../verse/el/it/inferno/19.txt)
- [commentary/el/inferno/19.md](19.md)

See also the `## Canto 19` section of the English memo, [commentary/en/inferno/MEMO.md](../../en/inferno/MEMO.md), for shared variant readings (l. 94 *tolsero*, ll. 130–131 *soave per*) and the shared omission of Charles I of Anjou (l. 99).

### Translation (`19.txt`)

#### Issues

- **Punctuation errors (two stray periods before lowercase continuation)**:
  - l. 25–26: `τυλιγμένα στις φλόγες.` / `γι’ αυτό τόσο δυνατά...`
  - l. 108–109: `με τους βασιλιάδες.` / `εκείνη που γεννήθηκε...`
  These periods should be `·` or `,`.
- **ll. 14–19 gender mismatch**: l. 14 introduces feminine «τρύπες», but ll. 16–19 refer back to them with neuter pronouns/adjectives («στενότερα», «πλατύτερα», «εκείνα», «φτιαγμένα», «Ένα από αυτά»). Minor.

### Commentary (`19.md`)

#### Line ranges and gaps

All line ranges (`1-6` through `118-133`) are clean and contiguous.

- Minor omission (shared with `en/` and `eo/`): does not gloss "against Charles" (l. 99).

#### Consistent with the references

- Simon Magus (*Acts* 8), Baptistery of San Giovanni and Dante's rescue incident, *propagginare*, Boniface VIII (d. 1303), Nicholas III (Orsini, d. 1280), Clement V (1305–1314, Avignon, Philip IV), Jason in 2 Maccabees, Peter's keys and Matthias, Revelation 17, Donation of Constantine (noting Lorenzo Valla).

#### Priority

1. Fix the two punctuation typos (ll. 25, 108) and consider aligning gender in ll. 14–19.

### Status (2026-12-24)

Applied to the commentary:
- ranges of §§7–8 (85–105, 106–114)
- added: ll. 94–99, with Charles of Anjou (§7)

Still open:
- the stops of ll. 25 and 108, and the genders of ll. 14–19 (`verse/` is not changed)

## Canto 20

References:
- Carlyle: [texts/en/026-canto-20.md](../../../texts/en/026-canto-20.md)
- Oelsner: [texts/en-oelsner/021-canto-20.md](../../../texts/en-oelsner/021-canto-20.md)

Targets:
- [verse/el/it/inferno/20.txt](../../../verse/el/it/inferno/20.txt)
- [commentary/el/inferno/20.md](20.md)

See also the `## Canto 20` section of the English memo, [commentary/en/inferno/MEMO.md](../../en/inferno/MEMO.md), for shared variant readings (l. 30 *compassion*, l. 65 *e Pennino*, l. 78 *Governolo*) and the *Purgatorio* XXII Manto note.

### Translation (`20.txt`)

#### Issues

- **l. 55 capitalization typo**: `εφήβαιο, / Ήταν η Μαντώ,` — capital `Ήταν` immediately after a comma.
- **l. 54 «εφήβαιο»** for *ogni pilosa pelle*: explicitly narrows "all her hairy skin" to "pubic area" (reflecting a modern commentary gloss, though narrower than *ogni*). Minor.

### Commentary (`20.md`)

#### Line ranges and gaps

All line ranges (`1-15` through `124-130`) are clean and contiguous.

#### Consistent with the references

- Litany processions, *pietà* pun, Amphiaraus (*Thebaid*), Tiresias (*Metam.*), Aruns (Lucan's *Pharsalia*, Luni/Carrara), Manto and Mantua's geography (Benaco/Garda, Mincio, Po) and revision of *Aeneid* x, Casalodi and Pinamonte (1272), Eurypylus and *Aeneid* ii discrepancy, Michael Scot, Guido Bonatti, Asdente of Parma, anonymous witches, Cain and the thorns (moon setting).

#### Priority

1. Fix the capitalization typo in l. 55 (`Ήταν` → `ήταν`).

### Status (2026-12-24)

Nothing in the commentary needed a fix.

Still open:
- l. 55 «Ήταν» and l. 54 (`verse/` is not changed)

## Canto 21

References:
- Carlyle: [texts/en/027-canto-21.md](../../../texts/en/027-canto-21.md)
- Oelsner: [texts/en-oelsner/022-canto-21.md](../../../texts/en-oelsner/022-canto-21.md)

Targets:
- [verse/el/it/inferno/21.txt](../../../verse/el/it/inferno/21.txt)
- [commentary/el/inferno/21.md](21.md)

See also the `## Canto 21` section of the English memo, [commentary/en/inferno/MEMO.md](../../en/inferno/MEMO.md), for shared variant readings (l. 40, l. 46 *convolto*, l. 135 *lessi*, l. 139 *del cul*).

### Translation (`21.txt`)

#### Issues

No major errors found.

- **l. 5 «των Κακών Τάφρων»**: translates *Malebolge* here (Cantos 18–20 used «Μαλεμπόλτζε», Canto 24 uses «Κακόλακκοι»). Minor cross-canto inconsistency.

### Commentary (`21.md`)

#### Line ranges and gaps

All line ranges (`1-6` through `115-139`) are clean and contiguous.

#### Consistent with the references

- Venetian Arsenal, barrators and Dante's 1302 charges, Santa Zita (Lucca), Bonturo Dati, *Volto Santo* and Serchio, Caprona (1289), Malacoda's lie and 1,266-year Crucifixion earthquake dating (1300 / Holy Saturday), the ten Malebranche, Barbariccia's trumpet.

#### Priority

No urgent issues.

### Status (2026-12-24)

Nothing in the commentary needed a fix.

Still open:
- l. 5 «των Κακών Τάφρων» (minor; `verse/` is not changed)

## Canto 22

References:
- Carlyle: [texts/en/028-canto-22.md](../../../texts/en/028-canto-22.md)
- Oelsner: [texts/en-oelsner/023-canto-22.md](../../../texts/en-oelsner/023-canto-22.md)

Targets:
- [verse/el/it/inferno/22.txt](../../../verse/el/it/inferno/22.txt)
- [commentary/el/inferno/22.md](22.md)

See also the `## Canto 22` section of the English memo, [commentary/en/inferno/MEMO.md](../../en/inferno/MEMO.md), for shared variant readings (l. 123 *proposto*, l. 124 *di colpa*).

### Translation (`22.txt`)

#### Issues

- **ll. 28–29 punctuation typo**: `έτσι στέκονταν παντού οι αμαρτωλοί. / μα μόλις πλησίαζε ο Μπαρμπαρίτσια,` — stray period before lowercase `μα` (should be `·` or `,`).
- **Name inconsistencies between translation and commentary**:
  - l. 34 «Γκραφιακάνε» vs. commentary §3 «Γκραφιακάν».
  - l. 89 «Λογκοδόρο» vs. commentary §6 «Λογκουντόρο».
  - l. 121 «Ναβαρρέζος» vs. commentary §4–§9 «Ναβαρραίος».
  - Cross-canto: «Μπαρμπαρίτσια» here vs. «Μπαρμπαρίτσα» in Canto 21.

### Commentary (`22.md`)

#### Line ranges and gaps

All line ranges (`1-15` through `133-151`) are clean and contiguous.

#### Consistent with the references

- Campaldino (1289) and Aretines, Barbariccia's signal, dolphins and frogs, Ciampolo (noting name is traditional), King Theobald II of Navarre (1253–1270), Friar Gomita of Gallura (Nino Visconti), Michel Zanche of Logudoro, Cagnazzo/Alichino/Calcabrina, duck and falcon.

#### Priority

1. Fix the stray period in l. 28 and unify the name spellings.

### Status (2026-12-24)

Applied to the commentary:
- «Γκραφιακάνε», «Λογκοδόρο» and «Ναβαρρέζος» as in the translation

Still open:
- the stop of l. 28; «Μπαρμπαρίτσια» here against «Μπαρμπαρίτσα» in Canto 21 (`verse/` is not changed)

## Canto 23

References:
- Carlyle: [texts/en/029-canto-23.md](../../../texts/en/029-canto-23.md)
- Oelsner: [texts/en-oelsner/024-canto-23.md](../../../texts/en-oelsner/024-canto-23.md)

Targets:
- [verse/el/it/inferno/23.txt](../../../verse/el/it/inferno/23.txt)
- [commentary/el/inferno/23.md](23.md)

See also the `## Canto 23` section of the English memo, [commentary/en/inferno/MEMO.md](../../en/inferno/MEMO.md), for shared variant readings (l. 63 *Clugnì*, l. 109 *mali*).

### Translation (`23.txt`)

#### Issues

- **l. 42 «τόσο, που φορά μονάχα ένα πουκάμισο» (high priority mistranslation)**: reverses the sense of *non s'arresta ... tanto che solo una camicia vesta* ("does not pause *even long enough* to put on a single shift", i.e. flees without even putting on a shift), rendering it as "so much that she wears only a shirt". (Similar slip in `eo/`.)
- **l. 141 «εκεί πέρα»**: the base text reads *di qua* ("here, on this side"); both references read *di là* ("yonder"). The translation follows the references, not its base text (same as `en/`).
- **Punctuation errors (two stray periods before lowercase continuation)**:
  - ll. 6–7: `για τον βάτραχο και το ποντίκι.` / `γιατί δεν ταιριάζουν...`
  - ll. 42–43: `μονάχα ένα πουκάμισο.` / `κι από την κορυφή...`

### Commentary (`23.md`)

#### Line ranges and gaps

All line ranges (`1-6` through `139-148`) are clean and contiguous.

#### Consistent with the references

- Friars Minor, Aesop's frog and mouse fable, maternal rescue, gilded lead cloaks (Frederick II legend), Catalano dei Malavolti and Loderingo degli Andalò (1266, Gardingo / Uberti), Caiaphas and Annas, broken bridge from Christ's earthquake, Malacoda's lie (*John* viii. 44).

#### Priority

1. Fix the mistranslation of *non s'arresta ... tanto che solo una camicia vesta* in l. 42.
2. Fix the two stray periods (ll. 6, 42).
3. Decide l. 141: «εδώ» or similar, following the base text.

### Status (2026-12-24)

Nothing in the commentary needed a fix.

Still open:
- l. 42 «τόσο, που φορά …» (the commentary, §3, has the right sense), l. 141 «εκεί πέρα» and the stops of ll. 6 and 42 (`verse/` is not changed)

## Canto 24

References:
- Carlyle: [texts/en/030-canto-24.md](../../../texts/en/030-canto-24.md)
- Oelsner: [texts/en-oelsner/025-canto-24.md](../../../texts/en-oelsner/025-canto-24.md)

Targets:
- [verse/el/it/inferno/24.txt](../../../verse/el/it/inferno/24.txt)
- [commentary/el/inferno/24.md](24.md)

See also the `## Canto 24` section of the English memo, [commentary/en/inferno/MEMO.md](../../en/inferno/MEMO.md), for shared variant readings (l. 70 *occhi vivi*, l. 104 *polver*, l. 119 *potenza di Dio*).

### Translation (`24.txt`)

#### Issues

No major errors found.

- **l. 37 «οι Κακόλακκοι»**: translates *Malebolge* differently again (vs. «Μαλεμπόλτζε» in Cantos 18–20, «Κακές Τάφροι» in Canto 21). Minor cross-canto inconsistency.

### Commentary (`24.md`)

#### Line ranges and gaps

All line ranges (`1-15` through `142-151`) are clean and contiguous.

#### Consistent with the references

- Aquarius / hoar-frost simile, Malebolge geometry, Virgil's exhortation on fame, Lucan's Libyan serpents, heliotrope stone, phoenix (*Metam.*), seizure/epilepsy simile, Vanni Fucci (sacristy theft 1292–93), White/Black Guelfs (1301–1302), Moroello Malaspina and *Campo Picen* / Serravalle.

#### Priority

No urgent issues.

### Status (2026-12-24)

Nothing in the commentary needed a fix.

Still open:
- l. 37 «οι Κακόλακκοι» (minor; `verse/` is not changed)

## Canto 25

References:
- Carlyle: [texts/en/031-canto-25.md](../../../texts/en/031-canto-25.md)
- Oelsner: [texts/en-oelsner/026-canto-25.md](../../../texts/en-oelsner/026-canto-25.md)

Targets:
- [verse/el/it/inferno/25.txt](../../../verse/el/it/inferno/25.txt)
- [commentary/el/inferno/25.md](25.md)

See also the `## Canto 25` section of the English memo, [commentary/en/inferno/MEMO.md](../../en/inferno/MEMO.md), for l. 144 *la penna*.

### Translation (`25.txt`)

#### Issues

- **Punctuation errors**:
  - ll. 6–7: stray period before lowercase continuation (`«Δεν θέλω να μιλήσεις άλλο». / κι ένα άλλο στα μπράτσα του,`).
  - ll. 43–44: lowercase `γι’ αυτό` after `«Πού να έμεινε ο Τσιάνφα;»`. Minor.

### Commentary (`25.md`)

#### Line ranges and gaps

All line ranges (`1-3` through `136-151`) are clean and contiguous.

#### Consistent with the references

- Vanni Fucci's *fiche*, Pistoia and Catiline legend, Capaneus, Cacus (*Aen.* viii, reshaped as centaur), Cianfa Donati and Agnello Brunelleschi, Lucan (Sabellus/Nasidius) and Ovid (Cadmus/Arethusa), Buoso (Abati vs. Donati), Puccio Sciancato, Francesco de' Cavalcanti and Gaville.

#### Priority

1. Fix the stray period in l. 6.

### Status (2026-12-24)

Nothing in the commentary needed a fix.

Still open:
- the stops of ll. 6 and 43 (`verse/` is not changed)

## Canto 26

References:
- Carlyle: [texts/en/032-canto-26.md](../../../texts/en/032-canto-26.md)
- Oelsner: [texts/en-oelsner/027-canto-26.md](../../../texts/en-oelsner/027-canto-26.md)

Targets:
- [verse/el/it/inferno/26.txt](../../../verse/el/it/inferno/26.txt)
- [commentary/el/inferno/26.md](26.md)

See also the `## Canto 26` section of the English memo, [commentary/en/inferno/MEMO.md](../../en/inferno/MEMO.md), for shared variant readings (l. 115 *nostri sensi*, ll. 127–128 *vedea la notte*).

### Translation (`26.txt`)

#### Issues

- **ll. 112–120 mismatched quotation marks**: opens Ulysses' inner speech with `“Αδελφοί μου”` (double quotes inside `«...»`), but closes it at l. 120 with a guillemet `γνώση».` instead of `”`, prematurely closing the outer quotation.

### Commentary (`26.md`)

#### Line ranges and gaps

All line ranges (`1-3` through `127-142`) are clean and contiguous (minor: §3 quotes ll. 41–42 before ll. 34–36).

#### Consistent with the references

- Invective against Florence, Elisha and Elijah, Ulysses and Diomedes (Trojan Horse, Deidamia/Achilles, Palladium), Virgil mediating for Greeks (noting Dante did not read Homer in Greek), Circe/Gaeta, Pillars of Hercules, *orazion picciola*, Mount Purgatory and shipwreck.

#### Priority

1. Fix the mismatched closing quote in l. 120 (`γνώση».` → `γνώση”».` or `γνώση”`).

### Status (2026-12-24)

Nothing in the commentary needed a fix.

Still open:
- the closing quote of l. 120 (`verse/` is not changed)

## Canto 27

References:
- Carlyle: [texts/en/033-canto-27.md](../../../texts/en/033-canto-27.md)
- Oelsner: [texts/en-oelsner/028-canto-27.md](../../../texts/en-oelsner/028-canto-27.md)

Targets:
- [verse/el/it/inferno/27.txt](../../../verse/el/it/inferno/27.txt)
- [commentary/el/inferno/27.md](27.md)

### Translation (`27.txt`)

#### Issues

- **Mismatched/nested quotation marks**:
  - ll. 100–105, 108–111, 122–123, 127 use guillemets `«...»` for inner speeches inside Guido's `«...»` speech (prematurely closing the outer quote).
  - ll. 114–120 opens the cherub's speech with `“` (`“Μην τον πάρεις`) and closes with `»` (`δεν το επιτρέπει».`).
- **ll. 36–37 capitalization typo**: `εκεί κάτω, / Η Ρομάνια σου` — capital `Η` after a comma (same in `en/` and `eo/`).

### Commentary (`27.md`)

#### Line ranges and gaps

All line ranges (`1-9` through `124-136`) are clean and contiguous.

#### Consistent with the references

- Sicilian bull (Phalaris and Perillus), Romagna in 1300 (Malatesta/Verrucchio/Montagna, etc.), Guido da Montefeltro (Franciscan 1296, d. 1298), Boniface VIII and Colonna / Palestrina (1298, noting Guido's secret counsel is not independently verified), Celestine V, St. Francis vs. black cherub's logic, Minos (8 turns).

#### Priority

1. Fix the mismatched quotation marks (ll. 100–127) and capitalization in l. 37.

### Status (2026-12-24)

Nothing in the commentary needed a fix.

Still open:
- the quotation marks of ll. 100–127 and l. 37 «Η» (`verse/` is not changed)

## Canto 28

### References
- `texts/en/034-canto-28.md` (Carlyle)
- `texts/en-oelsner/029-canto-28.md` (Oelsner / Temple Classics)

### Targets
- `verse/el/it/inferno/28.txt`
- `commentary/el/inferno/28.md`

See also the `## Canto 28` section of the English memo (`commentary/en/inferno/MEMO.md`) for shared textual variants and cross-language notes.

### 1. Issues in `verse/el/it/inferno/28.txt`
- **ll. 136–137 — capitalization**: Capital `Ούτε` after ano teleia (`·`) at the end of l. 136 (minor).

### 2. Issues in `commentary/el/inferno/28.md`
- No factual or structural errors found. Section line ranges (`1-6` through `127-142`) are contiguous and all quoted lines fall within their section ranges.

### 3. Points consistent with the references
- Accurately covers Livy / Cannae, Robert Guiscard, Ceprano / Benevento (1266), Tagliacozzo / Alardo (1268), Muhammad and Ali (with appropriate historical nuance), Fra Dolcino, Pier da Medicina, Guido del Cassero and Angiolello / Malatestino, Curio, Mosca dei Lamberti / Buondelmonte, and Bertran de Born / Henry the Young King / Ahithophel / *contrapasso*.

### 4. Priority list
- **Low**: Normalize capitalization in `28.txt` l. 137 (`Ούτε`).

### Status (2026-12-24)

Nothing in the commentary needed a fix.

Still open:
- l. 137 «Ούτε» (minor; `verse/` is not changed)

## Canto 29

### References
- `texts/en/035-canto-29.md` (Carlyle)
- `texts/en-oelsner/030-canto-29.md` (Oelsner / Temple Classics)

### Targets
- `verse/el/it/inferno/29.txt`
- `commentary/el/inferno/29.md`

See also the `## Canto 29` section of the English memo (`commentary/en/inferno/MEMO.md`) for shared textual variants and cross-language notes.

### 1. Issues in `verse/el/it/inferno/29.txt`
- **l. 99 — idiom**: Renders *di rimbalzo* ("indirectly / by rebound / overheard") as `από στόμα σε στόμα` ("from mouth to mouth"), which slightly shifts the image (minor).

### 2. Issues in `commentary/el/inferno/29.md`
- **§5 (`lines 52-57`) — quote outside section range**: Quotes ll. 67–69 (`<!-- quote it 67-69 verse=el/it -->`), which fall in §7 (`lines 67-84`).
- Section line ranges (`1-12` through `121-139`) are contiguous.

### 3. Points consistent with the references
- Accurately covers Geri del Bello, Valdichiana / Maremma / Sardinia, the plague of Aegina, Griffolino d'Arezzo and Albero of Siena, the Sienese *brigata spendereccia*, and Capocchio.

### 4. Priority list
- **Medium**: Resolve the out-of-range quote (ll. 67–69) in `29.md` §5 (`lines 52-57`).
- **Low**: Optionally refine `από στόμα σε στόμα` (l. 99) in `29.txt`.

### Status (2026-12-24)

Applied to the commentary:
- §5 now says that the bodies of ll. 67–69 come a little later (the quote refers forward to §7)

Still open:
- l. 99 (minor; `verse/` is not changed)

## Canto 30

### References
- `texts/en/036-canto-30.md` (Carlyle)
- `texts/en-oelsner/031-canto-30.md` (Oelsner / Temple Classics)

### Targets
- `verse/el/it/inferno/30.txt`
- `commentary/el/inferno/30.md`

See also the `## Canto 30` section of the English memo (`commentary/en/inferno/MEMO.md`) for shared textual variants and cross-language notes.

### 1. Issues in `verse/el/it/inferno/30.txt`
- No errors found; clean and accurate rendering throughout.

### 2. Issues in `commentary/el/inferno/30.md`
- **§5 (`lines 70-75`) — quote outside section range**: Quotes ll. 88–90 (`<!-- quote it 88-90 verse=el/it -->`), which fall in §7 (`lines 85-99`).
- Section line ranges (`1-21` through `130-148`) are contiguous.

### 3. Points consistent with the references
- Accurately covers Athamas / Ino / Learchus, Hecuba / Polyxena / Polydorus, Gianni Schicchi and Buoso Donati, Myrrha, Master Adam of Brescia (Romena, Counts Guidi, Fonte Branda debate), Potiphar's wife and Sinon, the mirror of Narcissus, and Virgil's rebuke.

### 4. Priority list
- **Medium**: Resolve the out-of-range quote (ll. 88–90) in `30.md` §5 (`lines 70-75`).

### Status (2026-12-24)

Applied to the commentary:
- §5 now says that ll. 88–90 come a little later (the quote refers forward to §7)

## Canto 31

### References
- `texts/en/037-canto-31.md` (Carlyle)
- `texts/en-oelsner/032-canto-31.md` (Oelsner / Temple Classics)

### Targets
- `verse/el/it/inferno/31.txt`
- `commentary/el/inferno/31.md`

See also the `## Canto 31` section of the English memo (`commentary/en/inferno/MEMO.md`) for shared textual variants and cross-language notes.

### 1. Issues in `verse/el/it/inferno/31.txt`
- **ll. 3–4 — punctuation/capitalization**: Lowercase `έτσι` after a full stop (`.`) at the end of l. 3 (`γιατρικό. / έτσι ακούω`, likely intended as ano teleia `·` or capital `Έτσι`).
- **ll. 13–14 — punctuation/capitalization**: Lowercase `που` after a full stop (`.`) at the end of l. 13 (`αδύναμη. / που, καθώς`, likely intended as a comma `,` or ano teleia `·`).

### 2. Issues in `commentary/el/inferno/31.md`
- No factual or structural errors found. Section line ranges (`1-3` through `136-145`) are contiguous and all quoted lines fall within their section ranges.

### 3. Points consistent with the references
- Accurately covers Achilles' spear / Telephus, Roland at Roncevaux, Monteriggioni, elephants and whales / *argomento della mente*, Nimrod and Babel, Ephialtes and Briareus, Antaeus (Lucan, Hercules), the Garisenda tower, and Lucifer with Judas.

### 4. Priority list
- **Low**: Fix the full stops before lowercase continuations in `31.txt` ll. 3–4 and 13–14.

### Status (2026-12-24)

Nothing in the commentary needed a fix.

Still open:
- the stops of ll. 3 and 13 (`verse/` is not changed)

## Canto 32

### References
- `texts/en/038-canto-32.md` (Carlyle)
- `texts/en-oelsner/033-canto-32.md` (Oelsner / Temple Classics)

### Targets
- `verse/el/it/inferno/32.txt`
- `commentary/el/inferno/32.md`

See also the `## Canto 32` section of the English memo (`commentary/en/inferno/MEMO.md`) for shared textual variants and cross-language notes.

### 1. Issues in `verse/el/it/inferno/32.txt`
- **ll. 33–34 — capitalization**: Capital `Μελανιασμένες` after a comma at the end of l. 33 (`σταχολογά, / Μελανιασμένες`).
- **ll. 60–61, 129–130 — punctuation/capitalization**: Lowercase `ούτε` (l. 61) and `δεν` (l. 130) after full stops (`.`) at the ends of ll. 60 and 129 (likely intended as ano teleia `·` or capitalized).
- **ll. 115–118 — inconsistent nested quotation marks**: Uses nested guillemets (`«Είδα», ... «εκείνον...»`) in ll. 115–116 but curly double quotes (`“Ποιος άλλος ήταν εκεί;”`) in l. 118 inside the same speech.
- **Name inconsistencies with `32.md`**: `Αντηνορίδα` (`32.txt` l. 88) vs. `Αντηνόρα` (`32.md` intro, §7); `Μπόκα` (`32.txt` l. 106) vs. `Μπόκκα` (`32.md` §§7–9); `Μπιζέντσο` (`32.txt` l. 56) vs. `Μπισέντσο` (`32.md` §5); `Τάναϊς` (`32.txt` l. 27) vs. `Ντον` (`32.md` §3).

### 2. Issues in `commentary/el/inferno/32.md`
- No factual or structural errors found. Section line ranges (`1-3` through `124-139`) are contiguous and all quoted lines fall within their section ranges.

### 3. Points consistent with the references
- Accurately covers Amphion / Thebes, Cocytus, Caina, the Alberti brothers, Camiscion and Carlino de' Pazzi (1302), Antenora, Montaperti (1260) and Bocca degli Abati, Buoso da Duera, Soldanieri, Ganelon, Tebaldello, Ugolino and Ruggieri, and Tydeus and Menalippus.

### 4. Priority list
- **Low**: Fix punctuation/capitalization in `32.txt` ll. 34, 60–61, 129–130, unify nested quote marks in ll. 115–118, and optionally harmonize proper-name spellings between `32.txt` and `32.md`.

### Status (2026-12-24)

Applied to the commentary:
- names as in the translation: «Μπόκα», «Μπιζέντσο», and «Τάναϊς» beside «Ντον»

Still open:
- l. 88 «Αντηνορίδα» for *Antenora*, where the commentary keeps the usual «Αντηνόρα»; the capital of l. 34, the stops of ll. 60 and 129, the quotation marks of ll. 115–118 (`verse/` is not changed)

## Canto 33

### References
- `texts/en/039-canto-33.md` (Carlyle)
- `texts/en-oelsner/034-canto-33.md` (Oelsner / Temple Classics)

### Targets
- `verse/el/it/inferno/33.txt`
- `commentary/el/inferno/33.md`

See also the `## Canto 33` section of the English memo (`commentary/en/inferno/MEMO.md`) for shared textual variants and cross-language notes.

### 1. Issues in `verse/el/it/inferno/33.txt`
- **ll. 49–50 — punctuation/capitalization**: Lowercase `εκείνα` after a full stop (`.`) at the end of l. 49 (`μέσα μου. / εκείνα έκλαιγαν`, likely intended as ano teleia `·` or capital `Εκείνα`).
- **ll. 51, 61–63, 69 — inconsistent nested quotation marks**: Uses curly double quotes in l. 51 (`“Κοιτάς έτσι, πατέρα! Τι έχεις;”`) but nested guillemets in ll. 61–63 (`«Πατέρα, ... αφαίρεσέ τες»`) and l. 69 (`«Πατέρα μου, γιατί δεν με βοηθάς;»`) within Ugolino's same speech.

### 2. Issues in `commentary/el/inferno/33.md`
- No factual or structural errors found. Section line ranges (`1-3` through `127-157`) are contiguous and all quoted lines fall within their section ranges.

### 3. Points consistent with the references
- Accurately covers Ugolino and Archbishop Ruggieri (1288–1289), Monte Pisano, Gualandi / Sismondi / Lanfranchi, the Muda / Tower of Hunger, the two sons and two grandsons, the ambiguity of l. 75, Pisa as "new Thebes," Tolomea (1 Maccabees), Fra Alberigo (1285), Atropos, Branca Doria and Michele Zanche, Dante's refusal, and the invective against Genoa.

### 4. Priority list
- **Low**: Fix the full stop before lowercase `εκείνα` in `33.txt` ll. 49–50 and unify nested quotation marks in ll. 51, 61–63, 69.

### Status (2026-12-24)

Nothing in the commentary needed a fix.

Still open:
- the stop of l. 49 and the quotation marks of ll. 51, 61–63 and 69 (`verse/` is not changed)

## Canto 34

### References
- `texts/en/040-canto-34.md` (Carlyle)
- `texts/en-oelsner/035-canto-34.md` (Oelsner / Temple Classics)

### Targets
- `verse/el/it/inferno/34.txt`
- `commentary/el/inferno/34.md`

See also the `## Canto 34` section of the English memo (`commentary/en/inferno/MEMO.md`) for shared textual variants and cross-language notes.

### 1. Issues in `verse/el/it/inferno/34.txt`
- **ll. 113–114 — reversed subject and object (shared across all three languages)**: Renders *opposto a quel che la gran secca / coverchia* as `το αντίθετο από εκείνο που η μεγάλη στεριά / σκεπάζει` ("opposite to that which the great dry land covers"), reversing the Italian subject (*quel*, the northern celestial hemisphere) and direct object (*la gran secca*, the great dry land); see the English memo.

### 2. Issues in `commentary/el/inferno/34.md`
- No factual or structural errors found. Section line ranges (`1-3` through `127-139`) are contiguous and all quoted lines fall within their section ranges.

### 3. Points consistent with the references
- Accurately covers Venantius Fortunatus's hymn, Judecca, Dis / Lucifer, three faces, six batlike wings, Judas / Brutus / Cassius, climbing down and turning at the center of gravity, spherical Earth cosmology, the fall of Lucifer and Purgatory, the hidden stream, and *stelle*. Note that `34.txt` l. 96 renders *a mezza terza* explicitly as `εφτάμισι το πρωί` (7:30 AM), matching Oelsner's calculation.

### 4. Priority list
- **Medium**: Correct the reversed subject/object in `34.txt` ll. 113–114.

### Status (2026-12-24)

Nothing in the commentary needed a fix.

Still open:
- ll. 113–114, the reversed subject and object (`verse/` is not changed; the commentary does not quote or paraphrase these lines)
