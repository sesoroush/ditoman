#!/usr/bin/env python3
"""English URLs for every page, so search engines can index each language on its own.

The site is bilingual in one HTML file: Persian by default, English after the switch.
Search engines only ever see the Persian view of that URL. This script writes, next to
each page X.html, an English twin X.en.html that opens in English:

  - <html lang="en" dir="ltr" data-lang="en" data-lang-lock="en">
  - its own canonical and og:url, an English <title> and description
  - internal links point to the English twins
  - both pages carry hreflang links to each other (fa, en, x-default = Persian)

Persian pages whose <title> has no Persian at all get the Persian headline put in front.
Run before scripts/build_seo.py (which then writes structured data and the sitemap).
Running it twice changes nothing.
"""
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from build_links import strip  # noqa: E402  (cross-links are re-added by build_links.py, the last step)
import nav_v2 as NAV2  # noqa: E402  (pages are read with their old header: other languages keep it)
import h1fix as H1  # noqa: E402
import seo_titles  # noqa: E402
BASE = "https://ditoman.com/"
SKIP = {"404.html"}
FA = re.compile(r"[؀-ۿ]")
HSTART, HEND = "<!-- hreflang:start -->", "<!-- hreflang:end -->"


def text(s):
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", s or "")).split())


def url_of(name):
    return BASE if name == "index.html" else BASE + name


def en_name(name):
    return name[:-5] + ".en.html"


def h1_texts(src):
    """(Persian headline, English headline) as written on the page, from any of its h1s."""
    fa = en = ""
    for attrs, body in re.findall(r"<h1([^>]*)>(.*?)</h1>", src, re.S):
        lang = re.search(r'lang="(fa|en)"', attrs)
        de = re.search(r'data-en="([^"]*)"', attrs)
        sfa = re.search(r'<span[^>]*lang="fa"[^>]*>(.*?)</span>', body, re.S)
        sen = re.search(r'<span[^>]*lang="en"[^>]*>(.*?)</span>', body, re.S)
        whole = text(body)
        if lang:
            if lang.group(1) == "fa" and not fa:
                fa = whole
            if lang.group(1) == "en" and not en:
                en = whole
            continue
        if sfa and not fa:
            fa = text(sfa.group(1))
        if sen and not en:
            en = text(sen.group(1))
        if de and not en:
            en = text(html.unescape(de.group(1)))
        if not sfa and not sen:
            if FA.search(whole) and not fa:
                fa = whole
            elif not FA.search(whole) and not en:
                en = whole
        if sfa and not sen and not en:
            rest = text(re.sub(r'<span[^>]*lang="fa"[^>]*>.*?</span>', "", body, flags=re.S))
            if rest and not FA.search(rest):
                en = rest
    return fa, en


# Hand-written titles and descriptions: scripts/meta.json, {"page.html": {"fa": {"title", "desc"}, "en": {...}}}
try:
    META = json.loads((ROOT / "scripts" / "meta.json").read_text(encoding="utf-8"))
except FileNotFoundError:
    META = {}
EN_DESC = {"index.html": "Ditoman documents Iran's industry and technology: market data, fact checks and free finance and crypto lessons, in Persian and English. Home of the TMN token."}
EN_DESC.update({k: v["en"]["desc"] for k, v in META.items() if v.get("en", {}).get("desc")})
DESC_MAX = 160


def trim(t, limit=DESC_MAX):
    """Whole text if it fits; else cut at the last sentence end, else at a word, never inside one."""
    t = " ".join(t.split())
    if len(t) <= limit:
        return t
    cut = t[:limit + 1]
    ends = [m.end() for m in re.finditer(r"[.!?؟](?=\s)", cut)]
    if ends and ends[-1] >= 80:
        return cut[:ends[-1]]
    return cut[:limit].rsplit(" ", 1)[0].rstrip(",;:، ") + "…"


