# Glossary

**Status: complete.** Every entry has a gloss, and the tables are in `resources/glossary/` of dante-corpus. They are written by open models only, chosen in a [trial](trial/README.md): muse-glimmer-1.5 and, where its draft was wrong, mistral-5-nano. Which draft is used is decided in the [review](review/README.md). The terms of commercial models restrict the use of their output, so nothing of theirs is in the tables.

The checks (`make check`) cover the format and that every entry is present, not whether a gloss is right.

- Compared by a model with a reference by commercial models: see the [review](review/README.md).
- The dates of persons have not been looked up in a reference work.

A glossary of Dante's *Comedy* for [dante-corpus](https://github.com/7shi/dante-corpus): names, senses of words, and foreign passages, drawn from the editions and tables of this repository. The tables are static files, copied to `resources/glossary/` of dante-corpus, which does not depend on this repository. The plan is in [PLAN.md](PLAN.md).

**No synchronization after the first build.** This directory records how the tables were first made: the drafts and evidence in `evidence/`, the corrections, and the scripts. Since the tables were copied (dante-corpus `2edf2fb`), they are maintained in dante-corpus, and nothing is carried back here or copied there again. `build/` is not committed; `make` writes it from the state of the first build, which is older than the tables in dante-corpus, so do not copy it over them.

## Tables

