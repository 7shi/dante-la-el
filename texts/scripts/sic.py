"""The misprint marks of the books, as ocr/{dir}/ and texts/{dir}/ write them.

A page transcription of ocr/{dir}/ marks a misprint of the book as `{{printed|fixed}}`
(`{{printed|LIST|fixed}}` when the book's own corrigenda, list LIST, fix it), and the
conversion scripts carry the marks into texts/{dir}/. A misprint in a word divided by a
line-end hyphen is marked over the whole word when the conversion joins it
(`{{assenctat|assectat}}`; a hyphen missing in print is a space there,
`{{them selves|themselves}}`).

Readers of texts/ take the fixed side with fixed().
"""

import re

# {{printed|fixed}} or {{printed|LIST|fixed}}; the bar may be escaped in a table row
MARK = re.compile(r"\{\{([^{}|]*?)\\?\|(?:([0-9]+(?:&[0-9]+)*)\\?\|)?([^{}|]*)\}\}")
# a mark at the end of a text, and a line-end hyphen after it
MARK_END = re.compile(MARK.pattern + r"(-?)$")
WORD = re.compile(r"(?:[^\W_]|['’])*")


def fixed(text):
    """The text with each misprint read as fixed."""
    return MARK.sub(r"\3", text)


def one_line(text):
    """The text with the line breaks inside a mark taken out (a mark over a whole printed
    paragraph): a line-end hyphen between letters is dropped, other breaks are spaces."""
    def unbreak(m):
        return re.sub(r"\s*\n\s*", " ", re.sub(r"(?<=[^\W\d_])-\n\s*(?=[^\W\d_])", "", m.group()))
    return MARK.sub(unbreak, text)


def transfer(source, out):
    """Carry the marks of `source` into `out`, a form of it that the conversion writes
    anew (a heading, `ΩΔΗ {{1Γ΄|ΙΓ΄}}.` -> `ᾨδὴ {{1Γ΄|ΙΓ΄}}`): each mark whose fixed side
    stands once in `out`. Returns (out, the marks not carried)."""
    left = []
    for m in MARK.finditer(source):
        p, f = m.group(1), m.group(3)
        if p.endswith(".") and f.endswith("."):
            p, f = p[:-1], f[:-1]
        # the fixed side as `out` writes it: as in the source, or in another case
        found = [x for x in re.finditer(re.escape(f), out, re.I)] if f else []
        if len(found) != 1:
            left.append(m.group())
            continue
        x = found[0]
        if x.group() != f:
            p = case_as(p, f, x.group())
        mark = "{{" + p + "|" + (m.group(2) + "|" if m.group(2) else "") + x.group() + "}}"
        out = out[:x.start()] + mark + out[x.end():]
    return out, left


def case_as(p, f, g):
    """The printed side p in the case that turned the fixed side f into g."""
    if g == f.lower():
        return p.lower()
    if g == f.capitalize():
        return p.capitalize()
    if g == f.title():
        return p.title()
    if len(p) == len(g):
        return "".join(c.upper() if d.isupper() else c.lower() for c, d in zip(p, g))
    return p


def join(head, tail, join_fixed):
    """Join `head`, whose fixed side ends in a line-end hyphen, with the next line `tail`.

    join_fixed(head, tail) joins plain text (head ending in "-"); it returns
    head[:-1] + sep + tail. When a mark ends `head` (`{{lati-|alti-}}`,
    `{{Ghibil|Ghibel}}-`, `{{them|them-}}`) or begins `tail` (`ne-` / `{{cessita|cessità}}`),
    the join is decided on the fixed side and one mark is written over the joined word, its
    printed side joined the same way. A line-end hyphen missing in the print leaves nothing
    to mark once the line break is gone (`{{them|them-}}` / `selves` gives `themselves`)."""
    hm = MARK_END.search(head)
    tm = MARK.match(tail)
    if not hm and not tm:
        return join_fixed(head, tail)
    if hm:
        pre = head[:hm.start()]
        hp, hf = hm.group(1) + hm.group(4), hm.group(3) + hm.group(4)
    else:
        w = re.search(r"(?:[^\W_]|['’])*-$", head)
        pre, hp = head[:w.start()], w.group()
        hf = hp
    if tm:
        word = WORD.match(tail, tm.end()).group()
        tp, tf = tm.group(1) + word, tm.group(3) + word
        rest = tail[tm.end() + len(word):]
    else:
        tp = tf = WORD.match(tail).group()
        rest = tail[len(tf):]
    joined = join_fixed(pre + hf, tf + rest)
    assert joined.startswith(pre) and joined.endswith(rest), (head, tail, joined)
    core = joined[len(pre):len(joined) - len(rest)]
    if hp.endswith("-"):
        p = hp[:-1] + ("-" if core == hf + tf else "") + tp
    else:
        p = hp + tp
    if p == core:
        return joined
    lst = (hm and hm.group(2)) or (tm and tm.group(2))
    lst = f"{lst}|" if lst else ""
    return f"{pre}{{{{{p}|{lst}{core}}}}}{rest}"
