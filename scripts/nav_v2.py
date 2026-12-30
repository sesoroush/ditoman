"""Ditoman navigation v2 (approved 11 Dec 2026): the four-row header, for the Persian and English pages only.

Rows, in reading order: market prices and stock exchange; the account spot, the wordmark, search and the menu;
two tabs, Home and Inside Iran; the moving price strip (ticker.js). Every other section lives in the menu,
which opens as a side drawer. On the Persian home page the brand banner moves below the lead news.

The other languages keep their current header on purpose (owner's decision, 11 Dec 2026): build_chrome still
writes the old header on every Persian page, the Arabic and other language builders copy it from there, and this
script runs after them and turns only the Persian pages and their English twins (*.en.html) into the new header.
It runs again at the end of build_front.py for the pages that script writes. Safe to run twice.
Run from the repo root:  python3 scripts/nav_v2.py
"""
import base64
import pathlib
import re
import time
import sys
import zlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import build_front as F  # noqa: E402
import fa_only  # noqa: E402  (the English half of a Persian page, kept packed in it)
import seo_titles  # noqa: E402

OTHER = re.compile(r"\.(ar|de|es|fr|pt|ru|tr|zh)\.html$")
SKIP = {"404.html"}
CSS_START, CSS_END = "/* nav-v2:start */", "/* nav-v2:end */"

SVG_PRICES = ('<svg class="hd2-i" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 20V10M10 20V4M16 20v-8M22 20H2" fill="none" '
              'stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>')
SVG_BOURSE = ('<svg class="hd2-i" viewBox="0 0 24 24" aria-hidden="true"><path d="M3 17l6-6 4 4 8-8M15 7h6v6" fill="none" '
              'stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>')

# the drawer: markets first, then the sections that left the top menu, then the existing groups of build_front.MORE
LABEL = {"iran.html": ("درون ایران", "Inside Iran")}   # Iran Navigator keeps its address, with its new name
MARKETS = [("prices.html", "قیمت‌های بازار", "Market prices", "prices"), ("bourse.html", "تالار بورس", "Stock exchange", "markets")]


def stretched(fa, plain):
    """Persian label drawn with kashida (owner's request); screen readers and search engines read the plain word."""
    return f'<span aria-hidden="true">{fa}</span><span class="hd2-sr">{plain}</span>'


def link(href, en_page, names):
    """English pages link to the English twin when it exists."""
    if not en_page or href.startswith(("http", "#")) or href in ("whitepaper",):
        return href
    twin = href.replace(".html", ".en.html")
    return twin if twin in names else href


# ---------- the five columns of the full menu and the footer (manager, 17 Dec 2026; locked until 31 Mar 2027) ----------
# Membership (account.html) is out of the menu until it works (manager, 24 Dec 2026); its address stays.
# (href, fa, en, icon). The organisation pages and the channels stay apart from the five columns.
COLS5 = [
    (("خبر و تحلیل", "News & analysis"), [
        ("posts.html", "تازه‌ها", "Latest", "posts"), ("markets.html", "اقتصاد و بازار", "Economy & markets", "markets"),
        ("technology.html", "علم و فناوری", "Science & technology", "technology"), ("lights-on.html", "چراغ روشن", "Lights On", "lights"),
        ("fact-check.html", "راستی‌آزمایی", "Fact check", "whitepaper"), ("press.html", "مرور مطبوعات ایران", "Iran press review", "press"),
        ("world.html", "خلاصه‌ی رسانه‌های جهان", "World media digest", "press")]),
    (("بازار", "Markets"), [
        ("prices.html", "قیمت‌های بازار", "Market prices", "prices"), ("bourse.html", "تالار بورس", "Stock exchange", "markets"),
        ("calendar.html", "تقویم بازار", "Market calendar", "calendar")]),
    (("درون ایران", "Inside Iran"), [
        ("iran.html", "ایران نویگیتر", "Iran Navigator", "iran"), ("companies.html", "بانک شرکت‌ها", "Company database", "companies"),
        ("markets-atlas.html", "اطلس بازارهای ایران و جهان", "Atlas of Iran and world markets", "iran"),
        ("iran-services.html", "سامانه‌های ایران", "Iran's online services", "guides"),
        ("navigator.html", "راهنمای مجوزهای کسب‌وکار", "Business licence guide", "whitepaper")]
        + ([("guides.html", "راهنماها", "Guides", "guides"), ("guides-emergency.html", "اتفاقی افتاده؟", "Something happened?", "calendar")]
           if F.GUIDES_PUBLIC else [])),
    (("یادگیری", "Learning"), [
        ("learn.html", "آموزش", "Learn", "learn"), ("books.html", "کتابخانه", "Library", "books"),
        ("learn-earn.html", "یاد بگیر و توکن بگیر", "Learn and earn", "tmn"), ("tmn.html", "توکن TMN", "TMN token", "tmn")]),
    (("زندگی و فرهنگ", "Life & culture"), [
        ("automotive.html", "خودرو", "Cars", "auto"), ("housing.html", "معماری، ساختمان و مسکن", "Architecture, building & housing", "housing"),
        ("health.html", "سلامت و پزشکی", "Health & medicine", "health"), ("culture.html", "هنر، فرهنگ و میراث", "Arts, culture & heritage", "arts")]),
]
ORG = [("about.html", "درباره‌ی دیتومان", "About Ditoman", "posts"), ("editorial.html", "خط‌مشی تحریریه", "Editorial policy", "press"),
       ("photo-credits.html", "منابع تصاویر", "Photo credits", "books"), ("contact.html", "تماس", "Contact", "posts"),
       ("whitepaper", "وایت‌پیپر", "Whitepaper", "whitepaper")]
CHANNELS = [("https://t.me/Ditoman_tm", "تلگرام", "Telegram"), ("https://ble.ir/Ditoman", "بله", "Bale"),
            ("https://eitaa.com/DiToman", "ایتا", "Eitaa"), ("https://rubika.ir/DiToman", "روبیکا", "Rubika"),
            ("https://www.instagram.com/ditoman.media/", "اینستاگرام", "Instagram")]


def panel(en_page, names):
    def tile(h, fa, en, k):
        if h is None:
            return ""
        if h == "whitepaper":
            return F._tile(h, fa, en, k)
        return f'<a class="menu-tile" href="{link(h, en_page, names)}"><span class="mt-icon">{F._svg(k)}</span><span class="mt-l">{F.t(fa, en)}</span></a>'
    groups = COLS5 + [(("دیتومان", "Ditoman"), ORG)]
    cols = "".join(f'<section class="mp-col"><p class="mp-h">{F.t(*h)}</p><div class="menu-grid">{"".join(tile(*m) for m in items)}</div></section>'
                   for h, items in groups)
    chans = "".join(f'<a href="{h}" target="_blank" rel="noopener noreferrer">{F.t(fa, en)}</a>' for h, fa, en in CHANNELS)
    return (f'<div class="menu-panel mp" id="menuPanel" hidden role="dialog" aria-modal="true" aria-label="همه‌ی بخش‌ها | All sections">\n'
            f'      <div class="wrap">\n        <div class="mp-cols">{cols}</div>\n'
            f'        <p class="mp-h">{F.t("کانال‌ها", "Channels")}</p>\n        <div class="mp-ch">{chans}</div>\n      </div>\n    </div>')


def header(name, en_page, names):
    base = name.replace(".en.html", ".html")
    home = "index.en.html" if en_page else "/"  # Persian home uses its canonical URL
    iran = link("iran.html", en_page, names)
    iran_tab = "Inside Iran"   # on the home page too since 29 Dec 2026: the same words as the Persian tab and every other page
    tab = lambda href, fa, en, on: f'<a href="{href}"{" class=\"active\" aria-current=\"page\"" if on else ""}>{F.t(fa, en)}</a>'
    top = lambda href, svg, fa, fa_plain, en, on: (
        f'<a class="hd2-tl{" hd2-bourse" if "bourse" in href else ""}{" active" if on else ""}" href="{href}"{" aria-current=\"page\"" if on else ""}>{svg}'
        f'<span class="i-fa" lang="fa">{stretched(fa, fa_plain)}</span><span class="i-en" lang="en">{en}</span></a>')
    return (
        '<header class="hd2">\n'
        f'    <nav class="hd2-top" aria-label="بازارها | Markets">'
        f'{top(link("prices.html", en_page, names), SVG_PRICES, "قیمت‌هـای بـــازار", "قیمت‌های بازار", "Market prices", base == "prices.html")}'
        f'{top(link("bourse.html", en_page, names), SVG_BOURSE, "بـــورس", "بورس", "Stock exchange", base == "bourse.html")}</nav>\n'
        f'    <div class="wrap nav hd2-bar">\n      <div class="hd2-acc">{F.MENU_BTN}</div>\n      {F.brand_link(home)}\n'
        f'      <div class="nav-right"></div>\n    </div>\n'
        f'    <nav class="hd2-tabs" aria-label="اصلی | Main">{tab(home, "خانه", "Home", base == "index.html")}'
        f'{tab(iran, "درون ایران", iran_tab, base == "iran.html")}</nav>\n'
        f'    {panel(en_page, names)}\n  </header>')


HOME_STYLE = '<link rel="stylesheet" href="home.css">'


def home_order(s):
    """Preserve the order emitted by the home builder, including its access links."""
    if HOME_STYLE not in s:
        s = s.replace("</head>", HOME_STYLE + "\n</head>", 1)
    # Since 17 Dec 2026 build_front.py writes the home page in its final order (ten parts marked data-fs="N",
    # the banner is part 5): nothing is moved here any more.
    if 'data-fs="' in s:
        return s
    m = re.search(r'(\s*)<section class="fp-banner".*?</section>(\s*<nav class="fp-quick".*?</nav>)?', s, re.S)
    if not m or "data-nav2-moved" in s:
        return s
    block = m.group(0)
    s = s.replace(block, "", 1)
    block = block.replace('<section class="fp-banner"', '<section class="fp-banner" data-nav2-moved', 1)
    main = s.find('<main class="fp">')
    pair = re.compile(r'<div class="fp-pair"').search(s, main if main > -1 else 0)
    at = pair.start() if pair else s.find("\n  </main>")
    return s[:at] + block + s[at:]


STASH = re.compile(r"<!--nav1:([A-Za-z0-9+/=]*)-->")
TK_NEW = '\n  <div class="tk" data-ph aria-hidden="true" data-nav2></div>'


def pack(old):
    return base64.b64encode(zlib.compress(old.encode("utf-8"), 9)).decode("ascii")


def unpack(b):
    return zlib.decompress(base64.b64decode(b)).decode("utf-8")


def restore(s):
    """The page exactly as build_chrome left it, before this script: for build_chrome, the language builders and
    every script that reads a page's header. The old header travels with the page, compressed, in one comment."""
    s = seo_titles.plain(fa_only.restore(s))   # first: the English half of a Persian page back in its place, and its own title
    s = s.replace(HOME_STYLE + "\n", "", 1)
    s = map_restore(desc_restore(h1_restore(foot_restore(prices_restore(s)))))
    m = STASH.search(s)
    if not m or 'class="hd2"' not in s:
        return s
    old = unpack(m.group(1))
    s = s.replace(m.group(0), "", 1)
    s = re.sub(r'<header class="hd2">.*?</header>', lambda _: old, s, count=1, flags=re.S)
    s = s.replace(TK_NEW, "", 1)
    s = re.sub(r'(<body[^>]*?) data-nav="2"', r"\1", s, count=1)
    mb = re.search(r'(\s*)<section class="fp-banner" data-nav2-moved.*?</section>(\s*<nav class="fp-quick".*?</nav>)?', s, re.S)
    if mb:
        block = mb.group(0)
        s = s.replace(block, "", 1)
        block = block.replace(" data-nav2-moved", "", 1)
        at = s.find('\n    <section class="ld"')
        if at < 0:
            at = s.find('<main class="fp">') + len('<main class="fp">')
        s = s[:at] + block + s[at:]
    return s


def apply(s, name, names):
    if "<header" not in s or "<body" not in s:
        return s
    en_page = name.endswith(".en.html")
    if 'class="hd2"' not in s:
        m = re.search(r"<header>.*?</header>", s, re.S)
        if not m:
            return s
        s = s.replace(m.group(0), m.group(0) + "<!--nav1:" + pack(m.group(0)) + "-->", 1)
    s = re.sub(r'<header(?: class="hd2")?>.*?</header>', lambda m: header(name, en_page, names), s, count=1, flags=re.S)
    if 'class="tk"' not in s:   # the strip's place under the header, so nothing moves when ticker.js fills it
        s = s.replace("</header>", "</header>" + TK_NEW, 1)
    if 'data-nav="2"' not in s:
        s = re.sub(r"<body([^>]*)>", lambda m: f'<body{m.group(1)} data-nav="2">', s, count=1)
    s = foot_apply(s, en_page, names, home=name in ("index.html", "index.en.html"))
    s = h1_apply(s, name, en_page, names)
    s = desc_apply(s, name)
    s = map_apply(s, name)
    if name in ("index.html", "index.en.html"):
        s = home_order(s)
    if name in PRICES:
        s = prices_apply(s, en_page)
    return s


