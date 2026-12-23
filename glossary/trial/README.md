# Trial of models for the glossary

Which open model should write the glossary? Five models glossed the same sample on 2026-12-23, and two of them were chosen.

## Why an open model

The first draft (2026-12-22) was written by gpt-6.3-astra and claude-opus-5-6. The terms of commercial models restrict the use of their output, which does not go with [CC0](../../LICENSE). It is kept for comparison only.

## Sample

[words.tsv](words.tsv) has 100 words and [entities.tsv](entities.tsv) 10 entities, drawn by `scripts/sample.py`, each with the group it was drawn for: words with several senses, false friends, terms of the three realms, words at verses where the editions differ, rare words, names that are also something else.

All models had the same prompts: the verses, the annotations of dante-corpus, the printed English with its notes, a warning where that English follows another Italian text, and Serravalle's Latin. No model saw the old draft or the answers of another. An answer that fails the checks (exactly one `verb:` class for each sense of a verb, known flags, …) is asked for again, up to three times in all.

## Results

The answers and the record of the calls are in [results/](results/), one directory for each model. [results/compare.md](results/compare.md) sets all the answers side by side, with the old draft for reference.

| | mistral-5-nano | muse-glimmer-1.5 | qwen4-35b-a3b | gemma-4-31b-it | strata iq3_s, no reasoning |
|---|---:|---:|---:|---:|---:|
| Words answered, of 100 | 100 | 100 | 100 | 100 | 85 |
| Entities answered, of 10 | 10 | 10 | 10 | 10 | 10 |
| Answers rejected | 0 | 0 | 34 | 1 | 63 |
| Clear errors of sense | 1 | 1 | 5 | 7 | not counted |
| Senses with `false_friend` | 23 | 0 | 4 | 0 | 0 |
| Senses with `archaic` | 48 | 7 | 26 | 5 | 3 |
| Output tokens | 191,019 | 15,317 | 65,985 | 5,353 | 7,814 |
| of these, reasoning | 97% | 75% | 90% | 0 | 0 |
| Seconds, all calls | 751 | 188 | 358 | 306 | 193 |

The errors of sense were counted by claude-opus-5-6, which read all 110 entries against the verses; the first reading was without the names of the models. The seconds depend on the provider as well as on the model.

- **mistral-5-nano**: the most exact, and the only one that finds false friends reliably (`sortire`, `decidere`, `rubinetto`). It gives `archaic` too often, adds a few senses that are not needed, and has `inleiare` wrong. It uses about twelve times the output tokens of muse-glimmer.
- **muse-glimmer-1.5**: concise and steady, and not misled by the printed English at `istra` and `tuttora`. It has `scalappiare` wrong, never gives `false_friend`, and hardly gives `archaic`.
- **qwen4-35b-a3b**: `sabaoth` as "Sabbaths"; `istra`, `tuttora`, `mirrare`, and `galeotto` are wrong too. 16 answers were missing at first.
- **gemma-4-31b-it**: keeps to the format but follows the printed English into errors (`fonda` "forest", `ringhiare` "grin", `soverchio` "covering").
- **strata iq3_s**: could not keep to one class for each verb; 15 words were left after three attempts. It ran without reasoning, so this does not show what the model can do.

The entities needed a review with every model. *Tebaldo* is Theobald II of Navarre, whom only qwen recognized, and three models had the order of the heavens wrong at *Mercurio*.

## Decision

- `openrouter:meta/muse-glimmer-1.5` writes the text of the whole glossary.
- `openrouter:mistralai/mistral-5-nano` writes again what the first gets wrong.

To find what is wrong, a commercial model drafts the whole glossary as a reference; its text is not used. What came of it is in [../review/README.md](../review/README.md).

## Limits

100 words, each asked once, are few. The difference between the first two may be chance; the distance to the others is clear. The whole run showed what the sample had not: mistral-5-nano gives no `false_friend` for many words, and is weak on facts about persons and places.
