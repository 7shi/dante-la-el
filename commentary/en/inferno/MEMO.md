# Review Memo

Review notes on the AI-generated translation (`verse/en/it/inferno/*.txt`) and commentary (`commentary/en/inferno/*.md`), checked against older scholarly editions. The commentary was fixed by them on 2026-12-24: each canto ends with a status of what was applied to it and what is still open. The translation (`verse/`) has not been changed. The findings describe the text before the fixes, with its section ranges.

Note: the reference editions are 100+ years old, so scholarly consensus may have shifted. A difference from them is not necessarily an error.

Base text: the translations are made from the Italian of [dante-corpus](https://github.com/7shi/dante-corpus) (Project Gutenberg ebook 1000), not from the text printed in the references. Where the readings differ (see [glossary/variants.tsv](../../../glossary/variants.tsv)), the translation is judged by the base text. The following also come from the base text and are not listed as errors: a period or comma after `?` / `!` and a closing quotation mark (`?».`, `?”,`), a lowercase letter after `?` or `!` within a sentence, `!;` (Inf. xxxiv. 66), and `—:` (Inf. xxi. 15).

## Canto 1

References:
- Carlyle: [texts/en/007-canto-01.md](../../../texts/en/007-canto-01.md)
- Oelsner (Temple Classics): [texts/en-oelsner/002-canto-01.md](../../../texts/en-oelsner/002-canto-01.md)

Targets:
- [verse/en/it/inferno/01.txt](../../../verse/en/it/inferno/01.txt)
- [commentary/en/inferno/01.md](01.md)

### Translation (`01.txt`)

#### Issues

- **l. 105 "between felt and felt"**: this follows the base text, which prints *tra feltro e feltro* in lowercase. Both references print *Feltro e Feltro* with capitals, and Oelsner prefers the geographical reading (Feltre and Montefeltro, i.e. Verona / Can Grande); Carlyle reports the "felt" (humble cloth) reading in a note (Ottimo, Boccaccio). Not an error.
  - The commentary (§9) presents both readings as open. The translation has to choose one; whether to say so (e.g. that the capitals of the older editions point to place names) is optional.
- **l. 103 "pewter"**: This renders *peltro* literally, but the word stands for money or wealth (Carlyle: "pelf"). It may puzzle English readers; the commentary does gloss it as "metal wealth".
- **l. 117 "cries out for the second death"**: The line can mean either "longs for annihilation" or "bewails the second death (= damnation)". Oelsner cites Rev. xx. 14, which leans toward the latter. The current wording leans toward the former. It is not wrong, but the ambiguity is worth noting.
- **l. 2 "found myself"**: Oelsner points out that the *ri-* of *ritrovai* ("came to myself") is missed by most translators. The current rendering is the kind he criticizes. Minor.

#### Variant readings (no problem; recorded for reference)

- l. 28 "a little": follows *posato un poco* (Oelsner / Petrocchi). Carlyle's text, *ebbi riposato*, does not have it.
- ll. 42–43: follows *alla gaietta pelle* (Oelsner), where hope is felt *about* the beast. Carlyle's text, *la gaietta pelle*, makes the skin a *cause* of hope.
- l. 48 "tremble": *tremesse* (Carlyle / Petrocchi). Oelsner reads *temesse* ("feared").
- l. 102 "in pain": *con doglia* vs. *di doglia*. The meaning is essentially the same.

#### Better than the references

- l. 131 "did not know": correct for *conoscesti* (past tense). Oelsner's "knowest not" is inaccurate; Carlyle's "knewest" agrees with the translation.
- l. 135 "whom you describe as so sorrowful": agrees with Carlyle's note ("whom Virgil describes as so sad").

### Commentary (`01.md`)

#### Mismatched line-range comments

- **§3 `lines 19-24`**: The simile covers ll. 22–27, and the text also discusses ll. 25–27. The content of ll. 19–21 (fear calmed, "lake of the heart") belongs to §2.
- **§4 `lines 25-42`**: ll. 25–27 belong to §3; the leopard appears at l. 31.
- **§5 `lines 43-60`**: l. 43 completes the sentence of hope (ll. 41–43), which §4 already discusses. The lion appears at l. 44.
- **§10 `lines 106-136`**: ll. 106–113 receive no discussion at all. Points that could be covered:
  - *umile Italia*: "low-lying" or "humble"? (Oelsner)
  - Camilla, Euryalus, Turnus, Nisus: figures from the *Aeneid*.
  - *invidia prima*: the devil's envy (Wisdom ii. 24, cited by Oelsner).
  - Virgil's offer to guide Dante (ll. 112–114).

#### Points the references stress that the commentary omits

- **Jeremiah v. 6** as the source of the three beasts. Both references cite it; Oelsner calls it "obvious".
- **Political allegory of the beasts**: leopard = Florence, lion = Royal House of France, she-wolf = Papal Curia. Both references give this layer; the commentary gives only the moral one.
  - Also, the references identify the leopard as "Worldly Pleasure" rather than "lust". The commentary's "lust" is acceptable as the modern common reading.
- **Candidates for the Greyhound**: the commentary lists only abstract categories. It does not name Can Grande della Scala, whom both references treat as the most likely candidate ("on the whole, the most satisfactory interpretation" — Oelsner), nor Uguccione della Faggiuola or Benedict XI (also mentioned in the references).
- **"Porta di San Pietro" (l. 134)**: both references identify it as the gate of Purgatory, and some read it as the gate of Paradise. The commentary does not discuss it.

#### Minor wording points

- **§6 "Under Julius … rather than a straightforward imperial reign"**: Dante regarded Julius Caesar as the first emperor (Carlyle cites *Convito* iv. 4–5 and *De Monarchia*). The phrasing sits slightly at odds with Dante's own view.
- **§10 Virgil's "rebellion"**: the commentary stresses that Virgil died before Christ. Carlyle's older view is that Virgil foresaw the Saviour (Fourth Eclogue; Purg. xxii. 70–72) but trusted in human wisdom. This looks like a change in scholarly view rather than an error; the commentary's position agrees with Inf. iv.

#### Consistent with the references

- 1300, Eastertide, Dante aged 35
- Virgil's death in 19 BCE
- The sun in Aries at the Creation
- *fioco* and the long neglect of Virgil
- "author" = authority (Convito iv. 6)
- "just" Aeneas
- Papal alliances (l. 100)
- Beatrice as the worthier guide

#### Priority

1. The line-range comments and the missing discussion of ll. 106–113.
2. Additions to consider: Jeremiah v. 6, the political allegory, Can Grande.
3. Optional: a word in the commentary on the printed *Feltro e Feltro* (l. 105).

### Status (2026-12-24)

Applied to the commentary:
- ranges of §§2–5 (13–21, 22–27, 28–43, 44–60) and of §§9–10 (100–111, 112–136)
- added: the lake of the heart (§2), ll. 28–30, Jeremiah v. 6 and the political reading of the beasts (§4), Can Grande and the other candidates, *umile Italia* and the figures of the *Aeneid*, *invidia prima* (§9), Virgil's offer and the gate of St Peter (§10)
- Caesar as the first emperor for Dante (§6)

Not applied:
- the printed *Feltro e Feltro* (optional)

Still open:
- the translation points above (`verse/` is not changed)

## Canto 2

References:
- Carlyle: [texts/en/008-canto-02.md](../../../texts/en/008-canto-02.md)
- Oelsner: [texts/en-oelsner/003-canto-02.md](../../../texts/en-oelsner/003-canto-02.md)

Targets:
- [verse/en/it/inferno/02.txt](../../../verse/en/it/inferno/02.txt)
- [commentary/en/inferno/02.md](02.md)

The translation points below are shared by the `el/` and `eo/` translations unless noted.

### Translation (`02.txt`)

#### Issues

- **l. 18 "and who and what he was"**: Both references take *il chi e il quale* as what was to issue *from* Aeneas.
  - Carlyle: "who and what should come from him".
  - Oelsner: the founder of Rome (*il chi*) and the Empire (*il quale*).
  - The translation refers it to Aeneas himself. Some modern commentators do read it that way, so it is not necessarily wrong, but it departs from both references and from the more common reading. Shared by `el/` («ποιος ήταν και τι λογής») and `eo/` («kiu kaj kia li estis»).
- **l. 142 "wooded"** for *silvestro*: literal. Carlyle has "savage", which fits the sense better ("wild, rough"). `el/` («άγριο») and `eo/` («sovaĝan») have the better sense. Minor.
- **l. 133 "Oh, how compassionate she…"**: the added "how" makes the line an exclamation of degree, which the Italian (*O pietosa colei*) does not have. Shared by `el/` and `eo/`. Minor.

#### Variant readings (no problem; recorded for reference)

- **l. 81 "you need only reveal your wish to me"**: this follows Petrocchi's *più non t'è uo' ch'aprirmi il tuo talento* ("you need do no more than reveal your wish"). Both references read *Più non t'è uopo aprirmi il tuo talento* ("it needs not that thou more explain to me thy wish"). The meaning differs, so check that the reading is chosen on purpose. Shared by `el/` and `eo/`.
- l. 60 "as long as the world lasts": *mondo* (Petrocchi). Both references read *moto* ("as long as Time"). Carlyle notes that *mondo* has "perhaps equally good authority".
- l. 17 "gracious to him": *cortese i fu* (Oelsner / Petrocchi).
- l. 45 "afflicted by cowardice": *da viltade* (Oelsner / Petrocchi). Carlyle reads *la viltade*.
- l. 76 "O lady of virtue, through whom alone": *di virtù, sola per cui* (Oelsner / Petrocchi). Carlyle punctuates *di virtù sola* ("single in worth").
- l. 55 "the star": the singular is kept. Carlyle takes it as the Sun; Oelsner prefers "the stars in general". The ambiguity is left open, which is fine.

#### Good points

- l. 22 "which city and which empire" makes *La quale e il quale* clear (Carlyle's note: Rome and the Empire).
- l. 102 "where I sat with ancient Rachel": correctly makes Beatrice the one sitting.

### Commentary (`02.md`)

#### Line ranges and gaps

- **§3 `lines 10-24` / §4 `lines 25-33`**: ll. 25–27 (Aeneas learns the causes "of his victory and of the papal mantle") still concern Aeneas but fall in the Paul section, and are not discussed. Oelsner stresses here the complementary relation of Empire and Papacy (*De Monarchia*). The ranges would fit better as 10–27 and 28–33.
- **§10 `lines 106-142`**: ll. 106–126 receive no discussion:
  - *la morte … su la fiumana, ove il mar non ha vanto* (ll. 107–108), which both references annotate. Carlyle: the rivers of Hell do not reach the sea. Oelsner: *la morte* = the dark wood, *la fiumana* = the three beasts, and life as stormy as the sea.
  - Beatrice's tears (ll. 115–117).
  - The "three blessed ladies" in the court of heaven (ll. 124–126).
- **§9**: Rachel (l. 102) is not mentioned. Both references identify her as the Contemplative Life (Purg. xxvii. 104; Par. xxxii. 9).
- **§10**: the three titles "guide, lord, master" (l. 140) are not discussed (the `el/` and `eo/` commentaries do discuss them). Minor.

#### Content

- **§9 Lucia**: the commentary says "the canto also presents Dante as her devotee", but does not explain why. Oelsner links *il tuo fedele* to Lucy as patroness of eyesight and to Dante's eye trouble (Vita Nuova § 40; Conv. iii. 9). Worth adding.
- **§4 Paul**: the commentary mentions both 2 Cor. xii and the apocryphal *Vision of Paul*. Oelsner insists that the reference is "obviously not to 2 Cor. xii. 2 but to the medieval Vision of St Paul" (a descent to Hell); Carlyle cites 2 Cor. The commentary's balance is acceptable.
- **§2 *alto ingegno***: the commentary reads it as Dante's own intellectual power. This is one common reading; neither reference comments on it.

#### Consistent with the references

- Evening of the first day
- Aeneas, father of Silvius, *Aeneid* vi
- Election in the Empyrean
- Rome and the Empire established for the seat of Peter
- "Chosen vessel" (Acts ix. 15)
- *sospesi* = Limbo
- The Moon's sphere with the smallest circles
- Mary, Lucia and Beatrice as Mercy, Illumination and Wisdom / Revelation
- The flower simile

#### Priority

1. The shared translation points: l. 18 (*il chi e il quale*), and l. 81, whose reading should be confirmed as deliberate.
2. The commentary gaps: ll. 25–27, ll. 107–108 (death and the river), Rachel (l. 102).
3. Lucia and Dante's eyes (*il tuo fedele*).

### Status (2026-12-24)

Applied to the commentary:
- ranges of §§3–4 (10–27, 28–33)
- added: ll. 25–27 (§3), Rachel and the reason for *il tuo fedele* (§9), ll. 107–108, 115–117 and 121–126 (§10)

Not applied:
- the three titles of l. 140 (minor)

Still open:
- the translation points above, first l. 18; l. 81 follows the base text

## Canto 3

References:
- Carlyle: [texts/en/009-canto-03.md](../../../texts/en/009-canto-03.md)
- Oelsner: [texts/en-oelsner/004-canto-03.md](../../../texts/en-oelsner/004-canto-03.md)

Targets:
- [verse/en/it/inferno/03.txt](../../../verse/en/it/inferno/03.txt)
- [commentary/en/inferno/03.md](03.md)

The translation is solid overall. Points shared by `el/` and `eo/` are noted below.

### Translation (`03.txt`)

#### Issues

- **l. 14 "every doubt"** for *ogni sospetto*: Carlyle has "all distrust". The commentary (§2) glosses *sospetto* as "apprehension or mistrust". "doubt" is slightly weaker than the commentary's own gloss. Minor.
- **l. 37 "cowardly company" / l. 62 "company of the cowardly"** for *cattivo coro* / *setta d'i cattivi*: Carlyle has "caitiff choir" / "crew of caitiffs". *cattivo* means "wretched, base, vile", so "cowardly" is somewhat narrower than the original (shared by `el/`). Minor.
- **ll. 134–135 "which flashed … which overwhelmed"**: minor repetition of "which".

#### Variant readings (no problem; recorded for reference)

- l. 30 "when a whirlwind blows": *quando turbo spira* (Petrocchi; Carlyle: *quando il turbo spira*; Oelsner: *quando a turbo spira*). Shared by `el/` and `eo/`.
- l. 31 "with confusion": *d'error* (Carlyle / Petrocchi). Oelsner reads *d'orror* ("with horror"). Shared by `el/` and `eo/`.
- l. 54 "unworthy of any rest": *d'ogni posa … indegna* (one of the two standard senses; Carlyle translates "scorn all pause" and gives "unworthy of all pause" in a note).
- l. 59 "I saw and knew": *vidi e conobbi* (Oelsner / Petrocchi). Carlyle reads *Guardai, e vidi*. Shared by `el/` and `eo/`.
- l. 134 "which flashed a crimson light": *che balenò una luce vermiglia* (Oelsner / Petrocchi). Carlyle reads *E balenò d'una luce vermiglia*.

#### Good points

- l. 12 "their meaning is hard for me" preserves the ambiguity of *duro* (hard to understand / painful to bear; Carlyle's note stresses the latter).
- l. 66 "horseflies" for *mosconi* is actually more accurate literally than the references' "hornets".
- l. 114 "sees upon the ground" agrees with both references (*vede alla terra*).

### Commentary (`03.md`)

#### Line ranges and gaps

- **§1 `lines 1-9`**: **ll. 7–8** ("Before me no things were created except eternal ones") are not discussed. Oelsner annotates l. 8: the "eternal things" are first matter, the angels and the heavens (*Par.* vii. 130 ff.). Shared omission across `en/`, `el/` and `eo/`.
- **§3 `lines 19-24` / §4 `lines 25-51`**: ll. 25–30 (the tumult of tongues, cries and sand in a whirlwind) belong to §3 ("Darkness and Noise"), not §4 ("The Uncommitted"), and are not discussed. ll. 19–21 (Virgil taking Dante's hand) are also undiscussed.
- **§4 `lines 25-51`**: ll. 40–48 are not discussed, notably l. 42 (why deep Hell does not receive them: Oelsner notes "The other sinners were at least able to make up their mind") and l. 46 ("no hope of death").
- **§5 `lines 52-66` / §6 `lines 67-81`**: **ll. 67–69** (blood and tears gathered by loathsome worms) belong to the punishment of the *ignavi* (§5), not to "Approaching the Acheron" (§6), and are not discussed.
- **§8 `lines 97-117`**: ll. 100–105 (the souls cursing God, parents, human race, etc.) are not discussed. Minor.

#### Content

- **§7 "lighter vessel" (l. 93)**: interpreted as anticipating the angel's boat to Purgatory. Carlyle only notes "More buoyant (*Aen.* vi. 412)". The Purgatory reading is the standard modern consensus; no issue.
- **§4 neutral angels**: notes they are not in the Bible. Oelsner adds that Dante followed popular tradition (*Voyage of St Brandan*). Optional detail.
- **§5 Celestine V**: well balanced. Carlyle notes he was canonised in 1313; Oelsner mentions other candidates (Esau, Vieri de' Cerchi).

#### Consistent with the references

- Power, Wisdom and Love = Holy Trinity (ll. 4–6)
- *il ben dello intelletto* = knowledge of God (l. 18; Carlyle cites *Conv.* ii. 14)
- Neutral angels not in the Bible (ll. 38–39)
- Celestine V (1294, Boniface VIII) as the traditional but uncertain identification for l. 60
- The shifting banner and *contrapasso* (ll. 52–54)
- Acheron and Charon from *Aen.* vi
- Autumn leaves simile from *Aen.* vi
- Fear turning into desire under divine justice (ll. 124–126)

#### Priority

1. Fix the line-range boundaries: move ll. 25–30 into §3 and ll. 67–69 into §5.
2. Additions to consider: ll. 7–8 ("eternal things" — Oelsner), l. 42 / l. 46, and ll. 67–69 (blood, tears, worms).

### Status (2026-12-24)

Applied to the commentary:
- ranges of §§3–6 (19–30, 31–51, 52–69, 70–81)
- added: ll. 7–8 (§1), ll. 19–21 and 25–30 (§3), ll. 40–48 (§4), ll. 67–69 (§5)

Not applied:
- ll. 100–105 (minor)
- the source of the neutral angels and the other candidates for l. 60 (optional)

Still open:
- the minor translation points above (`verse/` is not changed)

## Canto 4

References:
- Carlyle: [texts/en/010-canto-04.md](../../../texts/en/010-canto-04.md)
- Oelsner: [texts/en-oelsner/005-canto-04.md](../../../texts/en-oelsner/005-canto-04.md)

Targets:
- [verse/en/it/inferno/04.txt](../../../verse/en/it/inferno/04.txt)
- [commentary/en/inferno/04.md](04.md)

### Translation (`04.txt`)

#### Issues

No major errors found.

- **l. 141 "Cicero"** for *Tullio*: standard modernization (both references have "Tully"; `el/` and `eo/` keep Tullio). Minor.

#### Variant readings (no problem; recorded for reference)

- l. 36 "gate": *porta* (Carlyle / Oelsner / Petrocchi). Shared by `el/` and `eo/`.
- l. 68 "since my sleep": *di qua dal sonno* (Oelsner / Petrocchi). Carlyle reads *di qua dal sommo* ("within the topmost part"). Shared by `el/` and `eo/`.
- l. 95 "of that lord": *di quel signor* (singular = Homer; Carlyle / Petrocchi). Oelsner reads *di quei signor* (plural). Shared by `el/` and `eo/`.
- l. 141 "Linus": *Lino* (Oelsner / Petrocchi). Carlyle reads *Livio* ("Livy"). Shared by `el/` and `eo/`.

### Commentary (`04.md`)

#### Line ranges and gaps

All line ranges (`1-12` through `145-151`) are clean and contiguous.

- **§7**: mentions the seven walls and gates (liberal arts / virtues), but omits the traditional allegorical reading of the stream as Eloquence (given by both Carlyle and Oelsner). Shared omission across `en/`, `el/` and `eo/`.
- **§8**: does not identify Electra specifically as the mother of Dardanus (founder of Troy) or name the Roman republican figures (Brutus, Lucretia, Julia, Marcia, Cornelia). Minor.

#### Content

- **§10 "trembling air"**: interpreted as anticipating the violent suffering of Circle 2. Carlyle notes that the "air that trembles" (l. 150) is the rest of Limbo outside the castle, trembling with sighs (as in l. 27). Worth noting as an interpretive nuance.

#### Consistent with the references

- Harrowing of Hell (*Gospel of Nicodemus*, Virgil dying in 19 BCE, Adam and Old Testament figures)
- Limbo's grief without torment, desire without hope
- Homer's supremacy, Horace, Ovid, Lucan
- Electra, Hector, Aeneas, Caesar, Saladin
- Aristotle as "master of those who know", Avicenna and Averroes

#### Priority

1. Optional additions: Eloquence for the stream (§7) and clarifying the "trembling air" (§10).

### Status (2026-12-24)

Applied to the commentary:
- added: the stream as eloquence (§7), Electra as the mother of Dardanus (§8), the trembling air of l. 150 as that of Limbo in l. 27 (§10)

Not applied:
- the names of the Roman figures of ll. 127–128 (minor)

Still open:
- l. 141 "Cicero" (minor; `verse/` is not changed)

## Canto 5

References:
- Carlyle: [texts/en/011-canto-05.md](../../../texts/en/011-canto-05.md)
- Oelsner: [texts/en-oelsner/006-canto-05.md](../../../texts/en-oelsner/006-canto-05.md)

Targets:
- [verse/en/it/inferno/05.txt](../../../verse/en/it/inferno/05.txt)
- [commentary/en/inferno/05.md](05.md)

### Translation (`05.txt`)

#### Issues

No major errors found.

- **l. 104 "with this man's beauty"** for *del costui piacer*: Carlyle has "with delight in him". Rendering *piacer* as "beauty/charm" follows the standard modern *stilnovista* reading (shared by `el/` and `eo/`). Not an error; recorded for reference.

#### Variant readings (no problem; recorded for reference)

- ll. 64–67 "You see Helen … you see the great Achilles … You see Paris, Tristan": *vedi* (2nd person, Virgil still speaking; Oelsner / Petrocchi). Carlyle reads *vidi* (1st person, ending Virgil's speech at l. 63). Shared by `el/` and `eo/`.
- l. 83 "with wings raised": *alzate* (Oelsner / Petrocchi). Carlyle reads *aperte* ("open"). Shared by `el/` and `eo/`.
- l. 96 "is silent for us": *ci tace* (Oelsner / Petrocchi). Carlyle reads *si tace*. Shared by `el/` and `eo/`.

### Commentary (`05.md`)

#### Line ranges and gaps

All line ranges (`1-12` through `139-142`) are clean and contiguous.

- **§7**: does not explicitly identify **Ravenna** as Francesca's birthplace (ll. 97–99, where the Po descends to the sea; both references identify it, as do `el/` and `eo/`).
- **§3**: does not discuss *la ruina* (l. 34, the shattered rock/precipice; Carlyle annotates it). Minor.
- **§5**: does not note Dante's geographical confusion in l. 60 between Asian Babylon (Semiramis) and Egyptian Babylon (ruled by the Sultan), which Oelsner points out. Optional detail.

#### Consistent with the references

- Minos (*Aen.* vi. 432) and tail-coiling
- *Contrapasso* of the storm and subordination of reason to appetite
- Semiramis (*libito/licito*), Dido, Cleopatra, Helen, Achilles, Paris, Tristan
- Historical background of Francesca, Paolo, Gianciotto Malatesta, and Caina (Circle IX)
- Boethius and Virgil for ll. 121–123
- Lancelot romance and Galeotto (Galehaut)

#### Priority

1. Add Ravenna as Francesca's birthplace in §7.

### Status (2026-12-24)

Applied to the commentary:
- added: Ravenna and ll. 97–99 (§7)

Not applied:
- *la ruina* of l. 34 (minor)
- the two Babylons of l. 60 (optional)

## Canto 6

References:
- Carlyle: [texts/en/012-canto-06.md](../../../texts/en/012-canto-06.md)
- Oelsner: [texts/en-oelsner/007-canto-06.md](../../../texts/en-oelsner/007-canto-06.md)

Targets:
- [verse/en/it/inferno/06.txt](../../../verse/en/it/inferno/06.txt)
- [commentary/en/inferno/06.md](06.md)

### Translation (`06.txt`)

#### Issues

- **l. 111 "expect to be more complete then than now" (high priority)**: missing subject "they". After "Although these accursed people / never attain true perfection," (ll. 109–110), "expect..." reads as an imperative rather than the main clause ("they expect to be...").
- **l. 2 "the two relatives by marriage"** for *duo cognati*: accurate, though somewhat clunky compared to "the two kinsfolk" (Carlyle) or "the two in-laws". Minor.

#### Variant readings (no problem; recorded for reference)

- l. 18 "flays": *scuoia* (Carlyle / Oelsner). Shared by `el/` and `eo/`.
- l. 73 "and they are not heeded": *e non vi sono intesi* (Petrocchi; references read *ma*).
- l. 88 "when you are in the sweet world": *quando tu sarai* (Oelsner / Petrocchi). Carlyle reads *se tu torni mai*. Shared by `el/` and `eo/`.
- l. 115 "Pluto": both references print "Plutus" (Oelsner notes Dante did not clearly distinguish Pluto and Plutus; the commentary explains the overlap well).

### Commentary (`06.md`)

#### Line ranges and gaps

- **§2 `lines 4-12` quotes ll. 19–21 (mismatch)**: §2's second quote is `<!-- quote it 19-21 verse=en/it -->` (howling like dogs, turning sides), which lies *outside* §2's own line range (in §3's `lines 13-27`).
- **§8**: does not explicitly identify *la nimica podesta* (l. 96) as Christ the Judge (Oelsner notes: "Christ, the enemy of the wicked"). Minor.
- **§6**: says the identity of the "two just" is uncertain (which is fair); Oelsner notes the traditional guess of Dante and Guido Cavalcanti. Optional detail.

#### Consistent with the references

- Cerberus (*Aen.* vi. 417) and Virgil's earth replacing the Sibyl's honeyed cake (*Aen.* vi. 420)
- Ciacco's uncertain biography and traditional "pig" etymology
- White vs. Black Guelfs (Cerchi / Donati), "rustic faction", "three suns" (1300–1302), Boniface VIII and Charles of Valois
- Farinata, Tegghiaio, Rusticucci, Mosca, and Arrigo
- Aristotelian-scholastic principle of bodily resurrection and perfection (ll. 106–111)
- Pluto / Plutus overlap (l. 115)

#### Priority

1. Fix the missing subject in l. 111 ("expect" → "they expect").
2. Fix the line-range/quote mismatch in §2 (quoting ll. 19–21 outside `lines 4-12`).

### Status (2026-12-24)

Applied to the commentary:
- the quote of ll. 19–21 and its discussion moved from §2 to §3, whose range holds the lines

Not applied:
- Christ for *la nimica podesta* (minor)
- the guesses at the "two just" (optional)

Still open:
- l. 111, the missing subject (`verse/` is not changed)

## Canto 7

References:
- Carlyle: [texts/en/013-canto-07.md](../../../texts/en/013-canto-07.md)
- Oelsner: [texts/en-oelsner/008-canto-07.md](../../../texts/en-oelsner/008-canto-07.md)

Targets:
- [verse/en/it/inferno/07.txt](../../../verse/en/it/inferno/07.txt)
- [commentary/en/inferno/07.md](07.md)

### Translation (`07.txt`)

#### Issues

No major errors found.

- **l. 12 "proud rebellion"** for *superbo strupo*: both references translate "proud adultery" (citing *Ezek.* xxiii. 37). Modern scholarship reads *strupo* (metathesis of *stupro*) as "violation / rebellion", so "rebellion" reflects modern consensus (shared by `el/` and `eo/`). Recorded for reference.
- **l. 103 "deep purple"** for *persa*: Carlyle defines *perso* (*Conv.* iv. 20) as purple-black with black prevailing. Minor.

#### Variant readings (no problem; recorded for reference)

- l. 6 "he shall not prevent our descending": *non ci torrà* (base text / Petrocchi). Carlyle reads *non ci terrà*, Oelsner *non ti torrà* ("hinder thee"). Shared by `el/` and `eo/`.
- l. 106 "Into the marsh that is named Styx goes": *In la palude va* (Petrocchi). Both references read *Una palude fa* ("makes a Marsh"). Shared by `el/` and `eo/`.

### Commentary (`07.md`)

#### Line ranges and gaps

- **§2 `lines 4-12` / §3 `lines 13-30` (mismatch)**: §2 discusses the broken-mast and sails simile (ll. 13–15), which falls in §3's range. The boundary should be `4-15` and `16-30`.
- **ll. 98–99** (the stars sinking—past midnight, 6 hours into the journey; noted by both references): not mentioned in `en/`, `el/` or `eo/`. Minor.
- **l. 87 *gli altri Dei***: not explained (`eo/` §7 explains them as the angelic Intelligences, matching Carlyle's note citing *Conv.* ii. 5). Minor.

#### Consistent with the references

- Unsolved meaning of *Pape Satàn* (l. 1), Plutus/Pluto overlap
- Archangel Michael (*Rev.* xii), Charybdis, Aristotelian moderation, clerical avarice
- Closed fist vs. shorn hair at resurrection (ll. 56–57)
- Fortune as minister of providence (Boethius, angelic Intelligences)
- Styx, wrathful vs. submerged sullen / *acedia*

#### Priority

1. Adjust the §2/§3 line-range boundary (`4-15` / `16-30`).

### Status (2026-12-24)

Applied to the commentary:
- ranges of §§2–3 (4–15, 16–30)

Not applied:
- ll. 98–99, the sinking stars, and l. 87 *gli altri dèi* (minor)

## Canto 8

References:
- Carlyle: [texts/en/014-canto-08.md](../../../texts/en/014-canto-08.md)
- Oelsner: [texts/en-oelsner/009-canto-08.md](../../../texts/en-oelsner/009-canto-08.md)

Targets:
- [verse/en/it/inferno/08.txt](../../../verse/en/it/inferno/08.txt)
- [commentary/en/inferno/08.md](08.md)

### Translation (`08.txt`)

#### Issues

No major errors found.

- **l. 81 `"Get out here", shouted: "here is the entrance"`**: slightly awkward inversion ("shouted" without subject in l. 81, though "the boatman" is in l. 80). Minor.
- **l. 127 "deadly inscription"** for *la scritta morta*: both references have "dead inscription" (sombre / of the dead). Minor.

#### Good points

- l. 62 "hot-tempered" accurately renders the old Italian sense of *bizzarro* (shared by `el/` and `eo/`).

### Commentary (`08.md`)

#### Line ranges and gaps

All line ranges (`1-9` through `118-130`) are clean and contiguous.

#### Consistent with the references

- Tower flame signals, Phlegyas (Apollo and Coronis, *Aen.* vi)
- Dante's living body weighing down the boat (*Aen.* vi. 413)
- Filippo Argenti (Adimari family), Luke 11:27, *contrapasso* of wrath
- City of Dis and *meschite* ("mosques"), fallen angels
- Harrowing of Hell and the unbarred outer gate (ll. 124–126), the coming heavenly messenger

#### Priority

No urgent issues.

### Status (2026-12-24)

Nothing in the commentary needed a fix.

Still open:
- ll. 81 and 127 (minor; `verse/` is not changed)

## Canto 9

References:
- Carlyle: [texts/en/015-canto-09.md](../../../texts/en/015-canto-09.md)
- Oelsner: [texts/en-oelsner/010-canto-09.md](../../../texts/en-oelsner/010-canto-09.md)

Targets:
- [verse/en/it/inferno/09.txt](../../../verse/en/it/inferno/09.txt)
- [commentary/en/inferno/09.md](09.md)

### Translation (`09.txt`)

#### Issues

No errors found.

#### Variant readings (no problem; recorded for reference)

- l. 54 "we did ill not to avenge Theseus's assault": *mal non vengiammo* (Petrocchi). Both references read *mal noi vengiammo* ("Badly did we avenge"). Shared by `el/` and `eo/`.
- l. 80 "at a walking pace": modern reading of *al passo* (both references read "at the ferry/passage"). Shared by `el/` and `eo/`.

### Commentary (`09.md`)

#### Line ranges and gaps

- **§2 `lines 10-24` / §3 `lines 25-42` (minor mismatch)**: §2 discusses Erichtho sending Virgil to the deepest circle, which is actually in ll. 25–27 (in §3's range). Boundary would fit better as `10-33` / `34-42`.

#### Consistent with the references

- Erichtho (*Pharsalia* vi; Dante's own invention for Virgil's descent)
- Megaera, Alecto, Tisiphone, Proserpina, Medusa, Theseus and Pirithous
- Address to the reader ("sound intellects", ll. 61–63)
- Heavenly messenger, Hercules and Cerberus (*Aen.* vi. 395)
- Cemeteries at Arles and Pola (Quarnero), heresiarchs and followers

#### Priority

1. Minor line-range adjustment between §2 and §3 (`10-33` / `34-42`).

### Status (2026-12-24)

Applied to the commentary:
- ranges of §§2–4 (10–33, 34–51, 52–57), with a sentence on ll. 31–33; ll. 43–51 go with the Furies, as the `el/` and `eo/` memos advise

## Canto 10

References:
- Carlyle: [texts/en/016-canto-10.md](../../../texts/en/016-canto-10.md)
- Oelsner: [texts/en-oelsner/011-canto-10.md](../../../texts/en-oelsner/011-canto-10.md)

Targets:
- [verse/en/it/inferno/10.txt](../../../verse/en/it/inferno/10.txt)
- [commentary/en/inferno/10.md](10.md)

### Translation (`10.txt`)

#### Issues

No major errors found.

- **ll. 127–128 `"what heard / you have against you"`**: stiff inversion mirroring the Italian enjambment. Minor.

#### Variant readings (no problem; recorded for reference)

- l. 1 "secret path": *secreto calle* (Oelsner / Petrocchi). Carlyle reads *stretto calle* ("narrow path"). Shared by `el/` and `eo/`.
- l. 63 "whom perhaps your Guido held in disdain": follows the traditional reading referring *cui* to Virgil (both references); commentary §5 explains both the Virgil and Beatrice readings.

### Commentary (`10.md`)

#### Line ranges and gaps

All line ranges (`1-15` through `121-136`) are clean and contiguous.

#### Consistent with the references

- Epicurus and denial of the soul's immortality, Valley of Jehoshaphat (*Joel* iii)
- Farinata degli Uberti, Guelf expulsions (1248, 1260), Montaperti and Empoli
- Cavalcante de' Cavalcanti, Guido Cavalcanti (d. 1300; married to Farinata's daughter), *ebbe*
- Proserpina = Moon, 50 months → 1304
- Foresight of the damned vs. ignorance of the present (ll. 100–108)
- Emperor Frederick II and Cardinal Ottaviano degli Ubaldini (ll. 119–120)
- Beatrice and Cacciaguida (*Par.* xvii) for ll. 130–132 (agrees with Oelsner's note)

#### Priority

No urgent issues.

### Status (2026-12-24)

Nothing in the commentary needed a fix.

Still open:
- ll. 127–128 (minor; `verse/` is not changed)

## Canto 11

References:
- Carlyle: [texts/en/017-canto-11.md](../../../texts/en/017-canto-11.md)
- Oelsner: [texts/en-oelsner/012-canto-11.md](../../../texts/en-oelsner/012-canto-11.md)

Targets:
- [verse/en/it/inferno/11.txt](../../../verse/en/it/inferno/11.txt)
- [commentary/en/inferno/11.md](11.md)

### Translation (`11.txt`)

#### Issues

No major errors found.

- **l. 103 "that that, as far as it can, your art / follows"**: awkward double "that that" mirroring Italian word order. Minor.

#### Variant readings (no problem; recorded for reference)

- l. 90 "divine vengeance": *la divina vendetta* (Petrocchi). Both references read *la divina giustizia* ("Divine Justice"). Shared by `el/` and `eo/`.

### Commentary (`11.md`)

#### Line ranges and gaps

- **§10 `lines 112-115` quotes ll. 92–93 (mismatch)**: §10's first quote is `<!-- quote it 92-93 verse=en/it -->` (Dante's praise of Virgil), which lies *outside* §10's own line range (in §9's `lines 85-111`).
- **§7 `lines 58-63` / §8 `lines 64-84` (minor overlap)**: §7 discusses Dis/Lucifer at the center of the universe (ll. 64–66, in §8's range). `58-66` / `67-84` would align better.
- **§10 "Coro"**: explains “Coro” as the northwest wind, while `verse/en/it/inferno/11.txt` l. 114 already translates it as "the northwest wind" without using the name *Coro* (same in `el/` and `eo/`). Minor.
- **§7 "Dite"**: uses Italian "Dite" in English prose, whereas `08.txt` and `11.txt` use "Dis". Minor.

#### Consistent with the references

- Pope Anastasius II (496–498; note Oelsner has a typo "469-498") and Photinus, Cicero (*De Officiis*), three rings of violence, Sodom and Cahors, simple fraud vs. treachery, Aristotle's *Nicomachean Ethics* (vii. 1) and *Physics* (ii. 2), Genesis, usury, Pisces and Wain (dawn approaching).

#### Priority

1. Fix the quote/line-range mismatch in §10 (ll. 92–93 quoted outside `lines 112-115`).

### Status (2026-12-24)

Applied to the commentary:
- ranges of §§7–8 (58–66, 67–84)
- the quote of ll. 92–93 and its discussion moved from §10 to the start of §9, whose range holds the lines
- "Dis" for "Dite" (§7); *Coro* given as the Italian word (§10)

Still open:
- l. 103 "that that" (minor; `verse/` is not changed)

## Canto 12

References:
- Carlyle: [texts/en/018-canto-12.md](../../../texts/en/018-canto-12.md)
- Oelsner: [texts/en-oelsner/013-canto-12.md](../../../texts/en-oelsner/013-canto-12.md)

Targets:
- [verse/en/it/inferno/12.txt](../../../verse/en/it/inferno/12.txt)
- [commentary/en/inferno/12.md](12.md)

### Translation (`12.txt`)

#### Issues

No major errors found.

- **l. 119 "in God's lap"** for *in grembo a Dio*: slightly colloquial compared to "in God's bosom" (Carlyle). Minor.

#### Variant readings (no problem; recorded for reference)

- l. 49 "blind greed and mad anger": *O cieca cupidigia e ira folle* (Carlyle / Petrocchi). Oelsner reads *e ria e folle*. Shared by `el/` and `eo/`.
- l. 125 "scorched": *cocea* (Oelsner / Petrocchi). Carlyle reads *copria* ("covered"). Shared by `el/` and `eo/`.

### Commentary (`12.md`)

#### Line ranges and gaps

All line ranges (`1-6` through `121-139`) are clean and contiguous.

#### Consistent with the references

- Slavini di Marco, Pasiphaë/Daedalus/Ariadne/Minotaur, Christ's earthquake (*Matt.* xxvii. 51) and Empedocles, Phlegethon, Nessus/Chiron/Pholus, Alexander (disputed), Dionysius, Ezzelino, Obizzo d'Este, Guy de Montfort and Henry of Almain (Viterbo, 1271), Attila, Pyrrhus, Sextus, Rinier da Corneto and Rinier Pazzo.

#### Priority

No urgent issues.

### Status (2026-12-24)

Nothing in the commentary needed a fix.

Still open:
- l. 119 (minor; `verse/` is not changed)

## Canto 13

References:
- Carlyle: [texts/en/019-canto-13.md](../../../texts/en/019-canto-13.md)
- Oelsner: [texts/en-oelsner/014-canto-13.md](../../../texts/en-oelsner/014-canto-13.md)

Targets:
- [verse/en/it/inferno/13.txt](../../../verse/en/it/inferno/13.txt)
- [commentary/en/inferno/13.md](13.md)

### Translation (`13.txt`)

#### Issues

No major errors found.

- **l. 104 "may clothe herself"**: feminine pronoun mirroring Italian *alcuna* (*anima*), slightly unnatural with "any of us" in English. Minor.

#### Variant readings (no problem; recorded for reference)

- l. 21 "that would rob my words of belief": *che torrien fede* (Oelsner / Petrocchi). Carlyle reads *che daran fede*. Shared by `el/` and `eo/`.
- l. 108 "its suffering shade": *molesta* = "tormented" (Carlyle's reading; `eo/` agrees, while `el/` adopts Lombardi's modern consensus reading "hostile to its body").

### Commentary (`13.md`)

#### Line ranges and gaps

- **§1 `lines 1-6` / §2 `lines 7-12` (minor overlap)**: §1 discusses Cecina and Corneto (ll. 7–9, in §2's range).

#### Consistent with the references

- Tuscan Maremma, Harpies and Polydorus (*Aen.* iii), Pier della Vigna (Frederick II, 1249), Envy, resurrection without reunion, Lano (Pieve al Toppo, 1288) and Iacopo da Santo Andrea, anonymous Florentine suicide, Mars vs. John the Baptist and Attila legend.

#### Priority

No urgent issues.

### Status (2026-12-24)

Applied to the commentary:
- ranges of §§1–2 (1–9, 10–12)

Still open:
- l. 104 (minor; `verse/` is not changed)

## Canto 14

References:
- Carlyle: [texts/en/020-canto-14.md](../../../texts/en/020-canto-14.md)
- Oelsner: [texts/en-oelsner/015-canto-14.md](../../../texts/en-oelsner/015-canto-14.md)

Targets:
- [verse/en/it/inferno/14.txt](../../../verse/en/it/inferno/14.txt)
- [commentary/en/inferno/14.md](14.md)

### Translation (`14.txt`)

#### Issues

No errors found.

#### Variant readings (no problem; recorded for reference)

- l. 48 "torment": *marturi* (Petrocchi). Both references read *maturi* ("ripen"). Shared by `el/` and `eo/`.

### Commentary (`14.md`)

#### Line ranges and gaps

- **§3 `lines 16-33` / §4 `lines 34-60` (minor overlap)**: §3 mentions Alexander's soldiers trampling the flames (ll. 34–36, in §4's range).

#### Consistent with the references

- Cato's march (*Pharsalia* ix), three postures (blasphemers, usurers, sodomites), Alexander's letter on India, Capaneus (*Thebaid* x, Phlegra), Bulicame near Viterbo, Crete/Saturn/Rhea/Ida, Old Man of Crete (*Daniel* ii, Damietta to Rome), infernal rivers from tears, Lethe in Purgatory.

#### Priority

No urgent issues.

### Status (2026-12-24)

Applied to the commentary:
- ranges of §§3–4 (16–42, 43–60)

## Canto 15

References:
- Carlyle: [texts/en/021-canto-15.md](../../../texts/en/021-canto-15.md)
- Oelsner: [texts/en-oelsner/016-canto-15.md](../../../texts/en-oelsner/016-canto-15.md)

Targets:
- [verse/en/it/inferno/15.txt](../../../verse/en/it/inferno/15.txt)
- [commentary/en/inferno/15.md](15.md)

### Translation (`15.txt`)

#### Issues

No major errors found.

- **ll. 110–112 `"and seen there, / ... / you could have the man"`**: awkward split of "you could have seen". Minor.

#### Variant readings (no problem; recorded for reference)

- l. 4 "Wissant": *Guizzante* (Oelsner / Petrocchi; Carlyle: *Guzzante* / Cadsand). Shared by `el/` and `eo/`.
- l. 29 "lowering my hand toward his face": *chinando la mano* (Petrocchi). Both references read *chinando la mia* ("my face"). Shared by `el/` and `eo/`.
- l. 72 "from the beak": *dal becco* (both references translate "from the goat"; Carlyle notes "beak" is also possible).

### Commentary (`15.md`)

#### Line ranges and gaps

- **§9–§10 gap**: does not identify **Bishop Andrea de' Mozzi** (ll. 112–114, transferred from the Arno/Florence to the Bacchiglione/Vicenza by the "servant of servants", Boniface VIII), though both references annotate him (and `el/` §9 covers him).
- **§1 `lines 1-3` / §2 `lines 4-30` (minor overlap)**: §1 discusses the Flemish and Paduan dikes (ll. 4–12, in §2's range).

#### Consistent with the references

- Brunetto Latini (d. 1294, *Li Livres dou Trésor* vs. *Tesoretto*), Fiesole vs. Rome legend, White/Black Guelfs, Priscian and Francesco d'Accorso, Verona green-cloth race.

#### Priority

1. Add identification of Bishop Andrea de' Mozzi (ll. 112–114) in §9/§10.

### Status (2026-12-24)

Applied to the commentary:
- ranges of §§1–2 (1–12, 13–30) and §§9–10 (97–114, 115–124)
- added: Andrea de' Mozzi (§9)

Still open:
- ll. 110–112 (minor; `verse/` is not changed)

## Canto 16

References:
- Carlyle: [texts/en/022-canto-16.md](../../../texts/en/022-canto-16.md)
- Oelsner: [texts/en-oelsner/017-canto-16.md](../../../texts/en-oelsner/017-canto-16.md)

Targets:
- [verse/en/it/inferno/16.txt](../../../verse/en/it/inferno/16.txt)
- [commentary/en/inferno/16.md](16.md)

### Translation (`16.txt`)

#### Issues

- **l. 102 `"where it should have been received by a thousand"`**: "by a thousand" is hard to understand without a note. The line *ove dovea per mille esser recetto* is disputed. Both references take *recetto* as a noun, "where for a thousand there should be refuge" (the abbey, or a planned village); the other reading takes it of the water, which falls in one leap where it should be received in a thousand (falls). The translation follows the latter. Not an error, but the choice is worth confirming. Shared by `el/` and `eo/`.
- **ll. 26–27 `"so that his neck, contrary / made a continual journey to the feet."`**: awkward punctuation/syntax (missing closing comma or "in the contrary direction"). Minor.

#### Variant readings (no problem; recorded for reference)

- l. 30 "blackened and bare": *tinto* (Oelsner / Petrocchi). Carlyle reads *tristo* ("dreary"). Shared by `el/` and `eo/`.
- l. 70 "Guiglielmo Borsiere": Petrocchi spelling (references: *Guglielmo*). Shared by `eo/`.
- l. 81 "if you speak thus": *se sì parli* (Oelsner / Petrocchi). Carlyle reads *che sì parli*. Shared by `el/` and `eo/`.

### Commentary (`16.md`)

#### Line ranges and gaps

All line ranges (`1-3` through `115-136`) are clean and contiguous.

#### Consistent with the references

- Sodomites as violent against nature, wheeling wrestlers, Guido Guerra (Guidi, Gualdrada), Tegghiaio Aldobrandi (Adimari, Montaperti 1260), Iacopo Rusticucci and his wife, Guiglielmo Borsiere, Florence's *gente nuova* and *sùbiti guadagni*, Acquacheta/Montone above San Benedetto dell'Alpe, cord and leopard (properly noting the symbolism is disputed, matching Oelsner's skepticism of Buti's Franciscan story), first self-naming as *comedìa*, Geryon rising like a diver.

#### Priority

1. Confirm the reading of l. 102 (*recetto*), and consider a note in the commentary.

### Status (2026-12-24)

Applied to the commentary:
- added: the two readings of l. 102 (§8)

Still open:
- ll. 26–27 (minor; `verse/` is not changed); the reading of l. 102 is a choice, now explained in §8

## Canto 17

References:
- Carlyle: [texts/en/023-canto-17.md](../../../texts/en/023-canto-17.md)
- Oelsner: [texts/en-oelsner/018-canto-17.md](../../../texts/en-oelsner/018-canto-17.md)

Targets:
- [verse/en/it/inferno/17.txt](../../../verse/en/it/inferno/17.txt)
- [commentary/en/inferno/17.md](17.md)

### Translation (`17.txt`)

#### Issues

- **Pronoun gender shift for Geryon**: ll. 3–9, 34, 42 use `her`/`she` (calquing Italian feminine *fiera*/*bestia*), while ll. 10–15, 25, 101–105, 115–116, 136 use `his`/`he` (creating an abrupt switch between l. 9 `her tail` and l. 10 `His face`).
- **l. 130 `"descends weary to where it set out swiftly"`**: *onde* means "from where / whence", not "to where" (though the sense "back to the place from which it took off" is close, "to where" drops the *from*). Minor.

#### Variant readings (no problem; recorded for reference)

- l. 14 "his back": *lo dosso* (accurate; both Carlyle and Oelsner strangely translate "the neck"). Shared by `el/` and `eo/`.
- l. 62 "red as blood": *come sangue rossa* (Oelsner / Petrocchi). Carlyle reads *più che sangue rossa*. Shared by `el/` and `eo/`.
- l. 89 "shame made its threats to me": modern consensus reading taking *vergogna* as subject (both references take *le sue minacce* as Virgil's threats). Shared by `el/` and `eo/`.
- l. 95 "in another peril": *ad altro forse* (Oelsner / Petrocchi; Carlyle: *ad altro forte*). Shared by `el/` and `eo/`.
- l. 121 "of the plunge": *allo stoscio* ("fall/plunge", Petrocchi). Carlyle reads *scoscio* ("precipice"); Oelsner brackets "[as regards dismounting]". Shared by `el/` and `eo/`.

### Commentary (`17.md`)

#### Line ranges and gaps

- **§6 `lines 67-72` / §7 `lines 73-96` (minor overlap)**: §6 discusses the Paduan's tongue gesture (ll. 74–75, in §7's range).

#### Consistent with the references

- Classical vs. Dantean Geryon, Tartars/Turks and Arachne, beaver lore, usury as violence against art (Canto 11), Gianfigliazzi (blue lion on yellow), Ubriachi (white goose on red), Reginaldo degli Scrovegni (blue sow on white; Enrico and Giotto's chapel), Vitaliano (noting uncertain identification), Gianni Buiamonte de' Becchi (modern family name; references say *de' Bicci*), Phaethon and Milky Way, Icarus, falconry simile.

#### Priority

1. Unify pronouns for Geryon (`he`/`his` or `it`/`its` throughout `17.txt`).

### Status (2026-12-24)

Applied to the commentary:
- ranges of §§6–7 (67–75, 76–96)

Still open:
- the pronouns for Geryon and l. 130 (`verse/` is not changed)

## Canto 18

References:
- Carlyle: [texts/en/024-canto-18.md](../../../texts/en/024-canto-18.md)
- Oelsner: [texts/en-oelsner/019-canto-18.md](../../../texts/en-oelsner/019-canto-18.md)

Targets:
- [verse/en/it/inferno/18.txt](../../../verse/en/it/inferno/18.txt)
- [commentary/en/inferno/18.md](18.md)

### Translation (`18.txt`)

#### Issues

No major errors found.

- **ll. 82–83 `"And the good master, without my asking, / he said to me:"`**: redundant `he`. Minor.
- **ll. 134–135**: nested double quotes inside double quotes (`"Have I thanks ..."` inside Virgil's speech). Minor.

#### Variant readings (no problem; recorded for reference)

- l. 55 "Ghisolabella": Petrocchi joins it as one name (references: *la Ghisola bella*). Shared by `el/` and `eo/`.
- l. 66 "women to coin money from": *femmine da conio* (matches Carlyle/Oelsner; modern scholarship also debates *coniare* = "to deceive/dupe"). Shared by `el/` and `eo/`.
- l. 104 "snorting with their muzzles": *col muso scuffa* (Petrocchi; references read *sbuffa*). Shared by `el/` and `eo/`.

### Commentary (`18.md`)

#### Line ranges and gaps

All line ranges (`1-9` through `127-136`) are clean and contiguous.

#### Consistent with the references

- Malebolge geography (ten ditches, bridges, central well), 1300 Jubilee traffic on Ponte Sant'Angelo, panders and seducers, Venedico Caccianemico (noting modern dating of his death in 1302), *salse* pun, Ghisolabella and Obizzo II d'Este, Bologna (*sipa*, Savena and Reno), Jason (Golden Fleece, Lemnos/Hypsipyle/Thoas, Medea), flatterers in excrement, Alessio Interminei/Interminelli of Lucca, Thais (accurately noting Terence's *Eunuchus* / Gnatho and Cicero's *De Amicitia*).

#### Priority

No urgent issues.

### Status (2026-12-24)

Nothing in the commentary needed a fix.

Still open:
- ll. 82–83 and 134–135 (minor; `verse/` is not changed)

## Canto 19

References:
- Carlyle: [texts/en/025-canto-19.md](../../../texts/en/025-canto-19.md)
- Oelsner: [texts/en-oelsner/020-canto-19.md](../../../texts/en-oelsner/020-canto-19.md)

Targets:
- [verse/en/it/inferno/19.txt](../../../verse/en/it/inferno/19.txt)
- [commentary/en/inferno/19.md](19.md)

### Translation (`19.txt`)

#### Issues

No major errors found.

- **l. 93**: nested double quotes (`“Follow me”`) inside Dante's speech (unlike l. 62 which uses single quotes). Minor.

#### Variant readings (no problem; recorded for reference)

- l. 94 "took from Matthias": *tolsero* (Petrocchi). Both references read *chiesero* ("asked"). Shared by `el/` and `eo/`.
- ll. 130–131 "gently ... / gently, on the rugged and steep crag": treats the second *soave* adverbially (like Oelsner/modern editions; Carlyle takes it as an adjective modifying *carco*), though `on` reads *per* spatially whereas `el/` and `eo/` follow the common modern reading *per* = "because of".

### Commentary (`19.md`)

#### Line ranges and gaps

All line ranges (`1-6` through `115-133`) are clean and contiguous.

- **§8 minor omission (shared with `el/` and `eo/`)**: does not gloss l. 99 ("bold against Charles" — Charles I of Anjou, the Sicilian Vespers / John of Procida / Palaeologus bribe or tithes, annotated in both references).

#### Consistent with the references

- Simon Magus (*Acts* 8), Baptistery of San Giovanni and Dante's rescue incident, *propagginare* execution, Boniface VIII (d. 1303, Celestine V), Nicholas III (Orsini, 1277–1280; note Carlyle has an error "1281", Oelsner has the correct "1280"), Clement V (1305–1314, Avignon, Philip IV of France), Jason in 2 Maccabees 4, Peter's keys and Matthias (*Acts* 1), Revelation 17 (seven heads / ten horns), Donation of Constantine (noting Lorenzo Valla's exposure of the forgery).

#### Priority

1. Optionally add a brief gloss on Charles I of Anjou (l. 99) in §8.

### Status (2026-12-24)

Applied to the commentary:
- added: Charles of Anjou, l. 99 (§8)

Still open:
- l. 93 (minor; `verse/` is not changed)

## Canto 20

References:
- Carlyle: [texts/en/026-canto-20.md](../../../texts/en/026-canto-20.md)
- Oelsner: [texts/en-oelsner/021-canto-20.md](../../../texts/en-oelsner/021-canto-20.md)

Targets:
- [verse/en/it/inferno/20.txt](../../../verse/en/it/inferno/20.txt)
- [commentary/en/inferno/20.md](20.md)

### Translation (`20.txt`)

#### Issues

No major errors found.

- **ll. 124–126 `"for already it occupies the boundary / ... / below Seville, Cain and the thorns;"`**: very literal delayed subject with anticipatory `it`. Minor.

#### Variant readings (no problem; recorded for reference)

- l. 30 "brings compassion to the divine judgment": *passion comporta* (Petrocchi) / *compassion porta* (Oelsner). Shared by `el/` and `eo/`. (Note: `el/` and `eo/` split the *pietà* pun in l. 28 into two words, while `en/` keeps "pity" and explains the pun in commentary §3.)
- l. 65 "between Garda and Val Camonica and Pennino": *tra Garda e Val Camonica e Pennino* (Petrocchi). Carlyle/Oelsner take *Pennino*/*Apennino* as subject of *si bagna*. Shared by `el/` and `eo/`.
- l. 78 "Governolo": modern name for *Governo* (Carlyle/Oelsner). Shared by `el/` and `eo/`.

### Commentary (`20.md`)

#### Line ranges and gaps

All line ranges (`1-9` through `124-130`) are clean and contiguous.

- **Minor note (shared with `el/` and `eo/`)**: does not mention the famous contradiction with *Purgatorio* XXII.113, where Manto ("the daughter of Tiresias") is placed in Limbo (noted by Oelsner). Not required in an Inferno-only commentary, but worth noting.
- **Style note**: uses Arabic numeral `Canto 20` in the title (earlier `en/` commentaries used Roman numerals `XVI`–`XIX`).

#### Consistent with the references

- Litany processions, *pietà* pun, Amphiaraus (*Thebaid*), Tiresias (*Metam.* iii), Aruns (Lucan's *Pharsalia*, Luni/Carrara), Manto and Mantua's geography (Benaco/Lake Garda, Peschiera, Mincio, Governolo, Po) and revision of *Aeneid* x, Alberto da Casalodi and Pinamonte dei Bonacolsi (1272), Eurypylus and *Aeneid* ii discrepancy, Michael Scot, Guido Bonatti, Asdente of Parma, anonymous witches, Cain and the thorns (setting full moon below Seville).

#### Priority

No urgent issues.

### Status (2026-12-24)

Applied to the commentary:
- the title writes "Canto XX", as the others do

Not applied:
- Manto in *Purgatorio* xxii. 113 (not required)

Still open:
- ll. 124–126 (minor; `verse/` is not changed)

## Canto 21

References:
- Carlyle: [texts/en/027-canto-21.md](../../../texts/en/027-canto-21.md)
- Oelsner: [texts/en-oelsner/022-canto-21.md](../../../texts/en-oelsner/022-canto-21.md)

Targets:
- [verse/en/it/inferno/21.txt](../../../verse/en/it/inferno/21.txt)
- [commentary/en/inferno/21.md](21.md)

### Translation (`21.txt`)

#### Issues

No major errors found.

- **ll. 47–48 `"but the demons who had the bridge for cover, / they shouted:"`**: redundant `they`. Minor.
- **ll. 52–53 `"Then they bit into him..., / they said:"`**: comma splice. Minor.

#### Variant readings (no problem; recorded for reference)

- l. 40 "which is well supplied with them": *che n'è ben fornita* (Carlyle / Petrocchi; Oelsner reads *ch'i' n'ho ben fornita*). Shared by `el/` and `eo/`.
- l. 46 "coated": *convolto* (modern scholarship debates "rolled/coated in pitch" vs. "doubled up/arched back", which `el/` and `eo/` adopt).
- l. 135 "for the suffering boiled ones": *per li lessi dolenti* (both references / Petrocchi). Shared by `el/` and `eo/`.
- l. 139 "of his arse": direct rendering of *del cul* (both references bowdlerize it as "of his —"). Shared by `el/` and `eo/`.

### Commentary (`21.md`)

#### Line ranges and gaps

All line ranges (`1-3` through `124-139`) are clean and contiguous.

- Minor note: does not mention Buti's traditional identification of the Lucchese elder as Martino Bottaio (noted in both references; §4 rightly notes he is not securely identified by the text).

#### Consistent with the references

- Venetian Arsenal, barrators and Dante's 1302 exile charges, Santa Zita (Lucca), Bonturo Dati, *Volto Santo* and Serchio, Caprona (1289), Malacoda's lie and 1,266-year Crucifixion earthquake dating (1300 / Holy Saturday), the ten Malebranche, Barbariccia's trumpet.

#### Priority

No urgent issues.

### Status (2026-12-24)

Nothing in the commentary needed a fix.

Not applied:
- Martino Bottaio for the elder of Lucca (minor)

Still open:
- ll. 47–48 and 52–53 (minor; `verse/` is not changed)

## Canto 22

References:
- Carlyle: [texts/en/028-canto-22.md](../../../texts/en/028-canto-22.md)
- Oelsner: [texts/en-oelsner/023-canto-22.md](../../../texts/en-oelsner/023-canto-22.md)

Targets:
- [verse/en/it/inferno/22.txt](../../../verse/en/it/inferno/22.txt)
- [commentary/en/inferno/22.md](22.md)

### Translation (`22.txt`)

#### Issues

No major errors found.

- **l. 10 `"Nor ever with so strange a shawm"`**: capital `Nor` immediately after a semicolon at the end of l. 9 (`foreign ones;`). Minor typo.
- **ll. 40–41 `"set on him / your great claws upon the back"`**: slightly redundant `on him ... upon the back`. Minor.

#### Variant readings (no problem; recorded for reference)

- l. 123 "from their commander": *dal proposto lor* taken as Barbariccia ("their captain/marshal", modern consensus; both references render "from their purpose"). Shared by `el/` and `eo/`.
- l. 124 "stung with guilt": *di colpa fu compunto* (Oelsner / Petrocchi; Carlyle reads *di colpo*). Shared by `el/` and `eo/`.

### Commentary (`22.md`)

#### Line ranges and gaps

All line ranges (`1-12` through `133-151`) are clean and contiguous.

#### Consistent with the references

- Campaldino (1289) and Aretines, Barbariccia's "shawm", dolphins and frogs, Ciampolo (noting the name is traditional, not in Dante's text), King Theobald II of Navarre (1253–1270), *famiglia* = royal household, Friar Gomita of Gallura (Nino Visconti), Michel Zanche of Logudoro, Cagnazzo/Alichino/Calcabrina, duck and falcon.

#### Priority

1. Fix capitalization in l. 10 (`Nor` → `nor`).

### Status (2026-12-24)

Applied to the commentary:
- the title writes "Canto XXII", as the others do

Still open:
- l. 10 "Nor" and ll. 40–41 (`verse/` is not changed)

## Canto 23

References:
- Carlyle: [texts/en/029-canto-23.md](../../../texts/en/029-canto-23.md)
- Oelsner: [texts/en-oelsner/024-canto-23.md](../../../texts/en-oelsner/024-canto-23.md)

Targets:
- [verse/en/it/inferno/23.txt](../../../verse/en/it/inferno/23.txt)
- [commentary/en/inferno/23.md](23.md)

### Translation (`23.txt`)

#### Issues

- **l. 141 "over there"**: the base text reads *di qua* ("here, on this side"); both references read *di là* ("yonder"). The translation follows the references, not its base text. Shared by `el/`; `eo/` has «ĉi-flanke».

#### Variant readings (no problem; recorded for reference)

- l. 63 "at Cluny": *Clugnì* (Petrocchi). Both references read *Cologna* ("Cologne"). Shared by `el/` and `eo/`.
- l. 109 "your sufferings": *i vostri mali* (ambiguous between "your evils", as in both references, and "your sufferings/woes", adopted by `en/`, `el/`, and `eo/`).

### Commentary (`23.md`)

#### Line ranges and gaps

All line ranges (`1-6` through `139-148`) are clean and contiguous.

#### Consistent with the references

- Friars Minor, Aesop's frog and mouse fable, lead-backed glass mirror, maternal rescue, gilded lead cloaks (Cluny, Frederick II legend), Catalano dei Malavolti and Loderingo degli Andalò (Jovial Friars, 1266 *podestà*, Gardingo / Uberti), Caiaphas (*John* xi. 50) and Annas, broken bridge from Christ's earthquake, Malacoda's lie exposed (*John* viii. 44).

#### Priority

1. Decide l. 141: "here" / "on this side", following the base text.

### Status (2026-12-24)

Nothing in the commentary needed a fix.

Still open:
- l. 141 "over there" for the *di qua* of the base text (`verse/` is not changed)

## Canto 24

References:
- Carlyle: [texts/en/030-canto-24.md](../../../texts/en/030-canto-24.md)
- Oelsner: [texts/en-oelsner/025-canto-24.md](../../../texts/en-oelsner/025-canto-24.md)

Targets:
- [verse/en/it/inferno/24.txt](../../../verse/en/it/inferno/24.txt)
- [commentary/en/inferno/24.md](24.md)

### Translation (`24.txt`)

#### Issues

- **ll. 6–7 punctuation typo**: `but the temper of its pen lasts only a little. / the little peasant whose provisions fail,` — stray period at the end of l. 6 before lowercase continuation (should be a comma).

#### Variant readings (no problem; recorded for reference)

- l. 70 "my keen eyes": *li occhi vivi* (`el/` agrees; both references and `eo/` translate "living eyes").
- l. 104 "the dust": *la polver* (Oelsner / Petrocchi; Carlyle reads *la cener*). Shared by `el/` and `eo/`.
- l. 119 "O power of God": *O potenza di Dio* (Oelsner / Petrocchi; Carlyle reads *O Giustizia di Dio*). Shared by `el/` and `eo/`.

### Commentary (`24.md`)

#### Line ranges and gaps

All line ranges (`1-18` through `142-151`) are clean and contiguous.

#### Consistent with the references

- Aquarius / hoar-frost simile, Malebolge sloping toward the central well, Virgil's exhortation on fame and "longer stair", Lucan's Libyan serpents (*Pharsalia* ix), heliotrope stone, phoenix (*Metam.* xv), seizure/epilepsy simile, Vanni Fucci of Pistoia (sacristy theft 1292–93, false accusation), White/Black Guelfs (1301–1302), Moroello Malaspina and *Campo Picen*.

#### Priority

1. Fix the stray period in l. 6.

### Status (2026-12-24)

Nothing in the commentary needed a fix.

Still open:
- the stop of l. 6 (`verse/` is not changed)

## Canto 25

References:
- Carlyle: [texts/en/031-canto-25.md](../../../texts/en/031-canto-25.md)
- Oelsner: [texts/en-oelsner/026-canto-25.md](../../../texts/en-oelsner/026-canto-25.md)

Targets:
- [verse/en/it/inferno/25.txt](../../../verse/en/it/inferno/25.txt)
- [commentary/en/inferno/25.md](25.md)

### Translation (`25.txt`)

#### Issues

- **ll. 1–2 `"At the end of his words the thief / he raised his hands"`**: redundant `he`.

#### Variant readings (no problem; recorded for reference)

- l. 144 "the pen": *la penna abborra* (Oelsner / Petrocchi; Carlyle reads *la lingua*). Shared by `el/` and `eo/`.

### Commentary (`25.md`)

#### Line ranges and gaps

All line ranges (`1-6` through `142-151`) are clean and contiguous.

#### Consistent with the references

- Vanni Fucci's *fiche*, Pistoia and Catiline legend, Capaneus, Cacus (*Aen.* viii, noting Dante turns him into a centaur), Cianfa Donati and Agnello Brunelleschi, Lucan (Sabellus and Nasidius) and Ovid (Cadmus and Arethusa), Buoso (noting disputed family: Abati vs. Donati), Puccio Sciancato, Francesco de' Cavalcanti and Gaville.

#### Priority

1. Remove redundant `he` in l. 2.

### Status (2026-12-24)

Applied to the commentary:
- the title writes "Canto XXV", as the others do

Still open:
- l. 2 "he" (`verse/` is not changed)

## Canto 26

References:
- Carlyle: [texts/en/032-canto-26.md](../../../texts/en/032-canto-26.md)
- Oelsner: [texts/en-oelsner/027-canto-26.md](../../../texts/en-oelsner/027-canto-26.md)

Targets:
- [verse/en/it/inferno/26.txt](../../../verse/en/it/inferno/26.txt)
- [commentary/en/inferno/26.md](26.md)

### Translation (`26.txt`)

#### Issues

No major errors found.

- **ll. 55–56 `"Within there is tormented / Ulysses and Diomedes,"`**: singular verb `is` with plural subject. Minor.

#### Variant readings (no problem; recorded for reference)

- l. 115 "of our senses": *de' nostri sensi* (Petrocchi; both references read *vostri*). Shared by `el/` and `eo/`.
- ll. 127–128 "All the stars ... / I saw at night": takes Ulysses ("I") as subject and *la notte* adverbially (both references take *la notte* as subject). Both readings are standard. Shared by `el/` and `eo/`.

### Commentary (`26.md`)

#### Line ranges and gaps

All line ranges (`1-3` through `127-142`) are clean and contiguous.

#### Consistent with the references

- Invective against Florence, morning dreams, Prato, Elisha and Elijah (*2 Kings* ii), Eteocles and Polynices (*Thebaid* xii), Ulysses and Diomedes (Trojan Horse, Deidamia/Achilles, Palladium), Virgil mediating for Greeks (noting Dante did not read Homer directly), Circe and Gaeta, Pillars of Hercules, *orazion picciola*, crossing the equator, Mount Purgatory and shipwreck.

#### Priority

1. Fix verb agreement in l. 55.

### Status (2026-12-24)

Applied to the commentary:
- the title writes "Canto XXVI", as the others do

Still open:
- ll. 55–56 "is" (`verse/` is not changed)

## Canto 27

References:
- Carlyle: [texts/en/033-canto-27.md](../../../texts/en/033-canto-27.md)
- Oelsner: [texts/en-oelsner/028-canto-27.md](../../../texts/en-oelsner/028-canto-27.md)

Targets:
- [verse/en/it/inferno/27.txt](../../../verse/en/it/inferno/27.txt)
- [commentary/en/inferno/27.md](27.md)

### Translation (`27.txt`)

#### Issues

- **Mismatched quotation marks (four places)**:
  - ll. 100–105: opens Boniface's speech with single quote `‘Let your heart` and closes with double quote `hold dear”.`.
  - ll. 108–111: opens Guido's reply with `‘Father,` and closes with `lofty throne”.`.
  - ll. 114–120: opens the cherub's speech with `‘Do not take him:` and closes with `permit it”.`.
  - l. 127: uses double quotes `“This is one... fire”;` nested inside Guido's double-quoted speech.
- **ll. 36–37 capitalization typo**: `down there, / Your Romagna` — capital `Your` after a comma (same in `el/` and `eo/`).

#### Variant readings (no problem; recorded for reference)

- l. 117 "at his heels": idiomatic rendering of *a' crini* ("by his hair", as in both references, `el/`, and `eo/`).

### Commentary (`27.md`)

#### Line ranges and gaps

All line ranges (`1-15` through `130-136`) are clean and contiguous.

#### Consistent with the references

- Sicilian bull (Phalaris and Perillus), Romagna in 1300 (Polenta/Ravenna/Cervia, Forlì/Ordelaffi, Malatesta/Verrucchio/Montagna, Maghinardo Pagani/Faenza/Imola, Cesena), Guido da Montefeltro (Franciscan 1296, d. 1298), Boniface VIII and Colonna / Palestrina (1298, noting Guido's secret counsel is not independently verified), Constantine and Sylvester on Soracte, Celestine V, St. Francis vs. black cherub's logic, Minos (8 turns = 8th circle).

#### Priority

1. Fix the mismatched quotation marks (ll. 100–127) and capitalization in l. 37.

### Status (2026-12-24)

Nothing in the commentary needed a fix.

Still open:
- the quotation marks of ll. 100–127 and l. 37 "Your" (`verse/` is not changed)

## Canto 28

### References
- `texts/en/034-canto-28.md` (Carlyle)
- `texts/en-oelsner/029-canto-28.md` (Oelsner / Temple Classics)

### Targets
- `verse/en/it/inferno/28.txt`
- `commentary/en/inferno/28.md`

### 1. Issues in `verse/en/it/inferno/28.txt`
- **l. 107 — nested quotation marks**: Uses nested double quotes (`“A thing done has an end”`) inside Mosca's double-quoted speech; single quotes are standard for nested quotations in English.

### 2. Issues in `commentary/en/inferno/28.md`
- No factual or structural errors found. Section line ranges (`1-6` through `127-142`) are contiguous and all quoted lines fall within their section ranges.

### 3. Textual variants and shared points (not errors)
- **l. 10 (*per li Troiani*)**: Follows Petrocchi/Oelsner (*Troiani*) rather than Carlyle (*per li Romani*). All three translations follow *Troiani* and all three commentaries explain the Trojan ancestry of the Romans.
- **l. 135 (*al re giovane*)**: Follows the standard reading referring to Henry the Young King (son of Henry II of England).
- **Muhammad and Ali**: All three commentaries handle the depiction with appropriate historical nuance, noting that it reflects medieval Latin Christian polemic rather than accurate Islamic history.

### 4. Points consistent with the references
- Accurately covers Livy and Cannae, Robert Guiscard, Ceprano / Benevento (1266), Tagliacozzo / Alardo (1268), Muhammad and Ali, Fra Dolcino (1307), Pier da Medicina, Guido del Cassero and Angiolello / Malatestino / Cattolica / Focara, Curio (Lucan), Mosca dei Lamberti / Buondelmonte (1215), and Bertran de Born / the Young King / Ahithophel / *contrapasso*.

### 5. Priority list
- **Low**: Change nested double quotes in `28.txt` l. 107 to single quotes.

### Status (2026-12-24)

Nothing in the commentary needed a fix.

Still open:
- the nested quotes of l. 107 (`verse/` is not changed)

## Canto 29

### References
- `texts/en/035-canto-29.md` (Carlyle)
- `texts/en-oelsner/030-canto-29.md` (Oelsner / Temple Classics)

### Targets
- `verse/en/it/inferno/29.txt`
- `commentary/en/inferno/29.md`

### 1. Issues in `verse/en/it/inferno/29.txt`
- No errors found.

### 2. Issues in `commentary/en/inferno/29.md`
- **§1 (`lines 1-12`) — time-of-day error**: States that l. 10 (*già è la luna sotto i nostri piedi*, "the moon is already beneath our feet") places the travelers on "Holy Saturday **morning**." Both Carlyle ("past mid-day") and Oelsner ("about one o'clock on the Saturday afternoon") place this in the early afternoon (~1 PM), since the full moon that had set at dawn (Canto 20) is now at the nadir beneath their feet.
- Section line ranges (`1-12` through `130-139`) are contiguous and all quoted lines fall within their section ranges.

### 3. Textual variants and shared points (not errors)
- **l. 131 (*la gran fonda*)**: The base text reads *fonda* (land, estate; also explained as "purse"), and all three translations follow it (`his great fortune`, `τη μεγάλη περιουσία του`, `la grandan havaĵon`). Both references read *fronda* ("woodland/forest").

### 4. Points consistent with the references
- Accurately covers Geri del Bello (and Sacchetti's account), Valdichiana / Maremma / Sardinia, the plague of Aegina (Ovid, *Metamorphoses* VII), Griffolino d'Arezzo and Albero of Siena, the Sienese *brigata spendereccia* (Stricca, Niccolò, Caccia d'Asciano, Abbagliato), and Capocchio (burned in 1293, "good ape of nature").

### 5. Priority list
- **High**: Correct "Holy Saturday morning" to early afternoon (~1 PM) in `29.md` §1.

### Status (2026-12-24)

Applied to the commentary:
- the hour of l. 10: early afternoon, not morning (§1)

## Canto 30

### References
- `texts/en/036-canto-30.md` (Carlyle)
- `texts/en-oelsner/031-canto-30.md` (Oelsner / Temple Classics)

### Targets
- `verse/en/it/inferno/30.txt`
- `commentary/en/inferno/30.md`

### 1. Issues in `verse/en/it/inferno/30.txt`
- **l. 67 — redundant pronoun**: `The little streams ... / they are always before me` (minor; Italianate resumptive pronoun).

### 2. Issues in `commentary/en/inferno/30.md`
- **§6 (`lines 70-75`) — quote outside section range**: Quotes ll. 88–90 (`<!-- quote it 88-90 verse=en/it -->`), which fall in §8 (`lines 85-99`).

### 3. Textual variants and shared points (not errors)
- **l. 6 (*andar carcata*)**: Follows Petrocchi/Oelsner rather than Carlyle (*venir*).
- **l. 25 (*in due ombre*)**: Follows Petrocchi/Oelsner rather than Carlyle (*due ombre*).
- **l. 125 (*per tuo mal*)**: Follows Petrocchi ("to your own harm") rather than Carlyle/Oelsner (*per dir mal* / *per mal dir*, "to speak ill").
- ***Fonte Branda***: All three commentaries note the scholarly debate over whether this refers to the famous fountain in Siena or the smaller spring near Romena.

### 4. Points consistent with the references
- Accurately covers Athamas / Ino / Learchus, Hecuba / Polyxena / Polydorus, Gianni Schicchi and Buoso Donati, Myrrha, Master Adam of Brescia (Romena, the Counts Guidi, three carats of alloy, burned in 1281), Potiphar's wife and Sinon, the mirror of Narcissus, and Virgil's rebuke.

### 5. Priority list
- **Medium**: Resolve the out-of-range quote (ll. 88–90) in `30.md` §6 (`lines 70-75`).
- **Low**: Optionally drop redundant `they` in `30.txt` l. 67.

### Status (2026-12-24)

Applied to the commentary:
- §6 now says that ll. 88–90 come a little later (the quote refers forward to §8)

Still open:
- l. 67 "they" (minor; `verse/` is not changed)

## Canto 31

### References
- `texts/en/037-canto-31.md` (Carlyle)
- `texts/en-oelsner/032-canto-31.md` (Oelsner / Temple Classics)

### Targets
- `verse/en/it/inferno/31.txt`
- `commentary/en/inferno/31.md`

### 1. Issues in `verse/en/it/inferno/31.txt`
- **ll. 42–44 — awkward syntax**: `so the bank that surrounds the pit / they towered above with half their bodies, / the horrible giants` (very literal Italianate word order).
- **l. 132 — awkward preposition**: `stretched out his hands and took my leader, / with which Hercules once felt a mighty grip` (`with which` for *ond'* is slightly unidiomatic; "from which Hercules once felt a mighty grip" is clearer).

### 2. Issues in `commentary/en/inferno/31.md`
- No factual or structural errors found. Section line ranges (`1-6` through `142-145`) are contiguous and all quoted lines fall within their section ranges.

### 3. Textual variants and shared points (not errors)
- **l. 19 (*volta la testa*)**: Follows Petrocchi/Oelsner ("head turned") rather than Carlyle (*alta la testa*, "head held high").
- **l. 39 (*cresce' mi paura*)**: Follows Petrocchi/Oelsner ("my fear grew") rather than Carlyle (*giungemi paura*, "fear comes over me").
- **l. 67 (*Raphèl maì amècche zabì almi*)**: Follows Petrocchi's spelling rather than Carlyle/Oelsner (*Rafel mai amech zabi almi*).
- **l. 136 (*Garisenda*)**: Follows the modern/Petrocchi form rather than Carlyle/Oelsner (*Carisenda*).

### 4. Points consistent with the references
- Accurately covers Achilles' spear / Telephus, Roland at Roncevaux, Monteriggioni, elephants and whales / *argomento della mente*, Nimrod and the Tower of Babel, Ephialtes and Briareus, Antaeus (Lucan, Scipio and Hannibal, Hercules), the Garisenda tower, and Lucifer with Judas.

### 5. Priority list
- **Low**: Smooth `with which` in `31.txt` l. 132 (and optionally ll. 42–44).

### Status (2026-12-24)

Nothing in the commentary needed a fix.

Still open:
- ll. 42–44 and 132 (minor; `verse/` is not changed)

## Canto 32

### References
- `texts/en/038-canto-32.md` (Carlyle)
- `texts/en-oelsner/033-canto-32.md` (Oelsner / Temple Classics)

### Targets
- `verse/en/it/inferno/32.txt`
- `commentary/en/inferno/32.md`

### 1. Issues in `verse/en/it/inferno/32.txt`
- No errors found.

### 2. Issues in `commentary/en/inferno/32.md`
- No factual or structural errors found. Section line ranges (`1-9` through `124-139`) are contiguous and all quoted lines fall within their section ranges.

### 3. Textual variants and shared points (not errors)
- **l. 28 (*Tambernicchi*)**, **l. 68 (*Camiscion*)**, **l. 119 (*Beccheria*)**, **l. 122 (*Tebaldello*)**: Follow Petrocchi spellings rather than Carlyle (*Tabernicch*, *Camiccion*, *Beccaria*, *Tribaldello*).
- **l. 70 (*visi cagnazzi*)**: `en/` and `el/` render as "doglike" (`doglike faces`, `πρόσωπα σκυλίσια`), while `eo/` renders as "dark blue" (`malhelbluajn vizaĝojn`); both are established scholarly readings of *cagnazzi*.
- **l. 90 (*se fossi vivo*)**: Italian *fossi* is ambiguous between 1st and 2nd person singular. Carlyle, Oelsner, `en/`, and `el/` read 2nd person ("if you were alive"), which pairs naturally with Dante's reply *"Vivo son io"* (l. 91); `eo/` reads 1st person ("if I were alive").

### 4. Points consistent with the references
- Accurately covers Amphion and Thebes, Cocytus, Caina, the Alberti brothers (Bisenzio), Mordred, Focaccia, Sassol Mascheroni, Camiscion and Carlino de' Pazzi (1302), Antenora / Antenor, Montaperti (1260) and Bocca degli Abati, Buoso da Duera (1265), Beccheria, Gianni de' Soldanieri, Ganelon, Tebaldello (1280), Ugolino and Ruggieri, and Tydeus and Menalippus (Statius).

### 5. Priority list
- No urgent issues.

### Status (2026-12-24)

Nothing in the commentary needed a fix.

## Canto 33

### References
- `texts/en/039-canto-33.md` (Carlyle)
- `texts/en-oelsner/034-canto-33.md` (Oelsner / Temple Classics)

### Targets
- `verse/en/it/inferno/33.txt`
- `commentary/en/inferno/33.md`

### 1. Issues in `verse/en/it/inferno/33.txt`
- **ll. 51, 61–63, 69 — nested quotation marks**: Uses double quotes inside Ugolino's double-quoted speech (`“You look so, father! What is wrong?”`, `“Father, ... strip it away.”`, `“My father, why do you not help me?”`); single quotes are standard for nested quotations in English.

### 2. Issues in `commentary/en/inferno/33.md`
- No factual or structural errors found. Section line ranges (`1-9` through `133-157`) are contiguous and all quoted lines fall within their section ranges.

### 3. Textual variants and shared points (not errors)
- **l. 46 (*chiavar*)**: All three translations follow the modern consensus "nail shut" (from *chiavo*, "nail") rather than Carlyle/Oelsner "locked up" (from *chiave*, "key").
- **l. 74 (*due dì*)**: Follows Petrocchi/Oelsner ("two days") rather than Carlyle (*tre dì*, "three days").
- **l. 75 (*più che 'l dolor, poté 'l digiuno*)**: All three commentaries present both the primary reading (starvation killed him) and the darker ambiguity (cannibalism), while noting that the text does not confirm cannibalism.
- **l. 82 (*Capraia*)** and **l. 89 (*Uguiccione*)**: Follow Petrocchi spellings rather than Oelsner (*Caprara*, *Uguccione*).

### 4. Points consistent with the references
- Accurately covers Ugolino della Gherardesca and Archbishop Ruggieri (1288–1289), Monte Pisano, Gualandi / Sismondi / Lanfranchi, the Muda / Tower of Hunger, the two sons and two grandsons, Pisa as a "new Thebes," Capraia and Gorgona, Tolomea (1 Maccabees 16), Fra Alberigo (1285, Jovial Friars, "date for a fig"), Atropos, Branca Doria and Michele Zanche, Dante's evasive promise and refusal, and the invective against Genoa.

### 5. Priority list
- **Low**: Change nested double quotes in `33.txt` ll. 51, 61–63, 69 to single quotes.

### Status (2026-12-24)

Applied to the commentary:
- the title writes "Canto XXXIII", as the others do

Still open:
- the nested quotes of ll. 51, 61–63 and 69 (`verse/` is not changed)

## Canto 34

### References
- `texts/en/040-canto-34.md` (Carlyle)
- `texts/en-oelsner/035-canto-34.md` (Oelsner / Temple Classics)

### Targets
- `verse/en/it/inferno/34.txt`
- `commentary/en/inferno/34.md`

### 1. Issues in `verse/en/it/inferno/34.txt`
- **ll. 113–114 — reversed subject and object (shared across all three languages)**: Renders *opposto a quel che la gran secca / coverchia* as `opposite to that which the great dry land / covers`. In Italian, *quel* (the northern celestial hemisphere) is the subject of *coverchia* ("canopies/covers"), and *la gran secca* ("the great dry land") is the direct object — as both Carlyle and Oelsner translate ("opposed to that which canopies the great dry land"), which also matches *sotto 'l cui colmo* ("beneath whose zenith") in the next clause.
- **ll. 78–79 — redundant pronoun**: `my guide, with effort and with anguish, / he turned his head` (minor).

### 2. Issues in `commentary/en/inferno/34.md`
- No factual or structural errors found. Section line ranges (`1-3` through `133-139`) are contiguous and all quoted lines fall within their section ranges.

### 3. Textual variants and shared points (not errors)
- **l. 1 (*Vexilla regis prodeunt inferni*)**: Carlyle and Oelsner retain the Latin line untranslated in the verse text; all three AI translations render it into the target language while their commentaries quote and discuss the Latin hymn by Venantius Fortunatus.
- **l. 96 (*a mezza terza*)**: Carlyle interprets this as ~9:00 AM (citing *Convivio* IV.23), whereas Oelsner gives 7:30 AM (halfway between 6 and 9 AM). `en/` renders literally (`halfway to the third hour`), `el/` renders explicitly as 7:30 AM (`εφτάμισι το πρωί`), and `eo/` renders as the middle of the first three-hour morning period (`la mezo de la unua matena hortrio`).
- **l. 130 (*un ruscelletto*)**: Carlyle and Oelsner identify the stream as Lethe; `en/34.md` §9 appropriately notes that commentators often link it to Lethe though Canto 34 does not name it explicitly.

### 4. Points consistent with the references
- Accurately covers Venantius Fortunatus's hymn, Judecca, Dis / Lucifer's proportions, three faces (parody of the Trinity), six batlike wings freezing Cocytus, Judas, Brutus, and Cassius (Church and Empire), climbing down and turning at the center of gravity, spherical Earth cosmology, the fall of Lucifer and formation of Purgatory, the hidden stream, and *stelle* closing all three canticles.

### 5. Priority list
- **Medium**: Correct the reversed subject/object in `34.txt` ll. 113–114 ("that which canopies/covers the great dry land").
- **Low**: Drop redundant `he` in `34.txt` l. 79.

### Status (2026-12-24)

Nothing in the commentary needed a fix.

Still open:
- ll. 113–114, the reversed subject and object (`verse/` is not changed; the commentary does not quote or paraphrase these lines)
- l. 79 "he" (minor)
