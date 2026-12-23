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

[reference/](reference/): **the tables are ready, not judged yet.** Stage 1 took the reference as correct, but it has errors of its own. Most of the first draft is by another model, so the places where the two differ show where to look. Neither is taken as correct.

| | Words | Entities |
|---|---:|---:|
| In both | 6,135 | 1,253 |
| To be judged | 682 | 1,212 |

- Words: those where a sense of one shares no word with any sense of the other. It is a rough filter that also lets through synonyms, and it does not see two senses that differ but share a word. Entities: all that are not described in the same words.
- `entry` is the reference and `other` the first draft. The reviewer is not told which is which. The verdict is on `entry` only: `ok`, `wrong`, or `lacks` for a sense that is missing.
- The drafts are not changed. What is wrong in the reference stays recorded here and counts in stage 2; an entry of stage 1 that was judged by an error of the reference is judged again.

`false_friend` differs widely between the two: 270 words have it in both, 279 in only one. **It is required only where both give it.** The 412 words that the first draft does not have cannot be compared, so it is not required there.

## Stage 2: what was drafted again

Not done yet. claude-opus-5-6 judges all 859 entries of mistral-5-nano against the reference as corrected above, and the result divides them into settled and open entries. In a first reading, about 78 of the 216 wrong words and 50 of the 193 entities were still wrong, and 190 of the 451 words with a `false_friend` in the reference had none; by the rule above, 96 of these 190 still need it.
