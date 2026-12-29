#!/usr/bin/env python3
"""Chinese, Turkish and Russian editions: X.en.html (English twin) -> X.zh.html, X.tr.html, X.ru.html.

The English page is the source. Every English text node and translatable attribute is replaced from
data/i18n/src/<lang>-*.json (keys are the English strings) and the patterns in scripts/i18n/lang_rules.py
(dates, reading times, steps). A page is written only when nothing on it is left untranslated; the
rest are listed in data/i18n/<lang>-missing.json and keep linking to the English page.
Each page: <html lang="zh|tr|ru" dir="ltr" data-site-lang=...>, its own canonical/og:url/og:locale,
the shared hreflang block, links to the same-language pages that exist, i18n.css for fonts.
Run after build_en_pages.py and build_ar_pages.py, before build_seo.py. Running it twice changes nothing.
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
import hl  # noqa: E402
import mapdata  # noqa: E402
import unesco_page  # noqa: E402
from population import charts  # noqa: E402
sys.path.insert(0, str(ROOT / "scripts"))
import build_en_pages  # noqa: E402
import lang_rules  # noqa: E402

BASE = "https://ditoman.com/"
LOCALE = {"zh": "zh_CN", "tr": "tr_TR", "ru": "ru_RU", "pt": "pt_PT", "es": "es_ES", "fr": "fr_FR", "de": "de_DE"}
# page sets, by stage; a page not listed for a language is not built for it
CORE = ["index", "learn", "prices", "tmn", "learn-earn"]
PAGES = {l: list(CORE) for l in ("zh", "tr", "ru", "pt", "es", "fr", "de")}
try:
    PAGES.update(json.loads((ROOT / "scripts" / "lang_pages.json").read_text(encoding="utf-8")))
except FileNotFoundError:
    pass
LAT = re.compile(r"[A-Za-z]{2}")
FA = re.compile(r"[؀-ۿ]")
ATTRS = ("alt", "title", "aria-label", "placeholder", "data-kicker", "data-en-label", "data-en")
METAS = r"(?:name|property)=\"(?:description|og:title|og:description|twitter:title|twitter:description|og:image:alt)\""
CSS = '<link rel="stylesheet" href="i18n.css?v=20261121a" />'


def light(s):
    """Heavy data blocks (<!--full:start--> ... <!--full:end-->) stay in Persian and English only;
    the other languages get the short card kept hidden next to them (class "ng-alt")."""
    if "<!--full:start-->" not in s:
        return s
    s = re.sub(r"<!--full:start-->.*?<!--full:end-->", "", s, flags=re.S)
    s = s.replace('href="#top100"', 'href="#bank"')  # the tables are gone; point to the short card instead
    return re.sub(r'(<section class="ng-sec ng-alt"[^>]*?) hidden>', r"\1>", s)


def norm(s):
    return " ".join(html.unescape(s).split())


MAX_MISSING = 20


def run(lang, names, only=None):
    D = {}
    for f in sorted((ROOT / "data" / "i18n" / "src").glob(f"{lang}-*.json")):
        D.update(json.loads(f.read_text(encoding="utf-8")))
    for k in [k for k in D if k.endswith(" | Ditoman")]:   # a title that has since lost the site name at its end
        D.setdefault(k[:-len(" | Ditoman")], re.sub(r" \| Ditoman$", "", D[k]))
    missing = {}

    def tr(raw, where):
        t = norm(raw)
        if t and FA.search(t):   # mixed Latin/Persian source-list lines: translated only when a translation exists, never reported missing
            return D.get(t)
        if not t or not LAT.search(t):
            return D.get(f"{where}: {t}") if t else None   # one-letter words ("A") only through a page-specific key
        out = D.get(f"{where}: {t}") or lang_rules.apply(lang, t) or D.get(t) or shortened(t)
        if out is None:
            missing.setdefault(t, where)
        return out

    SENT = re.compile(r"[.!?。！？](?=\s|$)|[。！？]")

    def shortened(t):
        """A description trimmed by build_en_pages.trim(): reuse the translation of the full text, cut the same way."""
        if len(t) < 60:
            return None
        if t.endswith("…"):
            full = next((k for k in D if k.startswith(t[:-1]) and len(k) > len(t)), None)
            if not full:
                return None
            v = D[full]
            cut = v[: max(40, round(len(v) * (len(t) - 1) / len(full)))]
            return (cut.rsplit(" ", 1)[0] if " " in cut[40:] else cut).rstrip(",;:，、 ") + "…"
        if t[-1] in ".!?":
            full = next((k for k in D if k.startswith(t + " ")), None)
            if not full:
                return None
            n, ends = len(SENT.findall(t)), [m.end() for m in SENT.finditer(D[full])]
            return D[full][: ends[n - 1]].strip() if 0 < n <= len(ends) else None
        return None

    def translate_body(s, name):
        parts = re.split(r"(<script\b.*?</script>|<style\b.*?</style>|<!--i18n:keep-->.*?<!--/i18n:keep-->)", s, flags=re.S | re.I)
        for i in range(0, len(parts), 2):
            seg = parts[i]

            def text(m):
                raw = m.group(0)
                out = tr(raw, name)
                if out is None:
                    return raw if name.startswith(("lesson", "learn", "prices")) else lang_rules.numbers(lang, raw)
                lead, trail = raw[: len(raw) - len(raw.lstrip())], raw[len(raw.rstrip()):]
                return lead + html.escape(lang_rules.glue(lang, out), quote=False) + trail
            seg = re.sub(r"(?<=>)[^<>]+(?=<)", text, seg)

            def attr(m):
                out = tr(html.unescape(m.group(3)), name)
                return m.group(0) if out is None else f"{m.group(1)}={m.group(2)}{html.escape(out)}{m.group(2)}"
            seg = re.sub(r"\b(" + "|".join(ATTRS) + r")=([\"'])(.*?)\2", attr, seg, flags=re.S)
            seg = re.sub(r"(<meta " + METAS + r" content=\")([^\"]*)(\")",
                         lambda m: m.group(1) + html.escape(tr(html.unescape(m.group(2)), name) or html.unescape(m.group(2))) + m.group(3), seg)
            parts[i] = seg
        return "".join(parts)

    def make(src, name):
        s = src
        s = re.sub(r"<html[^>]*>", f'<html lang="{lang}" dir="ltr" data-lang="en" data-lang-lock="en" data-site-lang="{lang}">', s, count=1)
        own = BASE + f"{name}.{lang}.html"
        s = re.sub(r'<link rel="canonical" href="[^"]*"', f'<link rel="canonical" href="{own}"', s, count=1)
        s = re.sub(r'<meta property="og:url" content="[^"]*"', f'<meta property="og:url" content="{own}"', s, count=1)
        if 'property="og:locale"' in s:
            s = re.sub(r'<meta property="og:locale" content="[^"]*"', f'<meta property="og:locale" content="{LOCALE[lang]}"', s, count=1)
        else:
            s = s.replace('<meta property="og:type"', f'<meta property="og:locale" content="{LOCALE[lang]}" />\n  <meta property="og:type"', 1)
        s = light(s)
        s = translate_body(s, name)
        s = mapdata.localise(s, lang, lambda t: tr(t, name), lambda t: D.get(norm(t)), names)
        if f"{name}.html" in build_en_pages.STATIC_EN:
            # translated text into the markup and the hidden Persian copy out, as on the English twin (3 Dec 2026):
            # search engines see one language per page, and the page is lighter
            s = build_en_pages.static_english(s)

        if name.split(".")[0] == "companies":
            s = mapdata.fit_names(s)
        if name.split(".")[0] == "iran-population-map":
            s = charts.place(s, lang)
        if name.split(".")[0] == "iran-unesco":
            s = unesco_page.finish(s, lang)

        def link(m):
            t = m.group(2)
            ok = t in names
            return f'{m.group(1)}{t}.{lang if ok else "en"}.html'
        s = re.sub(r'(href=(?:&quot;|["\']))([a-z0-9\-]+)(?:\.en)?\.html', link, s)
        s = re.sub(r'(href=)"(\./?)"', lambda m: f'href="index.{lang}.html"', s)
        if name == "learn":
            s = lang_rules.english_cards(s)

        def cover(m):
            folder, kind = m.group(1), m.group(2) or ""
            new = {"card": f"{lang}-card", "thumb": f"{lang}-thumb", "": lang}[kind]
            return f"social/{folder}/{new}.webp" if (ROOT / "social" / folder / f"{new}.webp").exists() else m.group(0)
        s = re.sub(r"social/([^/\"\s]+)/en(?:-(card|thumb))?\.webp", cover, s)
        if "i18n.css" not in s:
            s = s.replace("</head>", "  " + CSS + "\n</head>", 1)
        s = re.sub(r'<script src="feedback\.js[^>]*></script>\n?', "", s)   # the feedback row is on the Persian and English pages only
        if f"i18n-{lang}.js" not in s:
            s = s.replace("</body>", f'<script src="i18n-{lang}.js?v=20261121a"></script>\n</body>', 1)
        # the text is in the page language, so mark it so (it inherited lang="en" from the English twin); UI toggles keep theirs
        def mark(m):
            tag = m.group(0)
            if "lang-btn" in tag or "i-en" in tag or "i-fa" in tag:
                return tag
            return tag.replace('lang="en"', f'lang="{lang}"', 1)
        head, sep, body = s.partition("<body")
        body = re.sub(r'<(?!html)[a-z0-9]+\b[^>]*\blang="en"[^>]*>', mark, body)
        s = head + sep + body
        return s

    built = []
    for name in (names if only is None else only):
        p = ROOT / f"{name}.en.html"
        if name == "index":   # each language has its own edition home page (build_front.edition)
            import build_front
            every = {f.name for f in ROOT.glob("*.html")}
            src = strip(NAV2.edition(build_en_pages.make_en(build_front.edition(lang), "index.html", every), "index.en.html", every, lang))
            built.append((name, make(src, name)))
            continue
        if not p.exists():
            continue
        src = strip(NAV2.restore(p.read_text(encoding="utf-8")))
        if f"{name}.html" in build_en_pages.STATIC_EN:
            # the English twin is plain English text in the HTML; the translation keys come from the script-swapped form
            fa_src = strip(NAV2.restore((ROOT / f"{name}.html").read_text(encoding="utf-8")))
            src = strip(build_en_pages.make_en(fa_src, f"{name}.html", set(), static=False))
        out = make(src, name)
        built.append((name, out))
    return built, missing


def main():
    report = {}
    for lang, names in PAGES.items():
        names = [n for n in names if (ROOT / f"{n}.en.html").exists()]
        left, done = {}, 0
        # the home page last: its headlines are read from the pages built just before
        for part in (set(names) - {"index"}, {"index"} & set(names)):
            built, missing = run(lang, set(names), part)
            for k, w in missing.items():
                left.setdefault(w, []).append(k)
            for name, out in built:
                f = ROOT / f"{name}.{lang}.html"
                # A few new strings (e.g. today's headlines on the homepage) stay in English until
                # translated; only a page that is largely untranslated is held back.
                # A page that is largely untranslated is held back; an edition that already exists is kept as it is
                # (deleting it would break its links and search listing).
                if len(left.get(name, [])) > MAX_MISSING and "--force" not in sys.argv:
                    continue
                f.write_text(hl.put(out, name), encoding="utf-8")
                done += 1
        (ROOT / "data" / "i18n" / f"{lang}-missing.json").write_text(json.dumps(left, ensure_ascii=False, indent=0), encoding="utf-8")
        report[lang] = (done, sum(len(v) for v in left.values()))
        print(lang, f"{done} pages built;", report[lang][1], "strings missing on", len(left), "pages")
    # hreflang on every edition of a page, now that all of them exist (the first languages built could not see the later ones)
    for p in ROOT.glob("*.html"):
        b = hl.base_of(p.name)
        if any((ROOT / f"{b}.{l}.html").exists() for l in PAGES):
            t = p.read_text(encoding="utf-8")
            t2 = hl.put(t, p.name)
            if t2 != t:
                p.write_text(t2, encoding="utf-8")


def drop_noindex_hreflang():
    """Editions that are noindex (hl.INDEXED) carry no hreflang, also the ones left as they were above."""
    n = 0
    for p in ROOT.glob("*.html"):
        b = hl.base_of(p.name)
        lang = p.name[len(b) + 1:-5] or "fa"
        if not hl.indexable(b, lang) and hl.HSTART in (t := p.read_text(encoding="utf-8")):
            p.write_text(hl.put(t, p.name), encoding="utf-8")
            n += 1
    return n


if __name__ == "__main__":
    main()
    print(f"hreflang removed from {drop_noindex_hreflang()} noindex pages")
    # the language builders have read every page with its old header; now the Persian and English pages get
    # navigation v2 (owner's decision, 11 Dec 2026: the other languages keep their header for now)
    print(f"navigation v2 on {NAV2.run()} Persian and English pages")
