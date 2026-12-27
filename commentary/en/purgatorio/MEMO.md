# Review Memo

Review notes on the AI-generated English translation (`verse/en/it/purgatorio/*.txt`) and commentary (`commentary/en/purgatorio/*.md`) of all 33 cantos, made on 2026-12-27 after the four commentaries (English, Greek, Esperanto and Japanese) were merged into the same content and the translations aligned with them (`dante-la-el` 6419d0e, `dante-commentary` 344c1ca). The two were read against each other, against the other three languages, against the base text, and, where a line was in doubt, against Okey's translation and Oelsner's notes (Temple Classics). This memo replaces the one written before the merge. The translation and the commentary were fixed by these notes on 2026-12-27: each canto with findings ends with a status of what was applied and what was not. The findings describe the text before the fixes.

Points shared by the languages are written fully here, and the memos of the other languages ([el](../../el/purgatorio/MEMO.md), [eo](../../eo/purgatorio/MEMO.md), and `astra/purgatorio/MEMO.md` in `dante-commentary`) refer to this one. A point that does not concern the English is written in the memo of each language it concerns.

This memo has 35 points: 3 medium (likely to mislead, or the translation and the commentary contradict each other), and 32 low (wording, spelling, punctuation, or a choice between possible readings). “l.” is a line of the poem; “line” is a line of the commentary file. Present wording is in `code` type. The cross-canto points at the end are not counted. A few points still open in the old memo are carried over and marked so; its other open points are resolved by the merge or are accepted choices.

The fixes are complete: 33 of the 35 points are settled, and 2 are left as they are on purpose, with the reason in the status of the canto (canto 15, l. 59; canto 30, l. 115). The points across cantos at the end stay open until the check across all 100 cantos.

Not verified: The translation of all cantos was read twice, line by line, against the base text; the commentary was read twice in full only for cantos 1–6, and once for cantos 7–33. Dante's *Convivio* itself was not opened (see canto 16).

Note: the reference edition is 100+ years old, so scholarly consensus may have shifted. A difference from it is not necessarily an error.

