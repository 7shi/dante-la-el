"""
Translate the grammar commentaries of en/<source>/ into Japanese, into
ja/<source>/ (the same file names).

Each section of a commentary (a `##` heading and what follows it up to the
next) is one call. The script keeps, as they are, the quote references (with
the translation quoted taken from verse/ja/ where there is one: en/la-it,
en/la-la, and en/grc become ja/la-it, ja/la-la, and ja/grc). Only the title
of the heading and the bullets and paragraphs are sent, numbered, with the
section expanded (and the Japanese translations of the quoted lines, where
there are any) as context. The English prose written out from texts/ after a
quote of a source printed with a prose translation (Carlyle's and the Temple
Classics') is translated too, as a unit of its own: in its place go a
reference to it, `<!-- prose en-oelsner 1-3 -->` for the paragraph after
`<!-- quote en-oelsner 1-3 -->`, which takes the English from en/ when the
commentary is expanded (quote_refs.py expand -e), and its Japanese. An answer is kept only if it gives every
unit once; if every unit of the commentary keeps the words in italics of its
English, and the phrases in double quotation marks (“…”, the English of a
translation quoted) as they are, and adds none of these; if no gloss is left
in single quotation marks (‘…’, which become 「…」); and if no unit of the
prose keeps its double quotation marks (its speech becomes 「…」). An answer
that fails is sent back with its problems to be
corrected, up to --tries answers in all. The headings are written by the
script: `# 地獄篇 第1歌`, `## 1–12行 — <title>`, `## まとめ — <title>`.

The sections are appended to the output as they are done, so an interrupted
run resumes after the last section saved; a commentary with all its sections
is skipped.
"""

import argparse
import re
import sys
from collections import Counter
from pathlib import Path

from dante_corpus.api import CANTO_SPEC_HELP, check_canto_spec, select_cantos
from llm7shi import Client
from llm7shi.usage import append_usage, find_usage_file, print_today_totals

import grammar
from grammar import SUMMARY_HEADING, ask, print_rejections
from quote_refs import REF_RE, canto_of, expand_lines

ROOT = Path(__file__).resolve().parents[2]

# The source of the quote references by which canto_of resolves the canto of
# a commentary, for each directory of en/
CANTO_SOURCE = {"la": "la-la", "grc": "grc", "el-grc": "grc", "en": "en",
                "en-oelsner": "en-oelsner", "en-purgatorio": "en-purgatorio",
                "en-paradiso": "en-paradiso"}
# The translations quoted that have a Japanese counterpart in verse/ja/
VERSE_JA = {"en/la-it": "ja/la-it", "en/la-la": "ja/la-la", "en/grc": "ja/grc"}
# The sources printed with a prose translation: the paragraph after a quote of
# one of these is the English as printed, translated as prose (PROSE_RULE)
PROSE_SOURCES = {"en", "en-oelsner", "en-purgatorio", "en-paradiso"}

CANTICLE_JA = {"inferno": "地獄篇", "purgatorio": "煉獄篇", "paradiso": "天国篇"}
SECTION_EN_RE = re.compile(r"^## Lines (\d+)(?:\s*[–-]\s*(\d+))?\s+—\s+(.*)$")
SUMMARY_EN_RE = re.compile(rf"^{SUMMARY_HEADING}\s+—\s+(.*)$")
SUMMARY_JA = "## まとめ"

# The Japanese proper names of the Temple Classics translations
NAME_TABLES = [ROOT / "translations" / "ja" / d / "PROPER_NAMES.tsv"
               for d in ("en-oelsner", "en-purgatorio", "en-paradiso", "en")]

# The translators and editors named in the commentaries, as the Japanese
# translations of their books name them
TRANSLATORS = {"Serravalle": "セッラヴァッレ", "Bartolommeo": "バルトロメオ",
               "Musurus": "ムスルス", "Oelsner": "エルスナー"}

