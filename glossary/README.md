# Glossary

**Status: draft, for reference only.** These tables will not be used as they are, and dante-corpus has no glossary yet. They are written by open models only, chosen in a [trial](trial/README.md): muse-glimmer-1.5 and, where its draft was wrong, mistral-5-nano. Which draft is used is decided in the [review](review/README.md), which is still going on: 236 words, 69 entities, all the foreign passages, and the `false_friend` of 197 words are missing. The first draft was by commercial models (gpt-6.3-astra and claude-opus-5-6), whose terms restrict the use of their output; nothing of it is in the tables.

No person has reviewed the glosses. The checks (`make check`) cover the format and that every entry is present, not whether a gloss is right.

- Compared by a model with the drafts of the commercial models: see the [review](review/README.md).
- Not reviewed yet: the flags other than `false_friend`. The dates of persons have not been looked up in a reference work.

A glossary of Dante's *Comedy* for [dante-corpus](https://github.com/7shi/dante-corpus): names, senses of words, and foreign passages, drawn from the editions and tables of this repository. The tables of the glossary proper will be static files to be copied to `resources/glossary/` of dante-corpus, which does not depend on this repository. The plan is in [PLAN.md](PLAN.md), the record of the work in [DONE.md](DONE.md).

## Tables

| File | Rows | Columns |
|---|---|---|
| [build/entities.tsv](build/entities.tsv) | 1,188 entities; 69 more have no row yet | `canonical`, `category`, `en`, `gloss` |
| [build/lexicon.tsv](build/lexicon.tsv) | 6,839 senses of 6,311 (lemma, part of speech) pairs; 236 more have no row yet | `lemma`, `pos`, `sense_id`, `gloss_en`, `flags` |
| [build/foreign.tsv](build/foreign.tsv) | 69 passages, without `gloss_en` yet | `canticle`, `canto`, `line`, `start_token`, `end_token`, `text`, `lang`, `gloss_en` |

What has to be covered is taken from `dante_corpus.glossary` (`Attested`, `content_lemmas`), not counted here.

The glosses say what a word means in the poem or who or what a name refers to. They give no political or moral allegory, also where the printed notes do.

## Usage

```bash
make         # build the tables and check them
make check   # check them with dante-corpus only
```

This needs no model: it goes from the drafts that `review.py settle` has listed as settled, `evidence/false-friends.tsv`, and the corrections. The result is the same on every run. To change an entry, edit `corrections/` and run `make`.

Entries are drafted by a model, which is called only with approval:

```bash
uv run python scripts/build_lexicon.py draft -m MODEL -o FILE.jsonl
uv run python scripts/build_entities.py draft -m MODEL -o FILE.jsonl
uv run python scripts/build_foreign.py draft -m MODEL    # the passages that are not Italian
uv run python scripts/false_friends.py draft -m MODEL    # the modern sense of the words that lack it
```

`--max-tokens N` makes no more calls once the run has used more than N tokens, input and output together, for a model with a quota; N may be written as `9.5m` or `10k`. The calls that are running are finished, so the total can be over N by one call for each of `-w`; every run counts from zero.

An accepted answer is saved at once, so an interrupted run goes on where it stopped. `show` instead of `draft` prints the first prompt, and the number and size of the batches, without calling a model. The first two scripts also have `list`, which prints what is left of the old draft with its verses, and `import`, which takes entries written outside the script into it through the same checks.

### The drafts with the editions

The open entries are drafted by both open models with Serravalle's commentary and the printed notes in the prompt; `witnesses.py` then shows which answer is right.

```bash
glimmer="-m openrouter:meta/muse-glimmer-1.5"
nano="-m openrouter:mistralai/mistral-5-nano -e high"
words="--words evidence/unsettled-words.tsv --sizes 5 20"
entities="--words evidence/unsettled-entities.tsv"
uv run python scripts/build_lexicon.py draft $glimmer $words -o evidence/lexicon-glimmer.jsonl
uv run python scripts/build_entities.py draft $glimmer $entities -o evidence/entities-glimmer.jsonl
uv run python scripts/build_foreign.py draft $glimmer -o evidence/foreign-glimmer.jsonl
uv run python scripts/false_friends.py draft $glimmer -o evidence/false-friends-glimmer.jsonl
uv run python scripts/build_lexicon.py draft $nano $words -o evidence/lexicon-nano.jsonl
uv run python scripts/build_entities.py draft $nano $entities -o evidence/entities-nano.jsonl
uv run python scripts/build_foreign.py draft $nano -o evidence/foreign-nano.jsonl
uv run python scripts/false_friends.py draft $nano -o evidence/false-friends-nano.jsonl
```

### Trial

The question, the results, and the decision are in [trial/README.md](trial/README.md).

```bash
uv run python scripts/trial.py run -m MODEL    # one model; again to go on
uv run python scripts/trial.py status          # what every model has answered
uv run python scripts/trial.py compare         # set the answers side by side
```

`MODEL` has a prefix, as `ollama:`, `llama.cpp:`, or `openrouter:`. The output goes to `trial/results/`, with a directory for each model, named after it with special characters turned into `_`. `words.jsonl` and `entities.jsonl` there are the answers; `*.calls.jsonl` records every call: the seconds, the tokens, and the answers that were rejected with the reasons. The usage file that llm7shi shares between projects gets only the GPT models of OpenAI and ChatGPT.

