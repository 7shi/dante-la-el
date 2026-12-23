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

More were found in stage 2 and with the `false_friend` words, and corrected:

| Verse | Was | Now |
|---|---|---|
| *Purg.* 31:45 *le serene* | `sereno`, adjective | `serena`, noun |
| *Inf.* 12:93 *a provo* | `prova`, noun | `provo`, adverb |
| *Par.* 28:77 *di maggio a più* | `maggio`, noun | `maggiore`, adjective |
| *Inf.* 23:54 *sospetto* | adjective | noun |
| *Inf.* 9:43 *le meschine* | `meschino`, adjective | `meschina`, noun |
| *Inf.* 11:11, *Purg.* 19:23, *Par.* 17:11 *ausi*, *ausa* | `osare` | `ausare` |
| *Inf.* 31:110 *la dotta* | `dotto`, adjective | `dotta`, noun |
| *Inf.* 15:65 *lazzi sorbi* | `lazzo`, noun | `lazzo`, adjective |
| *Par.* 3:61 *festino* | `festino`, noun | `festino`, adjective |
| *Purg.* 14:113 *gita se n'è* | `gita`, noun | `gire`, verb |
| *Purg.* 29:82 *diviso* | `dividere` | `divisare` |
| *Purg.* 13:53 *punto* | `punto`, adverb | `pungere`, verb |
| *Purg.* 4:137 *tocco* | `tocco`, noun | `toccare`, verb |
| *Purg.* 9:113 *punton* | `punto` | `puntone` |
| *Inf.* 32:24 *sembiante* | adjective | noun |
| *Purg.* 22:36 *lunari* | adjective | noun |
| *Purg.* 22:81 *usata* | `usato`, adjective | `usata`, noun |
| *Purg.* 32:54 *lasca* | `lasco`, adjective | `lasca`, noun |
| *incontro a*, 9 places | noun | adverb |
| *Inf.* 5:1, 7:41, 25:76, *Purg.* 9:94, 14:66, 29:145, *Par.* 26:100 *primaio*, *primaia* | `primario` | `primaio` |

The counts in this file are those before the corrections. After them there are 6,547 words and 1,257 entities. The words `sene`, `provo`, `meschina`, `ausare`, `dotta`, and `lazzo` as an adjective, `divisare`, `puntone`, `lunare`, `usata`, and `lasca` as nouns, the four new entities, and `Veronica` have no usable draft and are to be drafted too; the adjectives `sospetto` and `meschino`, the nouns `lazzo`, `festino`, and `gita`, and `primario` are gone.