# The grammatical terms, rendered alike in every commentary
TERMS = """
nominative 主格 / genitive 属格 / dative 与格 / accusative 対格 / ablative 奪格 / vocative 呼格 / partitive genitive 部分属格
1st/2nd/3rd person 1人称/2人称/3人称 / singular 単数 / plural 複数 / dual 双数 / masculine 男性 / feminine 女性 / neuter 中性
indicative 直説法 / subjunctive 接続法 / optative 希求法 / imperative 命令法 / conditional 条件法
infinitive 不定詞 / participle 分詞 / gerund ジェルンディオ（Latin: 動名詞） / gerundive 動形容詞 / supine 目的分詞
present 現在 / imperfect 未完了過去 / perfect 完了 / pluperfect 過去完了 / future 未来 / future perfect 未来完了 / aorist アオリスト / second aorist 第2アオリスト / passato remoto 遠過去
active 能動態 / passive 受動態 / middle 中動態 / deponent 形式受動態動詞 / reflexive 再帰 / impersonal 非人称
augment 加音 / reduplication 畳音 / stem 語幹 / ending 語尾 / dictionary form 辞書形
article 冠詞 / articulated preposition 前置詞と冠詞の結合形 / pronoun 代名詞 / clitic 接語 / enclitic 前接語 / proclitic 後接語 / relative pronoun 関係代名詞 / demonstrative 指示詞 / possessive 所有詞 / particle 小辞 / conjunction 接続詞 / preposition 前置詞 / adverb 副詞 / interjection 間投詞
subject 主語 / object 目的語 / predicate 述語 / complement 補語 / main clause 主節 / subordinate clause 従属節 / relative clause 関係節 / indirect question 間接疑問 / accusative and infinitive 不定詞付き対格 / absolute construction 独立構文 / agreement 一致 / word order 語順
elision エリジオン（母音字省略） / apocope 語末音消失 / prodelision 語頭母音省略 / crasis 融音 / contraction 縮約
Old Italian 古イタリア語 / Classical Latin 古典ラテン語 / medieval Latin 中世ラテン語 / Attic アッティカ方言 / Homeric ホメロスの / Modern Greek 現代ギリシア語 / Latinism ラテン語法
word-for-word rendering 逐語訳 / literal 逐語的
""".strip()

PROMPT = """
The attached section is from a commentary, in English, on the grammar and usage of {what}, {canticle} canto {canto}. Translate its numbered units into Japanese, for Japanese readers.

- Write in the plain style (である調), as a commentary on grammar.
- Give every unit, in order, as `[n] translation`, one line each, and nothing else. Unit [T] is the title of the section: translate it as a short title.
- Keep the words in italics (`*…*`, the words of the text explained) exactly as they are, with their asterisks; italicize nothing else.
- Keep the phrases in double quotation marks (“…”, the English of the translation compared) exactly as they are, in English.
- Translate the glosses in single quotation marks (‘…’) into Japanese, in 「」 brackets, keeping the word order of a word-for-word rendering where the gloss is one.
- In Japanese text, write an ellipsis as 「……」 (two characters), never a single 「…」.
- Write line numbers as 「4–7行」, 「12行」.
- Render the grammatical terms as in this table:
{terms}
- Order the terms of a form as is usual in Japanese, whatever the English order: gender, number, case for a noun or adjective (「女性単数主格」); voice, mood, tense, then person and number for a verb (「能動態直説法完了3人称単数」).
{names}{prose}
The section, with its quotes:

<section>
{section}
</section>
{japanese}
The units to translate:

{units}
""".strip()

NAMES = """- Write the proper names as in the Japanese translations of the books:
{names}
"""

JAPANESE = """
The Japanese translations of the quoted lines (use them for the meaning of the lines; do not quote them):

<japanese>
{lines}
</japanese>
"""

PROSE_RULE = """- {units} the English prose translation itself, printed after the lines it renders, not the commentary: translate {them} into Japanese prose in the plain style (である調), as a translation of the poem, with no explanation. The rules on italics and double quotation marks above do not apply: write speech in 「」, and keep the square brackets of words supplied by the editor (`[…]`) around the Japanese of those words.
"""

REPAIR_PROMPT = """
Your answer has these problems:

{problems}

Correct them, and give the whole answer again, changing nothing else.
""".strip()

UNIT_RE = re.compile(r"^\[(T|\d+)\]\s*(.*)$")
ITALIC_RE = re.compile(r"\*[^*\n]+\*")
DOUBLE_RE = re.compile(r"“[^“”\n]*”")
JAPANESE_RE = re.compile(r"[぀-ヿ一-鿿]")


