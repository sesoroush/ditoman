"""Topic tags for every article, report, lesson and book summary (3 Dec 2026).

One vocabulary for the whole site: data/tags.json (Persian and English label, the words that point to the tag,
and the hub page the tag leads to). Each article gets 3 to 5 tags, chosen from its title, description and text
in search-index.json; the result is kept in data/tags-assigned.json so every builder reads the same list.

On the Persian page the tags sit at the end of the article (between <!-- tags:start --> and <!-- tags:end -->);
the English twin, the Arabic page and the other languages are made from it by the usual builders. A tag with a
hub links to that page (prices, Learn, the library, cars, health, culture, Iran Navigator...); a tag without one
opens the site search for that word, so no thin tag pages are created.

Called by build_chrome.py (the first step of the site workflow). Run alone: python3 scripts/build_tags.py
"""
import html
import json
import pathlib
import re
import urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent.parent
VOCAB = json.loads((ROOT / "data" / "tags.json").read_text(encoding="utf-8"))
TAGS = {t["slug"]: t for t in VOCAB["tags"]}
START, END = "<!-- tags:start -->", "<!-- tags:end -->"
OUT = ROOT / "data" / "tags-assigned.json"


def _articles():
    import sys
    sys.path.insert(0, str(ROOT / "scripts"))
    import build_seo
    names = set(build_seo.ARTICLES) - {"books.html"}
    names |= {p.name for p in ROOT.glob("lesson[0-9]*.html") if re.fullmatch(r"lesson\d+\.html", p.name)}
    return names


def _desks():
    try:
        import build_front as F
        return {x["u"]: x["desk"] for x in F.load()}
    except Exception:
        return {}


def _book_cats():
    try:
        import sys
        sys.path.insert(0, str(ROOT / "scripts"))
        import build_seo
        return {k: v.get("cat", "") for k, v in build_seo.BOOKS.items()}
    except Exception:
        return {}


BOOK_CAT = _book_cats()


def score(entry):
    fields = [(entry.get("t", "") + " " + entry.get("f", ""), 3), (entry.get("d", ""), 2), (entry.get("x", ""), 1)]
    out = {}
    for slug, tg in TAGS.items():
        rx = re.compile(tg["re"], re.I)
        sc = sum(min(len(rx.findall(text)), 3) * w for text, w in fields)
        if sc:
            out[slug] = sc
    return out


def assign():
    index = {e["u"]: e for e in json.loads((ROOT / "search-index.json").read_text(encoding="utf-8"))}
    desks = _desks()
    result = {}
    for name in sorted(_articles()):
        e = index.get(name)
        if not e or not (ROOT / name).exists():
            continue
        sc = score(e)
        chosen = [s for s, v in sorted(sc.items(), key=lambda kv: (-kv[1], kv[0])) if v >= 3][:5]
        extra = []
        if name.startswith("book-"):
            extra.append("books")
            extra += VOCAB.get("book_cat", {}).get(BOOK_CAT.get(name, ""), [])   # the book's field in the library
        if re.fullmatch(r"lesson\d+\.html", name):
            extra.append("personal-finance")
        d = VOCAB["desk"].get(desks.get(name, ""))
        if d:
            extra.append(d)
        for s in extra:   # the section and kind always count; they push out the weakest match, never a stronger one
            if s not in chosen:
                if len(chosen) >= 5:
                    chosen = chosen[:4]
                chosen.append(s)
        for s, v in sorted(sc.items(), key=lambda kv: (-kv[1], kv[0])):   # at least three
            if len(chosen) >= 3:
                break
            if s not in chosen:
                chosen.append(s)
        result[name] = VOCAB.get("override", {}).get(name) or chosen[:5]
    OUT.write_text(json.dumps(result, ensure_ascii=False, indent=0) + "\n", encoding="utf-8")
    return result


def t(fa, en):
    return f'<span class="i-fa" lang="fa">{html.escape(fa)}</span><span class="i-en" lang="en">{html.escape(en)}</span>'


def block(slugs):
    links = []
    for s in slugs:
        tg = TAGS[s]
        if tg.get("hub") and (ROOT / tg["hub"]).exists():
            links.append(f'<a href="{tg["hub"]}">{t(tg["fa"], tg["en"])}</a>')
        else:   # the site search for that word, in the reader's language
            q_fa, q_en = urllib.parse.quote(tg["fa"]), urllib.parse.quote(tg["en"])
            links.append(f'<a class="i-fa" lang="fa" href="posts.html?q={q_fa}">{html.escape(tg["fa"])}</a>'
                         f'<a class="i-en" lang="en" href="posts.html?q={q_en}">{html.escape(tg["en"])}</a>')
    return (f'{START}<nav class="tg" aria-label="برچسب‌ها" data-en-label="Tags"><span class="tg-h">{t("برچسب‌ها", "Tags")}</span>'
            f'{"".join(links)}</nav>{END}')


def inject(s, slugs):
    s = re.sub(re.escape(START) + r".*?" + re.escape(END) + r"\n?", "", s, flags=re.S)
    if not slugs:
        return s
    b = block(slugs) + "\n"
    for mark in ("<!-- storynav:start -->", '<section class="section">\n<div class="container">\n<div class="instagram-box">'):
        if mark in s:
            return s.replace(mark, b + mark, 1)
    return s.replace("</main>", b + "</main>", 1) if "</main>" in s else s


_CACHE = {}


def tags_for(name):
    if "all" not in _CACHE:
        _CACHE["all"] = assign()
    return _CACHE["all"].get(name, [])


if __name__ == "__main__":
    r = assign()
    import collections
    c = collections.Counter(s for v in r.values() for s in v)
    print(f"{len(r)} articles tagged; tags in use: {len(c)}; per article: {collections.Counter(len(v) for v in r.values())}")
    print(c.most_common())