# ---- SEO (2 Dec 2026): Persian pages get Persian-only titles and Persian descriptions ----
FA_BRAND = "دیتومان"
FA_CATS = {"iranian companies": "شرکت‌های ایرانی", "ditoman learn": "", "ditoman": ""}


def company_meta():
    """Titles that tell a searcher why to click: '<name>: profile, figures and history'."""
    out = {}
    for f in (ROOT / "data" / "companies").glob("*.json"):
        try:
            c = json.loads(f.read_text(encoding="utf-8"))
        except ValueError:
            continue
        n = c.get("name") or {}
        if c.get("status", "published") != "published" or not n.get("fa"):
            continue
        tag = c.get("tagline") or {}
        md = c.get("meta_desc") or {}  # optional hand-written search snippet (5 Dec 2026)
        out[f.stem + ".html"] = {
            # a one-line tagline is too short for a search snippet; the Persian summary is used when it is (3 Dec 2026)
            "fa": {"title": f"{n['fa']}: معرفی، آمار و تاریخچه | {FA_BRAND}",
                   "desc": md.get("fa") or (trim((c.get("summary") or {}).get("fa", "")) if (c.get("summary") or {}).get("fa")
                   else (trim(tag.get("fa", "")) if tag.get("fa") else ""))},
            # a one-line tagline is too short for a search snippet; the English summary is used when it is (3 Dec 2026)
            "en": {"title": f"{n.get('en') or n['fa']}: Company Profile, Facts and History | Ditoman",
                   # the summary is preferred over the tagline in English too (5 Dec 2026, SEO audit: Snapp)
                   "desc": md.get("en") or (trim((c.get("summary") or {}).get("en", "")) if (c.get("summary") or {}).get("en")
                   else (trim(tag.get("en", "")) if tag.get("en") else ""))},
        }
    return out


def fa_only_title(old):
    """'Chip War | خلاصه کتاب جنگ تراشه‌ها | Ditoman' -> 'خلاصه کتاب جنگ تراشه‌ها | دیتومان'."""
    out = []
    for seg in (x.strip() for x in old.split("|")):
        if not seg:
            continue
        inner = re.search(r"\(([^)]*[؀-ۿ][^)]*)\)", seg)
        if inner and not FA.search(re.sub(r"\([^)]*\)", "", seg)):
            seg = inner.group(1).strip()
        if not FA.search(seg):
            seg = FA_CATS.get(seg.lower(), None)
            if not seg:
                continue
        if seg not in out:
            out.append(seg)
    if not out:
        return old
    if not any(FA_BRAND in x for x in out):
        out.append(FA_BRAND)
    return " | ".join(out)


def fa_description(src, current):
    """Keep a Persian description; replace an English or mostly-English one with the page's Persian lede."""
    if len(FA.findall(current)) >= len(re.findall(r"[A-Za-z]", current)) and len(current) >= 50:
        return None
    for pat in (r'<p class="subtitle"[^>]*lang="fa"[^>]*>(.*?)</p>', r'<p[^>]*lang="fa"[^>]*>(.*?)</p>',
                r'class="hero-lede"[^>]*>(.*?)</p>', r'<span[^>]*lang="fa"[^>]*>(.*?)</span>', r"<p[^>]*>(.*?)</p>"):
        for m in re.finditer(pat, src, re.S):
            t = text(m.group(1))
            if len(t) > 50 and len(FA.findall(t)) > 3 * len(re.findall(r"[A-Za-z]", t)):
                return trim(t)
    return None


