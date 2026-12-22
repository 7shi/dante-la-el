"""
Run the sample of the trial (trial/words.tsv, trial/entities.tsv) with one model
after another, and set the results side by side.

- run: asks one model for the words and the entities. The answers and the record
  of the calls go to tmp/glossary-trial/<model>/, with every character of the
  model name but letters, digits, `.`, `-` turned into `_`; with --no-think to
  <model>_no-think/, to be compared as a model of its own. A run that was
  interrupted or has entries left goes on when it is started again
- status: what every model has answered so far
- compare: writes compare.md, every entry with the answers of all models under
  the letters A, B, …, and key.tsv, which says what model a letter is
"""

import argparse
import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path

import build_entities
import build_lexicon
import llm
from sources import EVIDENCE, GLOSSARY, ROOT, cite, page, read_tsv, warnings, write_tsv

OUTPUT = ROOT / "tmp" / "glossary-trial"
SAMPLE = GLOSSARY / "trial"
KINDS = ("words", "entities")


def directory(model: str) -> Path:
    return OUTPUT / re.sub(r"[^A-Za-z0-9.-]", "_", model)


def run(args) -> None:
    out, label = directory(args.model), args.model
    if args.no_think:
        out, label = out.with_name(out.name + "_no-think"), label + " --no-think"
    out.mkdir(parents=True, exist_ok=True)
    name = out / "model.txt"
    if name.exists() and name.read_text().strip() != label:
        sys.exit(f"{out} holds the answers of {name.read_text().strip()}")
    name.write_text(label + "\n")
    print(f"output: {out}")

    words = build_lexicon.load()
    done = llm.read_draft(out / "words.jsonl")
    left = [key for key in llm.selected(words, SAMPLE / "words.tsv", ("lemma", "pos")) if key not in done]
    failed = llm.draft(build_lexicon.batches(words, left, sizes=args.sizes), build_lexicon.make_prompt(words),
                       build_lexicon.Answer, build_lexicon.make_problems(words), out / "words.jsonl", args)

    entities = build_entities.load()
    names = {(r["canonical"], r["category"]): r for r in read_tsv(EVIDENCE / "entity_names.tsv")}
    done = llm.read_draft(out / "entities.jsonl")
    left = [key for key in llm.selected(entities, SAMPLE / "entities.tsv", ("canonical", "category"))
            if key not in done]
    failed += llm.draft([left[i:i + args.size] for i in range(0, len(left), args.size)],
                        build_entities.make_prompt(entities, names), build_entities.Answer,
                        build_entities.problems, out / "entities.jsonl", args)
    if failed:
        sys.exit(f"{failed} entries are left; the same command asks for them again")
    print("complete")


def read_calls(path: Path) -> list[dict]:
    return [json.loads(row) for row in path.read_text().splitlines()] if path.exists() else []


def models() -> list[tuple[str, Path]]:
    """(model, directory), in an order that does not follow the names."""
    found = [(p.read_text().strip(), p.parent) for p in OUTPUT.glob("*/model.txt")]
    if not found:
        sys.exit(f"no results in {OUTPUT}")
    return sorted(found, key=lambda m: hashlib.sha256(m[0].encode()).hexdigest())


def statistics(path: Path) -> dict[str, object]:
    answers = {kind: llm.read_draft(path / f"{kind}.jsonl") for kind in KINDS}
    calls = [call for kind in KINDS for call in read_calls(path / f"{kind}.calls.jsonl")]
    rejected = [item for call in calls for item in call.get("rejected", [])]
    senses = [sense for answer in answers["words"].values() for sense in answer["senses"]]
    return {
        "words": len(answers["words"]), "entities": len(answers["entities"]),
        "calls": len(calls), "broken calls": sum("error" in call for call in calls),
        "answers rejected": len(rejected),
        "input tokens": sum(call.get("input_tokens") or 0 for call in calls),
        "output tokens": sum(call.get("output_tokens") or 0 for call in calls),
        "seconds, all calls": round(sum(call.get("seconds", 0) for call in calls)),
        "senses": len(senses),
        "words with several senses": sum(len(a["senses"]) > 1 for a in answers["words"].values()),
        **{f"flag {name}": sum(any(f.partition(":")[0] == name for f in s["flags"]) for s in senses)
           for name in build_lexicon.FLAG_ORDER if name != "verb"},
    }


