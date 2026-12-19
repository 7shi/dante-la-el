"""Static site builder for dante-la-el.

Reads the section files of the books in texts/DIR/NNN-*.md (converted from
the page transcriptions in ocr/), the README.md of each directory, whose
Contents tables list the files, and generates:

- dist/index.html                        landing page
- dist/texts/BOOK/index.html             a book: its README up to its
                                         notes on the files, its source
                                         from the root README, and the
                                         contents of the volume
- dist/texts/BOOK/NNN-NAME.html          a section file, with an anchor for
                                         each printed page (#p-23) and each
                                         numbered verse (#v5)
- dist/texts/BOOK/NNN-NAME-en.html       its English translation from
                                         translations/en/DIR/ (grc and la),
                                         with the verse beside its original
- dist/texts/temple/index.html           the Temple Classics, whose three
  dist/texts/temple/VOLUME/...           volumes are pages like a book
- dist/assets/                           static assets (style.css)

Links in the Markdown that point to a file published on the site are
rewritten to its page; links to any other file of the repository point to
it on GitHub on the landing page and are dropped elsewhere.
"""

from __future__ import annotations

import os
import re
import shutil
import sys
import xml.etree.ElementTree as etree
from dataclasses import dataclass, field
from pathlib import Path

import markdown as md
from jinja2 import Environment, FileSystemLoader, select_autoescape
from markdown.extensions import Extension
from markdown.treeprocessors import Treeprocessor

ROOT = Path(__file__).resolve().parent.parent
TEMPLATES_DIR = ROOT / "templates"
STATIC_DIR = TEMPLATES_DIR / "static"
DIST_DIR = ROOT / "dist"
TEXTS_DIR = ROOT / "texts"
TRANSLATIONS_DIR = ROOT / "translations"
REPO_URL = "https://github.com/7shi/dante-la-el"
SITE_TITLE = "Dante in English, Greek and Latin"

sys.path.insert(0, str(TRANSLATIONS_DIR / "scripts"))
from verse_refs import (  # noqa: E402
    GRC_DIR, LA_NAME_RE, NUMBER_RE, REF_RE, grc_positions, la_tercets, verse_lines,
)

# The variants of a text page: "" the transcription, and its translations
# (translations/LANG/DIR/, where there is one), by the name of their tab.
VARIANT_NAMES = {"": {"grc": "Greek", "la": "Latin"}, "en": "English"}
TRANSLATIONS = ["en"]
DRAFT_NOTE = (
    'Machine-generated translation (by LLM agents, then checked and reviewed as '
    'recorded in <a href="{url}/blob/main/translations/DONE.md">DONE.md</a>); it has not been '
    'reviewed by translators or scholars.  The verse is translated line for line, '
    'as a reading aid beside the original.'
)

# The books of the site, in the order of the sidebar: a key (the directory
# on the site), the name of a book of several volumes, and its volumes: the
# directory of texts/, the directory on the site and the short name of a
# volume within its book.  A book of one volume is named by the heading of
# its README.
BOOKS = [
    ("en", None, "en", [("en", "texts/en", None)]),
    (
        "temple",
        "The Temple Classics (1903, 1904, 1910)",
        "en",
        [
            ("en-oelsner", "texts/temple/inferno", "Inferno"),
            ("en-purgatorio", "texts/temple/purgatorio", "Purgatorio"),
            ("en-paradiso", "texts/temple/paradiso", "Paradiso"),
        ],
    ),
    ("grc", None, "grc", [("grc", "texts/grc", None)]),
    ("la", None, "la", [("la", "texts/la", None)]),
]

