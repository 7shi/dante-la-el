# Review of the glossary drafts

How the drafts of the open models were compared with a reference, stage by stage. Everything a stage was given and everything it answered is kept here; the drafts themselves are in [../evidence/](../evidence/). The choice of the models is in [../trial/README.md](../trial/README.md).

No person has reviewed the glosses. All verdicts are by claude-opus-5-6.

**Not all of this is the glossary.** The drafts and the texts of gpt-6.3-astra and claude-opus-5-6 are a record of the comparison. They do not go into the tables, nor into the prompt of a model that writes for the tables: only the names of the entries to be drafted again go on.

## The drafts

| Files in `evidence/` | Model | Words | Entities |
|---|---|---:|---:|
| `*-draft.jsonl` | the first draft, 2026-12-22: claude-opus-5-6 (4,596 words, 945 entities) and gpt-6.3-astra (2,640 and 315) | 7,236 | 1,260 |
| `*-open.jsonl` | `openrouter:meta/muse-glimmer-1.5` | 6,547 | 1,250 |
| `*-reference.jsonl` | `gpt-6.3-astra` | 6,547 | 1,253 |
| `*-redo.jsonl` | `openrouter:mistralai/mistral-5-nano`, reasoning effort `high` | 666 | 193 |

Each has a `.calls.jsonl` with the tokens, the seconds, and the rejected answers of every call, except the first draft. The first draft was made before dante-corpus corrected many lemmas, and its prompts also had the commentaries of `../grammar/en/`. 6,135 of the present 6,547 words and all 1,253 entities are in it.

## Stage 1: the open draft against the reference

[1-open/](1-open/): done on 2026-12-23. The reference is taken as correct, and the question is what is wrong in the draft of muse-glimmer.

| | Words | Entities |
|---|---:|---:|
| In both drafts | 6,547 | 1,250 |
| Left out: the reference has a `false_friend`, the draft none | 450 | – |
| Left out: both say the same | 1,215 | 2 |
| Judged | 4,882 | 1,248 |
| Wrong, by the reviewer | 128 | 183 |
| Wrong, added afterwards | 88 | 7 |

- `words.tsv`, `entities.tsv`: what was asked. `*-prompt.md`: the instructions, in Japanese, as they were given; the paths in them are those of the place where the reviewer worked.
- `*-judged-original.tsv`: the answers of the reviewer, claude-opus-5-6 on Claude Duet.
- `*-judged.tsv`: the same with the additions of a second reading by claude-opus-5-6. It read about 75 of the entities that had passed, about 270 of the words, and all the 424 words whose draft shares no word with the reference. Some missing senses probably remain among the others.

To be drafted again: 666 words (`evidence/redo-words.tsv`: 128 + 88 wrong, 450 without their `false_friend`) and 193 entities (`evidence/redo-entities.tsv`: 183 + 7 wrong, 3 that muse-glimmer had left unanswered).

## The reference against the first draft

[reference/](reference/): done on 2026-12-23. Stage 1 took the reference as correct, but it has errors of its own. Most of the first draft is by another model, so the places where the two differ show where to look. Neither is taken as correct.

| | Words | Entities |
|---|---:|---:|
| In both | 6,135 | 1,253 |
| Judged | 682 | 1,212 |
| `wrong` | 0 | 6 |
| `lacks` | 7 | – |

- Words: those where a sense of one shares no word with any sense of the other. It is a rough filter that also lets through synonyms, and it does not see two senses that differ but share a word. Entities: all that are not described in the same words.
- `entry` is the reference and `other` the first draft. The reviewer is not told which is which. The verdict is on `entry` only: `ok`, `wrong`, or `lacks` for a sense that is missing.
- `*-judged.tsv`: the answers of claude-opus-5-6 on Claude Duet, unchanged. claude-opus-5-6 read 76 rows of each table again and found nothing to change.
- The drafts are not changed. What is wrong in the reference stays recorded here and counts in stage 2; an entry of stage 1 that was judged by an error of the reference is judged again.

The senses missing in the reference are missing in the draft of muse-glimmer too, so stage 1 could not see them. These seven words are to be drafted again: `sì` "until" (*Inf.* 19:44), `tempo` in *per tempo* "early", `tornare` "to turn into" (*Inf.* 26:136), `no` "lest" (*Inf.* 3:80), `savio` the river Savio (*Inf.* 27:52), `procedere` "to go before" (*Purg.* 9:52), `gioco` "joy, bliss" (*Par.* 20:117).

The wrong entities, and four places where the word had the wrong lemma, came from the annotations of dante-corpus, which were corrected:

| Verse | Was | Now |
|---|---|---|
| *Par.* 2:71 *for ch'uno* | `forse` | `fuori` |
| *Par.* 31:59, 31:94 *sene* | `seno` | `sene` |
| *Purg.* 23:4 *Figliuole* | `figliuola` | `figliuolo` |
| *Par.* 6:58 *Reno* | Reno, the river of Bologna | Reno (Germania), the Rhine |
| *Inf.* 19:85 *Iasón* | Giasone, the Argonaut | Giasone (sommo sacerdote), of Maccabees |
| *Par.* 27:84 *Europa* | Europa, the continent | Europa (figlia di Agenore) |
| *Purg.* 13:153 *la Diana* | Diana, the goddess | Diana (fiume sotterraneo), at Siena |
| *Purg.* 26:21 *Indo* | Indo, the river | Indiani |
| *Par.* 31:104 *la Veronica* | a person | the cloth (category `OTHER`) |

The counts in this file are those before the corrections. After them there are 6,548 words and 1,257 entities. The word `sene`, the four new entities, and `Veronica` have no usable draft and are to be drafted too.

`false_friend` differs widely between the two: 270 words have it in both, 279 in only one. **It is required only where both give it.** The 412 words that the first draft does not have cannot be compared, so it is not required there.

## Stage 2: what was drafted again

[2-redo/](2-redo/): done on 2026-12-23. claude-opus-5-6 judged all 859 entries of mistral-5-nano itself, in the session that prepared the tables; there was no outside reviewer and no second reading.

| Verdict | Words that were wrong | Words without `false_friend` | Entities |
|---|---:|---:|---:|
| `redo`: the new draft is used | 122 | 228 | 129 |
| `open`: the draft of muse-glimmer is used after all | 0 | 93 | 0 |
| `none`: neither will do | 94 | 129 | 64 |
| All | 216 | 450 | 193 |

- `*.tsv`: what was judged, with the verses, both open drafts, and the reference. `required` is `yes` where the reference and the first draft both have a `false_friend`. `*-judged.tsv`: the same with the verdicts, and a reason for each `none`.
- A word whose `false_friend` is not required and that got none keeps the draft of muse-glimmer, which stage 1 had passed, unless the new one is better.
- Of the 129 words in the second column, 96 only lack the `false_friend` that is required ("no false friend"); their senses were not judged. In the other 33 a sense is wrong or missing, or the `false_friend` is, for example an English word that looks alike (`bronco` "wild horse").
- Three of them lack a sense in both drafts that stage 1 had missed: `cessare`, `oltraggio`, `soggiogare`.

`scripts/review.py settle` checks the answers and writes what is still open to `evidence/unsettled-words.tsv` (230: the 223 and the seven words above) and `evidence/unsettled-entities.tsv` (64). When the evidence is made again from the corrected annotations, it adds the entries without a draft.
