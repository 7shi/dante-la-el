# Review Memo

Review notes on the AI-generated translation (`verse/en/it/paradiso/*.txt`) and commentary (`commentary/en/paradiso/*.md`), checked against an older scholarly edition, the Temple Classics *Paradiso* (Wicksteed's translation, Oelsner's text, notes by both). The commentary was fixed by them on 2026-12-25: each canto ends with a status of what was applied to it and what is still open. The translation (`verse/`) has not been changed. The findings describe the text before the fixes, with its section ranges.

Note: the reference edition is 100+ years old, so scholarly consensus may have shifted. A difference from it is not necessarily an error.

Base text: the translations are made from the Italian of [dante-corpus](https://github.com/7shi/dante-corpus) (Project Gutenberg ebook 1000), not from the text printed in the reference. Where the readings differ (see [glossary/variants.tsv](../../../glossary/variants.tsv)), the translation is judged by the base text. Punctuation that comes from the base text (`?».`, a lowercase letter after `?` or `!` within a sentence) is not listed as an error.

## Cross-canto points

Points that run through the whole canticle. They are matters of consistency, not errors of single lines, and mostly not repeated in the sections of the cantos.

Shared by the three languages:

- **Latin and Hebrew**: nearly all the Latin of the base text is translated in the verse, so that the change of language is lost, and with it Dante's way of quoting: 3:121–122 (*Ave Maria*), 7:1–3 (*Osanna, sanctus Deus sabaòth …*), 12:93, 13:100, 15:28–30 (*O sanguis meus …*), 18:91–93 (*DILIGITE IUSTITIAM …*), 20:94 (*Regnum celorum*), 25:98 (*Sperent in te*), 29:15 (*Subsisto*), 32:12 (*Miserere mei*), 32:59, 32:95. The commentaries then speak of a Latin that the reader does not see. In 18:91–93 this is more than a matter of style, since the letters themselves are counted and shaped (see Canto 18). The practice is not uniform: `en/` keeps 23:128 (*Regina celi*), `eo/` keeps 25:98. As with *Purgatorio*, one decision for the canticle would help.
- **The name of the ninth heaven**: `en/` has "Primum Mobile" throughout. The commentaries of `el/` and `eo/` often call it "the First Mover", which is God. See their memos.
- **Line ranges**: all ranges are contiguous, but the discussion often runs a terzina or two past the end of its range. The better boundaries are given in the cantos.

`en/` only:

- **Closing quotation marks**: the full stop or comma stands outside the marks in some cantos (mostly 5, 8, 9, 17–19, 24, 26–28, 30), as in the base text, and inside in others (mostly 2–4, 21–23, 25, 31). Both occur in 7, 13–17, 26, 29 and 31.
- **Spelling**: American in the verse, except Canto 31 ("splendour", "labour", "ardour") and once in 7. In the commentary British forms stand in 26, 31 and 32 ("centre", "fulfilment"), and beside American ones in 3, 5 and 31.

### Status (2026-12-25)

Not applied:

- The closing quotation marks and the spelling (choices, left for the merge).

Still open (`verse/` is not changed):

- The Latin and Hebrew of the base text, translated in the verse.

## Canto 1

References:
- Temple Classics (Wicksteed / Oelsner): [texts/en-paradiso/002-canto-01.md](../../../texts/en-paradiso/002-canto-01.md)

Targets:
- [verse/en/it/paradiso/01.txt](../../../verse/en/it/paradiso/01.txt)
- [commentary/en/paradiso/01.md](01.md)

### Translation (`01.txt`)

#### Issues

No major errors found.

- **ll. 133–134 "just as one may see falling / fire from a cloud"**, **ll. 109–110 "In the order of which I speak are inclined / all natures"**, **l. 19 "breathe, you,"**: the Italian inversion is kept and is hard to read. Wicksteed: "even as fire may be seen to dart down from the cloud". Minor.

#### Variant readings (no problem; recorded for reference)

- ll. 25–26 "at the foot of your beloved tree / come, and crown myself with the leaves": the base text (*al piè del … venire, e coronarmi de le foglie*). Oelsner reads *venir … allor di quelle foglie*. Shared by `el/` and `eo/`.
- l. 44 "and almost all was white there": *e quasi tutto*. Oelsner reads *tal foce quasi, e tutto era là bianco*, so that "almost" goes with the strait ("Almost this strait had made morning"). Shared.
- l. 135 "casts it down, twisted by false pleasure": *l'atterra torto*. Oelsner reads *a terra è torto*. Shared.

#### Good points

- l. 57 "made as the proper home of the human species" and ll. 73–74 "that part of me which you created / newly" bring out the sense of *per proprio* and *novellamente*, as in the notes.

### Commentary (`01.md`)

#### Line ranges and gaps

- **§5 `lines 43-57`**: ll. 43–45 (morning there, evening here, the hemisphere all white) are not discussed. The reference explains that it is now noon at the Earthly Paradise, which sets the hour of the ascent. Shared by the three commentaries.
- **§7 `lines 76-93`**: ll. 79–81 (heaven aflame like a lake) are not explained. The reference takes them as the passage through the sphere of fire. The commentary on l. 99 (§8) does not name the "light bodies" (air and fire) either; `eo/` does. Partly shared.

#### Content

- **The two peaks (ll. 16–18)**: not explained. The reference says that one peak was held to be sacred to the Muses and the other to Apollo, and that Dante's belief is not easy to trace. `el/` mentions the two peaks. Minor.
- **The four circles and three crosses (ll. 37–39)**: `en/` speaks only of "intersecting circles". `el/` and `eo/` name them (horizon, equator, ecliptic, equinoctial colure), as the reference does. Minor.
- **The harmony of the heavens (l. 78)**: the reference adds that Aristotle rejects it, one of the few places where Dante leaves him. Optional, shared.

#### Consistent with the references

- God as the unmoved mover, and motion caused by desire
- Marsyas, Daphne and Peneus, Cirrha, Glaucus (Ovid)
- St Paul's "whether in the body" (*2 Cor.* xii), and the soul created directly by God
- The Empyrean and the *Primum Mobile*, the bow of providence, free will

#### Priority

1. The hour (noon) and the sphere of fire (ll. 43–45, 79–81).
2. Optional: the names of the four circles, the two peaks.

### Status (2026-12-25)

Applied to the commentary:

- The hour of the ascent, noon (ll. 43–45), in §5; the sphere of fire (ll. 79–81) in §7; air and fire as the "light bodies" (l. 99) in §8.

Not applied (optional):

- The names of the four circles, the two peaks, Aristotle and the harmony of the heavens.

## Canto 2

References:
- Temple Classics (Wicksteed / Oelsner): [texts/en-paradiso/003-canto-02.md](../../../texts/en-paradiso/003-canto-02.md)

Targets:
- [verse/en/it/paradiso/02.txt](../../../verse/en/it/paradiso/02.txt)
- [commentary/en/paradiso/02.md](02.md)

### Translation (`02.txt`)

#### Issues

No major errors found.

- **ll. 73–76 "if rarity were of that darkness / the cause you ask about, either through and through in places / would be so lacking in its matter / this planet"**: the Italian word order is kept, and the subject ("this planet") comes only at the end. Wicksteed: "were rarity cause of that duskiness …, either in some certain part, right through, thus stinted of its matter were this planet; or …". Minor.
- **ll. 23–24 "in as much time as a bolt comes to rest / and flies"**: "in the time in which" is needed. Minor.

#### Variant readings (no problem; recorded for reference)

- l. 27 "my concern": *cura* (base text). Oelsner reads *opra* ("my doing"). Shared.
- l. 117 "distinct from it": *distratte*. Oelsner reads *distinte*, and notes that this can also mean "distinct from it". Shared.

### Commentary (`02.md`)

#### Line ranges and gaps

All line ranges are contiguous and fit the discussion.

#### Content

- **Cain in the moon (ll. 49–51)**: the reference points to *Inf.* xx. 126, where the moon is named by "Cain and the thorns". Optional, shared.
- **The mirrors (ll. 97–105)**: the reference adds why the experiment does not prove the case (the moon is not a mirror but like a sheet of paper lit by a lamp). `en/` and `eo/` have the modern explanation of the marks, and that is enough.

#### Consistent with the references

- The two kinds of readers, the bread of angels, the Argonauts
- The reversed order of ll. 23–24 (only `en/` explains it)
- Rarity and density in the *Convivio*, and Dante's correction of himself
- The eclipse, the three mirrors, the Empyrean, the *Primum Mobile*, the fixed stars, the angelic movers

#### Priority

No urgent issues. The order of ll. 73–76 could be made easier.

### Status (2026-12-25)

Not applied:

- Cain in the moon (*Inf.* xx. 126), optional; the order of ll. 73–76 (a matter of style).

## Canto 3

References:
- Temple Classics (Wicksteed / Oelsner): [texts/en-paradiso/004-canto-03.md](../../../texts/en-paradiso/004-canto-03.md)

Targets:
- [verse/en/it/paradiso/03.txt](../../../verse/en/it/paradiso/03.txt)
- [commentary/en/paradiso/03.md](03.md)

### Translation (`03.txt`)

#### Issues

No major errors found.

- **l. 12 "not so deep that their bottoms are lost"**: *persi* is taken as "lost". Wicksteed takes it as the color ("darkened"). Both are old readings of the line. A choice, shared by `el/` («να χάνεται») and `eo/` («perdiĝu»).
- **l. 66 "to make yourselves more beloved"** for *per più farvi amici*: agrees with Wicksteed ("more dear"). `el/` has «πιο κοντά στον Θεό», and `eo/` «pli amataj». Choices.

#### Variant readings (no problem; recorded for reference)

- l. 15 "no less strongly": *men forte*. Oelsner reads *men tosto* ("not slowlier"). Shared.
- l. 54 "shaped by his order": *del suo ordine formati*. Oelsner reads *informati*. Shared.
- l. 84 "who makes us will his will": *'n suo voler ne 'nvoglia*. Oelsner reads *a suo voler*. The same sense. Shared.

### Commentary (`03.md`)

#### Line ranges and gaps

- **§7 `lines 88-99`**: ll. 88–90 (every place in heaven is paradise, though grace does not rain there in one measure) receive no discussion, though they close the argument of §6. 73–90 / 91–99 would fit, as in `el/` and `eo/`, which quote the lines.

#### Content

- **Vows and the qualification of ll. 101–102**: the reference stresses that not every vow is accepted, but only one that charity conforms to God's pleasure (cf. v. 64–84). Not mentioned. Shared omission.

#### Consistent with the references

- Beatrice as the sun, the reversed error of Narcissus, "substances" in the philosophical sense
- The moon as the slowest sphere in the daily rotation
- Forese and Corso Donati, Rossellino della Tosa, St Clare
- The three "winds" of Swabia: Barbarossa, Henry VI, Frederick II; the legend that Constance had been a nun

#### Priority

1. ll. 88–90 in the commentary.
2. Optional: the qualification of ll. 101–102.

### Status (2026-12-25)

Applied to the commentary:

- Ranges §6/§7 → 73–90, 91–99, and ll. 88–90 (every place in heaven is paradise) discussed at the end of §6.

Not applied:

- The qualification of ll. 101–102 (not every vow is accepted), optional.

## Canto 4

References:
- Temple Classics (Wicksteed / Oelsner): [texts/en-paradiso/005-canto-04.md](../../../texts/en-paradiso/005-canto-04.md)

Targets:
- [verse/en/it/paradiso/04.txt](../../../verse/en/it/paradiso/04.txt)
- [commentary/en/paradiso/04.md](04.md)

### Translation (`04.txt`)

#### Issues

No major errors found.

- **ll. 62–63 "so that into naming Jupiter, / Mercury, and Mars it went astray"**: the Italian order is kept and is hard to read. Wicksteed: "so that it rushed astray to call upon the names of Jove and Mercury and Mars". Minor.

#### Variant readings (no problem; recorded for reference)

- l. 81 "to flee back to the holy place": *rifuggir nel santo loco*. Oelsner reads *ritornare al*. The same sense. Shared.

### Commentary (`04.md`)

#### Line ranges and gaps

- **§4 `lines 40-45` / §5 `lines 46-60` / §6 `lines 61-75`**: the images of the archangels (ll. 46–48) are discussed in §4, and the worship of Jupiter, Mercury and Mars (ll. 61–63) in §5. 40–48 / 49–63 / 64–75 would fit. The same holds for `el/`, and for ll. 61–63 in `eo/`.

#### Content

- **Alcmaeon (ll. 100–105)**: not explained at all. The reference tells the story (Eriphyle, the necklace, Amphiaraus) and refers to *Inf.* xx and *Purg.* xii. `el/` and `eo/` at least say who he is.
- **ll. 64–69 (*argomento di fede*)**: the reference calls this a much disputed passage and gives its reading ("the subject matter on which faith exercises itself"). The commentary's reading (a difficulty within faith) agrees with it, without saying that others exist. Optional, shared.
- **Tobit (l. 48)**: "Tobias" in the translation, "Tobit" in the commentary. The one healed is the father. The Vulgate calls both Tobias, as the reference notes. A word on this would help. Minor.

#### Consistent with the references

- Buridan's ass (as a later parallel), Daniel ii, the Empyrean as the seat of all the blessed
- Sense and intellect in Aristotle, the language of Scripture, the *Timaeus* known through Calcidius
- The soul as form, the influence of the stars and idolatry
- St Lawrence and Mucius Scaevola, the absolute and the conditioned will, doubt as a shoot of truth

#### Priority

1. Alcmaeon (ll. 100–105).
2. The ranges of §4–§6.

### Status (2026-12-25)

Applied to the commentary:

- Ranges §4–§6 → 40–48, 49–63, 64–75.
- Alcmaeon (ll. 100–105: Eriphyle, Amphiaraus, *Inf.* xx, *Purg.* xii) added in §8.

Not applied:

- The other readings of *argomento di fede* (optional); Tobit / Tobias (minor).

## Canto 5

References:
- Temple Classics (Wicksteed / Oelsner): [texts/en-paradiso/006-canto-05.md](../../../texts/en-paradiso/006-canto-05.md)

Targets:
- [verse/en/it/paradiso/05.txt](../../../verse/en/it/paradiso/05.txt)
- [commentary/en/paradiso/05.md](05.md)

### Translation (`05.txt`)

#### Issues

No major errors found.

- **ll. 136–137 "so hid itself from me / within its own radiance the holy figure"** and **ll. 55–56 "let the burden upon his shoulder not be shifted / by anyone at his own discretion"**: the Italian order is kept. Minor.

#### Variant readings (no problem; recorded for reference)

- l. 3 "the power of your sight": *del viso tuo*. Oelsner reads *degli occhi tuoi*. Shared.
- l. 76 "the New and the Old Testament": *il novo e 'l vecchio*. Oelsner has the other order. Shared.
- l. 126 "because it flashes": *perch' e' corusca* (the light). Oelsner reads *ei corruscan* (the eyes). Shared.

### Commentary (`05.md`)

#### Line ranges and gaps

- **§6 `lines 61-69` / §7 `lines 70-81`**: Iphigenia (ll. 70–72) is discussed in §6. 61–72 / 73–84 would fit, as in `el/` and `eo/`.
- **§8 `lines 82-96`**: ll. 82–84 (the lamb that leaves its mother's milk) belong to the warning of §7 and are not discussed.

#### Content

- **ll. 79–81 (evil greed)**: explained in general terms. The reference takes the lines as aimed at the pardoners, who offered easy terms of remission for vows, and compares xxix. 118–126. This is the point of the whole warning. Worth adding, shared.
- **l. 87 ("that part where the world is most alive")**: the commentary only says that Beatrice "turns upward". The reference explains it: the equator, the equinoctial point or the sun, which coincide at the date of the vision. Shared.

#### Consistent with the references

- Knowledge before love, free will as the greatest gift, the two parts of a vow
- The two keys (*Purg.* ix), Jephthah and Agamemnon, the change of vows in the Mosaic law
- Mercury hidden in the sun's rays, the Church militant and triumphant, Justinian

#### Priority

1. The pardoners (ll. 79–81).
2. The range of §6, and ll. 82–84.
3. l. 87.

### Status (2026-12-25)

Applied to the commentary:

- Ranges §6–§8 → 61–72, 73–84, 85–96.
- The pardoners as the "evil greed" (ll. 79–81, with xxix. 118–126) and the lamb (ll. 82–84) added at the end of §7; l. 87 (the equator, the equinoctial point, the sun) in §8.

## Canto 6

References:
- Temple Classics (Wicksteed / Oelsner): [texts/en-paradiso/007-canto-06.md](../../../texts/en-paradiso/007-canto-06.md)

Targets:
- [verse/en/it/paradiso/06.txt](../../../verse/en/it/paradiso/06.txt)
- [commentary/en/paradiso/06.md](06.md)

### Translation (`06.txt`)

#### Issues

No major errors found.

- **ll. 104–105 "for badly follows that one / always whoever separates justice from it"**: the Italian order is kept and is hard to read. Wicksteed: "for this he ever followeth ill who cleaveth justice from it". Minor.
- **l. 45 "republics"** for *collegi*: `el/` («συμμαχίες») and `eo/` («ligoj») have "leagues", Wicksteed "governments". A choice.

#### Variant readings (no problem; recorded for reference)

- l. 75 "Modena and Perugia were sorrowful": *fu dolente*. Oelsner reads *fe' dolente* ("it made doleful"). Shared.
- l. 71 "whence": *onde*. Oelsner reads *poscia*. Shared.
- l. 124 "make sweet notes": *fanno*. Oelsner reads *fan giù* ("upon earth make"). Shared.

#### Good points

- l. 59 "the Isère and the Saône": *Era* is rightly taken as the Arar.
- l. 21 "the false and the true in every contradiction" is clear, and agrees with the reference's note on contradictories.

### Commentary (`06.md`)

#### Line ranges and gaps

- **§8 `lines 97-105` / §9 `lines 106-126`**: the "new Charles" (ll. 106–111) lies in the section on Mercury and is not discussed there. 97–111 / 112–126 would fit. The same holds for `eo/` (§8, §9).

#### Content

- **ll. 19–21 (the two natures as clear as a contradiction)**: not explained. The reference treats this as a key passage: for the blessed, a truth of faith is as plain as the first law of logic (cf. ii. 43–45). Shared omission.
- **ll. 43–54 (the heroes of the Republic)**: Brennus, Pyrrhus, Torquatus, Quinctius Cincinnatus, the Decii and the Fabii, Hannibal, Scipio and Pompey, and the hill of Fiesole above Florence (ll. 53–54) are not identified. The reference explains each. A reader has only the names of the verse. Shared, except that `el/` comments on ll. 49–51.
- **"Arabs" (l. 49)**: the anachronism (the Carthaginians) is not explained. `el/` does so. Shared with `eo/`.

#### Consistent with the references

- Constantine and 330, Aeneas and Lavinia, the bird of God
- Justinian's laws, Agapetus and the two natures, with the caution about the dates
- Pallas, the Horatii and the Curiatii, Caesar, Augustus and the temple of Janus
- Tiberius and the Crucifixion, Titus, Charlemagne and the Lombards, Guelfs and Ghibellines
- The legend of Romeo de Villeneuve and his likeness to Dante

#### Priority

1. ll. 19–21 and ll. 43–54 in the commentary.
2. The range of §8.

### Status (2026-12-25)

Applied to the commentary:

- Ranges §8/§9 → 97–111, 112–126.
- ll. 19–21 (a truth of faith as plain as a contradiction, cf. ii. 43–45) in §3; the heroes of the Republic, the "Arabs" and Fiesole (ll. 43–54) in §4.

## Canto 7

References:
- Temple Classics (Wicksteed / Oelsner): [texts/en-paradiso/008-canto-07.md](../../../texts/en-paradiso/008-canto-07.md)

Targets:
- [verse/en/it/paradiso/07.txt](../../../verse/en/it/paradiso/07.txt)
- [commentary/en/paradiso/07.md](07.md)

### Translation (`07.txt`)

#### Issues

No major errors found.

- **ll. 1–3**: the Latin and Hebrew of Justinian's hymn are translated in all three versions, while the commentaries discuss the mixed language. See the cross-canto points.
- **ll. 109–111 "the divine goodness … / to proceed by all its ways, / to raise you up again, was pleased"** and **ll. 139–140 "The soul of every beast … is drawn by"**: the Italian order is kept. Minor.
- **ll. 106–107 "a work is the more appreciated / from its maker"**: not idiomatic. Wicksteed: "the doer's deed is the more gracious". Minor.

#### Variant readings (no problem; recorded for reference)

- l. 21 "was punished": *punita*. Oelsner reads *vengiata* ("avenged"). Shared.
- l. 76 "with all these gifts": *dote*. Oelsner reads *cose*. Shared.
- l. 133 "the elements": *li alimenti*, taken in its old sense. Oelsner reads *gli elementi*. The commentary (§9) explains the word. Shared.

### Commentary (`07.md`)

#### Line ranges and gaps

- **§4 `lines 34-45` / §5 `lines 46-60`**: ll. 46–51 (one death that pleased God and the Jews, the just vengeance avenged) belong to the argument of §4, and §5 does not discuss them. 34–51 / 52–60 would fit, as in `el/` and `eo/`.

#### Content

- **l. 6 ("a double light")**: not explained. The reference takes it as the glory of the lawgiver and the glory of the emperor. Shared omission.
- **ll. 70–72**: the reference notes a difficulty (the first matter and the heavens are also created directly, but are not free). Optional, shared.

#### Consistent with the references

- Adam as the man not born, the Word, one person and two natures
- The Crucifixion as just and unjust, with the caution about the anti-Jewish tradition
- Anselm's *Cur Deus homo*, the two ways of God, mercy and justice
- Secondary causes, the souls of plants and beasts, the rational soul, the resurrection of the body

#### Priority

1. The range of §4.
2. Optional: the double light of l. 6.

### Status (2026-12-25)

Applied to the commentary:

- Ranges §4/§5 → 34–51, 52–60.

Not applied:

- The double light of l. 6 and the difficulty of ll. 70–72, both optional.

## Canto 8

References:
- Temple Classics (Wicksteed / Oelsner): [texts/en-paradiso/009-canto-08.md](../../../texts/en-paradiso/009-canto-08.md)

Targets:
- [verse/en/it/paradiso/08.txt](../../../verse/en/it/paradiso/08.txt)
- [commentary/en/paradiso/08.md](08.md)

### Translation (`08.txt`)

#### Issues

No major errors found.

- **l. 96 "you will turn your face as you turn your back"** for *terrai lo viso come tien lo dosso*: the sense is "as you now have your back to it" (Wicksteed: "thou wilt get before thine eyes the thing thou askest just as thou hast it now behind thy back"). Without "now", the line sounds contradictory. `eo/` adds «nun». l. 136 takes the image up again. Minor.
- **ll. 97–99 "The Good that all the kingdom you ascend / turns and satisfies"**: the Italian order is kept. "all the kingdom" is read as the subject. Minor.

#### Variant readings (no problem; recorded for reference)

- l. 21 "their inward visions": *viste interne*. Oelsner reads *eterne* ("eternal vision"). Shared.
- l. 93 "how there can be": *com' esser*. Oelsner reads *come uscir* ("how … may come forth"). Shared.

### Commentary (`08.md`)

#### Line ranges and gaps

All line ranges are contiguous and fit the discussion.

#### Content

- **The angels of Venus (ll. 34–37)**: the commentary names the Principalities and the canzone, but not that in the *Convivio* (ii. 6) Dante gave this heaven to the Thrones, and changed his mind later (cf. xxviii. 97 ff.). This is what makes the quotation interesting here, as the reference explains. Shared omission.
- **Winds "visible or not" (ll. 22–23)**: not explained. The reference takes them as lightning and wind (Averroes). Optional, shared.
- **The generosity of Charles II (ll. 82–83)**: stated without comment. The reference notes that Dante nowhere else allows him this virtue (cf. vi. 106–108). Optional, shared.

#### Consistent with the references

- The Cyprian, the third epicycle, Dione, Cupid and Dido (*Aen.* i)
- Charles Martel (1271–1295), Clemence of Habsburg, Hungary, the visit to Florence in 1294
- The Sicilian Vespers of 1282, Robert and his Catalan followers
- Aristotle on the citizen, Solon, Xerxes, Melchizedek and Daedalus, Esau and Jacob, Romulus
- Robert as "king fit for preaching"

#### Priority

1. The change from Thrones to Principalities (ll. 34–37).
2. l. 96 "as you now turn your back".

### Status (2026-12-25)

Applied to the commentary:

- The Thrones of the *Convivio* (ii. 6) and the later Principalities (xxviii) added to §3, with the reference's caution that "princes" may be general.

Not applied:

- The winds of ll. 22–23 and the generosity of Charles II (optional).

Still open (`verse/` is not changed):

- l. 96 "as you now turn your back".

## Canto 9

References:
- Temple Classics (Wicksteed / Oelsner): [texts/en-paradiso/010-canto-09.md](../../../texts/en-paradiso/010-canto-09.md)

Targets:
- [verse/en/it/paradiso/09.txt](../../../verse/en/it/paradiso/09.txt)
- [commentary/en/paradiso/09.md](09.md)

### Translation (`09.txt`)

#### Issues

No major errors found.

- **l. 54 "none entered Malta for its like"**: the base text has *malta* with a small letter, a prison, not the island. With the capital the reader thinks of the island, and only the commentary corrects this. "no one ever entered a *malta*" or "that prison" would do. The same holds for `el/` («στη Μάλτα») and `eo/` («en Malton»). Wicksteed also keeps "Malta", but with a note.
- **l. 84 "out of that sea which garlands the earth"** for *fuor di quel mar*: "issuing from the ocean" (Wicksteed: "forth from that sea") or "except the ocean" (`eo/` «krom»). Both readings are in use. A choice.

#### Variant readings (no problem; recorded for reference)

- l. 68 "as something precious": *per cara cosa*. Oelsner reads *preclara cosa* ("illustrious"). Shared.
- l. 4 *muover li anni* (Oelsner *volger*) and l. 90 (word order) make no difference to the sense. Shared.
- l. 107 "so great an affection": *affetto*. Oelsner reads *effetto* ("so great effect"). Shared.

### Commentary (`09.md`)

#### Line ranges and gaps

- **§7 `lines 100-108`**: quotes ll. 34–36 (Cunizza forgives herself). They lie in §3 (34–42), which speaks only of Folco's fame.

#### Content

- **ll. 127–129 (Florence as a plant of the one who first turned his back on his maker)**: not explained. `en/` says only that the city is Florence. The one is Lucifer, whose envy brought death into the world. Shared with `eo/`; `el/` explains it.
- **l. 126 (the pope's memory)**: the reference names the occasion, the fall of Acre in 1291. Shared omission.
- **ll. 82–93 (the length of the Mediterranean)**: "makes a meridian where it first made a horizon" is not explained. By Dante's geography the sea covers a quarter of the circle, as the reference explains with a map. Shared omission.
- **"bella Clemenza" (l. 1)**: "usually understood" as the daughter. The reference finds hard objections to both the daughter and the wife, and leaves the choice open. "disputed" would be safer. Shared.
- **Cunizza's old age (ll. 34–36)**: the reference mentions the deed of 1265 by which she freed her family's slaves in the house of the Cavalcanti, a possible reason for her place in heaven. Optional, shared.

#### Consistent with the references

- Ezzelino and his mother's dream, Sordello, Folco of Marseilles as troubadour, monk and bishop
- Padua and Can Grande in 1314, Rizzardo da Camino, Alessandro Novello of Feltre
- The Thrones as mirrors, Dido, Phyllis and Iole, Rahab, the earth's shadow
- The florin, the Decretals, Nazareth, the martyrs of Rome

#### Priority

1. "Malta" (l. 54) in the three translations.
2. Lucifer (ll. 127–129) and Acre (l. 126).
3. The quotation of ll. 34–36 in §7.

### Status (2026-12-25)

Applied to the commentary:

- The quote of ll. 34–36 and its paragraphs moved from §7 to §3 (34–42).
- Lucifer as the planter of Florence (ll. 127–129) in §9; the fall of Acre in 1291 (l. 126) in §8; the Mediterranean over a quarter of the globe (ll. 82–87) in §6; "bella Clemenza" now called disputed (§1).

Not applied:

- Cunizza's freeing of her family's slaves (optional).

Still open (`verse/` is not changed):

- l. 54 "Malta" in the translation.

## Canto 10

References:
- Temple Classics (Wicksteed / Oelsner): [texts/en-paradiso/011-canto-10.md](../../../texts/en-paradiso/011-canto-10.md)

Targets:
- [verse/en/it/paradiso/10.txt](../../../verse/en/it/paradiso/10.txt)
- [commentary/en/paradiso/10.md](10.md)

### Translation (`10.txt`)

#### Issues

No major errors found.

- **l. 57 "with all its gratitude"** for *con tutto 'l suo gradir*: *gradire* is here "to will, to consent" (Wicksteed: "with all its will"). All three translations have "gratitude" (`el/` «ευγνωμοσύνη», `eo/` «dankemo»), perhaps from *Ringrazia* in l. 52.
- **l. 120 "whose Latin"** for *del cui latino*: *latino* can also mean "discourse" (Wicksteed: "with whose discourse"), as at xii. 144, where the translation has "speech". Shared. Minor.

#### Variant readings (no problem; recorded for reference)

No variant that changes the sense. In l. 99 Oelsner reads *fu di Colonia* ("was of Cologne") for *è di Cologna*. Shared.

### Commentary (`10.md`)

#### Line ranges and gaps

- **§2 `lines 4-18` / §3 `lines 19-27`**: ll. 19–21 finish the argument on the inclined path, and §2 already discusses them ("Dante subsequently adds"). 4–21 / 22–27 would fit. The same holds for `el/` and `eo/`.

#### Content

- **Latona's daughter (ll. 67–69)**: not explained. She is the Moon with her halo. `eo/` does so; `el/` does not.
- **The season (ll. 28–33)**: "that part recalled above" is Aries. The reference shows that the passage fixes the spring equinox exactly. `en/` and `el/` do not say this; `eo/` mentions the spring equinox in §2.
- **Siger's thoughts of death (ll. 133–135)**: not discussed. The reference reports that he died, apparently murdered, at the papal court in Orvieto. Shared omission. Optional.
- **Boethius and Solomon**: in agreement with the reference.

#### Consistent with the references

- The *filioque*, the equator and the ecliptic, the Sun as minister, the "Sun of the angels"
- Thomas and Albert, Gratian, Peter Lombard and the widow's mite, Solomon (1 Kings iii)
- Dionysius and the later author, Orosius, Boethius and Ciel d'Oro, Isidore, Bede, Richard
- Siger and the Rue du Fouarre, the clock, *s'insempra*

#### Priority

1. *gradir* (l. 57) in the three translations.
2. Latona's daughter (ll. 67–69).
3. The spring equinox (ll. 28–33).

### Status (2026-12-25)

Applied to the commentary:

- Ranges §2/§3 → 4–21, 22–27.
- The spring equinox (ll. 28–33) in §4; Latona's daughter, the Moon with her halo (ll. 67–69), in §7.

Not applied:

- Siger's death at Orvieto (optional).

Still open (`verse/` is not changed):

- *gradir* (l. 57).

## Canto 11

References:
- Temple Classics (Wicksteed / Oelsner): [texts/en-paradiso/012-canto-11.md](../../../texts/en-paradiso/012-canto-11.md)

Targets:
- [verse/en/it/paradiso/11.txt](../../../verse/en/it/paradiso/11.txt)
- [commentary/en/paradiso/11.md](11.md)

### Translation (`11.txt`)

#### Issues

No major errors found.

- **l. 70 "steadfast or fierce"** for *costante né feroce*: *feroce* is here "undaunted" (Wicksteed: "so constant and undaunted"). `el/` and `eo/` have "courageous". Minor.
- **l. 66 "until this man remained without invitation"**: reads as if "this man" were the subject. "remained uninvited until this man came". Minor.
- **l. 138 "the qualification"** for *il corrègger*: the condition "if one does not stray" (so all three translations), or "the rebuke" (Wicksteed). A choice.

#### Variant readings (no problem; recorded for reference)

- l. 72 "she wept with Christ upon the cross": *pianse*. Oelsner reads *salse* ("mounted the cross with Christ"); the reference gives the reasons on both sides. Shared.
- l. 22 *si ricerna* (Oelsner *discerna*) and l. 26 *nacque* (Oelsner *surse*, which repeats x. 114 word for word): the sense is the same. Shared.

### Commentary (`11.md`)

#### Line ranges and gaps

- **§2 `lines 13-24` / §3 `lines 25-39`**: the two statements (ll. 25–27) are discussed in §2. 13–27 / 28–39 would fit, as in `eo/`.

#### Content

- **Amyclas (ll. 67–69)**: not explained in any of the three commentaries. He is the poor fisherman in Lucan (*Phars.* v) who was not afraid when Caesar knocked at his hut. Without this, "he who made all the world afraid" stays a riddle. Shared omission.
- **ll. 43–48 (Tupino, Ubaldo, Perugia, Nocera and Gualdo)**: only "the slopes of Mount Subasio". The reference explains the Chiascio, the hermitage of Ubaldo, Porta Sole and the "heavy yoke" (Angevin rule, or the barren side of the mountain). Shared omission.
- **ll. 94–96 ("would better be sung in the glory of heaven")**: the reference calls the phrase enigmatic, since Thomas is speaking in heaven. `en/` translates "in", `el/` and `eo/` "for the glory". Optional.

#### Consistent with the references

- The aphorisms (medicine), the two doubts (x. 96, 114), Seraphim and Cherubim
- *Ascesi* and Orient, the Ganges, the bishop's court, Pietro Bernardone
- Christ as the first husband, Bernard, Giles and Sylvester
- Innocent III (1209–1210), Honorius III (1223), al-Kamil (1219), La Verna (1224), death in 1226
- The decline of the Dominicans, spoken by a Dominican

#### Priority

1. Amyclas (ll. 67–69).
2. The geography of ll. 43–48.
3. l. 70 "fierce".

### Status (2026-12-25)

Applied to the commentary:

- Ranges §2/§3 → 13–27, 28–39.
- The geography of ll. 43–48 (Tupino, Chiascio and Ubaldo, Porta Sole, the "heavy yoke") in §4; Amyclas (ll. 67–69, Lucan) in §5.

Not applied:

- "in" or "for" the glory of heaven (ll. 94–96), optional.

Still open (`verse/` is not changed):

- l. 70 "fierce".

## Canto 12

References:
- Temple Classics (Wicksteed / Oelsner): [texts/en-paradiso/013-canto-12.md](../../../texts/en-paradiso/013-canto-12.md)

Targets:
- [verse/en/it/paradiso/12.txt](../../../verse/en/it/paradiso/12.txt)
- [commentary/en/paradiso/12.md](12.md)

### Translation (`12.txt`)

#### Issues

No major errors found.

- **ll. 88, 94 "And to the see … did he ask"** for *a la sedia … addimandò*: "of the see". The verb comes six lines later, so the slip is hard to see through. Minor.
- **l. 142 "To praise so great a champion"** for *ad inveggiar*: "to praise" (so all three translations), or "to vie with" (Wicksteed: "to emulous speech"). A known crux. A choice.

#### Variant readings (no problem; recorded for reference)

- l. 22 "the other great rejoicing": *l'altra festa grande*. Oelsner reads *l'alta* ("high great festival"). Shared.
- l. 21 *a l'intima* (Oelsner *all' ultima*, to be understood as the innermost): the sense is the same. Shared.

### Commentary (`12.md`)

#### Line ranges and gaps

- **§1 `lines 1-15` / §2 `lines 16-36`**: God's covenant with Noah (ll. 16–18) is discussed in §1 ("In the following lines"), and the simile ends only in l. 21. 1–21 / 22–36 would fit, as in `el/`.

#### Content

- **Felice and Giovanna (ll. 79–81)**: not explained in any of the three commentaries. Felice is "happy", and Giovanna means, after Jerome, "the grace of the Lord". Without this, l. 81 cannot be understood. Shared omission.
- **§10 "left-hand concern"**: put in quotation marks, but the translation of l. 129 has "worldly concerns". The reader cannot find the phrase. `el/` has the same mismatch.
- **The dates**: the papal sanction of 1216 is not given. `el/` gives it. Optional.

#### Consistent with the references

- Iris and Echo, Noah, the emperor and his army
- Caleruega and the arms of Castile and León, *drudo*, the mother's and the godmother's dreams, *dominicus*
- Ostiense and Taddeo, the see and its holder, the three requests, the 24 plants
- *gromma*, Casale and Acquasparta in the right order, the "left-hand" care
- The companions of Bonaventure, Joachim

#### Priority

1. Felice and Giovanna (ll. 79–81).
2. "left-hand concern" in §10.
3. The range of §1.

### Status (2026-12-25)

Applied to the commentary:

- Ranges §1/§2 → 1–21, 22–36.
- Felice and Giovanna (ll. 79–81, Jerome) in §6.
- §10: "left-hand concern" explained as the Italian *sinistra cura* behind the "worldly concerns" of the translation.

Not applied:

- The date of the papal sanction, 1216 (optional).

## Canto 13

References:
- Temple Classics (Wicksteed / Oelsner): [texts/en-paradiso/014-canto-13.md](../../../texts/en-paradiso/014-canto-13.md)

Targets:
- [verse/en/it/paradiso/13.txt](../../../verse/en/it/paradiso/13.txt)
- [commentary/en/paradiso/13.md](13.md)

### Translation (`13.txt`)

#### Issues

No major errors found.

- **l. 18 "one should go forward and the other backward"** for *l'uno andasse al primo e l'altro al poi*: contrary directions (so all three translations), or one first and the other after it (Wicksteed: "one should take the lead, and the other follow"). A known crux. A choice.
- **ll. 79–80 "if ardent love the clear vision / of the primal power disposes and stamps"**: the reference calls the original ambiguous. Without commas the English is hard to read. Minor.

#### Variant readings (no problem; recorded for reference)

No variant that changes the sense. Oelsner reads *e poscia e prima* (l. 41), *ammiri* (l. 46) and *ch' ha l'abito dell'arte e man che trema* (l. 78). Shared.

### Commentary (`13.md`)

#### Line ranges and gaps

- **§1 `lines 1-21` / §2 `lines 22-30`**: the comparison ends in l. 24. 1–24 / 25–30 would fit, as in `el/`.
- **§4 `lines 49-60` / §5 `lines 61-78`**: the descent of the light to "contingencies" (ll. 61–66) is discussed in §4. 49–66 / 67–78 would fit.
- **§7 `lines 85-105` / §8 `lines 106-120`**: the word "rose" and the many kings (ll. 106–108) are discussed in §7. 85–111 / 112–120 would fit. The same holds for `el/` and `eo/`.

#### Content

- **The Chiana (ll. 22–24)**: not explained. It was the type of a sluggish river, against the *Primum Mobile*, the fastest heaven. `el/` explains it; `eo/` does not.
- **The nine "subsistences" (l. 59)**: explained as the nine angelic orders. The reference takes them as the nine heavens. Both are in use, and a word on this would be fair. Shared. Optional.
- **The questions of ll. 97–102**: only listed. The reference explains the necessary and the contingent premise, and Euclid iii. 31. Shared. Optional.

#### Consistent with the references

- The 15 + 7 + 2 stars, Ariadne's crown, Bacchus and Paean
- Adam and Christ, the Word as Idea, wax and seal, the artist with the trembling hand
- Solomon in 1 Kings iii, royal prudence, lead at the feet
- Parmenides, Melissus and Bryson through Aristotle, Sabellius and Arius, Berta and Martin

#### Priority

1. The Chiana (ll. 22–24).
2. The range of §4.

### Status (2026-12-25)

Applied to the commentary:

- Ranges → 1–24, 25–30; 49–66, 67–78; 85–111, 112–120.
- The Chiana against the Primum Mobile (ll. 22–24) in §1.

Not applied:

- The nine "subsistences" as the heavens, and the premises of ll. 97–102 (optional).

## Canto 14

References:
- Temple Classics (Wicksteed / Oelsner): [texts/en-paradiso/015-canto-14.md](../../../texts/en-paradiso/015-canto-14.md)

Targets:
- [verse/en/it/paradiso/14.txt](../../../verse/en/it/paradiso/14.txt)
- [commentary/en/paradiso/14.md](14.md)

### Translation (`14.txt`)

#### Issues

No major errors found.

- **l. 51 "the radiance that comes from that increase"** for *lo raggio che da esso vene*: *esso* is the ardor (l. 50), as l. 40 says ("Its brightness follows the ardor"). "that comes from it" would do; `el/` has «από τη θέρμη».
- **l. 96 "O Helios"** for *O Elïòs*: the pilgrim addresses God (Wicksteed: "O God!"; `el/` «Ω Θεέ»). Dante's word joins the Greek *helios* with the Hebrew name *El/Eli*. The transcription is fair, but the commentary does not explain it, and the reader will think of the pagan Sun. `eo/` («Ho Elioso») has the same problem.

#### Variant readings (no problem; recorded for reference)

No Oelsner variant is recorded for this canto.

### Commentary (`14.md`)

#### Line ranges and gaps

All line ranges are contiguous and fit the discussion.

#### Content

- **"Helios" (l. 96)**: not explained. See above.
- **The motes in the sunbeam (ll. 112–117) and the Milky Way that puzzles the wise (ll. 97–99)**: only named in passing. The reference points to *Conv.* ii. 15. Optional, shared.

#### Consistent with the references

- The ripples, Beatrice's question, Solomon as the speaker
- Grace, vision, ardor and light, the glorified body, the "Amen" and the mothers
- The third circle and the Holy Spirit (with due caution), Mars, "olocausto"
- The cross, *Cristo* rhymed only with itself, "Resurgi" and "Vinci", Beatrice's eyes

#### Priority

1. "Helios" (l. 96).
2. l. 51.

### Status (2026-12-25)

Applied to the commentary:

- "O Helios" (l. 96) explained in §9 as a name of God (Greek *helios* and Hebrew *El*).

Not applied:

- *Conv.* ii. 15 for the Milky Way and the motes (optional).

Still open (`verse/` is not changed):

- l. 51 "from that increase".

## Canto 15

References:
- Temple Classics (Wicksteed / Oelsner): [texts/en-paradiso/016-canto-15.md](../../../texts/en-paradiso/016-canto-15.md)

Targets:
- [verse/en/it/paradiso/15.txt](../../../verse/en/it/paradiso/15.txt)
- [commentary/en/paradiso/15.md](15.md)

### Translation (`15.txt`)

#### Issues

No major errors found.

- **l. 23 "along the radiant strip"** for *per la lista radïal*: *radial* means that the light runs along the radius of the cross, not out of its line (Wicksteed: "along the radial line"). All three translations have "radiant". Minor.
- **ll. 28–30**: Latin in the original (*O sanguis meus …*), here translated like the rest. The commentary speaks of a "Latin greeting" which the reader cannot see. The same in all three. See the cross-canto points.

#### Variant readings (no problem; recorded for reference)

- l. 36 "of my glory": *gloria*. Oelsner reads *grazia* ("grace"). Shared.
- l. 101 "no embroidered gowns": *gonne*. Oelsner reads *donne* ("dames decked out"). Shared.
- l. 44 *sfogato* (Oelsner *sfocato*) and l. 71 *arrisemi* (Oelsner *arrosemi*): no important difference. Shared.

### Commentary (`15.md`)

#### Line ranges and gaps

- **§3 `lines 25-27` / §4 `lines 28-63`**: the Latin greeting and the double opening of heaven (ll. 28–30) are discussed in §3. 25–30 / 31–63 would fit, as in `el/`.
- **§5 `lines 64-90` / §6 `lines 91-105`**: Alighiero on the terrace of pride (ll. 91–96) is discussed in §5. 64–96 / 97–105 would fit.
- **§9 `lines 130-135` / §10 `lines 136-148`**: the brothers and the wife (ll. 136–138) are discussed in §9. 130–138 / 139–148 would fit.

#### Content

- **Sardanapalus (ll. 107–108)**: not explained in any of the three commentaries. The reference has "general type of luxury". Shared omission.
- **ll. 112–117 (Bellincion Berti, the Nerli, the Vecchietti)**: not explained. Bellincion was the father of the "good Gualdrada" (*Inf.* xvi. 37). `eo/` names him an eminent Florentine; `el/` has nothing. Shared omission.
- **ll. 55–57 (five and six from the one)**: the comparison with numbers is not explained. Shared. Optional.
- **ll. 92–93 ("a hundred years and more")**: the reference notes that a document shows this Alighiero alive in 1201, so that Dante is slightly wrong. Shared. Optional.

#### Consistent with the references

- The lyre, the shooting star, Anchises and Aeneas, the mirror of God
- Alighiero as great-grandfather, the Badia, dowries, Monte Mario and the Uccellatoio
- Cianghella and Lapo, Cincinnatus and Cornelia, the Baptistery
- Conrad III and the Second Crusade, with fair caution on the biography

#### Priority

1. The ranges of §§3–6 and 9–10.
2. Sardanapalus and Bellincion Berti.

### Status (2026-12-25)

Applied to the commentary:

- Ranges → 25–30, 31–63; 64–96, 97–105; 130–138, 139–148.
- Sardanapalus (ll. 107–108) and Bellincion Berti, the Nerli and the Vecchietti (ll. 112–117) in §7.

Not applied:

- The numbers of ll. 55–57, and the date of Alighiero (ll. 92–93), both optional.

## Canto 16

References:
- Temple Classics (Wicksteed / Oelsner): [texts/en-paradiso/017-canto-16.md](../../../texts/en-paradiso/017-canto-16.md)

Targets:
- [verse/en/it/paradiso/16.txt](../../../verse/en/it/paradiso/16.txt)
- [commentary/en/paradiso/16.md](16.md)

### Translation (`16.txt`)

#### Issues

No major errors found.

- **l. 61 "One has become a Florentine"**: capital in the middle of a sentence (the line before ends in a comma). The same in `el/` («Κάποιος»).
- **l. 69 "as added food is of yours"** for *come del vostro il cibo che s'appone*: "yours" has nothing to refer to. The sense is "of your body's" (Wicksteed: "as piled on food is of the body's"). `eo/` («kiel de la via») is unclear in the same way; `el/` has «για το σώμα σας».
- **l. 123 "a good citizen Giuda, and Infangato"**: the word order of the Italian. "and Giuda and Infangato were already good citizens". Minor.

#### Variant readings (no problem; recorded for reference)

- l. 10 "that was first offered at Rome": *prima a Roma s'offerie*. Oelsner reads *prima Roma sofferie* ("that Rome was first to allow"). Shared.
- l. 69 *del vostro* (Oelsner *del corpo*) and l. 138 *puose* (Oelsner *posto*): the sense is the same. Shared.
- l. 38 "five hundred and fifty and thirty": the base text and Oelsner agree on *trenta*. The reference mentions *tre* (553) in some manuscripts, with a birth in 1106 instead of 1091. Shared.

### Commentary (`16.md`)

#### Line ranges and gaps

All line ranges are contiguous and fit the discussion.

#### Content

- **The riddles of the family list**: the text names many people only by a sign, and none of the three commentaries solves these:
  - l. 56: Baldo d'Aguglione and Fazio da Signa, who left the Whites for the Blacks in 1302. Baldo shut Dante out of the recall of 1311.
  - ll. 94–96: the gate with the "new treachery" is that of the Cerchi, the leaders of the Whites.
  - l. 103: the "column of vair" is the arms of the Pigli.
  - l. 105: "those who blush for the bushel" are the Chiaramontesi, one of whom gave false measure in the salt office (cf. *Purg.* xii. 105).
  - The reference explains all four. Shared omission.
- **ll. 112–114 (the fathers who grow fat in consistory)**: the Visdomini and Tosinghi, patrons of the bishop's revenues. Not explained; `el/` does so.
- **ll. 70–72 (the blind bull, one sword and five)**: not discussed. `el/` and `eo/` do so.
- **l. 144 ("the first time you came to the city")** and the date of the murder: 1216 here and in `el/`, 1215 in `eo/`. Both years are found in the sources. One should be used throughout.

#### Consistent with the references

- The mantle, the *voi* to Caesar, the Lady of Malehaut
- 580 returns of Mars and the year 1091, Mars and the Baptist, Church and Empire
- The Uberti and the Lamberti, the Adimari, Hugh of Tuscany, Giano della Bella
- The Amidei and Buondelmonte, the statue of Mars, the lily of 1251

#### Priority

1. l. 69 "of yours".
2. The four riddles (ll. 56, 94–96, 103, 105).
3. ll. 70–72, 112–114.

### Status (2026-12-25)

Applied to the commentary:

- The four riddles: Baldo d'Aguglione and Fazio da Signa (l. 56) in §5; the gate of the Cerchi (ll. 94–96), the Pigli (l. 103) and the Chiaramontesi (l. 105) in §7.
- The blind bull and the swords (ll. 70–72) in §6; the Visdomini and Tosinghi (ll. 112–114) in §8.

Not applied:

- The year of Buondelmonte's murder (1215 or 1216): both are found; one year for the three languages is left for the merge.

Still open (`verse/` is not changed):

- l. 69 "of yours".

## Canto 17

References:
- Temple Classics (Wicksteed / Oelsner): [texts/en-paradiso/018-canto-17.md](../../../texts/en-paradiso/018-canto-17.md)

Targets:
- [verse/en/it/paradiso/17.txt](../../../verse/en/it/paradiso/17.txt)
- [commentary/en/paradiso/17.md](17.md)

### Translation (`17.txt`)

#### Issues

No major errors found.

- **l. 13 "O dear root of mine"** for *O cara piota mia*: *piota* is the sole of the foot, or turf (Wicksteed: "Dear turf, wherein I root me"). All three translations have "root". A choice.
- **l. 130 "For if your voice will be troublesome"**: "if your voice is". Minor.

#### Variant readings (no problem; recorded for reference)

No variant that changes the sense. Oelsner reads *corrente* (l. 42), *vita* (l. 119), *fia* (l. 135) and *nascosa* (l. 141). Shared.

### Commentary (`17.md`)

#### Line ranges and gaps

- **§7 `lines 76-84` / §8 `lines 85-120`**: Cangrande's later deeds and the things "incredible" (ll. 85–93) belong to §7. 76–93 / 94–120 would fit. The same holds for `el/` and `eo/`.

#### Content

- **ll. 85–93 (the promise of Cangrande's greatness, kept silent)**: not discussed. `el/` alludes to them. The reference compares *Inf.* i. 100–111. Shared. Optional.
- **ll. 22–24 ("grave words")**: "Earlier encounters in Hell and Purgatory" without names. The reference gives the places (Farinata, Brunetto, Vanni Fucci, Oderisi). Shared. Optional.
- **l. 6 and ll. 100–102 (the lamp that changed its place, warp and weft)**: not explained. Shared. Optional.

#### Consistent with the references

- Phaethon and Clymene, foreknowledge and freedom, the ship on the river
- Hippolytus and Phaedra, the papal court, the condemnation of 1302
- La Lastra (1304) with due caution, Bartolomeo and Cangrande della Scala, the eagle on the ladder
- Clement V and Henry VII, the wind and the peaks, the *exemplum*

#### Priority

1. The range of §7 in the three commentaries.
2. ll. 85–93.

### Status (2026-12-25)

Applied to the commentary:

- Ranges §7/§8 → 76–93, 94–120.
- The promise of Cangrande's greatness, kept silent (ll. 85–93), at the end of §7.

Not applied:

- The places of the "grave words" (ll. 22–24), the lamp of l. 6 and the warp and weft (ll. 100–102), all optional.

## Canto 18

References:
- Temple Classics (Wicksteed / Oelsner): [texts/en-paradiso/019-canto-18.md](../../../texts/en-paradiso/019-canto-18.md)

Targets:
- [verse/en/it/paradiso/18.txt](../../../verse/en/it/paradiso/18.txt)
- [commentary/en/paradiso/18.md](18.md)

### Translation (`18.txt`)

#### Issues

- **ll. 91, 93 "LOVE JUSTICE" … "YOU WHO JUDGE THE EARTH"**: the Latin inscription is translated in all three verse files (`el/` «ΑΓΑΠΑΤΕ ΤΗ ΔΙΚΑΙΟΣΥΝΗ», `eo/` «AMU JUSTECON»). This breaks the picture of the canto. The souls form D, I and L (l. 78), five times seven letters (l. 88), and stop in the M of the fifth word (l. 94). None of this fits the translated words. The Latin *DILIGITE IUSTITIAM QUI IUDICATIS TERRAM* must stand in the text, with the translation in the commentary, where it already is.
- **l. 1 "rejoicing alone in his own thought"** for *solo del suo verbo*: *verbo* as the inner word (so also `el/`), or "discourse" (Wicksteed; `eo/`). A choice.

#### Variant readings (no problem; recorded for reference)

- l. 75 "now a round formation, now another": *or altra schiera*. Oelsner reads *or lunga* ("now a long, flock"). Shared.
- l. 54 *parlare* (Oelsner *parole*) and l. 126 *dietro* (Oelsner *retro*): the sense is the same. Shared.

### Commentary (`18.md`)

#### Line ranges and gaps

- **§7 `lines 94-111` / §8 `lines 112-120`**: ll. 112–114 complete the eagle and are discussed in §7 ("the remaining souls complete the figure"). 94–114 / 115–120 would fit. The same holds for `el/` (§8) and `eo/` (§6).

#### Content

- **The omens from the sparks (ll. 100–102)**: not explained. People struck a burning log and counted the sparks to learn how many lambs or florins they would get. Shared omission. Optional.
- **The lily on the M (ll. 112–114)**: not mentioned. Shared omission. Optional.

#### Consistent with the references

- The mirror, the "second aspect", the tree that lives from its summit
- Joshua, Maccabeus, Charlemagne and Roland, William and Rainouart, Godfrey, Robert Guiscard
- The blush and the white of Jupiter, *Wisdom* i. 1 with its 35 letters, *TERRAM*
- The eagle of the Empire, the painter without a teacher, excommunication, John XXII, the florin

#### Priority

1. The Latin inscription (ll. 91, 93) in the three translations.
2. The range of §7.

### Status (2026-12-25)

Applied to the commentary:

- Ranges §7/§8 → 94–114, 115–120.

Not applied:

- The omens from the sparks and the lily on the M (optional).

Still open (`verse/` is not changed):

- The Latin inscription (ll. 91, 93), translated in the verse.

## Canto 19

References:
- Temple Classics (Wicksteed / Oelsner): [texts/en-paradiso/020-canto-19.md](../../../texts/en-paradiso/020-canto-19.md)

Targets:
- [verse/en/it/paradiso/19.txt](../../../verse/en/it/paradiso/19.txt)
- [commentary/en/paradiso/19.md](19.md)

### Translation (`19.txt`)

#### Issues

No major errors found.

- **l. 120 "a blow of boar's hide"** for *di colpo di cotenna*: *cotenna* (boar's skin) stands for the boar itself. Word for word the English cannot be understood without the commentary. "from a boar's blow", as in `el/` and `eo/`. Minor.
- **l. 138 "have rendered bastard"** for *han fatte bozze*: *bozzo* is a cuckold (Wicksteed: "have made … cuckold"). "have dishonoured". Minor.

#### Variant readings (no problem; recorded for reference)

- l. 56 "enough to discern its source / far beyond": *discerna*. Oelsner reads *non discerna*. The sentence is then turned: God discerns far beyond what appears to our sight. The translations follow the base text. Shared.
- l. 52 "your sight": *vostra*. The reference translates *nostra* ("our sight") and mentions *vostra* as the other reading. Shared.
- ll. 116–117 "will set the pen in motion": *penna* as the recording pen. Wicksteed translates "wing", and gives "pen" as equally good in a note. A choice.

### Commentary (`19.md`)

#### Line ranges and gaps

All line ranges are contiguous and fit the discussion.

#### Content

- **ll. 91–99 (the stork and its young, the song that cannot be understood)**: they lie in §8 (91–111), but are not discussed. ll. 97–99 are the eagle's own summary of the whole answer. `el/` and `eo/` have a section on both.
- **ll. 34–39 (the falcon freed from its hood)**: not discussed in any of the three commentaries. Optional.
- **ll. 121–126 (the Scot and the Englishman, Spain and Bohemia)**: the kings are not named. They are Edward I and his Scottish opponents, Ferdinand IV of Castile and Wenceslaus II of Bohemia (cf. *Purg.* vii. 101–102). Shared omission.
- **ll. 133–135 (the shortened letters)**: not explained. A small man gets little space for many misdeeds. Shared. Optional.

#### Consistent with the references

- "I" and "we", the embers, the compass, Lucifer, the sea
- The man by the Indus, the judge's seat, the will of God as the measure of justice
- The Ethiopian and the Persians, Philip the Fair and the boar (1314), Albert in Bohemia
- Charles II with I and M, Frederick of Sicily, his uncle and brother, Denis, Haakon V, Milutin, Henry II of Cyprus

#### Priority

1. ll. 91–99.
2. ll. 121–126.

### Status (2026-12-25)

Applied to the commentary:

- The stork and the eagle's summary of its answer (ll. 91–99) at the start of §8; the Scot and the Englishman, Spain and Bohemia (ll. 121–126) at the end of §9.

Not applied:

- The falcon (ll. 34–39) and the shortened letters (ll. 133–135), optional.

## Canto 20

References:
- Temple Classics (Wicksteed / Oelsner): [texts/en-paradiso/021-canto-20.md](../../../texts/en-paradiso/021-canto-20.md)

Targets:
- [verse/en/it/paradiso/20.txt](../../../verse/en/it/paradiso/20.txt)
- [commentary/en/paradiso/20.md](20.md)

### Translation (`20.txt`)

#### Issues

No major errors found.

- **l. 94 "The kingdom of heaven"** for *Regnum celorum*: Latin in the original, from Matthew 11:12, translated like the rest. The same in all three. See the cross-canto points.
- **ll. 77–78 "at whose desire each thing becomes what it is"**: *al cui disio* as God's own desire. Wicksteed takes it as the creature's longing for God ("by longing for whom"). All three translations take the first sense. A choice.

#### Variant readings (no problem; recorded for reference)

No variant that changes the sense. Oelsner reads *lucenti* in l. 11. Shared.

### Commentary (`20.md`)

#### Line ranges and gaps

- **§1 `lines 1-21` / §2 `lines 22-39`**: the voice that rises through the neck and comes out of the beak (ll. 22–30) is discussed in §1. 1–30 / 31–39 would fit.
- **§8 `lines 100-111` / §9 `lines 112-129`**: Trajan's short second life, his faith and love (ll. 112–117) are discussed in §8. 100–117 / 118–129 would fit.

#### Content

- **ll. 73–78 (the lark)**: one of the best known similes of the *Paradiso*, not mentioned in any of the three commentaries. Shared omission.
- **ll. 13–15 (the flutes breathed on by holy thoughts)**: not discussed. Shared. Optional. The reference calls the passage much disputed.
- **ll. 103–105 (the feet to be pierced and the feet already pierced)**: the image is not explained, though the sense is given in §§8–9. Optional.

#### Consistent with the references

- The stars lit by the sun, the river and the instruments
- David and the ark, Trajan and the widow, Hezekiah's fifteen years, Constantine and the Donation
- William II (d. 1189), Ripheus in the *Aeneid*, "quiddity", Matthew 11:12
- Gregory the Great, the three virtues, predestination

#### Priority

1. The ranges of §§1–2 and 8–9.
2. The lark (ll. 73–78).

### Status (2026-12-25)

Applied to the commentary:

- Ranges → 1–30, 31–39; 100–117, 118–129.
- The lark (ll. 73–78) in §6.

Not applied:

- The flutes of ll. 13–15 and the pierced feet of ll. 103–105 (optional).

## Canto 21

References:
- Temple Classics (Wicksteed / Oelsner): [texts/en-paradiso/022-canto-21.md](../../../texts/en-paradiso/022-canto-21.md)

Targets:
- [verse/en/it/paradiso/21.txt](../../../verse/en/it/paradiso/21.txt)
- [commentary/en/paradiso/21.md](21.md)

### Translation (`21.txt`)

#### Issues

No major errors found.

- **l. 12 "a branch that a thunderbolt shatters"** for *fronda*: also "foliage" (Wicksteed). A choice.

#### Variant readings (no problem; recorded for reference)

- l. 26 "of its beloved ruler": *caro duce*. Oelsner reads *chiaro* ("illustrious"). Shared.
- l. 122 "and Peter the Sinner I was": *fu'* (= *fui*), as Oelsner. Many editions read *fu* ("was"), which makes Peter the Sinner another man. The commentary treats the problem with care. Shared.
- l. 19 *Qual savesse* (Oelsner *Chi sapesse*): the sense is the same. Shared.

### Commentary (`21.md`)

#### Line ranges and gaps

All line ranges are contiguous and fit the discussion.

#### Content

- **ll. 118–120 (the cloister that has become barren)**: not discussed. `el/` does so.
- **ll. 130–132 (the pastors who must be propped up, led and lifted from behind)**: only hinted at in §7. Shared. Optional.
- **§8 "The supplied wording makes both statements first-person"**: "supplied" looks like a word from the instructions to the writer. "The wording of the text" would do.

#### Consistent with the references

- Semele, Saturn in Leo, the Golden Age, Jacob's ladder, the jackdaws
- The silence and the smile, the seraph, Catria and Fonte Avellana, *latria*
- Peter Damian (1007–1072), Ostia (1057; the reference has 1058), the two Peters
- Cephas and the vessel of *Acts* ix. 15, the two beasts, the cry

#### Priority

1. ll. 118–120.

### Status (2026-12-25)

Applied to the commentary:

- The barren cloister (ll. 118–120) at the start of §8; "The supplied wording" → "The wording of the text" (§8).

Not applied:

- The pastors of ll. 130–132 (optional).

## Canto 22

References:
- Temple Classics (Wicksteed / Oelsner): [texts/en-paradiso/023-canto-22.md](../../../texts/en-paradiso/023-canto-22.md)

Targets:
- [verse/en/it/paradiso/22.txt](../../../verse/en/it/paradiso/22.txt)
- [commentary/en/paradiso/22.md](22.md)

### Translation (`22.txt`)

#### Issues

No major errors found.

- **l. 93 "white turned to black"** for *del bianco fatto bruno*: *bruno* is "dark" (Wicksteed: "dusky"). The same in `el/` («μαύρο»). Minor.
- **l. 85 "so yielding"** for *blanda*: the reference notes both senses, "seducing" and "easily seduced". A choice.

#### Variant readings (no problem; recorded for reference)

- l. 99 "it all swept upward": *in sù tutto s'avvolse*. Oelsner reads *tutto in su s'accolse* ("was all gathered upward"). Shared.
- l. 146 "from there": *quindi*. Oelsner reads *quivi* ("there"). Shared.
- l. 22 *ritornai* (Oelsner *dirizzai*): no important difference. Shared.

### Commentary (`22.md`)

#### Line ranges and gaps

All line ranges are contiguous and fit the discussion.

#### Content

- **ll. 142–144 (Hyperion's son, Maia and Dione)**: not explained in any of the three commentaries. They are the Sun, and Mercury and Venus called by the names of their mothers. The reference calls this "somewhat strange", and the reader cannot guess it. Shared omission.
- **ll. 139–141 (Latona's daughter without the shadow)**: the Moon and the discussion of Canto II. Not explained; `eo/` does so.
- **ll. 145–147 (Jupiter between his father and his son)**: Saturn and Mars. Not explained; `el/` does so.
- **ll. 115–117 (the sun in Gemini)**: the reference draws from this Dante's birthday, between 18 May and 17 June. Shared. Optional.
- **ll. 79–81 (worse than usury)**: not discussed. Shared. Optional.

#### Consistent with the references

- The mother, the sword, Benedict and Apollo at Monte Cassino, Macarius and Romuald
- The Empyrean outside space, Jacob's ladder, the den of thieves, *Acts* iii. 6, Psalm 114
- Gemini and free will, the *Dream of Scipio*, the little plot

#### Priority

1. ll. 139–147.

### Status (2026-12-25)

Applied to the commentary:

- The planets seen from above (ll. 139–147: the Moon without its shadow, Hyperion's son, Maia and Dione, Jupiter between Saturn and Mars) at the start of §10.

Not applied:

- Dante's birthday from the sun in Gemini (ll. 115–117) and "worse than usury" (ll. 79–81), optional.

## Canto 23

References:
- Temple Classics (Wicksteed / Oelsner): [texts/en-paradiso/024-canto-23.md](../../../texts/en-paradiso/024-canto-23.md)

Targets:
- [verse/en/it/paradiso/23.txt](../../../verse/en/it/paradiso/23.txt)
- [commentary/en/paradiso/23.md](23.md)

### Translation (`23.txt`)

#### Issues

No major errors found.

#### Variant readings (no problem; recorded for reference)

- l. 67 "it is no stretch of sea for a little boat": *pareggio*. Oelsner reads *pileggio* ("voyage"). The sense is nearly the same. Shared.
- l. 53 *grato* (Oelsner *grado*) and l. 125 *cima* (Oelsner *fiamma*, "with its flame"): no important difference. Shared.
- l. 60 *facea mero*: some editions add a second *il*, "and how bright the holy countenance made it". The reference mentions this. Optional. Shared.

### Commentary (`23.md`)

#### Line ranges and gaps

- **§9 `lines 121-126` / §10 `lines 127-139`**: the *Regina celi* (ll. 127–129) is discussed in §9. 121–129 / 130–139 would fit, as in `eo/`.
- **§7 `lines 88-105` / §8 `lines 106-120`**: Gabriel's speech runs from l. 103 to l. 108 and is cut in the middle. 88–111 / 112–120 would fit.

#### Consistent with the references

- The bird, the triumph and the harvest, Trivia, 1 *Corinthians* i. 24
- Lightning and ecstasy, the Muses, the leap, the boat, John 1:14, the lilies as apostles
- Gabriel, the Primum Mobile, the child after the milk, *Regina celi*
- Babylon, *Matthew* xvi. 19, the old and the new covenant

#### Priority

1. The range of §9.

### Status (2026-12-25)

Applied to the commentary:

- Ranges → 88–111, 112–120; 121–129, 130–139.

## Canto 24

References:
- Temple Classics (Wicksteed / Oelsner): [texts/en-paradiso/025-canto-24.md](../../../texts/en-paradiso/025-canto-24.md)

Targets:
- [verse/en/it/paradiso/24.txt](../../../verse/en/it/paradiso/24.txt)
- [commentary/en/paradiso/24.md](24.md)

### Translation (`24.txt`)

#### Issues

No major errors found.

- **l. 133 "And for such belief"**: capital after a semicolon (l. 132). The base text has a small *e*. Minor.
- **l. 59 "before the high captain"** for *l'alto primipilo*: the first centurion of a legion. "captain" loses the image, `eo/` has «ĉefcenturiestro». Minor.
- **l. 117 "the highest leaves"** for *l'ultime fronde*: "the last leaves", the end of the examination. Minor.
- **l. 113 'We praise God'** for *'Dio laudamo'*: the *Te Deum*. The reader of the three translations cannot recognise it, and no commentary names it. Shared.

#### Variant readings (no problem; recorded for reference)

- l. 12 "flaming, as they turned": *a volte*. Oelsner reads *forte* ("mightily"). Shared.
- l. 19 "as most precious": *di più carezza*. Oelsner reads *bellezza* ("of most beauty"). Shared.
- l. 60 *bene espressi* (Oelsner *esser espressi*) and l. 143 (*la mente mi sigilla*, Oelsner *nella mente mi sigilla*): the sense is the same. Shared.
- l. 138 "made you holy": *almi*. Wicksteed translates "fosterers", and calls "holy" the more usual rendering. A choice.

### Commentary (`24.md`)

#### Line ranges and gaps

- **§8 `lines 97-108` / §9 `lines 109-141`**: Peter's poverty and the vine that became a thornbush (ll. 109–111) are discussed in §8. 97–111 / 112–141 would fit, as in `el/` and `eo/`.

#### Content

- **ll. 112–114 (the *Te Deum* of the court)**: not discussed. Shared omission.
- **ll. 124–126 (the younger feet)**: the race of Peter and John to the tomb (*John* xx. 3–6) is not explained in any of the three commentaries. Shared omission.

#### Consistent with the references

- *Revelation* 19:9, the clock, the folds and the colour, the keys, the walk on the water
- The bachelor and the master, *Hebrews* 11:1 and its attribution, substance and argument
- The coin, the parchments, the circle in the proof, Augustine's *City of God* xxii
- The unmoved mover, "are" and "is", the three circles

#### Priority

1. ll. 112–114 and 124–126.
2. The range of §8.

### Status (2026-12-25)

Applied to the commentary:

- Ranges §8/§9 → 97–111, 112–141.
- The *Te Deum* (ll. 112–114) and the younger feet (ll. 124–126, *John* xx. 3–6) in §9.

## Canto 25

References:
- Temple Classics (Wicksteed / Oelsner): [texts/en-paradiso/026-canto-25.md](../../../texts/en-paradiso/026-canto-25.md)

Targets:
- [verse/en/it/paradiso/25.txt](../../../verse/en/it/paradiso/25.txt)
- [commentary/en/paradiso/25.md](25.md)

### Translation (`25.txt`)

#### Issues

No major errors found.

- **l. 134 "the oars, before repeatedly striking the water"** for *li remi, pria ne l'acqua ripercossi*: *pria* means "until then". As it stands, the oars rest before they strike. "the oars, which until then had struck the water".
- **l. 98 'Let them hope in you'** for *'Sperent in te'*: Latin in the original (*Psalm* ix), and translated in l. 73. `eo/` keeps the Latin here. The same in `el/`. See the cross-canto points.

#### Variant readings (no problem; recorded for reference)

- l. 33 "showed greater favor to the three": *fé più carezza*. Oelsner reads *chiarezza* ("gave more light"). Shared.
- ll. 107, 109 *a nota … ne la rota*: Oelsner has the two words in the opposite order. Shared.
- l. 3 *molti anni* (Oelsner *più anni*): no important difference. Shared.

### Commentary (`25.md`)

#### Line ranges and gaps

- **§2 `lines 10-18` / §3 `lines 19-48`**: the greeting of the two apostles like doves (ll. 19–24) is discussed in §2. 10–27 / 28–48 would fit.

#### Content

- **ll. 100–102 (the crystal in Cancer)**: not explained. `eo/` does so: the light is as bright as a second sun, which would leave no night for a month of winter.
- **l. 77 (the epistle)**: the reference names the passage, *James* i. 12 (and i. 5 for l. 29). Shared. Optional.

#### Consistent with the references

- Exile in 1302, the font of San Giovanni, Santiago de Compostela, the three apostles
- The three questions, Egypt and Jerusalem, Peter Lombard, *Psalm* 9, the two men called James
- *Isaiah* 61:7 and *Revelation*, the pelican, *John* 21, the two robes

#### Priority

1. l. 134.
2. ll. 100–102.
3. The range of §2.

### Status (2026-12-25)

Applied to the commentary:

- Ranges §2/§3 → 10–27, 28–48.
- The crystal in Cancer (ll. 100–102) in §8.

Not applied:

- *James* i. 12 and i. 5 for ll. 77 and 29 (optional).

Still open (`verse/` is not changed):

- l. 134 "before repeatedly striking the water".

## Canto 26

References:
- Temple Classics (Wicksteed / Oelsner): [texts/en-paradiso/027-canto-26.md](../../../texts/en-paradiso/027-canto-26.md)

Targets:
- [verse/en/it/paradiso/26.txt](../../../verse/en/it/paradiso/26.txt)
- [commentary/en/paradiso/26.md](26.md)

### Translation (`26.txt`)

#### Issues

- **l. 134 "I was the earthly name of the highest good"** for *I s'appellava in terra il sommo bene*: the first name of God is *I*, but in English the line reads as if Adam said "I was …". The name must be marked: "*I* was the name on earth of the highest good" or "On earth the highest good was called *I*". `el/` has it in quotation marks. This is the most serious point of the canto.
- **l. 78 "which shone from more than a thousand miles away"** for *che rifulgea da più di mille milia*: Beatrice stands beside him. Her eyes shine over more than a thousand miles (`eo/` «rebrilis pli ol mil mejlojn»).
- **l. 48 "the highest of your loves looks towards God"** for *d'i tuoi amori a Dio guarda il sovrano*: *guarda* as indicative. Wicksteed takes it as an imperative ("of thy loves keep for God the sovereign one"). Both are in use. All three translations have the first. A choice.
- **l. 73 "recoils from what he sees"** for *aborre*: Wicksteed has "confoundeth" (does not make out), which suits l. 75 better. The same in `el/` and `eo/`. A choice.

#### Variant readings (no problem; recorded for reference)

- l. 17 "Alpha and O": *Alfa e O*. Oelsner reads *Omega*. Shared.
- l. 75 *non* (Oelsner *nol*), l. 109 *udir* (Oelsner *saper*) and l. 125 *innanzi che* (Oelsner *innanzi assai ch'*, "long before"): no important difference. Shared.

### Commentary (`26.md`)

#### Line ranges and gaps

- **§1 `lines 1-9` / §2 `lines 10-18`**: Ananias (ll. 10–12) is discussed in §1. 1–12 / 13–18 would fit, as in `el/` and `eo/`.

#### Content

- **l. 53 ("the eagle of Christ")**: John, by the symbol of the evangelist. Not explained in any of the three commentaries. Shared omission.
- **ll. 43–45 (the lofty proclamation)**: given as the prologue of John's Gospel, without a word of doubt. The reference thinks of *Revelation* i. 8, and mentions 1 *John* iv. 16 as well. Shared. Optional.
- **ll. 97–102 (the animal under a cover)**: not discussed. Shared. Optional.

#### Consistent with the references

- *Acts* 9, Alpha and Omega, Aristotle, *Exodus* 33:19, the garden
- Adam made full-grown, daughter and daughter-in-law, the truthful mirror
- 4,302 and 930 years, 6,498 before 1300, *De vulgari eloquentia*, Horace, six to seven hours in Eden

#### Priority

1. l. 134 "I was".
2. l. 78.
3. "the eagle of Christ" (l. 53).

### Status (2026-12-25)

Applied to the commentary:

- Ranges §1/§2 → 1–12, 13–18.
- "The eagle of Christ" (l. 53) explained as John in §4.

Not applied:

- *Revelation* i. 8 for ll. 43–45, and the animal under a cover (ll. 97–102), optional.

Still open (`verse/` is not changed):

- l. 134 "I was", l. 78.

## Canto 27

References:
- Temple Classics (Wicksteed / Oelsner): [texts/en-paradiso/028-canto-27.md](../../../texts/en-paradiso/028-canto-27.md)

Targets:
- [verse/en/it/paradiso/27.txt](../../../verse/en/it/paradiso/27.txt)
- [commentary/en/paradiso/27.md](27.md)

### Translation (`27.txt`)

#### Issues

No major errors found.

- **ll. 133–135 "one … loves and listens to / his mother, who, with speech complete, / then longs to see her buried"**: "who" follows "mother", so that the mother seems to be the one who longs. "and later, when his speech is complete, longs …". The same in `eo/` («sian patrinon, kiu …»); `el/` has it right.
- **l. 108 "begins here as from its boundary"** for *come da sua meta*: "starting point" (Wicksteed, `el/`, `eo/`) suits "begins" better. Minor.

#### Variant readings (no problem; recorded for reference)

- l. 144 "will send forth such rays": *raggeran*. Oelsner reads *ruggiran* ("will roar"). An old crux. Shared.
- ll. 136–138: the "fair daughter" of the sun. Wicksteed thinks of humanity, others of Circe or the Church. Shared.

### Commentary (`27.md`)

#### Line ranges and gaps

- **§2 `lines 10-27` / §3 `lines 28-54`**: the reddening of heaven and Beatrice's change (ll. 28–36) are discussed in §2. 10–36 / 37–54 would fit. The same holds for `el/` (4–36 / 37–54) and `eo/`.

#### Content

- **ll. 136–138 (the white skin turned black, the fair daughter of the sun)**: one of the darkest places of the poem, and not mentioned in any of the three commentaries. Shared omission.
- **ll. 79–81 (the arc of the first clime)**: Dante has turned through a quarter of the sky, six hours, since Canto XXII. Not explained. The reference has maps. Shared omission.
- **ll. 35–36 (the eclipse when the supreme power suffered)**: the darkness at the Crucifixion. Not explained. Shared. Optional.

#### Consistent with the references

- Boniface VIII and the vacant seat, Linus and Cletus, the keys, the seals and simony
- John XXII and Clement V, Scipio, Capricorn, Ulysses and Europa, Leda's nest
- The Primum Mobile as "first moved", ten with its half and fifth, time and Aristotle
- The plums, the Julian year and the hundredth of a day, *fortuna* as storm

#### Priority

1. ll. 133–135.
2. ll. 136–138.
3. The range of §2.

### Status (2026-12-25)

Applied to the commentary:

- Ranges §2/§3 → 10–36, 37–54.
- The arc of the first clime, six hours since Canto xxii (ll. 79–81), in §5; the white skin turned black and the daughter of the Sun (ll. 136–138) in §9.

Not applied:

- The eclipse at the Crucifixion (ll. 35–36), optional.

Still open (`verse/` is not changed):

- ll. 133–135 ("who" after "mother"); the commentary reads the lines rightly.

## Canto 28

References:
- Temple Classics (Wicksteed / Oelsner): [texts/en-paradiso/029-canto-28.md](../../../texts/en-paradiso/029-canto-28.md)

Targets:
- [verse/en/it/paradiso/28.txt](../../../verse/en/it/paradiso/28.txt)
- [commentary/en/paradiso/28.md](28.md)

### Translation (`28.txt`)

#### Issues

No major errors found.

- **l. 37 "And that one had the purest flame"**: capital after a semicolon (l. 36). The base text has a small *e*. Minor.

#### Variant readings (no problem; recorded for reference)

- l. 118 "perpetually warbles 'Hosanna'": *sberna*. Oelsner reads *sverna* ("unwinters", sings in spring). The sense is close. Shared.
- l. 121 "the other divine beings": *l'altre dee*. Oelsner reads *le tre dee* ("the three divinities"). Shared.
- l. 55 *come* (Oelsner *perchè*) and l. 127 *s'ammirano* (Oelsner *rimirano*): no important difference. Shared.

### Commentary (`28.md`)

#### Line ranges and gaps

- **§2 `lines 13-18` / §3 `lines 19-45`**: §2 quotes and discusses ll. 41–42 (the point on which heaven depends), which lie in §3. The same holds for `el/` and `eo/` (in `eo/` l. 42, in §4). A cross-reference ("see lines 41–42 below") or a move would cure this.

#### Content

- **ll. 31–33 (Juno's messenger)**: Iris, the rainbow. Not explained in any of the three commentaries. Without this the size of the seventh circle cannot be understood. Shared omission.
- **ll. 22–24 (the halo)**: not discussed. Optional. Shared.
- **ll. 79–87 (Boreas from his gentler cheek)**: not discussed. `el/` and `eo/` do so in part.

#### Consistent with the references

- The mirror, the point without parts, Aristotle's first principle
- Seraphim and Primum Mobile, the reversal, *virtù* as power, the chessboard
- Vision before love (Aquinas), Aries in autumn, *dee*, the nine orders
- Pseudo-Dionysius, Gregory, Paul in 2 *Corinthians* 12

#### Priority

1. Iris (ll. 31–33).
2. The quotation of ll. 41–42.

### Status (2026-12-25)

Applied to the commentary:

- The quote of ll. 41–42 and its paragraphs moved from §2 to §3 (19–45).
- Iris (ll. 31–33) in §3; Boreas from his gentler cheek (ll. 79–87) in §6.

Not applied:

- The halo of ll. 22–24 (optional).

## Canto 29

References:
- Temple Classics (Wicksteed / Oelsner): [texts/en-paradiso/030-canto-29.md](../../../texts/en-paradiso/030-canto-29.md)

Targets:
- [verse/en/it/paradiso/29.txt](../../../verse/en/it/paradiso/29.txt)
- [commentary/en/paradiso/29.md](29.md)

### Translation (`29.txt`)

#### Issues

No major errors found.

- **l. 33 "in the world in which pure actuality was produced"** for *nel mondo in che puro atto fu produtto*: "in which" now belongs to "world". *In che* refers to *quelle* (the substances): "those in which pure act was produced were highest in the world". `el/` («στις οποίες») and `eo/` («en kiuj») have it right.
- **l. 22 "joined together and unmixed"** for *congiunte e purette*: sounds like a contradiction. The sense is "together, and each pure". Wicksteed: "united and in purity". Minor.
- **l. 112 "resounded in their cheeks"**: *guance* by a figure for mouths. Wicksteed: "lips". Minor.

#### Variant readings (no problem; recorded for reference)

- l. 100 "and he lies, for the light hid itself": *e mente, ché*. Oelsner reads *ed altri che* ("and others, that the light concealed itself"). There the third opinion is only a second fable. Here it is the truth, and all three commentaries build on this reading. Worth a word. Shared.
- l. 47 "were created": *creati*. Oelsner *eletti* ("chosen"). l. 51 *alimenti* (Oelsner *elementi*), the same sense. Shared.
- l. 123 "would rush": *correrebbe* (Oelsner *converrebbe*). l. 140 *d'amar* (Oelsner *d'amor*). Shared.

### Commentary (`29.md`)

#### Line ranges and gaps

- **§1 `lines 1-3` / §2 `lines 4-18` / §3 `lines 19-36`**: the end of the comparison and Beatrice's silence (ll. 4–9) are discussed in §1, and "neither before nor after" (ll. 19–21) in §2. 1–9 / 10–21 / 22–36 would fit. The same holds for `eo/`, and in part for `el/` (10–21 / 22–45).
- **§8 `lines 97-111` / §9 `lines 112-126`**: the shield and lances and the jokes (ll. 112–117) are discussed in §8. 97–117 / 118–126 would fit.

#### Content

- **ll. 103–104 (Lapi and Bindi)**: the commonest names in Florence. Not explained in any of the three commentaries. Shared omission.
- **ll. 49–51 (what the fallen angels disturbed)**: the earth, or prime matter by Wicksteed's note. Not discussed. Optional.

#### Consistent with the references

- Sun and moon on the horizon in Aries and Libra, *Subsisto*, creation outside time
- Form, matter and the two joined, Jerome's opinion, the movers
- Lucifer at the centre, grace and merit, the memory of angels
- The darkness and the Passover moon, the devil in the hood, Anthony the Abbot, *Daniel* 7

#### Priority

1. l. 33 "in which".
2. The ranges of §§1–3 and 8–9.

### Status (2026-12-25)

Applied to the commentary:

- Ranges → 1–9, 10–21, 22–36; 97–117, 118–126.
- Lapi and Bindi (ll. 103–105) in §8.

Not applied:

- What the fallen angels disturbed (ll. 49–51), optional.

Still open (`verse/` is not changed):

- l. 33 "in which".

## Canto 30

References:
- Temple Classics (Wicksteed / Oelsner): [texts/en-paradiso/031-canto-30.md](../../../texts/en-paradiso/031-canto-30.md)

Targets:
- [verse/en/it/paradiso/30.txt](../../../verse/en/it/paradiso/30.txt)
- [commentary/en/paradiso/30.md](30.md)

### Translation (`30.txt`)

#### Issues

- **l. 2 "the sixth hour burns for us"** for *Forse semilia miglia di lontano / ci ferve l'ora sesta*: noon burns some six thousand miles away *from* us, and it is dawn where we are. "for us" is literal for *ci*, but turns the sense around, since at the place of the vision it is just before dawn. "away from us" (Wicksteed). The same in `eo/`. `el/` («μακριά από μας») has it right.
- **l. 6 "loses its appearance even at this depth"** for *perde il parere infino a questo fondo*: the star ceases to be seen as far down as here. "is no longer seen down here". Minor.

#### Variant readings (no problem; recorded for reference)

- l. 111 *nel verde* (Oelsner *nell'erbe*), l. 125 *e dilata* (Oelsner *si dilata*), l. 148 *intrar* (Oelsner *esser*): no important difference. Shared.

### Commentary (`30.md`)

#### Line ranges and gaps

- **§5 `lines 55-66` / §6 `lines 67-81`**: the return of the sparks into the river (ll. 67–69) is discussed in §5. 55–69 / 70–81 would fit.

#### Content

- **ll. 1–3 (six thousand miles)**: the reckoning is not explained in any of the three commentaries: the sun moves over about a quarter of the earth's circumference (20,400 miles) from sunrise to noon, so that this is about an hour before dawn. Shared omission. Optional.
- **ll. 106–108 (the ray reflected from the top of the First Moved)**: not discussed. The reference has a note on it. Optional. Shared.

#### Consistent with the references

- Dawn as handmaid, the point that is enclosed and encloses, Beatrice's beauty
- The Empyrean, the two hosts and their bodies, *salute*, *Revelation* 22, *Psalm* 36
- Drinking with the eyes, the rose, near and far, the white robes
- Henry VII (1308, 1310, 1312, 1313), Clement V (1314), Boniface VIII, Simon Magus

#### Priority

1. l. 2 "for us".

### Status (2026-12-25)

Applied to the commentary:

- Ranges §5/§6 → 55–69, 70–81.

Not applied:

- The six thousand miles (ll. 1–3) and the ray of ll. 106–108, optional.

Still open (`verse/` is not changed):

- l. 2 "for us".

## Canto 31

References:
- Temple Classics (Wicksteed / Oelsner): [texts/en-paradiso/032-canto-31.md](../../../texts/en-paradiso/032-canto-31.md)

Targets:
- [verse/en/it/paradiso/31.txt](../../../verse/en/it/paradiso/31.txt)
- [commentary/en/paradiso/31.md](31.md)

### Translation (`31.txt`)

#### Issues

No major errors found.

- **l. 41 "certainly between that and joy it gave me"**: small letter after the "!" of l. 40. The base text has a capital (*Certo tra esso*), as a new sentence begins. The same in `eo/` («certe»). `el/` («Βέβαια») has it right. Minor.

#### Variant readings (no problem; recorded for reference)

- l. 46 "passing through the living light": *su per* with a comma before it. Oelsner reads *sì per* ("so, traversing the living light") as the second half of the comparison. The sense is close. Shared.
- l. 105 "because of his long-standing hunger": *fame*. Oelsner reads *fama* ("because of ancient fame"). All three commentaries build on the hunger. Worth a word. Shared.
- l. 20 *moltitudine* (Oelsner *plenitudine*), l. 49 *a carità süadi* (Oelsner *di carità ... suadi*), l. 54 *fiso* (Oelsner *il viso*), l. 120 *soverchia* (Oelsner *soperchian*), l. 140 *caler* (Oelsner *calor*): no important difference. Shared.

### Commentary (`31.md`)

#### Line ranges and gaps

- **§5 `lines 43-60` / §6 `lines 61-78`**: that Beatrice has sent Bernard (ll. 65–66) is discussed in §5. 43–66 / 67–78 would fit. `eo/` has the same (46–60 / 61–93). `el/` has 46–66.
- **§7 `lines 79-90` / §8 `lines 91-102`**: Beatrice's smile and her turning to the fountain (ll. 91–93) are discussed in §7. 79–93 / 94–102 would fit.
- **§9 `lines 103-105` / §10 `lines 106-142`**: Bernard's living charity (ll. 109–111) is discussed in §9. 103–111 / 112–142 would fit. The same holds for `el/` and `eo/` (103–108 / 109–142).

#### Content

- **ll. 31–33 (Helice and her son)**: Callisto and Arcas, the Great Bear and Boötes, that is, the far north. Not explained in any of the three commentaries (only "northern peoples"). Shared omission.
- **ll. 35–36 (the Lateran)**: why it stands for Rome is not explained. The reference has a long note. Shared omission.
- **ll. 43–48 (the pilgrim in the temple of his vow)**: stands in §5 without a word. `el/` and `eo/` have a whole section on it.
- **ll. 118–126 (dawn and Phaethon's chariot-pole)**: the pole is not explained. `eo/` mentions the sun's chariot. Optional.

#### Consistent with the references

- The rose and the redeemed, the Church as bride, the bees and the angels
- Trinity and storm, Florence and the just people, Bernard of Clairvaux
- *Inferno* II, freedom and servitude, Marian devotion
- The Veronica at Saint Peter's, the oriflamme as a French royal standard

#### Priority

1. The ranges of §§5–9.
2. Helice and the Lateran.

### Status (2026-12-25)

Applied to the commentary:

- Ranges → 43–66, 67–78; 79–93, 94–102; 103–111, 112–142.
- Helice and her son, and the Lateran (ll. 31–36), in §4; the pilgrim in the temple of his vow (ll. 43–48) at the start of §5.

Not applied:

- Phaethon's chariot-pole (ll. 118–126), optional.

## Canto 32

References:
- Temple Classics (Wicksteed / Oelsner): [texts/en-paradiso/033-canto-32.md](../../../texts/en-paradiso/033-canto-32.md)

Targets:
- [verse/en/it/paradiso/32.txt](../../../verse/en/it/paradiso/32.txt)
- [commentary/en/paradiso/32.md](32.md)

### Translation (`32.txt`)

#### Issues

No major errors found.

- **ll. 124–126 "to whom Christ the keys / entrusted of this lovely flower"**: the Italian word order is kept against English syntax. "to whom Christ entrusted / the keys of this lovely flower". The same in `el/` and `eo/`. See the cross-canto points.
- **l. 1 "Absorbed in his delight"** for *Affetto al suo piacer*: *piacer* is the beloved object, Mary (Wicksteed: "With his love fixed on his Delight"). "his delight" can be read as his own feeling. `el/` («στη χαρά της θεωρίας του») and `eo/` go that way too. Minor. Shared.

#### Variant readings (no problem; recorded for reference)

- l. 44 "spirits released": *ascolti*. Oelsner *assolti*, the same sense (set free from the body). l. 50 *discioglierò* (Oelsner *ti solverò*). Shared.

### Commentary (`32.md`)

#### Line ranges and gaps

- **§2 `lines 7-24` / §3 `lines 25-36` / §4 `lines 37-45` / §5 `lines 46-69`**: the empty seats (ll. 25–27) are discussed in §2, the equal filling (ll. 37–39) in §3, the childish faces and Dante's doubt (ll. 46–51) in §4. 7–27 / 28–39 / 40–51 / 52–69 would fit.
- **§7 `lines 85-96` / §8 `lines 97-120` / §9 `lines 121-138`**: the answer of the court (ll. 97–99) is discussed in §7, and Adam's taste, Peter's keys, John and Moses (ll. 121–132) in §8. 85–99 / 100–132 / 133–138 would fit.

#### Content

- **ll. 70–72 (the color of the hair of such grace)**: Esau's red hair, or the "complexion" of grace by the reference. Not explained in any of the three commentaries, although it is the hardest line of the passage. Shared omission.
- **l. 84**: the reference notes that the historical Bernard shrank from the conclusion about unbaptized children. Not mentioned. Optional. Shared.

#### Consistent with the references

- Eve and Mary, *Miserere*, Ruth as David's great-grandmother, Rachel
- John the Baptist's two years in Limbo, Jacob and Esau, *Romans* 9
- The three ages, circumcision and baptism, Limbo
- Gabriel, Adam and Peter as roots, John and Moses, Anne, Lucy and *Inferno* II

#### Priority

1. The ranges of §§2–5 and 7–9.
2. ll. 70–72.

### Status (2026-12-25)

Applied to the commentary:

- Ranges → 7–27, 28–39, 40–51, 52–69; 85–99, 100–132, 133–138.
- "The color of the hair" of grace (ll. 70–72: Esau, or the quality of grace) at the start of §6.

Not applied:

- The historical Bernard on unbaptized children (l. 84), optional.

## Canto 33

References:
- Temple Classics (Wicksteed / Oelsner): [texts/en-paradiso/034-canto-33.md](../../../texts/en-paradiso/034-canto-33.md)

Targets:
- [verse/en/it/paradiso/33.txt](../../../verse/en/it/paradiso/33.txt)
- [commentary/en/paradiso/33.md](33.md)

### Translation (`33.txt`)

#### Issues

No major errors found.

- **ll. 71–72 "a single spark of your glory / I may leave"** for *ch'una favilla sol de la tua gloria / possa lasciare*: the subject is the tongue ("so powerful that it may leave"). The same in `el/`. `eo/` keeps the tongue («ĝi povu lasi»). Minor.
- **l. 122 "beside my conception! And this"**: capital after "!". The base text has a small *e questo*. The same in `el/` and `eo/`. Minor.

#### Variant readings (no problem; recorded for reference)

- l. 56 "than speech reveals": *che 'l parlar mostra*. Oelsner reads *nostro* ("than our speech"). Shared.
- l. 48 "brought … to its height": *finii*. An old crux: brought to its height, or came to an end (Wicksteed: "quenched"). All three take the first. Shared.
- l. 90 "what I say is a mere glimmer": *è un semplice lume*. Wicksteed takes the other accepted sense: "what I tell of is one simple flame", that is, all things fused in one undivided light. That sense fits §6 of the commentaries (unity) better. Worth a word. Shared.

### Commentary (`33.md`)

#### Line ranges and gaps

- **§9 `lines 127-135` / §10 `lines 136-145`**: the wish to see how the image fits the circle (ll. 136–138) is discussed in §9. 127–138 / 139–145 would fit. The same holds for `el/` and `eo/` (121–138 / 139–145).

#### Content

- **ll. 1–39**: the prayer is well covered. That Bernard's own homilies on Mary stand behind it could be added. Optional.

#### Consistent with the references

- Virgin and mother, charity at noon and hope below, grace that runs ahead
- The Sibyl's leaves (*Aeneid*), one volume, substance and accident, the Argo
- The Trinity and the *Filioque*, knowing and loving, the squaring of the circle
- "stars" at the end of all three canticles

#### Priority

No urgent issues.

### Status (2026-12-25)

Applied to the commentary:

- Ranges §9/§10 → 127–138, 139–145.

Not applied:

- Bernard's homilies on Mary behind the prayer (optional).
