#!/usr/bin/env python3
"""Add new books to the library (used by the daily "find 10 new books" task).

  python3 scripts/books/add.py check  "<English title>" ...   says for each title whether the library already has it
  python3 scripts/books/add.py add    new-books.json          appends the books, queues their jackets, prints the slugs

new-books.json is a list of
  {"cat": "<field key from data/books/catalog.json>", "en": "...", "fa": "...", "authors_en": "...", "authors_fa": "...",
   "year": 2019, "note_fa": "one line", "note_en": "one line", "isbn": ["978...", ...], "why": "bestseller / prize / ..."}
"why" is kept in data/books/added.json (the log of what was added, when and why). Books already in the catalog
(same slug, same title, or a shared ISBN) are skipped. Afterwards push catalog.json, jacket-candidates.json and
added.json; the push makes .github/workflows/book-jacket-candidates.yml download jacket images for review
(see scripts/books/jackets.py).
"""
import json, re, sys, pathlib

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from common import CATALOG, ROOT, load, save, tehran_today  # noqa: E402

CAND = ROOT / "data" / "books" / "jacket-candidates.json"
LOG = ROOT / "data" / "books" / "added.json"


def norm(t):
    return re.sub(r"[^a-z0-9]+", " ", re.sub(r"^(the|a|an) ", "", t.lower().split(":")[0])).strip()


def slug_of(en):
    return "book-" + re.sub(r"[^a-z0-9]+", "-", en.lower().split(":")[0].replace("'", "")).strip("-")


def known(cat, b):
    titles = {norm(x["en"]): x for x in cat["books"]}
    isbns = {i: x for x in cat["books"] for i in x.get("isbn") or []}
    if slug_of(b["en"]) in {x["slug"] for x in cat["books"]}:
        return next(x for x in cat["books"] if x["slug"] == slug_of(b["en"]))
    return titles.get(norm(b["en"])) or next((isbns[i] for i in b.get("isbn") or [] if i in isbns), None)


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    cat = load(CATALOG)
    keys = {c["key"] for c in cat["categories"]}
    if cmd == "check":
        for t in sys.argv[2:]:
            k = known(cat, {"en": t})
            print(f"{t}: " + (f"ALREADY IN (#{k['n']} {k['en']})" if k else "new"))
        return
    if cmd != "add" or len(sys.argv) < 3:
        sys.exit(__doc__)
    new = json.loads(pathlib.Path(sys.argv[2]).read_text(encoding="utf-8"))
    cand, log = load(CAND, {}), load(LOG, [])
    n = max(b["n"] for b in cat["books"])
    for b in new:
        assert b["cat"] in keys, f"unknown field {b['cat']}"
        for f in ("en", "fa", "authors_en", "authors_fa", "year", "note_fa", "note_en"):
            assert b.get(f), f"{b.get('en')}: {f} is missing"
        k = known(cat, b)
        if k:
            print(f"skip (already #{k['n']}): {b['en']}", file=sys.stderr)
            continue
        n += 1
        why = b.pop("why", "")
        row = {"n": n, "slug": slug_of(b["en"]), **{k2: b[k2] for k2 in ("cat", "en", "fa", "authors_en", "authors_fa", "year", "note_fa", "note_en")}}
        if b.get("isbn"):
            row["isbn"] = b["isbn"]
        cat["books"].append(row)
        cand[row["slug"]] = {"isbns": b.get("isbn") or []}
        log.append({"slug": row["slug"], "added": tehran_today().isoformat(), "why": why})
        print(row["slug"])
    save(CATALOG, cat)
    save(CAND, cand)
    save(LOG, log)


if __name__ == "__main__":
    main()
