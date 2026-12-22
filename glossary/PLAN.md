# Plan: Lexical and entity glossary for `dante-corpus` (`glossary/`)

Compile objective lexical senses, Old Italian usage notes, foreign-phrase
glosses, and multilingual entity entries for Dante's *Divine Comedy* from the
printed public-domain editions and verified tables of this repository, then
export them as self-contained static TSV tables for feedback into
`../dante-corpus/resources/glossary/`.

This directory (`glossary/`) is a permanent component of `dante-la-el`: its
scripts, edition-variant reconciliation tables, intermediate evidence records,
and README stay committed here so every entry fed back into `dante-corpus` has
reproducible philological provenance.

---

## Dependency rule (no circular references)

- `dante-la-el` already depends on `../dante-corpus` (`pyproject.toml` editable
  path dependency). **`dante-corpus` must never depend on `dante-la-el`.**
- All extraction, cross-edition alignment, LLM drafting, and verification against
  the printed translations and notes happen **here** in `dante-la-el/glossary/`.
- The handoff to `dante-corpus` is strictly a one-way static artifact export
  (`glossary/build/{entities,lexicon,foreign}.tsv` →
  `../dante-corpus/resources/glossary/`), dedicated to the public domain under
  [CC0 1.0](../LICENSE).

---

## Prerequisites & cold-start checklist (run on a new branch)

Start this work only after **Phase 1B** of `../dante-corpus/PLAN.md` has
defined the `dante_corpus.glossary` schema and validator, or develop against
that branch checked out in `../dante-corpus`:

```bash
git switch -c glossary
uv sync
uv run python -c "import dante_corpus as dc; print(len(dc.canticles()))"
```

Read before writing scripts:
- `../dante-corpus/PLAN.md` ("Phase 1B — Glossary & lexicon schema")
- [`../editions/README.md`](../editions/README.md), [`../editions/it-carlyle.md`](../editions/it-carlyle.md),
  and [`../editions/judge-it.txt`](../editions/judge-it.txt) — word-level
  differences between `dante-corpus` Italian and Carlyle/Oelsner Italian
- [`../grammar/README.md`](../grammar/README.md) — structure of
  `grammar/en/en-{oelsner,purgatorio,paradiso}/` literal vs. prose bullets
- [`../translations/PLAN.md`](../translations/PLAN.md) — Japanese naming and
  orthography conventions (`PROPER_NAMES.tsv`, Arabic numerals, work titles)

---

## Model

- The glossary is written by an **open model**. Commercial models put
  restrictions on the use of their output, which does not go with CC0.
- **Trial first**: several models each gloss the same sample of about 100 words,
  and the model is chosen from the results.
- Models are called only with approval, given the model, the number of calls,
  and the purpose.
- The tables now in `build/` were written by commercial models. They are for
  reference and are not exported (see [DONE.md](DONE.md)).

---

## Source hierarchy in `dante-la-el`

Every generated gloss or name mapping should draw on the repository's verified
sources in priority order rather than ungrounded model memory:

1. **Temple Classics (all 100 cantos, facing Italian & literal English prose +
   canto `## Notes`)**:
   - *Inferno*: [`../texts/en-oelsner/`](../texts/en-oelsner/) (Carlyle revised
     by Oelsner, 1903), supplemented by Carlyle's 5th edition
     [`../texts/en/`](../texts/en/) and its
     [`041-index-of-proper-names.md`](../texts/en/041-index-of-proper-names.md).
   - *Purgatorio*: [`../texts/en-purgatorio/`](../texts/en-purgatorio/) (Okey,
     1904).
   - *Paradiso*: [`../texts/en-paradiso/`](../texts/en-paradiso/) (Wicksteed,
     1910).
   - Use [`../verse/scripts/source.py`](../verse/scripts/source.py)
     (`oelsner_passages`, `carlyle_blocks`) to pair Italian tercets with their
     exact printed English prose paragraphs.
2. **Verified proper-name tables**:
   - English & canto-line indices:
     `../texts/en-{oelsner,purgatorio,paradiso}/PROPER_NAMES.tsv` and
     `../texts/en/PROPER_NAMES.tsv`.
   - Japanese renderings:
     `../translations/ja/en-{oelsner,purgatorio,paradiso}/PROPER_NAMES.tsv` and
     [`../translations/ja/en/PROPER_NAMES.md`](../translations/ja/en/PROPER_NAMES.md).
   - Prior surface audit in `../dante-corpus/tmp/italian_review/translations.tsv`
     (979 line-verified pairs; use as cross-check only, re-keyed by
     `(canonical, category)`).
3. **Phrase-level grammar commentaries**:
   - `../grammar/en/en-{oelsner,purgatorio,paradiso}/` — already aligns
     individual Italian phrases (`*Italian* ‘word-for-word gloss’ → “Temple
     Classics rendering”`) across every canto.
