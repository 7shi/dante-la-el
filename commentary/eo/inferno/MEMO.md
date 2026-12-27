# Review Memo

Review notes on the AI-generated Esperanto translation (`verse/eo/it/inferno/*.txt`) and commentary (`commentary/eo/inferno/*.md`) of all 34 cantos, made on 2026-12-26 after the four commentaries (English, Greek, Esperanto and Japanese) were merged into the same content and the translations aligned with them (`dante-la-el` b1f5236e, `dante-commentary` a0744b0). The two were read against each other, against the other three languages, against the base text, and against Carlyle and Oelsner (Temple Classics). This memo replaces the one written before the merge. The translation and the commentary were fixed by these notes on 2026-12-26: each canto with findings ends with a status of what was applied and what was not. The findings describe the text before the fixes.

Points shared with the English are written fully in the English memo, [commentary/en/inferno/MEMO.md](../../en/inferno/MEMO.md); “See the English memo” below refers to the same canto there. Each point still gives the file, the line, the present wording and a suggestion here.

This memo has 72 points: 7 high (the meaning is wrong or reversed), 10 medium (likely to mislead, or the translation and the commentary contradict each other), and 55 low (wording, spelling, punctuation, or a choice between possible readings). “l.” is a line of the poem; “line” is a line of the commentary file. Present wording is in `code` type. The cross-canto points at the end are not counted. Readings that are only a different choice, and points that agree with the references, are not listed one by one.

Not verified: Esperanto usage was not checked in a dictionary, so the suggestions need a look from the point of view of the language. The notes of the two references were read for all cantos, but their English translations only where the text was in doubt.

Note: the reference editions are 100+ years old, so scholarly consensus may have shifted. A difference from them is not necessarily an error.