# ---------- One language per H1 (11 Dec 2026) ----------
# A page with its own twin (X.html and X.en.html) shows only its language; the other language's half of the main
# heading is kept in a comment, so restore() hands the language builders the bilingual heading they expect.
def edition(s, name, names, lang=""):
    """The home page of another language, with the menu, footer and stylesheet of the Persian and English one (manager,
    29 Dec 2026). It is built afresh every time, so no copy of the old header travels with it."""
    s = home_order(apply(s, name, names))
    fa = name == "index.html"   # the Arabic page is made from the Persian one, the seven others from the English one
    for label, own in (("بازارها | Markets", ("بازارها", "Markets")), ("اصلی | Main", ("منوی اصلی", "Main menu")),
                       ("همه‌ی بخش‌ها | All sections", ("همه‌ی بخش‌ها", "All sections")), ("Ditoman | دیتومان", ("دیتومان", "Ditoman"))):
        s = s.replace(f'aria-label="{label}"', f'aria-label="{own[0 if fa else 1]}"')
    if fa:
        s = s.replace("whitepaper-v5-fa.pdf", "whitepaper-v5.pdf")   # English is nearer to an Arab reader than Persian
    else:
        for old in re.findall(DMETA, s):
            s = s.replace(old, re.sub(r'content="[^"]*"', f'content="{DESC_EN}"', old), 1)
    # "Other editions" in the footer: Persian and English too, and not the language of the page itself. Full addresses,
    # so that the language builders do not turn them into this language's own home page.
    s = re.sub(rf'<a href="index\.{lang}\.html" hreflang="{lang}"[^>]*>[^<]*</a>(?: · )?', "", s) if lang else s
    s = re.sub(r'(<p class="fo-eds">.*?</span> )(?=<a )', lambda m: m[1] + '<!--i18n:keep--><a href="https://ditoman.com/" hreflang="fa" lang="fa-IR">فارسی</a> · '
               '<a href="https://ditoman.com/index.en.html" lang="en-GB">English</a><!--/i18n:keep--> · ', s, count=1, flags=re.S)
    s = re.sub(r"</a> · </p>", "</a></p>", s)
    return re.sub(r"<!--nav(?:1|1f|2h|2d|2m):[A-Za-z0-9+/=]*-->", "", s)


HSTASH = re.compile(r"<!--nav2h:([A-Za-z0-9+/=]*)-->")


def h1_apply(s, name, en_page, names):
    twin = name.replace(".en.html", ".html") if en_page else name.replace(".html", ".en.html")
    if twin not in names or HSTASH.search(s):
        return s
    m = re.search(r"<h1\b[^>]*>(.*?)</h1>", s, re.S)
    if not m:
        return s
    other = "fa" if en_page else "en"
    body = r'(?:(?!<span\b|</span>).)*'   # text and simple inline tags (em, b), no nested spans
    sp = re.search(r'<span class="i-%s" lang="%s">%s</span>' % (other, other, body), m.group(1), re.S)
    mine = "en" if en_page else "fa"
    keep = re.search(r'<span class="i-%s" lang="%s">%s</span>' % (mine, mine, body), m.group(1), re.S)
    if not sp or not keep:
        return s
    inner = m.group(1).replace(sp.group(0), "<!--nav2h:" + pack(sp.group(0)) + "-->", 1)
    return s[:m.start(1)] + inner + s[m.end(1):]


def h1_restore(s):
    return HSTASH.sub(lambda m: unpack(m.group(1)), s, count=1)


# ---------- Home description (Persian): a fuller snippet for search results, Persian home only (11 Dec 2026) ----------
DESC_EN = "Ditoman is an independent media site with Iranian roots: economy and markets, gold and dollar prices, technology, free lessons and Iran in data."   # the seven editions made from the English page
DESC = {"index.html": "دیتومان، رسانه‌ی مستقل دانش و تحلیل با ریشه‌ی ایرانی و نگاه جهانی: اخبار اقتصاد و بازار، قیمت دلار و طلا، تالار بورس، فناوری، آموزش و شناخت ایران."}
DSTASH = re.compile(r"<!--nav2d:([A-Za-z0-9+/=]*)-->")
DMETA = r'<meta (?:name|property)="(?:description|og:description|twitter:description)" content="[^"]*"\s*/?>'


def desc_apply(s, name):
    if name not in DESC or DSTASH.search(s):
        return s
    olds = re.findall(DMETA, s)
    if not olds:
        return s
    for o in olds:
        s = s.replace(o, re.sub(r'content="[^"]*"', 'content="' + DESC[name] + '"', o), 1)
    return s.replace("</head>", "<!--nav2d:" + pack("\n".join(olds)) + "--></head>", 1)


def desc_restore(s):
    m = DSTASH.search(s)
    if not m:
        return s
    olds = unpack(m.group(1)).split("\n")
    s = s.replace(m.group(0), "", 1)
    news = re.findall(DMETA, s)
    for n, o in zip(news, olds):
        s = s.replace(n, o, 1)
    return s


# ---------- Iran Navigator: the province map replaces the placeholder (iran.html, iran.en.html; 11 Dec 2026) ----------
MSTASH = re.compile(r"<!--nav2m:([A-Za-z0-9+/=]*)-->")
MAP_RE = re.compile(r'<section class="ng-sec(?: pm)?" id="map">.*?</section>', re.S)


def map_apply(s, name):
    if name not in ("iran.html", "iran.en.html"):
        return s
    import iran_provinces
    m = MAP_RE.search(s)
    if not m:
        return s
    new = iran_provinces.section()
    if MSTASH.search(s):
        return s[:m.start()] + new + s[m.end():]
    return s[:m.start()] + new + "<!--nav2m:" + pack(m.group(0)) + "-->" + s[m.end():]


def map_restore(s):
    m = MSTASH.search(s)
    if not m:
        return s
    old = unpack(m.group(1))
    s = s.replace(m.group(0), "", 1)
    return MAP_RE.sub(lambda _: old, s, count=1)


# ---------- Footer (Persian and English pages only, final design 11 Dec 2026) ----------
# Five columns, then one quiet line: copyright and the other editions as plain links (no box). The page's original
# footer travels with it in a comment, like the header, so restore() gives the language builders the page unchanged.
FSTASH = re.compile(r"<!--nav1f:([A-Za-z0-9+/=]*)-->")
EDITIONS = [("ar", "العربية"), ("zh", "中文"), ("tr", "Türkçe"), ("ru", "Русский"), ("pt", "Português"), ("es", "Español"),
            ("fr", "Français"), ("de", "Deutsch")]
FCOLS = [(head, [(h, fa, en) for h, fa, en, _ in items]) for head, items in COLS5]   # the same five columns as the menu


def footer(en_page, names, logo, home=False):
    t = lambda fa, en: f'<span class="i-fa" lang="fa">{fa}</span><span class="i-en" lang="en">{en}</span>'
    cols = []
    for (hfa, hen), items in FCOLS:
        a = []
        for href, fa, en in items:
            ext = href.startswith("http")
            a.append(f'<a href="{href if ext else link(href, en_page, names)}"'
                     f'{" target=\"_blank\" rel=\"noopener noreferrer\"" if ext else ""}>{t(fa, en)}</a>')
        cols.append(f'<div class="fo-col"><h3>{t(hfa, hen)}</h3>{"".join(a)}</div>')
    wp = ('<a class="i-fa" lang="fa" href="whitepaper-v5-fa.pdf" target="_blank" rel="noopener noreferrer">وایت‌پیپر</a>'
          '<a class="i-en" lang="en" href="whitepaper-v5.pdf" target="_blank" rel="noopener noreferrer">Whitepaper</a>')
    org_links = "".join(wp if h == "whitepaper" else f'<a href="{link(h, en_page, names)}">{t(fa, en)}</a>' for h, fa, en, _ in ORG)
    chan_links = "".join(f'<a href="{h}" target="_blank" rel="noopener noreferrer">{t(fa, en)}</a>' for h, fa, en in CHANNELS)
    channels = t("دنبال کنید", "Follow us") if home else t("کانال‌ها", "Channels")
    org = (f'<p><span class="fo-org-h">{t("دیتومان", "Ditoman")}</span>{org_links}</p>'
           f'<p><span class="fo-org-h">{channels}</span>{chan_links}</p>')
    eds = " · ".join(f'<a href="index.{c}.html" hreflang="{c}" lang="{c}">{n}</a>' for c, n in EDITIONS)
    year = time.gmtime().tm_year
    return ('<footer class="fo fo2">\n    <div class="fo-in">\n'
            f'      <div class="fo-top">{logo}<span class="fo-tag" translate="no"><!--i18n:keep-->Learn · Connect · Evolve<!--/i18n:keep--></span></div>\n'
            f'      <div class="fo-cols">{"".join(cols)}</div>\n'
            f'      <div class="fo-org">{org}</div>\n'
            f'      <div class="fo-base2"><p class="fo-copy">{t(f"© ۲۰۲۲–{F.fa_num(str(year))} دیتومان", f"© 2022–{year} Ditoman")}</p>'
            f'<p class="fo-eds"><span class="fo-eds-h">{t("نسخه‌های دیگر:", "Other editions:")}</span> {eds}</p></div>\n'
            '    </div>\n  </footer>')


def foot_apply(s, en_page, names, home=False):
    if 'class="fo fo2"' in s:
        old = None
    else:
        m = re.search(r'<footer class="fo">.*?</footer>', s, re.S)
        if not m:
            return s
        old = m.group(0)
    src = unpack(FSTASH.search(s).group(1)) if old is None else old
    lg = re.search(r'<a class="fo-logo".*?</a>', src, re.S)
    logo = lg.group(0) if lg else ""
    if not en_page:
        logo = logo.replace('href="index.html"', 'href="/"', 1)
    new = footer(en_page, names, logo, home=home)
    if old is None:
        return re.sub(r'<footer class="fo fo2">.*?</footer>', lambda _: new, s, count=1, flags=re.S)
    return s.replace(old, new + "<!--nav1f:" + pack(old) + "-->", 1)


def foot_restore(s):
    m = FSTASH.search(s)
    if not m or 'class="fo fo2"' not in s:
        return s
    old = unpack(m.group(1))
    s = s.replace(m.group(0), "", 1)
    return re.sub(r'<footer class="fo fo2">.*?</footer>', lambda _: old, s, count=1, flags=re.S)


# ---------- Market prices page (prices.html, prices.en.html): six category tiles, comparison first, purchase-date tool ----------
# Only the Persian and English pages change; prices.ar/de/... are built from the untouched page, so every change here is
# reversible: restore() puts the page back exactly as it was (price_summary.py and other writers keep working on it).
PRICES = {"prices.html", "prices.en.html"}
ICON = {
 "gold": '<circle cx="12" cy="12" r="8"/><path d="M12 7.5v9M9.6 10.1c0-1 1-1.7 2.4-1.7s2.4.6 2.4 1.6c0 2.4-4.8 1.4-4.8 3.8 0 1 1 1.6 2.4 1.6s2.4-.7 2.4-1.7"/>',
 "food": '<path d="M4 9h16l-2 11H6zM8 9l3-5M16 9l-3-5M9 13v4M15 13v4M12 13v4"/>',
 "crypto": '<path d="M8 6h5.5a2.5 2.5 0 010 5H8zM8 11h6.5a2.5 2.5 0 010 5H8zM8 6v10M10 4v2M13 4v2M10 16v2M13 16v2"/>',
 "car": '<path d="M5 16v-4l2-5h10l2 5v4M3 16h18v3H3zM7 19v2M17 19v2"/>',
 "home": '<path d="M3 11l9-7 9 7M5 10v10h14V10M10 20v-6h4v6"/>',
 "calc": '<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M8 7h8M8 12h1M12 12h0M15 12h1M8 16h1M12 16h0M15 16h1"/>',
}
TILES = [  # key, fa, en, href, colour (only categories that have prices behind them: manager, 24 Dec 2026)
 ("gold", "طلا و ارز", "Gold & currency", "#live", "#B8860B"),
 ("food", "مواد غذایی", "Food", "#food", "#8A5A2B"),
 ("crypto", "رمزارز", "Crypto", "#live", "#D9730D"),
 ("car", "خودرو", "Cars", "automotive.html", "#C8102E"),
 ("home", "مسکن و زمین", "Housing & land", "housing.html", "#3E7CB1"),
 ("calc", "ماشین‌حساب‌ها", "Calculators", "#when", "#090909"),
]
def tile(k, fa, en, href, col):
    svg = f'<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{ICON[k]}</svg>'
    head = f'<span class="pr-ic">{svg}</span><b><span lang="fa">{fa}</span><span lang="en">{en}</span></b>'
    return f'<a class="pr-tile" href="{href}">{head}<span class="pr-v" id="tv-{k}"></span></a>'