# Short names in the sidebar for the files whose Section in the README is a
# description rather than a title.
LABELS = {
    "en/001-title-page": "Title page",
    "en/003-preface-second-and-third-editions": "Prefaces to the Second and Third Editions",
    "en-oelsner/001-title-page": "Title page",
    "en-oelsner/038-plan-of-concentric-spheres": "Fig. I: Plan of the concentric spheres",
    "en-oelsner/039-section-of-the-universe": "Fig. II: Section of the universe",
    "en-purgatorio/001-title-page": "Title page",
    "en-purgatorio/035-note-on-dantes-purgatory": "Note on Dante’s Purgatory",
    "en-purgatorio/037-general-editorial-note": "General editorial note",
    "en-purgatorio/038-translators-note": "Translator’s Note",
    "en-purgatorio/039-editorial-note": "Editorial Note",
    "en-purgatorio/040-index-to-plates-tables-etc": "Index to Plates, Tables, Etc.",
    "en-paradiso/001-title-page": "Title page",
    "en-paradiso/035-note-on-dantes-paradise": "Note on Dante’s Paradise",
    "en-paradiso/036-epigraph": "Epigraph",
    "en-paradiso/037-general-editorial-note": "General editorial note",
    "en-paradiso/038-editorial-note": "Editorial Note",
    "en-paradiso/039-index-to-maps-diagrams-and-tables": "Index to Maps, Diagrams and Tables",
    "grc/001-title-page": "Title pages",
    "grc/038-notes": "Σημειώσεις",
    "la/001-title-page": "Title page",
    "la/002-dedication-to-leo-xiii": "Dedication to Leo XIII",
    "la/003-notizie-preliminari": "Notizie preliminari",
    "la/004-documenta": "Documenta",
    "la/005-dedicatio": "Comentum",
    "la/006-epistola": "Epistola",
    "la/007-preambula": "Preambula",
    "la/109-appendix": "Fragmenta commentarii (Bartholomaeus a Colle)",
    "la/110-index": "Index",
}

# The titles of the files in the English translations, where they are not
# those of the transcription: a canto is "Canto" and its Roman numeral.
LABELS_EN = {
    "grc/002-prologos": "Prologue",
    "grc/003-table-of-contents": "Table of Contents of Each Canto",
    "grc/038-notes": "Notes",
    "la/003-notizie-preliminari": "Preliminary Notices",
    "la/004-documenta": "Documents",
    "la/005-dedicatio": "Commentary",
    "la/006-epistola": "Dedicatory Epistle",
    "la/007-preambula": "Preambles",
    "la/042-purgatorio-preambula": "Preambles",
    "la/109-appendix": "Fragments of a Commentary (Bartolommeo da Colle)",
}

# The words printed on the maps and diagrams are transcribed in the block
# after the image; the site leaves them to the image. Some blocks end with the
# printed caption, which stays: its number of lines, by image.
FIGURE_CAPTIONS = {
    "en-oelsner/images/025.jpg": 2,
    "en-oelsner/images/037.jpg": 2,
    "en-oelsner/images/133.jpg": 4,
    "en-oelsner/images/191.jpg": 1,
    "en-purgatorio/images/071.jpg": 4,
}

PAGE_RE = re.compile(r"<!-- p\. (\S+) \((\d+)\)(?:, (text|notes))? -->")
IMAGE_BLOCK_RE = re.compile(r"^(!\[[^\n]*\]\(([^)\n]*)\)\n\n)(.*?)(?=\n\n|\n?\Z)", re.M | re.S)
SCAN_RE = re.compile(r"^<!-- \(\d+\) -->\n\n?", re.M)
# The page a translated paragraph was joined to (see translations/README.md).
JOINED_RE = re.compile(r"^<!-- first paragraph joined to .*? -->\n", re.M)
LABEL_RE = re.compile(r" ?<!-- label: (.*?) -->")
FN_DEF_RE = re.compile(r"^\[\^([\w-]+)\]: ?(.*)$")
FN_REF_RE = re.compile(r"\[\^([\w-]+)\]")
TABLE_LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")
HEADING_RE = re.compile(r"^(#{1,5}) ", re.M)
# A verse line with its number at the end (Carlyle, the Temple Classics,
# Musurus), before any marginal labels, or at the start (Serravalle).
VNUM_END_RE = re.compile(r"^(.*\S) (\d+)((?: ?<!-- label: .*? -->)*)(\\?)$")
VNUM_LEAD_RE = re.compile(r"^(\d+) (?=\S)")
PARA_RE = re.compile(r"<p>(.*?)</p>", re.S)