def status() -> None:
    for model, path in models():
        s = statistics(path)
        print(f"{model}: {s['words']} words, {s['entities']} entities; {s['calls']} calls, "
              f"{s['broken calls']} broken, {s['answers rejected']} answers rejected; "
              f"{s['input tokens']} + {s['output tokens']} tokens, {s['seconds, all calls']} s")


def reason(problem: str) -> str:
    """A problem without the answer in it, to be counted."""
    return re.sub(r"\s*[:'\"“].*| \d+ characters.*", "", problem)


def shown(kind: str, answer: dict | None) -> list[str]:
    if answer is None:
        return ["(no answer)"]
    if kind == "entities":
        return [f"{answer['en']}: {answer['gloss']}"]
    return [f"{s['gloss_en']}" + (f" `{', '.join(s['flags'])}`" if s["flags"] else "") for s in answer["senses"]]


def compare(with_draft: bool) -> None:
    found = models()
    if len(found) > 26:
        sys.exit("more than 26 models")
    letters = [chr(ord("A") + i) for i in range(len(found))]
    write_tsv(OUTPUT / "key.tsv", ("letter", "model"), [(a, model) for a, (model, _) in zip(letters, found)])
    figures = [statistics(path) for _, path in found]
    out = ["# Trial of the glossary", "", "| | " + " | ".join(letters) + " |",
           "|---|" + "---:|" * len(letters)]
    out += [f"| {name} | " + " | ".join(str(f[name]) for f in figures) + " |" for name in figures[0]]
    out += ["", "## Reasons of rejection", ""]
    for letter, (_, path) in zip(letters, found):
        reasons = Counter(reason(problem) for kind in KINDS for call in read_calls(path / f"{kind}.calls.jsonl")
                          for item in call.get("rejected", []) for problem in item["problems"])
        out.append(f"- {letter}: " + ("; ".join(f"{r} ×{n}" for r, n in reasons.most_common()) or "none"))
    for kind, module, draft in (("words", build_lexicon, build_lexicon.DRAFT),
                                ("entities", build_entities, build_entities.DRAFT)):
        entries = module.load()
        answers = [(letter, llm.read_draft(path / f"{kind}.jsonl")) for letter, (_, path) in zip(letters, found)]
        if with_draft:
            answers.append(("old draft", llm.read_draft(draft)))
        out += ["", f"## {kind.capitalize()}"]
        for row in read_tsv(SAMPLE / f"{kind}.tsv"):
            key = tuple(row.values())[:2]
            out += ["", f"### {key[0]} ({key[1]}) ×{row['count']}, {row['group']}", ""]
            for place in build_lexicon.sample(entries[key]["list"], 4):
                out.append(f"- {cite(place)} *{page(*place[:2]).lines[place[2]]}*"
                           + "".join(f" [{w}]" for w in warnings().get(place, [])))
            out.append("")
            for letter, answer in answers:
                glosses = shown(kind, answer.get(key))
                out.append(f"- **{letter}** " + (glosses[0] if len(glosses) == 1 else
                                                 " ".join(f"({n}) {g}" for n, g in enumerate(glosses, 1))))
    path = OUTPUT / "compare.md"
    path.write_text("\n".join(out) + "\n")
    print(f"{path}: {len(found)} models; their names are in key.tsv")


def main():
    parser = argparse.ArgumentParser(description=__doc__.strip().splitlines()[0])
    modes = parser.add_subparsers(dest="mode", required=True)
    running = modes.add_parser("run")
    llm.add_arguments(running)
    running.add_argument("--sizes", type=int, nargs=2, default=(12, 30), metavar=("FREQUENT", "RARE"),
                         help="words in a batch (default: 12 30)")
    running.add_argument("--size", type=int, default=15, help="entities in a batch (default: 15)")
    modes.add_parser("status")
    comparing = modes.add_parser("compare")
    comparing.add_argument("--draft", action="store_true", help="add the old draft for reference")
    args = parser.parse_args()
    if args.mode == "run":
        with llm.total_usage(args.model):
            return run(args)
    return status() if args.mode == "status" else compare(args.draft)


if __name__ == "__main__":
    main()
