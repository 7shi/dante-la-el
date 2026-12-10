# Done: Japanese translations in `translations/ja/`

The record of completed work ([PLAN.md](PLAN.md)).

The line-by-line translations and their scripts named below under `commentary/` (`commentary/el-grc/`, `commentary/en-la-la/`, `commentary/scripts/`, and the like) have been in [`verse/`](../verse/) since 2026-12-10 (`verse/el/grc/`, `verse/en/la-la/`, `verse/scripts/`); the records keep the old paths.

## Setup (`GUIDE.md`, `pages.py`, `joins.tsv`, `PROPER_NAMES`)

- [`GUIDE.md`](GUIDE.md): reusable post-OCR translation guide (principles, 8-step workflow, batch review checklist, issue dispositions, and two-stage classical-language workflow; cf. [`ocr/GUIDE.md`](../ocr/GUIDE.md)).

- [`scripts/pages.py`](scripts/pages.py): `prepare` (joins paragraphs across page markers and reports doubtful places), `check` (compares headings, page markers, footnote IDs, and paragraph structure, leaving verse out), and `finish` (inserts `<!-- first paragraph joined to p. ... -->` comments after page markers).
  - `is_verse` treats a one-line verse block ending in its line number as verse (`LONE_VERSE`, p. 243 of Canto XX in `en`), and treats a block with `\` line breaks whose lines exceed 100 chars as prose (p. 368 of Canto XXX in `en`).
  - Explicit `joins.tsv` decisions (`yes`/`no`) override the auto-join heuristic, and `file` entries are matched as `{dir}/{file}`.
- [`joins.tsv`](joins.tsv): decided (`yes`) for all five doubtful places in `en` (pp. 40, 45, 54, 153, 268), along with two pages where a speech runs on after a full stop with an unclosed quote (pp. 376, 402), and two `no` entries (`en-purgatorio/040-index-to-plates-tables-etc.md` p. 443 (455) and `en-paradiso/039-index-to-maps-diagrams-and-tables.md` p. 420 (430) before colophons on new pages; the earlier `no` entry for `en-purgatorio/006-canto-05.md` p. 58 (070) was retired after the truncated reference `121-12` was fixed on `main`).
- [`ja/en/PROPER_NAMES.md`](ja/en/PROPER_NAMES.md), [`ja/en/PROPER_NAMES.tsv`](ja/en/PROPER_NAMES.tsv), [`ja/en-oelsner/PROPER_NAMES.tsv`](ja/en-oelsner/PROPER_NAMES.tsv), [`ja/en-purgatorio/PROPER_NAMES.tsv`](ja/en-purgatorio/PROPER_NAMES.tsv), [`ja/en-paradiso/PROPER_NAMES.tsv`](ja/en-paradiso/PROPER_NAMES.tsv), and [`scripts/proper_names.py`](scripts/proper_names.py): shared proper-name tables (aligned 1-to-1 with `texts/{en,en-oelsner,en-purgatorio,en-paradiso}/PROPER_NAMES.tsv`) and canto-filtering script for the English volumes.

## `ja/en/` — Carlyle's *Inferno* (`001`–`041`, 2026-11-18 – 2026-11-19)

- **Trial** (`002-preface-first-edition.md`, `007-canto-01.md`, `008-canto-02.md`):
  - Three files of `en`, all returned with the structure unchanged and the TSVs of misprints empty. The review found a few recurring delegate errors: a word or clause left out ("See" of a reference, "our own", "all", "good"), something added (古形 in a gloss, あなたが直面し), a sense shifted ("deserted" as 荒れ果てた, "though it was late" as 遅すぎた, "So Milton" as "therefore"), and a closing quotation mark misplaced.
  - `002-preface-first-edition.md`: seven joins, one paragraph over pp. viii–x. One mistranslation ("saying, Peace, peace; when there is no peace?") and one shifted sentence ("All anger and indignation…") corrected.
  - `007-canto-01.md`: done in two passes (Argument + 24 footnotes first, then prose); one split paragraph on p. 5 joined; verse quotation line break recorded in `for-main.tsv`.
  - `008-canto-02.md`: done in one pass (Argument, prose, 9 glosses, 21 footnotes). Speech registers normalized (plain form for speeches, polite form [敬語] with 師よ for Dante’s speeches to Virgil across all cantos). Two misprints found in review (`ja/en/misprints.tsv`).
- **Prefaces and essays** (`003`–`006`): structure unchanged except for three references of `004` set apart from the verse they belong to (removed in review). Fixed katakana/translated Italian and Latin titles (*Ottimo Comento*, *Libri titulus est*) and translated references (`Inf. x. 85`). Unified edition names across essays (ニドベアティーナ版, コミーノ版, ジュンタ版).
- **Cantos III–XXXIV** (`009`–`040`): translated in one pass per canto with GPT-6 Luna (Codex) as delegate, reviewed paragraph by paragraph against `texts/en/`, and checked `same structure` with `pages.py check`.
- **Title page and index** (`001-title-page.md`, `041-index-of-proper-names.md`): translated (`041` keeping English headwords with Japanese forms from `PROPER_NAMES.tsv`).
- **`for-main.tsv` & misprints**: all `en` misprints and transcription fixes resolved on `main` and reflected in `ja/en/`.

## `ja/en-oelsner/` — Temple Classics *Inferno* (`001`–`041`, 2026-11-19 – 2026-11-20)

- **`001-title-page.md` and `041-index-to-maps-plates-and-tables.md`**: translated directly (`041` aligned with in-volume map/diagram/table captions, 14 blocks 1-to-1).
- **Cantos I–XXXIV and end matter** (`002`–`040`): prepared with `pages.py prepare` in `tmp/translate/en-oelsner/in/` and delegated to GPT-6 Luna (Codex) via cold-start task files `task-002.md`–`task-040.md` (speech in plain form [常体] for all speakers).
- **Batch review and landing** (`002`–`010`, `011`–`020`, `021`–`030`, `031`–`040`):
  - Checked all `{stem}.md`, `{stem}.tsv`, and `{stem}.txt` outputs against `texts/en-oelsner/` and `translations/ja/en/`.
  - Normalized canto headings (`# 第一歌`–`# 第三十四歌`), pronouns and titles (`あなた` / `あなたがた`, `師` / `師よ` / `我が師よ`, `導き手`), plain form in dialogue, quotation marks across multi-paragraph speeches, nested quotes (`『...』`), and `## 注` reference citations.
  - Restored and aligned all marginal labels (`<!-- label: ... -->`) on English paragraphs.
  - Preserved trailing `\` line breaks in map captions, genealogical tables (House of Este, Malatesta, Della Scala), and the classification table in `036-note-on-dantes-hell.md`.
  - Recorded 5 misprints in [`ja/en-oelsner/misprints.tsv`](ja/en-oelsner/misprints.tsv) (2 unclosed/extra quotation marks in `008-canto-07.md` and `010-canto-09.md`, 2 map-image spellings `S. Beneddeto` and `Verruchio` in `017-canto-16.md`, and `Farfarella` for `Farfarello` in the Argument of `023-canto-22.md`); all 3 editable-text items resolved on `main` (`71c2b827`).
  - Verified all files with `pages.py finish` and `pages.py check` (`same structure` on all prose-only files; expected `+V` only on files containing `\`-broken map/table blocks).

## `ja/en-purgatorio/` — Temple Classics *Purgatorio* (`001`–`040`, 2026-11-19 – 2026-11-20)

- **`001-title-page.md` and `040-index-to-plates-tables-etc.md`**: translated directly (`040` aligned with in-volume diagram/table captions, 14 blocks 1-to-1; added `p. 443 (455)` `no` entry to `joins.tsv`).
- **Cantos I–XXXIII and end matter** (`002`–`039`): prepared with `pages.py prepare` in `tmp/translate/en-purgatorio/in/` and delegated to GPT-6 Luna (Codex) via cold-start task files `task-002.md`–`task-039.md` (speech in plain form [常体] for all speakers).
- **Batch review and landing** (`002`–`010`, `011`–`020`, `021`–`030`, `031`–`039`):
  - Checked all `{stem}.md`, `{stem}.tsv`, and `{stem}.txt` outputs block-by-block against `texts/en-purgatorio/` and `translations/ja/en/PROPER_NAMES.{md,tsv}`.
  - Normalized canto headings (`# 第一歌`–`# 第三十三歌`), pronouns and titles (`あなた` / `あなたがた`, `師` / `師よ` / `我が師よ`, `導き手`, `案内人`, `先導者`), plain form in dialogue and prayers, quotation marks across multi-paragraph speeches, nested quotes (`『...』`), initial signatures (`H. O.`, `P. H. W.`, `I. G.`, `T. O.`), and `## 注` reference citations (`*v.*`, `*vv.*`, `p.`, `pp.`, `cf.` → `と比較せよ`, `See X` → `X を参照`).
  - Restored and aligned all marginal labels (`<!-- label: ... -->`) on English paragraphs, removed editorial square brackets (`[...]` / `［...］`), and preserved trailing `\` line breaks in maps, diagrams, and genealogical tables.
  - Recorded 10 verified misprints/author errors in [`ja/en-purgatorio/misprints.tsv`](ja/en-purgatorio/misprints.tsv) (checked against `ocr/en-purgatorio/*.png`); all 7 editable-text items (5 misprints + 2 transcription fixes in `013` and `036`) resolved on `main` (`71c2b827`), retiring the temporary `joins.tsv` entry for `006-canto-05.md`.
  - Verified all 39 files with `pages.py finish` and `pages.py check` (`same structure` on all prose-only files; expected `+V` [and `-P/+V` on `008` p. 86] only on files containing `\`-broken map/diagram/table blocks).

## `ja/en-paradiso/` — Temple Classics *Paradiso* (`001`–`039`, 2026-11-19 – 2026-11-20)

- **`001-title-page.md` and `039-index-to-maps-diagrams-and-tables.md`**: translated directly (`039` aligned with in-volume map/diagram/table captions, 18 blocks 1-to-1; added `p. 420 (430)` `no` entry to `joins.tsv`).
- **Cantos I–XXXIII and end matter** (`002`–`038`): prepared with `pages.py prepare` in `tmp/translate/en-paradiso/in/` and delegated to GPT-6 Luna (Codex) via cold-start task files `task-002.md`–`task-038.md` (speech in plain form [常体] for all speakers).
- **Batch review and landing** (`002`–`010`, `011`–`020`, `021`–`030`, `031`–`038`):
  - Checked all `{stem}.md`, `{stem}.tsv`, and `{stem}.txt` outputs block-by-block against `texts/en-paradiso/`.
  - Normalized canto headings (`# 第一歌`–`# 第三十三歌`), pronouns (`あなた` / `あなたがた` / `あなたたち`), plain form in dialogue and prayers, quotation marks across multi-paragraph speeches, nested quotes (`『...』`), initial signatures (`I. G.`, `P. H. W.`, `H. O.`), and `## 注` reference citations (removing `『...』` around Latin/abbreviated titles and fixing Italian/Latin leakage into English translations).
  - Restored, aligned, and unified all marginal labels (`<!-- label: ... -->`), including consistent sphere labels (`移ろいやすい者`, `名誉を求める者`, `愛欲の霊`, `思慮深い者`, `勇敢な者たち`, `正義の者たち`, `観想する者`, `救われた者たち`, `天使たち`, `勝利の教会`), and preserved trailing `\` line breaks in maps, diagrams, genealogical tables, and classification tables.
  - Recorded 6 verified misprints in [`ja/en-paradiso/misprints.tsv`](ja/en-paradiso/misprints.tsv) (checked against `ocr/en-paradiso/*.png`); all 9 editable-text items (6 misprints + 3 transcription fixes in `009`, `017`, `020`) resolved on `main` (`71c2b827`), with `ix. 1` synced in `ja/en-paradiso/020-canto-19.md`.
  - Verified all 38 files with `pages.py finish` and `pages.py check` (`same structure` on all prose-only files; expected `+V` only on files containing `\`-broken map/diagram/table blocks).

## Proper-Name Audit and Tables (English volumes, 2026-11-19)

- **Poem-body proper-name tables**:
  - Generated 1-to-1 aligned alphabetical tables for Temple Classics *Inferno* (449 entries), *Purgatorio* (363 entries), and *Paradiso* (379 entries), covering poem-body occurrences (`canto:line`) only:
    - [`texts/en-oelsner/PROPER_NAMES.tsv`](../texts/en-oelsner/PROPER_NAMES.tsv) ⇔ [`ja/en-oelsner/PROPER_NAMES.tsv`](ja/en-oelsner/PROPER_NAMES.tsv)
    - [`texts/en-purgatorio/PROPER_NAMES.tsv`](../texts/en-purgatorio/PROPER_NAMES.tsv) ⇔ [`ja/en-purgatorio/PROPER_NAMES.tsv`](ja/en-purgatorio/PROPER_NAMES.tsv)
    - [`texts/en-paradiso/PROPER_NAMES.tsv`](../texts/en-paradiso/PROPER_NAMES.tsv) ⇔ [`ja/en-paradiso/PROPER_NAMES.tsv`](ja/en-paradiso/PROPER_NAMES.tsv)
- **Cross-volume transliteration unification**:
  - Audited all sections (poem body, marginal labels, Arguments, Notes, maps, genealogical tables, and appendices) across `ja/en/`, `ja/en-oelsner/`, `ja/en-purgatorio/`, and `ja/en-paradiso/`.
  - Applied agreed unifications across 74 translation files and [`ja/en/PROPER_NAMES.tsv`](ja/en/PROPER_NAMES.tsv) (e.g., `ルーニ`, `ユノ`, `テヴェレ川`, `レテ`, `エウノエ`, `パッセロ岬`, `ペロロ岬`, `ソルデッロ`, `スカーラ`, `ウルビザーリア`, `シニガーリャ`, `プラトマーニョ`, `エリゼーオ`, `ウゴリーノ`, `マグラ川`, `アプリア`, `Valdi...` without middle dots; origin-country rule for `ベルナール`/`ベルナルド`, `シャルル・マルテル`, `アンリ`, `ジャンヌ`, `レーモン・ベランジェ`; Latin/Greek forms `ウェヌス`, `アエネイス`, `カティリナ`, `デイアネイラ`, `キンキナトゥス`, `イシドールス`, `ディオニュシウス`, `ペトルス・ロンバルドゥス`, `ベネディクトゥス十一世`).
  - Updated [`ja/en/PROPER_NAMES.md`](ja/en/PROPER_NAMES.md) with all settled conventions (committed as `de2c9aea`, then moved `ja/PROPER_NAMES.{md,tsv}` into `ja/en/` to mirror the per-volume layout).

## `{en,ja}/grc/` — Musurus's Greek *Inferno* (`001`–`038`, 2026-11-20)

- **Arabic numerals unification** (`9acc78ae`): unified all four English volumes (`ja/en*`) to Arabic numerals, keeping kanji numerals only in fixed compounds and idioms.
- **`pages.py --keep-verse`** (`758566c7`): extended `translations/scripts/pages.py` to verify verse-block structure 1:1 alongside prose blocks.
- **Front/back matter (`001`–`003`, `038`) and Cantos I–XXXIV (`004`–`037`)**:
  - Completed all 38 files in two stages: Stage 1 English reference translations (`translations/en/grc/001`–`038`) → Stage 2 direct Japanese translations from Greek (`translations/ja/grc/001`–`038`, cross-checked against EN).
  - Preserved exact 1:1 line structure, `<!-- p. ... -->` page comments, trailing `\`, and 5-line numbers (`pages.py check --keep-verse` → `same structure` on `002-prologos.md` and all 34 cantos `004`–`037`; added 4 `no` entries to [`joins.tsv`](joins.tsv) for `grc/003-table-of-contents.md`).
  - Conformed proper names to `texts/en-oelsner/PROPER_NAMES.tsv` (EN) and `translations/ja/en-oelsner/PROPER_NAMES.tsv` (JA), while faithfully translating Musurus's Greek where it diverges from Dante's Italian.
  - Verified plain style (`常体`), Arabic numerals, balanced `「`/`」` quotes, and zero em-dashes across all 38 Japanese files.
  - Recorded 51 confirmed print/author misprints in [`ja/grc/misprints.tsv`](ja/grc/misprints.tsv) and 39 source/OCR/misprint items in [`for-main.tsv`](for-main.tsv); all 39 items resolved on `main` (35 misprints marked, 2 OCR misreads fixed in `087.txt` and `241.txt`, 1 erroneous misprint mark reverted in `304.txt`, and 1 item in `158.txt` confirmed already handled by Corrigenda #2; `texts/grc/` reconverted).
  - **`commentary/en-grc/` fixes reflected** (2026-11-24): the English verse was converted into `commentary/en-grc/` (one line per Greek line, with Musurus's quote marks), checked there with `check-lines`, and the 363 fixed lines in 34 cantos written back into `en/grc/`, keeping the English quote marks, line numbers, and layout. Afterwards (2026-11-26) the verse of `en/grc/` took the quote marks of `commentary/en-grc/`, those of the Greek (2,497 lines; the words unchanged, and `„` spaced as in the Greek), so that the two are the same line for line; apostrophes are the straight `'` in both (113 changed from `’`), `’` being kept for closing a `‘`; and in `038-notes.md` the quote marks follow the Greek notes (`« »` in I 60, a `“` reopening each verse quoted from 2 Kings in XXVI 34, and no quote marks where the Greek has none: the lemmas IX 130, IX 133, XX 102, the phrases VII 1 and VII 30, and *the Cardinal* X 120). The only quote marks the Greek does not have are the English `“ ”` around the meaning of a word added in the translation, mostly in parentheses after the word (*Malebolge* (“evil pits”); also “pig” VI 52, “seven times” and “many times” VIII 97, “already” and “now” XXIII 7). In `ja/grc/`, the 112 fixes that change more than particles or the line split were checked against the Japanese, and 10 lines that had kept words the English had added (e.g. `そこで` I 8, `節くれだった` XIII 88, `呼び戻す` XIX 51, `すでに` XXVI 51, XXXII 103) were corrected; `5エル` (XXXI 114, after Dante's *alle*) became `5キュビト` for Musurus's πήχεις.
  - **Two lines after the misprint fixes** (2026-11-26): XIX 5 and XIV 132 still rendered the misprinted `ἡμᾶς` and `ποίων` (fixed to `ὑμᾶς` and `τοίων` in `524fe966`); now "for you" / "from such streams" in `en/grc/` (and in `commentary/en-grc/`) and 「あなたたちのために」/「そのような流れから湧き出ると」 in `ja/grc/`. Found while checking `commentary/el-grc/` against the same fixes.
  - **`Κογνάζε` mark reverted** (2026-11-26): XXI 119 is printed `Κογνάζε` as XXII 106 is `Κογνάζος`, Musurus's spelling of Cagnazzo; the misprint mark of `524fe966` was reverted on `main` (`ocr/grc/DONE.md`) and the row in [`ja/grc/misprints.tsv`](ja/grc/misprints.tsv) annotated. The English and Japanese render the name as Cagnazzo either way.
  - **`verse/ja/grc/` taken out** (2026-12-10): the verse of `ja/grc/` was taken out line by line into `verse/ja/grc/`, as that of `en/grc/` is in `verse/en/grc/`; a fix of the verse is made there first and copied here (`make check-sync` in `verse/`).

## Verse references

On 2026-12-10 the verse of the cantos of `en/grc/`, `ja/grc/` (34 each), and the trial `008` of `en/la/` and `ja/la/` was replaced by references `<!-- verse N-M -->` to the lines of `verse/` ([`scripts/verse_refs.py`](scripts/verse_refs.py)). `grc` expands back to the files as they were; the verse of the trial `008`, older than `verse/en/la-la/` (8 lines differ) and `verse/ja/la-la/` (translated anew), is now that of `verse/`. A fix of the verse is made in `verse/` only (see PLAN.md, Verse references).

## `la` in English (`en/la/`)

- **Prose** (2026-12-10): the prose of the 108 files besides the trial, without the verse, in 362 parts (`scripts/la_prose.py split`), translated by agy (English, then Japanese from the source). All 362 English parts pass `la_prose.py check` with no paragraph listed; set against the source, no paragraph of 300 characters or more is below 0.88 of it (median 1.07), and the lowest, read beside the Latin, are whole.
- **Assembled** with `la_prose.py assemble` (the parts joined, the comments of `pages.py finish` added, the verse kept as references): all 110 files of `en/la/`, expanded with `verse_refs.py`, pass `pages.py check --skip-italian-tercets`. Headings (`# Preambles` in `007` and `042`, `# Preliminary Notices` in `003`, `# Purgatorio`, `# Here Begins the Paradiso`), the proper names, and the 674 gloss lines (`var.` for `al.`; one left in `050`, fixed) were checked across the files.
- **Misprints and doubts** (2026-12-10): the 1,024 rows of the delegate decided (see PLAN.md, `la` delegation result); facts as printed and recorded in [`ja/la/misprints.tsv`](ja/la/misprints.tsv), corrupt Latin by its sense, and the delegate's notes (`[text: …]` and the like) removed. Later: a signature mark `VI` left in `004` and the note `[for Ismene]` in `033` removed.

## `la` in Japanese (`ja/la/`)

- **Assembled** (2026-12-10) from the 362 Japanese parts of agy with `la_prose.py assemble`, beside the trial `006` and `008`. The parts were translated from the source before the misprint decisions and the `ocr/la` fixes, so these were carried over from `en/la/`: the signature marks dropped and the paragraphs joined where the source changed (`003`, `004`, `007`, `040`, `052`, `109`); the gloss lines read again (`032`, `035`, `040`, `056`); the facts as printed where the Japanese had corrected them (`003`, `021`, `036`, `041`, `042`, `061`, `064`, `079`, `083`, and others); about 75 notes of the delegate on the printed form (`〔原文：…〕`, `［本文：…］`, `〔正しくは…〕`) removed. One more author error recorded in `ja/la/misprints.tsv` (`033`, Isiphile for Ismene).
- **Checked**: all 110 files, expanded with `verse_refs.py`, pass `pages.py check --skip-italian-tercets`; no polite forms, dashes, or `お前`. Headings as in PLAN.md (`# 序論` for *Preambula* in `007` and `042`, `# 予備的解説` for *Notizie Preliminari*, `# 煉獄篇`, `# 天国篇ここに始まる`); about 150 variant spellings of proper names unified with the `PROPER_NAMES.tsv` of the Temple volumes (フェラーラ, フェデリーコ, グエルフ, ギベリン, and others).

## Names and lemmas in `en/la/` and `ja/la/` (2026-12-10)

- **Bracketed name forms**: a real name with its printed spelling in brackets (`Cesena [Sesena]`, `トレピルゴレ（トリペルゴレ）`) is now the real name alone, in about 65 places of `en/la/` (31 files) and about 40 of `ja/la/` (19 files). A name kept in its printed form with the real one in brackets was taken by its sense where the spelling is corrupt (Lamech → Mecca, Bosgius → Buoso, Aschirum → Scyros, the Sibyl Aurifrixia → the Erythræan Sibyl, Promaro → Primaro, and others), and as printed where the author names the wrong man: Curtius for Guccio dei Tarlati in `048`, recorded in `ja/la/misprints.tsv` (scan 0545). Brackets that gloss a meaning (`Gaudenti [Jovial Friars]`, `Romania [Greece]`), give a word the commentary discusses (`Troyus [Tros]`, `Cahors [Caorsa]`), or give the source word in italics stay.
- **Lemmas quoting the poem**: the 605 Latin lemmas set beside the nearest lines of `verse/la-la/` (Serravalle's lemma often differs from his verse, e.g. *cordi nobili* / *cordi gentili*). Where the Latin noun is the same, the noun of the lemma's translation follows that of the verse in 26 English and 36 Japanese lemmas (*smaltum* 七宝 → エナメル, *croste* 殻 → 外皮, *frondes* boughs → leaves, and others), wherever the lemma recurs in the file. Kept: wording other than nouns, nouns the commentary discusses (*sodalitie* in `099`, *concubina* in `051`, *voluminum* in `098`), and nouns where the verse is looser (*dux* leader, *subsistentia*, *mastinus*).
- **The author's errors back to the print** (`ocr/la/DONE.md`): 29 marks of `ocr/la` taken back, and `en/la/`, `ja/la/` follow the print where the form is quoted or a fact (*Racto*, *ingionecchiato*, *offendi*; Clement V, 1417, John VIII, 131, a new heaven, *indicare*), the facts added to `ja/la/misprints.tsv`; `verse/{en,ja}/la-la/` Purgatorio XXIX 30 has the subject of *Sensisset*, she.

