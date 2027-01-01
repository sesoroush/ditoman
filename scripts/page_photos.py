#!/usr/bin/env python3
"""A photo at the top of the pages that had none: prices, calculators, guides, about and the like (1 Jan 2027).

    python3 scripts/page_photos.py [pages]

data/page-photos.json names one licensed picture for each page (file, size, caption in two languages, author, licence).
The pictures are already on the site: the report photos (data/photos.json) and the tool photos (data/tools-photos.json).
The figure is the first thing inside <main>, between its own markers, so a builder that rewrites the rest of the page
leaves it alone. build_chrome.py calls main() on every page build, before the English twins are made.
To change a picture, edit the JSON file; to take it away, delete the page's entry. Running it twice changes nothing.
"""
import html
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "page-photos.json"
START, END = "<!-- pgph:start (scripts/page_photos.py) -->", "<!-- pgph:end -->"
OLD = re.compile(re.escape(START) + r".*?" + re.escape(END), re.S)


def e(x):
    return html.escape(x or "", quote=True)


def t(fa, en):
    return f'<span class="i-fa" lang="fa">{e(fa)}</span><span class="i-en" lang="en">{e(en)}</span>'


def figure(p):
    kind = " pg-obj" if p.get("object") else ""
    kind += " pg-dark" if p.get("dark") else ""
    pos = f' style="object-position:{e(p["pos"])}"' if p.get("pos") else ""   # which part stays in the low frame
    by = ""
    if p.get("author"):
        fa = "مالکیت عمومی" if p["licence"].lower().startswith("public domain") else p["licence"]
        lic = t(fa, p["licence"])
        if p.get("licence_url"):
            lic = f'<a href="{e(p["licence_url"])}" rel="noopener license">{lic}</a>'
        by = f' <a href="{e(p["page"])}" rel="noopener"><bdi translate="no">{e(p["author"])}</bdi></a> <span class="pg-l">{lic}</span>'
    return (f'{START}<figure class="pg-ph{kind}"><img src="{e(p["file"])}" width="{p["w"]}" height="{p["h"]}" alt=""{pos} fetchpriority="high" decoding="async">'
            f'<figcaption><span class="pg-c">{t(p["fa"], p["en"])}</span>{by}</figcaption></figure>{END}')


def put(s, p):
    s = OLD.sub("", s)
    return re.sub(r"(<main\b[^>]*>)", lambda m: m[1] + figure(p), s, count=1)


def main(names=None):
    data = json.loads(DATA.read_text(encoding="utf-8"))
    n = 0
    for name, p in data.items():
        path = ROOT / f"{name}.html"
        if (names and name not in names) or not path.exists():
            continue
        s = path.read_text(encoding="utf-8")
        new = put(s, p)
        if new != s:
            path.write_text(new, encoding="utf-8")
            n += 1
    print(f"page photos: {n} of {len(data)} pages changed")


if __name__ == "__main__":
    main([pathlib.Path(a).stem for a in sys.argv[1:]])
