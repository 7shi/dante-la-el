# Review Memo

Review notes on the AI-generated Greek translation (`verse/el/it/inferno/*.txt`) and commentary (`commentary/el/inferno/*.md`) of all 34 cantos, made on 2026-12-26 after the four commentaries (English, Greek, Esperanto and Japanese) were merged into the same content and the translations aligned with them (`dante-la-el` b1f5236e, `dante-commentary` a0744b0). The two were read against each other, against the other three languages, against the base text, and against Carlyle and Oelsner (Temple Classics). This memo replaces the one written before the merge. The translation and the commentary were fixed by these notes on 2026-12-26: each canto with findings ends with a status of what was applied and what was not. The findings describe the text before the fixes.

Points shared with the English are written fully in the English memo, [commentary/en/inferno/MEMO.md](../../en/inferno/MEMO.md); “See the English memo” below refers to the same canto there. Each point still gives the file, the line, the present wording and a suggestion here.

This memo has 62 points: 2 high (the meaning is wrong or reversed), 7 medium (likely to mislead, or the translation and the commentary contradict each other), and 53 low (wording, spelling, punctuation, or a choice between possible readings). “l.” is a line of the poem; “line” is a line of the commentary file. Present wording is in `code` type. The cross-canto points at the end are not counted. Readings that are only a different choice, and points that agree with the references, are not listed one by one.

Not verified: Greek usage was not checked in a dictionary, so the suggestions need a look from the point of view of the language. The notes of the two references were read for all cantos, but their English translations only where the text was in doubt.

Note: the reference editions are 100+ years old, so scholarly consensus may have shifted. A difference from them is not necessarily an error.