def set_meta(s, title=None, desc=None):
    if title:
        s = re.sub(r"<title>.*?</title>", lambda m: f"<title>{html.escape(title, quote=False)}</title>", s, count=1, flags=re.S)
        for pat in (r'(<meta property="og:title" content=")[^"]*(")', r'(<meta name="twitter:title" content=")[^"]*(")'):
            s = re.sub(pat, lambda m: m.group(1) + html.escape(title) + m.group(2), s, count=1)
    if desc:
        for pat in (r'(<meta\s+name="description"\s+content=")[^"]*(")', r'(<meta property="og:description" content=")[^"]*(")', r'(<meta name="twitter:description" content=")[^"]*(")'):
            s = re.sub(pat, lambda m: m.group(1) + html.escape(desc) + m.group(2), s, count=1)
    return s


# Pages whose English twin carries only English text in the HTML itself (not swapped in by script)
# Every English twin is English-only in the HTML, except the few pages listed in scripts/static_en_skip.json
# (their own scripts still read the Persian markup; see the regression notes there).
try:
    STATIC_SKIP = set(json.loads((ROOT / "scripts" / "static_en_skip.json").read_text(encoding="utf-8")))
except FileNotFoundError:
    STATIC_SKIP = set()


# Pages whose English twin has a hand-written English body (scripts/en_handwritten.json). The twin is still rebuilt
# from the Persian page for its head, header, menu and footer, but its <main> keeps the English written for it.
# Without this, each run replaced those bodies with the Persian text (who-owns-the-news, fact-check, account; Dec 2026).
try:
    HANDWRITTEN = set(json.loads((ROOT / "scripts" / "en_handwritten.json").read_text(encoding="utf-8")))
except FileNotFoundError:
    HANDWRITTEN = set()
MAIN = re.compile(r"<main\b.*?</main>", re.S)


def keep_main(new, old):
    """new with its <main> element replaced by the one in old (both must have exactly one)."""
    a, b = MAIN.findall(new), MAIN.findall(old)
    if len(a) != 1 or len(b) != 1:
        return new
    return new.replace(a[0], b[0], 1)


class _AllBut:
    def __contains__(self, name):
        return name not in STATIC_SKIP


STATIC_EN = _AllBut()
ARIA_EN = {"دیتومان": "Ditoman", "بخش‌ها": "Sections", "نقل‌قول": "Quote", "Ditoman | دیتومان": "Ditoman",
           "گزارش ویژه": "Featured report", "دسته‌ها": "Categories"}


def _end_of(s, start, tag):
    """Index just after the closing </tag> that matches the tag opened at s[start]."""
    depth, pos = 0, start
    pat = re.compile(r"<(/?)" + tag + r"(?=[\s>/])[^>]*?(/?)>", re.I)
    for m in pat.finditer(s, start):
        if m.group(2):
            continue
        depth += -1 if m.group(1) else 1
        if depth == 0:
            return m.end()
    return -1


VOID = {"img", "br", "hr", "input", "source", "meta", "link", "use", "path", "rect", "circle", "line", "polyline", "polygon", "ellipse", "stop", "track", "wbr", "col", "area", "embed"}