tiles = "".join(tile(*t) for t in TILES)

TILES_HTML = f'''
    <section class="block pr-top" style="padding-top:4px">
      <div class="wrap">
        <nav class="pr-tiles" aria-label="دسته‌های قیمت | Price categories">{tiles}</nav>
      </div>
    </section>
'''

WHEN_HTML = '''
    <section class="block" id="when" style="padding-top:8px">
      <div class="wrap">
        <article class="chart-card wide pr-when">
          <div class="cc-head"><div>
            <h2><span lang="fa">قیمت در تاریخ خرید</span><span lang="en">Price on your purchase date</span></h2>
            <p><span lang="fa">کالا و ماهی را که خریده‌اید انتخاب کنید: قیمت آن ماه، قیمت امروز و درصد تغییر را ببینید. عدد گذشته میانگین قیمت پایانی روزانه‌ی همان ماه است.</span><span lang="en">Choose an item and the month you bought it: see that month's price, today's price and the change. The past figure is the average of that month's daily closing prices.</span></p>
          </div></div>
          <div class="pw-form">
            <label class="pw-full"><span lang="fa">کالا</span><span lang="en">Item</span><select id="pwItem"></select></label>
            <label><span lang="fa">سال</span><span lang="en">Year</span><select id="pwYear"></select></label>
            <label><span lang="fa">ماه</span><span lang="en">Month</span><select id="pwMonth"></select></label>
            <label class="pw-full"><span lang="fa">مبلغی که پرداخت کردید، به تومان (اختیاری)</span><span lang="en">Amount you paid, in toman (optional)</span><input id="pwAmt" inputmode="numeric" autocomplete="off" /></label>
          </div>
          <div class="pw-res" id="pwRes" aria-live="polite"></div>
          <p class="note"><span lang="fa">منبع: قیمت‌های پایانی روزانه‌ی TGJU که دیتومان نگه می‌دارد. اگر برای ماهی داده‌ای نباشد، صریحاً گفته می‌شود.</span><span lang="en">Source: TGJU daily closing prices kept by Ditoman. A month without data is reported as unavailable.</span></p>
        </article>
      </div>
    </section>
'''

FOOD_HTML = '''
    <section class="block" id="food" style="padding-top:8px">
      <div class="wrap">
        <article class="chart-card wide">
          <div class="cc-head"><div>
            <h2><span lang="fa">مواد غذایی</span><span lang="en">Food</span></h2>
            <p id="foodNote"></p>
          </div></div>
          <ul class="pr-food" id="foodList"></ul>
        </article>
      </div>
    </section>
'''

# Tarazu (ترازوی دیتومان), the real-profit tool: kept here so every site build puts it back (11 Dec 2026)
TARAZU_HTML = '''
    <section class="block" id="profit" style="padding-top:8px">
      <div class="wrap">
        <article class="chart-card wide pr-when tz">
          <div class="cc-head"><div>
            <h2><span lang="fa">ترازوی دیتومان</span><span lang="en">Ditoman Tarazu</span></h2>
            <p id="tzIntro"></p>
            <button type="button" class="tz-link" id="tzExBtn" aria-expanded="false" aria-controls="tzEx"><span lang="fa">دیدن یک مثال</span><span lang="en">See an example</span></button>
          </div></div>
          <div class="tz-ex" id="tzEx" hidden></div>
          <div class="tz-modes" id="rpMode" role="group" aria-label="چه چیزی را می‌سنجید؟ | What are you weighing?">
            <span class="tz-ml"><span lang="fa">برای:</span><span lang="en">For:</span></span>
            <button type="button" data-m="goods" aria-pressed="true"><span lang="fa">فروش کالا</span><span lang="en">A sale</span></button>
            <button type="button" data-m="home" aria-pressed="false"><span lang="fa">خانه و ملک</span><span lang="en">Home</span></button>
            <button type="button" data-m="car" aria-pressed="false"><span lang="fa">خودرو</span><span lang="en">Car</span></button>
            <button type="button" data-m="cash" aria-pressed="false"><span lang="fa">سپرده</span><span lang="en">Savings</span></button>
          </div>
          <div class="tz-step">
            <h3 class="tz-h"><span lang="fa">خرید</span><span lang="en">Purchase</span></h3>
            <div class="tz-f" id="tzBuyDate"><span class="tz-q" id="tzBuyDateQ"></span>
              <div class="tz-date"><select id="rpBD" aria-label="روز | Day"></select><select id="rpBM" aria-label="ماه | Month"></select><select id="rpBY" aria-label="سال | Year"></select></div></div>
            <div class="tz-f" id="tzQtyF"><label class="tz-q" for="rpQty" id="tzQtyQ"></label>
              <div class="tz-amt"><input id="rpQty" inputmode="decimal" autocomplete="off" /><span class="tz-u" id="tzQtyU"></span></div><span class="tz-hint" id="tzQtyH"></span></div>
            <div class="tz-f" id="tzCostF"><label class="tz-q" for="rpCost" id="tzCostQ"></label>
              <div class="tz-amt"><input id="rpCost" inputmode="numeric" autocomplete="off" /><span class="tz-u"><span lang="fa">تومان</span><span lang="en">toman</span></span></div><span class="tz-hint" id="tzCostH"></span></div>
          </div>
          <div class="tz-step">
            <h3 class="tz-h" id="tzSellT"></h3>
            <div class="tz-f" id="tzSellDate"><span class="tz-q" id="tzSellDateQ"></span>
              <div class="tz-date"><select id="rpSD" aria-label="روز | Day"></select><select id="rpSM" aria-label="ماه | Month"></select><select id="rpSY" aria-label="سال | Year"></select></div></div>
            <div class="tz-f" id="tzPriceF"><label class="tz-q" for="rpPrice" id="tzPriceQ"></label>
              <div class="tz-amt"><input id="rpPrice" inputmode="numeric" autocomplete="off" /><span class="tz-u"><span lang="fa">تومان</span><span lang="en">toman</span></span></div><span class="tz-hint" id="tzPriceH"></span></div>
          </div>
          <details class="tz-more" id="tzMore">
            <summary><span lang="fa">تنظیمات بیشتر</span><span lang="en">More settings</span></summary>
            <div class="tz-f" id="tzNF"><label class="tz-q" for="rpN"><span lang="fa">چند عدد فروختید؟</span><span lang="en">How many did you sell?</span></label>
              <div class="tz-amt"><input id="rpN" inputmode="numeric" autocomplete="off" placeholder="1" /><span class="tz-u"><span lang="fa">عدد</span><span lang="en">items</span></span></div><span class="tz-hint"><span lang="fa">اگر خالی بماند، حساب برای یک عدد است.</span><span lang="en">Leave it empty to work out one item.</span></span></div>
            <div class="tz-f" id="tzExtraF"><label class="tz-q" for="rpExtra" id="tzExtraQ"></label>
              <div class="tz-amt"><input id="rpExtra" inputmode="numeric" autocomplete="off" placeholder="0" /><span class="tz-u"><span lang="fa">تومان</span><span lang="en">toman</span></span></div><span class="tz-hint" id="tzExtraH"></span></div>
            <div class="tz-f" id="tzMarginF"><label class="tz-q" for="rpMargin"><span lang="fa">سود واقعی هدف (اختیاری)</span><span lang="en">Target real margin (optional)</span></label>
              <div class="tz-amt"><input id="rpMargin" inputmode="numeric" autocomplete="off" placeholder="20" /><span class="tz-u">%</span></div><span class="tz-hint"><span lang="fa">ترازو قیمتی را پیشنهاد می‌دهد که این مقدار سود واقعی بدهد.</span><span lang="en">Tarazu suggests the price that would give this real margin.</span></span></div>
          </details>
          <div class="tz-step">
            <h3 class="tz-h"><span lang="fa">با چه چیزی مقایسه کنیم؟</span><span lang="en">What should we compare with?</span></h3>
            <div class="rp-seg" id="rpBench" role="group" aria-label="معیار | Yardstick">
              <button type="button" data-k="usd_free" aria-pressed="true"><span lang="fa">دلار آزاد</span><span lang="en">Free-market dollar</span></button>
              <button type="button" data-k="gold18_gram" aria-pressed="false"><span lang="fa">طلای ۱۸ عیار</span><span lang="en">18k gold</span></button>
              <button type="button" data-k="usdt" aria-pressed="false"><span lang="fa">تتر</span><span lang="en">Tether</span></button>
              <button type="button" data-k="coin_emami" aria-pressed="false"><span lang="fa">سکه امامی</span><span lang="en">Emami coin</span></button>
            </div>
            <p class="tz-hint tz-bx" id="tzBenchX"></p>
          </div>
          <button type="button" class="tz-go" id="tzGo"><span lang="fa">محاسبه سود و زیان</span><span lang="en">Work out the profit or loss</span></button>
          <div class="tz-out" id="rpRes" aria-live="polite" tabindex="-1"></div>
          <p class="note"><span lang="fa">نرخ هر روز، قیمت پایانی TGJU در همان روز است؛ اگر آن روز تعطیل بوده، آخرین قیمت پیش از آن به کار می‌رود و تاریخش در جزئیات نوشته می‌شود. ترازو حسابداری مالیاتی یا قیمت‌گذاری رسمی ملک و خودرو نیست، توصیه خرید و فروش هم نیست و چیزی از شما ذخیره نمی‌کند.</span><span lang="en">Each day's rate is the TGJU closing price for that day; on a day without trading the last earlier close is used and its date is shown in the details. Tarazu is not tax accounting or an official valuation of property or cars, not advice to buy or sell, and it stores nothing you type.</span></p>
          <a class="rp-more" href="real-profit-toman-dollar-gold.html"><span lang="fa">چرا سود تومانی گول‌زننده است؟ مقاله را بخوانید ←</span><span lang="en">Why toman profit can mislead: read the article →</span></a>
        </article>
      </div>
    </section>
'''

NOTICE = '''
    <section class="block" style="padding-top:0">
      <div class="wrap">
        <p class="pr-notice"><span lang="fa">قیمت‌ها میانگین‌های تقریبی‌اند و فقط برای اطلاع‌رسانی و مقایسه ارائه می‌شوند. دیتومان تعهدی نسبت به این قیمت‌ها ندارد.</span><span lang="en">Prices are approximate averages, shown for information and comparison only. Ditoman accepts no obligation in respect of them.</span></p>
      </div>
    </section>
'''