class Section:
    """A section of an English commentary: its heading (the line numbers and
    the title, or the summary) and its rows, each one kept as it is (a
    reference or the English as printed, with the reference given its
    Japanese translation), a unit to translate, or blank."""

    def __init__(self, heading: str, rows: list[str]):
        self.heading = heading
        if m := SECTION_EN_RE.match(heading):
            start, end, self.title = m.groups()
            self.lines = start if end is None else f"{start}–{end}"
        elif m := SUMMARY_EN_RE.match(heading):
            self.lines, self.title = None, m.group(1)
        else:
            raise ValueError(f"unknown heading: {heading}")
        self.rows = rows
        self.units: list[int] = []  # the rows to translate
        # the units of the English as printed, with their prose references
        self.prose: dict[str, str] = {}
        previous = None
        for i, row in enumerate(rows):
            if not row:
                continue
            if m := REF_RE.match(row):
                previous = m
                continue
            if previous and previous.group(1) in PROSE_SOURCES and not row.startswith("- "):
                self.prose[str(len(self.units) + 1)] = \
                    f"<!-- prose {previous.group(1)} {previous.group(2)} -->"
            previous = None
            self.units.append(i)

    def kept(self) -> list[str]:
        """The rows, with the references given their Japanese translation."""
        return [ja_reference(row) for row in self.rows]

    def text(self, units: dict[str, str]) -> str:
        """The section in Japanese, from the translated units."""
        if self.lines is None:
            heading = f"{SUMMARY_JA} — {units['T']}"
        else:
            heading = f"## {self.lines}行 — {units['T']}"
        rows = self.kept()
        for n, i in enumerate(self.units, 1):
            if ref := self.prose.get(str(n)):
                rows[i] = f"{ref}\n\n{units[str(n)]}"
                continue
            prefix = "- " if rows[i].startswith("- ") else ""
            rows[i] = prefix + units[str(n)]
        return "\n".join([heading, *rows]).strip("\n")

    def unit_texts(self) -> dict[str, str]:
        """The English of the units, the bullets without their dash."""
        texts = {"T": self.title}
        for n, i in enumerate(self.units, 1):
            row = self.rows[i]
            texts[str(n)] = row[2:] if row.startswith("- ") else row
        return texts


def ja_reference(row: str) -> str:
    """A quote reference with its translation taken from verse/ja/, where
    there is one."""
    if (m := REF_RE.match(row)) and m.group(3) in VERSE_JA:
        return row.replace(f" verse={m.group(3)} ", f" verse={VERSE_JA[m.group(3)]} ")
    return row


def sections(text: str) -> tuple[str, list[Section]]:
    """The title line of a commentary and its sections."""
    rows = text.rstrip("\n").split("\n")
    title, starts = rows[0], [i for i, row in enumerate(rows) if row.startswith("## ")]
    if not title.startswith("# ") or not starts:
        raise ValueError("no title or no sections")
    ends = starts[1:] + [len(rows)]
    return title, [Section(rows[a], rows[a + 1:b]) for a, b in zip(starts, ends)]


def ja_title(canticle: str, canto: int) -> str:
    return f"# {CANTICLE_JA[canticle]} 第{canto}歌"


def load_names() -> dict[str, str]:
    """The Japanese forms of the proper names (the first table that has a
    name wins), keyed by the English name."""
    names: dict[str, str] = dict(TRANSLATORS)
    for path in NAME_TABLES:
        for row in path.read_text().splitlines():
            parts = [p for p in row.split("\t") if p]
            if len(parts) >= 2 and "," not in parts[0]:
                names.setdefault(parts[0], " / ".join(parts[1:]))
    return names


def prose_rule(section: Section) -> str:
    """The prompt's rule for the units of the English prose, if any."""
    if not section.prose:
        return ""
    units = sorted(section.prose, key=int)
    named = ", ".join(f"[{n}]" for n in units)
    return PROSE_RULE.format(units=f"Unit {named} is" if len(units) == 1
                             else f"Units {named} are",
                             them="it" if len(units) == 1 else "them")


