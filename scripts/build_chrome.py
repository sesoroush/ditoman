"""One header, one menu, one footer and one skin for every page that is not built by build_front / build_articles.

Run from the repo root:  python3 scripts/build_chrome.py
Safe to run again. The page generators call it through lang_unify, and the site workflow runs it first.

For every Persian base page without data-fp (the front page, topic pages and rebuilt reports carry that mark):
  - body gets data-sk="a" (older report / lesson / book template) or data-sk="s" (site.css pages),
  - the top menu becomes the seven-item menu of build_front.MENU,
  - the footer becomes the six-column footer of build_front.footer_o,
  - theme.css is loaded with the current version.
The skin itself (Persian Obsidian: black header and footer, cream page, white cards) is written into theme.css
between the two markers below. It is put together from the header, market strip and footer rules of build_front,
the report frame of build_articles, and scripts/skin.css for everything else. English twins and the other
languages are made from these pages by the usual builders.
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import build_front as F  # noqa: E402
import nav_v2 as NAV2  # noqa: E402
import fa_only  # noqa: E402  (the English half of a Persian page, kept packed in it)
F.LIVE = True
import build_articles as A  # noqa: E402
import h1fix as H1  # noqa: E402
import build_tags as TG  # noqa: E402
import headings as HD  # noqa: E402
TAGMAP = {}

VERSION = "20261204b"
JS_VERSION = "20261204b"
FEEDBACK_VERSION = "20261228a"
START, END = "/* skin:start (written by scripts/build_chrome.py, do not edit here) */", "/* skin:end */"
LANG = re.compile(r"\.(en|ar|zh|tr|ru|pt|es|fr|de)\.html$")
BOOST = "body[data-sk]:not(#_)"


# ---------- css ----------
def blocks(css):
    """Top-level rules of a stylesheet as (prelude, body) pairs; @media bodies are returned whole."""
    out, i, n = [], 0, len(css)
    while i < n:
        j = css.find("{", i)
        if j < 0:
            break
        depth, k = 1, j + 1
        while k < n and depth:
            depth += css[k] == "{"
            depth -= css[k] == "}"
            k += 1
        pre = re.sub(r"/\*.*?\*/", "", css[i:j], flags=re.S).strip()
        out.append((pre, css[j + 1:k - 1]))
        i = k
    return out


def port(css):
    """Rules of the new look that also apply to older pages, with their selectors moved to body[data-sk]."""
    keep = []
    for pre, body in blocks(css):
        if pre.startswith("@media"):
            inner = port(body)
            if inner:
                keep.append(f"{pre} {{\n{inner}\n}}")
            continue
        if pre.startswith("@"):
            continue
        sels = [s.strip() for s in pre.split(",")]
        new = []
        for s in sels:
            if "[data-fp][data-fp][data-fp]" in s:            # header
                new.append(s.replace('body[data-fp="o"][data-fp][data-fp][data-fp]', BOOST))
            elif re.search(r'body\[data-fp="o"\] \.tk', s):   # market strip
                new.append(s.replace('body[data-fp="o"]', "body[data-sk]"))
            elif re.match(r"(footer\.fo|\.fo-)", s):          # footer
                new.append(s)
        if new:
            keep.append(f"{', '.join(new)} {{{body}}}")
    return "\n".join(keep)


def port_article(css):
    """The report frame for pages of the older template (data-sk="a")."""
    keep = []
    for pre, body in blocks(css):
        if pre.startswith("@media"):
            inner = port_article(body)
            if inner:
                keep.append(f"{pre} {{\n{inner}\n}}")
            continue
        sels = [s.strip() for s in pre.split(",")]
        new = [s.replace('body[data-fp="o"]', 'body[data-sk="a"]') for s in sels
               if 'body[data-fp="o"]' in s and "[data-fp][data-fp][data-fp]" not in s]
        if new:
            keep.append(f"{', '.join(new)} {{{body}}}")
    return "\n".join(keep)


def skin():
    fonts = "\n".join(f"@font-face {{{b}}}" for p, b in blocks(F.OBS) if p == "@font-face")
    own = (ROOT / "scripts" / "skin.css").read_text(encoding="utf-8")
    return "\n".join([START, fonts, port(F.OBS), port(A.ART), port_article(A.ART), own, F.live_css(), END])


def write_skin():
    path = ROOT / "theme.css"
    css = path.read_text(encoding="utf-8")
    css = re.sub(re.escape(START) + r".*?" + re.escape(END) + r"\n?", "", css, flags=re.S).rstrip() + "\n\n" + skin() + "\n"
    path.write_text(css, encoding="utf-8")


# ---------- pages ----------
def desks():
    try:
        return {x["u"]: x["desk"] for x in F.load()}
    except Exception:
        return {}


def active_for(name, html, desk):
    stem = name[:-5]
    if name == "posts.html":
        return "posts"
    if name == "learn.html" or name == "learn-earn.html" or re.match(r"lesson\d+\.html$", name):
        return "learn"
    if name.startswith("guide"):
        return "guides"
    if name == "books.html" or name.startswith("book-"):
        return "books"
    if name in ("iran.html", "companies.html", "navigator.html") or name.startswith("iran-") \
            or (ROOT / "data" / "companies" / (stem + ".json")).exists() or 'href="iran.html" class="active"' in html:
        return "iran"
    if name in ("prices.html", "calendar.html", "press.html"):
        return "markets"
    d = desk.get(name)
    return {"markets": "markets", "technology": "technology", "lights": "lights", "learn": "learn", "library": "books"}.get(d)


_DIMS = {}


def sized(s):
    """Cover images that already say style="width:100%;height:auto" get their real width and height, so the
    browser keeps their space before they load (layout shift on lessons and older reports, 3 Dec 2026).
    The header logo (256 x 256, shown at a fixed size by the stylesheets) gets its size too."""
    s = re.sub(r'<img src="tmn-logo-256\.png"(?![^>]*\bwidth=)', '<img src="tmn-logo-256.png" width="256" height="256"', s)
    try:
        from PIL import Image
    except ImportError:   # the site workflow has no Pillow; the sizes already written stay in the pages
        return s

    def one(m):
        tag = m.group(0)
        if "width=" in tag or "height:auto" not in tag.replace(" ", ""):
            return tag
        src = re.search(r'src="([^"?#]+)', tag)
        if not src or src.group(1).startswith(("http:", "https:", "data:", "//")):
            return tag
        f = ROOT / src.group(1)
        if f not in _DIMS:
            try:
                _DIMS[f] = Image.open(f).size
            except Exception:
                _DIMS[f] = None
        if not _DIMS[f]:
            return tag
        w, h = _DIMS[f]
        return tag.replace("<img ", f'<img width="{w}" height="{h}" ', 1)
    return re.sub(r"<img\b[^>]*>", one, s)


_REPORTS = set()


def feedback(s, name):
    """The reader feedback row (feedback.js, 23 Dec 2026) on every report and book summary and nowhere else. Which pages
    those are is build_seo.py's own rule (the pages it dates as an article), so a new report or summary gets the row in
    its first Search upkeep run. The English twin takes it from the Persian page; the other languages leave it out."""
    if not _REPORTS:
        import build_seo as SEO
        _REPORTS.update(n for n in set(SEO.ARTICLES) | set(SEO.BOOKS) if n != "books.html" and not re.fullmatch(r"lesson\d+\.html", n))
    s = re.sub(r'<script src="feedback\.js[^>]*></script>\n?', "", s)
    if name in _REPORTS:
        s = s.replace("</body>", f'<script src="feedback.js?v={FEEDBACK_VERSION}" defer></script>\n</body>', 1)
    return s


def fix(path, desk):
    s = NAV2.restore(path.read_text(encoding="utf-8"))   # navigation v2 is put back on by scripts/nav_v2.py after the language builders
    if "<body" not in s or "<header>" not in s:
        return False
    orig = s
    framed = 'data-fp="o"' in s   # front page, topic pages and rebuilt reports: only the header is brought up to date
    if framed:
        m = re.search(r'<nav class="nav-links"[^>]*>.*?</nav>', s, re.S)
        cur = re.search(r'<a href="([^"]+)" class="active"', m.group(0)) if m else None
        act = next((k for h, fa, en, k in F.MENU if cur and h == cur.group(1)), None)
        s = re.sub(r'<footer class="fo">.*?</footer>', lambda m: F.footer_o(), s, count=1, flags=re.S)   # the one site footer
    else:
        kind = "a" if re.search(r'<header>\s*<div class="container nav">', s) else "s"
        if "data-sk=" not in s:
            s = re.sub(r"<body([^>]*)>", lambda m: f'<body{m.group(1)} data-sk="{kind}">', s, count=1)
        act = active_for(path.name, orig, desk)
        s = re.sub(r"<footer(?: class=\"fo\")?>.*?</footer>", lambda m: F.footer_o(), s, count=1, flags=re.S)
    s = re.sub(r"<header>.*?</header>", lambda m: F.header_fix(m.group(0), act), s, count=1, flags=re.S)
    s = re.sub(r"theme\.css\?v=[\w.]+", f"theme.css?v={VERSION}", s)   # every page fetches the current skin
    s = re.sub(r'<link rel="icon" href="tmn-logo-256\.png"\s*/>', F.ICON_LINKS, s)   # tab icon: the D mark; phones: the emblem
    # search engines show the largest declared icon: the 192 px D (4 Dec 2026)
    if "icon-192.png" not in s and 'href="favicon-32.png" />' in s:
        s = s.replace('href="favicon-32.png" />', 'href="favicon-32.png" />\n<link rel="icon" type="image/png" sizes="192x192" href="icon-192.png" />', 1)
    s = re.sub(r"search\.js\?v=[\w.]+", f"search.js?v={JS_VERSION}", s)   # search.js loads ticker.js
    # Every Persian page says it reads right to left (screen readers, search engines, the order of the
    # footer columns and the start of the scrolling menu). English twins and other languages set their own.
    # Checked 3 Dec 2026 on the older report/lesson/book template: text blocks keep their place; only the
    # footer, the menu strip and the lesson stat boxes change, to the Persian reading order.
    # an English page title followed by its Persian line (learn, prices, posts, calendar, press, world):
    # mark it English in the markup, as lang.js does on load, so the first paint does not jump (CLS)
    s = re.sub(r'<h1>((?:(?!</h1>).)*</h1>\s*<p class="hero-fa")', r'<h1 lang="en" class="lang-en">\1', s, flags=re.S)
    # one H1, in Persian: the English title of a bilingual page is kept, but not as an H1 (scripts/h1fix.py)
    s = H1.promote_hero(H1.demote(s, "fa"))
    s = sized(s)
    s = HD.apply(s)   # article sections: h3 -> h2 under the H1, same look (scripts/headings.py)
    s = TG.inject(s, TAGMAP.get(path.name, []))   # topic tags at the end of articles (build_tags.py)
    # the price strip's place, kept under the header until ticker.js fills it (not on the prices page itself)
    if path.name != "prices.html" and 'class="tk" data-ph' not in s:
        s = s.replace("</header>", '</header>\n  <div class="tk" data-ph aria-hidden="true"></div>', 1)
    if re.search(r'<html lang="fa">', s):
        s = s.replace('<html lang="fa">', '<html lang="fa" dir="rtl">', 1)
    if "menu.js" not in s:
        s = s.replace("</body>", f'<script src="menu.js?v={JS_VERSION}" defer></script>\n</body>', 1)
    s = re.sub(r"menu\.js\?v=[\w.]+", f"menu.js?v={JS_VERSION}", s)
    if "share.js" not in s:   # the share bar shows itself only on article pages (share.js)
        s = s.replace("</body>", f'<script src="share.js?v={JS_VERSION}" defer></script>\n</body>', 1)
    s = re.sub(r"share\.js\?v=[\w.]+", f"share.js?v={JS_VERSION}", s)
    s = feedback(s, path.name)
    if s != orig:
        path.write_text(s, encoding="utf-8")
        return True
    return False


def main():
    fa_only.media_site.tree(back=True)   # repository paths of the pictures on every page and list (media_site.py)
    fa_only.tree_of_pages(back=True)   # first step of the page builds: the bilingual source on disk (build_links.py, the last, packs it again)
    TAGMAP.update(TG.assign())
    write_skin()
    HD.theme()   # the h3 rules again for the renamed article headings (scripts/headings.py)
    desk = desks()
    pages = [p for p in sorted(ROOT.glob("*.html")) if not LANG.search(p.name)]
    n = sum(fix(p, desk) for p in pages)
    import page_photos
    page_photos.main()   # a photo at the top of the pages that had none (data/page-photos.json)
    print(f"skin written to theme.css; header, menu and footer set on {n} of {len(pages)} pages")


if __name__ == "__main__":
    main()
