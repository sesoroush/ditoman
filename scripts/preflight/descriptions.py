"""Meta descriptions that two pages share, or that belong to another page (23 Dec 2026).

Used by scripts/preflight/audit.py (the preflight fails on them) and scripts/seo/check.py (Search upkeep prints
them and goes on, so the news is never held up). Only standard library: the preflight runs it without the repository.

pages: {name: (description, text of the page's title, headings and main content)}, one language at a time.
"""
import re
from collections import Counter, defaultdict

LONG = 1800   # different words on a page
WORD = re.compile(r"[^\W\d_]{3,}")


def fold(s):
    s = s.casefold().replace("ي", "ی").replace("ك", "ک").replace("\u200c", " ").replace("ٔ", "").replace("’", "'")
    return " ".join(s.split())


def shared(pages):
    """Groups of pages with the same description."""
    by = defaultdict(list)
    for name, (desc, _) in pages.items():
        if desc.strip():
            by[fold(desc)].append(name)
    return [sorted(v) for v in by.values() if len(v) > 1]


def foreign(pages):
    """[(page, the page its description belongs to)]: at most half of the description's telling words are on the page itself
    and nearly all of them are on one other page. A telling word is one that few pages of the site use. Long list pages
    (home page, library) carry words of every subject, so they are never named as the owner."""
    words = {n: set(WORD.findall(fold(text))) for n, (_, text) in pages.items()}
    seen = Counter(w for ws in words.values() for w in ws)
    rare = max(3, len(pages) // 8)
    owners = [n for n in pages if len(words[n]) <= LONG and not n.startswith("index.")]
    out = []
    for name, (desc, _) in pages.items():
        telling = {w for w in WORD.findall(fold(desc)) if seen[w] <= rare}
        if len(telling) < 7 or len(telling & words[name]) > 0.5 * len(telling):
            continue
        best = max((n for n in owners if n != name), key=lambda n: len(telling & words[n]), default=None)
        if best and len(telling & words[best]) >= 0.7 * len(telling):
            out.append((name, best))
    return sorted(out)
