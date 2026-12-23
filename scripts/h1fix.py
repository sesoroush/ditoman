"""One visible H1 per page, in the page's own language (3 Dec 2026).

The older bilingual pages carry two titles: <h1 lang="en"> and <h1 lang="fa">, one of them hidden by language.
Search engines and screen readers then see two H1s, the first in the wrong language. On a page whose language
is `keep`, every H1 that belongs to another language (its own lang attribute or a parent's) becomes
<div data-h1 ...>...</div><!--/h1--> with the same attributes, so styles that use classes and lang still apply.
promote() turns them back into H1s; build_en_pages calls it before making the English twin, which then
demotes the Persian title instead.

Pages whose visible title is <p class="hero-fa"> under an English <h1> (learn, prices, posts, calendar, press,
world) get that line as the H1 on the Persian page: <h1 class="hero-fa" data-was="p">; unpromote_hero()
turns it back into a <p> for the English twin.
"""
import re

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr",
        "path", "rect", "circle", "line", "polyline", "polygon", "ellipse", "stop", "use"}
TAG = re.compile(r"<!--.*?-->|<(/?)([a-zA-Z][a-zA-Z0-9]*)\b([^>]*?)(/?)>", re.S)
RAW = re.compile(r"<(script|style)\b.*?</\1>", re.S | re.I)


def _mask(s):
    keep = []
    return RAW.sub(lambda m: keep.append(m.group(0)) or f"\x00{len(keep) - 1}\x00", s), keep


def _unmask(s, keep):
    return re.sub("\x00(\\d+)\x00", lambda m: keep[int(m.group(1))], s)


def demote(s, keep):
    """H1s whose language is not `keep` become <div data-h1>."""
    body0 = s.find("<body")
    if body0 < 0:
        return s
    head, body = s[:body0], s[body0:]
    body, raw = _mask(body)
    out, pos, stack, open_h1 = [], 0, [], None
    for m in TAG.finditer(body):
        if m.group(0).startswith("<!--"):
            continue
        close, name, attrs, selfclose = m.group(1), m.group(2).lower(), m.group(3), m.group(4)
        if not close:
            lang = re.search(r'(?<![\w-])lang="([a-z]{2})"', attrs)
            cur = lang.group(1) if lang else (stack[-1][1] if stack else keep)
            if name == "h1" and cur != keep and open_h1 is None:
                out.append(body[pos:m.start()] + f"<div data-h1{attrs}>")
                pos = m.end()
                open_h1 = True
            if name not in VOID and not selfclose:
                stack.append((name, cur))
        else:
            if name == "h1" and open_h1:
                out.append(body[pos:m.start()] + "</div><!--/h1-->")
                pos = m.end()
                open_h1 = None
            for i in range(len(stack) - 1, -1, -1):
                if stack[i][0] == name:
                    del stack[i:]
                    break
    out.append(body[pos:])
    return head + _unmask("".join(out), raw)


def promote(s):
    """<div data-h1 ...>...</div><!--/h1--> back to <h1 ...>...</h1>."""
    # data-h1 may stand after another attribute (<div lang="en" data-h1>, written by hand in a report, 22 Dec 2026)
    return re.sub(r"<div(?=[^>]*\sdata-h1[\s>])([^>]*?)\sdata-h1([^>]*)>(.*?)</div><!--/h1-->", r"<h1\1\2>\3</h1>", s, flags=re.S)


def promote_hero(s):
    """Persian page: the line under a demoted English title becomes the H1."""
    return re.sub(r'(<div data-h1[^>]*(?<![\w-])lang="en"[^>]*>.*?</div><!--/h1-->\s*)<p class="hero-fa"([^>]*)>(.*?)</p>',
                  r'\1<h1 class="hero-fa" data-was="p"\2>\3</h1>', s, count=1, flags=re.S)


def unpromote_hero(s):
    return re.sub(r'<h1 class="hero-fa" data-was="p"([^>]*)>(.*?)</h1>', r'<p class="hero-fa"\1>\2</p>', s, flags=re.S)
