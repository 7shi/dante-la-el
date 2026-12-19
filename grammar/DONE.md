# Done

The items of [PLAN.md](PLAN.md) that are done.

The line-by-line translations and their scripts named below under `commentary/` (`commentary/el-grc/`, `commentary/en-la-la/`, `commentary/scripts/`, and the like) have been in [`verse/`](../verse/) since 2026-12-10 (`verse/el/grc/`, `verse/en/la-la/`, `verse/scripts/`); the records keep the old paths.

The commentaries named below as `grammar/<source>/` (`grammar/en/`, `grammar/grc/`, `grammar/la/`, and the like) have been in `grammar/en/<source>/` since 2026-12-10 (`grammar/en/en/`, `grammar/en/grc/`, `grammar/en/la/`), under the language they are written in; the records and their headings keep the old paths.

## 1. grammar/en

`make grammar CANTICLE=inferno SOURCE=en`: the Italian of Carlyle's edition (`texts/en/`) compared block by block with his English (`editions/en-blocks.txt`): where the English departs from a word-for-word rendering, and how. Cantos 1–2 were tried and the prompt tuned on them; then all 34 cantos of the Inferno were generated (gpt-6-astra).

The review (2026-11-16):

- Checked by script over all 34 cantos: every canto has its summary; the sections run from line 1 to the last line of the canto with no gap or overlap; every Italian word in italics in a bullet is found in the lines of its range (one bullet takes up a word of a later line of the same block, *Quante … lucciole*, XXVI 25–29). No bullet is out of form, and there are no translation notes. Bullets per line (1.3–1.7) and the length of the summaries (340–455 words) are even over the cantos.
- No bullet is given only to a subject supplied from the verb ending or to an article before a possessive left out; these are summed up in the summaries. The bullets whose rendering differs from the translation only in an article (about 160) are kept, as words supplied or left out.
- Read: cantos IX 43–54, XXI 65–76, XXXIII 1–21 in full, and 40 bullets drawn at random from all cantos. The renderings, the word order, the changes of construction, and the choices of words are described correctly; where a reading is open, it is given as Carlyle's (*dov’ era* IV 105, *Vedi* XXVII 24). Nothing was corrected.

## Rebase onto main

The el branch was rebased onto main (903e1f18), which added to `texts/` what the later steps need:

- the leaf of Oelsner's Inferno with pp. 385–386 (canto XXXIV), so that `source.oelsner_passages` reads every spread of the Inferno;
- three misprints of Oelsner's Italian corrected (`abbandono` II 34, `corrono` XV 122, `rimanga` XXIX 22);
- `texts/en-purgatorio/` and `texts/en-paradiso/`, the Temple Classics Purgatorio and Paradiso, with Oelsner's Italian and Okey's English facing it tercet by tercet.

The reports of `editions/` were checked and updated after it (see [editions/DONE.md](../editions/DONE.md)).

## Merge into main and texts/en update