4. **Historical Latin and Greek witnesses (for archaic / disputed Tuscan words
   and foreign lines)**:
   - Serravalle's 15th-century Latin translation, commentary, and index
     ([`../texts/la/`](../texts/la/), [`110-index.md`](../texts/la/110-index.md),
     [`../verse/en/la-la/`](../verse/en/la-la/)) — especially valuable where
     14th-century Tuscan preserves a Latinism (*parenti* → *parentes*, *villa*
     → *civitas*, *onesto* → *honestus*).
   - Musurus's Greek *Inferno* ([`../texts/grc/`](../texts/grc/),
     [`../grammar/en/grc/`](../grammar/en/grc/)).

---

## Target outputs (`glossary/build/`)

The build produces three deterministic, tab-separated files matching the exact
`../dante-corpus/PLAN.md` Phase-1B contract:

1. **`build/entities.tsv`** — **1,253 rows**, keyed by `(canonical, category)`
   from `dante_corpus` `c.entities()` across all 100 cantos:
   - Columns: `canonical`, `category`, `en`, `ja`, `gloss`
   - Resolves surface homographs by `(canonical, category)` (e.g.
     `("Sesto", "PERSON")` in *Inf.* 12:135 vs. `("Sesto", "PLACE")` in *Purg.*
     28:74; `("Argo", "CREATURE")` in *Purg.* 29:95 vs.
     `("Argo (nave)", "OTHER")` in *Par.* 33:96; `("Beatrice", "PERSON")` vs.
     `("Beatrice di Provenza", "PERSON")`).
2. **`build/lexicon.tsv`** — all **7,170 content `(lemma, pos)` pairs**
   (`noun` 3,514, `verb` 1,890, `adjective` 1,520, `adverb` 282) from
   `dante_corpus` `c.morph()`, decomposed by component via
   `dante_corpus.glossary.content_lemmas(row)` (so fused forms like
   `rispondere+mi` contribute `("rispondere", "verb")`, and content lemmas on
   `FOREIGN` tokens are included; unsplit rows would yield only 7,185):
   - Columns: `lemma`, `pos`, `sense_id`, `gloss_en`, `flags`
   - `sense_id`: `1`, `2`, … (monosemous lemmas—including most of the 3,678
     hapax legomena—carry a single row `sense_id = 1`; genuinely distinct
     Dantean senses carry numbered rows, concise and non-overlapping).
   - `flags`: comma-separated closed tags (`archaic`, `latinism`, `poetic`,
     `gallicism`, `false_friend:<modern_sense>`, `realm_term`,
     `verb:<class>`).
3. **`build/foreign.tsv`** — verse-anchored glosses covering all **68
   `FOREIGN`-noted tokens** in `dante_corpus` `c.morph()` (*Inf.* 31:67,
   Arnaut Daniel's Occitan in *Purg.* 26:140–147, *Par.* 14:125 `Resurgi` /
   `Vinci`, and *Par.* 25:98 `Sperent in te`), plus optional non-overlapping
   rows for non-Italian lines without the `FOREIGN` flag such as *Inf.* 7:1
   (`Pape Satàn, pape Satàn aleppe!`):
   - Columns: `canticle`, `canto`, `line`, `start_token`, `end_token`, `text`,
     `lang`, `gloss_en`
   - Groups contiguous same-line `FOREIGN` tokens into intact phrases/clauses
     (note that *Par.* 14:125 tokens 6 and 8 are separated by Italian `e` at
     token 7, so either emit two single-token rows `6-6` and `8-8` or one span
     `6-8` per `check_tables`).

---

## Editorial & philological rules

