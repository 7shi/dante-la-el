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
- dist/texts/BOOK/NNN-NAME-ja.html       its Japanese translation from
                                         translations/ja/DIR/, with the
                                         verse beside its original (grc
                                         and la), or the English of the
                                         poem with the Japanese after
                                         each paragraph (the English books)
- dist/texts/BOOK/NNN-NAME-{en,ja}-grammar.html
                                         the grammar commentary of a canto
                                         in English and Japanese, from
                                         grammar/{en,ja}/DIR/
- dist/texts/grc/NNN-NAME-{en,ja}-grammar-el.html
                                         the commentary of a canto of the
                                         Greek against the Modern Greek
                                         translation, from
                                         grammar/{en,ja}/el-grc/inferno/
- dist/index-ja.html, .../index-ja.html  the Japanese of the landing and
                                         contents pages, from
                                         translations/ja/README.md and
                                         translations/ja/DIR/README.md
- dist/texts/temple/index.html           the Temple Classics, whose three
  dist/texts/temple/VOLUME/...           volumes are pages like a book
- dist/commentary/LANG/index.html        the appendix: the commentaries of
  dist/commentary/LANG/CANTICLE/NN.html  commentary/LANG/ on the Italian,
                                         each canto with its whole text
                                         beside the translation of
                                         verse/LANG/it/ (en, el, eo),
                                         worded in LANG
- dist/assets/                           static assets (style.css)

A build can be limited to parts of the site, given as arguments: `home`
(the landing page and the contents pages of the books, the volumes and the
commentaries), the key of a book (`en`, `temple`, `grc`, `la`: its contents
pages and its text pages) or `commentary` (the appendix: its contents pages
and its canto pages).  Without arguments the whole site is built into an emptied
dist/; with them, only those pages are written over the dist/ there is
(assets/ is always copied).

