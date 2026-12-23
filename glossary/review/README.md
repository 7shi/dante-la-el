# Review of the glossary drafts

Which draft of the open models is used for each entry, and which entries are still open. Only the state that holds now is kept here; the tables of the single stages are in the history of the repository, up to commit `c7c5ff38`.

All verdicts are by claude-opus-5-6.

## Why the editions decide

The work began with the expectation that writing down what a language model understands of the poem would give a mostly correct glossary. Mostly it does, but not reliably: a model interprets ad hoc, and even the same model wavers from one answer to the next. So the interpretation has to be settled by philology, from the editions of this repository.

- **Agreement of drafts proves nothing.** The models draw on similar knowledge and overlook the same things: "early" for *per tempo* and "joy" for *gioco* (*Par.* 20:117) were in none of the first drafts, open or commercial. More models show where the answers waver, not what all of them miss.
- **The errors are plausible.** For *gesta* (*Inf.* 31:17) muse-glimmer has "deed", which is natural for the word by itself. That it is a company of warriors here is what Serravalle says: "brigatam paladinorum".
- **The drafts are still of use.** Of 563 glosses of words that occur once and share no word with the printed English, 9 were wrong. The models draft widely and show the doubtful places; the editions decide those.

This has limits of its own:

- **The editions differ too.** *Elitropia* is a stone for the Temple Classics and Carlyle, a herb for Serravalle. There it matters more to say which one is followed than to declare one correct.
- **The one who reads the editions is a model as well**, and can misread them. But a verdict that names its verse and its edition can be checked by a person later. That is the main gain: a wavering interpretation becomes a claim that can be verified.
- **Not everything has been compared**: see [What is used](#what-is-used).

## The drafts

| Files in `../evidence/` | Model | Words | Entities |
|---|---|---:|---:|
| `*-open.jsonl` | `openrouter:meta/muse-glimmer-1.5` | 6,547 | 1,250 |
| `*-redo.jsonl` | `openrouter:mistralai/mistral-5-nano`, reasoning effort `high`: what was wrong in the first, or lacked a `false_friend` | 666 | 193 |
| `*-glimmer.jsonl`, `*-nano.jsonl` | the same two models, for what was still open, with the editions in the prompt | 236 each | 69 each |
| `*-reference.jsonl` | commercial models, for comparison only | 6,537 | 1,253 |

The drafts and verdicts also have 563 names that were nouns in dante-corpus until 2026-12-24; `settle` passes over them.

Each open draft has a `.calls.jsonl` with the tokens, the seconds, and the rejected answers of every call.

**The reference is not the glossary.** Nothing of it, and nothing that the reviewer wrote, goes into the tables or into the prompt of a model that writes for them; only the names of the entries to be drafted again go on.

It is one draft made of two: that of gpt-6.3-astra of 2026-12-23, with what the draft of 2026-12-22 (claude-opus-5-6 and gpt-6.3-astra) had better. `model` names both where an entry has senses of both.

- The two were compared where they differ, by the verses, and the doubtful places with the editions. From the older one come a sense of `sì`, `tornare`, `no`, `savio`, `procedere`, and `quando`, and the entries `rocco`, `gesta`, `ausare`, and `Veronica`.
- `osare` has lost the sense that belongs to `ausare`.
- It is no standard of correctness: `tempo` in *per tempo* "early" and `gioco` "joy" are in neither draft. Ten words and four entities that dante-corpus has gained since are not in it.

## What is used

`scripts/review.py settle` reads the following and writes `../evidence/settled-*.tsv`, `unsettled-*.tsv`, and `false-friends.tsv`: all 5,995 words and all 1,257 entities are settled.

- [2-redo/](2-redo/): the verdicts on the 859 entries that mistral-5-nano drafted. `redo` is its draft (374 words, 129 entities), `open` that of muse-glimmer after all (140 words), and `none` neither (152 words, 64 entities).
- [faulty-words.tsv](faulty-words.tsv): 68 words whose draft in use lacks a sense (51) or is wrong (17), each with the reason. They come from the comparison with the reference, judged by the verses, and from the editions (`scripts/witnesses.py`), which bear out all that the comparison had found. A word found later is added here.
- [../corrections/](../corrections/): the 236 words and 69 entities for which neither draft would do, or which had none. claude-opus-5-6 set the drafts of both models beside the verse, the Temple Classics, Carlyle, and Serravalle, and took the senses that these bear out, often some from each; where no draft had the sense, it took the words of the printed English. 232 words and all the entities were settled so. Nobody has read this a second time. Some of those English words are old (*pelf*, *caitiff*, *pinfold*). Later the table got 50 settled words that lacked a sense in some verse: they keep the senses of the draft, and the missing one is in the words of the printed English.
- [flags.tsv](flags.tsv): 944 flags to drop and 100 to add, judged once by claude-opus-5-6. The first draft of muse-glimmer-1.5 gave `archaic`, `poetic`, and `latinism` to many plain words of today (*pioggia*, *bosco*, *materia*). The rules:
  - `archaic`, only for a word or sense that is out of use today, and `poetic`, only for the language of literature: a flag on which the commercial draft agrees was kept without a closer look; the others were judged one by one, and so were 86 words without `archaic` where another open draft and the commercial one have it.
  - `latinism`: Latin itself, learned words that are not in everyday use, and Latin senses (*agosto*, venerable). Not a common word that merely comes from Latin.
  - `realm_term`: the structure of the three realms and the names of their parts and rivers; not the orders of angels, nor any word for a place.
  - `gallicism`: words taken from French or Provençal, and the Provençal verses of *Purg.* 26 themselves. Not a word for a people or land (*guasco*), nor one that Italian has from elsewhere (*tregua*). The editions hardly give etymologies, so this flag rests on the judge's knowledge.
- [false-friend/](false-friend/): which senses need a `false_friend`, below.

Of the settled words that occur once, 563 have a gloss that shares no word with the printed English of the verse. All were read beside it, the doubtful ones also with Serravalle; the wrong ones are in `faulty-words.tsv`. The words that occur more often were compared where the gloss shares no word with the printed English of a verse: 50 lacked a sense, which `../corrections/` now has. A sense missing in a verse whose English has a word of the gloss by chance is not found this way, and `essere` and `avere` were not looked at closely.

## Whether a `false_friend` is right

That two drafts agree does not make a `false_friend` right. So all 611 words to which any draft gave one were judged by the verses and by modern Italian. It is needed for a sense if

1. the value is a main sense of the word in Italian today, not a rare one and not that of an English word that looks alike;
2. a reader who takes the word in that sense misreads the verse, not just a nuance;
3. the value is not already what the gloss of that sense says.

`words.tsv` gives the senses of the open draft in use (244 of mistral-5-nano, 228 of muse-glimmer), or of the reference for the 139 words that were open then, and all the values without saying whose they are. The verdict is `yes` with the senses and all the values that are right (`1a, 3a`), `value` with the senses if one is needed but none of the values is right, or `no`. Only a value of an open model goes into the tables.

| Verdict | Words |
|---|---:|
| `yes` | 476 |
| `no` | 132 |
| `value` | 3 |

- `words-judged.tsv` has the answers, `words-prompt.md` the instructions in Japanese. `senses.tsv` has the numbers of the senses where another draft is used now than was judged.
- An old form or spelling of a word that is still in use is judged by the sense of that word today: `strupo`, `labbia`, `noiare`, `dimane`. A value that belongs to another word is not right: "beach" is `spiaggia`, not `piaggia`.
- Where no draft had a right value, both open models were asked for the present-day sense of the word. An answer that means the same as a value judged right is taken over by `values.tsv`. An empty value there gives the flag up: neither model knew the sense of today (12 words, such as *tosto* and *vizzo*). The words of `../corrections/` were asked in the same way, and the value stands there: 68 have one, and 5 lost the flag, since no answer was right (`brigare`, `strupo`, `villano`) or the sense of today fits too (`pulito`, `ermafrodito`).
- The value is the sense of today that misleads, not one in the poem: `focile` is the steel that strikes fire, and “shotgun” what a reader of today thinks of.

This does not find the words that no draft marked.

## Corrections in dante-corpus

Some entries were wrong because of the annotations of dante-corpus, which were corrected:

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
