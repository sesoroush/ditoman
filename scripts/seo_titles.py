#!/usr/bin/env python3
"""Search titles of the Persian and English pages, written by hand (23 Dec 2026).

scripts/seo_titles.json: {"page.html" or "page.en.html": {"title", "was", "desc" (optional)}}
  title  what <title> says in search results (at most 65 characters, one language)
  was    the page's own title, which every other tool keeps using
  desc   the search description (at most 155 characters)

apply()  the last step, called by build_seo.process(): puts the search title and description in. Only when the page
         still has the title in "was": when an editor gives the page a new title, that one stays.
plain()  the page with its own title again, for the tools that read a <title> to print it somewhere (cards, site search,
         the other languages). nav_v2.restore() calls it. So a search title never changes a headline on the site.
"""
import html
import json
import re
from pathlib import Path

try:
    DATA = json.loads((Path(__file__).resolve().parent / "seo_titles.json").read_text(encoding="utf-8"))
except FileNotFoundError:
    DATA = {}
OWN = {v["title"]: v["was"] for v in DATA.values()}
TITLE = re.compile(r"<title>(.*?)</title>", re.S)
DESC = ('name="description"', 'property="og:description"', 'name="twitter:description"')


def _title(text):
    m = TITLE.search(text)
    return html.unescape(m.group(1).strip()) if m else ""


def _put(text, title):
    return TITLE.sub(lambda _: f"<title>{html.escape(title, quote=False)}</title>", text, count=1)


def own(title):
    """The page's own title for a search title; any other title comes back as it is."""
    return OWN.get(title, title)


def plain(text):
    t = _title(text)
    return _put(text, OWN[t]) if t in OWN else text


def apply(text, name):
    row = DATA.get(name)
    if not row or _title(text) not in (row["was"], row["title"]):
        return text
    text = _put(text, row["title"])
    if row.get("desc"):
        for tag in DESC:
            text = re.sub(r"(<meta\s+" + re.escape(tag) + r'\s+content=")[^"]*(")',
                          lambda m: m.group(1) + html.escape(row["desc"]) + m.group(2), text, count=1)
    return text