Links in the Markdown that point to a file published on the site are
rewritten to its page; links to any other file of the repository point to
it on GitHub on the landing page and are dropped elsewhere.
"""

from __future__ import annotations

import argparse
import os
import re
import shutil
import sys
import xml.etree.ElementTree as etree
from dataclasses import dataclass, field
from html import escape
from pathlib import Path

import markdown as md
from jinja2 import Environment, FileSystemLoader, select_autoescape
from markupsafe import Markup
from markdown.extensions import Extension
from markdown.treeprocessors import Treeprocessor

ROOT = Path(__file__).resolve().parent.parent
TEMPLATES_DIR = ROOT / "templates"
STATIC_DIR = TEMPLATES_DIR / "static"
DIST_DIR = ROOT / "dist"
TEXTS_DIR = ROOT / "texts"
TRANSLATIONS_DIR = ROOT / "translations"
GRAMMAR_DIR = ROOT / "grammar"
REPO_URL = "https://github.com/7shi/dante-la-el"
SITE_TITLE = "Dante in English, Greek and Latin"

sys.path.insert(0, str(TEXTS_DIR / "scripts"))
from sic import MARK as SIC_RE, fixed  # noqa: E402
sys.path.insert(0, str(TRANSLATIONS_DIR / "scripts"))
from pages import blocks as md_blocks, is_verse, prepare as join_paragraphs  # noqa: E402
from verse_refs import (  # noqa: E402
    GRC_DIR, LA_NAME_RE, NUMBER_RE, REF_RE, grc_positions, la_tercets, verse_lines,
)
sys.path.insert(0, str(ROOT / "verse" / "scripts"))
from quote_refs import (  # noqa: E402
    REF_RE as QUOTE_REF_RE, canto_of, expand_text, originals, parse_spec, translations,
)
from source import SOURCES  # noqa: E402

# The variants of a text page: "" the transcription, and its translations
# (translations/LANG/DIR/, where there is one).  The Japanese of the English
# books is set beside the English, paragraph by paragraph ("ja" of a book
# whose lang is "en"); the others are pages of the translation alone, with
# the verse beside its original.
TRANSLATIONS = ["en", "ja"]
# The grammar commentaries of the cantos (grammar/LANG/DIR/, where there is
# one), in English and in Japanese: the variants "LANG-grammar", tabs of the
# canto pages after the translations.  "LANG-grammar-el" is the commentary of
# the text against a Modern Greek translation (grammar/LANG/el-DIR/CANTICLE/,
# for grc), after the other.
GRAMMARS = ["en-grammar", "en-grammar-el", "ja-grammar", "ja-grammar-el"]

# The transcriptions written wholly in another language than that of their
# book, by "VOLUME/STEM": the Italian front matter of the Latin book, by its
# editors.  (Pages that only mix in another language, as the Italian essays
# that close the Latin cantos, keep the language of the book.)
ORIGINAL_LANGS = {
    "la/002-dedication-to-leo-xiii": "it",
    "la/003-notizie-preliminari": "it",
}

# The wording of the site in each language of its pages: the English pages
# (the transcriptions and the English translations) and the Japanese ones.
# The Japanese site title, the introduction of the landing page and the
# Japanese of the READMEs are in translations/ja/README.md and
# translations/ja/DIR/README.md.
UI = {
    "en": {
        "home": "index.html",
        "books": "Books",
        "book": "Book",
        "the_books": "The books",
        # The commentaries of commentary/, an appendix (COMMENTARIES).
        "subtitle": "With commentaries in English, Modern Greek and Esperanto as appendices",
        # (The pages of the appendix are worded in the language of the
        # commentary: COMMENTARY_UI.)
        "commentaries": "Appendix (commentaries)",
        "commentary_titles": "Commentary in {name}",
        "commentary_intro": "Dante's Italian has been given trial translations into several languages, line for line, and commentaries on each canto have been written in each language, quoting them. All of them are generated by an LLM (the commentaries then checked and revised against the printed commentaries above) and have no printed source, so they are given as appendices. The Modern Greek translation here is not the one compared with the Greek, which is translated from Musurus's Greek, but one made directly from the Italian.",
        "commentary_ja": '<a href="{url}">Commentary in Japanese</a> (external site: dante-commentary)',
        "volumes": "The volumes",
        "source": "Source",
        "contents": "Contents",
        "pages": "Pages",
        "cantos": "Cantos",
        "language": "Language",
        "lang_names": {"en": "English", "ja": "Japanese"},
        "footer": "Transcriptions of public-domain books, checked against the page images.",
        "commentary_footer": 'LLM-generated commentaries and translations (<a href="https://creativecommons.org/publicdomain/zero/1.0/">CC0 1.0</a>); Italian text from <a href="https://github.com/7shi/dante-corpus">dante-corpus</a>.',
        "github": "Source on GitHub",
        # The tabs of a text page: "" by the language of the book.
        "variants": {
            "": {"en": "English", "grc": "Greek", "la": "Latin", "it": "Italian"},
            "en": "English",
            "ja": "Japanese",
            "en-grammar": "English (grammar)",
            "en-grammar-el": "English (vs. Mod.)",
            "ja-grammar": "Japanese (grammar)",
            "ja-grammar-el": "Japanese (vs. Mod.)",
        },
        "translated": {
            "en": "Each file also has a Japanese translation, linked from the tabs of its page, where the English of the poem stays beside the Italian, with the Japanese after each paragraph.",
            "grc": "Each file also has English and Japanese translations, linked from the tabs of its page.",
        },
        "draft_note": (
            'Machine-generated translation (by LLM agents, then checked and reviewed as '
            'recorded in <a href="{url}/blob/main/translations/DONE.md">DONE.md</a>); it has not been '
            'reviewed by translators or scholars.'
        ),
        "verse_note": "  The verse is translated line for line, as a reading aid beside the original.",
        "grammar_note": (
            'Grammar commentary generated by an LLM (recorded in '
            '<a href="{url}/blob/main/grammar/DONE.md">DONE.md</a>); it has not been '
            'reviewed by translators or scholars.'
        ),
        "grammar_contents": "The cantos also have grammar commentaries in English and Japanese, linked from the tabs of their pages.",
        "grammar_el_note": (
            '  The Modern Greek it compares is a line-for-line translation of the Greek, '
            'also generated by an LLM (recorded in '
            '<a href="{url}/blob/main/verse/DONE.md">verse/DONE.md</a>), with no printed source.'
        ),
        "grammar_el_contents": "  Further commentaries compare the Greek with a Modern Greek translation.",
        "sic_title": "Printed: {printed}",
        "sic_added": "Missing in the original edition",
        "sic_removed": "Printed in addition: {printed}",
        "sic_corrigenda": " (in the corrigenda of the book)",
        "sic_footer": '<span class="sic">Highlighted</span> words correct a misprint in the original edition; the printed form is shown on hover.',
        "license_heading": "License",
        "license": 'The books are in the public domain.  The transcriptions and translations on this site, like the rest of the repository, are dedicated to the public domain under <a href="https://creativecommons.org/publicdomain/zero/1.0/">CC0 1.0</a>: they may be used, including copying and changing them, without asking permission.',
    },
    "ja": {
        "home": "index-ja.html",
        "books": "書籍",
        "book": "書籍",
        "the_books": "書籍",
        "subtitle": "付録：英語・現代ギリシア語・エスペラントの解説",
        "commentaries": "付録（解説）",
        "commentary_titles": "{name}による解説",
        "commentary_intro": "ダンテのイタリア語原文を各種言語に逐行で試訳し、それを引用して各歌の解説をそれぞれの言語で作成しました。いずれも LLM による生成物で（解説はその後、上記の公刊注釈書と照合して補正）、底本がないため、付録として載せています。なお、ここでの現代ギリシア語訳は、ギリシア語訳との比較に用いたもの（ムスルス訳からの重訳）とは別に、イタリア語から直接訳したものです。",
        "commentary_ja": '<a href="{url}">日本語による解説</a>（外部サイト「神曲 対訳注釈」）',
        "volumes": "各巻",
        "source": "底本",
        "contents": "目次",
        "pages": "ページ",
        "cantos": "歌",
        "language": "言語",
        "lang_names": {"en": "英語", "ja": "日本語"},
        "footer": "パブリックドメインの書籍の翻刻（ページ画像と照合済み）。",
        "github": "GitHub のソース",
        "variants": {
            "": {"en": "英語", "grc": "ギリシア語", "la": "ラテン語", "it": "イタリア語"},
            "en": "英語",
            "ja": "日本語",
            "en-grammar": "英語（文法解説）",
            "en-grammar-el": "英語（現代語比較）",
            "ja-grammar": "日本語（文法解説）",
            "ja-grammar-el": "日本語（現代語比較）",
        },
        "translated": {
            "en": "各ファイルには日本語訳があり、ページのタブから切り替えられます。日本語訳のページでも詩はイタリア語と英訳のままで、英訳の段落ごとに日本語訳を添えています。",
            "grc": "各ファイルには英訳と日本語訳があり、ページのタブから切り替えられます。",
        },
        "draft_note": (
            'LLM エージェントによる機械翻訳です（点検と見直しの記録は '
            '<a href="{url}/blob/main/translations/DONE.md">DONE.md</a>）。'
            '翻訳者や研究者による校閲は受けていません。'
        ),
        "verse_note": "詩は原文の傍らで読むための逐行訳です。",
        "grammar_note": (
            'LLM が生成した文法解説です（記録は '
            '<a href="{url}/blob/main/grammar/DONE.md">DONE.md</a>）。'
            '翻訳者や研究者による校閲は受けていません。'
        ),
        "grammar_contents": "各歌には英語と日本語の文法解説があり、ページのタブから切り替えられます。",
        "grammar_el_note": (
            '比較している現代ギリシア語は、ギリシア語を行ごとに訳したもので、これも LLM が生成しました（記録は '
            '<a href="{url}/blob/main/verse/DONE.md">verse/DONE.md</a>）。印刷された底本はありません。'
        ),
        "grammar_el_contents": "ギリシア語を現代ギリシア語訳と比べた解説もあります。",
        "sic_title": "原著の表記: {printed}",
        "sic_added": "原著で欠落",
        "sic_removed": "原著の余分な表記: {printed}",
        "sic_corrigenda": "（原著の正誤表で訂正）",
        "sic_footer": '<span class="sic">網掛け</span>の語は原著の誤植を正したもの。カーソルを載せると原著の表記を示す。',
        "license_heading": "ライセンス",
        "license": '書籍はパブリックドメインです。このサイトの翻刻と翻訳は、リポジトリのほかの部分と同じく <a href="https://creativecommons.org/publicdomain/zero/1.0/deed.ja">CC0 1.0</a> によってパブリックドメインに提供されており、複製や改変を含め、許可を求めることなく利用できます。',
    },
}
UI["ja"]["translated"]["la"] = UI["ja"]["translated"]["grc"]
UI["en"]["translated"]["la"] = UI["en"]["translated"]["grc"]


def ui_lang(variant: str) -> str:
    """The language of the wording of a page of a variant."""
    return "ja" if variant.split("-")[0] == "ja" else "en"

# The books of the site, in the order of the sidebar: a key (the directory
# on the site), the name of a book of several volumes, and its volumes: the
# directory of texts/, the directory on the site and the short name of a
# volume within its book.  A book of one volume is named by the heading of
# its README.
BOOKS = [
    ("en", None, "en", [("en", "texts/en", None)]),
    (
        "temple",
        "The Temple Classics (1903, 1904, 1899)",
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

# The titles of the files in Japanese, where the heading of the Japanese
# translation is not one: a canto is 第N歌.
LABELS_JA = {
    "en/001-title-page": "扉",
    "en/003-preface-second-and-third-editions": "第2版・第3版への序文",
    "en-oelsner/001-title-page": "扉",
    "en-oelsner/038-plan-of-concentric-spheres": "図I：同心球の配置図",
    "en-oelsner/039-section-of-the-universe": "図II：回転する8つの天の断面図",
    "en-purgatorio/001-title-page": "扉",
    "en-purgatorio/037-general-editorial-note": "編集に関する一般的注記",
    "en-paradiso/001-title-page": "扉",
    "en-paradiso/036-epigraph": "題辞",
    "en-paradiso/037-general-editorial-note": "編集に関する一般的注記",
    "grc/001-title-page": "扉",
    "la/001-title-page": "扉",
    "la/002-dedication-to-leo-xiii": "レオ13世への献辞",
    "la/006-epistola": "献呈書簡",
    "la/042-purgatorio-preambula": "序論",
    "la/109-appendix": "注釈断片（バルトロメオ・ダ・コッレ）",
}

# The Japanese of the names that the READMEs give in English: the Temple
# Classics, the short names of its volumes, the parts of the Contents and
# the heads of their tables.
BOOK_NAMES_JA = {"temple": "テンプル・クラシックス（1903、1904、1899）"}
SHORT_JA = {"Inferno": "地獄篇", "Purgatorio": "煉獄篇", "Paradiso": "天国篇"}
PARTS_JA = {
    "Front matter": "前付",
    "The Inferno": "地獄篇",
    "The Purgatorio": "煉獄篇",
    "The Paradiso": "天国篇",
    "Notes": "注",
    "Back matter": "後付",
    "End matter": "後付",
    "Appendix and index": "付録と索引",
}
HEADS_JA = {
    "Section": "節",
    "Canto": "歌",
    "Pages": "ページ",
    "First line": "冒頭行",
    "After the notes": "注の後",
    "Essay": "論考",
}
HEADS_EN = {v: k for k, v in HEADS_JA.items()}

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
# A number may be a misprint, `{{29|28}}`, rendered by then (sic()).
VNUM = r'(\d+|<span class="sic"[^>]*>\d+</span>)'
VNUM_END_RE = re.compile(rf"^(.*\S) {VNUM}((?: ?<!-- label: .*? -->)*)(\\?)$")
VNUM_LEAD_RE = re.compile(rf"^{VNUM} (?=\S)")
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
    variants: list[str] = field(default_factory=lambda: [""])  # the pages it has
    pages: dict[str, list[dict]] = field(default_factory=dict)  # by variant
    section_html: str = ""
    heading_html: str = ""  # the title of the transcription, with a misprint in it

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
        if variant in GRAMMARS:
            lang, _, target = variant.partition("-grammar")
            if not target:
                return GRAMMAR_DIR / lang / self.volume / f"{self.stem}.md"
            # against a translation (-el): by canticle and canto
            source = f"{target[1:]}-{self.volume}"
            canticles = SOURCES.get(self.volume, {}).get("canticles", ())
            if self.canto is None or len(canticles) != 1:
                return GRAMMAR_DIR / lang / source / f"{self.stem}.md"  # none
            return GRAMMAR_DIR / lang / source / canticles[0] / f"{self.canto:02d}.md"
        if variant:
            return TRANSLATIONS_DIR / variant / self.volume / f"{self.stem}.md"
        return self.src

    def name(self, variant: str) -> str:
        """The name of the page of a variant, beside the others."""
        return f"{self.stem}{'-' + variant if variant else ''}.html"

    def outs(self, variant: str) -> str:
        return f"{self.out_dir}/{self.name(variant)}"

    def nearest(self, variant: str) -> str:
        """The variant of this file to link to from a page of `variant`: a
        file without a grammar commentary is linked in the translation into
        the language of the commentary, or else as transcribed."""
        if variant in self.variants:
            return variant
        lang = variant.split("-")[0]
        return lang if lang in self.variants else ""

    def link(self, variant: str) -> str:
        return self.outs(self.nearest(variant))

    def title(self, variant: str) -> str:
        return self.titles[self.nearest(variant)]


@dataclass
class Volume:
    key: str  # directory of texts/
    out_dir: str
    name: str  # heading of its README
    short: str | None  # name within its book
    files: list[TextFile] = field(default_factory=list)
    contents: list[dict] = field(default_factory=list)  # parts of the README
    variants: list[str] = field(default_factory=lambda: [""])  # of every file
    grammars: list[str] = field(default_factory=list)  # of its cantos
    names: dict[str, str] = field(default_factory=dict)  # by language
    shorts: dict[str, str] = field(default_factory=dict)  # by language

    @property
    def out(self) -> str:
        return f"{self.out_dir}/index.html"

    def index(self, lang: str) -> str:
        return f"{self.out_dir}/{UI[lang]['home']}"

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
    names: dict[str, str] = field(default_factory=dict)  # by language

    @property
    def out(self) -> str:
        return f"texts/{self.key}/index.html"

    def index(self, lang: str) -> str:
        """The page of the book: of its volume, if it has only one."""
        if self.single:
            return self.volumes[0].index(lang)
        return f"texts/{self.key}/{UI[lang]['home']}"

    @property
    def single(self) -> bool:
        return len(self.volumes) == 1


def page_id(label: str) -> str:
    return "p-" + label.strip("[]").lower()


# --- links --------------------------------------------------------------

# The language of the original of each volume, that of its book.
VOLUME_LANGS: dict[str, str] = {
    key: lang for _, _, lang, vols in BOOKS for key, _, _ in vols
}
VOLUME_DIRS: dict[str, str] = {
    key: out_dir for _, _, _, vols in BOOKS for key, out_dir, _ in vols
}


def site_target(repo_path: str, lang: str = "en") -> str | None:
    """The page on the site that publishes a repository file, if any: in
    `lang`, the language of the page that links to it, where the file has
    a page in it (a Japanese page links to the Japanese pages)."""
    if lang == "ja" and repo_path in ("README.md", "translations/ja/README.md"):
        return "index-ja.html"
    m = re.fullmatch(r"(?:texts|translations/ja)/([^/]+)/(?:README\.md)?", repo_path)
    if m and m.group(1) in VOLUME_DIRS:
        return f"{VOLUME_DIRS[m.group(1)]}/{UI[lang]['home']}"
    m = re.fullmatch(r"texts/([^/]+)/(\d{3}-[^/]+)\.md", repo_path)
    if m and m.group(1) in VOLUME_DIRS:
        if lang == "ja" and (TRANSLATIONS_DIR / "ja" / m.group(1) / f"{m.group(2)}.md").exists():
            return f"{VOLUME_DIRS[m.group(1)]}/{m.group(2)}-ja.html"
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
    lang = "ja" if re.search(r"-ja(?:-grammar(?:-el)?)?\.html$", out) else "en"
    target = None if repo else site_target(repo_path, lang)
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
            heads = [HEADS_EN.get(h, h) for h in ((th.text or "").strip() for th in table.iter("th"))]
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


def fn_ref(label: str, anchor: bool = True) -> str:
    """A footnote reference; the Japanese beside the English refers to the
    same note without an anchor of its own."""
    rid = f' id="fnref-{label}"' if anchor else ""
    return (
        f'<sup class="fnref"{rid}>'
        f'<a href="#fn-{label}">{note_number(label)}</a></sup>'
    )


# A gloss mark of Serravalle's Italian, `(1)`, outside any tag (a misprinted
# one is in a span of sic(), the printed form in its title).
GLOSS_MARK_RE = re.compile(r"(<[^>]*>)|\((\d+)\)")
GLOSS_SPACE_RE = re.compile(r'\s+((?:<span class="sic"[^>]*>)?<sup class="gloss-mark">)')


def gloss_marks(line: str) -> str:
    """Set the gloss marks of a line of Serravalle's Italian superscript,
    without the space printed before them; the glosses below the verse
    (`(1) via — (2) v'eran`) are left as printed."""
    line = GLOSS_MARK_RE.sub(
        lambda m: m.group(1) or f'<sup class="gloss-mark">({m.group(2)})</sup>', line)
    return GLOSS_SPACE_RE.sub(r"\1", line)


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

    def anchor(shown: str, cls: str) -> str:
        n = re.sub(r"<[^>]*>", "", shown)
        if n in seen:
            return f'<a class="{cls}" href="#{prefix}{n}">{shown}</a>'
        seen.add(n)
        return f'<a class="{cls}" id="{prefix}{n}" href="#{prefix}{n}">{shown}</a>'

    def next_number(line: str) -> bool:
        """A line of verse alone in its block (Carlyle's last line of a
        canto, after the prose of its page) is known by its number, the
        next one printed."""
        m = VNUM_END_RE.match(line)
        last = max((int(n) for n in seen), default=0)
        return bool(m) and last < int(re.sub(r"<[^>]*>", "", m.group(2))) <= last + 5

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
                    lines[k] = anchor(m.group(1), "vnum-lead") + gloss_marks(line[m.end():])
                else:
                    lines[k] = gloss_marks(line)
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


def drop_title(body: str, title: str) -> tuple[str, str]:
    """Drop the heading of the file that repeats the title of the page:
    (the body, the heading as written, with any misprint, or "")."""
    for m in re.finditer(r"^# (.*)\n\n?", body, re.M):
        if fixed(m.group(1)) == title:
            return body[:m.start()] + body[m.end():], m.group(1)
    return body, ""


def sic(m: re.Match, lang: str) -> str:
    """A misprint of the book, `{{printed|fixed}}`: the corrected form
    shaded, with the printed form in its title (or that the book omits it,
    or prints more), and whether the book's own corrigenda give it."""
    ui = UI[lang]
    printed, lists, text = m.groups()
    title = (ui["sic_title"].format(printed=printed) if printed and text
             else ui["sic_removed"].format(printed=printed) if printed else ui["sic_added"])
    if lists:
        title += ui["sic_corrigenda"]
    cls = "sic" if text else "sic sic-removed"
    return f'<span class="{cls}" title="{escape(title)}">{text}</span>'


