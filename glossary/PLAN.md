# Plan: glossary of the *Comedy* for dante-corpus

This is the starting point for a new session. It gives the state on 2026-12-23,
what is settled, and what comes next. [DONE.md](DONE.md) records the first
draft and [README.md](README.md) describes the files and commands.

## Goal

Three static tables that say in English what the words, names, and foreign
passages of the poem mean, to be copied to `resources/glossary/` of
[dante-corpus](https://github.com/7shi/dante-corpus) under [CC0](../LICENSE).

## State

- **Next: [the whole glossary](#next-the-whole-glossary)**, from step 6. The
  trial is done ([trial/README.md](trial/README.md)), and so are the three
  drafts; [review/README.md](review/README.md) has the stages of the review.
- The tables in `build/` are made from the settled drafts of the open models only.
  What is not settled is missing in them. dante-corpus has no glossary.
- The annotations of dante-corpus were corrected at length after the draft was
  made. That work is finished. The glossary schema there lost its Japanese
  column in `6752f8d`; use that commit or a later one.

What has to be covered now, against the settled drafts:

| | Now | Settled |
|---|---:|---:|
| Entities `(canonical, category)` | 1,257 | 1,188 |
| Content words `(lemma, pos)` | 6,547 | 6,311 |
| Foreign passages | 69 | 0 |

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

## The trial (done)

1. **Take out the Japanese and refresh the evidence.** Done on 2026-12-23. The
   Japanese is left only in `evidence/entities-draft.jsonl`, the record of the
   draft, and is not read.
2. **Check the differences between the editions.** Done on 2026-12-23 for all
   verses, by claude-opus-5-6 on the output of `harvest.py differences`, now
   with the words that differ only in division or accent (*Par.* 16:10 *a Roma
   s'offerie*, Oelsner *Roma sofferie*). `judge-temple.txt` has 54 verses more,
   and 8 where the English still follows Carlyle's Italian (*Inf.* 26:57 "run",
   *corron*). The prompts for words and for entities give the warnings.
3. **Draw the sample.** Done: `scripts/sample.py` writes `trial/words.tsv` (100
   words) and `trial/entities.tsv` (10 entities), each with the group it was
   drawn for.
4. **Adapt the scripts.** Done. The commentaries are out of the prompts, and the
   analysis of dante-corpus is in: form, features, relation to the head, and the
   main dependents of a verb. `draft` takes `--words` and an output file, and
   records the calls for the comparison. `scripts/trial.py` runs the sample with one
   model and compares the results (see [README.md](README.md#trial)).
5. **Get approval** for the models and the number of calls. With the present
   batches (12 frequent or 30 rare words a call) the sample takes 6 calls per
   model for the words and 1 for the entities, and up to three times that if
   answers are rejected. The prompts have up to 51,000 characters for
   frequent words, 30,000 for rare ones, and 13,000 for the entities; for a
   small context window, `--sizes` makes the batches smaller.
6. **Run and compare**: answers rejected by the checks and why, invented or
   split senses, wrong flags, tokens and time. Set the results side by side
   without the names of the models. The draft may serve as a reference but is
   not the correct answer, and it is never shown to the models.
7. **The user chooses the model.** Done on 2026-12-23, after five models:
   `openrouter:meta/muse-glimmer-1.5` for the text, and
   `openrouter:mistralai/mistral-5-nano` for what it gets wrong. The first is
   concise and rarely wrong, but hardly gives `archaic` and never
   `false_friend`; the second is the most exact, at about twelve times the
   output tokens, and gives `archaic` too often.

## Next: the whole glossary

1. **Draft everything twice**, about 300 calls for the words and 84 for the
   entities each: with muse-glimmer into `evidence/lexicon-open.jsonl` and
   `evidence/entities-open.jsonl`, and with `chatgpt:gpt-6.3-astra` into
   `evidence/lexicon-reference.jsonl` and `evidence/entities-reference.jsonl`.
   The user runs the models. The old drafts are outdated and do not serve as
   the reference.
   Done.
2. **Find what is wrong.** `scripts/review.py tables` sets the two side by side;
   another agent takes the reference as correct and names the wrong entries of
   the open draft. A `false_friend` that only the reference has also makes an
   entry wrong, without the agent. `scripts/review.py collect` makes `evidence/redo-words.tsv`
   and `evidence/redo-entities.tsv` of them. Only the names of the entries go
   on from here: no text of the reference, or of the reviewer, goes into the
   tables or into a prompt. Done: 666 words and 193 entities.
3. **Draft those again** with mistral-5-nano (`draft --words evidence/redo-*.tsv`)
   into `evidence/lexicon-redo.jsonl` and `evidence/entities-redo.jsonl`. Done.
4. **Check the reference itself** against the first draft
   (`scripts/review.py reference-tables`): 682 words and 1,212 entities, judged
   by the verses without taking either as correct. A `false_friend` is required
   only where both drafts give it. Done: 7 words lack a sense, and 6 entities
   were wrong in dante-corpus, which was corrected.
5. **Judge what was drafted again**, all 859 entries, against the reference as
   corrected, and list what is settled and what is still open. Done: 643 are
   settled; `scripts/review.py settle` lists the open ones in
   `evidence/unsettled-words.tsv` (163) and `evidence/unsettled-entities.tsv` (69),
   with the entries that the corrections of dante-corpus added.
   A `false_friend` is not right because two drafts agree on it, so the 611 words
   with one in any draft are judged by themselves
   ([review/README.md](review/README.md#whether-a-false_friend-is-right)); the
   result replaces the rule of step 4. Done: 476 need one and have a right value,
   3 need one without; for 200 settled words an open model has to give the value
   (`evidence/unsettled-false-friends.tsv`).
   Then 3,524 words where the reference and the first draft differ in ways that
   step 4 had left out, judged on the open draft by the verses
   (`scripts/review.py senses-table`). Done: 49 lack a sense and 9 are wrong, and
   the editions bear out all 58; 4 of the rows passed with doubts
   fail by the editions (`review/senses/editions.tsv`, where step 8 adds others).

Until here the drafts were compared with one another and with the verse. The
editions of this repository, the reason why the glossary is made here, were hardly
used: Serravalle's commentary was in no prompt, and the tables for the reviewer had
the verse only. From here on they decide.

6. **Draft the open entries again, with the editions in the prompt**: 236 words and
   69 entities, by muse-glimmer and by mistral-5-nano. The prompt has Serravalle's
   commentary and the printed notes now, up to 20 places of a word instead of 12,
   and the rule that the senses have to cover every place. The user runs the models
   ([README.md](README.md#the-drafts-with-the-editions)): 26 calls for each.
   Together with it the 69 foreign passages (2 calls) and the present-day sense of
   197 words for `false_friend` (4 calls), which the editions cannot give.
7. **Choose between the two drafts by the editions** (`scripts/witnesses.py word LEMMA
   POS`). If neither is right, the words of the printed English, which is in the
   public domain, go into `corrections/` with their source. No gloss is written by
   hand in other words, since a commercial model does this work; what Serravalle
   says in Latin decides which gloss is right, and is not translated into one.
   `review.py settle` has to read the new drafts and the verdicts then.
8. **Check the settled entries by the editions.** Done for the words that occur once
   and whose gloss shares no word with the printed English: of 563, 9 were wrong,
   and the others were synonyms. Not done: the words that occur more often, of
   which 1,912 have a verse where the gloss and the English share no word.
9. Review `realm_term` and the other flags, words in `variants.tsv`, and homographs
   such as `Sesto` (person and place).
10. `make check` with nothing missing, then update README.md and DONE.md.
11. After confirmation, copy the tables and run `make check` in dante-corpus.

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
