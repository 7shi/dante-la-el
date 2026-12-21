"""
Drafting in batches with a model, several calls at a time.

Every accepted item is appended at once to a JSONL file of evidence/ as
{"key": …, "model": …, **answer}, so an interrupted run goes on with the items
that are not in it yet. An item whose answer has problems is asked again, alone
with its problems, up to `tries` times; the good ones of its batch are kept.
"""

import json
import sys
import threading
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

from llm7shi.compat import generate_with_schema
from llm7shi.usage import append_usage, find_usage_file


def read_draft(path: Path) -> dict[tuple, dict]:
    """The accepted answers by key; a later line replaces an earlier one."""
    if not path.exists():
        return {}
    records = (json.loads(row) for row in path.read_text().splitlines() if row)
    return {tuple(record["key"]): record for record in records}


def add_arguments(parser) -> None:
    parser.add_argument("-m", "--model", required=True,
                        help="model with a vendor prefix (e.g. chatgpt:gpt-6.3-astra)")
    parser.add_argument("-w", "--workers", type=int, default=8, help="calls at a time (default: 8)")
    parser.add_argument("-t", "--tries", type=int, default=3, help="answers per item (default: 3)")
    parser.add_argument("-n", "--limit", type=int, help="stop after this many batches")
    parser.add_argument("-e", "--effort", default="low", help="reasoning effort (default: low)")


def draft(batches: list[list[tuple]], prompt, schema, problems, path: Path, args) -> int:
    """Ask for every key of `batches`; the number left without a good answer.

    prompt(keys, notes): the messages for the keys, with notes[key] the problems
    of the last answer. schema: a model with `items`, each with `n`, the number
    of the key in the prompt from 1. problems(key, answer): what is wrong."""
    lock = threading.Lock()
    usages, failed = [], []

    def ask(keys, notes):
        response = generate_with_schema(prompt(keys, notes), schema, model=args.model,
                                        reasoning_effort=args.effort, show_params=False, file=None)
        with lock:
            usages.append(response.usage)
        return {keys[item.n - 1]: item.model_dump(exclude={"n"})
                for item in schema.model_validate_json(response.text).items
                if 1 <= item.n <= len(keys)}

    def run(keys):
        notes: dict[tuple, list[str]] = {}
        for _ in range(args.tries):
            try:
                answers = ask(keys, notes)
            except Exception as error:  # a broken answer or call: the whole batch again
                notes = {key: [] for key in keys}
                print(f"  {type(error).__name__}: {str(error)[:200]}", file=sys.stderr)
                continue
            left = {}
            for key in keys:
                found = problems(key, answers[key]) if key in answers else ["no answer"]
                if found:
                    left[key] = found
                    continue
                record = json.dumps({"key": list(key), "model": args.model, **answers[key]},
                                    ensure_ascii=False)
                with lock, path.open("a") as out:
                    out.write(record + "\n")
            keys, notes = list(left), left
            if not keys:
                break
        return notes

    batches = batches[: args.limit]
    path.parent.mkdir(exist_ok=True)
    try:
        with ThreadPoolExecutor(args.workers) as pool:
            futures = [pool.submit(run, batch) for batch in batches]
            for count, future in enumerate(as_completed(futures), 1):
                left = future.result()
                failed += left.items()
                print(f"{count}/{len(batches)}" + "".join(f"\n  left {k}: {'; '.join(v)}"
                                                         for k, v in left.items()), flush=True)
    finally:
        if usages:
            print(sum(usages))
            if (usage_file := find_usage_file()) is not None:
                append_usage(sum(usages), args.model, usage_file)
    return len(failed)