@dataclass
class TextFile:
    volume: str  # directory of texts/, e.g. "en-oelsner"
    stem: str  # e.g. "002-canto-01"
    out_dir: str
    label: str  # in the sidebar and as the title
    section: str  # the Section of the README, or "" for a canto
    printed: str  # printed pages, e.g. "[1]–12"
    part: str | None  # the heading of its group in the README
    titles: dict[str, str] = field(default_factory=dict)  # label by variant
    pages: dict[str, list[dict]] = field(default_factory=dict)  # by variant
    section_html: str = ""

    @property
    def canto(self) -> int | None:
        """The number of a canto file, from its name (`002-canto-01`)."""
        m = re.search(r"canto-(\d+)$", self.stem)
        return int(m.group(1)) if m else None

    @property
    def src(self) -> Path:
        return TEXTS_DIR / self.volume / f"{self.stem}.md"

    @property
    def out(self) -> str:
        return f"{self.out_dir}/{self.stem}.html"

    def srcs(self, variant: str) -> Path:
        if variant:
            return TRANSLATIONS_DIR / variant / self.volume / f"{self.stem}.md"
        return self.src

    def name(self, variant: str) -> str:
        """The name of the page of a variant, beside the others."""
        return f"{self.stem}{'-' + variant if variant else ''}.html"

    def outs(self, variant: str) -> str:
        return f"{self.out_dir}/{self.name(variant)}"


@dataclass
class Volume:
    key: str  # directory of texts/
    out_dir: str
    name: str  # heading of its README
    short: str | None  # name within its book
    files: list[TextFile] = field(default_factory=list)
    contents: list[dict] = field(default_factory=list)  # parts of the README
    variants: list[str] = field(default_factory=lambda: [""])

    @property
    def out(self) -> str:
        return f"{self.out_dir}/index.html"

    def sidebar(self) -> list[dict]:
        """The files in the sidebar, by the parts of the README: each part a
        list of items, a file of its own or a run of cantos, shown as tiles
        of their numbers."""
        parts: list[dict] = []
        for tf in self.files:
            if not parts or parts[-1]["heading"] != tf.part:
                parts.append({"heading": tf.part, "items": []})
            items = parts[-1]["items"]
            if tf.canto is None:
                items.append({"file": tf})
            elif items and "cantos" in items[-1]:
                items[-1]["cantos"].append(tf)
            else:
                items.append({"cantos": [tf]})
        return parts


@dataclass
class Book:
    key: str
    name: str
    lang: str
    volumes: list[Volume]

    @property
    def out(self) -> str:
        return f"texts/{self.key}/index.html"

    @property
    def single(self) -> bool:
        return len(self.volumes) == 1


def page_id(label: str) -> str:
    return "p-" + label.strip("[]").lower()


# --- links --------------------------------------------------------------

VOLUME_DIRS: dict[str, str] = {
    key: out_dir for _, _, _, vols in BOOKS for key, out_dir, _ in vols
}


def site_target(repo_path: str) -> str | None:
    """The page on the site that publishes a repository file, if any."""
    m = re.fullmatch(r"texts/([^/]+)/(?:README\.md)?", repo_path)
    if m and m.group(1) in VOLUME_DIRS:
        return f"{VOLUME_DIRS[m.group(1)]}/index.html"
    m = re.fullmatch(r"texts/([^/]+)/(\d{3}-[^/]+)\.md", repo_path)
    if m and m.group(1) in VOLUME_DIRS:
        return f"{VOLUME_DIRS[m.group(1)]}/{m.group(2)}.html"
    m = re.fullmatch(r"translations/([a-z]+)/([^/]+)/(\d{3}-[^/]+)\.md", repo_path)
    if m and m.group(1) in TRANSLATIONS and m.group(2) in VOLUME_DIRS:
        return f"{VOLUME_DIRS[m.group(2)]}/{m.group(3)}-{m.group(1)}.html"
    return None


def rewrite_href(href: str, src: Path, out: str, github: bool, repo: bool = False) -> str | None:
    """The link on the site for a link in the Markdown.  A file of the
    repository that is not published is linked on GitHub where `github` is
    set (the landing page and the sources), and otherwise not at all
    (None).  Where `repo` is set (the sources, which name the folders of
    the repository), every file of the repository is linked on GitHub."""
    if re.match(r"^[a-z]+:", href) or href.startswith("#"):
        return href
    path, _, frag = href.partition("#")
    repo_path = os.path.relpath(os.path.normpath(src.parent / path), ROOT)
    if path.endswith("/"):
        repo_path += "/"
    target = None if repo else site_target(repo_path)
    if target is None:
        if not github:
            return None
        kind = "tree" if (ROOT / repo_path).is_dir() else "blob"
        return f"{REPO_URL}/{kind}/main/{repo_path.rstrip('/')}" + ("#" + frag if frag else "")
    url = os.path.relpath(target, os.path.dirname(out) or ".")
    return url + ("#" + frag if frag else "")