`false_friend` differs widely between the two: 270 words have it in both, 279 in only one. It was first required only where both give it; now each is judged by itself ([below](#whether-a-false_friend-is-right)).

## Stage 2: what was drafted again

[2-redo/](2-redo/): done on 2026-12-23. claude-opus-5-6 judged all 859 entries of mistral-5-nano itself, in the session that prepared the tables; there was no outside reviewer and no second reading.

| Verdict | Words that were wrong | Words without `false_friend` | Entities |
|---|---:|---:|---:|
| `redo`: the new draft is used | 122 | 252 | 129 |
| `open`: the draft of muse-glimmer is used after all | 0 | 140 | 0 |
| `none`: neither will do | 94 | 58 | 64 |
| All | 216 | 450 | 193 |

- `*.tsv`: what was judged, with the verses, both open drafts, and the reference. `*-judged.tsv`: the same with the verdicts, and a reason for each `none`. `required`, `yes` where the reference and the first draft both have a `false_friend`, is no longer used (see below).
- The senses decide, not the `false_friend`. 96 words were first put aside for lacking a required one; their senses were judged after the next stage.
- Stage 1 had left the 450 words out, so their senses were compared here for the first time. Where both drafts will do, the better one is used.
- `added-words.tsv`: words that stage 1 had passed and that turned out later to lack a sense (`diverso`).

`scripts/review.py settle` checks the answers and writes what is still open to `evidence/unsettled-words.tsv` (160: the 152, the seven words that the reference lacks a sense of, and `diverso`) and `evidence/unsettled-entities.tsv` (64). When the evidence is made again from the corrected annotations, it adds the entries without a draft.

## Whether a `false_friend` is right

[false-friend/](false-friend/): done on 2026-12-23. That two commercial drafts agree does not make a `false_friend` right, and those of mistral-5-nano were only compared with the reference. So all 611 words to which any of the four drafts gives one are judged by the verses and by modern Italian. It is needed for a sense if

1. the value is a main sense of the word in Italian today, not a rare one and not that of an English word that looks alike;
2. a reader who takes the word in that sense misreads the verse, not just a nuance;
3. the value is not already what the gloss of that sense says.

`words.tsv` gives the senses of the open draft in use (244 of mistral-5-nano, 228 of muse-glimmer), or of the reference for the 139 words that are still open, and all the values without saying whose they are. The verdict is `yes` with the senses and all the values that are right (`1a, 3a`), `value` with the senses if one is needed but none of the values is right, or `no`. The result replaces the rule that a `false_friend` is required where the reference and the first draft both have one. Only a value of an open model goes into the tables.

| Verdict | Words |
|---|---:|
| `yes` | 476 |
| `no` | 132 |
| `value` | 3 |

- `words-judged-original.tsv`: the answers of claude-opus-5-6 on Claude Duet. `words-judged.tsv`: the same after claude-opus-5-6 read all the rows again. It changed one: `mora` keeps only "blackberry", since "delay" is a legal term.
- An old form or spelling of a word that is still in use is judged by the sense of that word today: `strupo`, `labbia`, `noiare`, `dimane`. A value that belongs to another word is not right: "beach" is `spiaggia`, not `piaggia`.
- Of the 268 words where both commercial drafts have one, 13 did not need it by the answers of the reviewer.
- For 197 of the words whose senses are settled, no open draft has a right value: `evidence/unsettled-false-friends.tsv`. They need only the main modern sense of the word, not a new draft.

This does not find the words that no draft marked.

## The other words against both drafts

[senses/](senses/). The filter that chose the 682 words for the [check of the reference](#the-reference-against-the-first-draft) lets too much through: of the 5,453 words that it left out, 1,834 are said the same way in both drafts, but in 333 of the others the number of senses differs, and in 74 the first draft has more. Since stage 1 measured muse-glimmer by the reference only, a sense that the reference lacks went unnoticed there too.

So the remaining words are judged once more, and this time the verdict is on the open draft that is used. `words.tsv` has the 3,524 words that are settled so far and that the two commercial drafts say differently: `entry` is the open draft, `other1` the reference, and `other2` the first draft, all without their names. The verdicts are `ok`, `wrong`, and `lacks`, as before. `false_friend` and the other flags are not shown.

The 412 words that the first draft does not have are not in it: they were only compared with the reference.

Result, in `words-judged.tsv`: 3,466 ok, 49 lack a sense, 9 wrong. The reviewer read about 1,000 rows twice (names, rows where another entry has a further sense, doubtful ones); the other 2,500 or so were read once. It had the verses only.

The 58 entries were then compared with the editions (`scripts/witnesses.py`), which bear out every one: *rotta* at *Inf.* 5:55 is "dedita aperte" for Serravalle, and *la sorte* at *Inf.* 20:93 "augurium". Of the 20 rows that the reviewer passed with doubts, 4 do not hold against the editions; they are in `editions.tsv`, each with its reason. The verdicts on `dividere` and `punto` came from wrong lemmas in dante-corpus, which are corrected.

Of the settled words that occur once, 563 have a gloss that shares no word with the printed English of the verse. They were read beside it, the doubtful ones also with Serravalle: 9 are wrong (*gesta* at *Inf.* 31:17 is "brigata paladinorum", not a deed), and a sense of `osare` belongs to `ausare`. These are in `editions.tsv` too, and `review.py settle` lists all of them as open.