def static_english(s):
    """English twin without the Persian copy: drop lang="fa" elements and #fa-content,
    write data-en text into the markup, show #en-content without waiting for the script."""
    body0 = s.index("<body")
    head, body = s[:body0], s[body0:]
    scripts = []
    body = re.sub(r"<(script|style)\b.*?</\1>", lambda m: scripts.append(m.group(0)) or f"<!--KEEP{len(scripts) - 1}-->", body, flags=re.S | re.I)
    body = re.sub(r'(<body\b[^>]*?)\s+lang="fa"', r'\1 lang="en"', body, count=1)
    # Legacy Navigator styles read the language from the body before JavaScript runs.
    body = re.sub(r'(<body\b[^>]*?\sdata-lang=")fa(")', r'\1en\2', body, count=1)
    open_tag = re.compile(r"<([a-zA-Z][a-zA-Z0-9]*)\b([^>]*)>")
    out, pos = [], 0
    while True:
        m = None
        for cand in open_tag.finditer(body, pos):
            tg, at = cand.group(1).lower(), cand.group(2)
            if tg in ("body", "html"):
                continue
            if tg == "a" and 'class="co-card"' in at:
                m = cand      # story cards are handled on their own below
                break
            if re.search(r'\blang="fa"', at) or re.search(r'\bid="fa-content"', at):
                m = cand
                break
            if "data-en=" in at and tg not in VOID and not cand.group(0).endswith("/>"):
                m = cand
                break
        if not m:
            out.append(body[pos:])
            break
        tag, attrs = m.group(1), m.group(2)
        gone = re.search(r'\blang="fa"', attrs) or re.search(r'\bid="fa-content"', attrs)
        if tag.lower() in VOID or m.group(0).endswith("/>"):
            out.append(body[pos:m.start()] if gone else body[pos:m.end()])
            pos = m.end()
            continue
        end = _end_of(body, m.start(), tag)
        if end < 0:
            out.append(body[pos:m.end()])
            pos = m.end()
            continue
        out.append(body[pos:m.start()])
        if 'class="co-card"' in attrs and tag.lower() == "a":
            # story cards: the page scripts group them by the Persian category label, so that one stays
            card, cats = body[m.start():end], []
            card = re.sub(r'<span class="co-cat[^"]*">.*?</span>\s*</span>', lambda c: cats.append(c.group(0)) or f"<!--CAT{len(cats) - 1}-->", card, flags=re.S)
            card = re.sub(r'\s*<(span|p)\b[^>]*\blang="fa"[^>]*>(?:(?!<\1\b).)*?</\1>', "", card, flags=re.S)
            card = re.sub(r"<!--CAT(\d+)-->", lambda c: cats[int(c.group(1))], card)
            out.append(card)
            pos = end
            continue
        if gone:
            if re.search(r'\bid="fa-content"', attrs):
                out.append(body[m.start():m.end()] + f"</{tag}>")   # the page script still looks this element up
            pos = end
            continue
        de = re.search(r'data-en="([^"]*)"', attrs).group(1)
        close = body.rindex("</", m.end(), end)
        out.append(body[m.start():m.end()] + html.unescape(de) + body[close:end])
        pos = end
    body = "".join(out)
    # the English block is in the markup, so it does not have to wait for the script to be shown
    body = re.sub(r'(<[a-zA-Z0-9]+\b[^>]*\bid="en-content"[^>]*?)\s+style="display:\s*none;?"', r"\1", body, count=1)

    def aria(mm):
        v = html.unescape(mm.group(2))
        if not FA.search(v):
            return mm.group(0)
        v = ARIA_EN.get(v) or re.sub(r"\s*\|?\s*[؀-ۿ][؀-ۿ\s‌]*", "", v).strip() or "Ditoman"
        return mm.group(1) + html.escape(v) + '"'
    # an element that carries its own English label (data-en-label) gets that one
    body = re.sub(r'<[a-zA-Z0-9]+\b[^>]*\bdata-en-label="[^"]*"[^>]*>',
                  lambda t: re.sub(r'aria-label="[^"]*"', lambda _: 'aria-label="' + re.search(r'data-en-label="([^"]*)"', t.group(0)).group(1) + '"', t.group(0), count=1),
                  body)
    body = re.sub(r'(aria-label=")([^"]*)"', aria, body)
    body = re.sub(r"<!--KEEP(\d+)-->", lambda m: scripts[int(m.group(1))], body)
    return head + body


def en_description(src):
    for pat in (r'class="subtitle"[^>]*lang="en"[^>]*>(.*?)</p>', r'<p class="subtitle" lang="en">(.*?)</p>',
                r'<p lang="en"[^>]*>(.*?)</p>', r'<p[^>]*data-en="([^"]*)"', r'class="hero-lede"[^>]*lang="en"[^>]*>(.*?)</p>'):
        m = re.search(pat, src, re.S)
        if m:
            t = text(html.unescape(m.group(1)))
            if len(t) > 40 and not FA.search(t):
                return trim(t)
    return ""