class SiteTreeprocessor(Treeprocessor):
    def __init__(self, md_instance, src: Path, out: str, github: bool, repo: bool):
        super().__init__(md_instance)
        self.src = src
        self.out = out
        self.github = github
        self.repo = repo

    def run(self, root: etree.Element) -> None:
        for a in root.iter("a"):
            href = a.get("href")
            if href:
                new = rewrite_href(href, self.src, self.out, self.github, self.repo)
                if new is None:
                    a.tag = "span"
                    del a.attrib["href"]
                else:
                    a.set("href", new)
        for table in root.iter("table"):
            heads = [(th.text or "").strip() for th in table.iter("th")]
            classes = ["col-" + re.sub(r"\W+", "-", h.lower()).strip("-") for h in heads]
            for row in table.iter("tr"):
                for cell, cls in zip(list(row), classes):
                    cell.set("class", cls)


class SiteExtension(Extension):
    def __init__(self, src: Path, out: str, github: bool, repo: bool):
        super().__init__()
        self.src = src
        self.out = out
        self.github = github
        self.repo = repo

    def extendMarkdown(self, md_instance):
        md_instance.treeprocessors.register(
            SiteTreeprocessor(md_instance, self.src, self.out, self.github, self.repo), "site", 0
        )


def render(text: str, src: Path, out: str, github: bool = False, repo: bool = False) -> str:
    return md.markdown(
        text,
        extensions=["tables", "sane_lists", SiteExtension(src, out, github, repo)],
        output_format="html",
    )


# --- section files --------------------------------------------------------


def note_number(label: str) -> str:
    """The printed number of a footnote: `2-1` is note 1 on p. 2."""
    return label.rsplit("-", 1)[-1]


def hard_breaks(text: str) -> str:
    """A line ending in a backslash is a line break of the print."""
    return re.sub(r"\\\n", "<br>\n", text)


def extract_footnotes(body: str, src: Path, out: str, stash: dict[str, str]) -> str:
    """Render each footnote definition where it stands, at the foot of its
    page, and leave a placeholder paragraph for it.  A definition runs
    over the lines that follow it and over the blocks indented by four
    spaces after it."""
    lines = body.split("\n")
    out: list[str] = []
    i = 0
    while i < len(lines):
        m = FN_DEF_RE.match(lines[i])
        if not m:
            out.append(lines[i])
            i += 1
            continue
        label, note = m.group(1), [m.group(2)]
        i += 1
        while i < len(lines):
            if lines[i].strip():
                if lines[i].startswith("    ") or not lines[i - 1].strip() == "":
                    if FN_DEF_RE.match(lines[i]):
                        break
                    note.append(lines[i].removeprefix("    "))
                    i += 1
                    continue
                break
            # A blank line: the note goes on if the next block is indented.
            j = i
            while j < len(lines) and not lines[j].strip():
                j += 1
            if j < len(lines) and lines[j].startswith("    "):
                note.extend([""] * (j - i))
                i = j
                continue
            break
        text = hard_breaks("\n".join(note))
        text = FN_REF_RE.sub(lambda r: fn_ref(r.group(1)), text)
        html = render(text, src, out)
        key = f"FOOTNOTE{len(stash)}X"
        stash[key] = (
            f'<div class="footnote" id="fn-{label}">'
            f'<a class="fn-num" href="#fnref-{label}">{note_number(label)}</a>'
            f'<div class="fn-body">{html}</div></div>'
        )
        out.append(key)
    return "\n".join(out)


def fn_ref(label: str) -> str:
    return (
        f'<sup class="fnref" id="fnref-{label}">'
        f'<a href="#fn-{label}">{note_number(label)}</a></sup>'
    )