# Text that Markdown leaves as it is (a line of verse, mostly): no marks of
# Markdown, entities or HTML, line breaks, or a number that starts a list.
PLAIN_RE = re.compile(r"(?:&emsp;)?(?!\d+\.)[^*_\[\]`<>\\!&#|+=~\n-]*")


def inline(text: str, src: Path, out: str) -> str:
    if PLAIN_RE.fullmatch(text) and text == text.strip():
        return text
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
        rows = fixed(next(GRC_DIR.glob(f"*-canto-{canto:02d}.md")).read_text()).split("\n")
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
                    text = gloss_marks(line.text) if lang == "it" else line.text
                    rows_html.append(row("" if k else str(n), "t", indent + text,
                                         indent + texts[lang][line.no - 1],
                                         "" if k else ' class="tercet"', lang, lang == "it"))
        key = f"VERSE{len(stash)}X"
        stash[key] = '<table class="verse-pair">' + "".join(rows_html) + "</table>"
        return key

    return re.sub(REF_RE.pattern.strip("^$"), table, body)


def block_kind(block: str) -> str:
    """The kind of a block of a section file, to pair the English with its
    Japanese: a page comment as it is, a heading by its level, a footnote
    by its label, an image, verse, or a paragraph."""
    b = block.strip()
    if b.startswith("<!--"):
        return b
    if b.startswith("#"):
        return b.split(" ", 1)[0]
    if b.startswith("[^"):
        return b.split(":", 1)[0]
    if b.startswith("!["):
        return "image"
    return "verse" if is_verse(b) else "paragraph"