The `el` branch was merged into `main`, and the `translations/for-main.tsv` fixes in `texts/en/` (`c3119649`, including three missing quotation marks in Carlyle's English in cantos II and VII) were checked against `grammar/en/`:

- `fix_quote_blocks.py -s en -d en -n` reported no changes to the Italian quote blocks.
- The three missing quotation marks in Carlyle's English were restored in `grammar/en/008-canto-02.md` (lines 78 and 108) and `grammar/en/013-canto-07.md` (line 66).
- Work continues on the `commentary` branch, branched from `main` (`8498fc85`).

## 2. grammar/en-oelsner

`make grammar CANTICLE=inferno SOURCE=en-oelsner`: the Italian of the Temple Classics Inferno (`texts/en-oelsner/`, edited by Oelsner) compared spread by spread (`source.oelsner_passages`) with Carlyle's English revised by Oelsner (keeping his square brackets; see [editions/en-carlyle-oelsner.md](../editions/en-carlyle-oelsner.md) and [editions/it-carlyle.md](../editions/it-carlyle.md)). All 34 cantos of the Inferno were generated (`gpt-6-astra`).

The review (2026-11-19):

- `fix_quote_blocks.py -s en-oelsner -d grammar/en-oelsner -n` reported no changes, and `grammar.py --notes` found no translation notes.
- Checked by script over all 34 cantos: every canto has its summary; the sections match `source.oelsner_passages` from line 1 to the last line of the canto with no gap or overlap; the English joined per section matches the source word for word; every double-quoted phrase in the bullets and summaries is found in the English. Bullets per line (1.23–1.60, mean 1.41) and the length of the summaries (354–431 words, mean 392) are even over the cantos.
- No bullet is given only to a subject supplied from the verb ending, an article before a possessive left out, or capitals, punctuation, or spelling. The bullets whose rendering differs from the translation only in an article (148) are kept. Of the three Italian phrases not matching verbatim within their range, two are an unelided or shortened form (*non par che* VI 45, *tante nuove travaglie e pene, quante* VII 19–20) and one takes up a word of the next range of the same block (*Quante … lucciole* XXVI 25–28). Oelsner's bracketed revisions are handled cleanly against the Italian.
- Read: cantos II 13–45, XVII 109–134, and XXXIII 1–39 (with summaries of I, IX, and XXXIII) in full, and 40 bullets drawn at random from all cantos.
- Corrected (3 files):
  - `029-canto-28.md` (lines 75, 79): balanced emphasis markers (`*`) inside two quoted English spans.
  - `033-canto-32.md` (line 93): normalized the literal gloss of *il nome tuo* to `‘the name thy’ → “thy name”`.
  - `034-canto-33.md` (line 15 and summary): recognized Old Italian dative *i* (‘to him’) in *perchè i son tal vicino* rather than treating “to him” as supplied, and replaced that summary example with *di sopra* → “above on earth”.

## 2. grammar/en-purgatorio

`make grammar CANTICLE=purgatorio SOURCE=en-purgatorio`: the Italian of the Temple Classics Purgatorio (`texts/en-purgatorio/`, edited by Oelsner) compared spread by spread (`source.oelsner_passages`) with Thomas Okey's English translation. All 33 cantos of the Purgatorio were generated (`gpt-6.2-astra`).

The review (2026-11-20):

- `fix_quote_blocks.py -s en-purgatorio -d grammar/en-purgatorio -n` reported no changes, and `grammar.py --notes` found no translation notes.
- Checked by script over all 33 cantos: every canto has its summary; the sections match `source.oelsner_passages` from line 1 to the last line of the canto with no gap or overlap; the English joined per section matches the source word for word; every double-quoted phrase in the bullets and summaries is found in the English with balanced emphasis markers (`*`, `_`). Bullets per line (1.24–1.53, mean 1.36) and the length of the summaries (246–324 words, mean 286) are even over the cantos.
- No bullet is given only to a subject supplied from the verb ending, an article before a possessive left out, or capitals, punctuation, or spelling. The bullets whose rendering differs from the translation only in an article (133) are kept. Of the four remaining Italian phrases not matching verbatim within their range, all take up words of the end of the preceding line carried over into the English of that range (*ma, se a voi piace cosa ch' io possa* V 60–61, *io scoppio* XVI 54, *ch' io venni presta ad ogni tua question* XXVIII 84, *ed esso mi rispose* XXIX 57).
- Read: cantos III 115–145, XVI 1–39, and XXX 1–39 (with summaries of III, XVI, and XXX) in full, and 40 bullets drawn at random from all cantos.
- Corrected (6 files):
  - `003-canto-02.md` (line 118): fixed Italian typo *apparsen ali* → *apparser ali*.
  - `004-canto-03.md` (line 601, summary): fixed doubled article in `becomes a “sharp a sting” in the exclamation “how sharp a sting”` → `becomes “how sharp a sting” in the exclamation`.
  - `006-canto-05.md` (line 154): removed soft hyphen (`U+00AD`) in *facciangli onore*.
  - `015-canto-14.md` (line 204): fixed Italian typo *ad a lor* → *a lor*.
  - `020-canto-19.md` (line 317): corrected *agli alti saliri* to the source reading *verso gli alti saliri* and dropped the claim of a preposition change.
  - `031-canto-30.md` (line 226): fixed Italian typo *ad ben far* → *a ben far*.

## Merge into main and texts/en-* update (71c2b827)

The `commentary` branch was merged into `main` (`b565e9da`), and the `translations/for-main.tsv` fixes in `texts/en-oelsner/` and `texts/en-purgatorio/` (`71c2b827`) were applied:

- `fix_quote_blocks.py -s en-oelsner -d grammar/en-oelsner` updated `grammar/en-oelsner/010-canto-09.md` (closing quotation mark on line 131); `en-purgatorio` had no Italian quote-block changes.
- Restored missing closing quotation marks in the English of `grammar/en-oelsner/008-canto-07.md` (line 66) and `grammar/en-purgatorio/` (`023-canto-22.md` line 154, `028-canto-27.md` line 142, `032-canto-31.md` line 12).
- Fixed the displaced turnover `[discerned!` in the English of `grammar/en-purgatorio/013-canto-12.md` (lines 61–63) and updated the bullet for *che lì si discerne*.
- `grammar/en-paradiso/` has not been generated yet, so the `texts/en-paradiso/` fixes will be picked up automatically.
- Work continues on the `commentary` branch, recreated from `main` (`b565e9da`).

## 2. grammar/en-paradiso

`make grammar CANTICLE=paradiso SOURCE=en-paradiso`: the Italian of the Temple Classics Paradiso (`texts/en-paradiso/`, edited by Oelsner) compared spread by spread (`source.oelsner_passages`) with Philip H. Wicksteed's English translation. All 33 cantos of the Paradiso were generated (`gpt-6.2-astra`).

The review (2026-11-21):

- `fix_quote_blocks.py -s en-paradiso -d grammar/en-paradiso -n` reported no changes, and `grammar.py --notes` found no translation notes.
- Checked by script over all 33 cantos: every canto has its summary; the sections match `source.oelsner_passages` from line 1 to the last line of the canto with no gap or overlap; the English joined per section matches the source word for word; every double-quoted phrase in the bullets and summaries is found in the English with balanced emphasis markers (`*`, `_`). Bullets per line (1.24–1.54, mean 1.40) and the length of the summaries (246–344 words, mean 292) are even over the cantos.
- No bullet is given only to a subject supplied from the verb ending, an article before a possessive left out, or capitals, punctuation, or spelling. The bullets whose rendering differs from the translation only in an article (123) are kept. Of the remaining Italian phrases not matching verbatim within their range, two give an unelided form (*se egli avesse sol da sè dimesso* VII 115–117, *che uscir dovea* XII 64–66), one joins a word hyphenated across a line break (*differentemente danzando* XXIV 16–17), and ten take up words of the end of the preceding line carried over into the English of that range (*e così stolto ritrovar puoi* V 68–69, *e le palle dell' oro* XVI 110–111, *e già era buon cittadino Giuda ed Infangato* XVI 122–123, *sapete quale è quello dubbio* XIX 32–33, *in quella sola* XXII 65–66, *Quel medesmo* XXIV 104–105, *per che* XXVII 5–6, *quella* and *pria venne* XXVII 11–12, *ch’* XXX 146–147).
- Read: cantos I 1–45, XVII 40–72, and XXXIII 1–39 and 136–145 (with summaries of I, XVII, and XXXIII) in full, and 40 bullets drawn at random from all cantos.
- Corrected (8 files):
  - `004-canto-03.md` (line 404): dropped the stray prefix `*a più su* — in the text,` before `*donna più su*`.
  - `005-canto-04.md` (line 306): removed soft hyphen (`U+00AD`) in *possendo ritornare*.
  - `008-canto-07.md` (lines 310–311): folded the no-op `- *l' umana creatura* → “the human creature”: literal.` bullet into the preceding bullet on *Di tutte queste cose s' avvantaggia l' umana creatura*.
  - `010-canto-09.md` (line 227): fixed *lo pesasse* to the source reading *il pesasse*.
  - `011-canto-10.md` (line 261): fixed corrupted Thai characters in *cinger la figlia di Latona vedem talvolta*.
  - `012-canto-11.md` (line 58): fixed split word *fer mossi* → *fermossi*.
  - `016-canto-15.md` (line 514): cleaned up self-correction phrasing in `- *Saria tenuta allor tal maraviglia* ‘would be held then such a marvel’ → “Then” … “would have been as great a marvel”`.
  - `034-canto-33.md` (lines 455–456): merged the empty-quote bullet `- *guardando* ‘in looking’ → “”` into the preceding bullet on *s' avvalorava in me, guardando*.
- Paradiso XXX 136 (2026-12-10): `texts/en-paradiso/` reads *giù agosta*, as printed, since `9e91311a` took it back from *già* (see [ocr/en-paradiso/DONE.md](../ocr/en-paradiso/DONE.md)); Wicksteed's “on earth” renders *giù*. `031-canto-30.md` had been written with *già*: its quote of line 136 was rebuilt with `fix_quote_blocks.py`, and the bullet that took “on earth” as supplied (line 537) was rewritten to render *giù*.

## 3. grammar/grc

`make grammar CANTICLE=inferno LANG=en SOURCE=grc`: Musurus's Greek (`texts/grc/`) explained against the Italian of Oelsner's edition with his English (`texts/en-oelsner/`, spread by spread by `source.oelsner_passages`), each Greek line followed by its English from `translations/en/grc/`. Canto 1 was tried first (`de236eb7`); then all 34 cantos of the Inferno were generated (`gpt-6.2-astra`, `465ca7d6`).

The review (2026-11-26):

- `fix_quote_blocks.py -s grc -d grammar/grc -n` reported no changes, and `grammar.py --notes` found no translation notes.
- Checked by script over all 34 cantos: every canto has its summary; the sections match `source.oelsner_passages` from line 1 to the last line of the canto with no gap or overlap; every range has its Italian quote, Oelsner's English, the Greek and its English as quoted from the sources, and a list of bullets with no nesting; the English joined per section matches the source word for word. No invisible or stray characters, and no unbalanced `*` or quotation marks. Bullets per line (1.07–1.21, mean 1.13) and the length of the summaries (308–422 words, mean 350) are even over the cantos. Bold (`**…**`, about 100 times) is used for contrastive emphasis (*designated **as***, *genitive **singular***) and is kept.
- Every italic quotation of two or more words was looked up in the lines of its range. The Italian ones not found there take up a neighbouring line or reorder a phrase, except one, corrected below. Of the Greek ones, about 70 take up a neighbouring line (Musurus's lines do not always match the Italian line for line), and the rest resolve crasis or elision (*καὶ ἐγώ* for *κἀγώ*) or give dictionary forms. The crasis resolutions were all checked.
- The main fault was in explanations of elision before a rough breathing: for *ἔνθ᾽*, *ἐνταῦθ᾽*, *ἄπιθ᾽*, and *εἴθ᾽* the model often claimed that *τ* had been aspirated to *θ*, though the *θ* belongs to the word, and in several places it called smoothly breathed words (*ὀλολυγμούς*, *ἔδει*, *ἤλθομεν*, *ἦν*, *ἐντεῦθεν*, *ἠχεῖ*) rough. Every claim of a rough breathing was then checked by script against the breathing of the word named.
- Read: cantos XVII 1–21 and XXXIV 85–139 (with the summary of XXXIV) in full, and 40 bullets drawn at random from all cantos.
- `texts/grc/` (and `ocr/grc/252.txt`) had *οὐμὸς* in XXX 143, where the page has *οὑμὸς*: a misread, corrected on `main` (see [Breathings of texts/grc](#breathings-of-textsgrc)); the bullet gives *οὑμός*.
- Corrected (24 files):
  - The Greek koronis (`᾽`) used as the apostrophe in 37 Italian elisions in the bullets of cantos XI, XVIII, XXI, and XXXI (*l᾽ occhio*) replaced by `’`.
  - *ἔνθα*, *ἐνταῦθα*, *ἄπιθι*, *εἴθε* claimed as aspirated on elision (26 bullets in 21 files): now simply elided. Three of these were garbled beyond the claim (`012-canto-09.md` line 126, `021-canto-18.md` line 88, `030-canto-27.md` line 392) and were rewritten.
  - `017-canto-14.md` (line 39): *ἀφίγμεθα* is perfect, not aorist; the garbled note on aspiration before *εἰς* was removed.
  - `036-canto-33.md` (line 559): *ἠχεῖ* is not rough-breathed.
  - `023-canto-20.md` (line 245): split word *ciasc heduno* → *ciascheduno*.
  - `015-canto-12.md` (line 342): *the supplied e ria e folle* → *Oelsner’s e ria e folle* (the Greek follows the reading *ira folle*).
  - `033-canto-30.md` (line 974): *οὐμός* → *οὑμός*, as printed.
  - `025-canto-22.md` (line 813): *ἡμῶν* with *σὺ μόνος* is partitive (‘you alone of us’), not comparative.

## Merge of PR #1 (en-grc) and grammar/grc update

PR #1 (`commentary/en-grc/`, the literal English of Musurus's Greek checked with `check-lines`, and its fixes reflected in `translations/en/grc/`) was merged into `main` (`807c3794`), after `grammar/grc/` had been merged (`b01e124e`). `commentary/en-grc/` and the verse of `translations/en/grc/` now have the same words line for line; `grammar/grc/` goes on quoting `translations/en/grc/`.

- `fix_quote_blocks.py -s grc -d grammar/grc` rewrote the English of 363 Greek lines in all 34 cantos (most of them words moved to another line, particles added, or words the Greek does not have dropped).
- No bullet refers to the English of the Greek; the bullets on the lines whose English changed most (a word moved across lines, as *τὴν σὴν βίβλον* I 83–84 or *ὄφει ἐχθρῷ* IX 76–77) explain the Greek itself and stand as written.
- The checks of the review were run again with no findings.
- After the verse of `translations/en/grc/` took the quote marks of the Greek (`198d3447`), `fix_quote_blocks.py` rewrote the English of 2,497 Greek lines in all 34 cantos (quote marks and apostrophes only); the checks were run again with no findings.

## Breathings of texts/grc

Before step 4, the breathings of `texts/grc/` were checked, as [PLAN.md](PLAN.md) set out after *οὐμὸς* was found in XXX 143; the list and the images are recorded in [ocr/grc/DONE.md](../ocr/grc/DONE.md) ("After the close: the breathing check").

- Listed: the words with both breathings (17 forms; all but two homographs used rightly), the reflexive *αὑτ-* kept apart as Musurus's usage, the crasis forms, and the words beginning with a vowel with no breathing.
- Seen in the images and decided: *οὑμὸς* (XXX 143), a misread, corrected; *Ἱερεμίου* (note to I. 45), printed smooth, marked as a misprint; *χἁπαλοὺς* (XXX 66), printed with the rough breathing, kept as printed (the bullet explains it so).
- On `main` (`23f607ee`): `ocr/grc/252.txt` and `289.txt`, `misprints.tsv`, `readcheck.tsv`, and `texts/grc/` reconverted (two lines changed).
- Here: `fix_quote_blocks.py -s grc -d grammar/grc` rewrote XXX 143 in `033-canto-30.md`, and its bullet now gives *οὑμός* as printed; the note is not in `grammar/`. `make check-quotes LANG=el SOURCE=grc`: 0 mismatches; no line of `commentary/el-grc/` depends on the breathing.

## Step 4 preparation: commentary/el-grc and the misprint fixes

`commentary/el-grc/` was checked against the `texts/grc/` misprint fixes of `main` (`524fe966`, 19 verse lines) and *οὑμὸς* (XXX 143), line by line with the Greek before and after.

- Three lines still rendered the misprint, and were corrected: IX 96 (*ἣ*, ‘but which’, for *ἢ*), XIV 132 (*τοίων* ‘such’ for *ποίων*), XIX 5 (*ὑμᾶς* ‘you’ for *ἡμᾶς*); the other lines already followed the corrected reading.
- XIV 132 and XIX 5 were wrong in the same way in `commentary/en-grc/` and `translations/en/grc/` (and `translations/ja/grc/` on `main`): now "from such streams" and "for you". `fix_quote_blocks.py` updated `grammar/grc/`, and the bullet on XIX 5 no longer contrasts the English (“not "for us"”).
- *Κογνάζε* (XXI 119), marked as a misprint for *Καγνάζε* in `524fe966`, is printed *Κογνάζ-* in both its places (XXII 106 *Κογνάζος*): Musurus's spelling, so the mark was reverted on `main`, and `grammar/grc/024-canto-21.md` quotes and explains *Κογνάζε*.
- `make check-quotes` with `LANG=el` and `LANG=en`, `SOURCE=grc`: 0 mismatches.

## Bold removed

The commentaries had used bold for emphasis in a few places (one or a few words: **not**, **singular**, **of**): 100 in `grc/` (31 files), one each in `en-oelsner/`, `en-purgatorio/`, and `en-paradiso/`, none in `en/`. The markers were removed, leaving the words as plain text (checked: the files differ from before only by `**`), and the prompts of `el-grc/` ask for no bold.

## 4. grammar/el-grc

`make grammar CANTICLE=inferno SOURCE=grc` (with the default `LANG=el`): Musurus's Greek (`texts/grc/`) explained in English, section by section (about 30 lines, cut by `sections()`), against the Modern Greek translation of `commentary/el-grc/`, for English readers who want to see how Ancient Greek differs from Modern Greek. All 34 cantos of the Inferno were generated (`gpt-6.2-astra`).

The trial on cantos 1 and 2 tuned `GRC_EL_PROMPT` and `GRC_EL_SUMMARY_PROMPT`: no bold; the capital at the head of every line does not mark a new sentence; a `Translation note:` only where the translation misreads the Greek, not on a nuance it could only render more closely. Their output was corrected by hand (canto 1: bold removed, *ἐκλέξῃ* in line 129 is an active subjunctive, not a middle; canto 2: two notes on nuances replaced by explanations in the text).

The review (2026-11-27):

- `fix_quote_blocks.py -d grammar/el-grc -s grc -t commentary/el-grc -n` reported no changes.
- Checked by script over all 34 cantos: every canto has its summary; the sections match `sections()` from line 1 to the last line of the canto with no gap or overlap, and every line and its translation are quoted as in the sources (`check_section()`). No bold, no invisible or stray characters, and no unbalanced `*`. The length (59–70 words per line, mean 66) and the summaries (364–457 words, mean 419) are even over the cantos.
- Breathings are mentioned only in the summaries and in one bullet (*μεθ’ ὁρμῆς* XXI 67, rightly rough); the elisions of *ἔνθα*, *ἐνταῦθα*, *εἴθε* are explained as plain elisions, without the false aspiration found in `grammar/grc/`.
- Every italic Greek phrase of two or more words was looked up in the Ancient and Modern lines of its section. Those not found resolve crasis or elision (*τὸ ἀνθρώπινον* for *τἀνθρώπινον*) or give dictionary forms; the crasis resolutions were all checked.
- Read: canto XVII 91–120 and XXXIV 121–139 (with the summary of XXXIV) in full, and 40 paragraphs drawn at random from all cantos. No error was found in the forms (tense, mood, voice, case), in the Modern equivalents, or in the vocabulary, beyond those corrected below.
- Corrected:
  - `06.md` (line 256): *ταὐτόν* is crasis for *τὸ αὐτό* (with the Attic *-ν*), not *τὸ αὐτόν*.
  - `29.md` (line 304): *οἰκτρὰ τρίβος* (a nominative with the grave accent kept) replaced by the phrase as printed, *τῆς οἰκτρᾶς τρίβου*.
  - `32.md` (line 30): *ἔκρικεν* is the second aorist of *κρίζω*, not an unaugmented pluperfect.

The 43 translation notes (`grammar.py --notes`) were weighed against the Greek and the Italian:

- 21 found real misreadings, and the lines of `commentary/el-grc/` were corrected (22 lines in 16 cantos): III 68 (*πέφτοντας*, whose subject would be the worms, → *καθώς έπεφτε*), IV 48 (*εκείνη* set off as apposition to *την πίστη*), IV 50 (*με άλλου* → *μέσω άλλου* for *δι᾽ ἄλλου*), V 8 (*πᾶσ᾽* is feminine: *τα πάντα* → *ολόκληρη*), VI 105 (*λιγότερα* → *μικρότερα*), IX 26 (*μέσα από* → *μέσα σε*), X 5 (*ασεβών* → *ασεβείς*, agreeing with *κύκλους*), XIII 106 (future *συροῦμεν*: *σέρνουμε* → *θα σύρουμε*), XIII 148 (*οἰκίσαντες*: *κατοίκησαν* → *ίδρυσαν*), XV 50 (*περιπλανήθηκα* → *χάθηκα*), XVI 103 (*κάτω από* → *από … προς τα κάτω*), XVI 135 (*ἄλλως*: *αλλού* → *αλλιώς*), XVII 92–93 (one negative: *όχι, όπως νόμιζα, / Δεν ήρθε* → *όχι όπως νόμιζα / Ήρθε*), XIX 4 (*αντί για* ‘instead of’ → *για*), XXIII 23 (*στα πόδια μας* → *στο κατόπι μας*), XXIII 146 (*Φαίνοντας* → *Δείχνοντας*), XXIX 70 (*με βήμα αργό* → *βήμα βήμα*), XXX 148 (*αγενές* ‘impolite’ → *ποταπό*), XXXII 30 (*θα ράγιζε* → *θα έτριζε*), XXXII 121 (*Τον Γιάννη Σολδανείρο* → nominative before the *πως* clause), XXXIV 90 (*έχοντας* → *να έχει*). `make check-quotes LANG=el SOURCE=grc`: 0 mismatches; `make fix-grammar-quotes SOURCE=grc` rewrote 16 files. The notes became explanations in the text, and the text that named the old wording was rewritten.
- 22 were on nuances, on renderings that follow Dante's sense (*φοβερά* II 90, *πιγούνι* IX 99, *κουβέρτες* XXIV 48), on idioms rendered by their sense (*εἴ τι* as *ό,τι* XIII 81 and XXXII 112, *εἴπερ τι* VIII 123, *Σ’ έπιασα* XXII 126), on Musurus's order kept in the translation (XV 31, XVIII 58–61), or on what is right in Modern Greek (the nominative subject of the *να* clause, XXIX 76–78): the translation was kept, and the notes were rewritten as explanations of the difference in the text, except I 116 (*τετληκότα* → *βασανισμένα*), already explained there, which was removed. `grammar.py --notes` now finds none.

## 5. grammar/la (Inferno)

The aim is much the same as with Musurus's Greek in step 3: to let learners of Italian and of Latin follow a medieval translation of the poem. So both sides get an English translation (`commentary/en-la-it/`, `commentary/en-la-la/`; see [commentary/DONE.md](../commentary/DONE.md)), and the Latin is explained against the Italian.

`make grammar CANTICLE=inferno SOURCE=la-la`: Serravalle's Latin (`texts/la/`) explained in English against the Italian of Bartolommeo da Colle's manuscript, block by block (about 12 lines, cut where a sentence of the Italian ends), each line with its literal English from `commentary/en-la-la/` and `commentary/en-la-it/`. Inferno 1 was the trial (`e1ea3576`); the rest of the three canticles followed with the prompt unchanged (`2bbbf6cf`), and zero-width spaces were removed from three cantos (`46be4a3f`).

The translation notes were weighed against the Latin and the Italian, and the English corrected in `commentary/` before the cantos were generated again:

- The first generation had 600 notes (66 in cantos 1–5, 534 in 6–34). Cantos 1–5 were corrected and generated again (`69582789`: 16 notes left), then cantos 6–34 (`7a9c5727`: 131 notes left).
- The notes left after the second generation were weighed in the same way: 126 found real misreadings, and the lines were corrected without generating again; 21 were rejected, where the English keeps the order of the lines (*Non ti noccia … la tua paura* VII 4–5, *quem sagiptat / Natura loci* XVI 16–17, *venire / Sentit* XIII 112–113, *Pericula* XXVI 113, XXIX 58–59), keeps the manuscript's own words (*la vostr’arte e quella* XI 103, *lapso* XXVIII 107), or would need a word supplied (*pinxit* XXIV 128, *de paleis* XXIII 66).
- The notes on corrected lines were removed, and the 21 rejected ones rewritten as explanations of the difference in the text; `grammar.py --notes` now finds none.
- Two bullets that criticized the English outside the notes were right, and the lines were corrected: XXV 143–144 (*mi scusi / La novità* is active, the English passive) and the Italian XXXIII 52 (*Perciò* ‘therefore’, not “For all that”).
- In all, 770 lines of `en-la-la/` and 64 of `en-la-it/` were corrected (see [commentary/DONE.md](../commentary/DONE.md)), and the English quoted in the bullets agrees with them.

The review (2026-12-06):

- `fix_quote_blocks.py -d la -s la-la -n` reported no changes.
- Checked by script over all 34 cantos: every canto has its summary; the sections run from line 1 to the last line of the canto with no gap or overlap, each with the Italian and the Latin quote blocks in that order. The length (1.4–1.6 bullets and about 120 words per line) and the summaries (294–439 words, mean 387) are even over the cantos.
- Soft hyphens, byte order marks, and zero-width spaces inside words removed from 7 cantos (VIII, XI, XII, XV, XXVIII, XXIX, XXXIII), besides the zero-width spaces removed after the earlier generations.
- Bold removed (50 words in 23 cantos, as in [Bold removed](#bold-removed)); the files differ from before only by `**`.
- The straight apostrophe inside italics (964, against about 6,500 `’`) replaced by `’`, as in `grammar/en/`.
- Every italic Latin or Italian phrase of two or more words was looked up in the lines of its section. Those not found give Classical constructions for comparison (*ita ut*, *plus quam*, compound perfects), dictionary forms (*accorgersi di*), other lines of the canto, or a reading the Latin implies (*accenti d’ira*, *si scocca*), named as such. Corrected:
  - `015` (line 530): *più non narro* → *più non ne narro*, as in the manuscript.
  - `023` (line 434): *si dispogla*, given as the Italian, is a reading the Latin implies; the manuscript has *mi dispogla*.
  - `038` (line 161): *mult’alte torri* → *molt’alte torri*.
  - Words split by a space: *Su um* (`016` line 107, `021` line 420), *ciasc heduno* (`015` line 937), *Ungu em* (`029` line 554), *artig are* (`029` line 1135).
- Read: canto III 13–24 and 130–136 (with the summary of III) in full, and 40 bullets drawn at random from cantos 2–34. No error was found in the forms (case, tense, mood, person), in the medieval spellings, or in the claims about Classical usage, beyond those corrected above.

## 5. grammar/la (Purgatorio and Paradiso)

The Purgatorio and the Paradiso were generated with the Inferno (`2bbbf6cf`) and reviewed in the same way.

The translation notes of the first generation were weighed against the Latin and the Italian, and the English corrected in `commentary/` before the two canticles were generated again:

- Purgatorio: 593 notes; 570 accepted, 20 rejected, 3 partly accepted. 625 lines of `en-la-la/` and 37 of `en-la-it/` were corrected (`b398cf9a`, `d2d1d3ef`, `3c85e65a`).
- Paradiso: 632 notes; 624 accepted, 5 rejected, 3 partly accepted. 743 lines of `en-la-la/` and 39 of `en-la-it/` were corrected (`be56b7dc`, `81c17536`, `b6611153`).
- With them, Inferno XXX 59 of `en-la-la/` (*Et nescio ego quare … in mundo malo*: “(And I do not know why) in the wretched world,”) and Paradiso XXXIII 143–145 of `en-la-it/` (*volgea* is active, with *Amor* as its subject, and *’l velle* has no possessive) were corrected (`959030fd`).
- Every line of `en-la-it/` was capitalized at its head, as in the Italian of `texts/la/` (`39c1d10d`; see [commentary/DONE.md](../commentary/DONE.md)).

The second generation, and the notes left in it:

- Purgatorio (`4ee4cdae`): 209 notes. 171 found real misreadings, and the lines were corrected (231 of `en-la-la/`, 23 of `en-la-it/`, `b583ae66`); 38 were rejected or partly accepted, where the English keeps the order of the lines or the manuscript's own words, or would need a word supplied or moved across a line (*monstravi* XXIII 118, with the person kept to the sense; *a colo* XIV 5, an unclear reading; *totum … moveret* XVI 68, where “It moved” already makes heaven the subject), and the notes were rewritten as explanations of the difference in the text. Two bullets outside the notes criticized the English; both explained a difference in the text, and nothing was changed.
- Paradiso (`e8276c5d`): 161 notes. 135 found real misreadings, and the lines were corrected; 26 were rejected or partly accepted (*è falsa e vera* VI 20, rendered word for word; *eam … ipsa* XXI 105, feminine for Peter Damian, kept to the sense) and rewritten as explanations. Six bullets outside the notes criticized the English rightly, and the lines were corrected: I 110 (*per diversas sortes* “by diverse lots”), III 105 (“And promised the way of her order.”, in both translations), V 116 (*concedit gratia* active), VII 2 (*Superillustrans claritate tua*), XI 27, XI 109–111, and XII 39 (“slow”, in both). In all, 159 lines of `en-la-la/` and 30 of `en-la-it/` were corrected (`fc77325f`); the criticisms were removed from the bullets.
- `grammar.py --notes` now finds none in either canticle, and the English quoted in the bullets agrees with the corrected lines.

The review (2026-12-07 to 2026-12-10, `b22c3af7`, `4992c9bb`):

- `fix_quote_blocks.py -d la -s la-la -n` reported no changes; `make check-quotes LANG=en SOURCE=la-la` and `SOURCE=la-it`: 0 mismatches.
- Checked by script over all 33 cantos of each canticle: every canto has its summary; the sections run from line 1 to the last line of the canto with no gap or overlap, each with the Italian and the Latin quote blocks in that order. The length is even over the cantos: 1.28–1.55 bullets per line (mean 1.43) and about 120 words per line in the Purgatorio, 1.25–1.48 (mean 1.36) and about 116 in the Paradiso; the summaries have 326–449 words (mean 383) and 312–446 (mean 378).
- Invisible and stray characters removed: two soft hyphens and a Devanagari letter inside *miglor* in the Purgatorio, a byte order mark and a soft hyphen in the Paradiso.
- Bold removed (48 and 45 words, as in [Bold removed](#bold-removed)); the straight apostrophe inside italics replaced by `’` (722 and 869).
- Every italic Latin or Italian phrase of two or more words was looked up in the lines of its section, as for the Inferno. Corrected:
  - Words split by a space: *Retraxi*, *Ovicule*, *Facerent*, *Debeat*, *Debeam*, *Suum*, *sprevit*, *mortalium*, *Equales*, *ciascheduno*, *Erat* in the Purgatorio; *appareret*, *Impinguatur*, *Suum* (twice) in the Paradiso.
  - The Italian as in the manuscript: Purgatorio XXI 80 (*cotanti secoli*, with *per* added by the Latin), XXIV 137 (*E giammai*), XXX 3 (*d’altra nebbia*); Paradiso IV 125 (*’l ver*), V 50 (*per ben ch’*), V 96 (*’l pianeta*), IX 73 (*’l tuo veder*), XXVIII 32 (*’l messo di Iuno*).
- Read: Purgatorio X 1–12 and Paradiso XVII 1–12 (with the summaries of those cantos) in full, and 40 bullets drawn at random from each canticle. No error was found in the forms, in the medieval spellings, or in the claims about Classical usage, beyond those corrected above.

## Quote references

On 2026-12-10 the quote blocks of all 302 commentaries of `en/` were written as references to their lines (`<!-- quote la-la 1-3 verse=en/la-la -->`, `<!-- quote en-oelsner 1-3 -->`), with `quote_refs.py collapse` of [`verse/scripts/`](../verse/scripts/), after checking that expanding every file gives it back exactly; the English prose quoted from `texts/` is written out as before. `make fix-grammar-quotes` was replaced by `make expand`; `scripts/grammar.py` expands a commentary when it reads it and collapses it when it writes it, and takes the English of the Greek for `en/grc/` from `verse/en/grc/` instead of `translations/en/grc/`.

## 6. grammar/ja (Japanese translation)

The English commentaries of `grammar/en/` were translated into Japanese by a script, into `grammar/ja/<source>/`, with the file names of `grammar/en/<source>/`.

- **Quotes**: the quote references stay one comment line each and are expanded by `make expand-ja`. Where the translation quoted has a Japanese counterpart in `verse/ja/`, the reference takes it: `la` quotes `verse=ja/la-it` and `verse=ja/la-la` for `en/la-it` and `en/la-la`, and `grc` quotes `verse=ja/grc` for `en/grc` (its `en-oelsner` quotes, with no translation, stay as they are). `el-grc` keeps `verse=el/grc`, since the Modern Greek is what it explains, and `en` and `en-*` have no translation in their references. The English prose after a reference to `en` or `en-*` (in `en`, `en-*`, and `grc`) is translated as a unit of its own by `translate_ja.py`, and in its place go a prose reference (`<!-- prose en-oelsner 1-3 -->` after `<!-- quote en-oelsner 1-3 -->`) and the Japanese. `make expand-ja` replaces the prose reference with the English, the paragraph after the same quote reference in `en/`, so that the Italian, the English, and the Japanese can be shown together (as in the HTML to come).
- **What is translated**: the titles of the headings, the bullets, the paragraphs, and the summaries; the glosses in single quotation marks (‘…’) become Japanese in 「…」.
- **What is kept as it is**: the quote references; the words of the source in italics (`*…*`); the English of the translations quoted in double quotation marks (“…”), since in `en`, `en-*`, and `grc` the English is itself what is compared.
- **The Japanese of the prose** (settled with the user): the brackets follow the English, with speech in 「」 and a quotation inside speech in 『』 (a third level in 『』 too), and the titles of books in 『』. Speech over several paragraphs is bracketed as each English edition does it: `en` opens the bracket again at every paragraph, `en-oelsner` does not. The italics of `en-oelsner` are plain words in the Inferno, and quotations, given brackets, in the Purgatorio and the Paradiso. The Japanese of `translations/ja/` is not copied into the prose, since its division and its style differ.
- **Translation notes**: none are left in `grammar/en/` (`Translation note:` has no match), so the translation has none to deal with.
- **Script** (`scripts/translate_ja.py`, `make ja`; see README.md): one call for each section (`##`), with the same `llm7shi` Client as `grammar.py`. What is kept is masked before the section is sent and put back after; the quoted lines, expanded, are given as context. An answer is checked (the count of bullets and paragraphs, the italic words, the phrases in double quotation marks) and sent back with its problems, up to `--tries` answers. The prompt holds a table of the grammatical terms in Japanese, so that they are rendered alike, and the Japanese proper names of the canto from the `PROPER_NAMES.tsv` of `translations/ja/` (`translations/scripts/proper_names.py`). The sections are appended as they are done, so an interrupted run resumes; `--save-usage` records the usage. The Makefile has a target for it (`make ja`).
- **Terms and ellipses**: the labels of a form follow the usual Japanese order of their terms, whatever the English order: gender, number, case for a noun or adjective (「女性単数主格」); voice, mood, tense, person, and number for a verb (「能動態直説法完了3人称単数」, not 「直説法完了能動態3人称単数」). An ellipsis is written 「……」, never a single 「…」. The prompt asks for both, and `scripts/fix_terms_ja.py` makes the files follow them (see README.md); it is run on each set in its review, since some cantos were translated before the prompt asked for them, and a model does not always follow it.
- **Order**: first a trial of one canto of `la`, `grc`, `el-grc`, and `en-oelsner`, to check the form and the Japanese; then `la` (100 cantos); then `grc` and `el-grc`; then `en`, `en-oelsner`, `en-purgatorio`, and `en-paradiso`. Each set is reviewed once all its cantos are done (the `la` Inferno was reviewed and committed first): the count of lines and headings against the English, the quote references (which differ only in `en/` becoming `ja/`), the words in italics line by line, the English in double quotation marks (found in the English commentary), the proper names and the terms, `make expand-ja`, and then `fix_terms_ja.py`.
- **Progress**: the trial (one canto each of `la`, `grc`, `el-grc`, and `en-oelsner`) is done. `la` Inferno is translated (`gpt-6.2-astra`) and reviewed: everything checked matched the English, and the normalization of `fix_terms_ja.py` changed 7,464 labels and 130 ellipses. The rest is translated with `gpt-6.3-astra`, the default of the Makefile since 2026-12-12, except the `en*` sets (below): the three trial cantos of `grc`, `el-grc`, and `en-oelsner` were translated again with it and reviewed (in the Greek, two participle labels had the tense after 「分詞」, and 「第二アオリスト」 was made 「第2アオリスト」, now in the terms of the prompt), and `la` Purgatorio was begun again with it. `la` Purgatorio is translated and reviewed: everything checked matched the English, `fix_terms_ja.py` changed nothing, and 「完了受動分詞」 was made 「受動態完了分詞」 in 5 places. `la` Paradiso is translated and reviewed in the same way: everything checked matched the English, `fix_terms_ja.py` changed nothing, and one 「リニエーリ」 in Purgatorio 14 was made 「リニエリ」, so `la` is complete. (For the `en*` sets and canto 11 of `el-grc`, see Models below.) `en` is translated and reviewed: its English prose is given as prose references with Japanese (2,031 paragraphs), everything checked matched the English, `fix_terms_ja.py` changed 6 labels and 10 ellipses, and one label was put in order by hand. `en-oelsner` is reviewed in the same way (1,821 paragraphs of prose, including the trial canto): `fix_terms_ja.py` changed 4 labels and 4 ellipses. `en-purgatorio` likewise (1,880 paragraphs): `fix_terms_ja.py` changed 11 labels and 10 ellipses, and 「単純過去受動態」 was made 「受動態単純過去」 in 2 places by hand. `en-paradiso` likewise (1,762 paragraphs): `fix_terms_ja.py` changed 17 labels and 10 ellipses, and 2 labels were put in order by hand. `grc` is translated a canto at a time (`make ja CANTICLE=inferno LANG=en SOURCE=grc CANTO=<n>`; canto 1, the trial, again with prose references and Japanese prose like the rest) and reviewed as below (1,975 paragraphs of prose): everything checked matched the English; the space before 「 was removed from glosses in 120 lines; the square brackets of 8 prose paragraphs were made ASCII or brought to the count of the English; `fix_terms_ja.py` changed 2 labels; 「分詞」 before the tense (「能動態分詞現在」) was made 「能動態現在分詞」 in 185 places, an order `fix_terms_ja.py` does not catch; the tense after 「不定詞」 (「能動態不定詞現在」, 110 places) was left, as in `la`. `el-grc` is translated (`make ja CANTICLE=inferno SOURCE=grc`; sections 3–5 of canto 11 with `gemini-4-carbon`, see Models below) and reviewed in the same way (no prose references): everything checked matched the English; the space before 「 was removed from glosses in 50 lines; `fix_terms_ja.py` changed nothing; 「分詞」 before the tense was put after it in 24 places; in the three sections of canto 11, the italics written without a space against the Japanese were given one as in the rest (444 places), 「後置詞」 for postpositive was made 「後置の」 in 2 places, and 「車座全体」 for the Wagon was made 「北斗の車の全体」 as in `grc`. The italics of the four `en*` sets were likewise often written without a space against the Japanese (`en` 955 places, `en-oelsner` 857, `en-purgatorio` 334, `en-paradiso` 326) and were given one, as in `la`, `grc`, and `el-grc`; only spaces changed. So the Japanese of all sets is done.
- **Models**: The commit messages of `c67274d5` (`en`), `c74ead9d` (`en-oelsner`), `77807867` (`en-purgatorio`), and `4672d578` (`en-paradiso`) say "Translate … with gpt-6.3-astra", but these sets were not translated by `make ja`. Only the trial canto 1 of `en-oelsner` (`a3bcd6bb`) was translated with `gpt-6.3-astra`; the rest of the four sets (`en` 1–34, `en-oelsner` 2–34, `en-purgatorio`, `en-paradiso`) and their prose paragraphs, with the 60 of `grc` canto 1, were translated in Antigravity CLI by subagents on Gemini 4 Hydrogen orchestrated by Gemini 4 Neon, taking that trial canto as their model and following the prompt, the terms, the names, and the checks of `translate_ja.py`. The commits had been pushed, so their messages were left as they are. In `ja/el-grc/inferno/11.md`, section 3/5 was refused by the OpenAI API (`openai.APIError: Invalid prompt: your prompt was flagged as potentially violating our usage policy`), presumably for the cruelty of the punishments of Hell. Sections 3–5 of that canto were therefore translated with `gemini-4-carbon`; every other section of `el-grc` is `gpt-6.3-astra`, the default. In the review, those three sections alone wrote the italics without a space against the Japanese, and were brought into line with the rest.
- **Review of `grc`**: after all its cantos are done, not while a canto is being written (a half-written canto shows false problems). Against `grammar/en/grc/` (the file of the same name): the same count of headings and bullets; the same quote references in the same order, differing only in `verse=en/grc` becoming `verse=ja/grc`, and every `<!-- quote en-oelsner X -->` followed by `<!-- prose en-oelsner X -->`, a blank line, and one line of Japanese; the same Greek words in italics (a regex diff gave a false hit on `*συνίστημί*`, so a hit is checked by grep); every prose paragraph in Japanese; glosses written `*Greek*「訳」`, with no space before 「 (canto 2 had 11 spaces in its Summary, removed); `make expand-ja SOURCE=grc LANG=en`, with every file expanded and no `<!-- prose` left in `build/ja/grc/`; and then `fix_terms_ja.py` (it already reports one label in canto 3). Kanji numerals (一つ, 二つ) beside 「3人称」 are found in canto 1 as well and are not a problem.
- **Size**: `grammar/en/` has 302 files, about 19.5 MB, of which `la` is 8.4 MB.
- **Documents**: README.md has sections on `translate_ja.py` and `fix_terms_ja.py`.