PRICES_CSS = """
    /* price categories, purchase-date tool, food and notice (navigation v2, 11 Dec 2026) */
    .pr-tiles{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
    .pr-tile{display:flex;flex-direction:column;gap:4px;min-height:132px;padding:14px;background:#fff;border:1px solid #E2D5C5;border-radius:12px;color:#090909!important;text-decoration:none}
    a.pr-tile:hover,a.pr-tile:focus-visible{border-color:#090909}
    .pr-ic{width:48px;height:48px;border-radius:12px;display:grid;place-items:center;background:#090909;color:#FFD000;margin-bottom:4px}
    .pr-ic svg{width:28px;height:28px}
    .pr-tile b{font-size:1.02rem;font-weight:900;line-height:1.4}
    .pr-v{font-size:.82rem;font-weight:700;color:#3d3832;line-height:1.6}
    @media (max-width:820px){.pr-tiles{grid-template-columns:repeat(2,minmax(0,1fr))}}
    .pw-form{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;margin:12px 0}
    .pw-form label{display:flex;flex-direction:column;gap:4px;font-size:.8rem;font-weight:700}
    .pw-form .pw-full{grid-column:1/-1}
    .pw-form select,.pw-form input{height:46px;border:1px solid #cdbfae;border-radius:8px;padding:0 10px;background:#fff;color:#090909;font:inherit;font-size:16px}
    .pw-res{background:#090909;color:#fff;border-radius:10px;padding:14px 16px;display:grid;gap:8px}
    .pw-res .r{display:flex;justify-content:space-between;gap:12px;align-items:baseline;border-bottom:1px solid #2c2c2c;padding-bottom:7px}
    .pw-res .r:last-child{border-bottom:0}.pw-res .k{color:#c9c3bb;font-size:.85rem}.pw-res .v{font-weight:900;font-size:1.1rem}
    .pw-res .big{font-size:1.7rem;color:#FFD000}
    .pr-food{list-style:none;margin:10px 0 0;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,200px),1fr));gap:10px}
    .pr-food li{background:#fff;border:1px solid #E2D5C5;border-radius:8px;padding:10px 12px;display:flex;justify-content:space-between;gap:8px;font-weight:700}
    #gallery:not(.all) .month:nth-child(n+2){display:none}
    #gallery.all + .pr-more{display:none}
    .pr-more{margin-top:12px;min-height:44px;padding:0 18px;border-radius:8px;border:1px solid #090909;background:#fff;font:inherit;font-weight:800;cursor:pointer}
    .pr-notice{font-size:.85rem;line-height:1.9;color:#3d3832;background:#FBF6EF;border:1px dashed #cdbfae;border-radius:10px;padding:12px 14px;margin:0}
    /* Tarazu (ترازوی دیتومان) */
    .tz .cc-head p{margin-bottom:6px}
    .tz-link{background:none;border:0;padding:4px 0;color:#192B78;font:inherit;font-weight:800;text-decoration:underline;cursor:pointer;min-height:36px}
    .tz-ex{border:1px dashed #cdbfae;background:#FBF6EF;border-radius:10px;padding:12px 14px;margin:6px 0 10px;line-height:1.9;font-size:.92rem}
    .tz-ex .tz-tag{display:inline-block;background:#192B78;color:#fff;border-radius:999px;padding:1px 10px;font-size:.75rem;font-weight:800;margin-bottom:6px}
    .tz-modes{display:flex;flex-wrap:wrap;align-items:center;gap:5px;margin:8px 0 4px}
    .tz-modes .tz-ml{font-size:.8rem;font-weight:800;color:#5c5248}
    .tz-modes button{border:1px solid #cdbfae;background:#fff;color:#3d3832;border-radius:999px;padding:5px 10px;font:inherit;font-size:.8rem;font-weight:700;cursor:pointer;min-height:34px}
    .tz-modes button[aria-pressed="true"]{border-color:#090909;color:#090909;box-shadow:inset 0 0 0 1px #090909}
    .tz-step{border-top:1px dashed #e2d5c5;margin-top:12px;padding-top:10px;display:grid;gap:12px}
    .tz-h{margin:0;font-size:.95rem;font-weight:900;color:#090909}
    .tz-f{display:grid;gap:5px}
    .tz-q{font-size:.88rem;font-weight:800;color:#2b2621}
    .tz-hint{font-size:.78rem;color:#6b6157;line-height:1.7}
    .tz-bx{margin:0}
    .tz-date{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.3fr) minmax(0,1fr);gap:6px}
    .tz-amt{display:flex;align-items:center;border:1px solid #cdbfae;border-radius:8px;background:#fff;overflow:hidden}
    .tz-amt input{flex:1;min-width:0;height:48px;border:0;padding:0 12px;font:inherit;font-size:17px;font-weight:700;background:transparent;color:#090909;direction:ltr;text-align:right}
    html[data-lang="en"] .tz-amt input{text-align:left}
    .tz-u{padding:0 12px;font-size:.85rem;font-weight:800;color:#5c5248;white-space:nowrap}
    .tz-date select{height:48px;border:1px solid #cdbfae;border-radius:8px;padding:0 8px;background:#fff;color:#090909;font:inherit;font-size:16px;min-width:0}
    .tz-f.tz-miss .tz-amt,.tz-f.tz-miss .tz-date select{border-color:#c0392b;box-shadow:0 0 0 2px rgba(192,57,43,.15)}
    .tz-err{font-size:.8rem;font-weight:800;color:#b03021}
    .tz-more{margin-top:12px;border:1px solid #e2d5c5;border-radius:10px;padding:0 12px;background:#fff}
    .tz-more summary{cursor:pointer;font-weight:800;font-size:.88rem;padding:12px 0;color:#3d3832}
    .tz-more[open]{padding-bottom:12px}.tz-more[open] .tz-f{margin-top:10px}
    .tz-go{display:block;width:100%;margin-top:16px;min-height:52px;border:0;border-radius:10px;background:#090909;color:#FFD000;font:inherit;font-size:1.05rem;font-weight:900;cursor:pointer}
    .tz-out:empty{display:none}
    .tz-out{margin-top:14px;background:#090909;color:#fff;border-radius:12px;padding:16px;outline:none}
    .tz-sum{font-size:1.08rem;font-weight:800;line-height:1.9;margin:0}
    .tz-badge{display:inline-block;border-radius:999px;padding:2px 12px;font-size:.85rem;font-weight:900;margin:0 0 10px}
    .tz-badge.bad{background:#5a1a1a;color:#ffd6d6}.tz-badge.ok{background:#10301c;color:#c8f2d6}.tz-badge.warn{background:#3a2c05;color:#FFE27A}
    .tz-act{margin:12px 0 0;padding:12px 14px;border-radius:10px;background:#1c1c1c;font-size:1rem;font-weight:800;line-height:1.9;color:#FFD000}
    .tz-act small{display:block;color:#c9c3bb;font-weight:600;font-size:.8rem}
    .tz-det{margin-top:12px}.tz-det summary{cursor:pointer;color:#c9c3bb;font-size:.85rem;font-weight:800;padding:6px 0}
    .tz-det .r{display:flex;justify-content:space-between;gap:12px;align-items:baseline;border-bottom:1px solid #2c2c2c;padding:7px 0;font-size:.85rem}
    .tz-det .r .k{color:#c9c3bb}.tz-det .r .v{font-weight:800;text-align:end}
    .tz-det .tz-fx{color:#c9c3bb;font-size:.78rem;line-height:1.8;margin:8px 0 0}
    .tz-stale{margin:0;color:#FFE27A;font-weight:800;line-height:1.8}
    .tz [hidden]{display:none!important}
    .tz-tag{display:inline-block;background:#192B78;color:#fff;border-radius:999px;padding:1px 10px;font-size:.75rem;font-weight:800;margin-bottom:6px}
    .rp-seg{display:flex;flex-wrap:wrap;gap:6px;margin:2px 0}
    .rp-seg button{border:1px solid #cdbfae;background:#fff;color:#090909;border-radius:999px;padding:7px 14px;font:inherit;font-size:.86rem;font-weight:700;cursor:pointer;min-height:38px}
    .rp-seg button[aria-pressed="true"]{background:#090909;color:#FFD000;border-color:#090909}
    .rp-more{display:inline-block;margin-top:10px;font-weight:800;color:#192B78;text-decoration:underline}
"""