# A short note on a line in Carlyle's cantos (`130\. Introcque, ...`).
VERSE_NOTE_RE = re.compile(r"^\d{1,3}\\\. ")


def pair_blocks(en: list[str], ja: list[str]) -> list[tuple[str | None, str | None]]:
    """Pair the blocks of an English file with those of its Japanese
    translation, which keeps its blocks with the paragraphs joined over
    the pages and leaves out the Italian verse (see translations/README.md):
    page by page, by their kinds.  Where verse and paragraphs stand alike
    in both, they pair as they stand (lines of the title pages that are a
    paragraph in Japanese); a run that does not pair is tried so, and else
    left unpaired, None on the other side."""
    import difflib

    def kinds(bs: list[str], loose: bool = False) -> list[str]:
        ks = [block_kind(b) for b in bs]
        return ["text" if loose and k in ("verse", "paragraph") else k for k in ks]

    def merge(en: list[str], ja: list[str], loose: bool = False) -> list[tuple]:
        if kinds(en, True) == kinds(ja, True):
            return list(zip(en, ja))
        out: list[tuple] = []
        matcher = difflib.SequenceMatcher(None, kinds(en, loose), kinds(ja, loose), autojunk=False)
        for op, i1, i2, j1, j2 in matcher.get_opcodes():
            if op == "equal":
                out += zip(en[i1:i2], ja[j1:j2])
            elif not loose and i1 < i2 and j1 < j2:
                out += merge(en[i1:i2], ja[j1:j2], loose=True)
            else:
                out += [(e, None) for e in en[i1:i2]] + [(None, j) for j in ja[j1:j2]]
        return out

    def pages_of(bs: list[str]) -> list[list[str]]:
        """The blocks by page: each run starts at a page comment."""
        runs: list[list[str]] = [[]]
        for b in bs:
            if b.lstrip().startswith("<!--") and runs[-1]:
                runs.append([])
            runs[-1].append(b)
        return runs

    en_pages, ja_pages = pages_of(en), pages_of(ja)
    heads = lambda runs: [r[0].strip() if r[0].lstrip().startswith("<!--") else "" for r in runs]
    out: list[tuple] = []
    matcher = difflib.SequenceMatcher(None, heads(en_pages), heads(ja_pages), autojunk=False)
    for op, i1, i2, j1, j2 in matcher.get_opcodes():
        if op == "equal":
            for e, j in zip(en_pages[i1:i2], ja_pages[j1:j2]):
                out += merge(e, j)
        else:
            out += merge(sum(en_pages[i1:i2], []), sum(ja_pages[j1:j2], []))
    return out


def beside(tf: TextFile, stash: dict[str, str]) -> str:
    """The Japanese page of a file of an English book: its Japanese
    translation, with the poem as in the English book: the Italian verse,
    and the English translation of it, each paragraph followed by its
    Japanese.  The rest (the front and back matter, the argument, the
    notes and footnotes) is in Japanese only.  The English of the poem is
    the prose of a canto after its argument (in the Temple Classics from
    the first band of text of a spread, `<!-- p. 2 (014), text -->`), up
    to its Notes, but for the notes of the Temple Classics at the foot of
    a spread (`, notes`) and Carlyle's short notes on lines
    (VERSE_NOTE_RE)."""
    src, out = tf.srcs("ja"), tf.outs("ja")

    def load(text: str) -> list[str]:
        text = drop_figure_words(JOINED_RE.sub("", SCAN_RE.sub("", text)), tf)
        return [b for b in md_blocks(text) if b.strip()]

    def stashed(block: str, lang: str, cls: str, anchor: bool) -> str:
        """A paragraph of the poem, rendered apart in its language."""
        if anchor:
            text = place_labels(block)
        else:
            text = LABEL_RE.sub("", block)
        text = FN_REF_RE.sub(lambda r: fn_ref(r.group(1), anchor=anchor), hard_breaks(text))
        key = f"POEM{len(stash)}X"
        stash[key] = f'<div class="{cls}" lang="{lang}">{render(text, src, out)}</div>'
        return key

    state = "front"  # front, argument, poem, notes
    band = ""
    blocks: list[str] = []
    for e, j in pair_blocks(load(join_paragraphs(tf.src)[0]), load(src.read_text())):
        kind = block_kind(e if e is not None else j)
        if kind.startswith("<!--"):
            if e is not None:
                band = "notes" if e.rstrip().endswith(", notes -->") else ""
                if state == "argument" and (tf.volume == "en" or e.rstrip().endswith(", text -->")):
                    state = "poem"
                blocks.append(e)
            continue
        if kind == "##" and e is not None:
            title = e.split(" ", 1)[1].strip()
            if tf.canto is not None and title == "Argument":
                state = "argument"
            elif title == "Notes":
                state = "notes"
        if (
            e is not None and j is not None and kind == "paragraph"
            and state == "poem" and band != "notes" and not VERSE_NOTE_RE.match(e)
        ):
            blocks += [stashed(e, "en", "original", True), stashed(j, "ja", "beside", False)]
        elif j is not None:
            blocks.append(j)
        elif kind == "verse":  # the Italian, which is not translated
            blocks.append(e)
    return "\n\n".join(blocks) + "\n"


def preprocess(body: str, tf: TextFile, lang: str, stash: dict[str, str], variant: str = "") -> str:
    src, out = tf.srcs(variant), tf.outs(variant)
    paired = variant == "ja" and lang == "en"
    if paired:
        src, body = tf.src, beside(tf, stash)
    body = SCAN_RE.sub("", body)
    body = JOINED_RE.sub("", body)
    body, heading = drop_title(body, tf.titles[variant])
    if not paired:  # dropped by beside()
        body = drop_figure_words(body, tf)
    if variant:  # the misprints are shown in the transcription only
        body = fixed(body)
    else:
        body = SIC_RE.sub(lambda m: sic(m, "en"), body)
        if SIC_RE.search(heading):  # the title of the page, as printed
            parts, pos = [], 0
            for m in SIC_RE.finditer(heading):
                parts += [escape(heading[pos:m.start()], quote=False), sic(m, "en")]
                pos = m.end()
            tf.heading_html = "".join(parts) + escape(heading[pos:], quote=False)
    body = extract_footnotes(body, src, out, stash)
    if variant and not paired:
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
    # Twice: the Japanese of a footnote is in its note.
    for _ in range(2):
        for key, note in stash.items():
            html = html.replace(f"<p>{key}</p>", note)
    # Verse paragraphs leave room for their numbers in the margin.
    return PARA_RE.sub(
        lambda m: ('<p class="verse">' if 'class="vnum' in m.group(1) else "<p>")
        + m.group(1) + "</p>",
        html,
    )