def titles(src, name):
    m = re.search(r"<title>(.*?)</title>", src, re.S)
    old = text(m.group(1)) if m else name
    segs = [s.strip() for s in old.split("|") if s.strip()]
    fa_h1, en_h1 = h1_texts(src)
    # drop a Persian name in brackets ("Kalleh (کاله)") first, then any Persian-only segment
    en_segs = [re.sub(r"\s*\([^)]*[؀-ۿ][^)]*\)", "", x).strip() for x in segs]
    en_segs = [x for x in en_segs if x and not FA.search(x)]
    en_title = " | ".join(en_segs) if en_segs else (en_h1 + " | Ditoman" if en_h1 else old)
    if not any("ditoman" in s.lower() for s in en_segs) and en_segs:
        en_title += " | Ditoman"
    fa_title = None
    if not FA.search(old) and fa_h1:
        fa_title = f"{fa_h1} | {old}"
    return old, fa_title, en_title


def hreflang_block(name):
    fa, en = url_of(name), BASE + en_name(name)
    return (f'{HSTART}\n  <link rel="alternate" hreflang="fa" href="{fa}" />\n'
            f'  <link rel="alternate" hreflang="en" href="{en}" />\n'
            f'  <link rel="alternate" hreflang="x-default" href="{fa}" />\n  {HEND}')


def put_hreflang(src, name):
    block = hreflang_block(name)
    if HSTART in src:
        return re.sub(re.escape(HSTART) + r".*?" + re.escape(HEND), block, src, flags=re.S)
    return src.replace("</head>", "  " + block + "\n</head>", 1)


def english_labels(s):
    """aria-labels on every English twin (3 Dec 2026): an element's own data-en-label, a known label,
    or the Latin half of a two-language label ("فارسی · English", "English | فارسی").
    Labels with no English form are left for lang.js, which swaps data-en-label at run time."""
    parts = re.split(r"(<script\b.*?</script>|<style\b.*?</style>)", s, flags=re.S | re.I)

    def tag(t):
        own = re.search(r'data-en-label="([^"]*)"', t.group(0))

        def lab(m):
            v = html.unescape(m.group(1))
            if not FA.search(v):
                return m.group(0)
            if own:
                return f'aria-label="{own.group(1)}"'
            if v in ARIA_EN:
                return f'aria-label="{html.escape(ARIA_EN[v])}"'
            halves = [h.strip() for h in re.split(r"\s[·|]\s", v)]
            latin = [h for h in halves if h and not FA.search(h)]
            if len(halves) > 1 and latin:
                return f'aria-label="{html.escape(latin[0])}"'
            return m.group(0)
        return re.sub(r'aria-label="([^"]*)"', lab, t.group(0), count=1)
    for i in range(0, len(parts), 2):
        parts[i] = re.sub(r"<[a-zA-Z][a-zA-Z0-9]*\b[^>]*\baria-label=\"[^\"]*\"[^>]*>", tag, parts[i])
        # images that carry their English description in data-en-alt
        parts[i] = re.sub(r"<img\b[^>]*\bdata-en-alt=\"[^\"]*\"[^>]*>",
                          lambda t: re.sub(r'\balt="[^"]*"', lambda _: 'alt="' + re.search(r'data-en-alt="([^"]*)"', t.group(0)).group(1) + '"', t.group(0), count=1),
                          parts[i])
    return "".join(parts)


CARD_ID = re.compile(r'(<div class="bwrap" id=")(book-[a-z0-9-]+?)(-en|-fa)?(">)')


