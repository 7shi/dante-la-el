"""
Drafting in batches with a model, several calls at a time.

Every accepted item is appended at once to the output, a JSONL file, one for each
model, as {"key": …, "model": …, **answer}, so an interrupted run goes on with
the items that are not in it yet. Ctrl+C ends the program at once, without waiting
for the calls that are running; their answers and usage are lost. Every call is recorded beside it in
`<output>.calls.jsonl`: seconds, tokens, and the answers rejected with the
reasons. An item whose answer has problems is asked again, alone with its
problems, up to `tries` times; the good ones of its batch are kept.

The stream of a call is shown as it arrives; of several calls at a time, only one
is shown, so that they do not mix.

The usage file of llm7shi, which all projects share, gets only the GPT models of
OpenAI and ChatGPT: it is for their quotas.
"""

import argparse
import json
import os
import re
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from contextlib import contextmanager
from pathlib import Path

from llm7shi.compat import generate_with_schema
from llm7shi.usage import Usage, append_usage, find_usage_file, print_today_totals

from sources import EVIDENCE, read_tsv

USAGES: list[Usage] = []  # of every call since total_usage() was entered


def shares_quota(model: str) -> bool:
    """Whether it is a GPT model of OpenAI or ChatGPT, not one of another server."""
    return re.match(r"chatgpt:|(openai:)?gpt-", model) is not None and "@" not in model


@contextmanager
def total_usage(model: str):
    """At the end, also of an interrupted run: print the usage of all the calls
    made in the block, as one sum, and add it to the shared file. On Ctrl+C the
    program ends here, as Python would wait for the threads of the calls."""
    USAGES.clear()
    interrupted = False
    try:
        yield
    except KeyboardInterrupt:
        interrupted = True
    finally:
        if USAGES:
            total = sum(USAGES)
            print(f"\n--- Total Usage ---\n{total}")
            if shares_quota(model):
                path = find_usage_file()
                append_usage(total, model, path)
                print()
                print_today_totals(path, models=[model])
    if interrupted:
        sys.stdout.flush()
        sys.stderr.flush()
        os._exit(130)


def spent() -> int:
    """The input and output tokens of the calls since total_usage() was entered."""
    return sum((usage.input_tokens or 0) + (usage.output_tokens or 0) for usage in USAGES)


def read_draft(path: Path) -> dict[tuple, dict]:
    """The accepted answers by key; a later line replaces an earlier one."""
    if not path.exists():
        return {}
    records = (json.loads(row) for row in path.read_text().splitlines() if row)
    return {tuple(record["key"]): record for record in records}


def settled_drafts(kind: str, stem: str) -> dict[tuple, dict]:
    """The answer that is used for every settled entry, by evidence/settled-*.tsv
    (written by `review.py settle`)."""
    drafts, used = {}, {}
    for row in read_tsv(EVIDENCE / f"settled-{kind}.tsv"):
        *key, name = row.values()
        if name not in drafts:
            drafts[name] = read_draft(EVIDENCE / f"{stem}-{name}.jsonl")
        used[tuple(key)] = drafts[name][tuple(key)]
    return used


def token_count(text: str) -> int:
    """A number of tokens, as 9500000, 9.5m, or 10k."""
    match = re.fullmatch(r"(\d+(?:\.\d+)?)([km]?)", text.lower())
    if not match:
        raise argparse.ArgumentTypeError(f"not a number of tokens, as 9500000, 9.5m, or 10k: {text!r}")
    return round(float(match[1]) * {"": 1, "k": 1_000, "m": 1_000_000}[match[2]])


def add_arguments(parser) -> None:
    parser.add_argument("-m", "--model", required=True,
                        help="model with a vendor prefix (e.g. ollama:NAME, openrouter:VENDOR/NAME)")
    parser.add_argument("-w", "--workers", type=int, default=1, help="calls at a time (default: 1)")
    parser.add_argument("-t", "--tries", type=int, default=3, help="answers per item (default: 3)")
    parser.add_argument("-n", "--limit", type=int, help="stop after this many batches")
    parser.add_argument("--max-tokens", type=token_count, metavar="N",
                        help="make no more calls once this run has used more than N tokens, "
                             "input and output (e.g. 9.5m, 10k)")
    thinking = parser.add_mutually_exclusive_group()
    thinking.add_argument("-e", "--effort", default="low", help="reasoning effort (default: low)")
    thinking.add_argument("--no-think", action="store_true",
                          help="turn the reasoning off, if the model and its server can do so")


def add_selection(parser, drafting: bool) -> None:
    parser.add_argument("--words", type=Path, metavar="TSV", help="only the entries of this table")
    parser.add_argument("-o", "--output", type=Path, required=drafting,
                        help="JSONL file of the answers; what is in it is not asked again")