def render_grammar(tf: TextFile, variant: str) -> str:
    """A grammar commentary, its quote references expanded from the sources
    and verse/; in Japanese, its prose references with the English of the
    commentary in English."""
    src, out = tf.srcs(variant), tf.outs(variant)
    english = tf.srcs("en" + variant[2:]) if variant.startswith("ja-") else None
    tf.pages[variant] = []
    text = src.read_text()
    # The English prose and its Japanese, the paragraph after its reference,
    # are set as on the Japanese pages of the English books (.beside): marked
    # here, as the reference is expanded into the English.
    japanese: list[str] = []

    def mark(m: re.Match) -> str:
        japanese.append(m.group(2))
        n = len(japanese) - 1
        return f"BESIDEEN{n}X\n\n{m.group(1)}\n\nBESIDEJA{n}X\n"

    text = re.sub(r"^(<!-- prose .*-->)\n\n((?:.+\n)+)", mark, text, flags=re.M)
    stash: dict[str, str] = {}

    def verse_table(m: re.Match) -> str:
        """A quote of lines with their translation (Musurus's Greek,
        Serravalle's Latin and the Italian with it), as a table of the lines
        and their translations, as on the pages of the translations.  A
        quote with the Modern Greek (el-grc) is a table of the Greek and its
        English (verse/en/grc/), with a table of the Modern Greek below it
        (.verse-modern), so that the two stand one under the other, as the
        Italian and the Latin do; beside the Modern Greek is the Japanese of
        the Greek (verse/ja/grc/) on the Japanese pages, and nothing on the
        English ones."""
        source, spec, verse = m.groups()
        if not verse:
            return m.group(0)
        canticle, canto = canto_of(src, source)
        lines = originals(source, canticle, canto)
        lang = {"la-it": "it", "la-la": "la"}.get(source, source)
        vlang, vsource = verse.split("/", 1)
        numbers = parse_spec(spec)

        def table(
            left: list[str], llang: str, right: list[str] | None, rlang: str, cls: str = ""
        ) -> str:
            rows = "".join(
                f'<tr><td class="pair-num">{n}</td>'
                f'<td class="pair-original" lang="{llang}">{inline(a, src, out)}</td>'
                + (f'<td class="pair-translation" lang="{rlang}">{inline(b, src, out)}</td></tr>'
                   if right else '<td class="pair-translation"></td></tr>')
                for n, a, b in zip(numbers, left, right or left)
            )
            return f'<table class="verse-pair{cls}">{rows}</table>'

        def translated(code: str) -> list[str]:
            texts = translations(f"{code}/{vsource}", canticle, canto)
            return [texts[n - 1] for n in numbers]

        original = [lines[n] for n in numbers]
        if vlang == "el":
            ja = translated("ja") if variant.startswith("ja-") else None
            html = (table(original, lang, translated("en"), "en") + "\n"
                    + table(translated("el"), "el", ja, "ja", " verse-modern"))
        else:
            html = table(original, lang, translated(vlang), vlang)
        key = f"VERSE{len(stash)}X"
        stash[key] = html
        return key

    text = re.sub(QUOTE_REF_RE.pattern, verse_table, text, flags=re.M)
    body = expand_text(src, text, english)

    def pair(m: re.Match) -> str:
        n = int(m.group(1))
        key = f"BESIDE{n}X"
        stash[key] = (
            f'<div class="original" lang="en">{render(m.group(2), src, out)}</div>\n'
            f'<div class="beside" lang="ja">{render(japanese[n], src, out)}</div>'
        )
        return key + "\n"

    body = re.sub(r"^BESIDEEN(\d+)X\n\n((?:.+\n)+?)\n*BESIDEJA\1X\n", pair, body, flags=re.M)
    # The heading of the canto is the title of the page.
    body = re.sub(r"\A# .*\n+", "", body)
    html = render(body, src, out)
    for key, div in stash.items():
        html = html.replace(f"<p>{key}</p>", div)
    if re.search(r"(?:BESIDE(?:EN|JA)?|VERSE)\d+X", html):
        print(f"warning: {src.relative_to(ROOT)}: a prose paragraph or a quote left")
    return html


# The superscript figures kept in texts/: those of the genealogical tables of
# the Temple Classics (`Alberto,¹`, and below the table `¹ Purg. xviii.
# 121.`), and Serravalle's ordinal `II⁰`.
SUPERSCRIPT_RE = re.compile("[⁰¹²³⁴⁵⁶⁷⁸⁹]+")