PRICES_JS = r"""
  <script>
  /* price categories, purchase-date tool and food list (navigation v2, 11 Dec 2026) */
  (function () {
    var en = function () { return document.documentElement.getAttribute("data-lang") === "en"; };
    var FD = function (x) { return en() ? String(x) : String(x).replace(/\d/g, function (d) { return "۰۱۲۳۴۵۶۷۸۹"[d]; }); };
    var nf = function (v, d) { return FD(Number(v).toLocaleString("en-US", { maximumFractionDigits: d || 0, minimumFractionDigits: d || 0 })).replace(/,/g, en() ? "," : "٬"); };
    var put = function (id, fa, e) { var el = document.getElementById(id); if (el) el.innerHTML = '<span lang="fa">' + fa + '</span><span lang="en">' + e + "</span>"; };
    var MFA = ["فروردین", "اردیبهشت", "خرداد", "تیر", "مرداد", "شهریور", "مهر", "آبان", "آذر", "دی", "بهمن", "اسفند"];
    var MEN = ["Farvardin", "Ordibehesht", "Khordad", "Tir", "Mordad", "Shahrivar", "Mehr", "Aban", "Azar", "Dey", "Bahman", "Esfand"];
    function g2j(gy, gm, gd) {
      var gdm = [0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334], gy2 = gm > 2 ? gy + 1 : gy;
      var days = 355666 + 365 * gy + Math.floor((gy2 + 3) / 4) - Math.floor((gy2 + 99) / 100) + Math.floor((gy2 + 399) / 400) + gd + gdm[gm - 1];
      var jy = -1595 + 33 * Math.floor(days / 12053); days %= 12053; jy += 4 * Math.floor(days / 1461); days %= 1461;
      if (days > 365) { jy += Math.floor((days - 1) / 365); days = (days - 1) % 365; }
      return days < 186 ? [jy, 1 + Math.floor(days / 31), 1 + days % 31] : [jy, 7 + Math.floor((days - 186) / 30), 1 + (days - 186) % 30];
    }
    var jd = function (iso) { var p = iso.slice(0, 10).split("-").map(Number); return g2j(p[0], p[1], p[2]); };
    var jtxt = function (iso) { var j = jd(iso); return [FD(j[2]) + " " + MFA[j[1] - 1] + " " + FD(j[0]), j[2] + " " + MEN[j[1] - 1] + " " + j[0]]; };

    // tiles: the headline number of each category that has a verified source, with its date
    fetch("market/latest.json", { cache: "no-cache" }).then(function (r) { return r.json(); }).then(function (j) {
      // a source that failed: the last good value from last_known, with its own date (PLAN-2027-Q1, task 1)
      var lk = j.last_known || {}, ui = (j.iran || {}).usd, bi = (j.global || {}).btc;
      var u = ui || (lk.iran || {}).usd, b = bi || (lk.global || {}).btc;
      var tz = function (iso) { var d = new Date(Date.parse(iso) + 12600000); return isNaN(d) ? "" : d.toISOString(); };   // the Tehran calendar day
      var when = function (e, cur, own) { var iso = cur ? (e[own] || j.fetched_utc) : e.as_of; return iso && tz(iso) ? jtxt(tz(iso)) : ["", ""]; };
      var tag = function (cur) { return cur ? ["", ""] : [" (آخرین مقدار ثبت‌شده)", " (last recorded value)"]; };
      if (u && u.value_toman) { var t = when(u, ui, "quoted_at"), g = tag(ui); put("tv-gold", "دلار آزاد " + nf(u.value_toman) + " تومان · " + t[0] + g[0], "US dollar " + nf(u.value_toman) + " toman · " + t[1] + g[1]); }
      if (b && b.value) { var t2 = when(b, bi, "market_time_utc"), g2 = tag(bi); put("tv-crypto", "بیت‌کوین " + nf(b.value) + " دلار · " + t2[0] + g2[0], "Bitcoin $" + nf(b.value) + " · " + t2[1] + g2[1]); }
    }).catch(function () {});
    put("tv-calc", "قیمت در تاریخ خرید", "Price on your purchase date");
    put("tv-car", "اخبار، قوانین و قیمت‌های خودرو", "Car news, rules and prices");

    // food: monthly averages, with their period and source
    var FOOD = [["rice_iran", "برنج ایرانی", "Iranian rice"], ["rice_foreign", "برنج خارجی", "Imported rice"], ["chicken", "مرغ", "Chicken"], ["eggs", "تخم‌مرغ", "Eggs"], ["lamb", "گوشت گوسفندی", "Lamb"]];
    fetch("market/staples.json", { cache: "no-cache" }).then(function (r) { return r.json(); }).then(function (s) {
      if (!s.verified) return;
      var li = FOOD.filter(function (f) { return s[f[0]]; }).map(function (f) {
        return '<li><span><span lang="fa">' + f[1] + '</span><span lang="en">' + f[2] + '</span></span><span>' + nf(s[f[0]]) + ' <small><span lang="fa">تومان/کیلو</span><span lang="en">toman/kg</span></small></span></li>';
      }).join("");
      document.getElementById("foodList").innerHTML = li;
      var periodEn = String(s.period).replace(/(فروردین|اردیبهشت|خرداد|تیر|مرداد|شهریور|مهر|آبان|آذر|دی|بهمن|اسفند)/, function (m) { return { "فروردین": "Farvardin", "اردیبهشت": "Ordibehesht", "خرداد": "Khordad", "تیر": "Tir", "مرداد": "Mordad", "شهریور": "Shahrivar", "مهر": "Mehr", "آبان": "Aban", "آذر": "Azar", "دی": "Dey", "بهمن": "Bahman", "اسفند": "Esfand" }[m]; }).replace(/[۰-۹]/g, function (d) { return "۰۱۲۳۴۵۶۷۸۹".indexOf(d); });
      put("foodNote", "میانگین شهری " + s.period + "، " + (s.src_food || ""), "Average urban prices, " + periodEn + " (Persian calendar), from Statistical Centre of Iran figures as reported in the press.");
      if (s.chicken) put("tv-food", "مرغ " + nf(s.chicken) + " تومان/کیلو · میانگین " + s.period, "Chicken " + nf(s.chicken) + " toman/kg · " + periodEn + " average");
    }).catch(function () {});

    // the report archive: the latest month first, the rest on request
    var all = document.getElementById("galAll");
    if (all) all.addEventListener("click", function () { document.getElementById("gallery").classList.add("all"); });
    var jump = document.getElementById("jumpDate");
    if (jump) jump.addEventListener("change", function () { document.getElementById("gallery").classList.add("all"); }, true);

    // price on your purchase date: monthly average of daily closes from market/series
    var ITEMS = [["usd_free", "دلار آزاد", "Free-market dollar", "toman"], ["eur", "یورو", "Euro", "toman"], ["aed", "درهم امارات", "UAE dirham", "toman"],
      ["gold18_gram", "طلای ۱۸ عیار (گرم)", "18k gold (gram)", "toman"], ["coin_emami", "سکه امامی", "Emami coin", "toman"],
      ["coin_half", "نیم‌سکه", "Half coin", "toman"], ["coin_quarter", "ربع‌سکه", "Quarter coin", "toman"], ["usdt", "تتر", "Tether", "toman"],
      ["btc", "بیت‌کوین", "Bitcoin", "usd"], ["gold_oz", "انس جهانی طلا", "Gold, ounce", "usd"]];
    var selI = document.getElementById("pwItem"), selY = document.getElementById("pwYear"), selM = document.getElementById("pwMonth"),
        amt = document.getElementById("pwAmt"), out = document.getElementById("pwRes"), cache = {};
    if (!selI) return;
    function fill() {
      var keepI = selI.value || "usd_free", keepY = selY.value || "1402", keepM = selM.value || "1";
      selI.innerHTML = ITEMS.map(function (i) { return '<option value="' + i[0] + '">' + (en() ? i[2] : i[1]) + "</option>"; }).join("");
      var ys = ""; for (var y = 1405; y >= 1389; y--) ys += '<option value="' + y + '">' + FD(y) + "</option>";
      selY.innerHTML = ys;
      selM.innerHTML = (en() ? MEN : MFA).map(function (m, i) { return '<option value="' + (i + 1) + '">' + m + "</option>"; }).join("");
      selI.value = keepI; selY.value = keepY; selM.value = keepM;
    }
    function load(k) {
      if (!cache[k]) cache[k] = fetch("market/series/" + k + ".json").then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (j) {
        var m = {}; (j.data || []).forEach(function (p) { if (!p[1]) return; var x = jd(p[0]), key = x[0] + "-" + x[1]; (m[key] = m[key] || []).push(p[1]); });
        return { m: m, last: (j.data || []).filter(function (p) { return p[1]; }).pop() };
      });
      return cache[k];
    }
    var seq = 0;
    function run() {
      var my = ++seq, it = ITEMS.filter(function (i) { return i[0] === selI.value; })[0], key = selY.value + "-" + selM.value;
      var lbl = (en() ? MEN : MFA)[selM.value - 1] + " " + FD(selY.value);
      out.innerHTML = '<div class="r"><span class="k">' + (en() ? "Loading…" : "در حال بارگذاری…") + "</span></div>";
      load(it[0]).then(function (d) {
        if (my !== seq) return;   // a newer choice replaced this one
        var vals = d.m[key], u = it[3] === "usd" ? (en() ? "USD" : "دلار") : (en() ? "toman" : "تومان"), dec = it[3] === "usd" ? 2 : 0;
        if (!vals || !d.last) { out.innerHTML = '<div class="r"><span class="k">' + (en() ? "No data was recorded for " + lbl + "." : "برای " + lbl + " داده‌ای ثبت نشده است.") + "</span></div>"; return; }
        var then = vals.reduce(function (a, b) { return a + b; }, 0) / vals.length, now = d.last[1], pct = (now / then - 1) * 100, lt = jtxt(d.last[0]);
        var h = '<div class="r"><span class="k">' + (en() ? it[2] + ", " + lbl + " (monthly average)" : it[1] + " در " + lbl + " (میانگین ماه)") + '</span><span class="v">' + nf(then, dec) + " " + u + "</span></div>" +
          '<div class="r"><span class="k">' + (en() ? "Latest close (" + lt[1] + ")" : "آخرین قیمت پایانی (" + lt[0] + ")") + '</span><span class="v">' + nf(now, dec) + " " + u + "</span></div>" +
          '<div class="r"><span class="k">' + (en() ? "Change since then" : "تغییر از آن زمان") + '</span><span class="v big" dir="ltr">' + (pct >= 0 ? "+" : "") + nf(pct, 0) + "%</span></div>";
        var a = +String(amt.value).replace(/[۰-۹]/g, function (c) { return "۰۱۲۳۴۵۶۷۸۹".indexOf(c); }).replace(/[^0-9.]/g, "");
        if (a && it[3] === "toman") h += '<div class="r"><span class="k">' + (en() ? nf(a) + " toman paid then is worth, in this item, today" : nf(a) + " تومانی که آن موقع پرداختید، با همین کالا امروز می‌ارزد") + '</span><span class="v">' + nf(a * now / then) + " " + u + "</span></div>";
        out.innerHTML = h;
      }).catch(function () { if (my === seq) out.innerHTML = '<div class="r"><span class="k">' + (en() ? "The price history could not be loaded." : "تاریخچه‌ی قیمت بارگذاری نشد.") + "</span></div>"; });
    }
    fill(); run();
    [selI, selY, selM].forEach(function (e) { e.addEventListener("change", run); });
    amt.addEventListener("input", run);

    // Tarazu (ترازوی دیتومان): is a toman profit also a profit in dollars, gold, tether or coin? Goods, a home, a car or savings (11 Dec 2026, guided form)
    (function () {
      var out = document.getElementById("rpRes"); if (!out) return;
      function j2g(jy, jm, jd) {
        jy += 1595; var days = -355668 + 365 * jy + Math.floor(jy / 33) * 8 + Math.floor(((jy % 33) + 3) / 4) + jd + (jm < 7 ? (jm - 1) * 31 : (jm - 7) * 30 + 186);
        var gy = 400 * Math.floor(days / 146097); days %= 146097;
        if (days > 36524) { gy += 100 * Math.floor(--days / 36524); days %= 36524; if (days >= 365) days++; }
        gy += 4 * Math.floor(days / 1461); days %= 1461;
        if (days > 365) { gy += Math.floor((days - 1) / 365); days = (days - 1) % 365; }
        var gd = days + 1, sal = [0, 31, (gy % 4 === 0 && gy % 100 !== 0) || gy % 400 === 0 ? 29 : 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31], gm = 0;
        for (gm = 0; gm < 13 && gd > sal[gm]; gm++) gd -= sal[gm];
        return gy + "-" + (gm < 10 ? "0" : "") + gm + "-" + (gd < 10 ? "0" : "") + gd;
      }
      var $ = function (i) { return document.getElementById(i); };
      var nf = function (v, d) { return FD(Number(v).toLocaleString("en-US", { maximumFractionDigits: d || 0 })).replace(/[,.]/g, function (c) { return en() ? c : (c === "," ? "٬" : "٫"); }); };
      // yardsticks: fa noun, en noun, decimals, fa "value" adjective, en adjective, fa explanation unit, en explanation unit
      var B = {
        usd_free: { fa: "دلار", en: "USD", sFa: "دلار", sEn: "dollars", dec: 2, adjFa: "دلاری", adjEn: "dollar", xFa: "چند دلار", xEn: "how many dollars" },
        gold18_gram: { fa: "گرم طلا", en: "g of gold", sFa: "طلای", sEn: "gold", dec: 2, adjFa: "طلایی", adjEn: "gold", xFa: "چند گرم طلای ۱۸ عیار", xEn: "how many grams of 18k gold" },
        usdt: { fa: "تتر", en: "USDT", sFa: "تتر", sEn: "tether", dec: 2, adjFa: "به تتر", adjEn: "tether", xFa: "چند تتر", xEn: "how many tether (USDT)" },
        coin_emami: { fa: "سکه امامی", en: "Emami coins", sFa: "سکه", sEn: "coins", dec: 3, adjFa: "به سکه", adjEn: "coin", xFa: "چند سکه امامی", xEn: "how many Emami coins" }
      };
      var M = {
        goods: { sellT: ["فروش", "Sale"], bd: ["چه روزی خریدید؟", "When did you buy?"], sd: ["چه روزی فروختید؟", "When did you sell?"],
          cost: ["هر عدد برایتان چند تومان تمام شد؟", "What did one item cost you?"], costH: ["اگر حمل و بسته‌بندی داشته‌اید، سهم همین یک عدد را هم حساب کنید.", "If you paid for shipping or packing, add this one item's share."],
          price: ["هر عدد را چند تومان فروختید؟", "What did you sell one item for?"], priceH: ["مبلغ فروش یک عدد را بنویسید، حتی اگر چند عدد فروخته‌اید.", "Write the price of one item, even if you sold several."],
          extra: ["هزینه‌هایی که در قیمت هر عدد حساب نکرده‌اید", "Costs not already in the price of one item"], extraH: ["مثلاً کرایه حمل کل این فروش. اگر حمل و بسته‌بندی را در قیمت هر عدد آورده‌اید، این‌جا چیزی ننویسید تا دوبار حساب نشود.", "For example the shipping bill for the whole sale. If shipping and packing are already in the price of one item, leave this empty so they are not counted twice."],
          unitFa: "هر عدد", unitEn: "each item", qty: false, n: true, margin: true, extraOn: true },
        home: { sellT: ["فروش یا ارزش امروز", "Sale or today's value"], bd: ["چه روزی خریدید؟", "When did you buy?"], sd: ["تاریخ فروش، یا امروز اگر نفروخته‌اید", "Sale date, or today if you still own it"],
          qty: ["متراژ ملک", "Floor area"], qtyU: ["متر مربع", "m²"], qtyH: ["متراژ کل ملک.", "The whole property's floor area."],
          cost: ["قیمت هر متر مربع در روز خرید", "Price per m² on the purchase day"], costH: ["قیمت یک متر را بنویسید، نه قیمت کل ملک. ترازو آن را در متراژ ضرب می‌کند.", "Write the price of one m², not the whole property. Tarazu multiplies it by the floor area."],
          price: ["قیمت هر متر مربع در روز فروش یا امروز", "Price per m² on the sale day or today"], priceH: ["باز هم قیمت یک متر، نه کل ملک.", "Again the price of one m², not the whole property."],
          extra: ["کمیسیون، مالیات و بازسازی (کل)", "Agency fee, tax and renovation (total)"], extraH: ["مبلغ کل برای همه ملک، نه برای هر متر.", "The total for the whole property, not per m²."],
          unitFa: "هر متر", unitEn: "each m²", n: false, margin: false, extraOn: true },
        car: { sellT: ["فروش یا ارزش امروز", "Sale or today's value"], bd: ["چه روزی خریدید؟", "When did you buy?"], sd: ["تاریخ فروش، یا امروز اگر نفروخته‌اید", "Sale date, or today if you still own it"],
          cost: ["خودرو را کل چند تومان خریدید؟", "What did you pay for the car in total?"], costH: ["قیمت کل خودرو.", "The full price of the car."],
          price: ["قیمت فروش یا ارزش امروز خودرو", "Sale price or today's value of the car"], priceH: ["اگر نفروخته‌اید، قیمت امروز بازار همین خودرو را بنویسید.", "If you still own it, write today's market price for the same car."],
          extra: ["بیمه، تعمیر و نقل‌وانتقال (کل)", "Insurance, repairs and transfer (total)"], extraH: ["هزینه‌هایی که جدا از قیمت خرید داده‌اید.", "Costs you paid on top of the purchase price."],
          unitFa: "", unitEn: "", n: false, margin: false, extraOn: true },
        cash: { sellT: ["امروز یا روز برداشت", "Today or withdrawal day"], bd: ["سپرده را چه روزی گذاشتید؟", "When did you deposit it?"], sd: ["تاریخ برداشت، یا امروز", "Withdrawal date, or today"],
          cost: ["مبلغ اولیه سپرده", "Amount you deposited"], costH: ["پولی که اول در حساب گذاشتید.", "The money you first put in."],
          price: ["موجودی امروز با سود", "Balance today, with interest"], priceH: ["همه موجودی همان حساب امروز.", "The whole balance of that account today."],
          unitFa: "", unitEn: "", n: false, margin: false, extraOn: false }
      };
      var mode = "goods", bench = "usd_free", cache = {}, seq = 0, shown = false;
      var ids = ["rpBY", "rpBM", "rpBD", "rpSY", "rpSM", "rpSD", "rpCost", "rpPrice", "rpQty", "rpN", "rpMargin", "rpExtra"], el = {};
      ids.forEach(function (i) { el[i] = $(i); });
      var num = function (s) { return +String(s).replace(/[۰-۹]/g, function (c) { return "۰۱۲۳۴۵۶۷۸۹".indexOf(c); }).replace(/[٠-٩]/g, function (c) { return "٠١٢٣٤٥٦٧٨٩".indexOf(c); }).replace(/٫/g, ".").replace(/[^0-9.]/g, "") || 0; };
      function L(p) { return p ? '<span lang="fa">' + p[0] + '</span><span lang="en">' + p[1] + "</span>" : ""; }
      function T(fa, en_) { return en() ? en_ : fa; }
      function load(k) {
        if (!cache[k]) cache[k] = fetch("market/series/" + k + ".json").then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (j) { return (j.data || []).filter(function (p) { return p[1]; }); });
        return cache[k];
      }
      function at(d, iso) {
        var lo = 0, hi = d.length - 1, f = -1;
        while (lo <= hi) { var m = (lo + hi) >> 1; if (d[m][0] <= iso) { f = m; lo = m + 1; } else hi = m - 1; }
        if (f < 0) return null; var gap = (Date.parse(iso) - Date.parse(d[f][0])) / 864e5;
        return gap > 10 ? null : d[f];
      }
      function fillDates(y, m, d, v) {
        var keep = v || [+y.value, +m.value, +d.value], ys = "";
        for (var k = 1405; k >= 1392; k--) ys += '<option value="' + k + '">' + FD(k) + "</option>";
        y.innerHTML = ys; m.innerHTML = (en() ? MEN : MFA).map(function (n, i) { return '<option value="' + (i + 1) + '">' + n + "</option>"; }).join("");
        var ds = ""; for (var k2 = 1; k2 <= 31; k2++) ds += '<option value="' + k2 + '">' + FD(k2) + "</option>";
        d.innerHTML = ds; y.value = keep[0]; m.value = keep[1]; d.value = keep[2];
      }
      function isoOf(y, m, d) { return j2g(+y, +m, Math.min(+d, +m <= 6 ? 31 : 30)); }
      function sg(v, d) { return (v > 0 ? "+" : v < 0 ? "−" : "") + nf(Math.abs(v), d); }
      function nq(v, d) { return nf(v, Math.abs(v) >= 1000 ? 0 : d); }
      function rnd(v) { var s = v >= 1e9 ? 1e6 : v >= 1e7 ? 1e5 : 1e3; return Math.round(v / s) * s; }
      function rowD(k, v) { return '<div class="r"><span class="k">' + k + '</span><span class="v">' + v + "</span></div>"; }
      function intro() {
        $("tzIntro").innerHTML = L({ goods: ["جنسی را گران‌تر از قیمت خرید فروختید. پول فروش‌تان به دلار یا طلا هم بیشتر شده؟ تاریخ و مبلغ خرید و فروش را وارد کنید تا ببینید.", "You sold something for more than you paid. Is the money worth more in dollars or gold too? Enter the dates and amounts of the purchase and the sale to see."],
          home: ["خانه‌تان به تومان گران‌تر شده. به دلار یا طلا هم ارزشش بیشتر شده؟ تاریخ خرید، متراژ و قیمت هر متر را وارد کنید تا ببینید.", "Your home is worth more in toman. Is it worth more in dollars or gold too? Enter the purchase date, the floor area and the price per m² to see."],
          car: ["خودرویتان به تومان گران‌تر شده. به دلار یا طلا هم ارزشش بیشتر شده؟ تاریخ و قیمت خرید و ارزش امروزش را وارد کنید تا ببینید.", "Your car is worth more in toman. Is it worth more in dollars or gold too? Enter the purchase date and price and today's value to see."],
          cash: ["سپرده‌تان سود گرفته. ارزشش به دلار یا طلا هم بیشتر شده؟ تاریخ و مبلغ سپرده و موجودی امروز را وارد کنید تا ببینید.", "Your savings earned interest. Are they worth more in dollars or gold too? Enter the deposit date and amount and today's balance to see."] }[mode]);
      }
      function setMode(m) {
        mode = m; var c = M[m];
        intro();
        $("tzSellT").innerHTML = L(c.sellT); $("tzBuyDateQ").innerHTML = L(c.bd); $("tzSellDateQ").innerHTML = L(c.sd);
        $("tzCostQ").innerHTML = L(c.cost); $("tzCostH").innerHTML = L(c.costH); $("tzPriceQ").innerHTML = L(c.price); $("tzPriceH").innerHTML = L(c.priceH);
        $("tzQtyF").hidden = !c.qty; if (c.qty) { $("tzQtyQ").innerHTML = L(c.qty); $("tzQtyU").innerHTML = L(c.qtyU); $("tzQtyH").innerHTML = L(c.qtyH); }
        $("tzNF").hidden = !c.n; $("tzMarginF").hidden = !c.margin; $("tzExtraF").hidden = !c.extraOn;
        if (c.extraOn) { $("tzExtraQ").innerHTML = L(c.extra) + ' <small>' + L(["(اختیاری)", "(optional)"]) + "</small>"; $("tzExtraH").innerHTML = L(c.extraH); }
        $("tzMore").hidden = !(c.n || c.margin || c.extraOn);
        [].forEach.call(document.querySelectorAll("#rpMode button"), function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-m") === m ? "true" : "false"); });
        clearErr(); stale();
      }
      function benchX() {
        var b = B[bench];
        $("tzBenchX").innerHTML = L(["ترازو حساب می‌کند پول خرید در روز خرید و پول فروش در روز فروش، هرکدام " + b.xFa + " می‌ارزید.", "Tarazu works out " + b.xEn + " the purchase money was worth on the purchase day, and the sale money on the sale day."]);
      }
      function clearErr() { [].forEach.call(document.querySelectorAll(".tz .tz-miss"), function (f) { f.classList.remove("tz-miss"); }); [].forEach.call(document.querySelectorAll(".tz .tz-err"), function (e) { e.remove(); }); }
      function err(fid, msg, focusId) {
        var f = $(fid); f.classList.add("tz-miss"); var s = document.createElement("span"); s.className = "tz-err"; s.innerHTML = msg; f.appendChild(s);
        var fe = $(focusId); if (fe) { fe.scrollIntoView({ block: "center", behavior: "smooth" }); try { fe.focus({ preventScroll: true }); } catch (e) { fe.focus(); } }
      }
      // pure calculation; d = rate series; returns numbers or an error key
      function calc(inp, d) {
        var last = d[d.length - 1][0], si = inp.si > last ? last : inp.si, rb = at(d, inp.bi), rs = at(d, si);
        if (!rb) return { e: "nob" }; if (!rs) return { e: "nos" };
        var c = M[inp.mode], q = c.qty ? inp.qty : (c.n ? (inp.n || 1) : 1);
        var cT = inp.cost * q + (c.extraOn ? inp.extra : 0), sT = inp.price * q, r = rs[1] / rb[1];
        var cX = cT / rb[1], sX = sT / rs[1];
        return { rb: rb, rs: rs, q: q, cT: cT, sT: sT, r: r, cX: cX, sX: sX, pX: sX - cX, pct: (sX / cX - 1) * 100, pctT: (sT / cT - 1) * 100, be: (cT / q) * r, mode: inp.mode, mg: c.margin ? inp.mg : 0, bench: inp.bench };
      }
      function render(o, example) {
        var b = B[o.bench], c = M[o.mode], P = en() ? "%" : "٪", Tm = T(" تومان", " toman"), u = T(b.fa, b.en), h = "";
        var up = o.pctT >= 0, rup = o.pct >= 0, a1 = nf(Math.abs(o.pctT), 1), a2 = nf(Math.abs(o.pct), 1);
        var s1 = o.mode === "goods" ? T("به تومان " + a1 + P + (up ? " سود" : " زیان") + " کردید.", (up ? "In toman you made a " : "In toman you lost ") + a1 + P + (up ? " profit." : "."))
          : o.mode === "cash" ? T("به تومان، موجودی شما " + a1 + P + (up ? " بیشتر" : " کمتر") + " از مبلغ اولیه است.", "In toman your balance is " + a1 + P + (up ? " more" : " less") + " than you put in.")
          : T("به تومان، ارزش آن " + a1 + P + (up ? " بیشتر" : " کمتر") + " از قیمت خرید است.", "In toman it is worth " + a1 + P + (up ? " more" : " less") + " than you paid.");
        var who = o.mode === "goods" ? T("با پول فروش", "With the sale money") : o.mode === "cash" ? T("با موجودی امروز", "With today's balance") : T("با قیمت فروش یا ارزش امروز آن", "With its sale price or today's value");
        var s2 = T(who + "، " + a2 + P + " " + b.sFa + (rup ? " بیشتری" : " کمتری") + " نسبت به روز خرید می‌توانستید بخرید.", who.replace(/^With/, "with") .replace(/^w/, "W") + " you could buy " + a2 + P + (rup ? " more " : " less ") + b.sEn + " than on the purchase day.");
        var badge = rup ? (o.pct < o.pctT / 2 ? "warn" : "ok") : "bad";
        var bt = rup ? T("سود " + b.adjFa + " " + nf(o.pct, 1) + P, "Real " + b.adjEn + " profit " + nf(o.pct, 1) + P) : T("زیان " + b.adjFa + " " + a2 + P, b.adjEn.charAt(0).toUpperCase() + b.adjEn.slice(1) + " loss " + a2 + P);
        if (example) h += '<span class="tz-tag">' + T("مثال آموزشی", "Teaching example") + "</span>";
        h += '<span class="tz-badge ' + badge + '">' + bt + "</span>";
        h += '<p class="tz-sum">' + s1 + " " + s2 + "</p>";
        var keep = T("برای حفظ ارزش " + b.adjFa + "، ", "To keep its " + b.adjEn + " value, "), be = nf(rnd(o.be)) + Tm, act;
        if (o.mode === "goods") act = keep + T("باید هر عدد را حدود " + be + " می‌فروختید.", "you needed to sell each item for about " + be + ".");
        else if (o.mode === "home") act = keep + T("هر متر باید حدود " + be + " بیرزد.", "each m² would need to be worth about " + be + ".");
        else if (o.mode === "car") act = keep + T("خودرو باید حدود " + be + " بیرزد.", "the car would need to be worth about " + be + ".");
        else { var yrs = (Date.parse(o.rs[0]) - Date.parse(o.rb[0])) / 3156e7, need = yrs > 0.05 ? (Math.pow(o.r, 1 / yrs) - 1) * 100 : 0;
          act = keep + T("موجودی باید حدود " + be + " باشد" + (need ? "؛ یعنی سود سالانه حدود " + nf(need, 0) + P + "." : "."), "the balance would need to be about " + be + (need ? ", a yearly interest of about " + nf(need, 0) + P + "." : ".")); }
        var extra = "";
        if (o.mg) extra = "<small>" + T("برای " + nf(o.mg) + P + " سود " + b.adjFa + "، هر عدد را حدود " + nf(rnd(o.be * (1 + o.mg / 100))) + Tm + " بفروشید.", "For a " + nf(o.mg) + P + " real " + b.adjEn + " margin, sell each item for about " + nf(rnd(o.be * (1 + o.mg / 100))) + Tm + ".") + "</small>";
        h += '<p class="tz-act">' + act + extra + "</p>";
        var tb = jtxt(o.rb[0]), ts = jtxt(o.rs[0]);
        h += '<details class="tz-det"><summary>' + T("جزئیات محاسبه", "How it was worked out") + "</summary>";
        h += rowD(T("نرخ " + b.fa + "، روز خرید (" + tb[0] + ")", b.en + " rate, purchase day (" + tb[1] + ")"), nf(o.rb[1]) + Tm);
        h += rowD(T("نرخ " + b.fa + "، روز فروش یا امروز (" + ts[0] + ")", b.en + " rate, sale day or today (" + ts[1] + ")"), nf(o.rs[1]) + Tm + ' <bdi dir="ltr">(' + sg((o.r - 1) * 100, 1) + P + ")</bdi>");
        if (o.q > 1) h += rowD(T("تعداد یا متراژ", "Quantity or area"), nf(o.q, 2));
        h += rowD(T("کل پرداختی", "Total paid"), nf(o.cT) + Tm);
        h += rowD(T("کل دریافتی یا ارزش امروز", "Total received or value today"), nf(o.sT) + Tm);
        h += rowD(T("سود تومانی", "Profit in toman"), '<bdi dir="ltr">' + sg(o.sT - o.cT) + "</bdi>" + Tm);
        h += rowD(T("پرداختی به " + b.fa, "Paid, in " + b.en), nq(o.cX, b.dec) + " " + u);
        h += rowD(T("دریافتی به " + b.fa, "Received, in " + b.en), nq(o.sX, b.dec) + " " + u);
        h += rowD(T("سود یا زیان " + b.adjFa, "Real " + b.adjEn + " profit or loss"), '<bdi dir="ltr">' + sg(o.pX, Math.abs(o.pX) >= 1000 ? 0 : b.dec) + "</bdi> " + u);
        h += rowD(T("همان سود یا زیان به تومانِ امروز", "The same at today's toman"), '<bdi dir="ltr">' + sg(o.pX * o.rs[1]) + "</bdi>" + Tm);
        h += '<p class="tz-fx">' + T("فرمول: سود واقعی = (کل دریافتی ÷ نرخ روز فروش) − (کل پرداختی ÷ نرخ روز خرید). قیمت حفظ ارزش = بهای هر واحد × (نرخ روز فروش ÷ نرخ روز خرید). اگر روزی نرخ نداشته، آخرین نرخ پیش از آن به کار رفته و تاریخش بالا آمده است.",
          "Formula: real profit = (total received ÷ sale-day rate) − (total paid ÷ purchase-day rate). Value-keeping price = cost per unit × (sale-day rate ÷ purchase-day rate). On a day without a rate, the last earlier rate is used and its date is shown above.") + "</p></details>";
        return h;
      }
      function read() {
        return { mode: mode, bench: bench, bi: isoOf(el.rpBY.value, el.rpBM.value, el.rpBD.value), si: isoOf(el.rpSY.value, el.rpSM.value, el.rpSD.value),
          cost: num(el.rpCost.value), price: num(el.rpPrice.value), qty: num(el.rpQty.value), n: num(el.rpN.value), mg: num(el.rpMargin.value), extra: num(el.rpExtra.value) };
      }
      function go() {
        clearErr(); var inp = read(), c = M[mode], my = ++seq;
        if (c.qty && !inp.qty) return err("tzQtyF", T("متراژ را بنویسید.", "Enter the floor area."), "rpQty");
        if (!inp.cost) return err("tzCostF", T("این مبلغ را بنویسید.", "Enter this amount."), "rpCost");
        if (inp.si < inp.bi) return err("tzSellDate", T("تاریخ فروش پیش از تاریخ خرید است. یکی از دو تاریخ را درست کنید.", "The sale date is before the purchase date. Correct one of the two dates."), "rpSD");
        if (!inp.price) return err("tzPriceF", T("این مبلغ را بنویسید.", "Enter this amount."), "rpPrice");
        out.innerHTML = '<p class="tz-stale">' + T("در حال محاسبه…", "Working it out…") + "</p>";
        load(bench).then(function (d) {
          if (my !== seq) return;
          var o = calc(inp, d);
          if (o.e) {
            out.innerHTML = "";
            var nm = T(B[bench].fa, B[bench].en);
            return o.e === "nob" ? err("tzBuyDate", T("برای روز خرید نرخ " + nm + " ثبت نشده است (تاریخچه ما از این معیار از " + jtxt(d[0][0])[0] + " شروع می‌شود). تاریخ دیگر یا معیار دیگری را امتحان کنید.", "No " + nm + " rate is recorded for the purchase day (our history for it starts on " + jtxt(d[0][0])[1] + "). Try another date or yardstick."), "rpBD")
              : err("tzSellDate", T("برای روز فروش نرخ " + nm + " ثبت نشده است. تاریخ دیگری را امتحان کنید.", "No " + nm + " rate is recorded for the sale day. Try another date."), "rpSD");
          }
          out.innerHTML = render(o, false); shown = true;
          out.scrollIntoView({ block: "start", behavior: "smooth" }); try { out.focus({ preventScroll: true }); } catch (e) {}
        }).catch(function () { if (my === seq) out.innerHTML = '<p class="tz-stale">' + T("تاریخچه نرخ بارگذاری نشد. دوباره امتحان کنید.", "The rate history could not be loaded. Please try again.") + "</p>"; });
      }
      function stale() { if (shown) { shown = false; seq++; out.innerHTML = '<p class="tz-stale">' + T("عددها عوض شد. برای جواب تازه، دوباره «محاسبه سود و زیان» را بزنید.", "The figures changed. Tap “Work out the profit or loss” again for a new answer.") + "</p>"; } }
      var EX = { mode: "goods", bench: "usd_free", bi: j2g(1405, 7, 1), si: j2g(1405, 9, 19), cost: 2000000, price: 2300000, qty: 0, n: 1, mg: 0, extra: 0 };
      function showEx() {
        var box = $("tzEx");
        box.innerHTML = '<span class="tz-tag">' + T("مثال آموزشی", "Teaching example") + "</span><p>" + T("یک مغازه‌دار جنسی را ۱ مهر ۱۴۰۵ خریده و هر عدد برایش ۲٬۰۰۰٬۰۰۰ تومان تمام شده؛ ۱۹ آذر ۱۴۰۵ هر عدد را ۲٬۳۰۰٬۰۰۰ تومان فروخته است. معیار: دلار آزاد.", "A shopkeeper bought an item on 1 Mehr 1405 at 2,000,000 toman each and sold it on 19 Azar 1405 at 2,300,000 toman each. Yardstick: the free-market dollar.") + "</p>" + '<div class="tz-out" id="tzExOut"><p class="tz-stale">…</p></div>';
        Promise.all([load("usd_free"), load("gold18_gram")]).then(function (r) {
          var o = calc(EX, r[0]), g = calc(Object.assign({}, EX, { bench: "gold18_gram" }), r[1]), P = en() ? "%" : "٪";
          var x = document.getElementById("tzExOut"); if (!x || o.e) return;
          x.innerHTML = render(o, false).replace('<p class="tz-act">', '<p class="tz-sum" style="font-size:.95rem;margin-top:8px">' + T("با همین عددها به طلای ۱۸ عیار " + nf(g.pct, 1) + P + " سود بوده است.", "With the same figures, measured in 18k gold it was a " + nf(g.pct, 1) + P + " profit.") + '</p><p class="tz-act">');
        }).catch(function () {});
      }
      $("tzExBtn").addEventListener("click", function () { var box = $("tzEx"), open = box.hidden; box.hidden = !open; this.setAttribute("aria-expanded", open ? "true" : "false"); if (open) showEx(); });
      // default dates: purchase three months ago, sale today
      var now = new Date(), t = g2j.apply(null, now.toISOString().slice(0, 10).split("-").map(Number)), p3 = new Date(now.getTime() - 91 * 864e5), t3 = g2j.apply(null, p3.toISOString().slice(0, 10).split("-").map(Number));
      fillDates(el.rpBY, el.rpBM, el.rpBD, t3); fillDates(el.rpSY, el.rpSM, el.rpSD, t);
      setMode("goods"); benchX();
      $("rpMode").addEventListener("click", function (e) { var bt = e.target.closest("button"); if (bt) setMode(bt.getAttribute("data-m")); });
      $("rpBench").addEventListener("click", function (e) {
        var bt = e.target.closest("button"); if (!bt) return; bench = bt.getAttribute("data-k");
        [].forEach.call(this.querySelectorAll("button"), function (x) { x.setAttribute("aria-pressed", x === bt ? "true" : "false"); }); benchX(); stale();
      });
      $("tzGo").addEventListener("click", go);
      ids.forEach(function (i) { el[i].addEventListener(el[i].tagName === "SELECT" ? "change" : "input", function () { var f = el[i].closest(".tz-f"); if (f && f.classList.contains("tz-miss")) clearErr(); stale(); }); });
      ["rpCost", "rpPrice", "rpQty", "rpN", "rpMargin", "rpExtra"].forEach(function (i) { el[i].addEventListener("keydown", function (e) { if (e.key === "Enter") go(); }); });
      new MutationObserver(function () { fillDates(el.rpBY, el.rpBM, el.rpBD); fillDates(el.rpSY, el.rpSM, el.rpSD); setMode(mode); benchX(); if (!$("tzEx").hidden) showEx(); }).observe(document.documentElement, { attributes: true, attributeFilter: ["data-lang"] });
    })();
  })();
  </script>
"""


