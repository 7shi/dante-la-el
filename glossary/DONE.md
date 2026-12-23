# Done

**The result is a draft for reference only.** It was written by commercial models and will not be used as it is; no person has reviewed it (see [Review](#4-review)). What came after it is recorded in [trial/README.md](trial/README.md), the choice of open models, and [review/README.md](review/README.md), their drafts and the review.

The steps of [PLAN.md](PLAN.md), done on 2026-12-22.

## 1. Harvest

`harvest.py` lists exactly what `dante_corpus.glossary` gives: 1,254 entities, 7,206 (lemma, part of speech) pairs, 68 `FOREIGN` tokens. `variants.tsv` has 369 differences in 340 verses: 280 against Oelsner (all three canticles), 89 against Carlyle (*Inferno*). The example of *Inf.* 1:48 in the plan had the two readings the wrong way round and is corrected: dante-corpus has *tremesse*, Oelsner *temesse*.

## 2. Entities

867 entities had one Japanese name in the tables at their verses, 98 several, 289 none. The English, the Japanese, and the gloss were drafted from the verses, the facing English, and the printed notes: 315 by gpt-6.3-astra, then 939 by claude-opus-5-6.

## 3. Foreign passages and lexicon

The 69 passages were glossed by claude-opus-5-6: the 68 tokens, and *Inf.* 7:1 and others without the flag. Of the 7,206 pairs, 2,640 were drafted by gpt-6.3-astra and 4,566 by claude-opus-5-6; the plan was one model through llm7shi, but its usage limit was reached. The evidence and the checks were the same for both.

## 4. Review

By claude-opus-5-6 only.

- Read: all entities; all 482 rows with `false_friend`; all rows with `realm_term`; the rare words in the verses of `variants.tsv`, all of which follow dante-corpus; 110 rare words drawn at random from those of gpt-6.3-astra.
- Not done: the other senses were not read a second time, and the dates of persons were not looked up in a reference work.
- Corrected: 29 entities and 6 words (`corrections/`).
- `make check`: 0 errors, 0 pending.

## 5. Copy to dante-corpus

Not done: dante-corpus has no glossary yet. A copy made there on 2026-12-22 was taken out again before it was pushed.

## 6. Corrections in dante-corpus

These stand whether or not the glossary is used.

The annotations of dante-corpus were corrected where the glossary had shown a wrong lemma or name, and the tables here were made again. The counts are now 1,253 entities, 7,170 pairs, and 8,804 senses; the numbers above are those of the first version.

- 75 words: the 71 senses whose lemma did not fit (`mele` under `mela`, `far` under `falco`), with their part of speech and syntax where these were wrong too. At *Par.* 11:123 only the number of *merce* was wrong.
- 14 words of the same kind found on the way, such as *gio* (*Inf.* 20:60) under `godere` and *tòrre* (*Inf.* 10:92) as a tower. Other words were not searched for this.
- One name for one entity: `Venedico Caccianemico`, `Tegghiaio Aldobrandi`, `Carlo I d'Angiò` (*Par.* 8:72), `Guelfi Bianchi`, `Commedia`.
- Separate names: `Eliseo (fratello di Cacciaguida)`, `Filippi (re di Francia)` and `Filippi (famiglia fiorentina)`, `Greci (famiglia fiorentina)`, `Bonifazio dei Fieschi` (*Purg.* 24:29). *Gentili* at *Purg.* 6:110, the nobles, is no longer a name.
- 30 words and 6 entities were glossed anew by claude-opus-5-6; the senses left without a place were removed in `corrections/lexicon.tsv`.
