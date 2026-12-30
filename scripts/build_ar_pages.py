#!/usr/bin/env python3
"""Arabic editions of the pages listed in AR_PAGES: X.html (Persian) -> X.ar.html.

The Persian page is the source, because its layout is already right-to-left. Every Persian text
node and translatable attribute is replaced from the translation files in data/i18n/src/ar-*.json
(exact strings) and the rules in scripts/i18n/ar_rules.py (dates, reading times, steps, digits).
Strings that have no translation yet keep their Persian text and are listed in data/i18n/ar-missing.json.

Each Arabic page: <html lang="ar" dir="rtl" data-site-lang="ar">, its own canonical and og:url,
links to other Arabic pages, the Arabic font, and ar.js (translates text that scripts write later).
The Persian and English pages of the same set get an hreflang="ar" link.
Run after build_en_pages.py and before build_seo.py. Running it twice changes nothing.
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
sys.path.insert(0, str(ROOT / "scripts" / "i18n"))
import ar_rules  # noqa: E402
import hl  # noqa: E402
import lang_rules  # noqa: E402
import mapdata  # noqa: E402
import unesco_page  # noqa: E402
from population import charts  # noqa: E402

BASE = "https://ditoman.com/"
# posts, calendar and press are filled every day from Persian feeds; they get Arabic when the feeds do
# index.ar.html is the Arabic edition home page made by build_front.edition("ar") (3 Dec 2026).
AR_PAGES = ["index.html", "learn.html", "prices.html", "tmn.html", "learn-earn.html"] + [f"lesson{n:02d}.html" for n in range(1, 31)]
AR_PAGES += ["iran.html"]
AR_PAGES += ["iran-industry.html", "iran-resources.html", "iran-tourism.html", "iran-energy.html", "iran-transport.html", "iran-population-map.html", "iran-unesco.html"]
AR_PAGES += ["iran-technology.html", "companies.html", "iran-services.html", "iran-vehicles.html", "iran-built.html", "navigator.html"]   # the rest of the Iran section (29 Dec 2026)   # Iran Navigator branch pages (27 Dec 2026)
AR_PAGES += [f"{n}.html" for n in ['fusion-l-h-transition-solved', 'universities-in-the-age-of-ai', 'water-from-desert-air-iran']]
AR_PAGES += [f"{n}.html" for n in ["saxo-outrageous-predictions-2027", "ford-cologne-end-of-car-production", "south-korea-trillion-dollar-exports"]]
AR_PAGES += [f"{n}.html" for n in ['satoshi-era-bitcoin-awakens', 'world-crosses-2c-iran-water', 'iran-crypto-sanctions-pressure']]
AR_PAGES += [f"{n}.html" for n in ["bitcoin-50k-trust-or-new-era", "xdrive-personalized-cancer-treatment", "eco-summit-tehran-regional-trade"]]
AR_PAGES += ["iran-solar-528mw-dec-2026.html"]
AR_PAGES += [f"{n}.html" for n in ["arash-ferdowsi-dropbox-cloud-storage", "azadi-milad-towers-tehran", "bank-credit-non-oil-exports-iran", "china-us-iran-electricity-2026", "cinnagen", "cities-2050-heat-passive-cooling-badgir", "desert-farming", "divandarreh-hydroponic-greenhouse", "esfedan-saffron", "fakoor-sanat-180m-euro-dri-plant", "fateh-reactor", "frankincense-supply-traceability", "global-literacy-iran-2026", "hormuz-oil-household-economy", "iran-canned-food-ready-meals-export", "iran-dust-sources-region-2026", "iran-nanofilters-power-plants", "iran-potato-harvester-mashhad", "iran-russia-railway-rasht-astara", "iran-shetab-mir-card-payment-russia", "iran-trademark-ranking-global-brand-export", "iran-turkey-power-capacity-2026", "iran-women-physicists-top-100-ad-index-2027", "iran-yeast-industry-export-markets", "iranian-ground-jay-endemic-bird", "kashan-ornamental-fish-industry", "liqvan-cheese-ripening-caves", "morvarid-eo", "pistachio-ai", "reshadat-q4-living-platform-sadra", "saharkhiz-saffron", "sina-surgical-simulator-training-before-operating-room", "tarif-taarof-tarefe-one-root", "turkey-energy-hub-2026"]]   # reports for the neighbours, 29 Dec 2026
AR_PAGES += [f"{n}.html" for n in ["creative-destruction-schumpeter-economic-progress", "information-overload-uncertainty-tolerance", "medicine-beyond-earth-iss-research"]]
AR_PAGES += [f"{n}.html" for n in ['rolls-royce-zeekr-ultra-luxury-redefined', 'gulf-shared-economic-security', 'starlink-dual-use-connectivity']]
FA = re.compile(r"[؀-ۿ]")
# pages whose own scripts read the English markup keep it (same list as the English twins: scripts/static_en_skip.json)
SKIP_DROP = set(json.loads((ROOT / "scripts" / "static_en_skip.json").read_text(encoding="utf-8")))
HSTART, HEND = "<!-- hreflang:start -->", "<!-- hreflang:end -->"
ATTRS = ("alt", "title", "aria-label", "placeholder", "data-fa", "data-fa-label", "data-kicker")
FONT = ('<link rel="preconnect" href="https://fonts.googleapis.com" />\n  '
        '<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&display=swap" rel="stylesheet" media="print" onload="this.media=\'all\'" />\n  '
        '<link rel="stylesheet" href="ar.css?v=20261229a" />')

D = {}
for f in sorted((ROOT / "data" / "i18n" / "src").glob("ar-*.json")):
    D.update(json.loads(f.read_text(encoding="utf-8")))
for _k in [k for k in D if k.endswith(" | دیتومان")]:   # a title that has since lost the site name at its end
    D.setdefault(_k[:-len(" | دیتومان")], re.sub(r" \| ديتومان$", "", D[_k]))
missing = {}


def build_lang_pages_light(s):
    """Same rule as build_lang_pages.light(): leave the heavy data blocks out, show the short card."""
    if "<!--full:start-->" not in s:
        return s
    s = re.sub(r"<!--full:start-->.*?<!--full:end-->", "", s, flags=re.S)
    s = s.replace('href="#top100"', 'href="#bank"')  # the tables are gone; point to the short card instead
    return re.sub(r'(<section class="ng-sec ng-alt"[^>]*?) hidden>', r"\1>", s)


def norm(s):
    return " ".join(html.unescape(s).split())


def tr(raw, where):
    t = norm(raw)
    if not t:
        return None
    if not FA.search(t):
        # English-only text on a bilingual page: translate only when a translation exists
        return D.get(t)
    out = D.get(f"{str(where).split('.html')[0]}: {t}") or D.get(t) or ar_rules.apply(t)   # page-specific key first, as in build_lang_pages.py
    if out is None and t.endswith(" | دیتومان") and D.get(t[:-len(" | دیتومان")]):   # the site name added since
        out = D[t[:-len(" | دیتومان")]] + " | ديتومان"
    if out is None:
        missing.setdefault(t, where)
        return None
    return out.translate(ar_rules.AR_DIG)


def tr_text(m, where):
    raw = m.group(0)
    out = tr(raw, where)
    if out is None:
        return raw.translate(ar_rules.FA_DIG) if FA.search(raw) else raw
    lead = raw[: len(raw) - len(raw.lstrip())]
    trail = raw[len(raw.rstrip()):]
    return lead + html.escape(out, quote=False) + trail


def translate_body(s, name):
    # split off script/style blocks, translate text between tags elsewhere
    parts = re.split(r"(<script\b.*?</script>|<style\b.*?</style>|<!--i18n:keep-->.*?<!--/i18n:keep-->)", s, flags=re.S | re.I)
    for i in range(0, len(parts), 2):
        seg = parts[i]
        seg = re.sub(r"(?<=>)[^<>]+(?=<)", lambda m: tr_text(m, name), seg)

        def attr(m):
            out = tr(m.group(3), name)
            if out is None:
                return m.group(0).translate(ar_rules.FA_DIG) if FA.search(m.group(3)) else m.group(0)
            return f'{m.group(1)}={m.group(2)}{html.escape(out)}{m.group(2)}'
        seg = re.sub(r'\b(' + "|".join(ATTRS) + r')=(["\'])(.*?)\2', attr, seg)
        # meta descriptions and titles
        seg = re.sub(r'(<meta (?:name|property)="(?:description|og:title|og:description|twitter:title|twitter:description|og:image:alt)" content=")([^"]*)(")',
                     lambda m: m.group(1) + html.escape(tr(m.group(2), name) or m.group(2)) + m.group(3), seg)
        parts[i] = seg
    return "".join(parts)


def ar_name(name):
    return name[:-5] + ".ar.html"


def url_of(name):
    return BASE if name == "index.html" else BASE + name


def put_hreflang(src, name):
    return hl.put(src, name)


def drop_english(s):
    """The hidden English copy out of an Arabic page (3 Dec 2026): elements marked lang="en" go, and #en-content
    stays as an empty element because page scripts still look it up. Story-card category labels and the
    language buttons stay. Search engines then see one language on the page."""
    import build_en_pages as E
    body0 = s.index("<body")
    head, body = s[:body0], s[body0:]
    keep = []
    body = re.sub(r"<(script|style)\b.*?</\1>|<!--i18n:keep-->.*?<!--/i18n:keep-->",
                  lambda m: keep.append(m.group(0)) or f"<!--ARKEEP{len(keep) - 1}-->", body, flags=re.S | re.I)
    open_tag = re.compile(r"<([a-zA-Z][a-zA-Z0-9]*)\b([^>]*)>")
    out, pos = [], 0
    while True:
        m = None
        for cand in open_tag.finditer(body, pos):
            tg, at = cand.group(1).lower(), cand.group(2)
            if tg in ("body", "html") or "lang-btn" in at or "co-cat" in at:
                continue
            if re.search(r'\blang="en"', at) or re.search(r'\bid="en-content"', at):
                m = cand
                break
        if not m:
            out.append(body[pos:])
            break
        tag, attrs = m.group(1), m.group(2)
        out.append(body[pos:m.start()])
        if tag.lower() in E.VOID or m.group(0).endswith("/>"):
            pos = m.end()
            continue
        end = E._end_of(body, m.start(), tag)
        if end < 0:
            out.append(m.group(0))
            pos = m.end()
            continue
        if re.search(r'\bid="en-content"', attrs):
            out.append(m.group(0) + f"</{tag}>")
        else:
            # an empty, hidden element of the same kind stays in its place: sibling rules in the stylesheets
            # (p + p spacing) and lang.js's pairing of an unlabelled element with the Persian line after it
            # (which would otherwise hide the lesson cover) see the same structure as before
            t = "div" if re.fullmatch(r"h[1-6]", tag.lower()) else ("span" if tag.lower() == "a" else tag)
            out.append(f'<{t} lang="en" hidden></{t}>')
        pos = end
    body = "".join(out)
    body = re.sub(r"<!--ARKEEP(\d+)-->", lambda m: keep[int(m.group(1))], body)
    return head + body


def make_ar(src, name):
    # The Persian header has its own dated quotes. Arabic retains its localized price panel.
    s = re.sub(r"<!-- persian-quote-summary -->.*?<!-- /persian-quote-summary -->", "", src, flags=re.S) if name == "prices.html" else src
    s = re.sub(r"<html[^>]*>", '<html lang="ar" dir="rtl" data-lang="fa" data-lang-lock="fa" data-site-lang="ar">', s, count=1)
    # the Persian page's early script switches to English from a saved choice; not wanted here
    s = re.sub(r"<script>try\{if\(localStorage\.getItem\(\"ditoman-lang\"\)===\"en\"\).*?</script>\s*", "", s, count=1, flags=re.S)
    own = BASE + ar_name(name)
    s = re.sub(r'<link rel="canonical" href="[^"]*"', f'<link rel="canonical" href="{own}"', s, count=1)
    s = re.sub(r'<meta property="og:url" content="[^"]*"', f'<meta property="og:url" content="{own}"', s, count=1)
    s = re.sub(r'<meta property="og:locale" content="[^"]*"', '<meta property="og:locale" content="ar_AR"', s, count=1)
    s = put_hreflang(s, name)
    s = build_lang_pages_light(s)
    s = translate_body(s, name)
    s = mapdata.localise(s, "ar", lambda t: tr(t, name), lambda t: D.get(norm(t)), {n[:-5] for n in AR_PAGES})
    if name.split(".")[0] == "iran-population-map":
        s = charts.place(s, "ar")
    if name.split(".")[0] == "iran-unesco":
        s = unesco_page.finish(s, "ar")
    if name not in SKIP_DROP:
        had_h1 = "<h1" in s
        s = drop_english(s)
        if had_h1 and "<h1" not in s:
            # the page title was the (now removed) English line; its Arabic line becomes the H1 (styled in ar.css)
            s = re.sub(r'<p class="hero-fa"([^>]*)>(.*?)</p>', r'<h1 class="hero-fa"\1>\2</h1>', s, count=1, flags=re.S)

    def link(m):
        target, rest = m.group(2), m.group(3) or ""
        if target in AR_PAGES:
            return f'{m.group(1)}"{ar_name(target)}{rest}"'
        if (ROOT / (target[:-5] + ".en.html")).exists():   # like the other seven languages (27 Dec 2026)
            if rest and f'id="en-{rest[1:]}"' in (ROOT / (target[:-5] + ".en.html")).read_text(encoding="utf-8"):
                rest = "#en-" + rest[1:]   # the English page prefixes the anchors of its sections
            return f'{m.group(1)}"{target[:-5]}.en.html{rest}"'
        return m.group(0)
    s = re.sub(r'(href=)"([a-z0-9\-]+\.html)(#[^"]*)?"', link, s)
    # Arabic editions of the cover images (scripts/ar_covers.py), where they exist
    def cover(m):
        folder, kind = m.group(1), m.group(2)
        new = {"card": "ar-card", "thumb": "ar-thumb", "post": "ar"}[kind]
        return f"social/{folder}/{new}.webp" if (ROOT / "social" / folder / f"{new}.webp").exists() else m.group(0)
    s = re.sub(r'social/([^/"\s]+)/(card|thumb|post)\.webp', cover, s)
    s = re.sub(r'(href=)"(\./?)"', lambda m: 'href="index.ar.html"', s)
    if name == "learn.html":
        s = lang_rules.english_cards(s)
        s = re.sub(r'<h3>[A-Za-z0-9 .]+</h3>\s*<span lang="fa">([^<]*)</span>', r'<h3 lang="fa">\1</h3>', s)   # the English line above it goes
    # month names that page scripts write later (prices chart): Arabic spelling of the Iranian months
    s = s.replace('["فروردین","اردیبهشت","خرداد","تیر","مرداد","شهریور","مهر","آبان","آذر","دی","بهمن","اسفند"]',
                  '["فروردين","أرديبهشت","خرداد","تير","مرداد","شهريور","مهر","آبان","آذر","دي","بهمن","إسفند"]')
    if "ar.css" not in s:
        s = s.replace("</head>", "  " + FONT + "\n</head>", 1)
    s = re.sub(r'<script src="feedback\.js[^>]*></script>\n?', "", s)   # the feedback row is on the Persian and English pages only
    if 'src="ar.js' not in s:
        s = s.replace("</body>", '<script src="ar.js?v=20261121a"></script>\n</body>', 1)
    return s


def main():
    for name in sorted(AR_PAGES, key=lambda n: n == "index.html"):   # the home page last: its headlines are read from the pages built just before
        p = ROOT / name
        if name == "index.html":   # the Arabic edition home page (see build_front.edition)
            import build_front
            src = strip(NAV2.edition(build_front.edition("ar"), "index.html", {f.name for f in ROOT.glob("*.html")}, "ar"))
        else:
            src = strip(NAV2.restore(p.read_text(encoding="utf-8")))
        (ROOT / ar_name(name)).write_text(make_ar(src, name), encoding="utf-8")
        for twin in (p, ROOT / (name[:-5] + ".en.html")):
            if twin.exists():
                t = twin.read_text(encoding="utf-8")
                t2 = put_hreflang(t, name)
                if t2 != t:
                    twin.write_text(t2, encoding="utf-8")
    (ROOT / "data" / "i18n" / "ar-missing.json").write_text(json.dumps(missing, ensure_ascii=False, indent=0), encoding="utf-8")
    print(f"{len(AR_PAGES)} Arabic pages; {len(missing)} strings still in Persian")
    for t, where in list(missing.items())[:10]:   # in the log of the run: what to translate next
        print("  ", where, "|", t[:160])


if __name__ == "__main__":
    main()
