# Plan: glossary of the *Comedy* for dante-corpus

This is the starting point for a new session. It gives the state on 2026-12-23,
what is settled, and what comes next. [DONE.md](DONE.md) records the first
draft and [README.md](README.md) describes the files and commands.

## Goal

Three static tables that say in English what the words, names, and foreign
passages of the poem mean, to be copied to `resources/glossary/` of
[dante-corpus](https://github.com/7shi/dante-corpus) under [CC0](../LICENSE).

## State

- **Next: the [trial of open models](#next-the-trial)**, about 100 words. It is
  not designed in detail, and it waits for the [answers](#open-questions) below.
- The tables in `build/` are a draft by commercial models. They are for
  reference only and will not be used as they are. dante-corpus has no glossary.
- The scripts (harvest, prompts, checks, build) work and can be reused.
- The annotations of dante-corpus were corrected at length after the draft was
  made. That work is finished, as of its commit `518fcb0`.

What has to be covered now, against the draft:

| | Now | In the draft |
|---|---:|---:|
| Entities `(canonical, category)` | 1,253 | 1,253, the same keys |
| Content words `(lemma, pos)` | 6,546 | 7,170 |
| `FOREIGN` tokens | 68 | 68 |

Of the 6,546 words (3,343 nouns, 1,664 verbs, 1,294 adjectives, 245 adverbs),
6,138 have a draft and 408 do not; 1,032 words of the tables no longer exist.
Many lemmas were changed to the modern headword or merged (`Federigo` →
`Federico`), and participles used as adjectives have lemmas of their own.
3,114 words occur once, 1,841 two to four times, 1,591 five times or more.

**`make` stops at present**: `corrections/lexicon.tsv` has rows for
`scontrarsi` and `torgere`, which are no longer lemmas. `evidence/` and
`build/` are also from before the corrections, so `make check` fails too.
`build/entities.tsv` also still has the Japanese column that was dropped.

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
  and Serravalle's Latin.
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

## Next: the trial

1. **Refresh the evidence** without a model: agree on removing the two stale
   rows, and take the Japanese out of `scripts/build_entities.py` (join, prompt,
   checks, import, build, `entity_evidence.tsv`) and
   `corrections/entities.tsv`. Then run `make`. It should report 408 words left, and `make check`
   should report only those as missing.
2. **Check the differences between the editions.** `judge-temple.txt`, from
   which `variants.tsv` and the warnings are made, is a model's judgment and is
   incomplete. It lacks *Inf.* 23:63 (*Clugnì*, Cluny, where the English has
   Cologne) and *Inf.* 27:21 (*istra*, Oelsner *issa*). Go again through the
   output of `harvest.py differences`, names and adverbs included, and add what
   changes the meaning. Also give the warnings to the prompt for entities,
   which has none now. This has to be complete at least for the verses of the
   sample before the trial, and for all verses before the full run.
3. **Draw the sample** by program and save it, so that all models get the same
   words. Cover the parts of speech, words that occur once, frequent words with
   several senses, words whose modern sense misleads, words in `variants.tsv`,
   and some of the 408 words without a draft. A few entities may be added.
4. **Adapt the scripts.** Take the commentaries (`bullets`) out of
   `scripts/sources.py` and `scripts/build_lexicon.py`, and give the analysis
   of the word in each verse from dante-corpus instead. `draft` can neither take a list of words nor write
   elsewhere: it always appends to `evidence/lexicon-draft.jsonl` and skips
   what is already there. The trial needs an option for each, with one output
   file per model.
5. **Get approval** for the models and the number of calls. With the present
   batches (12 frequent or 30 rare words a call), 100 words take about 6 calls
   per model, and up to three times that if answers are rejected. A prompt has
   about 25,000 characters for rare words and 47,000 for frequent ones, so a
   small context window needs smaller batches.
6. **Run and compare**: answers rejected by the checks and why, invented or
   split senses, wrong flags, tokens and time. Set the results side by side
   without the names of the models. The draft may serve as a reference but is
   not the correct answer, and it is never shown to the models.
7. **The user chooses the model.**

## After the trial

1. Gloss all words with the chosen model, about 300 calls with the present
   batches, then the entities and the foreign passages. `foreign.tsv` and
   `corrections/` were also written by a commercial model and are to be
   replaced. Keep the old draft out of the new build.
2. Review. Give priority to `false_friend`, `realm_term`, words in
   `variants.tsv`, and homographs such as `Sesto` (person and place).
3. `make check` with nothing missing, then update README.md and DONE.md.
4. After confirmation, copy the tables and run `make check` in dante-corpus.

## Open questions

For the user:

1. Which open models are candidates, and do they run locally or through an API?
   `llm.py` calls them through llm7shi, whose prefixes include `ollama:`,
   `llama.cpp:`, and `openrouter:`.
2. May the rows for `scontrarsi` and `torgere` be removed from
   `corrections/lexicon.tsv`?

## Starting a session

```bash
git switch glossary
uv sync
cd glossary
uv run python scripts/harvest.py all           # refreshes evidence/, no model
uv run python scripts/build_lexicon.py show    # the first prompt still to be asked
```

`draft` is the only mode that calls a model. The evidence for each verse is
collected in `scripts/sources.py`; the rules for the glosses are in `SYSTEM` of
`scripts/build_lexicon.py`.