def selected(entries: dict, path: Path | None, columns: tuple[str, str]) -> list[tuple]:
    """The keys of `entries`, or those named in the table, in the order of `entries`."""
    if path is None:
        return list(entries)
    wanted = {tuple(row[c] for c in columns) for row in read_tsv(path)}
    if unknown := wanted - set(entries):
        sys.exit(f"{path}: not in the corpus: {sorted(unknown)}")
    return [key for key in entries if key in wanted]


def show(batches: list[list[tuple]], prompt) -> None:
    if not batches:
        return print("nothing left")
    prompts = ["\n\n".join(prompt(batch, {})) for batch in batches]
    print(prompts[0])
    print(f"{len(batches)} batches; entries: {', '.join(str(len(b)) for b in batches)}; "
          f"characters: {', '.join(str(len(p)) for p in prompts)}", file=sys.stderr)


def draft(batches: list[list[tuple]], prompt, schema, problems, path: Path, args) -> int:
    """Ask for every key of `batches`; the number left without a good answer.

    prompt(keys, notes): the messages for the keys, with notes[key] the problems
    of the last answer. schema: a model with `items`, each with `n`, the number
    of the key in the prompt from 1. problems(key, answer): what is wrong.
    Ends the program if --max-tokens leaves batches that were not asked."""
    lock, screen = threading.Lock(), threading.Lock()  # screen: held by the call that is shown
    failed, unasked, stopped = [], 0, threading.Event()

    def ended() -> bool:
        return stopped.is_set() or args.max_tokens is not None and spent() > args.max_tokens

    calls = path.with_name(path.name.removesuffix(".jsonl") + ".calls.jsonl")

    def log(**record):
        with lock, calls.open("a") as out:
            out.write(json.dumps({"model": args.model, **record}, ensure_ascii=False) + "\n")

    def ask(keys, notes, call):
        messages = prompt(keys, notes)
        shown = screen.acquire(blocking=False)
        try:
            if shown:
                print(f"--- {len(keys)} entries, attempt {call['attempt']}", flush=True)
            response = generate_with_schema(messages, schema, model=args.model,
                                            include_thoughts=not args.no_think,
                                            reasoning_effort=None if args.no_think else args.effort,
                                            show_params=False, **({} if shown else {"file": None}))
        finally:
            if shown:
                screen.release()
        if response.usage is not None:
            call |= response.usage.to_dict()
            with lock:
                USAGES.append(response.usage)
            if args.no_think and call.get("reasoning_tokens"):
                print(f"  {call['reasoning_tokens']} tokens of reasoning in spite of --no-think", file=sys.stderr)
            size = sum(map(len, messages))
            if response.usage.input_tokens and response.usage.input_tokens * 8 < size:
                print(f"  only {response.usage.input_tokens} tokens read of a prompt of {size} characters: "
                      "is the context of the model too small?", file=sys.stderr)
        return {keys[item.n - 1]: item.model_dump(exclude={"n"})
                for item in schema.model_validate_json(response.text).items
                if 1 <= item.n <= len(keys)}

    def run(keys):
        """What is wrong with the keys that are left; None if they were not asked."""
        if ended():
            return None
        notes: dict[tuple, list[str]] = {}
        for attempt in range(1, args.tries + 1):
            if ended():
                break
            call, start = {"attempt": attempt, "asked": len(keys)}, time.monotonic()
            try:
                answers = ask(keys, notes, call)
            except Exception as error:  # a broken answer or call: the whole batch again
                log(**call, seconds=round(time.monotonic() - start, 1),
                    error=f"{type(error).__name__}: {str(error)[:500]}")
                notes = {key: [] for key in keys}
                print(f"  {type(error).__name__}: {str(error)[:200]}", file=sys.stderr)
                continue
            call["seconds"] = round(time.monotonic() - start, 1)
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
            log(**call, rejected=[{"key": list(key), "problems": found, "answer": answers.get(key)}
                                  for key, found in left.items()])
            keys, notes = list(left), left
            if not keys:
                break
        return notes

    batches = batches[: args.limit]
    path.parent.mkdir(parents=True, exist_ok=True)
    pool = ThreadPoolExecutor(args.workers)
    try:
        futures = [pool.submit(run, batch) for batch in batches]
        for count, future in enumerate(as_completed(futures), 1):
            left = future.result()
            if left is None:
                unasked += 1
                continue
            failed += left.items()
            print(f"{count}/{len(batches)}" + "".join(f"\n  left {k}: {'; '.join(v)}"
                                                     for k, v in left.items()), flush=True)
    except KeyboardInterrupt:
        stopped.set()
        lock.acquire()  # and keep it: no thread is writing a line when total_usage() ends the program
        print("\ninterrupted", file=sys.stderr)
        raise
    finally:
        stopped.set()  # on another error, no more calls
        pool.shutdown(wait=False, cancel_futures=True)
    if unasked:
        sys.exit(f"stopped after {spent():,} tokens (--max-tokens {args.max_tokens:,}); "
                 f"{unasked} batches not asked; the same command goes on with them")
    return len(failed)
