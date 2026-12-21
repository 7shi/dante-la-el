# Done

The steps of [PLAN.md](PLAN.md), done on 2026-12-22.

## 1. Harvest

`harvest.py` lists exactly what `dante_corpus.glossary` gives: 1,254 entities, 7,206 (lemma, part of speech) pairs, 68 `FOREIGN` tokens. `variants.tsv` has 369 differences in 340 verses: 280 against Oelsner (all three canticles), 89 against Carlyle (*Inferno*). The example of *Inf.* 1:48 in the plan had the two readings the wrong way round and is corrected: dante-corpus has *tremesse*, Oelsner *temesse*.

## 2. Entities

867 entities had one Japanese name in the tables at their verses, 98 several, 289 none. The English, the Japanese, and the gloss were drafted from the verses, the facing English, and the printed notes: 315 by gpt-6.3-astra, then 939 by claude-opus-5-6.

## 3. Foreign passages and lexicon

The 69 passages were glossed by hand: the 68 tokens, and *Inf.* 7:1 and others without the flag. Of the 7,206 pairs, 2,640 were drafted by gpt-6.3-astra and 4,566 by claude-opus-5-6; the plan was one model through llm7shi, but its usage limit was reached. The evidence and the checks were the same for both.

## 4. Review

- Read: all entities; all 482 rows with `false_friend`; all rows with `realm_term`; the rare words in the verses of `variants.tsv`, all of which follow dante-corpus; 110 rare words drawn at random from those of gpt-6.3-astra.
- Not done: the other senses were not read a second time, and the dates of persons were not looked up in a reference work.
- Corrected: 29 entities and 6 words (`corrections/`).
- `make check`: 0 errors, 0 pending.

## Points for dante-corpus

- 71 senses of words whose lemma does not fit: `evidence/lemma_doubts.tsv`. A few of these are only forms entered as their own lemma (`eravamo`, `fui`).
- One person or group under two canonical names: `Caccianemico` / `Venedico`, `Tegghiaio` / `Tegghiaio Aldobrandi`, `Carlo` / `Carlo I d'Angiò`, `Bianchi` / `Guelfi Bianchi`; one work: `Commedia` / `Divina Commedia`.
- Two under one canonical name: `Eliseo` (the prophet at *Inf.* 26:34, the brother of Cacciaguida at *Par.* 15:136), `Filippi` (the kings of France at *Purg.* 20:50, the Florentine family at *Par.* 16:89), `Gentili` (nobles at *Purg.* 6:110, pagans at *Par.* 20:104).
- `Bonifacio VIII` includes *Purg.* 24:29, where Bonifazio is probably the archbishop of Ravenna, Bonifazio dei Fieschi.

## 5. Copy to dante-corpus

The three tables were copied to `../dante-corpus/resources/glossary/`; `make check` there: 100 cantos, 0 failed; glossary 0 errors.