Base text: the translations are made from the Italian of [dante-corpus](https://github.com/7shi/dante-corpus) (Project Gutenberg ebook 1000), not from the text printed in the reference. Where the readings differ (see [glossary/variants.tsv](../../../glossary/variants.tsv)), the translation is judged by the base text. The following also come from the base text and are not listed as errors: a period or comma after `?` / `!` and a closing quotation mark (`?».`, `?”,`), and a lowercase letter after `?` or `!` within a sentence.

## Canto 1

References:
- Okey / Oelsner (Temple Classics): [texts/en-purgatorio/002-canto-01.md](../../../texts/en-purgatorio/002-canto-01.md)

Targets:
- [verse/en/it/purgatorio/01.txt](../../../verse/en/it/purgatorio/01.txt)
- [commentary/en/purgatorio/01.md](01.md)

### Translation (`01.txt`)

- **l. 133** `Here he girded me` (Low). “Here” for *quivi*. *Quivi mi cinse* is “there”, told from after the journey. The other three languages have “there”. Suggested: “There he girded me as another had wished:”

### Commentary (`01.md`)

- No issues found.

### Priority

- Low-priority points only.

### Status (2026-12-27)

Applied:
- As suggested: l. 133.

## Canto 2

References:
- Okey / Oelsner (Temple Classics): [texts/en-purgatorio/003-canto-02.md](../../../texts/en-purgatorio/003-canto-02.md)

Targets:
- [verse/en/it/purgatorio/02.txt](../../../verse/en/it/purgatorio/02.txt)
- [commentary/en/purgatorio/02.md](02.md)

### Translation (`02.txt`)

- No issues found.

### Commentary (`02.md`)

- No issues found.

### Priority

- Nothing to do.

## Canto 3

References:
- Okey / Oelsner (Temple Classics): [texts/en-purgatorio/004-canto-03.md](../../../texts/en-purgatorio/004-canto-03.md)

Targets:
- [verse/en/it/purgatorio/03.txt](../../../verse/en/it/purgatorio/03.txt)
- [commentary/en/purgatorio/03.md](03.md)

### Translation (`03.txt`)

- No issues found.

### Commentary (`03.md`)

- No issues found.

### Priority

- Nothing to do.

## Canto 4

References:
- Okey / Oelsner (Temple Classics): [texts/en-purgatorio/005-canto-04.md](../../../texts/en-purgatorio/005-canto-04.md)

Targets:
- [verse/en/it/purgatorio/04.txt](../../../verse/en/it/purgatorio/04.txt)
- [commentary/en/purgatorio/04.md](04.md)

### Translation (`04.txt`)

- **l. 137** `see that there has been reached`, **l. 138** `the meridian by the sun` (Low). An inverted passive that is hard to read. *vedi ch'è tocco / meridïan dal sole*. The construction follows the Italian, but it is not natural in English. Suggested: “see, the sun has touched / the meridian”.

### Commentary (`04.md`)

- No issues found.

### Priority

- Low-priority points only.

### Status (2026-12-27)

Applied:
- As suggested: ll. 137–138.

## Canto 5

References:
- Okey / Oelsner (Temple Classics): [texts/en-purgatorio/006-canto-05.md](../../../texts/en-purgatorio/006-canto-05.md)

Targets:
- [verse/en/it/purgatorio/05.txt](../../../verse/en/it/purgatorio/05.txt)
- [commentary/en/purgatorio/05.md](05.md)

### Translation (`05.txt`)

- **l. 4** `there seems not to shine`, **l. 5** `the ray from the left upon the lower one` (Medium). The light seems to come from the left. *non par che luca / lo raggio da sinistra a quel di sotto*: the ray does not shine on the left side of the one below, since the sun is on the right and Dante's shadow falls to the left. The commentary has it so (line 12, “past his left side”). Shared by English and Esperanto; Greek and Japanese are right. Suggested: “Look how the ray seems not to shine / on the left of the one below,”.
- **l. 12** `what is whispered here` (Low). “Here” for *quivi*. *ciò che quivi si pispiglia*: *quivi* is “there”, among the souls behind them. Only the Japanese, 「あそこで」, has it. Suggested: “what is whispered there”.
- **l. 45** `but keep going` (Low). *però* is “but” here and “so” in two other languages. *però pur va* follows from the crowd that presses in: so go on, and listen as you go. Esperanto «tial» and Japanese 「だから」 have it; Greek has “but”. Okey also has “but”, so the adversative has a precedent. Suggested: “so keep going, and listen as you go.”
- **l. 88** `I am Bonconte` (Low). Two spellings of the name. The commentary has “Buonconte” throughout, also when it quotes this line (line 88). Suggested: “I am Buonconte;”

### Commentary (`05.md`)

- No issues found.

### Priority

1. Medium: ll. 4–5. The light seems to come from the left

### Status (2026-12-27)

Applied:
- As suggested: l. 12, l. 45, l. 88.
- **ll. 4–5**: as “the ray seems not to shine / on the left of the lower one”, since the commentary quotes “the lower one”.

## Canto 6

References:
- Okey / Oelsner (Temple Classics): [texts/en-purgatorio/007-canto-06.md](../../../texts/en-purgatorio/007-canto-06.md)

Targets:
- [verse/en/it/purgatorio/06.txt](../../../verse/en/it/purgatorio/06.txt)
- [commentary/en/purgatorio/06.md](06.md)

### Translation (`06.txt`)

- **l. 15** `while running in pursuit` (Low). The four languages read *correndo in caccia* differently. English and Esperanto have Guccio de' Tarlati pursuing, Greek and Japanese pursued. Oelsner reports both accounts, and all four commentaries give both (line 27), so none is wrong. Carried over from the old memo. Suggested: one reading for the four translations; “while running in the chase” would leave it open in English.

### Commentary (`06.md`)

- **line 29** `is the son of Marzucco degli Scornigiani, whose father` (Medium). Marzucco's father seems to be the one who forgave. “Whose” attaches to “Marzucco”, the nearest name. It was Marzucco himself who showed his strength by forgiving his son's killer (l. 18; Oelsner's note). Shared by English, Greek and Esperanto; the Japanese is right. Suggested: “is the son of Marzucco degli Scornigiani, who—according to the prevailing account—proved his strength of soul by forgiving the killer…”.

### Priority

1. Medium: `06.md` line 29. Marzucco's father seems to be the one who forgave

### Status (2026-12-27)

Applied:
- **l. 15**: as “while running in the chase”. The four translations now have the same wording, which leaves open, as the Italian does, who was chasing whom; the commentary gives both accounts.
- **line 29**: as “Scornigiani; the father, according to the prevailing account, proved…”, since “who” could also be the son.

## Canto 7

References:
- Okey / Oelsner (Temple Classics): [texts/en-purgatorio/008-canto-07.md](../../../texts/en-purgatorio/008-canto-07.md)

Targets:
- [verse/en/it/purgatorio/07.txt](../../../verse/en/it/purgatorio/07.txt)
- [commentary/en/purgatorio/07.md](07.md)

### Translation (`07.txt`)

- **l. 101** `Wenceslaus`, `07.md` **line 83** `Wenceslas II` (Low). Two spellings of one name. The translation and the commentary spell the Bohemian king differently. Suggested: one spelling, for example “Wenceslaus II” in the commentary.

### Commentary (`07.md`)

- **line 127** `nor exemption from mercy` (Low). “Exemption from mercy” says the opposite. The sense wanted is that crowns do not free anyone from needing mercy. The Greek, «εξαίρεση από την ανάγκη του ελέους», is right. Suggested: “nor exemption from the need for mercy”.
- **line 129** `kings kneel before a higher Queen` (Low). The kings do not kneel. In l. 83 the souls sit on the grass and the flowers and sing. The Esperanto has «kliniĝas», “bow”. Suggested: “kings bow before a higher Queen”.

### Priority

- Low-priority points only.

### Status (2026-12-27)

Applied:
- As suggested: line 127, line 129.
- **l. 101, line 83**: “Wenceslaus II” in the commentary, as in the commentary of *Paradiso* 19.

Also changed:
- line 83 has “fed by lust and sloth” in place of “consumed by”, as in l. 102.

## Canto 8

References:
- Okey / Oelsner (Temple Classics): [texts/en-purgatorio/009-canto-08.md](../../../texts/en-purgatorio/009-canto-08.md)

Targets:
- [verse/en/it/purgatorio/08.txt](../../../verse/en/it/purgatorio/08.txt)
- [commentary/en/purgatorio/08.md](08.md)

### Translation (`08.txt`)

- No issues found.

### Commentary (`08.md`)

- No issues found.

### Priority

- Nothing to do.

## Canto 9

References:
- Okey / Oelsner (Temple Classics): [texts/en-purgatorio/010-canto-09.md](../../../texts/en-purgatorio/010-canto-09.md)

Targets:
- [verse/en/it/purgatorio/09.txt](../../../verse/en/it/purgatorio/09.txt)
- [commentary/en/purgatorio/09.md](09.md)

### Translation (`09.txt`)

- No issues found.

### Commentary (`09.md`)

- **line 18** `among the five figures gathered in the valley` (Low). The five include Dante. L. 12 is *là 've già tutti e cinque sedavamo*, “where all five of us were already sitting”. As written, Dante lies down among five others, and only four are named. The same in all four commentaries. Suggested: “beside the four figures gathered in the valley…”, or “among the company of five gathered in the valley—himself, Virgil, Sordello, Nino Visconti, and Corrado Malaspina”.

### Priority

- Low-priority points only.

### Status (2026-12-27)

Applied:
- **line 18**: as “where all five of them are sitting in the valley—Dante himself, Virgil, …”.

## Canto 10

References:
- Okey / Oelsner (Temple Classics): [texts/en-purgatorio/011-canto-10.md](../../../texts/en-purgatorio/011-canto-10.md)

Targets:
- [verse/en/it/purgatorio/10.txt](../../../verse/en/it/purgatorio/10.txt)
- [commentary/en/purgatorio/10.md](10.md)

### Translation (`10.txt`)

- No issues found.

### Commentary (`10.md`)

- No issues found.

### Priority

- Nothing to do.

## Canto 11

References:
- Okey / Oelsner (Temple Classics): [texts/en-purgatorio/012-canto-11.md](../../../texts/en-purgatorio/012-canto-11.md)

Targets:
- [verse/en/it/purgatorio/11.txt](../../../verse/en/it/purgatorio/11.txt)
- [commentary/en/purgatorio/11.md](11.md)

### Translation (`11.txt`)

- **l. 59** `Guiglielmo Aldobrandesco`, `11.md` **line 51** `Guglielmo Aldobrandesco` (Low). Two spellings of one name. The translation follows the base text (*Guiglielmo*), the commentary has the usual form. Suggested: one form, for example “Guglielmo” in l. 59.

### Commentary (`11.md`)

- No issues found.

### Priority

- Low-priority points only.

### Status (2026-12-27)

Applied:
- As suggested: l. 59 (“Guglielmo”).

## Canto 12

References:
- Okey / Oelsner (Temple Classics): [texts/en-purgatorio/013-canto-12.md](../../../texts/en-purgatorio/013-canto-12.md)

Targets:
- [verse/en/it/purgatorio/12.txt](../../../verse/en/it/purgatorio/12.txt)
- [commentary/en/purgatorio/12.md](12.md)

### Translation (`12.txt`)

- No issues found.

### Commentary (`12.md`)

- No issues found.

### Priority

- Nothing to do.

## Canto 13

References:
- Okey / Oelsner (Temple Classics): [texts/en-purgatorio/014-canto-13.md](../../../texts/en-purgatorio/014-canto-13.md)

Targets:
- [verse/en/it/purgatorio/13.txt](../../../verse/en/it/purgatorio/13.txt)
- [commentary/en/purgatorio/13.md](13.md)

### Translation (`13.txt`)

- **l. 68** `to the shades here` (Low). “Here” for *quivi*. *a l'ombre quivi* are the shades there. The narrator is no longer in Purgatory. Suggested: “so to the shades there, of whom I now speak,”
- **l. 103** `who subdues yourself` (Low). The verb does not agree. “Spirit” is addressed, so the relative clause is in the second person. Suggested: “who subdue yourself”.
- **l. 122** `“Now I fear you no more!”` (Low). The inner quotation has the outer marks. The other cantos have ‘…’ inside “…” (for example 9:55–57). Suggested: ‘Now I fear you no more!’

### Commentary (`13.md`)

- No issues found.

### Priority

- Low-priority points only.

### Status (2026-12-27)

Applied:
- As suggested: l. 68, l. 103, l. 122.

## Canto 14

References:
- Okey / Oelsner (Temple Classics): [texts/en-purgatorio/015-canto-14.md](../../../texts/en-purgatorio/015-canto-14.md)

Targets:
- [verse/en/it/purgatorio/14.txt](../../../verse/en/it/purgatorio/14.txt)
- [commentary/en/purgatorio/14.md](14.md)

### Translation (`14.txt`)

- No issues found.

### Commentary (`14.md`)

- **line 38** `modern Capo Peloro` (Low). The four languages give different modern names for the cape. English and Esperanto have Capo Peloro, Greek and Japanese Capo Faro (Oelsner: “Cape Faro”). Both names are in use, so this is no error. Suggested: one name in all four languages.
- **line 90** `like a seasoned beast` (Low). “Seasoned” is no longer the reading of the translation. *come antica belva* (l. 62) is the slaughter of worn-out cattle (Okey: “like worn-out cattle”). The translation was corrected to “like an old beast”; the commentary still has the old sense. Shared by English, Greek and Esperanto. Suggested: “like an old beast”.

### Priority

- Low-priority points only.

### Status (2026-12-27)

Applied:
- As suggested: line 90.
- **line 38**: no change in English; “Capo Peloro” in all four languages, which is close to the *Peloro* of the text.

## Canto 15

References:
- Okey / Oelsner (Temple Classics): [texts/en-purgatorio/016-canto-15.md](../../../texts/en-purgatorio/016-canto-15.md)

Targets:
- [verse/en/it/purgatorio/15.txt](../../../verse/en/it/purgatorio/15.txt)
- [commentary/en/purgatorio/15.md](15.md)

### Translation (`15.txt`)

- **l. 59** `than if nothing had been said to me before` (Low). The less usual reading of *mi fosse … taciuto*. *più … digiuno, / … che se mi fosse pria taciuto*: *mi fosse taciuto* is mostly taken as the old first person, “if I had kept silent before” (so Okey). All four translations take the other sense, “if it had been kept from me”. The commentary (line 66) gives both, so this is a choice. If it stays, “reads literally as” there could be softened, since it fits the other reading as well. Suggested: “than if I had kept silent before,”.

### Commentary (`15.md`)

- No issues found.

### Priority

- Low-priority points only.

### Status (2026-12-27)

Not applied:
- **l. 59**: the verse. The four translations have the same accepted reading, which the merge chose, and the commentary gives the other one.

Also changed:
- line 66 no longer says that this reading is the literal one; it says that the other, with *fosse* as an old first person, is the more usual.

## Canto 16

References:
- Okey / Oelsner (Temple Classics): [texts/en-purgatorio/017-canto-16.md](../../../texts/en-purgatorio/017-canto-16.md)

Targets:
- [verse/en/it/purgatorio/16.txt](../../../verse/en/it/purgatorio/16.txt)
- [commentary/en/purgatorio/16.md](16.md)

### Translation (`16.txt`)

- **l. 85** `From the hand of him who lovingly beholds it comes`, **l. 86** `before it exists` (Low). The soul seems to come forth before it exists. *Esce di mano a lui che la vagheggia / prima che sia*: “before it exists” goes with “beholds”. The commentary (line 85) has it right. Suggested: “From the hand of him who lovingly beholds it / before it exists, there comes, like a little girl”.

### Commentary (`16.md`)

- **line 132** `celebrated for generosity in *Convivio* IV.16` (Medium). *Convivio* does not praise his generosity. In *Convivio* iv. 16 Guido da Castel is named beside Asdente the cobbler of Parma and Albuino della Scala, to show that being well known is not the same as being noble. His generosity comes from the old commentators; Oelsner gives the two separately. *Convivio* was not opened for this review. The same in all four commentaries. Suggested: “celebrated for his generosity, and named in *Convivio* IV.16 as an example of true nobility”.
- **line 44** `early medieval anecdotes and commentaries` (Low). “Early medieval” is the wrong period. Marco belongs to the 13th century. The Japanese, “medieval anecdotes and the old commentaries”, is right. Shared by English, Greek and Esperanto. Suggested: “medieval anecdotes and the early commentaries”.

### Priority

1. Medium: `16.md` line 132. *Convivio* does not praise his generosity

### Status (2026-12-27)

Applied:
- As suggested: ll. 85–86, line 44.
- **line 132**: with the clause that Dante names him there where he distinguishes true nobility from mere renown. The passage (*Convivio* IV.xvi.6) was checked in Toynbee's dictionary (Princeton Dante Project).

## Canto 17

References:
- Okey / Oelsner (Temple Classics): [texts/en-purgatorio/018-canto-17.md](../../../texts/en-purgatorio/018-canto-17.md)

Targets:
- [verse/en/it/purgatorio/17.txt](../../../verse/en/it/purgatorio/17.txt)
- [commentary/en/purgatorio/17.md](17.md)

### Translation (`17.txt`)

- No issues found.

### Commentary (`17.md`)

- No issues found.

### Priority

- Nothing to do.

## Canto 18

References:
- Okey / Oelsner (Temple Classics): [texts/en-purgatorio/019-canto-18.md](../../../texts/en-purgatorio/019-canto-18.md)

Targets:
- [verse/en/it/purgatorio/18.txt](../../../verse/en/it/purgatorio/18.txt)
- [commentary/en/purgatorio/18.md](18.md)

### Translation (`18.txt`)

- **l. 83** `more than the city of Mantua` (Low). The less usual reading of *villa mantoana*. *Pietola più che villa mantoana* is mostly read as “more than any Mantuan town” (so Okey), and by some as “more than the town of Mantua”. All four translations have the second. A choice. Suggested: “Pietola more than any Mantuan town,”.
- **l. 94** `it curves its stride` (Low). “It” has nothing to refer to. The crowd is named only in l. 98 (*quella turba magna*). Carried over from the old memo. Suggested: “so around that terrace a throng curves its stride,”.

### Commentary (`18.md`)

- No issues found.

### Priority

- Low-priority points only.

### Status (2026-12-27)

Applied:
- **l. 83**: as “more than any Mantuan village”; “village” in the four translations.
- **l. 94**: as “such a throng around that terrace curves its stride”, for *cotal*.

## Canto 19

References:
- Okey / Oelsner (Temple Classics): [texts/en-purgatorio/020-canto-19.md](../../../texts/en-purgatorio/020-canto-19.md)

Targets:
- [verse/en/it/purgatorio/19.txt](../../../verse/en/it/purgatorio/19.txt)
- [commentary/en/purgatorio/19.md](19.md)

### Translation (`19.txt`)

- **l. 79** `exempt from lying`, `19.md` **line 81** `If you come exempt from lying` (Low). “Lying” can be telling lies. *dal giacer sicuri*. The other languages say “lying on the ground” or the like. Suggested: “exempt from lying here”, in l. 79 and in the quotation.

### Commentary (`19.md`)

- **line 105** `(noting that *l'anime converse* in line 116 can be read` (Low). Adrian seems to make the note himself. “Noting” attaches to “Adrian explains”. The Japanese, a separate sentence, is right. Shared by English, Greek and Esperanto. Suggested: “(*l'anime converse* in line 116 can be read either as …)”.

### Priority

- Low-priority points only.

### Status (2026-12-27)

Applied:
- As suggested: line 105.
- **l. 79, line 81**: as “exempt from lying prostrate”, since “lying here” could still be telling lies.

## Canto 20

References:
- Okey / Oelsner (Temple Classics): [texts/en-purgatorio/021-canto-20.md](../../../texts/en-purgatorio/021-canto-20.md)

Targets:
- [verse/en/it/purgatorio/20.txt](../../../verse/en/it/purgatorio/20.txt)
- [commentary/en/purgatorio/20.md](20.md)

### Translation (`20.txt`)

- No issues found.

### Commentary (`20.md`)

- No issues found.

### Priority

- Nothing to do.

## Canto 21

References:
- Okey / Oelsner (Temple Classics): [texts/en-purgatorio/022-canto-21.md](../../../texts/en-purgatorio/022-canto-21.md)

Targets:
- [verse/en/it/purgatorio/21.txt](../../../verse/en/it/purgatorio/21.txt)
- [commentary/en/purgatorio/21.md](21.md)

### Translation (`21.txt`)

- **l. 11** `guarding from his feet the throng that lies there` (Low). The line is hard to understand. *dal piè guardando la turba che giace*: the shade takes care not to tread on the souls. The other three languages say so plainly; “guarding from his feet” does not. (Okey: “gazing at its feet on the prostrate crowd”, another accepted reading.) Carried over from the old memo. Suggested: “taking care not to tread on the throng that lies there;”.

### Commentary (`21.md`)

- **line 75** `vengeance for Christ's wounds sold by Judas` (Low). Judas sold the blood, not the wounds. *le fóra / ond' uscì 'l sangue per Giuda venduto* (ll. 83–84): the wounds from which came the blood that Judas sold. Shared by English, Greek and Esperanto; the Japanese is right. Suggested: “vengeance for the wounds from which flowed Christ's blood, sold by Judas”.

### Priority

- Low-priority points only.

### Status (2026-12-27)

Applied:
- As suggested: l. 11, line 75.

## Canto 22

References:
- Okey / Oelsner (Temple Classics): [texts/en-purgatorio/023-canto-22.md](../../../texts/en-purgatorio/023-canto-22.md)

Targets:
- [verse/en/it/purgatorio/22.txt](../../../verse/en/it/purgatorio/22.txt)
- [commentary/en/purgatorio/22.md](22.md)

### Translation (`22.txt`)

- No issues found.

### Commentary (`22.md`)

- No issues found.

### Priority

- Nothing to do.

## Canto 23

References:
- Okey / Oelsner (Temple Classics): [texts/en-purgatorio/024-canto-23.md](../../../texts/en-purgatorio/024-canto-23.md)

Targets:
- [verse/en/it/purgatorio/23.txt](../../../verse/en/it/purgatorio/23.txt)
- [commentary/en/purgatorio/23.md](23.md)

### Translation (`23.txt`)

- No issues found.

### Commentary (`23.md`)

- No issues found.

### Priority

- Nothing to do.

## Canto 24

References:
- Okey / Oelsner (Temple Classics): [texts/en-purgatorio/025-canto-24.md](../../../texts/en-purgatorio/025-canto-24.md)

Targets:
- [verse/en/it/purgatorio/24.txt](../../../verse/en/it/purgatorio/24.txt)
- [commentary/en/purgatorio/24.md](24.md)

### Translation (`24.txt`)

- **l. 29** `Ubaldin della Pila` (Low). Two forms of one name. The commentary (line 51) has “Ubaldino”. The short form of the Italian is due to the metre. Shared by English and Esperanto. Suggested: “Ubaldino della Pila and Boniface,”.

### Commentary (`24.md`)

- No issues found.

### Priority

- Low-priority points only.

### Status (2026-12-27)

Applied:
- As suggested: l. 29.

## Canto 25

References:
- Okey / Oelsner (Temple Classics): [texts/en-purgatorio/026-canto-25.md](../../../texts/en-purgatorio/026-canto-25.md)

Targets:
- [verse/en/it/purgatorio/25.txt](../../../verse/en/it/purgatorio/25.txt)
- [commentary/en/purgatorio/25.md](25.md)

### Translation (`25.txt`)

- No issues found.

### Commentary (`25.md`)

- No issues found.

### Priority

- Nothing to do.

## Canto 26

References:
- Okey / Oelsner (Temple Classics): [texts/en-purgatorio/027-canto-26.md](../../../texts/en-purgatorio/027-canto-26.md)

Targets:
- [verse/en/it/purgatorio/26.txt](../../../verse/en/it/purgatorio/26.txt)
- [commentary/en/purgatorio/26.md](26.md)

### Translation (`26.txt`)

- **l. 126** `until truth, with more than one poet, overcame him` (Low). The four languages read *con più persone* differently. *fin che l'ha vinto il ver con più persone*: English, Greek and Japanese take *più persone* as the poets who surpassed Guittone, Esperanto (with Okey, “truth has prevailed at length with most persons”) as those who accept the truth. The line is much discussed, and none of the commentaries (line 147) mentions it. Carried over from the old memo. Suggested: one reading for the four translations.

### Commentary (`26.md`)

- No issues found.

### Priority

- Low-priority points only.

### Status (2026-12-27)

Applied:
- **l. 126**: no change in English. The Esperanto was brought to the reading of the other three, the poets who surpassed Guittone.

## Canto 27

References:
- Okey / Oelsner (Temple Classics): [texts/en-purgatorio/028-canto-27.md](../../../texts/en-purgatorio/028-canto-27.md)

Targets:
- [verse/en/it/purgatorio/27.txt](../../../verse/en/it/purgatorio/27.txt)
- [commentary/en/purgatorio/27.md](27.md)

### Translation (`27.txt`)

- **l. 98** `walking through a meadow` (Low). “Meadow” for *landa*. *per una landa* is open, level land (Okey: “plain”; so the Greek and the Esperanto). Carried over from the old memo. Suggested: “walking over a plain,”.

### Commentary (`27.md`)

- No issues found.

### Priority

- Low-priority points only.

### Status (2026-12-27)

Applied:
- As suggested: l. 98.

## Canto 28

References:
- Okey / Oelsner (Temple Classics): [texts/en-purgatorio/029-canto-28.md](../../../texts/en-purgatorio/029-canto-28.md)

Targets:
- [verse/en/it/purgatorio/28.txt](../../../verse/en/it/purgatorio/28.txt)
- [commentary/en/purgatorio/28.md](28.md)

### Translation (`28.txt`)

- No issues found.

### Commentary (`28.md`)

- **line 86** `a stream only a few steps wide` (Low). The three steps are lost. L. 70 has “three steps”, and so do the other three commentaries. Suggested: “a stream only three steps wide”.

### Priority

- Low-priority points only.

### Status (2026-12-27)

Applied:
- As suggested: line 86.

## Canto 29

References:
- Okey / Oelsner (Temple Classics): [texts/en-purgatorio/030-canto-29.md](../../../texts/en-purgatorio/030-canto-29.md)

Targets:
- [verse/en/it/purgatorio/29.txt](../../../verse/en/it/purgatorio/29.txt)
- [commentary/en/purgatorio/29.md](29.md)

### Translation (`29.txt`)

- No issues found.

### Commentary (`29.md`)

- No issues found.

### Priority

- Nothing to do.

## Canto 30

References:
- Okey / Oelsner (Temple Classics): [texts/en-purgatorio/031-canto-30.md](../../../texts/en-purgatorio/031-canto-30.md)

Targets:
- [verse/en/it/purgatorio/30.txt](../../../verse/en/it/purgatorio/30.txt)
- [commentary/en/purgatorio/30.md](30.md)

### Translation (`30.txt`)

- **l. 115** `in his early life` (Low). *vita nova* as “early life”. Oelsner prefers “new life”. The commentary explains the echo of the title *Vita Nuova*. A choice; the same in all four translations. Suggested: “in his new life”, or as it is.

### Commentary (`30.md`)

- No issues found.

### Priority

- Low-priority points only.

### Status (2026-12-27)

Not applied:
- **l. 115**: the four translations agree with the commentary, which takes *vita nova* as the youthful life and points to the title of the book.

## Canto 31

References:
- Okey / Oelsner (Temple Classics): [texts/en-purgatorio/032-canto-31.md](../../../texts/en-purgatorio/032-canto-31.md)

Targets:
- [verse/en/it/purgatorio/31.txt](../../../verse/en/it/purgatorio/31.txt)
- [commentary/en/purgatorio/31.md](31.md)

### Translation (`31.txt`)

- **l. 91** `restored strength to my limbs` (Low). *virtù di fuor* is the power of the outer senses. *quando il cor virtù di fuor rendemmi*: Okey has “restored to me the sense of outward things”. The Greek has “the senses”. The limbs are not in the Italian. The point on the Esperanto is carried over from the old memo. Suggested: “Then, when my heart restored my outward senses,”.

### Commentary (`31.md`)

- No issues found.

### Priority

- Low-priority points only.

### Status (2026-12-27)

Applied:
- As suggested: l. 91.

## Canto 32

References:
- Okey / Oelsner (Temple Classics): [texts/en-purgatorio/033-canto-32.md](../../../texts/en-purgatorio/033-canto-32.md)

Targets:
- [verse/en/it/purgatorio/32.txt](../../../verse/en/it/purgatorio/32.txt)
- [commentary/en/purgatorio/32.md](32.md)

### Translation (`32.txt`)

- No issues found.

### Commentary (`32.md`)

- **line 131** `the gift may have been offered with good intentions`, **line 148** `perhaps with sound and kindly intent` (Low). L. 138 is used for two donations. Line 131 applies the “good intentions” of l. 138 to the Donation of Constantine, line 148 to the later gifts of Pippin and Charlemagne. The same in all four commentaries. Suggested: in line 131 say that the canto later allows good intentions for the feathers, without naming Constantine's gift.

### Priority

- Low-priority points only.

### Status (2026-12-27)

Applied:
- **lines 131, 148**: line 131 now speaks of “such feathers” and not of the gift, so that it agrees with line 148, which stays as it was.

## Canto 33

References:
- Okey / Oelsner (Temple Classics): [texts/en-purgatorio/034-canto-33.md](../../../texts/en-purgatorio/034-canto-33.md)

Targets:
- [verse/en/it/purgatorio/33.txt](../../../verse/en/it/purgatorio/33.txt)
- [commentary/en/purgatorio/33.md](33.md)

### Translation (`33.txt`)

- No issues found.

### Commentary (`33.md`)

- No issues found.

### Priority

- Nothing to do.

## Cross-canto points

Matters of consistency between cantos. `PLAN.md` of `dante-commentary` leaves the check across cantos until all 100 are merged, so they are only listed here. All are low.

- **Titles**: cantos 14–21 have the numbered form without italics (“Purgatorio XIV: …”), and in English canto 32 too; the others have the title with *Purgatorio* in italics, in several wordings. The *Inferno* has the same split, which was left for the pass across all cantos. Shared by the three languages. Resolved 2026-12-27: unified to `# *Purgatorio*, Canto N — <Subtitle>` with Arabic canto and book numbers across all three canticles.
- **Order of quotation mark and full stop or comma in the translation**: outside the quotation mark (`”.`, `”,`) mostly in cantos 3, 7–9, 14, 17, 19–21, 25, 27 and 29–31; inside (`.”`, `,”`) mostly in cantos 1, 2, 4–6, 10–13, 15, 16, 18, 22–24, 26, 28, 32 and 33. Cantos 4, 6, 13–15, 19 and 22 have both. Resolved 2026-12-27: US order (`.` and `,` inside closing `”` and `’`; redundant `.` after `?”`/`!”` dropped) across all cantos.
- **Quotation marks and apostrophes in the commentary**: the rule of `PLAN.md` in `dante-commentary` is curly quotes (`“...”`). Cantos 3–8 have straight `"..."`; the others follow the rule. The apostrophe is `’` in cantos 9–13 and `'` elsewhere. Resolved 2026-12-27: curly quotation marks (`“...”`, nested `‘...’`) and curly apostrophes (`’`) across all cantos (both commentary and translation); remaining *catalogue* (canto 12), *worshippers* (canto 18) and `AD 70` (canto 23) changed to *catalog*, *worshipers* and `70 CE`.
- **Quotation marks for sung or quoted words in the translation**: ‘…’ as in the base text, except “…” in 12:110, 19:50 and 19:73. Suggested: ‘…’ there too. Resolved 2026-12-27: changed to `‘…’` in 12:110, 19:50 and 19:73.
- **Earthly Paradise**: capitals everywhere except in the commentary of canto 32 (lines 3 and 23). Shared by English and Greek. Resolved 2026-12-27: `Earthly Paradise` capitalized in all cantos.
- **Books of the Bible**: in italics in cantos 10, 12, 13 and 20, in roman type elsewhere. Greek and Esperanto are mixed in other cantos. Resolved 2026-12-27: canonical books of the Bible set in roman type across all three canticles (apocryphal *Gospel of Nicodemus* kept in italics).
- **Latin**: most of the Latin of the base text is translated in the verse, and some words are kept, not in the same places in the four languages. Greek translates *Miserere* (5:24), *Salve, Regina* (7:82) and *Te lucis ante* (8:13), which the others keep; all but the Japanese keep *Te Deum laudamus* (9:140), *Vinum non habent* (13:29) and *Agnus Dei* (16:19) in Latin letters, and the Japanese has them in katakana. Only English keeps *sitiunt* (22:6), only Esperanto *Labia mea* (23:11); English and Esperanto keep *Delectasti* (28:80). The Beatitudes and the rest (12:110, 15:38, 17:68, 19:50, 19:73, 27:8, 29:3 and others) are translated. Open since the old memo: one decision for the canticle would help. Resolved 2026-12-27: unified rule across all four languages — keep liturgical/psalm incipits (*Miserere*, *Salve, Regina*, *Te lucis ante*, *Te Deum laudamus*, *Vinum non habent*, *Agnus Dei*, *Delectasti*, plus scholastic *quia* in 3:37; katakana in Japanese) and translate ordinary scriptural lines and isolated exceptions (`sitiunt` in 22:6 translated to `‘thirst,’` here).
- **Matelda**: `Matelda` in cantos 28–33, `Matilda` once in canto 27 (line 124). Resolved 2026-12-27: changed to `Matelda` in canto 27 (line 124); historical Countess Matilda of Tuscany in canto 28 (line 57) kept as `Matilda`.