def section_names(names: dict[str, str], english: str) -> str:
    """The prompt's list of the proper names found in english."""
    found = [f"  - {name}: {ja}" for name, ja in names.items()
             if re.search(rf"(?<![\w*]){re.escape(name)}(?!\w)", english)]
    return NAMES.format(names="\n".join(found)) if found else ""


def japanese_lines(path: Path, section: Section) -> str:
    """The Japanese translations of the lines quoted in the section, from the
    quote blocks of verse/ja/ (empty if it quotes none)."""
    refs = [ja_reference(row) for row in section.rows if REF_RE.match(row)]
    refs = [row for row in refs if " verse=ja/" in row]
    if not refs:
        return ""
    expanded = [row[2:] for row in expand_lines(path, refs) if row.startswith("> ")]
    return JAPANESE.format(lines="\n".join(expanded))


def prompt(path: Path, section: Section, names: dict[str, str], what: str,
           canticle: str, canto: int) -> str:
    units = section.unit_texts()
    expanded = "\n".join(expand_lines(path, [section.heading, *section.rows])).strip("\n")
    return PROMPT.format(
        what=what, canticle=canticle.capitalize(), canto=canto, terms=TERMS,
        names=section_names(names, "\n".join(units.values())), prose=prose_rule(section),
        section=expanded, japanese=japanese_lines(path, section),
        units="\n".join(f"[{n}] {text}" for n, text in units.items()),
    )


def parse_answer(answer: str) -> tuple[dict[str, str], list[str]]:
    """The units of an answer and the problems of its layout."""
    units, problems = {}, []
    for row in answer.splitlines():
        if not row.strip():
            continue
        if m := UNIT_RE.match(row.strip()):
            n, text = m.groups()
            if n in units:
                problems.append(f"[{n}] is given more than once")
            text = text.strip()
            units[n] = text[2:] if text.startswith("- ") else text
        else:
            problems.append(f"a line is not a unit `[n] ...`: {row[:60]}")
    return units, problems


def outside(text: str) -> str:
    """text without its italics and its phrases in double quotation marks."""
    return DOUBLE_RE.sub("", ITALIC_RE.sub("", text))


def check_unit(n: str, english: str, japanese: str) -> list[str]:
    problems = []
    if not JAPANESE_RE.search(outside(japanese)):
        problems.append(f"[{n}] is not translated into Japanese")
    for name, regex in (("words in italics", ITALIC_RE),
                        ("phrases in double quotation marks", DOUBLE_RE)):
        want, got = Counter(regex.findall(english)), Counter(regex.findall(japanese))
        if missing := want - got:
            problems.append(f"[{n}] has lost or changed these {name}: "
                            + ", ".join(missing))
        if extra := [p for p in got if p not in want]:
            problems.append(f"[{n}] has {name} not in the English: " + ", ".join(extra))
    if "‘" in outside(japanese):
        problems.append(f"[{n}] keeps a gloss in single quotation marks: write it in 「…」")
    return problems


def check_prose(n: str, japanese: str) -> list[str]:
    problems = []
    if not JAPANESE_RE.search(japanese):
        problems.append(f"[{n}] is not translated into Japanese")
    if re.search("[“”]", japanese):
        problems.append(f"[{n}] keeps double quotation marks: write speech in 「」")
    return problems


def check(answer: str, english: dict[str, str], prose: dict[str, str] | None = None) -> list[str]:
    units, problems = parse_answer(answer)
    for n in english:
        if n not in units:
            problems.append(f"[{n}] is missing")
        elif n in (prose or {}):
            problems += check_prose(n, units[n])
        else:
            problems += check_unit(n, english[n], units[n])
    problems += [f"[{n}] is not a unit of the section" for n in units if n not in english]
    return problems