Base text: the translations are made from the Italian of [dante-corpus](https://github.com/7shi/dante-corpus) (Project Gutenberg ebook 1000), not from the text printed in the references. Where the readings differ (see [glossary/variants.tsv](../../../glossary/variants.tsv)), the translation is judged by the base text. The following also come from the base text and are not listed as errors: a period or comma after `?` / `!` and a closing quotation mark (`?».`, `?”,`), a lowercase letter after `?` or `!` within a sentence, `!;` (Inf. xxxiv. 66), and `—:` (Inf. xxi. 15).

## Canto 1

References:
- Carlyle: [texts/en/007-canto-01.md](../../../texts/en/007-canto-01.md)
- Oelsner (Temple Classics): [texts/en-oelsner/002-canto-01.md](../../../texts/en-oelsner/002-canto-01.md)

Targets:
- [verse/eo/it/inferno/01.txt](../../../verse/eo/it/inferno/01.txt)
- [commentary/eo/inferno/01.md](01.md)

### Translation (`01.txt`)

- **ll. 53, 89–90, 96–98, 102, 109–111** (l. 53 `eliris el ŝia aspekto`, l. 89 `kontraŭ ĝi`, l. 90 `ĉar ĝi tremigas`, l. 96 `ke ĝi lin mortigas`, l. 97 `kaj ĝi havas naturon`, l. 98 `ke ĝi neniam plenigas`, l. 102 `igos ĝin morti dolore`, l. 109 `Li ĉasos ŝin`, l. 110 `remetinta ŝin`, l. 111 `ellasis ŝin`) (Medium). The she-wolf changes from *ĝi* to *ŝi* partway through. Lines 53 and 109–111 have *ŝi*, but ll. 89–102 still have *ĝi* / *ĝin* for the same animal. The commentary has *ŝi* throughout (`igos ŝin morti`). Suggested: change ll. 89–102 to *ŝi* / *ŝin* as well. If *ĝi* is kept where it stands for *besto* (l. 60), at least l. 102 `igos ĝin` should be *ŝin*.

### Commentary (`01.md`)

- **line 56** `Longe diskutata de komentistoj, la verso priskribas` (Low). The old reading of *fermo* in l. 30 is not mentioned. Oelsner takes *'l piè fermo* as the right foot (a slanting climb to the left), and Carlyle mentions this as a possibility. The commentary gives only the weight-bearing foot and the allegory. Optional. See the English memo. Suggested: add a short clause on this reading in all four languages.

### Priority

1. Medium: ll. 53, 89–90, 96–98, 102, 109–111. The she-wolf changes from *ĝi* to *ŝi* partway through

### Status (2026-12-26)

Applied:
- **ll. 53, 89–90, 96–98, 102, 109–111**: *ŝi* / *ŝin* in ll. 89–102, l. 100 included.
- **line 56**: with the same clause as the English.

## Canto 2

References:
- Carlyle: [texts/en/008-canto-02.md](../../../texts/en/008-canto-02.md)
- Oelsner (Temple Classics): [texts/en-oelsner/003-canto-02.md](../../../texts/en-oelsner/003-canto-02.md)

Targets:
- [verse/eo/it/inferno/02.txt](../../../verse/eo/it/inferno/02.txt)
- [commentary/eo/inferno/02.md](02.md)

### Translation (`02.txt`)

- **l. 35** `la iro estos freneza`; `02.md` **line 53** `(itale *folle*, «freneza» en la traduko)` (Low). *folle* is rendered “madness”, and the commentary has to excuse it. *folle* here means rash, presumptuous (Carlyle: “foolish”). The commentary explains it correctly and then notes in brackets that the translation has another word. `PLAN.md` asks for the translation to be corrected instead of the commentary excusing it. Shared by Greek and Esperanto. Suggested: «temerara» (or «malprudenta») in l. 35, and remove the bracket from the commentary.
- **l. 120** `malpermesis al vi` (Low). “Took away” has become “forbade”. *il corto andar ti tolse* means “took the short way from you”. *Malpermesi* is “to refuse permission”. Suggested: «kiu forprenis de vi la mallongan vojon…» or «kiu baris al vi…» (usage not checked in a dictionary).

### Commentary (`02.md`)

- No issues found.

### Priority

- Low-priority points only.

### Status (2026-12-26)

Applied:
- **l. 35, line 53**: as «temerara». The words of this line quoted in the commentary of canto 26 (line 116) were changed to match.
- **l. 120**: as «kiu baris al vi».

## Canto 3

References:
- Carlyle: [texts/en/009-canto-03.md](../../../texts/en/009-canto-03.md)
- Oelsner (Temple Classics): [texts/en-oelsner/004-canto-03.md](../../../texts/en-oelsner/004-canto-03.md)

Targets:
- [verse/eo/it/inferno/03.txt](../../../verse/eo/it/inferno/03.txt)
- [commentary/eo/inferno/03.md](03.md)

### Translation (`03.txt`)

- **l. 134** `kiu ekfulmigis ruĝan lumon`, **l. 135** `kaj venkis ĉiujn miajn sensojn` (High). After the merge the wind, not the light, overwhelms Dante. *la qual* (l. 135) stands for *una luce*: the light overcomes his senses, not the wind. «kaj» makes the wind the subject. See the English memo. Suggested: «kiu venkis ĉiujn miajn sensojn;» (as before the merge).
- **l. 62** `la aro de la malkuraĝuloj` (Low). *cattivi* was corrected in the other languages but not here. *cattivo* is “base, wretched” (Carlyle: “caitiffs”), and l. 37 *cattivo coro* already has *malnobla*. In the merge English and Greek l. 62 became “wretched” / «άθλιων»; the Esperanto still has “cowards”. Suggested: «la aro de la malnobluloj». «malkuraĝajn neŭtralulojn» in the commentary is its own prose and can stay.

### Commentary (`03.md`)

- No issues found.

### Priority

1. High: ll. 134–135. After the merge the wind, not the light, overwhelms Dante

### Status (2026-12-26)

Applied:
- As suggested: l. 134, l. 135; l. 62.

## Canto 4

References:
- Carlyle: [texts/en/010-canto-04.md](../../../texts/en/010-canto-04.md)
- Oelsner (Temple Classics): [texts/en-oelsner/005-canto-04.md](../../../texts/en-oelsner/005-canto-04.md)

Targets:
- [verse/eo/it/inferno/04.txt](../../../verse/eo/it/inferno/04.txt)
- [commentary/eo/inferno/04.md](04.md)

### Translation (`04.txt`)

- **l. 129** `kaj sola, aparte, mi vidis Saladinon` (Low). “Alone” can be read of Dante. In *e solo, in parte, vidi 'l Saladino* it is Saladin who is alone. Placed just before «mi», «sola» reads as “I alone saw”. Suggested: «kaj mi vidis Saladinon, solan, aparte.»

### Commentary (`04.md`)

- **line 33** `«kaj inter tiaj estas mi mem»`, **line 46** `«nova en tiu ĉi stato»`, **line 74** `«nek malĝojaj nek gajaj»`, **line 130** `«kiu verkis la grandan komentaĵon»`, **line 141** `«ekster la kvieta aero, en tiun, kiu tremas»`, **line 143** `«Kaj mi venas al loko, kie nenio brilas»` (Low). Six quotations differ from the translation. The words stand in quotation marks but are not those of `04.txt`, which has, in the same order, «kaj el tiaj…», «en ĉi tiu stato», «nek malĝojan nek ĝojan», «kiu faris la grandan komentarion», «el la kvieta aero, en la aeron, kiu tremas» and «…en lokon, kie estas nenio, kio lumas». Suggested: quote the translation as it stands.

### Priority

- Low-priority points only.

### Status (2026-12-26)

Applied:
- **l. 129**: as «kaj solan, aparte, mi vidis Saladinon».
- **line 33, line 46, line 74, line 130, line 141, line 143**: in all six places.

## Canto 5

References:
- Carlyle: [texts/en/011-canto-05.md](../../../texts/en/011-canto-05.md)
- Oelsner (Temple Classics): [texts/en-oelsner/006-canto-05.md](../../../texts/en-oelsner/006-canto-05.md)

Targets:
- [verse/eo/it/inferno/05.txt](../../../verse/eo/it/inferno/05.txt)
- [commentary/eo/inferno/05.md](05.md)

### Translation (`05.txt`)

- No issues found.

### Commentary (`05.md`)

- **line 98** `la amo de Paolo «ankoraŭ ne forlasas min»` (Medium). In l. 105 the love is hers, not Paolo's. *ancor non m'abbandona* (l. 105) is said of her love for Paolo, not of his. The Japanese commentary has it right. See the English memo. Suggested: «ŝia amo al Paolo».

### Priority

1. Medium: `05.md` line 98. In l. 105 the love is hers, not Paolo's

### Status (2026-12-26)

Applied:
- As suggested: line 98.

## Canto 6

References:
- Carlyle: [texts/en/012-canto-06.md](../../../texts/en/012-canto-06.md)
- Oelsner (Temple Classics): [texts/en-oelsner/007-canto-06.md](../../../texts/en-oelsner/007-canto-06.md)

Targets:
- [verse/eo/it/inferno/06.txt](../../../verse/eo/it/inferno/06.txt)
- [commentary/eo/inferno/06.md](06.md)

### Translation (`06.txt`)

- **l. 109** `ĉi tiu malbenita homaro` (Low). “This accursed mankind”. *homaro* is “mankind”; *questa gente maladetta* is only “these accursed people”. Suggested: «Kvankam ĉi tiu malbenita popolo», or «ĉi tiuj malbenitoj», in which case «ĝi» in l. 111 becomes «ili».

### Commentary (`06.md`)

- **line 42** `ĵetante plenajn pugnon da tero` (Low). Plural adjective with a singular noun. «plenajn» is plural and «pugnon» singular. Suggested: «plenajn pugnojn da tero».

### Priority

- Low-priority points only.

### Status (2026-12-26)

Applied:
- As suggested: line 42.
- **l. 109**: as «ĉi tiuj malbenitaj homoj», with the plural in l. 111.

## Canto 7

References:
- Carlyle: [texts/en/013-canto-07.md](../../../texts/en/013-canto-07.md)
- Oelsner (Temple Classics): [texts/en-oelsner/008-canto-07.md](../../../texts/en-oelsner/008-canto-07.md)

Targets:
- [verse/eo/it/inferno/07.txt](../../../verse/eo/it/inferno/07.txt)
- [commentary/eo/inferno/07.md](07.md)

### Translation (`07.txt`)

- **l. 91** `kiun oni tiel krucumas`, **l. 92** `ĝuste fare de tiuj` (Medium). An active verb with a passive agent. The active «oni … krucumas» already has its subject, so «fare de tiuj» cannot be attached to it. Suggested: «kiu estas tiel krucumata / ĝuste fare de tiuj», or «kiun tiel krucumas / ĝuste tiuj».

### Commentary (`07.md`)

- No issues found.

### Priority

1. Medium: ll. 91–92. An active verb with a passive agent

### Status (2026-12-26)

Applied:
- **l. 91, l. 92**: as «kiun tiel krucumas / ĝuste tiuj».

## Canto 8

References:
- Carlyle: [texts/en/014-canto-08.md](../../../texts/en/014-canto-08.md)
- Oelsner (Temple Classics): [texts/en-oelsner/009-canto-08.md](../../../texts/en-oelsner/009-canto-08.md)

Targets:
- [verse/eo/it/inferno/08.txt](../../../verse/eo/it/inferno/08.txt)
- [commentary/eo/inferno/08.md](08.md)

### Translation (`08.txt`)

- **l. 129** `tra la cirkloj`; `08.md` **line 3** `la marĉon Stikso de la kvina cirklo` (Low). *cirklo* for “circle”, where cantos 3–7 have *rondo*. The word for *cerchio* changes between cantos; see the cross-canto points at the end. Suggested: follow the word chosen for the whole canticle.
- **l. 127** `la skribon pri morto`; `08.md` **line 115** `«skribo pri morto»` (Low). “The dead inscription” has become “the inscription about death”. In *la scritta morta* the adjective belongs to the inscription. Carlyle and Oelsner have “the dead inscription” (Carlyle's note: “the dark inscription”), and so has the English; Greek «νεκρική επιγραφή», Japanese 「暗い死の銘文」. Suggested: «la mortan skribon» or «la malluman skribon» (usage not checked in a dictionary), with the quotation in the commentary changed to match.

### Commentary (`08.md`)

- No issues found.

### Priority

- Low-priority points only.

### Status (2026-12-26)

Applied:
- **l. 129, line 3**: kept: *cirklo* was chosen for the circle in all cantos, and cantos 4, 6, 7, 9, 10, 12, 13, 16 and 28 were changed to it.
- **l. 127, line 115**: as «la mortan skribon».

## Canto 9

References:
- Carlyle: [texts/en/015-canto-09.md](../../../texts/en/015-canto-09.md)
- Oelsner (Temple Classics): [texts/en-oelsner/010-canto-09.md](../../../texts/en-oelsner/010-canto-09.md)

Targets:
- [verse/eo/it/inferno/09.txt](../../../verse/eo/it/inferno/09.txt)
- [commentary/eo/inferno/09.md](09.md)

### Translation (`09.txt`)

- No issues found.

### Commentary (`09.md`)

- **line 67** `mezepokan meteologion` (Low). Typing error. One *o* is lacking. Suggested: «mezepokan meteologion» → «mezepokan meteorologion».
- **line 91** `kies mentono kaj gorĝo ankoraŭ portas la harojn forŝiritajn` (Low). Cerberus still *has* the torn-out hair. The sense wanted is that chin and throat are still bare; as written, they still bear the torn-out hair. L. 99 of the translation is right. See the English memo. Suggested: «kies mentono kaj gorĝo ankoraŭ estas senharaj de kiam Heraklo…».

### Priority

- Low-priority points only.

### Status (2026-12-26)

Applied:
- As suggested: line 67; line 91.

## Canto 10

References:
- Carlyle: [texts/en/016-canto-10.md](../../../texts/en/016-canto-10.md)
- Oelsner (Temple Classics): [texts/en-oelsner/011-canto-10.md](../../../texts/en-oelsner/011-canto-10.md)

Targets:
- [verse/eo/it/inferno/10.txt](../../../verse/eo/it/inferno/10.txt)
- [commentary/eo/inferno/10.md](10.md)

### Translation (`10.txt`)

- **l. 82** `Kaj se vi iam en la dolĉan mondon revenos` (High). The *se* of a wish is rendered “if”. *E se tu mai nel dolce mondo regge* is a wish used in an entreaty: “so may you return” (Carlyle's note: “I adjure thee by thy wish to return”). The other three languages have it so, and l. 94 of this file renders the same turn correctly («ke iam ripozu»). The same error stands in cantos 27, 29 and 30. Suggested: «Kaj tiel vi iam revenu en la dolĉan mondon,».
- **l. 63** `eble kiun via Guido havis en malŝato` (Low). The four languages read l. 63 differently. The English takes *cui* as Virgil, the Greek and the Japanese as Beatrice, and the Esperanto leaves «kiun» without a word to refer to. The commentary gives both readings, so this is a matter of agreement between the languages. See the English memo. Suggested: if Beatrice is chosen, «eble al tiu, kiun via Guido malŝatis».
- **l. 32** `Farinata-n`; `10.md` **line 104** `Dante petas Farinatan diri` (Low). Two accusative forms of one name. The translation (and the commentary of canto 6) has *Farinata-n*, this commentary *Farinatan*. Suggested: use one form.

### Commentary (`10.md`)

- **line 73** `Proserpinon, reĝinon de la submondo` (Low). The queen of the underworld has another name in canto 9. She is *la donna che qui regge* (l. 80), Hecate / Proserpina. The commentary of canto 9 has «Persefono». Suggested: use one name in both cantos.

### Priority

1. High: l. 82. The *se* of a wish is rendered “if”

### Status (2026-12-26)

Applied:
- **l. 82**: as «Kaj ke vi iam revenu en la dolĉan mondon,», the turn of l. 94.
- **l. 63**: as «eble al tiu, kiun via Guido havis en malŝato», also in the quotation in line 53.
- **l. 32, line 104**: names take *-n* without a hyphen, in all cantos (*Danten* in `PLAN.md`).
- **line 73**: «Prozerpino», the form of the commentary of Purgatorio 28, in both cantos.

## Canto 11

References:
- Carlyle: [texts/en/017-canto-11.md](../../../texts/en/017-canto-11.md)
- Oelsner (Temple Classics): [texts/en-oelsner/012-canto-11.md](../../../texts/en-oelsner/012-canto-11.md)

Targets:
- [verse/eo/it/inferno/11.txt](../../../verse/eo/it/inferno/11.txt)
- [commentary/eo/inferno/11.md](11.md)

### Translation (`11.txt`)

- No issues found.

### Commentary (`11.md`)

- **line 108** `Alvokante la komencon de *Genezo* (2:15, 3:19), la homaro` (Low). A dangling participle. It is Virgil who appeals to *Genesis*, but the subject of the sentence is “humanity”. See the English memo. Suggested: supply Virgil as the subject («…Vergilio montras, ke la homaro…»).

### Priority

- Low-priority points only.

### Status (2026-12-26)

Applied:
- As suggested: line 108.

## Canto 12

References:
- Carlyle: [texts/en/018-canto-12.md](../../../texts/en/018-canto-12.md)
- Oelsner (Temple Classics): [texts/en-oelsner/013-canto-12.md](../../../texts/en-oelsner/013-canto-12.md)

Targets:
- [verse/eo/it/inferno/12.txt](../../../verse/eo/it/inferno/12.txt)
- [commentary/eo/inferno/12.md](12.md)

### Translation (`12.txt`)

- No issues found.

### Commentary (`12.md`)

- **line 3** `En ĝia unua subrondo` (Low). The word for the ring differs from canto 11. Canto 11 has *ringo* for the rings and *cirklo* for the circles; this canto has *subrondo* and *rondo*. Suggested: follow canto 11 (see the cross-canto points at the end).

### Priority

- Low-priority points only.

### Status (2026-12-26)

Applied:
- **line 3**: *cirklo* for the circle and *ringo* for the ring, as in canto 11, in all cantos.

## Canto 13

References:
- Carlyle: [texts/en/019-canto-13.md](../../../texts/en/019-canto-13.md)
- Oelsner (Temple Classics): [texts/en-oelsner/014-canto-13.md](../../../texts/en-oelsner/014-canto-13.md)

Targets:
- [verse/eo/it/inferno/13.txt](../../../verse/eo/it/inferno/13.txt)
- [commentary/eo/inferno/13.md](13.md)

### Translation (`13.txt`)

- **l. 17** `en la dua rondo`; `13.md` **line 3** `la duan zonon de la sepa rondo`, `13.md` **line 25** `En rondo kie homaj animoj`, `13.md` **line 101** `malmoderaj malŝparuloj de la kvara cirklo` (Medium). “The second ring” reads as “the second circle”. *secondo girone* is the second ring of the seventh circle. Up to canto 12 *rondo* is also the word for *cerchio*, so «en la dua rondo» says “in the second circle”. Inside this commentary *zono*, *rondo* and *cirklo* are mixed. Canto 11 keeps them apart: *cirklo* for the circle, *ringo* for the ring. Suggested: l. 17 «vi estas en la dua ringo», and one word for the circles in all cantos.

### Commentary (`13.md`)

- **line 77** `petas Vergilion plue demandi Pieron` (Low). One accusative form that differs from the rest. Elsewhere in this commentary *Pier* has no ending. Suggested: «demandi Pier plue».

### Priority

1. Medium: l. 17. “The second ring” reads as “the second circle”

### Status (2026-12-26)

Applied:
- As suggested: line 77.
- **l. 17, line 3, line 25, line 101**: *cirklo* for the circle and *ringo* for the ring, as in canto 11, in all cantos.

Also changed:
- line 92 now gives both readings of *molesta* (l. 108), as in the other languages.

## Canto 14

References:
- Carlyle: [texts/en/020-canto-14.md](../../../texts/en/020-canto-14.md)
- Oelsner (Temple Classics): [texts/en-oelsner/015-canto-14.md](../../../texts/en-oelsner/015-canto-14.md)

Targets:
- [verse/eo/it/inferno/14.txt](../../../verse/eo/it/inferno/14.txt)
- [commentary/eo/inferno/14.md](14.md)

### Translation (`14.txt`)

- **l. 5** `la dua rondo de la tria`; `14.md` **line 3** `la trian ringon de la sepa cirklo` (Low). Translation and commentary use different words for the ring. See the cross-canto points at the end. The translation has *rondo*, the commentary *ringo*. Suggested: use one word.

### Commentary (`14.md`)

- **line 75** `ĝia ŝtona fundo kaj bordoj estingas ĉiun flamon` (Low). The stream, not its stone bed, quenches the flames. In l. 90 (*che sovra sé tutte fiammelle ammorta*) the stream quenches the flames, and canto 15, ll. 2–3, says that its vapour does so. The same in all four commentaries. See the English memo. Suggested: make the stream the subject of «estingas».

### Priority

- Low-priority points only.

### Status (2026-12-26)

Applied:
- As suggested: line 75.
- **l. 5, line 3**: *cirklo* for the circle and *ringo* for the ring, as in canto 11, in all cantos (here l. 5 of the translation).

## Canto 15

References:
- Carlyle: [texts/en/021-canto-15.md](../../../texts/en/021-canto-15.md)
- Oelsner (Temple Classics): [texts/en-oelsner/016-canto-15.md](../../../texts/en-oelsner/016-canto-15.md)

Targets:
- [verse/eo/it/inferno/15.txt](../../../verse/eo/it/inferno/15.txt)
- [commentary/eo/inferno/15.md](15.md)

### Translation (`15.txt`)

- **l. 76** `en kiu revivu la sankta semo` (Low). The verb of the relative clause is volitive. *in cui riviva la sementa santa* is a plain relative clause, “in which the holy seed lives again”. «revivu» reads as “let it live again”. English “lives again”, Greek «ξαναζεί», Japanese 「よみがえる」. Suggested: «en kiu revivas la sankta semo».
- **l. 65** `inter la adstringaj sorbofruktoj`; `15.md` **line 81** `La adstringaj sorbofruktoj kaj la dolĉa figarbo` (Low). *lazzi sorbi* as fruits. The contrast is between trees, the bitter sorbs and the sweet fig; English “sorb trees”, Greek «σορβιές», Japanese 「ナナカマドの木々」. The section title itself has «inter adstringaj arboj». Suggested: «sorboarboj» or «sorparboj» (word not checked in a dictionary), in both files.

### Commentary (`15.md`)

- No issues found.

### Priority

- Low-priority points only.

### Status (2026-12-26)

Applied:
- As suggested: l. 76.
- **l. 65, line 81**: as «sorparboj».

## Canto 16

References:
- Carlyle: [texts/en/022-canto-16.md](../../../texts/en/022-canto-16.md)
- Oelsner (Temple Classics): [texts/en-oelsner/017-canto-16.md](../../../texts/en-oelsner/017-canto-16.md)

Targets:
- [verse/eo/it/inferno/16.txt](../../../verse/eo/it/inferno/16.txt)
- [commentary/eo/inferno/16.md](16.md)

### Translation (`16.txt`)

- **l. 30** `la nigrigita kaj senhara aspekto` (Low). *brollo* as “hairless”. *brollo* is “bare, flayed” (Carlyle's note: naked, or burnt naked). English “bare”, Greek «γδαρμένη», Japanese 「皮膚の剥げた」. “Hairless” is *dipelato*, l. 35. Suggested: «kaj la nigrigita kaj senhaŭtigita aspekto», or «nuda».

### Commentary (`16.md`)

- **line 20** `tuj ebligas al la ombroj rekoni samurbanojn` (Low). “A fellow citizen” is plural. The English is “to recognize a fellow citizen”: the shades recognize one man, Dante. Suggested: «rekoni samurbanon».

### Priority

- Low-priority points only.

### Status (2026-12-26)

Applied:
- As suggested: line 20.
- **l. 30**: as «senhaŭtigita».

## Canto 17

References:
- Carlyle: [texts/en/023-canto-17.md](../../../texts/en/023-canto-17.md)
- Oelsner (Temple Classics): [texts/en-oelsner/018-canto-17.md](../../../texts/en-oelsner/018-canto-17.md)

Targets:
- [verse/eo/it/inferno/17.txt](../../../verse/eo/it/inferno/17.txt)
- [commentary/eo/inferno/17.md](17.md)

### Translation (`17.txt`)

- **l. 130** `malsupreniras laca de kie ĝi ekmoviĝas vigla` (Medium). The falcon comes down “from” the place it left. *discende lasso onde si move isnello* is “comes down weary to where it set out swift”. As written, the bird comes down from the place it left. The Japanese is right. See the English memo. Suggested: «malsupreniras laca tien, de kie ĝi ekmoviĝas vigla».

### Commentary (`17.md`)

- **line 149** `kiel sago liberigita de pafarkŝnuro (*cocca*)` (Medium). *cocca* is glossed as the string. *cocca* is the arrow (its notch), and *corda* the string. The Japanese has the gloss in the right place. See the English memo. Suggested: «kiel sago (*cocca*) liberigita de pafarkŝnuro».
- **line 123** `Faetono mankis je rego super pruntita potenco` (Low). The subject of *manki* is turned round. The subject of *manki* is the thing that is lacking. Suggested: «Al Faetono mankis rego super pruntita potenco».

### Priority

1. Medium: l. 130. The falcon comes down “from” the place it left
2. Medium: `17.md` line 149. *cocca* is glossed as the string

### Status (2026-12-26)

Applied:
- As suggested: l. 130; line 149; line 123.

## Canto 18

References:
- Carlyle: [texts/en/024-canto-18.md](../../../texts/en/024-canto-18.md)
- Oelsner (Temple Classics): [texts/en-oelsner/019-canto-18.md](../../../texts/en-oelsner/019-canto-18.md)

Targets:
- [verse/eo/it/inferno/18.txt](../../../verse/eo/it/inferno/18.txt)
- [commentary/eo/inferno/18.md](18.md)

### Translation (`18.txt`)

- **l. 66** `prostituisto!` (Low). *ruffian* differs from the commentary. The commentary has *prostitu-peranto*. «prostituisto» can also be read as a person who prostitutes himself (usage not checked in a dictionary). Suggested: «prostitu-peranto».
- **l. 55** `Ghisolabella-n` (Low). A hyphen in the accusative of a name. Many names in the commentaries take the ending without a hyphen. See the cross-canto points at the end. Suggested: use one form.

### Commentary (`18.md`)

- No issues found.

### Priority

- Low-priority points only.

### Status (2026-12-26)

Applied:
- As suggested: l. 66.
- **l. 55**: names take *-n* without a hyphen, in all cantos (*Danten* in `PLAN.md`).

## Canto 19

References:
- Carlyle: [texts/en/025-canto-19.md](../../../texts/en/025-canto-19.md)
- Oelsner (Temple Classics): [texts/en-oelsner/020-canto-19.md](../../../texts/en-oelsner/020-canto-19.md)

Targets:
- [verse/eo/it/inferno/19.txt](../../../verse/eo/it/inferno/19.txt)
- [commentary/eo/inferno/19.md](19.md)

### Translation (`19.txt`)

- **l. 128** `ĝis li forportis min` (Low). “Brought” has become “carried off”. *sì men portò sovra 'l colmo de l'arco*: he carried Dante up to the arch. *Forporti* is “to carry away”. Suggested: «ĝis li alportis min sur la supron de la arko».

### Commentary (`19.md`)

- No issues found.

### Priority

- Low-priority points only.

### Status (2026-12-26)

Applied:
- As suggested: l. 128.

## Canto 20

References:
- Carlyle: [texts/en/026-canto-20.md](../../../texts/en/026-canto-20.md)
- Oelsner (Temple Classics): [texts/en-oelsner/021-canto-20.md](../../../texts/en-oelsner/021-canto-20.md)

Targets:
- [verse/eo/it/inferno/20.txt](../../../verse/eo/it/inferno/20.txt)
- [commentary/eo/inferno/20.md](20.md)

### Translation (`20.txt`)

- No issues found.

### Commentary (`20.md`)

- **line 133** `markas la proksimiĝon de la sabata tagiĝo` (Low). At the setting of the moon it is dawn, not the approach of dawn. Carlyle and Oelsner put the hour at or shortly after sunrise, not before it. The same in all four commentaries. See the English memo. Suggested: say that it marks the sunrise.

### Priority

- Low-priority points only.

### Status (2026-12-26)

Applied:
- **line 133**: as «markas la sabatan sunleviĝon».

## Canto 21

References:
- Carlyle: [texts/en/027-canto-21.md](../../../texts/en/027-canto-21.md)
- Oelsner (Temple Classics): [texts/en-oelsner/022-canto-21.md](../../../texts/en-oelsner/022-canto-21.md)

Targets:
- [verse/eo/it/inferno/21.txt](../../../verse/eo/it/inferno/21.txt)
- [commentary/eo/inferno/21.md](21.md)

### Translation (`21.txt`)

- **l. 32** `laŭgestе` (Low). A Cyrillic letter in an Esperanto word. The last letter is U+0435. It looks the same but breaks searching. Suggested: «laŭgeste» with a Latin *e*.
- **l. 46** `kurbigite` (Low). *convolto* is read differently in English and Japanese. Greek and Esperanto have “curled up, bent”, English “coated” and Japanese 「瀝青まみれになって」. The commentary gives both readings, so this is no error. Suggested: choose one reading for all four.
- **l. 39** `Subigu lin`, **l. 56** `ordonas subigi` (Low). “Push him under” reads as “subdue him”. *Subigi* normally means “to subject” (not checked in a dictionary). Suggested: l. 39 «Mergu lin», l. 56 «ordonas mergi».

### Commentary (`21.md`)

- **line 35** `Lucca: publika ofico transformita en ŝarĝon` (Low). Lucca is spelled as in no other canto. The section title and the prose of this commentary have the double consonant. Cantos 18 and 33 have «Luko». Suggested: use one form.

### Priority

- Low-priority points only.

### Status (2026-12-26)

Applied:
- As suggested: l. 32; l. 39, l. 56.
- **l. 46**: as «kovrita de peĉo», the reading of the English and the Japanese. The commentary still gives both readings.
- **line 35**: «Luko», the form of the other cantos.

## Canto 22

References:
- Carlyle: [texts/en/028-canto-22.md](../../../texts/en/028-canto-22.md)
- Oelsner (Temple Classics): [texts/en-oelsner/023-canto-22.md](../../../texts/en-oelsner/023-canto-22.md)

Targets:
- [verse/eo/it/inferno/22.txt](../../../verse/eo/it/inferno/22.txt)
- [commentary/eo/inferno/22.md](22.md)

### Translation (`22.txt`)

- **l. 87** `koruptulo`, **l. 136** `la koruptulo`; `22.md` **line 3** `**baratistoj**` (Low). The word for the grafters is not the same throughout. The Italian has *barattier* in both lines. The translation has *koruptulo*, the commentary *baratisto* / *baratado*. *Barato* is also a name for India (not checked in a dictionary). Suggested: *koruptulo* / *ofica korupto* in the commentary too.
- **l. 119** `Ĉiu turnis` (Low). A capital after a colon. The sentence runs on from «nova ludo:», and the base text has a small *ciascun*. Suggested: «ĉiu».
- **l. 55** `Cirïatto` (Low). Ciriatto is not spelled as in canto 21. Canto 21 (l. 122) and the commentary of this canto have «Ciriatto». The diaeresis comes from the base text, which has *Cirïatto* in both cantos. Suggested: «Ciriatto».

### Commentary (`22.md`)

- No issues found.

### Priority

- Low-priority points only.

### Status (2026-12-26)

Applied:
- As suggested: l. 119; l. 55.
- **l. 87, l. 136, line 3**: *koruptulo* / *ofica korupto* in the commentaries of cantos 21, 22 and 23 and in the translation of canto 21 (l. 41).

## Canto 23

References:
- Carlyle: [texts/en/029-canto-23.md](../../../texts/en/029-canto-23.md)
- Oelsner (Temple Classics): [texts/en-oelsner/024-canto-23.md](../../../texts/en-oelsner/024-canto-23.md)

Targets:
- [verse/eo/it/inferno/23.txt](../../../verse/eo/it/inferno/23.txt)
- [commentary/eo/inferno/23.md](23.md)

### Translation (`23.txt`)

- **l. 42** `tiom, ke ŝi surhavu nur ĉemizon` (High). The mother does not stop even to put on a shift. *non s'arresta … tanto che solo una camiscia vesta*: *tanto* goes with *non s'arresta*, “does not stop even long enough to put on a shift”. The English translation has this sense, and so do the English, Greek and Esperanto commentaries. The translation says “so much that she should wear only a shift”, against its own commentary. Suggested: «eĉ ne tiom, kiom necesas por surmeti ĉemizon;».
- **l. 66** `ke Frederiko surmetadis ilin el pajlo` (Medium). Frederick seems to wear the cloaks himself. The cloaks are those that Frederick put on offenders, straw beside these. As written, he wears them himself. Greek and Japanese are right. See the English memo. Suggested: «ke tiuj, kiujn Frederiko surmetigis, estis kvazaŭ el pajlo.»
- **l. 124** `Virgilon` (Low). Spelling of Virgil. Everywhere else it is «Vergilio». Suggested: «Vergilion».

### Commentary (`23.md`)

- No issues found.

### Priority

1. High: l. 42. The mother does not stop even to put on a shift
2. Medium: l. 66. Frederick seems to wear the cloaks himself

### Status (2026-12-26)

Applied:
- As suggested: l. 42; l. 124.
- **l. 66**: with «estus» in place of «estis».

## Canto 24

References:
- Carlyle: [texts/en/030-canto-24.md](../../../texts/en/030-canto-24.md)
- Oelsner (Temple Classics): [texts/en-oelsner/025-canto-24.md](../../../texts/en-oelsner/025-canto-24.md)

Targets:
- [verse/eo/it/inferno/24.txt](../../../verse/eo/it/inferno/24.txt)
- [commentary/eo/inferno/24.md](24.md)

### Translation (`24.txt`)

- **l. 46** `forskuu la maldiligenton` (Medium). “Shake off the lazy man”. *così ti spoltre* is “rid yourself of sloth”. «maldiligento» with the accusative is a lazy person. Suggested: «forskuu la maldiligentecon» or «forskuu la mallaboremon».
- **l. 88** `nek tiel malbonaj` (Low). Agreement with the object. The phrase is the object of «montris», so the adjective takes *-n*. Suggested: «nek tiel malbonajn».

### Commentary (`24.md`)

- **line 5** `krude alkroĉiĝas al malico` (Low). “Fiercely”. The English is “clings fiercely”. «krude» is “crudely”. Suggested: «obstine».

### Priority

1. Medium: l. 46. “Shake off the lazy man”

### Status (2026-12-26)

Applied:
- As suggested: l. 88; line 5.
- **l. 46**: as «maldiligentecon».

## Canto 25

References:
- Carlyle: [texts/en/031-canto-25.md](../../../texts/en/031-canto-25.md)
- Oelsner (Temple Classics): [texts/en-oelsner/026-canto-25.md](../../../texts/en-oelsner/026-canto-25.md)

Targets:
- [verse/eo/it/inferno/25.txt](../../../verse/eo/it/inferno/25.txt)
- [commentary/eo/inferno/25.md](25.md)

### Translation (`25.txt`)

- **l. 148** `Puccio Sciancato-n`; `25.md` **line 38** `persekutante Fucci-on venas Kako` (Low). Forms of the accusative of names. The commentary has «Fucci-on», the translation «Sciancato-n», other cantos «Cagnazzon» and «Alichinon». Suggested: use one form.
- **l. 142** `la sepan balaston` (Low). *la settima zavorra* is hard to follow as a literal rendering. It is the rubbish, the ballast, of the seventh ditch. Greek and Japanese paraphrase. See the English memo. Suggested: «la balaston de la sepa fosaĵo».

### Commentary (`25.md`)

- **line 1** `# Ŝtelitaj korpoj: alegorio kaj fono` (Low). Title and canto numbers are written in another way. The cantos before it have titles of the form “Inferno XXIV — …”. The same in English, Greek and Esperanto. In the body the numbers are of the form «XXIV-a kanto», where cantos 22–24 have «dudek-kvara kanto». See the English memo. Suggested: give the title in the form of cantos 15–24, and one way of writing the numbers.
- **line 3** `aparte maltrankviliga ekzemplo de *contrapasso*`, **line 12** `el Pistojo, kiu en la antaŭa kanto` (Low). Terms or names are not spelled as in the cantos before. See the cross-canto points at the end. Cantos 22–24 have *kontrapaso*. Translation and commentary of canto 24 have «Pistoia», those of canto 25 «Pistojo». Suggested: use one form.

### Priority

- Low-priority points only.

### Status (2026-12-26)

Applied:
- As suggested: l. 142.
- **l. 148, line 38**: names take *-n* without a hyphen, in all cantos (*Danten* in `PLAN.md`) («Sciancaton», «Fuccin»).
- **line 3, line 12**: *kontrapaso* also in cantos 25–34, except where the commentary of canto 28 (lines 5 and 121) speaks of the Italian word itself; «Pistojo» also in canto 24.

Not applied:
- **line 1**: the title was left as it is: cantos 1–14 and 26–34 have this form, so the choice belongs to the pass across cantos. The numbers in the body were left for the same reason: cantos 25–34 all have the form «XXIV-a kanto».

## Canto 26

References:
- Carlyle: [texts/en/032-canto-26.md](../../../texts/en/032-canto-26.md)
- Oelsner (Temple Classics): [texts/en-oelsner/027-canto-26.md](../../../texts/en-oelsner/027-canto-26.md)

Targets:
- [verse/eo/it/inferno/26.txt](../../../verse/eo/it/inferno/26.txt)
- [commentary/eo/inferno/26.md](26.md)

### Translation (`26.txt`)

- **l. 108** `Heraklo`; `26.md` **line 83** `La kolonoj de Heraklo` (Low). Hercules has another name in canto 25. Translation and commentary of canto 25 have «Herkulo», cantos 9, 12, 17, 26 and 31 «Heraklo». Suggested: use one name in all cantos.

### Commentary (`26.md`)

- **line 88** `Sevilon kaj Ceŭton ĝis ili atingas la markolon de Ĝibraltaro` (Low). Seville and Ceuta come before the strait. In the poem they reach the strait (l. 107) and then leave Seville on the right and Ceuta on the left (ll. 110–111). The same in all four commentaries. See the English memo. Suggested: take the two cities out of the list, and name them after the strait.

### Priority

- Low-priority points only.

### Status (2026-12-26)

Applied:
- **l. 108, line 83**: «Heraklo» also in canto 25.
- **line 88**: as in the English.

Also changed:
- line 116 quotes the new word of canto 2, l. 35, «temerara».

## Canto 27

References:
- Carlyle: [texts/en/033-canto-27.md](../../../texts/en/033-canto-27.md)
- Oelsner (Temple Classics): [texts/en-oelsner/028-canto-27.md](../../../texts/en-oelsner/028-canto-27.md)

Targets:
- [verse/eo/it/inferno/27.txt](../../../verse/eo/it/inferno/27.txt)
- [commentary/eo/inferno/27.md](27.md)

### Translation (`27.txt`)

- **l. 57** `se via nomo en la mondo restu honorata` (High). The *se* of a wish has become a condition. *se 'l nome tuo nel mondo tegna fronte* is “so may your name hold its own in the world”. “If” with a volitive verb is also not a sentence. The other three languages are right. The same error stands in cantos 10, 29 and 30. Suggested: «kaj via nomo en la mondo restu honorata».
- **l. 42** `Cervia-n`, **l. 102** `Palestrina-n`; `27.md` **line 107** `logi Palestrina-n al kapitulaco`, `27.md` **line 135** `atribuante Guido-n al la oka cirklo`, `27.md` **line 44** `kovanta Ravenna kaj Cervia` (Low). Forms of the accusative of names. Hyphenated accusatives stand beside «kovanta Ravenna kaj Cervia», which has no accusative. Suggested: use one form.

### Commentary (`27.md`)

- No issues found.

### Priority

1. High: l. 57. The *se* of a wish has become a condition

### Status (2026-12-26)

Applied:
- As suggested: l. 57.
- **l. 42, l. 102, line 107, line 135, line 44**: names take *-n* without a hyphen, in all cantos (*Danten* in `PLAN.md`); «kovanta Ravennan kaj Cervian» in line 44.

## Canto 28

References:
- Carlyle: [texts/en/034-canto-28.md](../../../texts/en/034-canto-28.md)
- Oelsner (Temple Classics): [texts/en-oelsner/029-canto-28.md](../../../texts/en-oelsner/029-canto-28.md)

Targets:
- [verse/eo/it/inferno/28.txt](../../../verse/eo/it/inferno/28.txt)
- [commentary/eo/inferno/28.md](28.md)

### Translation (`28.txt`)

- No issues found.

### Commentary (`28.md`)

- **line 5** `en la lasta verso de la poemo` (Medium). “The last line of the poem”. The word *contrapasso* stands in the last line of this canto (l. 142), not of the *Comedy*. The Japanese, 「最終行で」, is right. The Esperanto says plainly “the last line of the poem”. See the English memo. Suggested: «en la lasta verso de la kanto».

### Priority

1. Medium: `28.md` line 5. “The last line of the poem”

### Status (2026-12-26)

Applied:
- As suggested: line 5.

## Canto 29

References:
- Carlyle: [texts/en/035-canto-29.md](../../../texts/en/035-canto-29.md)
- Oelsner (Temple Classics): [texts/en-oelsner/030-canto-29.md](../../../texts/en-oelsner/030-canto-29.md)

Targets:
- [verse/eo/it/inferno/29.txt](../../../verse/eo/it/inferno/29.txt)
- [commentary/eo/inferno/29.md](29.md)

### Translation (`29.txt`)

- **l. 103** `«Se via memoro ne estu forŝtelita`, **l. 105** `sed se ĝi vivu` (High). The *Se* of a wish has become a condition. *Se la vostra memoria non s'imboli … ma s'ella viva* is a wish (English “May your memory not steal away”, Greek «Είθε»). The same error stands in cantos 10, 27 and 30. Suggested: «Via memoro ne estu forŝtelita … sed ĝi vivu sub multaj sunoj,».
- **l. 116** `li igis min`, **l. 117** `bruligi de iu`; `29.md` **line 105** `igis lin bruligi de influa protektanto` (High). “Had me burned” is turned round. *Bruligi* is transitive, “to burn (something)”, so «li igis min bruligi» says “he made me burn (something)”. The commentary has the same construction. Suggested: in the translation «li igis min bruli / per iu,» or «li bruligigis min / de iu,»; in the commentary «igis lin esti bruligita de influa protektanto».
- **l. 48** `la malsanuloj` (Low). “Sicknesses” has become “the sick”. *i mali* are the diseases, gathered into one ditch. English “ailments”, Greek «οι αρρώστιες». Shared by Esperanto and Japanese. Suggested: «la malsanoj».

### Commentary (`29.md`)

- **line 27** `Vergilio vidis Gerion sub la ponto` (Low). *Geri* declined as if it were *Gerio*. The nominative in the same section is «Geri», and «Gerion» is also the monster of canto 17. Suggested: «Geri-n» or «Geri del Bello».

### Priority

1. High: ll. 103, 105. The *Se* of a wish has become a condition
2. High: ll. 116–117. “Had me burned” is turned round

### Status (2026-12-26)

Applied:
- As suggested: l. 103, l. 105; l. 48.
- **l. 116, l. 117, line 105**: as «li igis, ke min / bruligu iu, kiu…», and in the commentary «igis, ke tiun bruligu influa protektanto».
- **line 27**: as «Gerin».

## Canto 30

References:
- Carlyle: [texts/en/036-canto-30.md](../../../texts/en/036-canto-30.md)
- Oelsner (Temple Classics): [texts/en-oelsner/031-canto-30.md](../../../texts/en-oelsner/031-canto-30.md)

Targets:
- [verse/eo/it/inferno/30.txt](../../../verse/eo/it/inferno/30.txt)
- [commentary/eo/inferno/30.md](30.md)

### Translation (`30.txt`)

- **l. 34** `se la alia ne enpiku al vi` (High). The *se* of a wish has become a condition. *se l'altro non ti ficchi / li denti a dosso* is a wish (English “may the other not pierce you”, Greek «μακάρι»). The same error stands in cantos 10, 27 and 29. Suggested: «Ho», mi diris al li, «la alia ne enpiku al vi».

### Commentary (`30.md`)

- No issues found.

### Priority

1. High: l. 34. The *se* of a wish has become a condition

### Status (2026-12-26)

Applied:
- **l. 34**: as «ke la alia ne enpiku al vi».

## Canto 31

References:
- Carlyle: [texts/en/037-canto-31.md](../../../texts/en/037-canto-31.md)
- Oelsner (Temple Classics): [texts/en-oelsner/032-canto-31.md](../../../texts/en-oelsner/032-canto-31.md)

Targets:
- [verse/eo/it/inferno/31.txt](../../../verse/eo/it/inferno/31.txt)
- [commentary/eo/inferno/31.md](31.md)

### Translation (`31.txt`)

- No issues found.

### Commentary (`31.md`)

- **line 94** `proksimume kvin kaj duonan ĝis ses metrojn` (Low). The measure of the five ells has no source. Five Flemish ells of the usual length (about 0.69 m) are about 3.4 m, and the references give no figure. The same in all four commentaries. To be checked. See the English memo. Suggested: leave out the figure (“a long measure for cloth”), or give one that has a source.
- **line 66** `Nimrodo` (Low). Two names for Nimrod in one commentary. The other places and the translation have «Nembroto». This one also lacks the accusative. Suggested: «la biblian ĉasiston-reĝon Nembroton».

### Priority

- Low-priority points only.

### Status (2026-12-26)

Applied:
- As suggested: line 66.
- **line 94**: the figure was replaced by «longa mezurunuo por ŝtofoj».

## Canto 32

References:
- Carlyle: [texts/en/038-canto-32.md](../../../texts/en/038-canto-32.md)
- Oelsner (Temple Classics): [texts/en-oelsner/033-canto-32.md](../../../texts/en-oelsner/033-canto-32.md)

Targets:
- [verse/eo/it/inferno/32.txt](../../../verse/eo/it/inferno/32.txt)
- [commentary/eo/inferno/32.md](32.md)

### Translation (`32.txt`)

- **l. 70** `malhelbluajn vizaĝojn`; `32.md` **line 70** `hundecaj vizaĝoj` (Medium). “Dark blue” in the translation, “doglike” in the commentary. *visi cagnazzi* can be either, so neither is wrong, but the two files do not describe the same line. English, Greek and Japanese have “doglike” in both. Suggested: l. 70 «Poste mi vidis mil hundecajn vizaĝojn».
- **l. 47** `sur la lipojn`, **l. 48** `refermis ilin` (Low). *labbra* is read as “lips”, the commentary speaks of the eyes. *labbra* can be the eyelids (Carlyle; the Japanese) or the lips, so “lips” is not wrong. But l. 48 then seems to close the lips, while the commentary speaks of the eyes. See the English memo. Suggested: «gutis sur la palpebrojn».

### Commentary (`32.md`)

- **line 61** `Identigante sin kiel Camiscion de' Pazzi` (Low). Camiscion's own crime is not told. The commentary does not say what the speaker himself did: he killed his kinsman Ubertino (notes of both references). The same in all four commentaries. See the English memo. Suggested: add a clause saying that he killed his kinsman Ubertino.

### Priority

1. Medium: l. 70. “Dark blue” in the translation, “doglike” in the commentary

### Status (2026-12-26)

Applied:
- As suggested: l. 70, line 70; l. 47, l. 48; line 61.

## Canto 33

References:
- Carlyle: [texts/en/039-canto-33.md](../../../texts/en/039-canto-33.md)
- Oelsner (Temple Classics): [texts/en-oelsner/034-canto-33.md](../../../texts/en-oelsner/034-canto-33.md)

Targets:
- [verse/eo/it/inferno/33.txt](../../../verse/eo/it/inferno/33.txt)
- [commentary/eo/inferno/33.md](33.md)

### Translation (`33.txt`)

- No issues found.

### Commentary (`33.md`)

- **line 115** `jam vidita en la bolanta peĉo` (Low). Michel Zanche is only named in canto 22. He does not appear in canto 22; he is only mentioned at l. 88. The Japanese has it right. See the English memo. Suggested: «jam menciita».

### Priority

- Low-priority points only.

### Status (2026-12-26)

Applied:
- **line 115**: as «jam menciita inter tiuj en la bolanta peĉo».

## Canto 34

References:
- Carlyle: [texts/en/040-canto-34.md](../../../texts/en/040-canto-34.md)
- Oelsner (Temple Classics): [texts/en-oelsner/035-canto-34.md](../../../texts/en-oelsner/035-canto-34.md)

Targets:
- [verse/eo/it/inferno/34.txt](../../../verse/eo/it/inferno/34.txt)
- [commentary/eo/inferno/34.md](34.md)

### Translation (`34.txt`)

- **l. 61** `pli grandan punon` (Low). “The greatest pain” has become a comparative. *c'ha maggior pena* is a superlative here (English “the greatest suffering”, Greek «υποφέρει περισσότερο», Japanese 「最も重い」). Suggested: «kiu havas la plej grandan punon».
- **l. 6** `aspektas de fore muelilo` (Low). The verb for “appears”. *par di lungi un molin* is “a mill comes into sight far off”. *Aspekti* is “to look (like)” and wants a complement. Suggested: «aperas de fore muelilo» (usage not checked in a dictionary).

### Commentary (`34.md`)

- No issues found.

Checked, no issue:
- ll. 113–114: the subject and object, which were reversed, are now right (*quel* covers *la gran secca*; Carlyle “which canopies the great dry land”).

### Priority

- Low-priority points only.

### Status (2026-12-26)

Applied:
- As suggested: l. 61; l. 6.

## Cross-canto points

Matters of consistency between cantos. `PLAN.md` of `dante-commentary` leaves the check across cantos until all 100 are merged, so they are only listed here. The first point goes against the format rules of `PLAN.md`; the others are differences between cantos.

- **Dashes in the commentary**: the rule is ` — ` with spaces. In cantos 4–14 many parentheses are written closed up, `—…—` (about 105 closed dashes). Resolved 2026-12-27: spaced ` — ` in all cantos.
- ***contrapasso***: *kontrapaso* wherever the word occurs in cantos 3–24, *contrapasso* in cantos 25–34. Resolved 2026-12-26: *kontrapaso* in all cantos, except for the Italian word itself in canto 28. Updated 2026-12-27: remaining 10 occurrences of *contrapasso* in *Purgatorio* unified to *kontrapaso*.
- **Circle and ring (*cerchio*, *girone*)**: *rondo* and *cirklo* for the circle, *ringo*, *rondo* and *zono* for the ring. In cantos 13 and 14 the translation has `la dua rondo` where the commentary has *cirklo*, *zono* or *ringo*. Suggested: *cirklo* for the circle and *ringo* for the ring in all cantos, as in canto 11. Resolved 2026-12-26: *cirklo* and *ringo* in all cantos (confirmed 2026-12-27).
- **Grafters (*barattieri*)**: *baratisto* / *baratado* in the commentaries of cantos 21–23, *koruptulo* / *koruptaj* in the translations of cantos 11 and 22. Resolved 2026-12-26: *koruptulo* / *ofica korupto* in all cantos (confirmed 2026-12-27).
- **Names**: `Herkulo` (25) and `Heraklo` (9, 12, 17, 26, 31); `Lucca` (commentary of 21) and `Luko` (8, 18, 33); `Pistoia` (24) and `Pistojo` (25, 32); `Akerono` (commentary of 4) and `Aĥerono` (3, 14); `Persefono` (commentary of 9) and `Proserpino` (commentary of 10); `Faenza` (commentaries of 27 and 32) and `Faenco` (commentary of 33); *Convivio* (1, 2, 21) and *Konvivio* (7, 27); `Virgilon` (23:124) and `Vergilio` elsewhere. In the commentary of canto 33 Francesca appears as `Franciskan`, the form that Saint Francis has in canto 27. Of these, Hercules (`Heraklo`), Lucca (`Luko`), Pistoia (`Pistojo`), Proserpina (`Prozerpino`) and `Vergilio` were made the same in all cantos on 2026-12-26; the others are open. Resolved 2026-12-27: unified across all three canticles to `Aĥerono` (canto 4), `Faenco` (cantos 27, 32), `*Convivio*` (cantos 7, 27), `Francesca`/`Francescan` (canto 33 and *Paradiso* 16), plus stragglers `Heraklo` (*Paradiso* 9) and `Luko` (*Purgatorio* 24).
- **Accusative of names**: with a hyphen (`Mosca-n`, `Capocchio-n`, `Ugolino-n`, `Farinata-n`) and without (`Farinatan`, `Carlinon`, `Alichinon`, `Gerion`). Farinata has both. Resolved 2026-12-26: without a hyphen in all cantos. Updated 2026-12-27: remaining `Niccolò-n` in 29:127 changed to `Niccolòn`.
- **Nested quotations**: 18:61 has the same mark inside as outside. The other cantos have “…” inside «…». Resolved 2026-12-27: changed to `“sipa”` in 18:61.
- **Titles and canto numbers**: cantos 15–24 have the numbered form (“Inferno XV — …” in English); cantos 1–14 and 25–34 have the other. In the body there are both the type `dudek-kvara kanto` and the type `XXVI-a kanto`. Resolved 2026-12-27: unified to `# *Infero*, Kanto N — <Subtitolo>` and `kanto N` (with Arabic canto, book, and ruler ordinal numbers) across all three canticles.