def superscript(m: re.Match) -> str:
    digits = m.group().translate(str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹", "0123456789"))
    return f'<sup class="sup-mark">{digits}</sup>'


def render_text(tf: TextFile, lang: str, variant: str = "") -> str:
    if variant in GRAMMARS:
        return render_grammar(tf, variant)
    stash: dict[str, str] = {}
    src, out = tf.srcs(variant), tf.outs(variant)
    tf.pages[variant] = []
    body = preprocess(src.read_text(), tf, lang, stash, variant)
    html = postprocess(render(body, src, out), stash)
    if tf.volume.startswith("en-") or tf.volume == "la":
        html = SUPERSCRIPT_RE.sub(superscript, html)
    if variant == "ja" and lang == "en":  # the Italian verse on a Japanese page
        html = html.replace('<p class="verse">', '<p class="verse" lang="it">')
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
    ja_readme = TRANSLATIONS_DIR / "ja" / key / "README.md"
    vol.names = {
        "en": vol.name,
        "ja": ja_readme.read_text().splitlines()[0].lstrip("# ").strip() if ja_readme.exists() else vol.name,
    }
    vol.shorts = {"en": short, "ja": SHORT_JA.get(short, short)}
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
            if tf.srcs("ja").exists():
                heading = re.search(r"^# (.+)$", tf.srcs("ja").read_text(), re.M)
                tf.titles["ja"] = (
                    f"第{tf.canto}歌" if tf.canto is not None
                    else LABELS_JA.get(f"{key}/{stem}", heading.group(1) if heading else label)
                )
            html = render(section, tf.src, tf.out) if section else ""
            tf.section_html = html.removeprefix("<p>").removesuffix("</p>")
            vol.files.append(tf)
            part["rows"].append((tf, cells))
    vol.contents = [p for p in vol.contents if p["rows"]]
    vol.variants += [v for v in TRANSLATIONS if (TRANSLATIONS_DIR / v / key).is_dir()]
    for tf in vol.files:
        tf.variants = list(vol.variants)
        for g in GRAMMARS:
            if tf.srcs(g).exists():
                # after the page in the language of the commentary
                lang = g.split("-")[0]
                before = [v for v in tf.variants if (v.split("-")[0] or VOLUME_LANGS[key]) == lang]
                i = tf.variants.index(before[-1]) + 1 if before else len(tf.variants)
                tf.variants.insert(i, g)
                tf.titles[g] = tf.titles.get(lang, tf.titles[""])
    vol.grammars = [g for g in GRAMMARS if any(g in tf.variants for tf in vol.files)]
    return vol


def volume_intro(key: str, lang: str = "en") -> tuple[Path, str, str]:
    """The README of a volume: its first paragraph, the description of the
    book, and apart from it its sections other than the notes on reading
    the files and the contents.  In Japanese, translations/ja/DIR/README.md,
    whose first paragraph tells what it is the draft of, and the
    description after it, and its sections; the English, while there is no
    Japanese."""
    src = TRANSLATIONS_DIR / "ja" / key / "README.md"
    if lang == "en" or not src.exists():
        src = TEXTS_DIR / key / "README.md"
        lang = "en"
    head, *sections = re.split(r"\n(?=## )", src.read_text().split("\n", 1)[1])
    first = head.strip().split("\n\n")[1 if lang == "ja" else 0]
    keep = [s for s in sections if not s.startswith(("## Reading the files", "## Contents"))]
    return src, first, "\n\n".join(keep)


def volume_contents(vol: Volume, lang: str = "en") -> str:
    """The Contents of a README as Markdown: its tables without the File
    column, the first cell of each row linked to the page of its file.  In
    Japanese the headings, and the first cells as the titles of the
    Japanese pages; the other cells are as in the README."""
    out = []
    for part in vol.contents:
        if part["heading"]:
            heading = PARTS_JA.get(part["heading"], part["heading"]) if lang == "ja" else part["heading"]
            out.append(f"### {heading}\n")
        heads = [h for h in part["heads"] if h != "File"]
        out.append("| " + " | ".join(HEADS_JA[h] if lang == "ja" else h for h in heads) + " |")
        out.append("|" + "---|" * len(heads))
        for tf, cells in part["rows"]:
            row = [cells[h] for h in heads]
            if lang == "ja" and "ja" in tf.titles:
                row[0] = tf.titles["ja"]
            row[0] = f"[{row[0]}]({tf.stem}.md)"
            out.append("| " + " | ".join(row) + " |")
        out.append("")
    return "\n".join(out)


JA_README = TRANSLATIONS_DIR / "ja" / "README.md"


def root_section(name: str, src: Path = ROOT / "README.md") -> str:
    root = src.read_text() + "\n## "
    return re.search(rf"\n## {name}\n(.*?)\n## ", root, re.S).group(1).strip()


def landing(lang: str) -> tuple[Path, str, str]:
    """The landing page: the README it comes from, the site title and the
    introduction (the three paragraphs under the heading of the root README; in
    Japanese, translations/ja/README.md, its heading and its section
    このサイトについて)."""
    if lang == "ja" and JA_README.exists():
        title = JA_README.read_text().splitlines()[0].lstrip("# ").strip()
        return JA_README, title, root_section("このサイトについて", JA_README)
    return ROOT / "README.md", SITE_TITLE, "\n\n".join((ROOT / "README.md").read_text().split("\n\n")[1:4])


# The groups of the Source section of the root README, by the start of
# their heading line: a book, or the Temple Classics, whose list has an
# item for each volume.
SOURCE_GROUPS = {
    "Latin": "la",
    "Ancient Greek": "grc",
    "English (Carlyle": "en",
    "English (The Temple": "temple",
    # The Japanese of the section, in translations/ja/README.md (底本).
    "ラテン語": "la",
    "古代ギリシア語": "grc",
    "英語（カーライル": "en",
    "英語（テンプル": "temple",
}


def root_sources(lang: str = "en") -> tuple[Path, dict[str, str]]:
    """The Source section of the root README split by book: for each, its
    heading line and paragraphs (the introduction) and its list.  The list
    of the Temple Classics is split by volume, keyed by the texts/ directory
    named in each item."""
    groups: dict[str, list[list[str]]] = {}
    current = None
    src = ROOT / "README.md"
    section = "Source"
    if lang == "ja" and JA_README.exists():
        src, section = JA_README, "底本"
    for chunk in root_section(section, src).split("\n\n"):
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
                vol = re.search(r"\((?:\.\./\.\./)?texts/([^/]+)/\)", item).group(1)
                out[vol] = item
        else:
            out[key] = "\n\n".join([*intro, items])
    return src, out


def tab_label(name: str) -> Markup:
    """The name of a variant on its tab: a qualifier in parentheses (the
    grammar commentaries) goes on a second line, to keep the tabs narrow."""
    if m := re.fullmatch(r"(.+?) ?([(（].+[)）])", name):
        return Markup(f"{escape(m.group(1))}<br>{escape(m.group(2))}")
    return Markup(escape(name))


# --- build --------------------------------------------------------------


# --- commentaries (appendix) ---------------------------------------------

COMMENTARY_DIR = ROOT / "commentary"
CANTICLES = ["inferno", "purgatorio", "paradiso"]


@dataclass
class Commentary:
    """The commentaries of commentary/KEY/ on the Italian, with the
    translation of verse/KEY/it/ that they quote."""

    key: str
    names: dict[str, str]
    # canticle -> [(canto, title of its commentary)]
    cantos: dict[str, list[tuple[int, str]]] = field(default_factory=dict)

    @property
    def ui(self) -> dict:
        """The wording of its pages, in the language of the commentary."""
        return COMMENTARY_UI[self.key]

    @property
    def index(self) -> str:
        return f"commentary/{self.key}/index.html"

    def src(self, canticle: str, canto: int) -> Path:
        return COMMENTARY_DIR / self.key / canticle / f"{canto:02d}.md"

    def out(self, canticle: str, canto: int) -> str:
        return f"commentary/{self.key}/{canticle}/{canto:02d}.html"

    def title(self, lang: str) -> str:
        return UI[lang]["commentary_titles"].format(name=self.names[lang])

    def pages(self) -> list[tuple[str, int, str]]:
        """(canticle, canto, title) of every page, in order."""
        return [(c, n, t) for c in CANTICLES for n, t in self.cantos[c]]


# The languages of the commentaries (the appendix), in the order of the
# site.
COMMENTARIES = {
    "en": {"en": "English", "ja": "英語"},
    "el": {"en": "Modern Greek", "ja": "現代ギリシア語"},
    "eo": {"en": "Esperanto", "ja": "エスペラント"},
}

# The commentary in Japanese is a site of its own, in the same format, with
# the same paths of the cantos (inferno/05.html); its tabs link back here.
COMMENTARY_JA_URL = "https://7shi.github.io/dante-commentary/"

# The pages of a commentary (its contents page and the cantos) are worded in
# its own language, with no translation; only its title on the landing page
# and the name of the appendix in the sidebar are in the language of the site
# (UI).  "name" is that of the language on its tab.
COMMENTARY_UI = {
    "en": {
        "name": "English",
        "language": "Language",
        "appendix": "Appendix (commentaries)",
        "title": "Commentary in English",
        "intro": (
            "Dante's Italian has been given trial translations into several languages, line for line, "
            "and commentaries on each canto have been written in each language, quoting them. "
            "All of them are generated by an LLM (the commentaries then checked and revised against "
            "printed commentaries) and have no printed source, so they are given as appendices. "
            "The Modern Greek translation here is not the one compared with the Greek, which is translated "
            "from Musurus's Greek, but one made directly from the Italian."
        ),
        "note": (
            'Commentary and line-by-line translation generated by an LLM from the Italian '
            'of dante-corpus, the commentary then checked and revised against printed commentaries '
            '(recorded in <a href="{url}/blob/main/commentary/DONE.md">DONE.md</a>); '
            'they have no printed source and have not been reviewed by translators or scholars.'
        ),
        "contents": "Contents",
        "contents_note": (
            "The pages set the whole canto, line by line, in the Italian and the translation."
        ),
        "canticles": {"inferno": "Inferno", "purgatorio": "Purgatorio", "paradiso": "Paradiso"},
        "canto": "Canto {n}",
        "lines": "lines {s}–{e}",
        "line": "line {n}",
    },
    "el": {
        "name": "Νέα ελληνικά",
        "language": "Γλώσσα",
        "appendix": "Παράρτημα (σχόλια)",
        "title": "Σχόλια στα νέα ελληνικά",
        "intro": (
            "Το ιταλικό κείμενο του Δάντη μεταφράστηκε δοκιμαστικά σε διάφορες γλώσσες, στίχο προς στίχο, "
            "και σε κάθε γλώσσα γράφτηκαν σχόλια για κάθε άσμα, που παραθέτουν τη μετάφραση. "
            "Όλα έχουν παραχθεί από LLM (τα δε σχόλια ελέγχθηκαν κατόπιν και αναθεωρήθηκαν με βάση έντυπα υπομνήματα) "
            "και δεν έχουν έντυπη πηγή, γι' αυτό δίνονται ως παραρτήματα. "
            "Η νεοελληνική μετάφραση εδώ δεν είναι εκείνη που χρησιμοποιήθηκε για τη σύγκριση με την "
            "ελληνική μετάφραση του Μουσούρου (και η οποία μεταφράζει αυτήν), αλλά μια ξεχωριστή "
            "μετάφραση κατευθείαν από τα ιταλικά."
        ),
        "note": (
            'Σχόλια και μετάφραση στίχο προς στίχο από LLM, με βάση το ιταλικό κείμενο '
            'του dante-corpus, με τα σχόλια κατόπιν ελεγμένα και αναθεωρημένα με βάση έντυπα υπομνήματα '
            '(καταγράφονται στο <a href="{url}/blob/main/commentary/DONE.md">DONE.md</a>)· '
            'δεν έχουν έντυπη πηγή και δεν έχουν ελεγχθεί από μεταφραστές ή φιλολόγους.'
        ),
        "contents": "Περιεχόμενα",
        "contents_note": (
            "Κάθε σελίδα παραθέτει ολόκληρο το άσμα, στίχο προς στίχο, στα ιταλικά και σε μετάφραση."
        ),
        "canticles": {"inferno": "Κόλαση", "purgatorio": "Καθαρτήριο", "paradiso": "Παράδεισος"},
        "canto": "Άσμα {n}",
        "lines": "στίχοι {s}–{e}",
        "line": "στίχος {n}",
    },
    "eo": {
        "name": "Esperanto",
        "language": "Lingvo",
        "appendix": "Apendico (komentarioj)",
        "title": "Komentarioj en Esperanto",
        "intro": (
            "La itala teksto de Dante estis prove tradukita en plurajn lingvojn, verso post verso, "
            "kaj en ĉiu lingvo estis verkitaj komentarioj pri ĉiu kanto, kiuj citas la tradukon. "
            "Ĉiuj estas generitaj de LLM (kaj la komentarioj poste kontrolitaj kaj reviziitaj laŭ presitaj komentarioj) "
            "kaj ne havas presitan fonton, tial ili estas donitaj kiel apendicoj. "
            "La novgreka traduko ĉi tie ne estas tiu uzita por la komparo kun la greka traduko de Musuros "
            "(kaj tradukita el ĝi), sed aparta traduko rekte el la itala."
        ),
        "note": (
            'Komentario kaj laŭversa traduko generitaj de LLM el la itala teksto '
            'de dante-corpus, kun la komentario poste kontrolita kaj reviziita laŭ presitaj komentarioj '
            '(registritaj en <a href="{url}/blob/main/commentary/DONE.md">DONE.md</a>); '
            'ili ne havas presitan fonton kaj ne estis reviziitaj de tradukistoj aŭ fakuloj.'
        ),
        "contents": "Enhavo",
        "contents_note": (
            "Ĉiu paĝo donas la tutan kanton, verson post verso, en la itala kaj en la traduko."
        ),
        "canticles": {"inferno": "Infero", "purgatorio": "Purgatorio", "paradiso": "Paradizo"},
        "canto": "Kanto {n}",
        "lines": "versoj {s}–{e}",
        "line": "verso {n}",
    },
}


def load_commentaries() -> list[Commentary]:
    out = []
    for key, names in COMMENTARIES.items():
        c = Commentary(key, names)
        for canticle in CANTICLES:
            c.cantos[canticle] = []
            for path in sorted((COMMENTARY_DIR / key / canticle).glob("[0-9][0-9].md")):
                head = path.read_text().split("\n", 1)[0]
                out_path = c.out(canticle, int(path.stem))
                c.cantos[canticle].append((int(path.stem), inline(head.lstrip("# ").strip(), path, out_path)))
        out.append(c)
    return out


LINES_RE = re.compile(r"^<!-- lines (\d+)(?:-(\d+))? -->$")
SECTION_NUMBER_RE = re.compile(r"^\d+\.\s+")


@dataclass
class Unit:
    """Lines of a canto in a section of a commentary: a quote with the
    commentary that follows it (annotated), or lines no quote of the section
    covers (plain).  `lines` holds (number, Italian, translation, quoted)."""

    lines: list[tuple[int, str, str, bool]]
    body: str = ""
    annotated: bool = False


@dataclass
class Segment:
    start: int
    end: int
    heading: str
    units: list[Unit]


def render_commentary(c: Commentary, canticle: str, canto: int) -> dict:
    """A commentary set as dante-commentary sets it: the whole canto, line by
    line in the Italian and the translation, in the sections of the
    commentary, each section over the lines its range comment
    (`<!-- lines 1-12 -->` under its heading) gives.  A quote and the
    commentary after it make one unit, placed by its lines; the lines no
    quote covers stand alone, without commentary.  A quote outside the range of its
    section (a reference to lines discussed elsewhere) and a quote in the
    closing section are set in the commentary as small tables.  A commentary
    whose ranges do not tile the canto is set as sections of commentary
    only, with the whole canto after them (and a warning)."""
    src, out = c.src(canticle, canto), c.out(canticle, canto)
    lines = src.read_text().split("\n")
    if lines and lines[0].startswith("# "):
        lines = lines[1:]
    italian = originals("it", canticle, canto)
    texts = translations(f"{c.key}/it", canticle, canto)
    total = max(italian)
    stash: dict[str, str] = {}

    def verse(n: int, quoted: bool) -> tuple[int, str, str, bool]:
        return (n, inline(italian[n], src, out), inline(texts[n - 1], src, out), quoted)

    def table(numbers: list[int]) -> str:
        rows = "".join(
            f'<tr><td class="pair-num">{n}</td>'
            f'<td class="pair-original" lang="it">{inline(italian[n], src, out)}</td>'
            f'<td class="pair-translation" lang="{c.key}">{inline(texts[n - 1], src, out)}</td></tr>'
            for n in numbers
        )
        key = f"VERSE{len(stash)}X"
        stash[key] = f'<table class="verse-pair commentary-verse">{rows}</table>'
        return key

    def prose(text_lines: list[str]) -> str:
        html = render("\n".join(text_lines).strip(), src, out)
        for key, div in stash.items():
            html = html.replace(f"<p>{key}</p>", div)
        return html

    # The intro, then (heading, range or None, body lines) per section.
    heads = [i for i, line in enumerate(lines) if line.startswith("## ")]
    intro = lines[: heads[0]] if heads else lines
    sections = []
    for i, h in enumerate(heads):
        body = lines[h + 1 : heads[i + 1] if i + 1 < len(heads) else len(lines)]
        span = None
        if body and (m := LINES_RE.match(body[0])):
            span = (int(m.group(1)), int(m.group(2) or m.group(1)))
            body = body[1:]
        sections.append((lines[h][3:].strip(), span, body))
    closing = None
    if sections and sections[-1][1] is None:
        closing = sections.pop()
    expected = 1
    for _, span, _ in sections:
        if span is None or span[0] != expected:
            break
        expected = span[1] + 1
    tiles = bool(sections) and expected == total + 1
    if not tiles:
        print(f"warning: {src.relative_to(ROOT)}: the ranges of the sections do not tile the canto")

    def chunks(body: list[str]) -> tuple[list[str], list[tuple[list[int], list[str]]]]:
        """The prose before the first quote, and each quote with the prose
        after it."""
        lead: list[str] = []
        out_: list[tuple[list[int], list[str]]] = []
        for line in body:
            m = QUOTE_REF_RE.match(line)
            if m and m.group(1) == "it":
                out_.append((parse_spec(m.group(2)), []))
            else:
                (out_[-1][1] if out_ else lead).append(line)
        return lead, out_

    def inline_quotes(body: list[str]) -> list[str]:
        lead, parts = chunks(body)
        for numbers, text in parts:
            lead += ["", table(numbers), ""] + text
        return lead

    segments: list[Segment] = []
    for heading, span, body in sections:
        heading = inline(SECTION_NUMBER_RE.sub("", heading), src, out)
        if not tiles:
            segments.append(Segment(0, 0, heading, [Unit([], prose(inline_quotes(body)), True)]))
            continue
        start, end = span
        lead, parts = chunks(body)
        groups: list[tuple[list[int], list[str]]] = []
        for numbers, text in parts:
            if start <= min(numbers) and max(numbers) <= end:
                groups.append((numbers, text))
            else:
                target = groups[-1][1] if groups else lead
                target += ["", table(numbers), ""] + text
        if not groups:
            print(f"warning: {src.relative_to(ROOT)}: no quote in the range of a section")
            segments.append(Segment(start, end, heading, [
                Unit([verse(n, False) for n in range(start, end + 1)]),
                Unit([], prose(lead), True),
            ]))
            continue
        groups[0] = (groups[0][0], lead + [""] + groups[0][1])
        # A section may quote out of order: place its quotes by their lines,
        # merging those that overlap.
        groups.sort(key=lambda g: min(g[0]))
        merged: list[tuple[set[int], list[str]]] = []
        for numbers, text in groups:
            if merged and min(numbers) <= max(merged[-1][0]):
                merged[-1][0].update(numbers)
                merged[-1][1].extend([""] + text)
            else:
                merged.append((set(numbers), list(text)))
        units: list[Unit] = []
        cursor = start
        for numbers, text in merged:
            lo, hi = min(numbers), max(numbers)
            if cursor < lo:
                units.append(Unit([verse(n, False) for n in range(cursor, lo)]))
            units.append(Unit([verse(n, n in numbers) for n in range(lo, hi + 1)], prose(text), True))
            cursor = hi + 1
        if cursor <= end:
            units.append(Unit([verse(n, False) for n in range(cursor, end + 1)]))
        segments.append(Segment(start, end, heading, units))
    if not tiles:
        segments.append(Segment(1, total, "", [Unit([verse(n, False) for n in range(1, total + 1)])]))

    result = {"intro": prose(intro), "segments": segments, "closing": None}
    if closing:
        result["closing"] = (inline(closing[0], src, out), prose(inline_quotes(closing[2])))
    if any(re.search(r"VERSE\d+X", html) for html in [result["intro"]] + [
        u.body for s in segments for u in s.units
    ] + ([result["closing"][1]] if closing else [])):
        print(f"warning: {src.relative_to(ROOT)}: a quote left")
    return result


def main(parts: set[str] | None = None) -> None:
    """Build the site, or with `parts` only those parts of it (see the
    docstring of the module)."""
    env = Environment(
        loader=FileSystemLoader(TEMPLATES_DIR),
        autoescape=select_autoescape(["html"]),
        trim_blocks=True,
        lstrip_blocks=True,
    )
    env.filters["tab"] = tab_label
    books = []
    for key, name, lang, vols in BOOKS:
        volumes = [load_volume(*v) for v in vols]
        book = Book(key, name or volumes[0].name, lang, volumes)
        book.names = {"en": book.name, "ja": BOOK_NAMES_JA.get(key) or volumes[0].names["ja"]}
        books.append(book)
    commentaries = load_commentaries()

    def wanted(part: str) -> bool:
        return parts is None or part in parts

    if parts is None and DIST_DIR.exists():
        shutil.rmtree(DIST_DIR)
    (DIST_DIR / "assets").mkdir(parents=True, exist_ok=True)
    for f in STATIC_DIR.iterdir():
        shutil.copy(f, DIST_DIR / "assets" / f.name)

    # Render the text pages first: their page lists go into the sidebar.
    rendered: dict[str, str] = {}
    for book in books:
        if not wanted(book.key):
            continue
        for vol in book.volumes:
            images = TEXTS_DIR / vol.key / "images"
            if images.is_dir():
                shutil.copytree(images, DIST_DIR / vol.out_dir / "images", dirs_exist_ok=True)
            for tf in vol.files:
                for variant in tf.variants:
                    rendered[tf.outs(variant)] = render_text(tf, book.lang, variant)

    titles = {lang: landing(lang)[1] for lang in UI}

    def write(out: str, template: str, **ctx) -> None:
        """A page; `lang` is the language of its wording, and `alternates`
        the page in the other language (the landing and contents pages)."""
        base = os.path.relpath(".", os.path.dirname(out) or ".")
        base = "" if base == "." else base + "/"
        ctx.setdefault("variant", "")
        lang = ctx.setdefault("lang", ui_lang(ctx["variant"]))
        html = env.get_template(template).render(
            base=base, books=books, commentaries=commentaries, canticles=CANTICLES, site_title=titles[lang], ui=UI[lang], parts_ja=PARTS_JA, repo_url=REPO_URL, commentary_ja_url=COMMENTARY_JA_URL, **ctx
        )
        path = DIST_DIR / out
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(html)

    def alternates(page) -> list[dict]:
        return [{"lang": lang, "href": page(lang)} for lang in UI]

    for lang in UI if wanted("home") else ():
        src, _, intro = landing(lang)
        out = UI[lang]["home"]
        write(
            out,
            "index.html",
            lang=lang,
            alternates=alternates(lambda l: UI[l]["home"]),
            intro=render(intro, src, out, github=True),
        )

    for lang in UI:
        root, sources = root_sources(lang)
        for book in books:
            if not (wanted("home") or wanted(book.key)):
                continue
            if not book.single:
                out = book.index(lang)
                write(
                    out,
                    "book.html",
                    lang=lang,
                    alternates=alternates(book.index),
                    book=book,
                    intro=render(sources[book.key], root, out, github=True, repo=True),
                    current_book=book.key,
                )
            for vol in book.volumes:
                out = vol.index(lang)
                src, first, rest = volume_intro(vol.key, lang)
                contents_src = TEXTS_DIR / vol.key / "README.md"
                write(
                    out,
                    "volume.html",
                    lang=lang,
                    # the sidebar of a Japanese page links to the Japanese pages
                    variant="ja" if lang == "ja" and "ja" in vol.variants else "",
                    alternates=alternates(vol.index),
                    book=book,
                    volume=vol,
                    intro=render(first, src, out),
                    sections=render(rest, src, out),
                    source=render(sources[vol.key], root, out, github=True, repo=True),
                    contents=render(volume_contents(vol, lang), contents_src, out),
                    current_book=book.key,
                    current_volume=vol.key,
                )

    for book in books:
        if not wanted(book.key):
            continue
        for vol in book.volumes:
            for tf in vol.files:
                for variant in tf.variants:
                    lang = ui_lang(variant)
                    if variant in GRAMMARS:
                        note = UI[lang]["grammar_note"].format(url=REPO_URL)
                        if variant.endswith("-el"):
                            note += UI[lang]["grammar_el_note"].format(url=REPO_URL)
                    else:
                        note = UI[lang]["draft_note"].format(url=REPO_URL)
                        if book.lang != "en":
                            note += UI[lang]["verse_note"]
                    names = UI[lang]["variants"]
                    original_lang = ORIGINAL_LANGS.get(f"{tf.volume}/{tf.stem}", book.lang)
                    # the pages of the same variant, in the order of the volume
                    files = [f for f in vol.files if variant in f.variants]
                    i = files.index(tf)
                    write(
                        tf.outs(variant),
                        "text.html",
                        book=book,
                        volume=vol,
                        text=tf,
                        variant=variant,
                        has_sic=not variant and 'class="sic' in rendered[tf.outs(variant)] + tf.heading_html,
                        variant_names={
                            v: names[v][original_lang] if v == "" else names[v] for v in tf.variants
                        },
                        original_lang=original_lang,
                        draft_note=note,
                        article_lang=lang if variant in GRAMMARS else variant or original_lang,
                        body=rendered[tf.outs(variant)],
                        prev=files[i - 1] if i > 0 else None,
                        next=files[i + 1] if i + 1 < len(files) else None,
                        current_book=book.key,
                        current_volume=vol.key,
                        current_file=tf.stem,
                    )
    # The pages of the appendix: the sidebar and the footer in English, the
    # rest in the language of the commentary (page_lang); `alternates` are the
    # same page in every language, its tabs, the last being the page of
    # dante-commentary in Japanese (`ja`, its path there).
    def languages(page, ja: str = "") -> list[dict]:
        return [
            *({"lang": c.key, "name": c.ui["name"], "href": page(c)} for c in commentaries),
            {"lang": "ja", "name": "日本語", "href": COMMENTARY_JA_URL + ja, "external": True},
        ]

    for c in commentaries:
        if wanted("home") or wanted("commentary"):
            write(
                c.index,
                "commentary_index.html",
                lang="en",
                page_lang=c.key,
                alternates=languages(lambda o: o.index),
                commentary=c,
            )
        if not wanted("commentary"):
            continue
        pages = c.pages()
        for i, (canticle, canto, title) in enumerate(pages):
            write(
                c.out(canticle, canto),
                "commentary.html",
                lang="en",
                page_lang=c.key,
                alternates=languages(lambda o: o.out(canticle, canto), f"{canticle}/{canto:02d}.html"),
                commentary=c,
                canticle=canticle,
                canto=canto,
                title=title,
                page=render_commentary(c, canticle, canto),
                prev=pages[i - 1] if i > 0 else None,
                next=pages[i + 1] if i + 1 < len(pages) else None,
                current_canticle=canticle,
                current_canto=canto,
            )

    done = "" if parts is None else f" ({', '.join(sorted(parts))})"
    print(f"Built {DIST_DIR.relative_to(ROOT)}/{done}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Build the static site into dist/.")
    parser.add_argument(
        "parts",
        nargs="*",
        choices=["home", *(key for key, *_ in BOOKS), "commentary"],
        help="build only these parts (default: the whole site)",
    )
    args = parser.parse_args()
    main(set(args.parts) or None)