def card_ids(s):
    """The library page holds each book card twice, in Persian and in English, with one id each (scripts/books/library.py).
    In the English page the English card gets the plain id and the Persian one -fa: books.en.html#book-x opens the card
    that is shown, and the language switch, which keeps the #, stays on the same book."""
    if '<div class="bwrap" id="' not in s:
        return s
    slugs = {m.group(2) + (m.group(3) or "") for m in CARD_ID.finditer(s)}
    def turn(m):
        whole = m.group(2) + (m.group(3) or "")
        if m.group(3) == "-en" and m.group(2) in slugs:
            return m.group(1) + m.group(2) + m.group(4)
        return m.group(1) + whole + "-fa" + m.group(4)
    return CARD_ID.sub(turn, s)


# Layout shift (25 Dec 2026): the page's own language switch (build_companies.JS, shared by the company, art and Iran
# pages) starts in Persian unless English was saved. On an English twin that hid the English text until lang.js ran,
# so the hero was first drawn almost empty and then grew (CLS up to 0.6). A twin locked to English starts in English,
# with the same line build_price_pages.py already uses. The Persian pages keep their line.
SWITCH_START = 'set(saved === "en" ? "en" : "fa");'
SWITCH_START_EN = 'set(document.documentElement.getAttribute("data-lang-lock") === "en" || saved === "en" ? "en" : "fa");'


def start_in_english(s):
    return s.replace(SWITCH_START, SWITCH_START_EN)


def make_en(src, name, names, static=True):
    src = H1.unpromote_hero(H1.promote(src))   # the Persian page keeps only its Persian title as H1 (h1fix.py)
    old, _, en_title = titles(src, name)
    if not any(not FA.search(x) and "ditoman" not in x.lower() for x in old.split("|") if x.strip()):
        # the Persian title is Persian-only (SEO, 2 Dec 2026): keep the English title the twin already has,
        # so the translated pages (keyed by the English text) keep matching
        twin = ROOT / en_name(name)
        if twin.exists():
            m = re.search(r"<title>(.*?)</title>", twin.read_text(encoding="utf-8"), re.S)
            if m and not FA.search(m.group(1)):
                en_title = seo_titles.own(html.unescape(m.group(1).strip()))
    en_title = META.get(name, {}).get("en", {}).get("title") or en_title
    s = src
    # language of the document
    s = re.sub(r"<html[^>]*>", '<html lang="en" dir="ltr" data-lang="en" data-lang-lock="en">', s, count=1)
    s = re.sub(r"<title>.*?</title>", f"<title>{html.escape(en_title, quote=False)}</title>", s, count=1, flags=re.S)
    xd = re.search(r'<meta name="x-desc-en" content="([^"]*)"', src)   # pages made by build_front.shell
    desc = EN_DESC.get(name) or (html.unescape(xd.group(1)) if xd else "") or en_description(src)
    if not desc:
        # the Persian page now carries a Persian description: keep the English one the twin already has
        twin = ROOT / en_name(name)
        cur = re.search(r'<meta\s+name="description"\s+content="([^"]*)"', src)
        if cur and FA.search(cur.group(1)) and twin.exists():
            m = re.search(r'<meta\s+name="description"\s+content="([^"]*)"', twin.read_text(encoding="utf-8"))
            if m and not FA.search(m.group(1)):
                desc = html.unescape(m.group(1))
    if desc:
        s = re.sub(r'(<meta name="description" content=")[^"]*(")', lambda m: m.group(1) + html.escape(desc) + m.group(2), s, count=1)
        s = re.sub(r'(<meta property="og:description" content=")[^"]*(")', lambda m: m.group(1) + html.escape(desc) + m.group(2), s, count=1)
        s = re.sub(r'(<meta name="twitter:description" content=")[^"]*(")', lambda m: m.group(1) + html.escape(desc) + m.group(2), s, count=1)
    s = re.sub(r'(<meta property="og:title" content=")[^"]*(")', lambda m: m.group(1) + html.escape(en_title) + m.group(2), s, count=1)
    s = re.sub(r'(<meta name="twitter:title" content=")[^"]*(")', lambda m: m.group(1) + html.escape(en_title) + m.group(2), s, count=1)
    s = re.sub(r'<meta property="og:locale" content="[^"]*"', '<meta property="og:locale" content="en_US"', s, count=1)
    if static and name in STATIC_EN:
        s = static_english(s)
    s = english_labels(s)
    s = H1.demote(s, "en")
    own = BASE + en_name(name)
    s = re.sub(r'<link rel="canonical" href="[^"]*"', f'<link rel="canonical" href="{own}"', s, count=1)
    s = re.sub(r'<meta property="og:url" content="[^"]*"', f'<meta property="og:url" content="{own}"', s, count=1)

    # internal links to the English twins
    def link(m):
        attr, target, rest = m.group(1), m.group(2), m.group(3)
        if target == "" and rest.startswith("#"):
            return m.group(0)  # a link to a section of the same page stays on the page
        # Keep links that explicitly select an edition, including the full English edition.
        if re.search(r"\.[a-z]{2}\.html$", target):
            return m.group(0)
        if target in ("./", "/", ""):
            return f'{attr}"index.en.html{rest}"'
        if target in names:
            return f'{attr}"{en_name(target)}{rest}"'
        if target.startswith(BASE):
            t = target[len(BASE):] or "index.html"
            if t in names:
                return f'{attr}"{BASE}{en_name(t)}{rest}"'
        return m.group(0)
    s = re.sub(r'(href=)"([^"#?]*?)((?:[?#][^"]*)?)"', link, s)
    return put_hreflang(card_ids(start_in_english(s)), name)