def number_verses(body: str, tf: TextFile, lang: str) -> str:
    """Set the printed verse numbers of a canto in the margin, each with
    the anchor of its verse at its first occurrence (Serravalle prints the
    Italian before the Latin, and numbers the tercets).  A block of verse
    is a block of lines broken by backslashes, with the indented lines of
    the tercets, or any such block in Musurus, who does not set tercets."""
    if "canto" not in tf.stem:
        return body
    seen: set[str] = set()
    # Serravalle numbers the tercets: their anchors are #t1, #t2, ...
    prefix = "t" if lang == "la" else "v"

    def anchor(n: str, cls: str) -> str:
        if n in seen:
            return f'<a class="{cls}" href="#{prefix}{n}">{n}</a>'
        seen.add(n)
        return f'<a class="{cls}" id="{prefix}{n}" href="#{prefix}{n}">{n}</a>'

    def next_number(line: str) -> bool:
        """A line of verse alone in its block (Carlyle's last line of a
        canto, after the prose of its page) is known by its number, the
        next one printed."""
        m = VNUM_END_RE.match(line)
        last = max((int(n) for n in seen), default=0)
        return bool(m) and last < int(m.group(2)) <= last + 5

    blocks = body.split("\n\n")
    for b, block in enumerate(blocks):
        tail = block[len(block.rstrip("\n")):]
        lines = block.rstrip("\n").split("\n")
        if not all(line.endswith("\\") for line in lines[:-1]):
            continue
        if lang != "grc" and "&emsp;" not in block and not (
            len(lines) == 1 and lang != "la" and next_number(lines[0])
        ):
            continue
        for k, line in enumerate(lines):
            if lang == "la":
                m = VNUM_LEAD_RE.match(line)
                if m:
                    lines[k] = anchor(m.group(1), "vnum-lead") + line[m.end():]
                continue
            m = VNUM_END_RE.match(line)
            if m:
                text, n, labels, br = m.groups()
                # The number floats first, to the margin; the labels
                # float to its left.
                lines[k] = text + anchor(n, "vnum") + labels + br
        blocks[b] = "\n".join(lines) + tail
    return "\n\n".join(blocks)


def place_labels(body: str) -> str:
    """The marginal labels float beside their line: at a line of verse
    where it stands, at the start of an English paragraph (they are
    written at its end)."""
    lines = body.split("\n")
    for k, line in enumerate(lines):
        if "<!-- label:" not in line:
            continue
        spans = "".join(f'<span class="label">{t}</span>' for t in LABEL_RE.findall(line))
        verse = line.endswith("\\") or (k > 0 and lines[k - 1].endswith("\\"))
        if verse:
            lines[k] = LABEL_RE.sub(lambda m: f'<span class="label">{m.group(1)}</span>', line)
        else:
            lines[k] = spans + LABEL_RE.sub("", line)
    return "\n".join(lines)


def drop_figure_words(body: str, tf: TextFile) -> str:
    """Drop the transcribed words of a map or diagram, keeping its caption.

    They are the block of three or more lines after the image; shorter
    blocks there are captions (the frontispieces)."""
    def repl(m: re.Match) -> str:
        lines = m.group(3).split("\n")
        if len(lines) < 3:
            return m.group()
        keep = FIGURE_CAPTIONS.get(f"{tf.volume}/{m.group(2)}", 0)
        return m.group(1) + "\n".join(lines[len(lines) - keep:] if keep else [])
    return IMAGE_BLOCK_RE.sub(repl, body)


def drop_title(body: str, title: str) -> str:
    """Drop the heading of the file that repeats the title of the page."""
    return re.sub(rf"^# {re.escape(title)}\n\n?", "", body, count=1, flags=re.M)


def inline(text: str, src: Path, out: str) -> str:
    return render(text, src, out).removeprefix("<p>").removesuffix("</p>")