| File | Rows | Columns |
|---|---|---|
| `build/entities.tsv` | 1,257 entities | `canonical`, `category`, `en`, `gloss` |
| `build/lexicon.tsv` | 6,688 senses of 5,995 (lemma, part of speech) pairs | `lemma`, `pos`, `sense_id`, `gloss_en`, `flags` |
| `build/foreign.tsv` | 69 passages | `canticle`, `canto`, `line`, `start_token`, `end_token`, `text`, `lang`, `gloss_en` |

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
uv run python scripts/build_lexicon.py draft -m MODEL -o FILE.jsonl --open  # the open words, with chosen evidence
uv run python scripts/build_entities.py draft -m MODEL -o FILE.jsonl
uv run python scripts/build_foreign.py draft -m MODEL    # the passages that are not Italian
uv run python scripts/false_friends.py draft -m MODEL -o FILE.jsonl  # the modern sense of the words that lack it
```

`--max-tokens N` makes no more calls once the run has used more than N tokens, input and output together, for a model with a quota; N may be written as `9.5m` or `10k`. The calls that are running are finished, so the total can be over N by one call for each of `-w`; every run counts from zero.

An accepted answer is saved at once, so an interrupted run goes on where it stopped. `show` instead of `draft` prints the first prompt, and the number and size of the batches, without calling a model.

### Trial

The question, the results, and the decision are in [trial/README.md](trial/README.md).

```bash
uv run python scripts/trial.py run -m MODEL    # one model; again to go on
uv run python scripts/trial.py status          # what every model has answered
uv run python scripts/trial.py compare         # set the answers side by side
```

`MODEL` has a prefix, as `ollama:`, `llama.cpp:`, or `openrouter:`. The output goes to `trial/results/`, with a directory for each model, named after it with special characters turned into `_`. `words.jsonl` and `entities.jsonl` there are the answers; `*.calls.jsonl` records every call: the seconds, the tokens, and the answers that were rejected with the reasons. The usage file that llm7shi shares between projects gets only the GPT models of OpenAI and ChatGPT.

`compare` writes `compare.md`, the figures and the answers of all models. `--reference` adds the reference.

- `-w` is the number of calls at a time (default: 1). Raise it for a model behind an API. The stream of the answer is shown as it arrives; of several calls, only one at a time is shown.
- `--no-think` turns the reasoning off, if the model and its server can do so; a warning tells when there was some all the same. The output goes to a directory of its own, with `_no-think` at the end, so a model can be compared with and without reasoning.
- `--sizes` (words, frequent and rare) and `--size` (entities) make the batches smaller for a small context window.

### Review

```bash
uv run python scripts/review.py settle                   # which draft is used, and what is open
uv run python scripts/witnesses.py word lazzo adjective  # what the editions say on every verse of a word
uv run python scripts/witnesses.py show "Purg. 31:96"    # the same for a verse
```

What the verdicts are and where they stand is in [review/README.md](review/README.md). To open a settled word again, add it to `review/faulty-words.tsv` with the reason, then run `settle` and `make`.

## Files

- `variants.tsv`: the 388 verses where Oelsner's or Carlyle's Italian has another word than dante-corpus. The gloss always follows dante-corpus, although the English facing the verse translates the other word. Where `english` is `yes`, the prompts for words and entities warn of the difference: at all the verses of Oelsner's, and at the few of Carlyle's whose word the revised English of the *Inferno* has kept. Made from [../editions/judge-it.txt](../editions/judge-it.txt) for the *Inferno* for Carlyle's and `judge-temple.txt` for Oelsner's; `harvest.py differences` prints all the differences from Oelsner's.
- `foreign.tsv`: the foreign passages, by verse and tokens, with their language. Their glosses are from `evidence/foreign-nano.jsonl`, with `corrections/foreign.tsv`; `evidence/foreign-reference.tsv` has those of claude-opus-5-6, for comparison only.
- `evidence/entities.tsv`, `evidence/lexicon.tsv`: every entry with its places and forms in the poem.
- `evidence/entity_names.tsv`: the names in the `PROPER_NAMES.tsv` tables that stand at the verses of an entity and resemble it.
- `evidence/*-open.jsonl`, `*-reference.jsonl`, `*-redo.jsonl`: the drafts of muse-glimmer-1.5, of commercial models (for comparison only), and of mistral-5-nano; `*.calls.jsonl` records their calls.
- `evidence/*-glimmer.jsonl`, `*-nano.jsonl`: the drafts of the same two open models for the entries that were open, with the editions in the prompt.
- `review/open-words.tsv`: the senses that stayed open to the end, each at one verse, with the words of the editions that decide it. `draft --open` shows only these to the model: the search for comments cuts long ones, and the sentence that explains `scola` was lost so.
- `review/flags.tsv`: the flags to drop from or add to a sense, which `build` applies ([why](review/README.md)). A row names the sense with its gloss: when the gloss changes, `build` stops until the row is judged again.
- `evidence/settled-*.tsv`: the draft that is used for each entry. `evidence/false-friends.tsv`: the senses that need a `false_friend`, with its value if an open draft has a right one. `evidence/unsettled-*.tsv`: what is still to be drafted. All written by `review.py settle`.
- `review/`: the verdicts that `review.py settle` reads.
- `evidence/lemma_doubts.tsv`: words whose lemma in dante-corpus does not fit them (see below); none at present.
- `trial/words.tsv`, `trial/entities.tsv`: the sample of the trial, with the group each entry was drawn for; `trial/results/`: the answers of the five models.
- `corrections/`: what the editions decided, against or between the drafts. Every row has its `source`: the open model whose words it uses, or the printed English, which is in the public domain, and the verse. No text of a commercial model goes in. For an entity an empty cell keeps the draft; for a word the rows replace all its senses, and a flag `false_friend` without a value says that one is still needed.
- `entity_evidence.tsv`: every English name against the names in the tables.

## Conventions

- English names follow `../texts/en-*/PROPER_NAMES.tsv` in modern spelling, extended where the entity is more definite than the name in the text (Charles I of Anjou for Charles). A name the tables use only for something else in the same verse is not taken over. The glossary has no Japanese names.
- `false_friend:` gives the modern Italian sense that would mislead.
- A verb has exactly one `verb:` class for each sense.

## Lemmas that do not fit

Where the lemma of dante-corpus is not that of the word in the verse, the gloss explains the word in the verse and names its form, as `mela` "honey (the form “mele”)" before dante-corpus corrected it to `miele`. Such words are listed in `evidence/lemma_doubts.tsv`. When dante-corpus corrects a lemma, `make check` reports the row as no longer matching.