def translate(client: Client, path: Path, out: Path, canticle: str, canto: int,
              names: dict[str, str], what: str, args: argparse.Namespace) -> bool:
    """Write or continue out; False if a section failed."""
    _, english = sections(path.read_text())
    if out.exists():
        saved = out.read_text().rstrip("\n")
        done = sum(row.startswith("## ") for row in saved.split("\n"))
        if done >= len(english):
            print(f"Skipped (already complete): {out}")
            return True
        print(f"Resuming from {out} ({done} of {len(english)} sections)")
    else:
        saved, done = ja_title(canticle, canto), 0
    for number, section in enumerate(english[done:], done + 1):
        label = f"{out.name}, section {number}/{len(english)}"
        print(f"\n--- {label} ---")
        text = prompt(path, section, names, what, canticle, canto)
        if args.print_prompt:
            print(text)
            return True
        units = section.unit_texts()
        answer = ask(client, [text], lambda a: check(a, units, section.prose), args.tries, label,
                     repair=True, repair_prompt=REPAIR_PROMPT)
        if answer is None:
            print(f"\n{label}: no answer passed, left unfinished", file=sys.stderr)
            return False
        saved += "\n\n" + section.text(parse_answer(answer)[0])
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(saved + "\n")
        print(f"\nSaved to {out}")
    return True


WHAT = {
    "la": "Serravalle's Latin translation, against the Italian printed with it",
    "grc": "Musurus's Greek translation, against Oelsner's Italian and English",
    "el-grc": "Musurus's Greek translation, against a Modern Greek translation",
    "en": "the Italian of Carlyle's Inferno, against Carlyle's English prose translation",
    "en-oelsner": "the Italian of the Temple Classics, against its English prose translation",
    "en-purgatorio": "the Italian of the Temple Classics, against its English prose translation",
    "en-paradiso": "the Italian of the Temple Classics, against its English prose translation",
}


def main():
    parser = argparse.ArgumentParser(description=__doc__.strip().splitlines()[0])
    parser.add_argument("canticle", choices=list(CANTICLE_JA),
                        help="Canticle name: inferno, purgatorio, or paradiso")
    parser.add_argument("-c", "--canto", help=CANTO_SPEC_HELP)
    parser.add_argument("-m", "--model", required=True,
                        help="Model name with optional vendor prefix (e.g. gpt-6-astra)")
    parser.add_argument("-i", "--input", type=Path, required=True,
                        help="Directory of the English commentaries (e.g. en/la)")
    parser.add_argument("-o", "--out", type=Path, required=True,
                        help="Output directory (e.g. ja/la)")
    parser.add_argument("-t", "--tries", type=int, default=3,
                        help="Answers asked for one section before giving up (default: 3)")
    parser.add_argument("-p", "--print-prompt", action="store_true",
                        help="Print the prompt of the first section to translate, "
                             "without calling the model")
    parser.add_argument("--no-think", action="store_true",
                        help="Disable thinking output (include_thoughts=False)")
    parser.add_argument("--save-usage", action="store_true",
                        help="Record usage for any model")
    args = parser.parse_args()

    kind = args.input.name
    if kind not in CANTO_SOURCE:
        parser.error(f"unknown commentary directory: {args.input}")
    if err := check_canto_spec([args.canticle], args.canto):
        parser.error(err)
    cantos = set(select_cantos(args.canticle, args.canto))
    files = []
    for path in sorted(args.input.rglob("*.md")):
        canticle, canto = canto_of(path, CANTO_SOURCE[kind])
        if canticle == args.canticle and canto in cantos:
            files.append((canto, path))
    if not files:
        parser.error(f"no commentary of {args.canticle} {args.canto or ''} in {args.input}")

    usage_path = None
    if args.model.startswith(("openai:", "gpt-")) or args.save_usage:
        usage_path = find_usage_file()
    client = Client(model=args.model, include_thoughts=not args.no_think,
                    show_params=False, keep_history=False, show_usage=True)
    names = load_names()

    failed = []
    try:
        for canto, path in files:
            out = args.out / path.relative_to(args.input)
            if not translate(client, path, out, args.canticle, canto, names,
                             WHAT[kind], args):
                failed.append(canto)
            if args.print_prompt:
                return
    finally:
        if client.usages and usage_path is not None:
            append_usage(sum(client.usages), args.model, usage_path)

    if grammar.ASKED:
        print_rejections()
    if client.usages:
        print(f"\n--- Total Usage ---\n{sum(client.usages)}")
        if usage_path is not None:
            print()
            print_today_totals(usage_path, models=[args.model])
    if failed:
        print(f"\nunfinished cantos: {failed}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
