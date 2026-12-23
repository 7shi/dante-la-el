# Plan: glossary of the *Comedy* for dante-corpus

This is the starting point for a new session. It gives the state on 2026-12-23,
what is settled, and what comes next. [README.md](README.md) describes the files
and commands. The files keep only the state that holds now; what is superseded is
taken out and stays in the history of the repository.

## Goal

Three static tables that say in English what the words, names, and foreign
passages of the poem mean, to be copied to `resources/glossary/` of
[dante-corpus](https://github.com/7shi/dante-corpus) under [CC0](../LICENSE).

## State

- **Next: [the whole glossary](#next-the-whole-glossary)**, from step 1. The
  trial is done ([trial/README.md](trial/README.md)), and so are the first
  drafts; [review/README.md](review/README.md) says which are used.
- The tables in `build/` are made from the settled drafts of the open models only.
  What is not settled is missing in them. dante-corpus has no glossary.
- The annotations of dante-corpus were corrected at length after the draft was
  made. That work is finished. The glossary schema there lost its Japanese
  column in `6752f8d`; use that commit or a later one.

What has to be covered now, against the settled drafts:

| | Now | Settled |
|---|---:|---:|
| Entities `(canonical, category)` | 1,257 | 1,257 |
| Content words `(lemma, pos)` | 6,547 | 6,543 |
| Foreign passages | 69 | 69 |

Of the 6,547 words, 3,347 are nouns, 1,666 verbs, 1,288 adjectives, and 246
adverbs; 3,116 occur once.

`evidence/` and `build/` are up to date with dante-corpus `10d0d75` and the
corrections listed in [review/README.md](review/README.md), which are not
committed there yet. `make check` gives 0 errors and reports what is missing as
pending.

## Settled

- **An open model writes the glossary.** The terms of commercial models
  restrict the use of their output, which does not go with CC0.
- **A trial comes first.** Several models gloss the same sample of about 100
  words, and the model is chosen from the results.
- **No model or external API is called without approval.** Ask first, with the
  model, the number of calls, and the purpose.
- Work stays on the branch `glossary`. Whether to merge it is decided when the
  glossary is complete. The tables are copied to dante-corpus only after
  confirmation.
- dante-corpus must not depend on this repository. It only receives the files.
- The text and lemmas of dante-corpus decide. Where a printed edition has
  another word (`variants.tsv`), gloss the word of dante-corpus: *tremesse* at
  *Inf.* 1:48, not Oelsner's *temesse*.
- **The printed English of the Temple Classics may be shown**, since it is in
  the public domain. It translates another Italian text than dante-corpus, so
  the differences at a verse must be checked before its English is used, and the
  prompt must warn of them.
- **The commentaries of `../grammar/en/` are not shown to the model.** The
  annotations of dante-corpus cover the grammar, and what the prompts took from
  the commentaries were word-for-word glosses by a commercial model. The
  evidence is the verse, its annotations, the printed English and its notes,
  and Serravalle's Latin verse and commentary.
- **The editions of this repository settle the interpretation**, not the agreement
  of drafts. Where they differ, give the sense that fits the text of dante-corpus,
  or both.
- Glosses are lexical and identify; they give no moral or political allegory.
- **No Japanese names in the glossary.** dante-corpus interprets the original,
  and English is there only as the language of description. A column for one
  target language would raise the question why the others are missing. Japanese
  names stay in this repository, with the translations. `entities.tsv` has the
  columns `canonical`, `category`, `en`, `gloss`.

The columns, flags, and coverage are defined and checked by
`dante_corpus.glossary` (`TABLES`, `flag_issues`, `check_tables`), and described
in "Phase 1B" of the PLAN.md of dante-corpus.

## Division of work (proposed)

dante-corpus learned that a model should not be asked for what rules can settle
(`docs/RULES_BEFORE_MODELS.md` there). For the glossary this means:

| By program | By the model |
|---|---|
| The list of words and names, their places and forms | The senses that occur, and their glosses |
| The passages to show, and warnings on variants | Flags that need judgment (`archaic`, `false_friend`, …) |
| Names that the tables settle | Names the tables leave open, and the identification |
| Format, coverage, and the limit of one sense for a word that occurs once | |

If a word seems to have the wrong lemma, report it and correct dante-corpus.
Do not bend the gloss to fit.

## Next: the whole glossary

Every entry has a draft of muse-glimmer, and what was wrong in it one of
mistral-5-nano. They were compared with a reference and with the verse
([review/README.md](review/README.md)). The editions of this repository, the reason
why the glossary is made here, were hardly used for that. From here on they decide.

1. **Settle the last words.** `gesta` (Serravalle has a company of warriors, but
   no English does), `rompere` (*Inf.* 5:55, given over to a vice), and `fonda` and
   `ibornio`, where Oelsner has another word (`variants.tsv`), need an English gloss
   that the editions bear out. So does `scola` in *Purg.* 31:96: a light boat
   (Serravalle: “navicula valde levis”), for which no draft has a gloss; the sense is
   missing under `scuola`. `carezza` “intimacy, favour” fits *Par.* 25:33, less 24:19.
2. **Find the value of 48 `false_friend`s** (`evidence/unsettled-false-friends.tsv`).
   For some both open models were asked and gave no right one; the others, in
   `corrections/`, have not been asked yet (`scripts/false_friends.py draft`).
3. **Check the settled entries by the editions.** Done where the gloss shares no
   word with the printed English. Of the 563 words that occur once, 9 were wrong,
   and the others were synonyms. Of the words that occur more often, 50 lacked a
   sense, which `corrections/` now has from the printed English. For these the
   English word that answers to the Italian one was estimated from all the verses.
   Not found this way: a sense missing in a verse whose English has a word of the
   gloss by chance. Not looked at closely: the most frequent verbs (`essere`,
   `avere`).
4. **Review the flags, variants, and homographs.** Done (`review/flags.tsv`; three
   words of `variants.tsv` had a gloss of the variant or lacked a sense; names that
   several persons or places share are told apart, or their gloss names none), except
   `false_friend` for the senses added in step 3.
5. `make check` with nothing missing, then update README.md.
6. After confirmation, copy the tables and run `make check` in dante-corpus.

Open question: whether to record the source (verse and edition) of a settled sense
too, not only of what was wrong. For every word it would be too much; the proposal
is to do it for the words that the editions decided and those on which they differ
([why the editions decide](review/README.md#why-the-editions-decide)).

`build` makes the tables from the settled open drafts, `evidence/false-friends.tsv`,
and `corrections/`; nothing of a commercial model goes in.

## Starting a session

```bash
git switch glossary
uv sync
```

Read this file, then [README.md](README.md) for the files and conventions of
the draft; where they differ, this file holds. The evidence for each verse is
collected in `scripts/sources.py`; the rules for the glosses are in `SYSTEM` of `scripts/build_lexicon.py`.
`build_lexicon.py show` prints a prompt without calling a model; `draft` is the
only mode that calls one. Commit when the user asks for it.
