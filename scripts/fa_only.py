#!/usr/bin/env python3
"""Persian pages carry Persian only (23 Dec 2026).

X.html is the bilingual source of X.en.html and of the other editions, but search engines read X.html as it is
served, and the full English text hidden in it made them see a mixed-language page that repeats X.en.html.

apply(s, name)  the page as it is served: every element that is hidden on a Persian page because it is English
                (lang="en", #en-content, and the loose English half of a pair, as lang.js pairs() finds it) is
                replaced by an empty hidden element of the same kind, so sibling rules in the stylesheets still
                match. The removed markup travels with the page, compressed, in a comment (as nav_v2.py does with
                the old header). The English words of the menu and footer are dropped: nav_v2.py writes them again.
                Single words that lang.js shows in Persian from its word list are written in Persian.
                A small script in the head sends ?lang=en, and readers who chose English, to X.en.html.
restore(s)      the bilingual page again, byte for byte (menu and footer aside). nav_v2.restore() calls it, so
                every builder that reads a page the usual way gets the bilingual source.

Not touched: noindex pages, 404.html and the other language files.
To edit the English text of a page by hand:  python3 scripts/fa_only.py --restore X.html
Last step of the page builds:                python3 scripts/fa_only.py [pages]
Running it twice changes nothing.   --check reports pages that still carry English, and writes nothing.
"""
import base64
import hashlib
import html
import json
import multiprocessing
import os
import re
import sys
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.append(str(ROOT / "scripts"))
import media_site  # noqa: E402  (pictures served from the media site; its addresses go in last and come out first)
OTHER = re.compile(r"\.(en|ar|zh|tr|ru|pt|es|fr|de)\.html$")
SKIP = {"404.html"}
STASH = re.compile(r"<!--fae:([A-Za-z0-9+/=]*)-->")
MARK = re.compile(r'<([a-zA-Z][\w-]*)\b[^>]*? data-fae="([0-9a-f]{10})"[^>]*></\1>')
GO_START, GO_END = "<!--fae-go-->", "<!--/fae-go-->"
GO = re.compile(re.escape(GO_START) + r".*?" + re.escape(GO_END), re.S)
XDESC = re.compile(r'<meta name="x-desc-en" content="[^"]*"\s*/?>')
RAW = re.compile(r"<(script|style)\b.*?</\1\s*>|<!--.*?-->", re.S | re.I)
TAG = re.compile(r"<(/?)([a-zA-Z][\w-]*)\b((?:\"[^\"]*\"|'[^']*'|[^>\"'])*)>", re.S)
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
FA = re.compile(r"[\u0600-\u06FF]")
LATIN = re.compile(r"[A-Za-z]{2}")
LANG = re.compile(r'(?<![\w-])lang="([a-zA-Z-]+)"')
PAIR_CLASS = re.compile(r"fa-sub|fa-line|mt-fa|co-fa|hero-fa")


def pack(d):
    return base64.b64encode(zlib.compress(json.dumps(d, ensure_ascii=False, sort_keys=True).encode("utf-8"), 9)).decode("ascii")


def unpack(b):
    return json.loads(zlib.decompress(base64.b64decode(b)).decode("utf-8"))


def restore(s):
    s = media_site.local(s)
    if "<!--fae" not in s:
        return s
    parts = {}
    for b in STASH.findall(s):
        parts.update(unpack(b))
    s = GO.sub("", STASH.sub("", s))
    s = re.sub(r"<!--fae-x:([0-9a-f]{10})-->", lambda m: parts[m.group(1)], s)
    s = re.sub(r"<!--fae-t:([0-9a-f]{10})-->.*?<!--/fae-t-->", lambda m: parts[m.group(1)], s, flags=re.S)
    return MARK.sub(lambda m: parts[m.group(2)], s)


class Node:
    __slots__ = ("tag", "attrs", "a", "o", "b", "end", "kids", "up")

    def __init__(self, tag, attrs, a, o, up):
        self.tag, self.attrs, self.a, self.o, self.up = tag, attrs, a, o, up
        self.b = self.end = -1       # start of the closing tag, end of the element
        self.kids = []

    def attr(self, name):
        m = re.search(r'(?<![\w-])%s="([^"]*)"' % name, self.attrs)
        return m.group(1) if m else None


def tree(body):
    """Elements of the body with their positions; scripts, styles and comments are skipped (same length blanks)."""
    flat = RAW.sub(lambda m: " " * len(m.group(0)), body)
    top = Node("", "", 0, 0, None)
    cur = top
    for m in TAG.finditer(flat):
        close, tag, attrs = m.group(1), m.group(2).lower(), m.group(3)
        if not close:
            n = Node(tag, attrs, m.start(), m.end(), cur)
            cur.kids.append(n)
            if tag in VOID or attrs.rstrip().endswith("/"):
                n.b = n.end = m.end()
            else:
                cur = n
            continue
        n = cur
        while n is not top and n.tag != tag:
            n = n.up
        if n is top:
            continue
        while cur is not n:          # an element left open inside: it ends here
            cur.b = cur.end = m.start()
            cur = cur.up
        n.b, n.end = m.start(), m.end()
        cur = n.up
    while cur is not top:
        cur.b = cur.end = len(body)
        cur = cur.up
    top.end = top.b = len(body)
    return top, flat