def art_meta():
    """Titles and descriptions of the art encyclopedia pages, written by scripts/art/build.py (5 Dec 2026)."""
    try:
        return json.loads((ROOT / "data" / "art-culture" / "index.json").read_text(encoding="utf-8")).get("meta", {})
    except (FileNotFoundError, ValueError):
        return {}


def main():
    for k, v in list(company_meta().items()) + list(art_meta().items()):  # hand-written scripts/meta.json wins
        hand = META.get(k, {})
        META[k] = {lang: {**v.get(lang, {}), **hand.get(lang, {})} for lang in ("fa", "en")}   # field by field
        if v["en"]["desc"]:
            EN_DESC.setdefault(k, v["en"]["desc"])
    pages = sorted(p for p in ROOT.glob("*.html") if not p.name.endswith((".en.html", ".ar.html", ".zh.html", ".tr.html", ".ru.html", ".pt.html", ".es.html", ".fr.html", ".de.html")) and p.name not in SKIP)
    names = {p.name for p in pages}
    for p in pages:
        src = strip(NAV2.restore(p.read_text(encoding="utf-8")))
        if 'data-markets-atlas=""' in src:
            continue  # the atlas generator builds both editions from the source
        fa_meta = META.get(p.name, {}).get("fa", {})
        new = set_meta(src, fa_meta.get("title"), fa_meta.get("desc"))
        old, fa_title, _ = titles(new, p.name)
        if fa_title:
            new = re.sub(r"<title>.*?</title>", f"<title>{html.escape(fa_title, quote=False)}</title>", new, count=1, flags=re.S)
        old, _, _ = titles(new, p.name)
        cur = re.search(r'<meta\s+name="description"\s+content="([^"]*)"', new)
        fa_desc = fa_description(new, html.unescape(cur.group(1)) if cur else "")
        new = set_meta(new, fa_only_title(old), fa_desc)
        new = put_hreflang(new, p.name)
        if new != src:
            p.write_text(new, encoding="utf-8")
        en = make_en(new, p.name, names)
        target = ROOT / en_name(p.name)
        if p.name in HANDWRITTEN and target.exists():
            en = keep_main(en, target.read_text(encoding="utf-8"))
        if not target.exists() or target.read_text(encoding="utf-8") != en:
            target.write_text(en, encoding="utf-8")
    print(f"{len(pages)} pages, {len(pages)} English twins")


if __name__ == "__main__":
    main()
