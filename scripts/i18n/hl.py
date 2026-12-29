"""One hreflang block for every language a page exists in (decided by which files are on disk)."""
import re
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent.parent
BASE = "https://ditoman.com/"
HSTART, HEND = "<!-- hreflang:start -->", "<!-- hreflang:end -->"
# Only editions that search engines may index take part in hreflang (build_seo.SITEMAP_LANGS); the other
# editions are noindex except their homepage, so hreflang never points at (or comes from) a noindex page.
INDEXED = {"fa", "en"}
# Exception (manager, 27 Dec 2026): Iran Navigator is lasting reference content, not news, so its pages are offered to
# search engines in every language they exist in (hreflang, sitemap, normal robots tag). Add the next pages here.
OPEN_PAGES = {"iran", "iran-resources", "iran-industry", "iran-tourism", "iran-energy", "iran-transport", "iran-population-map", "iran-unesco",
              "iran-technology", "companies", "iran-services", "iran-vehicles", "iran-built", "navigator"}
ORDER = ["fa", "en", "ar", "zh", "tr", "ru", "pt", "es", "fr", "de"]


def base_of(name):
    for suf in (".en.html", ".ar.html", ".zh.html", ".tr.html", ".ru.html", ".pt.html", ".es.html", ".fr.html", ".de.html", ".html"):
        if name.endswith(suf):
            return name[: -len(suf)]
    return name


def url(base, lang):
    if lang == "fa":
        return BASE if base == "index" else BASE + base + ".html"
    return BASE + base + "." + lang + ".html"


def indexable(base, lang):
    return lang in INDEXED or base == "index" or base in OPEN_PAGES


def block(name):
    b = base_of(name)
    langs = [l for l in ORDER if indexable(b, l) and (ROOT / (b + ".html" if l == "fa" else f"{b}.{l}.html")).exists() or l in ("fa",)]
    rows = [f'  <link rel="alternate" hreflang="{l}" href="{url(b, l)}" />' for l in langs]
    rows.append(f'  <link rel="alternate" hreflang="x-default" href="{url(b, "fa")}" />')
    return HSTART + "\n" + "\n".join(rows) + "\n  " + HEND


def put(src, name):
    b = base_of(name)
    lang = name[len(b) + 1:-5] or "fa"
    if not indexable(b, lang):   # a noindex edition carries no hreflang block
        return re.sub(r"[ \t]*" + re.escape(HSTART) + r".*?" + re.escape(HEND) + r"\n?", "", src, flags=re.S)
    bl = block(name)
    if HSTART in src:
        return re.sub(re.escape(HSTART) + r".*?" + re.escape(HEND), lambda m: bl, src, flags=re.S)
    return src.replace("</head>", "  " + bl + "\n</head>", 1)