`compare` writes `compare.md`, the figures and the answers of all models. `--draft` adds the old draft for reference.

- `-w` is the number of calls at a time (default: 1). Raise it for a model behind an API. The stream of the answer is shown as it arrives; of several calls, only one at a time is shown.
- `--no-think` turns the reasoning off, if the model and its server can do so; a warning tells when there was some all the same. The output goes to a directory of its own, with `_no-think` at the end, so a model can be compared with and without reasoning.
- `--sizes` (words, frequent and rare) and `--size` (entities) make the batches smaller for a small context window.
- `scripts/sample.py` draws the sample again. Do not do so between the models.

### Review against a reference

The stages, their figures, and what is settled are in [review/README.md](review/README.md).

```bash
uv run python scripts/review.py tables            # write the tables for the reviewer
uv run python scripts/review.py collect           # after the answers: evidence/redo-*.tsv
uv run python scripts/review.py reference-tables  # the reference against the first draft
uv run python scripts/review.py reference-check   # after the answers: check and count them
uv run python scripts/review.py redo-tables       # what was drafted again, for the last verdict
uv run python scripts/review.py settle            # after the answers: evidence/unsettled-*.tsv
uv run python scripts/review.py false-friend-table  # whether each false_friend is right
uv run python scripts/review.py false-friend-check  # after the answers: check and count them
uv run python scripts/review.py senses-table      # the open draft against both others, for the words not judged so far
uv run python scripts/review.py senses-check      # after the answers: check and count them
uv run python scripts/witnesses.py word lazzo adjective  # what the editions say on every verse of a word
uv run python scripts/witnesses.py show "Purg. 31:96"    # the same for a verse
```

`tables` compares `evidence/*-open.jsonl` with `evidence/*-reference.jsonl`, the draft of a commercial model, and writes `words.tsv` and `entities.tsv` to `review/1-open/`, without the entries where both say the same. A word with a `false_friend` in the reference but none in the open draft is drafted again without a review. The reviewer fills in the column `verdict` with `ok` or `wrong`, and `reason` for the wrong ones; the results go beside them as `words-judged.tsv` and `entities-judged.tsv`. Entries missing from the open draft are also drafted again. The reference only tells which entries to draft again; its text does not go into the tables.

`reference-tables` writes the tables for judging the reference itself to `review/reference/`. Neither command overwrites a table that is there.

## Files

- `variants.tsv`: the 388 verses where Oelsner's or Carlyle's Italian has another word than dante-corpus. The gloss always follows dante-corpus, although the English facing the verse translates the other word. Where `english` is `yes`, the prompts for words and entities warn of the difference: at all the verses of Oelsner's, and at the few of Carlyle's whose word the revised English of the *Inferno* has kept. Made from [../editions/judge-it.txt](../editions/judge-it.txt) for the *Inferno* for Carlyle's and `judge-temple.txt` for Oelsner's; `harvest.py differences` prints all the differences from Oelsner's.
- `foreign.tsv`: the foreign passages, by verse and tokens, with their language. Their glosses will be in `evidence/foreign-open.jsonl`; `evidence/foreign-draft.tsv` has those of the first draft, by claude-opus-5-6, for comparison only.
- `evidence/entities.tsv`, `evidence/lexicon.tsv`: every entry with its places and forms in the poem.
- `evidence/entity_names.tsv`: the names in the `PROPER_NAMES.tsv` tables that stand at the verses of an entity and resemble it.
- `evidence/*-draft.jsonl`: the first draft, for comparison only.
- `evidence/*-open.jsonl`, `*-reference.jsonl`, `*-redo.jsonl`: the drafts of 2026-12-23, by muse-glimmer-1.5, gpt-6.3-astra, and mistral-5-nano; `*.calls.jsonl` records their calls. The reference is for comparison only.
- `evidence/redo-*.tsv`: the entries that were drafted again.
- `evidence/settled-*.tsv`: the draft that is used for each entry. `evidence/false-friends.tsv`: the senses that need a `false_friend`, with its value if an open draft has a right one. `evidence/unsettled-*.tsv`: what is still to be drafted. All written by `review.py settle`.
- `review/`: what the reviewers were given and what they answered.
- `evidence/lemma_doubts.tsv`: words whose lemma in dante-corpus does not fit them (see below); none at present.
- `trial/words.tsv`, `trial/entities.tsv`: the sample of the trial, with the group each entry was drawn for; `trial/results/`: the answers of the five models.
- `corrections/`: changes made by hand to the drafts of the open models, each with its `source`, an edition of this repository in the public domain. No text of a commercial model goes in. For an entity an empty cell keeps the draft; for a word the rows replace all its senses.
- `entity_evidence.tsv`: every English name against the names in the tables.

## Conventions

- English names follow `../texts/en-*/PROPER_NAMES.tsv` in modern spelling, extended where the entity is more definite than the name in the text (Charles I of Anjou for Charles). A name the tables use only for something else in the same verse is not taken over. The glossary has no Japanese names.
- `false_friend:` gives the modern Italian sense that would mislead.
- A verb has exactly one `verb:` class for each sense.

## Lemmas that do not fit

Where the lemma of dante-corpus is not that of the word in the verse, the gloss explains the word in the verse and names its form, as `mela` "honey (the form “mele”)" before dante-corpus corrected it to `miele`. Such words are listed in `evidence/lemma_doubts.tsv`. When dante-corpus corrects a lemma, `make check` reports the row as no longer matching.