def _blk(name, html):
    return f"<!--nav2:{name}-->{html}<!--/nav2:{name}-->"


def prices_apply(s, en_page=False):
    if "<!--nav2:tiles-->" in s:
        return s
    m = re.search(r'<article class="chart-card wide" id="compare">.*?</article>', s, re.S)
    live = re.search(r'<section class="block" id="live".*?</section>', s, re.S)
    hero = s.find('<section class="page-hero">')
    if not m or not live or hero < 0 or "</style>" not in s:
        return s
    compare = m.group(0)
    s = s.replace(compare, "<!--nav2:compare-at-->", 1)
    s = s.replace(live.group(0), "<!--nav2:live-at-->", 1)
    hero_end = s.index("</section>", hero) + len("</section>")
    tiles_html = TILES_HTML.replace('href="automotive.html"', 'href="automotive.en.html"').replace('href="housing.html"', 'href="housing.en.html"') if en_page else TILES_HTML
    moved = (tiles_html + '\n    <section class="block" style="padding-top:8px">\n      <div class="wrap ph-grid">\n        ' + _blk("compare", compare)
             + '\n      </div>\n    </section>\n' + WHEN_HTML + TARAZU_HTML + "\n    " + _blk("live", live.group(0)) + "\n" + FOOD_HTML)
    s = s[:hero_end] + _blk("tiles", moved) + s[hero_end:]
    s = s.replace('<div id="gallery"><p class="empty">Loading…</p></div>', '<div id="gallery"><p class="empty">Loading…</p></div>' + _blk("more",
        '\n        <button type="button" class="pr-more" id="galAll"><span lang="fa">نمایش همه‌ی گزارش‌ها</span><span lang="en">Show all reports</span></button>'), 1)
    s = s.replace("  </main>", _blk("notice", NOTICE) + "  </main>", 1)
    s = s.replace("</style>", "/*nav2:css*/" + PRICES_CSS + "/*/nav2:css*/</style>", 1)
    s = s.replace('  <script src="lang.js', _blk("js", PRICES_JS) + '  <script src="lang.js', 1)
    return s