def verse_pairs(body: str, tf: TextFile, variant: str, stash: dict[str, str]) -> str:
    """Set the verse of a translated canto, written as references to its
    lines (`<!-- verse N-M -->`, see translations/scripts/verse_refs.py),
    beside its original, line for line: Musurus's Greek, with the numbers
    printed in it, or Serravalle's tercets with their numbers, each in the
    Italian of the manuscript (with its gloss markers) and then in the
    Latin, as printed, the Italian with the English of verse/en/la-it/ and
    the Latin with that of verse/en/la-la/.  The anchors are those of the
    transcription (#v5, and #t1 at the Italian)."""
    if "<!-- verse " not in body:
        return body
    src, out = tf.srcs(variant), tf.outs(variant)
    if tf.volume == "grc":
        canto = tf.canto
        rows = next(GRC_DIR.glob(f"*-canto-{canto:02d}.md")).read_text().split("\n")
        originals = [rows[i].removesuffix("\\") for i in grc_positions(rows)]
        texts = verse_lines(variant, "grc", "inferno", canto)
    elif m := LA_NAME_RE.search(tf.stem + ".md"):
        canticle, canto = m.group(1), int(m.group(2))
        tercets = {"it": la_tercets(canticle, canto, "it", marks=True),
                   "la": la_tercets(canticle, canto, "la")}
        texts = {"it": verse_lines(variant, "la-it", canticle, canto),
                 "la": verse_lines(variant, "la-la", canticle, canto)}

    def row(number: str, prefix: str, original: str, text: str, cls: str = "",
            lang: str = tf.volume, anchor: bool = True) -> str:
        num = (f'<a class="pair-vnum" id="{prefix}{number}" href="#{prefix}{number}">{number}</a>'
               if number and anchor else
               f'<a class="pair-vnum" href="#{prefix}{number}">{number}</a>' if number else "")
        return (f'<tr{cls}><td class="pair-num">{num}</td>'
                f'<td class="pair-original" lang="{lang}">{inline(original, src, out)}</td>'
                f'<td class="pair-translation">{inline(text, src, out)}</td></tr>')

    def table(m: re.Match) -> str:
        first, last = int(m.group(1)), int(m.group(2))
        rows_html = []
        for n in range(first, last + 1):
            if tf.volume == "grc":
                number = NUMBER_RE.search(originals[n - 1])
                original = originals[n - 1][: number.start()] if number else originals[n - 1]
                rows_html.append(row(number.group().strip() if number else "", "v",
                                     original, texts[n - 1]))
                continue
            for lang in ("it", "la"):
                for k, line in enumerate(tercets[lang][n - 1]):
                    indent = "&emsp;" if k else ""
                    rows_html.append(row("" if k else str(n), "t", indent + line.text,
                                         indent + texts[lang][line.no - 1],
                                         "" if k else ' class="tercet"', lang, lang == "it"))
        key = f"VERSE{len(stash)}X"
        stash[key] = '<table class="verse-pair">' + "".join(rows_html) + "</table>"
        return key

    return re.sub(REF_RE.pattern.strip("^$"), table, body)


def preprocess(body: str, tf: TextFile, lang: str, stash: dict[str, str], variant: str = "") -> str:
    src, out = tf.srcs(variant), tf.outs(variant)
    body = SCAN_RE.sub("", body)
    body = JOINED_RE.sub("", body)
    body = drop_title(body, tf.titles[variant])
    body = drop_figure_words(body, tf)
    body = extract_footnotes(body, src, out, stash)
    if variant:
        body = verse_pairs(body, tf, variant, stash)
    else:
        body = number_verses(body, tf, lang)
    body = FN_REF_RE.sub(lambda m: fn_ref(m.group(1)), body)
    body = place_labels(body)
    body = hard_breaks(body)
    # The headings of the file come under the title of the page.
    body = HEADING_RE.sub(lambda m: "#" + m.group(1) + " ", body)
    ids: set[str] = set()

    def page_mark(m: re.Match) -> str:
        label, scan, band = m.groups()
        pid = page_id(label) + (f"-{band}" if band else "")
        while pid in ids:
            pid += "-2"
        ids.add(pid)
        if not band:
            tf.pages[variant].append({"label": label, "id": pid, "scan": scan})
        return f'<div class="page-mark" id="{pid}"><a href="#{pid}">p. {label}</a></div>'

    body = PAGE_RE.sub(page_mark, body)
    left = re.findall(r"<!--.*?-->", body)
    if left:
        print(f"warning: {src.relative_to(ROOT)}: comments left: {left[:3]}")
    return body


def postprocess(html: str, stash: dict[str, str]) -> str:
    for key, note in stash.items():
        html = html.replace(f"<p>{key}</p>", note)
    # Verse paragraphs leave room for their numbers in the margin.
    return PARA_RE.sub(
        lambda m: ('<p class="verse">' if 'class="vnum' in m.group(1) else "<p>")
        + m.group(1) + "</p>",
        html,
    )


def render_text(tf: TextFile, lang: str, variant: str = "") -> str:
    stash: dict[str, str] = {}
    src, out = tf.srcs(variant), tf.outs(variant)
    tf.pages[variant] = []
    body = preprocess(src.read_text(), tf, lang, stash, variant)
    html = postprocess(render(body, src, out), stash)
    for key in stash:
        if key in html:
            print(f"warning: {src.relative_to(ROOT)}: {key} left")
    return html