def english(top, flat):
    """[(start, end, node or None)] of the English that a Persian page hides, outermost pieces only."""
    cut = []

    def hidden(n):
        if "ma-edition" in (n.attr("class") or ""):   # markets atlas: the visible link to the English edition
            return False
        return (n.attr("lang") == "en" and "lang-btn" not in (n.attr("class") or "")) or n.attr("id") == "en-content"

    def walk(n):
        fa_kids = [k for k in n.kids if k.attr("lang") == "fa"]
        pair_prev = set()
        # lang.js pairs(): the text next to a Persian twin, and the unmarked sibling before it, are the English half
        q, inside = n, False
        while q is not None and q.tag:
            inside = inside or "data-en=" in q.attrs
            q = q.up
        if fa_kids and n.tag not in ("", "body") and n.attr("lang") != "fa" and not inside:
            for k in fa_kids:
                i = n.kids.index(k)
                prev = n.kids[i - 1] if i else None
                # text between the two (" · ") is wrapped by lang.js first, and then the earlier sibling is no pair
                if prev is not None and not flat[prev.end:k.a].strip() and prev.attr("lang") is None and "data-en=" not in prev.attrs \
                        and (prev.tag == k.tag or PAIR_CLASS.search(k.attr("class") or "")):
                    words = html.unescape(re.sub(r"<[^>]+>", " ", flat[prev.a:prev.end]))
                    if LATIN.search(words) and not FA.search(words):
                        pair_prev.add(id(prev))
            at = n.o
            for k in [*n.kids, None]:
                stop = k.a if k is not None else n.b
                t = flat[at:stop]
                if LATIN.search(html.unescape(t)) and not FA.search(t):
                    if "<" not in t:             # the whole text node, spaces included, as lang.js wraps it
                        cut.append((at, stop, None))
                if k is not None:
                    at = k.end
        for k in n.kids:
            if hidden(k) or id(k) in pair_prev:
                cut.append((k.a, k.end, k))
            else:
                walk(k)
    walk(top)
    return sorted(cut, key=lambda c: c[0])


def dictionary():
    """The word list of lang.js: English text that stands alone on a page and is shown in Persian by the script."""
    global _DICT
    if _DICT is None:
        src = (ROOT / "lang.js").read_text(encoding="utf-8")
        src = src[src.index("var DICT = {"):]
        src = src[:src.index("\n  };")]
        q = r'"((?:[^"\\]|\\.)*)"'
        _DICT = {json.loads(f'"{a}"'): json.loads(f'"{b}"') for a, b in re.findall(q + r"\s*:\s*" + q, src)}
    return _DICT


_DICT = None


def words(top, flat, cut):
    """[(start, end, Persian)] of the text nodes lang.js would translate from its word list."""
    out = []
    taken = [(a, b) for a, b, _ in cut]

    def text(a, b):
        t = flat[a:b]
        fa = dictionary().get(" ".join(html.unescape(t).split())) if t.strip() and "<" not in t else None
        if fa and not any(x <= a < y for x, y in taken):
            lead, tail = len(t) - len(t.lstrip()), len(t) - len(t.rstrip())
            out.append((a + lead, b - tail, html.escape(fa, quote=False)))

    def walk(n):
        if n.tag in ("svg", "code", "textarea") or n.attr("translate") == "no" or "data-en=" in n.attrs \
                or n.attr("lang") in ("fa", "en") and n.tag != "body" or "lang-btn" in (n.attr("class") or ""):
            return
        at = n.o
        for k in n.kids:
            text(at, k.a)
            walk(k)
            at = k.end
        text(at, n.b)
    walk(top)
    return out


def stand_in(n, key):
    """The empty hidden element left in the place of a removed one."""
    if n is None:
        return f'<span lang="en" class="lang-en" hidden data-fae="{key}"></span>'
    tag = "div" if re.fullmatch(r"h[1-6]", n.tag) else "span" if n.tag in ("a", "img", "video") else n.tag
    keep = "".join(f' {a}="{n.attr(a)}"' for a in ("id", "class") if n.attr(a))
    return f'<{tag}{keep} lang="en" hidden data-fae="{key}"></{tag}>'


