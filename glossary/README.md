# Glossary

A glossary of Dante's *Comedy* for [dante-corpus](https://github.com/7shi/dante-corpus): names, senses of words, and foreign passages, drawn from the editions and tables of this repository. The tables in `build/` are static files made to be copied to `resources/glossary/` of dante-corpus, which does not depend on this repository. The plan is in [PLAN.md](PLAN.md), the record of the work in [DONE.md](DONE.md).

## Tables

| File | Rows | Columns |
|---|---|---|
| [build/entities.tsv](build/entities.tsv) | 1,254 entities | `canonical`, `category`, `en`, `ja`, `gloss` |
| [build/lexicon.tsv](build/lexicon.tsv) | 8,849 senses of 7,206 (lemma, part of speech) pairs | `lemma`, `pos`, `sense_id`, `gloss_en`, `flags` |
| [build/foreign.tsv](build/foreign.tsv) | 69 passages | `canticle`, `canto`, `line`, `start_token`, `end_token`, `text`, `lang`, `gloss_en` |

What has to be covered is taken from `dante_corpus.glossary` (`Attested`, `content_lemmas`), not counted here.

The glosses say what a word means in the poem or who or what a name refers to. They give no political or moral allegory, also where the printed notes do.

## Usage

```bash
make         # build the tables and check them
make check   # check them with dante-corpus only
```

This needs no model: it goes from the saved drafts and the corrections. The result is the same on every run. To change an entry, edit `corrections/` and run `make`.

New entries, if dante-corpus gains any, are drafted first:

```bash
uv run python scripts/build_lexicon.py draft -m chatgpt:gpt-6.3-astra
uv run python scripts/build_entities.py draft -m chatgpt:gpt-6.3-astra
```

An accepted answer is saved at once, so an interrupted run goes on where it stopped. Both scripts also have `list`, which prints what is left with its verses, and `import`, which takes entries written by hand through the same checks.

## Files

- `variants.tsv`: the 340 verses where Oelsner's or Carlyle's Italian has another word than dante-corpus. The gloss always follows dante-corpus, although the English facing the verse translates the other word. Made from [../editions/judge-it.txt](../editions/judge-it.txt) for the *Inferno* and `judge-temple.txt` for the other canticles.
- `foreign.tsv`: the glosses of the foreign passages, written by hand, with the source of each.
- `evidence/entities.tsv`, `evidence/lexicon.tsv`: every entry with its places and forms in the poem.
- `evidence/entity_names.tsv`: the names in the `PROPER_NAMES.tsv` tables that stand at the verses of an entity and resemble it.
- `evidence/*-draft.jsonl`: the drafts, each with the model that wrote it.
- `evidence/lemma_doubts.tsv`: words whose lemma in dante-corpus does not fit them (see below).
- `corrections/`: what the review changed. For an entity an empty cell keeps the draft; for a word the rows replace all its senses.
- `entity_evidence.tsv`: every Japanese name against the names in the tables, with the reason where it departs from them.

## Conventions

- Japanese names follow `../translations/ja/en-*/PROPER_NAMES.tsv` and [../translations/PLAN.md](../translations/PLAN.md), extended where the entity is more definite than the name in the text (シャルル2世・ダンジュー for シャルル). A name the tables use only for something else in the same verse is not taken over.
- `false_friend:` gives the modern Italian sense that would mislead.
- A verb has exactly one `verb:` class for each sense.

## Lemmas that do not fit

Where the lemma of dante-corpus is not that of the word in the verse, the gloss explains the word in the verse and names its form: `mela` "honey (the form “mele”)". These are in `evidence/lemma_doubts.tsv`. When dante-corpus corrects a lemma, `make check` reports the row as no longer matching.