# --- READMEs ------------------------------------------------------------


def split_row(line: str) -> list[str]:
    return [c.strip() for c in re.split(r"(?<!\\)\|", line.strip())[1:-1]]


def load_volume(key: str, out_dir: str, short: str | None) -> Volume:
    readme = (TEXTS_DIR / key / "README.md").read_text()
    vol = Volume(key, out_dir, readme.splitlines()[0].lstrip("# ").strip(), short)
    contents = readme.split("\n## Contents\n", 1)[1]
    part: dict = {"heading": None, "heads": None, "rows": []}
    vol.contents.append(part)
    for line in contents.split("\n"):
        if line.startswith("## "):
            break
        if line.startswith("### "):
            part = {"heading": line[4:].strip(), "heads": None, "rows": []}
            vol.contents.append(part)
        elif line.startswith("| File |"):
            part["heads"] = split_row(line)
        elif line.startswith("| ["):
            cells = dict(zip(part["heads"], split_row(line)))
            stem = TABLE_LINK_RE.fullmatch(cells["File"]).group(1).removesuffix(".md")
            if "Canto" in cells:
                canto = cells["Canto"].split(" (")[0]
                if re.fullmatch(r"[IVXL]+|\S+΄", canto):
                    label = ("ᾨδὴ " if key == "grc" else "Canto ") + canto
                else:  # Serravalle's Preambula to the Purgatorio
                    label = canto.strip("*")
                section = ""
            else:
                section = cells["Section"]
                label = LABELS.get(f"{key}/{stem}", section)
            tf = TextFile(key, stem, out_dir, label, section, cells["Pages"], part["heading"])
            tf.titles[""] = label
            if (TRANSLATIONS_DIR / "en" / key).is_dir():
                if tf.canto is not None and key == "grc":
                    tf.titles["en"] = "Canto " + re.search(r"\((\w+)\)", cells["Canto"]).group(1)
                else:
                    tf.titles["en"] = LABELS_EN.get(f"{key}/{stem}", label)
            html = render(section, tf.src, tf.out) if section else ""
            tf.section_html = html.removeprefix("<p>").removesuffix("</p>")
            vol.files.append(tf)
            part["rows"].append((tf, cells))
    vol.contents = [p for p in vol.contents if p["rows"]]
    vol.variants += [v for v in TRANSLATIONS if (TRANSLATIONS_DIR / v / key).is_dir()]
    return vol


def volume_intro(key: str) -> tuple[str, str]:
    """The README of a volume: its first paragraph, the description of the
    book, and apart from it its sections other than the notes on reading
    the files and the contents."""
    readme = (TEXTS_DIR / key / "README.md").read_text()
    head, *sections = re.split(r"\n(?=## )", readme.split("\n", 1)[1])
    first = head.strip().split("\n\n")[0]
    keep = [s for s in sections if not s.startswith(("## Reading the files", "## Contents"))]
    return first, "\n\n".join(keep)


def volume_contents(vol: Volume) -> str:
    """The Contents of a README as Markdown: its tables without the File
    column, the first cell of each row linked to the page of its file."""
    out = []
    for part in vol.contents:
        if part["heading"]:
            out.append(f"### {part['heading']}\n")
        heads = [h for h in part["heads"] if h != "File"]
        out.append("| " + " | ".join(heads) + " |")
        out.append("|" + "---|" * len(heads))
        for tf, cells in part["rows"]:
            row = [cells[h] for h in heads]
            row[0] = f"[{row[0]}]({tf.stem}.md)"
            out.append("| " + " | ".join(row) + " |")
        out.append("")
    return "\n".join(out)


def root_section(name: str) -> str:
    root = (ROOT / "README.md").read_text()
    return re.search(rf"\n## {name}\n(.*?)\n## ", root, re.S).group(1).strip()


# The groups of the Source section of the root README, by the start of
# their heading line: a book, or the Temple Classics, whose list has an
# item for each volume.
SOURCE_GROUPS = {
    "Latin": "la",
    "Ancient Greek": "grc",
    "English (Carlyle": "en",
    "English (The Temple": "temple",
}