1. **`dante-corpus` text is authoritative on edition variants**:
   - Where Oelsner's or Carlyle's Italian reads a different word from
     `dante-corpus` (e.g. *temesse* "fear" vs. `dante-corpus` *tremesse*
     "quake" at *Inf.* 1:48, or *colpo* vs. *colpa*; see
     [`../editions/judge-it.txt`](../editions/judge-it.txt) and run the same
     comparison over *Purgatorio* and *Paradiso* against Oelsner's Italian),
     **gloss the `dante-corpus` lemma**, never the variant word from the
     facing English prose. Record all variant-touched verses in
     `glossary/variants.tsv` so reviewers can verify them explicitly.
2. **Objective identification only — no allegorical commentary**:
   - Keep `entities.tsv` `gloss` and `lexicon.tsv` `gloss_en` strictly
     referential and lexical.
   - Example (*Inf.* 1): `("Sole", "ASTRONOMY")` → `"the Sun (a planet moving
     around the Earth in Ptolemaic astronomy)"`; `("lonza", "noun")` →
     `"spotted feline (leopard or lynx)"`. Exclude political or moral allegory
     from Temple Classics notes (such as `"Worldly Pleasure; politically:
     Florence"` or `"the Papal See"`).
3. **Japanese proper-name consistency**:
   - Follow `../translations/ja/en-{oelsner,purgatorio,paradiso}/PROPER_NAMES.tsv`
     and [`../translations/PLAN.md`](../translations/PLAN.md) (Arabic numerals
     in regnal/ papal names such as `ボニファティウス8世`; work titles without
     outer `『』` inside the bare `ja` name column unless part of a disambiguator).
   - Where a single `canonical` has minor katakana variants across volumes,
     pick one canonical Japanese rendering and record alternatives in an
     intermediate audit table (`glossary/entity_evidence.tsv`).

---

## Staged execution plan

### Step 1 — Edition-variant & inventory harvest (pure code, no LLM)

- Write `glossary/scripts/harvest.py`:
  - Enumerate all 1,253 `(canonical, category)` entity entries with their
    attested locations, surfaces, Temple Classics facing tercet prose, matching
    canto `## Notes` paragraphs (by cited line number), and candidate matches
    from `PROPER_NAMES.tsv` (EN/JA) + `tmp/italian_review/translations.tsv`.
  - Enumerate all 7,170 content `(lemma, pos)` pairs and all `FOREIGN` token
    runs directly via `dante_corpus.glossary.Attested` / `content_lemmas()` so
    component decomposition matches `dante-corpus check` 1-to-1, together with
    occurrence counts, attested `(canticle, canto, line)` citations, aligned
    Temple Classics tercets, `grammar/en/en-*` bullets mentioning the word, and
    Serravalle's Latin line for low-frequency / archaic items.
  - Detect and write `glossary/variants.tsv` for all verses across the 100
    cantos where `dante-corpus` Italian differs in content words from Oelsner's
    printed Italian.

### Step 1b — Trial of models

- Draw about 100 words from the harvest and have each candidate model gloss
  them from the same evidence, then choose the model (see [Model](#model)).

### Step 2 — Entity glossary (`G1`: 1,253 `(canonical, category)` entries)

- Write `glossary/scripts/build_entities.py`:
  - Deterministically join unambiguous `(canonical, category)` entries where
    `PROPER_NAMES.tsv` and `translations.tsv` agree at the exact attested
    `canto:line`.
  - Send residual / multi-candidate / periphrasis-only entities (e.g.
    `Agamennone`, `Porta del Purgatorio`, `Dèi pagani`) and one-line `gloss`
    drafting through `llm7shi` with the chosen model in small batches, grounded in the harvested
    Temple Classics tercets and canto notes.
  - Validate 100% key equality with `dante-corpus`, non-empty `en`/`ja`/`gloss`,
    no duplicate `(canonical, category)`, and review homograph pairs by hand.

### Step 3 — Foreign spans & content-lemma lexicon (`G2`: 68 `FOREIGN` tokens + 7,170 lemmas)

- **3a. `build/foreign.tsv`**: Extract the ~15–25 contiguous `FOREIGN` spans
  (68 tokens), pair each with Temple Classics + Serravalle renderings, verify
  language tag (`la`, `pro`, `he`/`x-art`), and check exact token coverage.
- **3b. Monosemous & hapax lemmas (3,678 hapaxes + single-sense regulars)**:
  Batch lemmas with their attested verse(s), Temple Classics English,
  `grammar/en/en-*` literal glosses, and `variants.tsv` warnings; emit
  `sense_id = 1`, `gloss_en`, and `flags` (`archaic`, `latinism`,
  `false_friend:...`, `realm_term`, `verb:...`).
- **3c. High-frequency & polysemous core lemmas (1,572 lemmas with ≥5×)**:
  Sample stratified occurrences across all three canticles (plus Temple Classics
  notes and Serravalle Latin) so distinct Dantean senses (e.g. *terra* "ground
  / city / planet", *salute* "salvation / greeting", *virtù* "power / virtue",
  *parere* "be visible / seem") receive clean numbered `sense_id`s (`1..k`,
  typically 1–4) without micro-splitting English translation synonyms.
- Validate every row with `uv run dante-corpus --glossary-root glossary/build check`
  (and `dante_corpus.glossary.check_tables`) with retry only on failed items.

### Step 4 — Review, documentation, and feedback to `dante-corpus`

- Document scripts, provenance tables, and reproduction commands in
  `glossary/README.md` and `glossary/DONE.md`.
- Copy verified `build/{entities,lexicon,foreign}.tsv` to
  `../dante-corpus/resources/glossary/` and run `make -C ../dante-corpus check`
  (Phase 3 of `../dante-corpus/PLAN.md`).