Base text: the translations are made from the Italian of [dante-corpus](https://github.com/7shi/dante-corpus) (Project Gutenberg ebook 1000), not from the text printed in the references. Where the readings differ (see [glossary/variants.tsv](../../../glossary/variants.tsv)), the translation is judged by the base text. The following also come from the base text and are not listed as errors: a period or comma after `?` / `!` and a closing quotation mark (`?».`, `?”,`), a lowercase letter after `?` or `!` within a sentence, `!;` (Inf. xxxiv. 66), and `—:` (Inf. xxi. 15).

## Canto 1

References:
- Carlyle: [texts/en/007-canto-01.md](../../../texts/en/007-canto-01.md)
- Oelsner (Temple Classics): [texts/en-oelsner/002-canto-01.md](../../../texts/en-oelsner/002-canto-01.md)

Targets:
- [verse/el/it/inferno/01.txt](../../../verse/el/it/inferno/01.txt)
- [commentary/el/inferno/01.md](01.md)

### Translation (`01.txt`)

- **l. 63** `έμοιαζε άφωνος` (Low). *fioco* is stronger than in the commentary. *parea fioco* means “seemed hoarse, faint” (both references). The commentary explains it as a hoarse, weak voice or a dim figure, but the translation says “voiceless”. Suggested: «έμοιαζε βραχνός» or «έμοιαζε αδύναμος», with the quotation in the commentary changed to match.
- **l. 32** `παρδαλό αιλουροειδές`, **l. 33** `κηλιδωτό τρίχωμα` (Low). “Spotted” is said twice in two lines. In the Italian the spots come only in l. 33 (*pel macolato*); l. 32 has just *una lonza*. Suggested: drop «παρδαλό» in l. 32 («ένα αιλουροειδές, ευκίνητο και πολύ γρήγορο»), or «μια λεοπάρδαλη».

### Commentary (`01.md`)

- **line 114** `πριν από τη *Κωμωδία*` (Low). Final *-ν* of the article is missing. The article keeps *-ν* before κ. The commentaries of cantos 2, 3, 8, 19 and 28 have «την *Κωμωδία*» (canto 6, line 77, has the same slip). Suggested: «πριν από την *Κωμωδία*».
- **line 56** `Ο πολυσυζητημένος αυτός στίχος αποδίδει κυριολεκτικά` (Low). The old reading of *fermo* in l. 30 is not mentioned. Oelsner takes *'l piè fermo* as the right foot (a slanting climb to the left), and Carlyle mentions this as a possibility. The commentary gives only the weight-bearing foot and the allegory. Optional. See the English memo. Suggested: add a short clause on this reading in all four languages.

### Priority

- Low-priority points only.

### Status (2026-12-26)

Applied:
- **l. 63**: as «βραχνός», with the quotation in line 93.
- **l. 32, l. 33**: «παρδαλό» was dropped, also in the quotation in line 63.
- **line 114**: also in line 77 of the commentary of canto 6.
- **line 56**: with the same clause as the English.

## Canto 2

References:
- Carlyle: [texts/en/008-canto-02.md](../../../texts/en/008-canto-02.md)
- Oelsner (Temple Classics): [texts/en-oelsner/003-canto-02.md](../../../texts/en-oelsner/003-canto-02.md)

Targets:
- [verse/el/it/inferno/02.txt](../../../verse/el/it/inferno/02.txt)
- [commentary/el/inferno/02.md](02.md)

### Translation (`02.txt`)

- **l. 35** `είναι τρέλα`; `02.md` **line 53** `(ιταλ. *folle*, «τρέλα» στη μετάφραση)` (Low). *folle* is rendered “madness”, and the commentary has to excuse it. *folle* here means rash, presumptuous (Carlyle: “foolish”). The commentary explains it correctly and then notes in brackets that the translation has another word. `PLAN.md` asks for the translation to be corrected instead of the commentary excusing it. Shared by Greek and Esperanto. Suggested: «αποκοτιά» in l. 35, and remove the bracket from the commentary.
- **l. 126** `τόσο καλό;»` (Low). The closing full stop is missing. The base text has `?».`, and the other lines of this kind (e.g. canto 1, l. 66) keep the stop. Suggested: «καλό;».

### Commentary (`02.md`)

- No issues found.

### Priority

- Low-priority points only.

### Status (2026-12-26)

Applied:
- As suggested: l. 126.
- **l. 35, line 53**: applied. The words of this line quoted in the commentary of canto 26 (line 116) were changed to match.

## Canto 3

References:
- Carlyle: [texts/en/009-canto-03.md](../../../texts/en/009-canto-03.md)
- Oelsner (Temple Classics): [texts/en-oelsner/004-canto-03.md](../../../texts/en-oelsner/004-canto-03.md)

Targets:
- [verse/el/it/inferno/03.txt](../../../verse/el/it/inferno/03.txt)
- [commentary/el/inferno/03.md](03.md)

### Translation (`03.txt`)

- No issues found.

### Commentary (`03.md`)

- **line 38** `Οι αμέτοχοι: η άρνηση της επιλογής είναι η ίδια επιλογή` (Medium). The section title reads “is the same choice”. The English is “Refusal to Choose Is Itself a Choice”. «η ίδια επιλογή» means “the same choice”. Suggested: «η άρνηση της επιλογής είναι κι αυτή επιλογή» or «…είναι η ίδια μια επιλογή».

### Priority

1. Medium: `03.md` line 38. The section title reads “is the same choice”

### Status (2026-12-26)

Applied:
- **line 38**: as «…είναι κι αυτή επιλογή».

## Canto 4

References:
- Carlyle: [texts/en/010-canto-04.md](../../../texts/en/010-canto-04.md)
- Oelsner (Temple Classics): [texts/en-oelsner/005-canto-04.md](../../../texts/en-oelsner/005-canto-04.md)

Targets:
- [verse/el/it/inferno/04.txt](../../../verse/el/it/inferno/04.txt)
- [commentary/el/inferno/04.md](04.md)

### Translation (`04.txt`)

- No issues found.

### Commentary (`04.md`)

- **line 130** `δύο μεγάλους ισλαμιστές λογίους` (Medium). “Islamic scholars” reads as “Islamists”. In modern Greek ισλαμιστής is a political Islamist, or a scholar of Islam who need not be Muslim. The English is “two great Islamic scholars” (Avicenna and Averroës). Suggested: «δύο μεγάλους μουσουλμάνους λογίους».
- **line 14** `Σηκώνοντας το βλέμμα στο χείλος της σκοτεινής` (Low). “Rising upright” has become “raising his eyes”. The English is “Rising upright on the brink”, for *dritto levato* (l. 5). The translation is right («όρθιος πια»). Suggested: «Έχοντας σηκωθεί όρθιος στο χείλος…».

### Priority

1. Medium: `04.md` line 130. “Islamic scholars” reads as “Islamists”

### Status (2026-12-26)

Applied:
- As suggested: line 130; line 14.

## Canto 5

References:
- Carlyle: [texts/en/011-canto-05.md](../../../texts/en/011-canto-05.md)
- Oelsner (Temple Classics): [texts/en-oelsner/006-canto-05.md](../../../texts/en-oelsner/006-canto-05.md)

Targets:
- [verse/el/it/inferno/05.txt](../../../verse/el/it/inferno/05.txt)
- [commentary/el/inferno/05.md](05.md)

### Translation (`05.txt`)

- **l. 34** `μπροστά στον γκρεμό`; `05.md` **line 42** `μπροστά στον «γκρεμό» (*la ruina*)` (Low). *ruina* as “precipice”. *la ruina* is the fallen rock, which the commentary traces to the earthquake at Christ's death. «γκρεμός» (cliff) loses that link. English “ruin”, Esperanto «ruinaĵo», Japanese 「崩れ落ちた岩場」. Suggested: «στην κατολίσθηση» or «στα χαλάσματα του βράχου» (usage not checked in a dictionary), and the same in the commentary.

### Commentary (`05.md`)

- **line 98** `ο έρωτας του Πάολο «ακόμη δεν με εγκαταλείπει»` (Medium). In l. 105 the love is hers, not Paolo's. *ancor non m'abbandona* (l. 105) is said of her love for Paolo, not of his. The Japanese commentary has it right. See the English memo. Suggested: «ο έρωτάς της για τον Πάολο».

### Priority

1. Medium: `05.md` line 98. In l. 105 the love is hers, not Paolo's

### Status (2026-12-26)

Applied:
- As suggested: line 98.
- **l. 34, line 42**: as «στην κατολίσθηση», the word for *ruina* in canto 12 (ll. 4 and 32).

## Canto 6

References:
- Carlyle: [texts/en/012-canto-06.md](../../../texts/en/012-canto-06.md)
- Oelsner (Temple Classics): [texts/en-oelsner/007-canto-06.md](../../../texts/en-oelsner/007-canto-06.md)

Targets:
- [verse/el/it/inferno/06.txt](../../../verse/el/it/inferno/06.txt)
- [commentary/el/inferno/06.md](06.md)

### Translation (`06.txt`)

- No issues found.

### Commentary (`06.md`)

- No issues found.

### Priority

- Nothing to do.

## Canto 7

References:
- Carlyle: [texts/en/013-canto-07.md](../../../texts/en/013-canto-07.md)
- Oelsner (Temple Classics): [texts/en-oelsner/008-canto-07.md](../../../texts/en-oelsner/008-canto-07.md)

Targets:
- [verse/el/it/inferno/07.txt](../../../verse/el/it/inferno/07.txt)
- [commentary/el/inferno/07.md](07.md)

### Translation (`07.txt`)

- **l. 54** `αγνώριστους σε κάθε αναγνώριση` (Low). The same root twice. “Unrecognizable to every recognition”. Suggested: «σκοτεινούς σε κάθε αναγνώριση», as the commentary puts it.

### Commentary (`07.md`)

- No issues found.

### Priority

- Low-priority points only.

### Status (2026-12-26)

Applied:
- **l. 54**: as «σκοτεινούς απέναντι σε κάθε αναγνώριση», the words of the commentary.

## Canto 8

References:
- Carlyle: [texts/en/014-canto-08.md](../../../texts/en/014-canto-08.md)
- Oelsner (Temple Classics): [texts/en-oelsner/009-canto-08.md](../../../texts/en-oelsner/009-canto-08.md)

Targets:
- [verse/el/it/inferno/08.txt](../../../verse/el/it/inferno/08.txt)
- [commentary/el/inferno/08.md](08.md)

### Translation (`08.txt`)

- No issues found.

### Commentary (`08.md`)

- No issues found.

### Priority

- Nothing to do.

## Canto 9

References:
- Carlyle: [texts/en/015-canto-09.md](../../../texts/en/015-canto-09.md)
- Oelsner (Temple Classics): [texts/en-oelsner/010-canto-09.md](../../../texts/en-oelsner/010-canto-09.md)

Targets:
- [verse/el/it/inferno/09.txt](../../../verse/el/it/inferno/09.txt)
- [commentary/el/inferno/09.md](09.md)

### Translation (`09.txt`)

- **l. 115** `κάνουν όλο τον τόπο κατάστικτο` (Low). *varo* as “spotted”. In *fanno i sepulcri tutt' il loco varo*, *varo* is “uneven”. The merge corrected this in Esperanto («malebena») and Japanese (「起伏」), but not here. Suggested: «ανώμαλο».

### Commentary (`09.md`)

- No issues found.

### Priority

- Low-priority points only.

### Status (2026-12-26)

Applied:
- As suggested: l. 115.

## Canto 10

References:
- Carlyle: [texts/en/016-canto-10.md](../../../texts/en/016-canto-10.md)
- Oelsner (Temple Classics): [texts/en-oelsner/011-canto-10.md](../../../texts/en-oelsner/011-canto-10.md)

Targets:
- [verse/el/it/inferno/10.txt](../../../verse/el/it/inferno/10.txt)
- [commentary/el/inferno/10.md](10.md)

### Translation (`10.txt`)

- **l. 63** `προς εκείνη που ο δικός σας Γκουίντο` (Low). The four languages read l. 63 differently. The English takes *cui* as Virgil, the Greek and the Japanese as Beatrice, and the Esperanto leaves «kiun» without a word to refer to. The commentary gives both readings, so this is a matter of agreement between the languages. See the English memo. Suggested: keep if Beatrice is chosen for all four.

### Commentary (`10.md`)

- **line 73** `την Προσερπίνα, βασίλισσα του Κάτω Κόσμου` (Low). The queen of the underworld has another name in canto 9. She is *la donna che qui regge* (l. 80), Hecate / Proserpina. The commentary of canto 9 has «Περσεφόνη». Suggested: use one name in both cantos.

### Priority

- Low-priority points only.

### Status (2026-12-26)

Applied:
- **l. 63**: kept, since Beatrice was chosen for all four; English and Esperanto were changed.
- **line 73**: «Περσεφόνη» in both cantos.

## Canto 11

References:
- Carlyle: [texts/en/017-canto-11.md](../../../texts/en/017-canto-11.md)
- Oelsner (Temple Classics): [texts/en-oelsner/012-canto-11.md](../../../texts/en-oelsner/012-canto-11.md)

Targets:
- [verse/el/it/inferno/11.txt](../../../verse/el/it/inferno/11.txt)
- [commentary/el/inferno/11.md](11.md)

### Translation (`11.txt`)

- No issues found.

### Commentary (`11.md`)

- **line 108** `Επικαλούμενος την αρχή της *Γένεσης* (2:15, 3:19), η ανθρωπότητα` (Low). A dangling participle. It is Virgil who appeals to *Genesis*, but the subject of the sentence is “humanity”. See the English memo. Suggested: supply Virgil as the subject («…ο Βιργίλιος δείχνει ότι η ανθρωπότητα…»).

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
- [verse/el/it/inferno/12.txt](../../../verse/el/it/inferno/12.txt)
- [commentary/el/inferno/12.md](12.md)

### Translation (`12.txt`)

- **l. 106** `για τις ανελέητες συμφορές` (Low). *danni* as “calamities”. In *si piangon li spietati danni* the tyrants weep for the harm they did. «συμφορές» are calamities that befall one. English “wrongs”, Esperanto «damaĝojn», Japanese 「害」. Suggested: «θρηνούν για τα ανελέητα κακά που έκαναν» or «τα ανελέητα εγκλήματά τους».

### Commentary (`12.md`)

- No issues found.

### Priority

- Low-priority points only.

### Status (2026-12-26)

Applied:
- **l. 106**: as «για τα ανελέητα κακά που έκαναν».

## Canto 13

References:
- Carlyle: [texts/en/019-canto-13.md](../../../texts/en/019-canto-13.md)
- Oelsner (Temple Classics): [texts/en-oelsner/014-canto-13.md](../../../texts/en-oelsner/014-canto-13.md)

Targets:
- [verse/el/it/inferno/13.txt](../../../verse/el/it/inferno/13.txt)
- [commentary/el/inferno/13.md](13.md)

### Translation (`13.txt`)

- **l. 108** `της ψυχής που το βασάνισε`; `13.md` **line 92** `στον αγκαθωτό θάμνο της βασανισμένης σκιάς του` (Medium). Translation and commentary read *molesta* in opposite ways. L. 108 can be “the soul that tormented it [the body]” (Lombardi) or “its tormented soul” (Carlyle). The translation has the first, the commentary the second. English and Esperanto have the second in both files. Either reading is possible, but the two files should agree. Shared by Greek and Japanese. Suggested: change the translation to “its tormented soul”, or change the commentary to the reading of the translation.
- **l. 99** `σαν σπυρί σταριού`; `13.md` **line 81** `σαν σπυρί σταριού` (Low). *spelta* as “wheat”. English “spelt”, Esperanto «spelto», Japanese 「スペルト小麦」. The commentary has the same word. Suggested: «σαν σπυρί όλυρας» (word not checked in a dictionary), in both files.
- **ll. 33, 118, 121, 135, 138** (l. 33 `«Γιατί με τσακίζεις;»`, l. 118 `έλα, θάνατε!»`, l. 121 `στο Τόπο!»`, l. 135 `ζωή σου;»`, l. 138 `πονεμένα;»`) (Low). Closing full stops are missing. The base text has `?».` and `!».`, and the Greek of most other cantos keeps the stop. Suggested: «…;».» and «…!».».
- **l. 121** `στο Τόπο`; `13.md` **line 103** `στη μάχη του Πιέβε αλ Τόπο` (Low). The place name Toppo is spelled like the word “place”. «Τόπο» is the accusative of τόπος, “place”. Suggested: «Τόππο», unless other cantos settle how double consonants are written.

### Commentary (`13.md`)

- **line 94** `Η νομική ακρίβεια του δικαστικού` (Low). “Jurist” has become “judicial officer”. English “jurist”, Esperanto «juristo»; §4 has «νομικός». Suggested: «του νομικού».

### Priority

1. Medium: l. 108. Translation and commentary read *molesta* in opposite ways

### Status (2026-12-26)

Applied:
- As suggested: l. 99, line 81; ll. 33, 118, 121, 135, 138; line 94.
- **l. 108, line 92**: in the commentary: line 92 now has the reading of the translation and gives “its tormented shade” beside it, as all four commentaries do. The translation was kept.
- **l. 121, line 103**: as «Τόππο» in both files.

## Canto 14

References:
- Carlyle: [texts/en/020-canto-14.md](../../../texts/en/020-canto-14.md)
- Oelsner (Temple Classics): [texts/en-oelsner/015-canto-14.md](../../../texts/en-oelsner/015-canto-14.md)

Targets:
- [verse/el/it/inferno/14.txt](../../../verse/el/it/inferno/14.txt)
- [commentary/el/inferno/14.md](14.md)

### Translation (`14.txt`)

- No issues found.

### Commentary (`14.md`)

- **line 75** `η πέτρινη κοίτη και οι όχθες του σβήνουν κάθε φλόγα` (Low). The stream, not its stone bed, quenches the flames. In l. 90 (*che sovra sé tutte fiammelle ammorta*) the stream quenches the flames, and canto 15, ll. 2–3, says that its vapour does so. The same in all four commentaries. See the English memo. Suggested: make the stream the subject of «σβήνουν».
- **line 88** `έκρυψε κάποτε τον βρέφος Δία` (Low). Wrong gender of the article. βρέφος is neuter. Suggested: «το βρέφος Δία».
- **line 21** `χαρτογραφώντας χωρικά τις τρεις ζώνες της βίας` (Low). Translation and commentary use different words for the ring. See the cross-canto points at the end. Translation and commentary have γύρος, except here «ζώνες». Suggested: use one word.

### Priority

- Low-priority points only.

### Status (2026-12-26)

Applied:
- As suggested: line 75; line 88.
- **line 21**: «ζώνη» for the ring in the translation and the commentary here, and also in cantos 13, 15, 16 and 17.

## Canto 15

References:
- Carlyle: [texts/en/021-canto-15.md](../../../texts/en/021-canto-15.md)
- Oelsner (Temple Classics): [texts/en-oelsner/016-canto-15.md](../../../texts/en-oelsner/016-canto-15.md)

Targets:
- [verse/el/it/inferno/15.txt](../../../verse/el/it/inferno/15.txt)
- [commentary/el/inferno/15.md](15.md)

### Translation (`15.txt`)

- No issues found.

### Commentary (`15.md`)

- No issues found.

### Priority

- Nothing to do.

## Canto 16

References:
- Carlyle: [texts/en/022-canto-16.md](../../../texts/en/022-canto-16.md)
- Oelsner (Temple Classics): [texts/en-oelsner/017-canto-16.md](../../../texts/en-oelsner/017-canto-16.md)

Targets:
- [verse/el/it/inferno/16.txt](../../../verse/el/it/inferno/16.txt)
- [commentary/el/inferno/16.md](16.md)

### Translation (`16.txt`)

- No issues found.

### Commentary (`16.md`)

- **line 134** `σε αναμονή για το τι θα αποκρίνονταν από το σκοτάδι` (Low). Plural verb with a singular subject. «τι» is singular. The English is “what will answer from the dark”. Suggested: «για το τι θα αποκριθεί από το σκοτάδι».

### Priority

- Low-priority points only.

### Status (2026-12-26)

Applied:
- As suggested: line 134.

## Canto 17

References:
- Carlyle: [texts/en/023-canto-17.md](../../../texts/en/023-canto-17.md)
- Oelsner (Temple Classics): [texts/en-oelsner/018-canto-17.md](../../../texts/en-oelsner/018-canto-17.md)

Targets:
- [verse/el/it/inferno/17.txt](../../../verse/el/it/inferno/17.txt)
- [commentary/el/inferno/17.md](17.md)

### Translation (`17.txt`)

- **l. 130** `κατεβαίνει κουρασμένο απ’ όπου ορμά γοργό` (Medium). The falcon comes down “from” the place it left. *discende lasso onde si move isnello* is “comes down weary to where it set out swift”. As written, the bird comes down from the place it left. The Japanese is right. See the English memo. Suggested: «κατεβαίνει κουρασμένο εκεί απ’ όπου ξεκινά γοργό».

### Commentary (`17.md`)

- **line 149** `σαν βέλος που φεύγει από τη χορδή (*cocca*)` (Medium). *cocca* is glossed as the string. *cocca* is the arrow (its notch), and *corda* the string. The Japanese has the gloss in the right place. See the English memo. Suggested: «σαν βέλος (*cocca*) που φεύγει από τη χορδή».
- **line 80** `τον Φλωρεντινό χρηματιστή` (Low). “Financier” has become “stockbroker”. English “financier”, Esperanto «financisto», Japanese 「金融家」. Suggested: «τον Φλωρεντινό τραπεζίτη».
- **line 112** `κωπηλασία, κολύμπι, ελιγμός` (Low). The three images are not those of the English. The English is “boating, swimming, rowing”; the Greek has “rowing, swimming, manoeuvring”. Suggested: «βαρκάδα, κολύμπι, κωπηλασία».

### Priority

1. Medium: l. 130. The falcon comes down “from” the place it left
2. Medium: `17.md` line 149. *cocca* is glossed as the string

### Status (2026-12-26)

Applied:
- As suggested: line 149; line 80; line 112.
- **l. 130**: with the verb kept: «εκεί απ’ όπου ορμά γοργό».

## Canto 18

References:
- Carlyle: [texts/en/024-canto-18.md](../../../texts/en/024-canto-18.md)
- Oelsner (Temple Classics): [texts/en-oelsner/019-canto-18.md](../../../texts/en-oelsner/019-canto-18.md)

Targets:
- [verse/el/it/inferno/18.txt](../../../verse/el/it/inferno/18.txt)
- [commentary/el/inferno/18.md](18.md)

### Translation (`18.txt`)

- No issues found.

### Commentary (`18.md`)

- **line 137** `ο Δάντης —μαζί με τον αναγνώστη— υπενθυμίζεται ότι` (Low). Wrong construction of the passive. The person who is reminded stands in the dative construction, not as the subject. Suggested: «στον Δάντη —μαζί με τον αναγνώστη— υπενθυμίζεται ότι».
- **line 141** `οι αποπλανητές οπλίζουν τη γοητεία` (Low). “Weaponize charm” has become “arm charm”. English “weaponize”, Esperanto «armiligas». «οπλίζουν» means “supply with arms”. Suggested: «μετατρέπουν σε όπλο τη γοητεία».

### Priority

- Low-priority points only.

### Status (2026-12-26)

Applied:
- As suggested: line 141.
- **line 137**: as «ο Δάντης … δέχεται την υπενθύμιση ότι», because the participle at the head of the sentence needs Dante as the subject.

## Canto 19

References:
- Carlyle: [texts/en/025-canto-19.md](../../../texts/en/025-canto-19.md)
- Oelsner (Temple Classics): [texts/en-oelsner/020-canto-19.md](../../../texts/en-oelsner/020-canto-19.md)

Targets:
- [verse/el/it/inferno/19.txt](../../../verse/el/it/inferno/19.txt)
- [commentary/el/inferno/19.md](19.md)

### Translation (`19.txt`)

- No issues found.

### Commentary (`19.md`)

- No issues found.

### Priority

- Nothing to do.

## Canto 20

References:
- Carlyle: [texts/en/026-canto-20.md](../../../texts/en/026-canto-20.md)
- Oelsner (Temple Classics): [texts/en-oelsner/021-canto-20.md](../../../texts/en-oelsner/021-canto-20.md)

Targets:
- [verse/el/it/inferno/20.txt](../../../verse/el/it/inferno/20.txt)
- [commentary/el/inferno/20.md](20.md)

### Translation (`20.txt`)

- **l. 128** `αφού δεν σου στάθηκε ανώφελο`; `20.md` **line 139** `«δεν του στάθηκε ανώφελη»` (Low). “Did not harm” has become “was not useless”. *non ti nocque* is “did not harm you”. The implication is close, but the words differ (English “did not harm”, Esperanto «ne malutilis»). The commentary has the same. Suggested: «δεν σε έβλαψε», in both files.
- **l. 2** `στο εικοστό τραγούδι` (Low). Another word for *canto*. The commentaries have «άσμα» throughout. Suggested: «στο εικοστό άσμα».

### Commentary (`20.md`)

- **line 70** `μια παράλειψη που συζητούν από παλιά οι σχολιαστές` (Low). “A slip” has become “an omission”. Dante's two placings of Manto are a contradiction, not something left out. The English is “a slip”. Suggested: «μια αβλεψία» or «μια ασυνέπεια».
- **line 133** `σηματοδοτεί την προσέγγιση του χαράματος του Σαββάτου` (Low). At the setting of the moon it is dawn, not the approach of dawn. Carlyle and Oelsner put the hour at or shortly after sunrise, not before it. The same in all four commentaries. See the English memo. Suggested: say that it marks the sunrise.

### Priority

- Low-priority points only.

### Status (2026-12-26)

Applied:
- As suggested: l. 128, line 139; l. 2.
- **line 70**: as «μια αβλεψία».
- **line 133**: as «σηματοδοτεί την ανατολή του ήλιου του Σαββάτου».

## Canto 21

References:
- Carlyle: [texts/en/027-canto-21.md](../../../texts/en/027-canto-21.md)
- Oelsner (Temple Classics): [texts/en-oelsner/022-canto-21.md](../../../texts/en-oelsner/022-canto-21.md)

Targets:
- [verse/el/it/inferno/21.txt](../../../verse/el/it/inferno/21.txt)
- [commentary/el/inferno/21.md](21.md)

### Translation (`21.txt`)

- **l. 5** `των Κακών Τάφρων` (Low). *Malebolge* is translated only here. The other cantos and the commentaries have «Μαλεμπόλτζε». Suggested: «των Μαλεμπόλτζε».
- **l. 46** `κουλουριασμένος` (Low). *convolto* is read differently in English and Japanese. Greek and Esperanto have “curled up, bent”, English “coated” and Japanese 「瀝青まみれになって」. The commentary gives both readings, so this is no error. Suggested: choose one reading for all four.

### Commentary (`21.md`)

- **line 35** `Η Λούκκα: το δημόσιο αξίωμα` (Low). Lucca is spelled as in no other canto. The section title and the prose of this commentary have the double consonant. Cantos 18 and 33 have «Λούκα». Suggested: use one form.

### Priority

- Low-priority points only.

### Status (2026-12-26)

Applied:
- As suggested: l. 5.
- **l. 46**: as «αλειμμένος με πίσσα», the reading of the English and the Japanese. The commentary still gives both readings.
- **line 35**: kept: «Λούκκα» was chosen (Purgatorio 24 has it too), and cantos 18 and 33 were changed to it.

## Canto 22

References:
- Carlyle: [texts/en/028-canto-22.md](../../../texts/en/028-canto-22.md)
- Oelsner (Temple Classics): [texts/en-oelsner/023-canto-22.md](../../../texts/en-oelsner/023-canto-22.md)

Targets:
- [verse/el/it/inferno/22.txt](../../../verse/el/it/inferno/22.txt)
- [commentary/el/inferno/22.md](22.md)

### Translation (`22.txt`)

- **l. 28** `οι αμαρτωλοί.` (Low). A full stop in the middle of a sentence. The next line goes on with a small «μα». The base text has a semicolon. Suggested: «οι αμαρτωλοί·».
- **l. 87** `διεφθαρμένος`, **l. 136** `ο δωρολήπτης` (Low). The word for the grafters is not the same throughout. The Italian has *barattier* in both lines. The translation has both words; the commentary has «δωρολήπτες». Suggested: «δωρολήπτης» in l. 87 too.
- **l. 29** `Μπαρμπαρίτσια`, **l. 59** `Μπαρμπαρίτσια`, **l. 145** `Μπαρμπαρίτσια`; `22.md` **lines 14, 33, 57, 59, 87, 111, 130** `Μπαρμπαρίτσια` (Low). Barbariccia is not spelled as in canto 21. Canto 21 has «Μπαρμπαρίτσα» in the translation (l. 120) and in the commentary (lines 113 and 126). The base text has *Barbariccia* in both cantos. Suggested: «Μπαρμπαρίτσα», since the *i* of *-ccia* is silent.

### Commentary (`22.md`)

- No issues found.

### Priority

- Low-priority points only.

### Status (2026-12-26)

Applied:
- As suggested: l. 28; l. 87, l. 136; l. 29, l. 59, l. 145, lines 14, 33, 57, 59, 87, 111, 130.

## Canto 23

References:
- Carlyle: [texts/en/029-canto-23.md](../../../texts/en/029-canto-23.md)
- Oelsner (Temple Classics): [texts/en-oelsner/024-canto-23.md](../../../texts/en-oelsner/024-canto-23.md)

Targets:
- [verse/el/it/inferno/23.txt](../../../verse/el/it/inferno/23.txt)
- [commentary/el/inferno/23.md](23.md)

### Translation (`23.txt`)

- **l. 42** `τόσο, που φορά μονάχα ένα πουκάμισο` (High). The mother does not stop even to put on a shift. *non s'arresta … tanto che solo una camiscia vesta*: *tanto* goes with *non s'arresta*, “does not stop even long enough to put on a shift”. The English translation has this sense, and so do the English, Greek and Esperanto commentaries. The translation says that she runs so hard that she wears only a shirt, against its own commentary. Suggested: «ούτε όσο χρειάζεται για να φορέσει ένα πουκάμισο·».

### Commentary (`23.md`)

- No issues found.

### Priority

1. High: l. 42. The mother does not stop even to put on a shift

### Status (2026-12-26)

Applied:
- As suggested: l. 42.

## Canto 24

References:
- Carlyle: [texts/en/030-canto-24.md](../../../texts/en/030-canto-24.md)
- Oelsner (Temple Classics): [texts/en-oelsner/025-canto-24.md](../../../texts/en-oelsner/025-canto-24.md)

Targets:
- [verse/el/it/inferno/24.txt](../../../verse/el/it/inferno/24.txt)
- [commentary/el/inferno/24.md](24.md)

### Translation (`24.txt`)

- **l. 149** `τότε αυτός`, **l. 150** `από αυτό` (Low). The pronoun changes gender. L. 149 has the masculine (for ατμός), l. 150 the neuter for the same thing. Suggested: «από αυτόν».
- **l. 37** `οι Κακόλακκοι` (Low). *Malebolge* is translated only here. The commentary of this canto has «οι Μαλεμπόλτζε». Suggested: «οι Μαλεμπόλτζε».
- **l. 2** `μετριάζει τις αχτίδες του` (Low). The hair of the sun is lost. *i crin* are the locks of the sun. The other three languages keep the image. Suggested: «τα μαλλιά του».

### Commentary (`24.md`)

- No issues found.

### Priority

- Low-priority points only.

### Status (2026-12-26)

Applied:
- As suggested: l. 149, l. 150; l. 37.
- **l. 2**: as «απαλύνει τα μαλλιά του».

## Canto 25

References:
- Carlyle: [texts/en/031-canto-25.md](../../../texts/en/031-canto-25.md)
- Oelsner (Temple Classics): [texts/en-oelsner/026-canto-25.md](../../../texts/en-oelsner/026-canto-25.md)

Targets:
- [verse/el/it/inferno/25.txt](../../../verse/el/it/inferno/25.txt)
- [commentary/el/inferno/25.md](25.md)

### Translation (`25.txt`)

- No issues found.

### Commentary (`25.md`)

- **line 1** `# Κλεμμένα σώματα: αλληγορία και υπόβαθρο` (Low). Title and canto numbers are written in another way. The cantos before it have titles of the form “Inferno XXIV — …”. The same in English, Greek and Esperanto. See the English memo. Suggested: give the title in the form of cantos 15–24.
- **line 3** `ιδιαίτερα ανησυχητική μορφή *contrappasso*` (Low). Terms or names are not spelled as in the cantos before. See the cross-canto points at the end. Cantos 22–24 have *contrapasso*, with one *p*. Suggested: use one form.

### Priority

- Low-priority points only.

### Status (2026-12-26)

Applied:
- **line 3**: *contrapasso*, the spelling of the base text, in all cantos.

Not applied:
- **line 1**: the title was left as it is: cantos 1–14 and 26–34 have this form, so the choice belongs to the pass across cantos.

## Canto 26

References:
- Carlyle: [texts/en/032-canto-26.md](../../../texts/en/032-canto-26.md)
- Oelsner (Temple Classics): [texts/en-oelsner/027-canto-26.md](../../../texts/en-oelsner/027-canto-26.md)

Targets:
- [verse/el/it/inferno/26.txt](../../../verse/el/it/inferno/26.txt)
- [commentary/el/inferno/26.md](26.md)

### Translation (`26.txt`)

- **l. 57** `όπως προκάλεσαν την οργή` (Low). The four languages read *vanno come a l'ira* differently. In *così insieme / a la vendetta vanno come a l'ira* Ulysses and Diomedes go together to punishment as they went to wrath, their own: English “as they went to wrath”, Esperanto «kiel al la kolero», and Carlyle and Oelsner “as erst in wrath”. Greek and Japanese have them provoke wrath, in the Japanese that of God. All four commentaries give both readings, so this is a choice and no error, but the four texts should agree. English and Esperanto need no change. Suggested: «πορεύονται στην τιμωρία, όπως άλλοτε στην οργή·».

### Commentary (`26.md`)

- **line 40** `Έπειτα στρέφεται στο Β΄ Βασιλειών 2` (High). Wrong book of the Bible. Elijah's ascent is in 2 Kings 2 (both references). In the Greek naming of the Septuagint «Β΄ Βασιλειών» is 2 Samuel. Suggested: «Δ΄ Βασιλειών 2», or «Β΄ Βασιλέων 2».
- **line 88** `τη Σεβίλλη και τη Θέουτα ώσπου φτάνουν στο στενό του Γιβραλτάρ` (Low). Seville and Ceuta come before the strait. In the poem they reach the strait (l. 107) and then leave Seville on the right and Ceuta on the left (ll. 110–111). The same in all four commentaries. See the English memo. Suggested: take the two cities out of the list, and name them after the strait.

### Priority

1. High: `26.md` line 40. Wrong book of the Bible

### Status (2026-12-26)

Applied:
- As suggested: l. 57.
- **line 40**: as «Δ΄ Βασιλειών 2».
- **line 88**: as in the English.

Also changed:
- line 116 quotes the new word of canto 2, l. 35, «αποκοτιά».

## Canto 27

References:
- Carlyle: [texts/en/033-canto-27.md](../../../texts/en/033-canto-27.md)
- Oelsner (Temple Classics): [texts/en-oelsner/028-canto-27.md](../../../texts/en-oelsner/028-canto-27.md)

Targets:
- [verse/el/it/inferno/27.txt](../../../verse/el/it/inferno/27.txt)
- [commentary/el/inferno/27.md](27.md)

### Translation (`27.txt`)

- No issues found.

### Commentary (`27.md`)

- **line 1** `# Η απάτη που δεν μπορεί να αφεθεί` (Low). The verb of the title can be taken in another sense. The English is “The Fraud That Cannot Absolve Itself”. «να αφεθεί» alone can be read as “be let go”, and “itself” is lost. Suggested: «Η απάτη που δεν μπορεί να δώσει άφεση στον εαυτό της».

### Priority

- Low-priority points only.

### Status (2026-12-26)

Applied:
- As suggested: line 1.

## Canto 28

References:
- Carlyle: [texts/en/034-canto-28.md](../../../texts/en/034-canto-28.md)
- Oelsner (Temple Classics): [texts/en-oelsner/029-canto-28.md](../../../texts/en-oelsner/029-canto-28.md)

Targets:
- [verse/el/it/inferno/28.txt](../../../verse/el/it/inferno/28.txt)
- [commentary/el/inferno/28.md](28.md)

### Translation (`28.txt`)

- **l. 22** `χάνοντας μεσαία σανίδα ή πλαϊνή` (Low). The part of the barrel. *mezzul* and *lulla* are the middle and side pieces of the bottom of the barrel, not boards of its body. Esperanto and Japanese are right. See the English memo. Suggested: name the bottom of the barrel (πυθμένας).

### Commentary (`28.md`)

- **line 5** `στον τελευταίο στίχο του ποιήματος` (Medium). “The last line of the poem”. The word *contrapasso* stands in the last line of this canto (l. 142), not of the *Comedy*. The Japanese, 「最終行で」, is right. The Greek says plainly “the last line of the poem”. See the English memo. Suggested: «στον τελευταίο στίχο του άσματος».

### Priority

1. Medium: `28.md` line 5. “The last line of the poem”

### Status (2026-12-26)

Applied:
- As suggested: line 5.
- **l. 22**: as «μεσαία ή πλαϊνή σανίδα του πυθμένα».

## Canto 29

References:
- Carlyle: [texts/en/035-canto-29.md](../../../texts/en/035-canto-29.md)
- Oelsner (Temple Classics): [texts/en-oelsner/030-canto-29.md](../../../texts/en-oelsner/030-canto-29.md)

Targets:
- [verse/el/it/inferno/29.txt](../../../verse/el/it/inferno/29.txt)
- [commentary/el/inferno/29.md](29.md)

### Translation (`29.txt`)

- **l. 16** `κι εγώ τον ακολουθούσα`, **l. 17** `ο οδηγός, δίνοντας ήδη την απάντησή μου` (Low). The guide is cut off from his verb. «ο οδηγός» now stands beside «εγώ», and the guide seems to give the answer. Suggested: l. 16 «Στο μεταξύ ο οδηγός προχωρούσε κι εγώ τον ακολουθούσα,», l. 17 «δίνοντας ήδη την απάντησή μου».

### Commentary (`29.md`)

- No issues found.

### Priority

- Low-priority points only.

### Status (2026-12-26)

Applied:
- As suggested: l. 16, l. 17.

## Canto 30

References:
- Carlyle: [texts/en/036-canto-30.md](../../../texts/en/036-canto-30.md)
- Oelsner (Temple Classics): [texts/en-oelsner/031-canto-30.md](../../../texts/en-oelsner/031-canto-30.md)

Targets:
- [verse/el/it/inferno/30.txt](../../../verse/el/it/inferno/30.txt)
- [commentary/el/inferno/30.md](30.md)

### Translation (`30.txt`)

- No issues found.

### Commentary (`30.md`)

- No issues found.

### Priority

- Nothing to do.

## Canto 31

References:
- Carlyle: [texts/en/037-canto-31.md](../../../texts/en/037-canto-31.md)
- Oelsner (Temple Classics): [texts/en-oelsner/032-canto-31.md](../../../texts/en-oelsner/032-canto-31.md)

Targets:
- [verse/el/it/inferno/31.txt](../../../verse/el/it/inferno/31.txt)
- [commentary/el/inferno/31.md](31.md)

### Translation (`31.txt`)

- **l. 10** `ούτε νύχτα ούτε μέρα` (Low). “Less than night and less than day” has become “neither”. *men che notte e men che giorno*. The other three languages keep the comparison. Suggested: «Εκεί ήταν λιγότερο από νύχτα και λιγότερο από μέρα,».

### Commentary (`31.md`)

- **line 94** `περίπου πέντε μισό με έξι μέτρα` (Low). The measure of the five ells has no source. Five Flemish ells of the usual length (about 0.69 m) are about 3.4 m, and the references give no figure. The same in all four commentaries. To be checked. See the English memo. Suggested: leave out the figure (“a long measure for cloth”), or give one that has a source.

### Priority

- Low-priority points only.

### Status (2026-12-26)

Applied:
- As suggested: l. 10.
- **line 94**: the figure was replaced by «μεγάλη μονάδα μέτρησης υφασμάτων».

## Canto 32

References:
- Carlyle: [texts/en/038-canto-32.md](../../../texts/en/038-canto-32.md)
- Oelsner (Temple Classics): [texts/en-oelsner/033-canto-32.md](../../../texts/en-oelsner/033-canto-32.md)

Targets:
- [verse/el/it/inferno/32.txt](../../../verse/el/it/inferno/32.txt)
- [commentary/el/inferno/32.md](32.md)

### Translation (`32.txt`)

- **l. 47** `πάνω στα χείλη`, **l. 48** `τα ξανάκλεισε` (Low). *labbra* is read as “lips”, the commentary speaks of the eyes. *labbra* can be the eyelids (Carlyle; the Japanese) or the lips, so “lips” is not wrong. But l. 48 then seems to close the lips, while the commentary speaks of the eyes. See the English memo. Suggested: «έσταξαν πάνω στα βλέφαρα».

### Commentary (`32.md`)

- **line 61** `Συστηνόμενος ως Καμιτσιόνε ντε Πάτσι` (Low). Camiscion's own crime is not told. The commentary does not say what the speaker himself did: he killed his kinsman Ubertino (notes of both references). The same in all four commentaries. See the English memo. Suggested: add a clause saying that he killed his kinsman Ubertino.

### Priority

- Low-priority points only.

### Status (2026-12-26)

Applied:
- As suggested: l. 47, l. 48; line 61.

## Canto 33

References:
- Carlyle: [texts/en/039-canto-33.md](../../../texts/en/039-canto-33.md)
- Oelsner (Temple Classics): [texts/en-oelsner/034-canto-33.md](../../../texts/en-oelsner/034-canto-33.md)

Targets:
- [verse/el/it/inferno/33.txt](../../../verse/el/it/inferno/33.txt)
- [commentary/el/inferno/33.md](33.md)

### Translation (`33.txt`)

- No issues found.

### Commentary (`33.md`)

- **line 115** `που ήδη συναντήσαμε στην κοχλάζουσα πίσσα` (Low). Michel Zanche is only named in canto 22. He does not appear in canto 22; he is only mentioned at l. 88. The Japanese has it right. See the English memo. Suggested: «που ήδη κατονομάστηκε».
- **line 80** `τέτοιο σταυρό` (Low). The quoted words are not in the translation. The commentary quotes *croce* literally as a cross. Esperanto and Japanese agree with their translations. L. 87 has «σε τέτοιο μαρτύριο». See the English memo. Suggested: «σε τέτοιο σταυρό» in l. 87, or say in the commentary that the Italian is literally a cross.

### Priority

- Low-priority points only.

### Status (2026-12-26)

Applied:
- **line 115**: as «που έχει ήδη κατονομαστεί ανάμεσα σε όσους βρίσκονται…».
- **line 80**: in l. 87: «να ανεβάσεις τα παιδιά του σε τέτοιο σταυρό».

## Canto 34

References:
- Carlyle: [texts/en/040-canto-34.md](../../../texts/en/040-canto-34.md)
- Oelsner (Temple Classics): [texts/en-oelsner/035-canto-34.md](../../../texts/en-oelsner/035-canto-34.md)

Targets:
- [verse/el/it/inferno/34.txt](../../../verse/el/it/inferno/34.txt)
- [commentary/el/inferno/34.md](34.md)

### Translation (`34.txt`)

- No issues found.

### Commentary (`34.md`)

- **line 97** `η ξηρά τυλίχτηκε τη θάλασσα σαν πέπλο` (Low). “The land put on the sea” is not a sentence. The passive «τυλίχτηκε» has an accusative object. Suggested: «η ξηρά τυλίχτηκε με τη θάλασσα σαν με πέπλο», which also agrees with l. 123 of the translation.

Checked, no issue:
- ll. 113–114: the subject and object, which were reversed, are now right (*quel* covers *la gran secca*; Carlyle “which canopies the great dry land”).

### Priority

- Low-priority points only.

### Status (2026-12-26)

Applied:
- As suggested: line 97.

## Cross-canto points

Matters of consistency between cantos. `PLAN.md` of `dante-commentary` leaves the check across cantos until all 100 are merged, so they are only listed here. The first point goes against the format rules of `PLAN.md`; the others are differences between cantos.

- **Dashes in the commentary**: the rule is ` — ` with spaces. In cantos 4–34 many parentheses are written closed up, `—…—` (about 315 closed dashes). If closed dashes are to be allowed for parentheses in Greek, the rule should say so. Resolved 2026-12-27: spaced ` — ` in all cantos per `PLAN.md`; U+00B7 middle dots also normalized to Greek ano teleia `·` (U+0387).
- ***contrapasso***: *contrapasso* in cantos 6–10, 12, 13, 17–24 and 28; *contrappasso* in cantos 3, 5, 25–27 and 29–34. Resolved 2026-12-26: *contrapasso* in all cantos (confirmed across all three canticles 2026-12-27).
- **Ring (*girone*)**: `ζώνη` in cantos 11, 12, 14 and 17, `διάζωμα` in canto 13, `γύρος` in the translation of canto 14, `δακτύλιος` in the commentaries of cantos 15 and 16. Suggested: `κύκλος` for the circle and `ζώνη` for the ring in all cantos, as in canto 11. Resolved 2026-12-26: `ζώνη` for the ring in all cantos (confirmed 2026-12-27).
- **Malebolge**: `Μαλεμπόλτζε`, except `Κακών Τάφρων` (21:5) and `Κακόλακκοι` (24:37). Resolved 2026-12-26: `Μαλεμπόλτζε` in all cantos (confirmed 2026-12-27).
- **Names**: Lucca is `Λούκκα` in the commentary of canto 21 and `Λούκα` in cantos 18 and 33. Proserpina is `Περσεφόνη` in the commentary of canto 9 and `Προσερπίνα` in that of canto 10. Resolved 2026-12-26: `Λούκκα` and `Περσεφόνη` in all cantos (confirmed across all three canticles 2026-12-27).
- **Full stop after `;»` and `!»` in the translation**: 65 lines keep it after the base text (`?».`), and 20 drop it: 2:126, 13:33, 118, 121, 135, 138, 15:24, 30, 48, 17:3, 23:90, 99, 24:151, 25:3, 18, 30:93, 117, 120, 123, 132. In three more lines a comma or semicolon after the quotation mark is dropped: 17:111, 129 and 25:37. On 2026-12-26 the stop was put back in 2:126 and in the five lines of canto 13; the other places are open. Resolved 2026-12-27: redundant `.` after `;»` and `!»` dropped across all three canticles per Modern Greek punctuation; missing commas restored in 17:111 and 17:129 (25:37 ends the sentence cleanly at `;»`).
- **Nested quotations**: 7:121, 15:119, 16:84 and 18:61 have the same mark inside as outside. The other cantos have “…” inside «…». Resolved 2026-12-27: inner `“…”` in all four places.
- **Apostrophe**: straight `'` in the translation of cantos 23, 24, 26, 29 and 30, mixed in canto 33, and `’` elsewhere. The numeral sign after canto numbers is `’` in the commentaries of cantos 4–14 and `΄` elsewhere. Resolved 2026-12-27: curly `’` for all apostrophes (commentary and translation); canto and book numbers converted to Arabic numerals; `΄` (U+0384) used on all remaining Greek numerals (rulers, popes, Bible book prefixes).
- **Titles**: cantos 15–24 have the numbered form (“Inferno XV — …” in English); cantos 1–14 and 25–34 have the other. Resolved 2026-12-27: unified to `# *Κόλαση*, Άσμα N — <Υπότιτλος>` with Arabic canto numbers across all three canticles.