def go(name):
    twin = name[:-5] + ".en.html"
    return (GO_START + '<script>(function(){try{var k="ditoman-lang",s=localStorage,q=(location.search.match(/[?&]lang=(fa|en)(?:&|$)/)||[])[1],'
            'v=s.getItem(k)==="en",t=/Telegram/i.test(navigator.userAgent)||/(^|\\/\\/)(t\\.me|web\\.telegram\\.org)\\//i.test(document.referrer);'
            'if(q==="en"||(v&&!q&&!t)){s.setItem(k,"en");'
            f'location.replace("{twin}"+location.search.replace(/([?&])lang=en(&|$)/,"$1").replace(/[?&]$/,"")+location.hash)}}'
            'else if(v)s.setItem(k,"fa")}catch(e){}})()</script>' + GO_END)


def applies(s, name):
    if name in SKIP or OTHER.search(name) or "<body" not in s or not re.search(r'<html[^>]*\blang="fa"', s):
        return False
    robots = re.search(r'<meta\s+name="robots"\s+content="([^"]*)"', s)
    return not (robots and "noindex" in robots.group(1))


def apply(s, name):
    return media_site.served(_apply(s, name), name)


def _apply(s, name):
    s = restore(s)
    if not applies(s, name):
        return s
    at = s.index("<body")
    head, body = s[:at], s[at:]
    # menu and footer of nav_v2.py: written again from its own lists on every build, so nothing has to be kept
    chrome = []
    for rx, own in ((r'<header class="hd2">.*?</header>', "<!--nav1:"), (r'<footer class="fo fo2">.*?</footer>', "<!--nav1f:")):
        m = re.search(rx, body, re.S)
        if m and own in body:
            chrome.append((m.start(), m.end()))
    top, flat = tree(body)
    main = re.search(r"</main>", flat)
    stash = {"main": {}, "rest": {}}
    main_open = flat.find("<main")
    cut = english(top, flat)
    out, pos = [], 0
    for a, b, n in sorted(cut + words(top, flat, cut), key=lambda c: c[0]):
        if a < pos:
            continue
        out.append(body[pos:a])
        pos = b
        if any(x <= a < y for x, y in chrome):
            if isinstance(n, str):
                out.append(body[a:b])
            continue
        piece = body[a:b]
        key = hashlib.sha256(piece.encode("utf-8")).hexdigest()[:10]
        inside = main and 0 <= main_open < a < main.start()
        stash["main" if inside else "rest"][key] = piece
        out.append(f"<!--fae-t:{key}-->{n}<!--/fae-t-->" if isinstance(n, str) else stand_in(n, key))
    out.append(body[pos:])
    body = "".join(out)

    def meta(m):
        key = hashlib.sha256(m.group(0).encode("utf-8")).hexdigest()[:10]
        stash["rest"][key] = m.group(0)
        return f"<!--fae-x:{key}-->"
    head = XDESC.sub(meta, head)
    # the pieces of <main> stay inside it: home.yml replaces <main> of the home page as a whole
    if stash["main"]:
        i = body.rindex("</main>")
        body = body[:i] + f"<!--fae:{pack(stash['main'])}-->" + body[i:]
    if stash["rest"]:
        i = body.rindex("</body>") if "</body>" in body else len(body)
        body = body[:i] + f"<!--fae:{pack(stash['rest'])}-->" + body[i:]
    m = re.search(r"<meta charset=[^>]*>", head, re.I) or re.search(r"<head[^>]*>", head)
    head = head[:m.end()] + go(name) + head[m.end():]
    return head + body


def _one(job):
    p, back, write = job
    s = p.read_text(encoding="utf-8")
    # by hand (--restore) the moved pictures keep their media address, so a page pushed after an edit shows them all
    new = apply(s, p.name) if not back else media_site.served(restore(s), p.name) if back == "hand" else restore(s)
    if new != s and write:
        p.write_text(new, encoding="utf-8")
    return p.name if new != s else None


def tree_of_pages(pages=None, back=False, write=True):
    """Every Persian page (or the ones given), in parallel: names of the pages that change."""
    pages = [p for p in (pages or sorted(ROOT.glob("*.html"))) if not OTHER.search(p.name) and p.exists()]
    jobs = [(p, back, write) for p in pages]
    procs = min(os.cpu_count() or 1, 8)
    if len(jobs) > 40 and procs > 1:
        with multiprocessing.get_context("fork").Pool(procs) as pool:
            done = pool.map(_one, jobs, chunksize=8)
    else:
        done = [_one(j) for j in jobs]
    return [n for n in done if n], len(jobs)


def main():
    args = sys.argv[1:]
    names = [Path(a).name for a in args if not a.startswith("--")]
    pages = [ROOT / n for n in names]
    check, back = "--check" in args, "--restore" in args
    changed, total = tree_of_pages(pages, back and "hand", write=not check)
    if check:
        print(f"{len(changed)} of {total} Persian pages still carry English text" + (": " + ", ".join(changed[:20]) if changed else ""))
        sys.exit(1 if changed else 0)
    print(f"{'bilingual source back in' if back else 'Persian only:'} {len(changed)} of {total} pages changed")


if __name__ == "__main__":
    main()
