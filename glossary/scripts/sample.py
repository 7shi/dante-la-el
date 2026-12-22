"""
Draw the sample of the trial, the same words and entities for every model:
trial/words.tsv and trial/entities.tsv.

The words come in groups, each a kind of difficulty. The old draft is used only
to find words with several senses, misleading modern senses, or a term of the
realms; nothing it says goes into the sample. The draw has a fixed seed, so it
is the same as long as the annotations, variants.tsv, and the draft are.
"""

import random
from collections import Counter

import build_entities
import build_lexicon
import llm
from sources import GLOSSARY, read_tsv, warnings, write_tsv

TRIAL = GLOSSARY / "trial"
SEED = 1321
# In each group the parts of speech take turns, as long as there are any left
TURNS = ("noun", "verb", "adjective", "noun", "verb", "adverb")
# Not to be drawn: the lemma in dante-corpus seems wrong (imbolare, Provençal voler)
DOUBTFUL = {("imbolire", "verb"), ("voller", "verb")}


def draw(rng, pool: list[tuple], size: int, taken: set) -> list[tuple]:
    by_pos = {pos: [key for key in pool if key[1] == pos and key not in taken] for pos in dict.fromkeys(TURNS)}
    for keys in by_pos.values():
        rng.shuffle(keys)
    chosen: list[tuple] = []
    turn = 0
    while len(chosen) < size and any(by_pos.values()):
        if keys := by_pos[TURNS[turn % len(TURNS)]]:
            chosen.append(keys.pop())
        turn += 1
    taken.update(chosen)
    return chosen


def words(rng) -> list[tuple]:
    entries, draft = build_lexicon.load(), llm.read_draft(build_lexicon.DRAFT)
    count = {key: int(entry["count"]) for key, entry in entries.items()}
    # names have a table of their own
    common = [key for key in entries if key[0].islower() and key not in DOUBTFUL]
    old = {key: draft[key]["senses"] for key in common if key in draft}

    def flagged(name):
        return [key for key, senses in old.items()
                if any(flag.partition(":")[0] == name for sense in senses for flag in sense["flags"])]

    varied = {tuple(lemma.removesuffix(")").rsplit(" (", 1)) for row in read_tsv(GLOSSARY / "variants.tsv")
              if row["english"] and row["corpus_lemmas"] for lemma in row["corpus_lemmas"].split(", ")}
    groups = [
        # so few places that the verse of the variant is always shown
        ("variant", 15, [key for key in common if key in varied and count[key] <= 4]),
        ("no draft", 15, [key for key in common if key not in draft]),
        ("realm term", 3, flagged("realm_term")),
        ("false friend", 15, flagged("false_friend")),
        ("several senses", 20, [key for key, senses in old.items() if count[key] >= 5 and len(senses) >= 3]),
        ("frequent", 7, [key for key in common if count[key] >= 5]),
        ("two to four", 8, [key for key in common if 2 <= count[key] <= 4]),
        ("once", 17, [key for key in common if count[key] == 1]),
    ]
    taken: set = set()
    rows = [(*key, count[key], name) for name, size, pool in groups for key in draw(rng, pool, size, taken)]
    order = {key: i for i, key in enumerate(entries)}
    return sorted(rows, key=lambda row: order[row[:2]])


def entities(rng) -> list[tuple]:
    entries = build_entities.load()
    homographs = {name for name, n in Counter(key[0].split(" (")[0] for key in entries).items() if n > 1}
    pools = [("variant", 2, [key for key, e in entries.items() if len(e["list"]) <= 4
                             and any(place in warnings() for place in e["list"])]),
             ("homograph", 2, [key for key in entries if key[0].split(" (")[0] in homographs]),
             ("person", 2, [key for key in entries if key[1] == "PERSON"]),
             ("other", 4, [key for key in entries if key[1] != "PERSON"])]
    taken: set = set()
    rows = []
    for name, size, pool in pools:
        for key in rng.sample([key for key in pool if key not in taken], size):
            taken.add(key)
            rows.append((*key, entries[key]["count"], name))
    order = {key: i for i, key in enumerate(entries)}
    return sorted(rows, key=lambda row: order[row[:2]])


def main():
    for name, columns, rows in (
            ("words.tsv", ("lemma", "pos", "count", "group"), words(random.Random(SEED))),
            ("entities.tsv", ("canonical", "category", "count", "group"), entities(random.Random(SEED)))):
        write_tsv(TRIAL / name, columns, rows)
        print(f"{name}: {len(rows)}; {dict(Counter(row[3] for row in rows))}; {dict(Counter(row[1] for row in rows))}")


if __name__ == "__main__":
    main()
