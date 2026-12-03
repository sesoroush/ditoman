"""Heading order in articles (3 Dec 2026).

The older report and lesson template puts the sections of an article in <h3> straight under the page's <h1>,
so the outline jumps from level 1 to level 3 (search engines and screen readers read a missing level).
Inside <div class="lesson-content"> that has no <h2>, every <h3> becomes <h2 data-sh>. The look does not change:
every stylesheet rule written for h3 is repeated for h2[data-sh], in theme.css and in the page's own <style>
blocks, after the original rules, so the same sizes, colours and spacing apply (checked on the computed styles
and positions of every heading, fa/en/ar/zh/de, 1280 and 390 px). An <h4> stays an <h4>: as an <h3> it would
take the h3 rules of the article sections. Running it twice changes nothing.

Called by build_chrome.py for every Persian page (English and other-language pages are made from them).
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

START, END = "/* sh:start */", "/* sh:end */"
H3 = re.compile(r"(?<![\w.#-])h3(?![\w-])")
# what the browser gives an h3 by itself, so nothing of the h2 default size or margin is left
BASE = "h2[data-sh]{font-size:1.17em;margin-block:1em}\n"


def dup_css(css):
    """The extra rules: each rule that names h3 again, for the renamed headings (inside the same @media)."""
    css = re.sub(re.escape(START) + r".*?" + re.escape(END) + r"\n?", "", css, flags=re.S)
    clean = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    clean = re.sub(r"@(?:import|charset|namespace)[^;{}]*;", "", clean)
    out = []
    depth_stack = []   # @media preludes we are inside, and "rule" while inside an ordinary rule
    tok = re.compile(r"([^{}]*)\{|\}")
    for m in tok.finditer(clean):
        if m.group(0) == "}":
            if depth_stack:
                depth_stack.pop()
            continue
        pre = m.group(1).strip()
        if pre.startswith("@"):
            depth_stack.append(pre)
            continue
        # an ordinary rule: read its declarations
        end = clean.find("}", m.end())   # declarations never hold braces
        decl = clean[m.end():end]
        parts = [p.strip() for p in pre.split(",")]
        new = []
        for p in parts:
            if H3.search(p):
                new.append(H3.sub("h2[data-sh]", p))
        if new:
            rule = ",".join(new) + "{" + decl.strip() + "}"
            for media in reversed([d for d in depth_stack if d.startswith(("@media", "@supports"))]):
                rule = media + "{" + rule + "}"
            if not any(d.startswith(("@keyframes", "@font-face")) for d in depth_stack):
                out.append(rule)
        depth_stack.append("rule")   # its closing brace pops this
    return "\n".join(out)


def theme():
    path = ROOT / "theme.css"
    css = path.read_text(encoding="utf-8")
    css = re.sub(r"\n*" + re.escape(START) + r".*?" + re.escape(END) + r"\n?", "\n", css, flags=re.S).rstrip() + "\n"
    block = f"{START}\n{BASE}{dup_css(css)}\n{END}\n"
    path.write_text(css + "\n" + block, encoding="utf-8")


def _blocks(s):
    import build_en_pages as E
    for m in re.finditer(r'<(div|article|section)\b[^>]*class="lesson-content[^"]*"', s):
        end = E._end_of(s, m.start(), m.group(1))
        if end > 0:
            yield m.start(), end


def apply(s):
    changed = False
    out, pos = [], 0
    for a, b in list(_blocks(s)):
        blk = s[a:b]
        if "<h3" not in blk or re.search(r"<h2[\s>]", blk):
            continue
        blk = re.sub(r"<h3(?=[\s>])", "<h2 data-sh", blk)
        blk = blk.replace("</h3>", "</h2>")
        out.append(s[pos:a] + blk)
        pos = b
        changed = True
    if not changed and "data-sh" not in s:
        return s
    s = "".join(out) + s[pos:]

    # the page's own style blocks: the same rules again for the renamed headings
    def style(m):
        body = m.group(2)
        body = re.sub(r"\n?" + re.escape(START) + r".*?" + re.escape(END), "", body, flags=re.S)
        extra = dup_css(body)
        if extra:
            body = body.rstrip() + f"\n{START}\n{extra}\n{END}\n"
        return m.group(1) + body + m.group(3)
    return re.sub(r"(<style[^>]*>)(.*?)(</style>)", style, s, flags=re.S)