def root_sources() -> dict[str, str]:
    """The Source section of the root README split by book: for each, its
    heading line and paragraphs (the introduction) and its list.  The list
    of the Temple Classics is split by volume, keyed by the texts/ directory
    named in each item."""
    groups: dict[str, list[list[str]]] = {}
    current = None
    for chunk in root_section("Source").split("\n\n"):
        if chunk.startswith("* "):
            groups[current][1].append(chunk)
            continue
        key = next((k for p, k in SOURCE_GROUPS.items() if chunk.startswith(p)), None)
        if key:
            current = key
            groups[key] = [[chunk], []]
        else:
            groups[current][0].append(chunk)
    out = {}
    for key, (intro, lists) in groups.items():
        items = "\n\n".join(lists)
        if key == "temple":
            out[key] = "\n\n".join(intro)
            for item in re.split(r"\n(?=\* )", items):
                vol = re.search(r"\(texts/([^/]+)/\)", item).group(1)
                out[vol] = item
        else:
            out[key] = "\n\n".join([*intro, items])
    return out


# --- build --------------------------------------------------------------


def main() -> None:
    env = Environment(
        loader=FileSystemLoader(TEMPLATES_DIR),
        autoescape=select_autoescape(["html"]),
        trim_blocks=True,
        lstrip_blocks=True,
    )
    books = []
    for key, name, lang, vols in BOOKS:
        volumes = [load_volume(*v) for v in vols]
        books.append(Book(key, name or volumes[0].name, lang, volumes))

    if DIST_DIR.exists():
        shutil.rmtree(DIST_DIR)
    (DIST_DIR / "assets").mkdir(parents=True)
    for f in STATIC_DIR.iterdir():
        shutil.copy(f, DIST_DIR / "assets" / f.name)

    # Render the text pages first: their page lists go into the sidebar.
    rendered: dict[str, str] = {}
    for book in books:
        for vol in book.volumes:
            images = TEXTS_DIR / vol.key / "images"
            if images.is_dir():
                shutil.copytree(images, DIST_DIR / vol.out_dir / "images")
            for tf in vol.files:
                for variant in vol.variants:
                    rendered[tf.outs(variant)] = render_text(tf, book.lang, variant)

    def write(out: str, template: str, **ctx) -> None:
        base = os.path.relpath(".", os.path.dirname(out) or ".")
        base = "" if base == "." else base + "/"
        ctx.setdefault("variant", "")
        html = env.get_template(template).render(
            base=base, books=books, site_title=SITE_TITLE, repo_url=REPO_URL, **ctx
        )
        path = DIST_DIR / out
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(html)

    root = ROOT / "README.md"
    intro = (ROOT / "README.md").read_text().split("\n\n")[1]
    write("index.html", "index.html", intro=render(intro, root, "index.html", github=True))

    sources = root_sources()
    for book in books:
        if not book.single:
            write(
                book.out,
                "book.html",
                book=book,
                intro=render(sources[book.key], root, book.out, github=True, repo=True),
                current_book=book.key,
            )
        for vol in book.volumes:
            src = TEXTS_DIR / vol.key / "README.md"
            first, rest = volume_intro(vol.key)
            write(
                vol.out,
                "volume.html",
                book=book,
                volume=vol,
                intro=render(first, src, vol.out),
                sections=render(rest, src, vol.out),
                source=render(sources[vol.key], root, vol.out, github=True, repo=True),
                contents=render(volume_contents(vol), src, vol.out),
                current_book=book.key,
                current_volume=vol.key,
            )
            for i, tf in enumerate(vol.files):
                for variant in vol.variants:
                    write(
                        tf.outs(variant),
                        "text.html",
                        book=book,
                        volume=vol,
                        text=tf,
                        variant=variant,
                        variant_names={
                            v: VARIANT_NAMES[v].get(book.lang, "") if v == "" else VARIANT_NAMES[v]
                            for v in vol.variants
                        },
                        draft_note=DRAFT_NOTE.format(url=REPO_URL),
                        body=rendered[tf.outs(variant)],
                        prev=vol.files[i - 1] if i > 0 else None,
                        next=vol.files[i + 1] if i + 1 < len(vol.files) else None,
                        current_book=book.key,
                        current_volume=vol.key,
                        current_file=tf.stem,
                    )
    print(f"Built {DIST_DIR.relative_to(ROOT)}/")


if __name__ == "__main__":
    main()