def prices_restore(s):
    if "<!--nav2:tiles-->" not in s:
        return s
    grab = lambda name: re.search(r"<!--nav2:%s-->(.*?)<!--/nav2:%s-->" % (name, name), s, re.S).group(1)
    compare, live = grab("compare"), grab("live")
    for name in ("tiles", "more", "notice", "js"):
        s = re.sub(r"<!--nav2:%s-->.*?<!--/nav2:%s-->" % (name, name), "", s, count=1, flags=re.S)
    s = re.sub(r"/\*nav2:css\*/.*?/\*/nav2:css\*/", "", s, count=1, flags=re.S)
    return s.replace("<!--nav2:compare-at-->", compare, 1).replace("<!--nav2:live-at-->", live, 1)


CSS = r"""
/* nav-v2:start */
/* Navigation v2 (11 Dec 2026), Persian and English pages only: written by scripts/nav_v2.py */
body[data-nav="2"] .hd2-sr { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); white-space: nowrap; }
header.hd2 { position: relative !important; top: auto !important; background: #090909 !important; border: 0 !important; z-index: 60; }
header.hd2::before { display: none !important; }
header.hd2 .hd2-top { display: flex; background: #1f2427; height: 40px; }
header.hd2 .hd2-tl { flex: 1; display: flex; align-items: center; justify-content: center; gap: 8px; color: #fff !important; font-weight: 800; font-size: 15px; position: relative; text-decoration: none; }
header.hd2 .hd2-tl + .hd2-tl { border-inline-start: 1px solid #3d4448; }
header.hd2 .hd2-tl .hd2-i { width: 17px; height: 17px; flex: none; }
header.hd2 .hd2-tl .hd2-i { color: #FFD000; }
header.hd2 .hd2-tl.hd2-bourse .hd2-i { color: #57D9C7; }
header.hd2 .hd2-tl.hd2-bourse { color: #FFD000 !important; }
header.hd2 .hd2-tl.active::after { content: ""; position: absolute; bottom: 0; inset-inline: 18%; height: 3px; background: #FFD000; }
header.hd2 .hd2-tl:hover, header.hd2 .hd2-tl:focus-visible { color: #FFD000 !important; }
header.hd2 .hd2-bar { display: grid !important; grid-template-columns: minmax(0, 1fr) auto minmax(0, 1fr); align-items: center; height: 62px !important; gap: 8px; width: min(1180px, 100% - 32px); margin-inline: auto; }
header.hd2 .hd2-bar .brand { justify-self: center; }
header.hd2 .hd2-bar .nav-right { justify-self: end; display: flex; align-items: center; gap: 8px; }
header.hd2 .hd2-acc { justify-self: start; display: flex; align-items: center; }
/* search at the far end, the language globe just inside it (final design, 11 Dec 2026) */
header.hd2 .nav-right .lang-wrap { order: 1; } header.hd2 .nav-right .search-btn { order: 2; }
header.hd2 .hd2-tabs { display: flex; background: #FBF6EF; height: 46px; border-bottom: 1px solid #E2D5C5; }
header.hd2 .hd2-tabs a { flex: 1; display: flex; align-items: center; justify-content: center; font-weight: 800; font-size: 1rem; color: #5C5248 !important; position: relative; text-decoration: none; }
header.hd2 .hd2-tabs a.active { color: #090909 !important; }
header.hd2 .hd2-tabs a.active::after { content: ""; position: absolute; bottom: 0; inset-inline: 0; height: 4px; background: #FFD000; }
header.hd2 .hd2-tabs a:focus-visible, header.hd2 .hd2-tl:focus-visible { outline: 2px solid #FFD000; outline-offset: -4px; }
/* the menu opens on the side of its own button: right in Persian, left in English (25 Dec 2026).
   menu.js measures the button: --mp-top is the lower edge of the black bar, --mp-x the button's distance from the start edge.
   Phones: a side drawer below the bar, so the button that closes it stays visible. */
header.hd2 .menu-panel.mp { position: fixed !important; top: var(--mp-top, 96px) !important; bottom: 0 !important; inset-inline-start: 0 !important; inset-inline-end: auto !important;
  width: min(400px, 88vw) !important; height: auto !important; max-height: none !important; box-sizing: border-box !important; overflow-y: auto; overscroll-behavior: contain; z-index: 120 !important;
  background: #0e1012 !important; box-shadow: 0 0 40px rgba(0,0,0,.45); padding: 18px 0 60px !important; opacity: 1 !important;
  transform: translateX(100%) !important; transition: transform .22s ease !important; }
html[dir="ltr"] header.hd2 .menu-panel.mp, html[data-lang="en"] header.hd2 .menu-panel.mp { transform: translateX(-100%) !important; }
header.hd2 .menu-panel.mp.show, html[dir="ltr"] header.hd2 .menu-panel.mp.show, html[data-lang="en"] header.hd2 .menu-panel.mp.show { transform: none !important; }
/* computers and tablets: right under the button */
@media (min-width: 768px) {
  header.hd2 .menu-panel.mp { bottom: auto !important; inset-inline-start: var(--mp-x, max(16px, calc((100% - 1180px) / 2))) !important;
    width: 400px !important; max-height: calc(100vh - var(--mp-top, 96px) - 16px) !important; max-height: calc(100dvh - var(--mp-top, 96px) - 16px) !important; padding-bottom: 24px !important; }
  header.hd2 .menu-panel.mp:not(.show), html[dir="ltr"] header.hd2 .menu-panel.mp:not(.show), html[data-lang="en"] header.hd2 .menu-panel.mp:not(.show) {
    opacity: 0 !important; transform: translateY(-8px) !important; }
}
/* section titles in the menu, every language: bold saffron with a full saffron line under each, so sections stand apart (25 Dec 2026) */
header .menu-panel.mp .mp-h, header .menu-panel.mp .mp-col + .mp-col .mp-h { color: #FFD000 !important; font-size: 1.06rem !important; font-weight: 800 !important; line-height: 1.5 !important; letter-spacing: 0 !important;
  margin: 30px 0 6px !important; padding: 0 0 7px !important; border-bottom: 2px solid #FFD000 !important; }
header .menu-panel.mp .mp-h * { color: inherit !important; font-weight: inherit !important; }
header .menu-panel.mp .mp-col:first-child .mp-h { margin-top: 4px !important; }
html[data-lang="en"] header .menu-panel.mp .mp-h, html[dir="ltr"] header .menu-panel.mp .mp-h { font-size: 0.98rem !important; letter-spacing: 0.04em !important; }
@media (min-width: 1000px) { header:not(.hd2) .menu-panel.mp .mp-col .mp-h, header:not(.hd2) .menu-panel.mp .mp-col + .mp-col .mp-h { margin-top: 0 !important; } }
header.hd2 .mp .mp-cols { display: block !important; }
header.hd2 .mp .menu-grid { grid-template-columns: minmax(0, 1fr) !important; gap: 0 !important; }
body[data-nav="2"].menu-open::after { content: ""; position: fixed; inset: 0; background: rgba(0,0,0,.5); z-index: 110; }
body[data-nav="2"].menu-open { overflow: hidden; }
body[data-nav="2"].menu-open header.hd2 { z-index: 115; }
/* the price strip under the tabs moves by itself (ticker.js adds .tk-run); a finger or the pointer holds it */
body[data-nav="2"] .tk.tk-run .tk-track { overflow: hidden !important; }
body[data-nav="2"] .tk.tk-run .tk-belt { display: flex; width: max-content; animation: tk-run var(--tk-dur, 60s) linear infinite; }
body[data-nav="2"] .tk.tk-run:hover .tk-belt, body[data-nav="2"] .tk.tk-run:focus-within .tk-belt { animation-play-state: paused; }
body[data-nav="2"] .tk.tk-run .tk-belt > div { display: flex; flex: none; }
@keyframes tk-run { from { transform: translateX(0); } to { transform: translateX(50%); } }
html[data-lang="en"] body[data-nav="2"] .tk.tk-run .tk-belt, html[dir="ltr"] body[data-nav="2"] .tk.tk-run .tk-belt { animation-name: tk-run-ltr; }
@keyframes tk-run-ltr { from { transform: translateX(0); } to { transform: translateX(-50%); } }
@media (prefers-reduced-motion: reduce) { body[data-nav="2"] .tk.tk-run .tk-belt { animation: none; } body[data-nav="2"] .tk.tk-run .tk-track { overflow-x: auto !important; } }
/* home: the lead news first, the brand banner and quick links after the latest stories (their place in the markup) */
body[data-nav="2"][data-fp="o"] .fp > .fp-banner, body[data-nav="2"][data-fp="o"] .fp > .fp-quick { order: 3 !important; }
body[data-nav="2"][data-fp="o"] .fp > .fp-banner { margin-top: 26px; }
/* phones: the centred wordmark and the controls share the bar without overlapping */
@media (max-width: 520px) {
  header.hd2 .hd2-bar { grid-template-columns: minmax(0, 1fr) auto minmax(0, 1fr); gap: 4px; padding-inline: 8px !important; margin-inline: 0 !important; width: 100% !important; max-width: none !important; }
  body[data-nav="2"] header.hd2 .hd2-bar .brand img.brand-wm { width: 150px !important; max-width: 150px !important; height: auto !important; }
  header.hd2 .hd2-bar .nav-right { gap: 3px; }
  header.hd2 .hd2-bar .nav-right > *, header.hd2 .hd2-bar .nav-right .lang-btn { width: 34px !important; min-width: 34px !important; height: 34px !important; padding: 0 !important; border-radius: 50% !important; }
  header.hd2 .hd2-bar .menu-word, header.hd2 .hd2-bar .sb-word { display: none !important; }
  body[data-nav="2"]:not(#_) header.hd2 .hd2-acc .menu-btn { width: 40px !important; min-width: 40px !important; height: 40px !important; padding: 0 !important; border-color: transparent !important; background: none !important; justify-content: center; }
}
@media (max-width: 400px) {
  body[data-nav="2"] header.hd2 .hd2-bar .brand img.brand-wm { width: 132px !important; max-width: 132px !important; }
}
@media (max-width: 360px) {
  body[data-nav="2"] header.hd2 .hd2-bar .brand img.brand-wm { width: 96px !important; max-width: 96px !important; }
  header.hd2 .hd2-bar .nav-right > *, header.hd2 .hd2-bar .nav-right .lang-btn { width: 30px !important; min-width: 30px !important; height: 30px !important; }
  header.hd2 .hd2-bar { padding-inline: 4px !important; margin-inline: 0 !important; width: 100% !important; max-width: none !important; gap: 2px; }
  header.hd2 .hd2-bar .nav-right { gap: 4px; }
}
@media (min-width: 900px) { header.hd2 .search-btn { width: auto !important; padding: 0 16px !important; } header.hd2 .search-btn .sb-word { display: inline !important; } }
/* search: kind of each result, the row chosen with the arrow keys */
body[data-nav="2"] .sx .sx-kind { display: inline-block; margin-inline-end: 6px; padding: 0 6px; border-radius: 4px; background: #FFD000; color: #090909; font-size: 0.7rem; font-weight: 800; line-height: 1.6; }
body[data-nav="2"] .sx .sx-list a.is-act { outline: 2px solid #FFD000; outline-offset: -2px; background: rgba(255, 208, 0, 0.08); }
/* the black bar: one row, logo and every control centred, the same space above and below (11 Dec 2026) */
body[data-nav="2"]:not(#_) header.hd2 .hd2-bar { grid-template-areas: none !important; grid-template-rows: 100% !important; padding-top: 0 !important; padding-bottom: 0 !important; align-items: center !important; }
body[data-nav="2"]:not(#_) header.hd2 .hd2-bar > * { grid-row: 1 !important; margin-top: 0 !important; margin-bottom: 0 !important; align-self: center !important; }
body[data-nav="2"]:not(#_) header.hd2 .hd2-bar > .hd2-acc { grid-column: 1 !important; }
body[data-nav="2"]:not(#_) header.hd2 .hd2-bar > .brand { grid-column: 2 !important; display: flex !important; align-items: center !important; justify-content: center; height: auto !important; min-height: 0 !important; padding: 0 !important; line-height: 0 !important; }
body[data-nav="2"]:not(#_) header.hd2 .hd2-bar > .nav-right { grid-column: 3 !important; }
body[data-nav="2"]:not(#_) header.hd2 .hd2-bar .brand img { margin: 0 !important; }
body[data-nav="2"]:not(#_) header.hd2 .hd2-bar .nav-right, body[data-nav="2"]:not(#_) header.hd2 .hd2-bar .hd2-acc { display: flex !important; align-items: center !important; }
body[data-nav="2"]:not(#_) header.hd2 .hd2-bar .lang-wrap { display: flex !important; align-items: center !important; height: auto !important; margin: 0 !important; }
body[data-nav="2"]:not(#_) header.hd2 .hd2-bar .lang-btn { margin: 0 !important; }
/* footer: five columns and one quiet closing line (no editions box) */
body[data-nav="2"] .fo2 .fo-cols { grid-template-columns: repeat(5, minmax(0, 1fr)); }
body[data-nav="2"] .fo2 .fo-base2 { border-top: 1px solid rgba(255,255,255,0.14); padding: 16px 0 6px; display: flex; flex-wrap: wrap; justify-content: space-between; align-items: baseline; gap: 8px 24px; font-size: 0.82rem; color: #8b837a; }
body[data-nav="2"] .fo2 .fo-base2 p { margin: 0; line-height: 1.9; }
body[data-nav="2"] .fo2 .fo-org { border-top: 1px solid rgba(255,255,255,0.14); padding: 14px 0 12px; display: flex; flex-direction: column; gap: 6px; font-size: 0.86rem; }
body[data-nav="2"] .fo2 .fo-org p { margin: 0; display: flex; flex-wrap: wrap; align-items: baseline; gap: 4px 18px; line-height: 1.9; }
body[data-nav="2"] .fo2 .fo-org .fo-org-h { color: #8b837a; min-width: 5.5em; }
body[data-nav="2"] .fo2 .fo-org a { color: #c9c3bb !important; text-decoration: none; }
body[data-nav="2"] .fo2 .fo-org a:hover, body[data-nav="2"] .fo2 .fo-org a:focus-visible { color: #FFD000 !important; }
body[data-nav="2"] .fo2 .fo-eds a { color: #c9c3bb !important; text-decoration: none; white-space: nowrap; }
body[data-nav="2"] .fo2 .fo-eds a:hover, body[data-nav="2"] .fo2 .fo-eds a:focus-visible { color: #FFD000 !important; }
body[data-nav="2"] .fo2 .fo-eds-h { margin-inline-end: 4px; }
@media (max-width: 900px) { body[data-nav="2"] .fo2 .fo-cols { grid-template-columns: repeat(2, minmax(0, 1fr)); } body[data-nav="2"] .fo2 .fo-base2 { flex-direction: column; align-items: flex-start; } }
/* nav-v2:end */
"""


def write_css():
    p = ROOT / "theme.css"
    s = p.read_text(encoding="utf-8")
    s = re.sub(re.escape(CSS_START) + r".*?" + re.escape(CSS_END) + r"\n?", "", s, flags=re.S).rstrip() + "\n"
    p.write_text(s + CSS.strip("\n").replace("/* nav-v2:start */\n", CSS_START + "\n", 1) + "\n", encoding="utf-8")


def run(files=None):
    names = {p.name for p in ROOT.glob("*.html")} | {"bourse.html", "bourse.en.html"}   # built by build_front.py later in the same run
    files = files or [p for p in sorted(ROOT.glob("*.html")) if not OTHER.search(p.name) and p.name not in SKIP]
    n = 0
    for p in files:
        p = pathlib.Path(p)
        if OTHER.search(p.name) or p.name in SKIP or not p.exists():
            continue
        s = p.read_text(encoding="utf-8")
        out = apply(s, p.name, names)
        if out != s:
            p.write_text(out, encoding="utf-8")
            n += 1
    write_css()
    return n


if __name__ == "__main__":
    print(f"navigation v2 on {run()} Persian and English pages")
