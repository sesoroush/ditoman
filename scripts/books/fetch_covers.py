#!/usr/bin/env python3
"""Fetch a jacket image for every book in data/books/catalog.json (runs on the GitHub runner).

For each book without assets/books/<slug>.jpg: try the ISBNs listed in the catalog (Open Library, then
Google Books), then a title and author search in Open Library. What was matched goes to
data/books/covers.json so every image can be reviewed before it is used on a banner.
A file placed by hand at assets/books/<slug>.jpg is never replaced.
"""
import io, json, pathlib, re, sys, time, urllib.parse, urllib.request

from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
OUT = ROOT / "assets" / "books"
LOG = ROOT / "data" / "books" / "covers.json"
UA = "book-library-covers/1.0 (https://ditoman.com)"


def get(url, tries=3, quiet=False):
    err = None
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=40) as r:
                return r.read()
        except Exception as ex:  # noqa: BLE001
            err = ex
            time.sleep(3 * (i + 1))
    if not quiet:
        print("  failed", url[:110], err)
    return None


def norm(s):
    return re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()


def good(data, min_w=260):
    try:
        im = Image.open(io.BytesIO(data))
        im.load()
    except Exception:  # noqa: BLE001
        return None
    w, h = im.size
    if w < min_w or h < w * 1.05 or h > w * 2.2:
        return None
    return im.convert("RGB")


def is_cover(im):
    """False for the grey "no image" placeholder and for scans of an inside page (paper and text, almost no contrast).

    Measured on reviewed images: every refused one had no colour and a luminance spread under 22; every real
    jacket, even a nearly white one, had a spread of 29 or more.
    """
    small = im.convert("RGB").resize((60, 90))
    px = [small.getpixel((x, y)) for y in range(90) for x in range(60)]
    plain = sum(1 for r, g, b in px if max(r, g, b) - min(r, g, b) < 30) / len(px)
    lum = [(r + g + b) / 3 for r, g, b in px]
    mean = sum(lum) / len(lum)
    spread = (sum((v - mean) ** 2 for v in lum) / len(lum)) ** 0.5
    return not (plain > 0.985 and spread < 25)


def surname(authors):
    first = re.split(r",| et al| and |&", authors)[0].strip()
    if first.lower() in ("world bank", "the core team"):
        return ""
    return first.split()[-1] if first else ""


def isbn10(isbn13):
    core = isbn13[3:12]
    check = (11 - sum(int(d) * (10 - i) for i, d in enumerate(core)) % 11) % 11
    return core + ("X" if check == 10 else str(check))


def publisher_urls(book, isbn):
    """Cover addresses on the publishers' own image servers, tried by ISBN (most do not apply to a given book)."""
    i10 = isbn10(isbn) if isbn.startswith("978") else ""
    kebab = re.sub(r"[^a-z0-9]+", "-", book["en"].lower().replace("'", "")).strip("-")
    urls = [("prh", f"https://images.penguinrandomhouse.com/cover/{isbn}"),
            ("macmillan", f"https://images.macmillan.com/folio-assets/macmillan_us_frontbookcovers_1000H/{isbn}.jpg"),
            ("oup", f"https://global.oup.com/academic/covers/pdp/{isbn}"),
            ("norton", f"https://cdn.wwnorton.com/dam_booktitles/{isbn[4:7]}/img/cover/{isbn}_300.jpeg"),
            ("sns", f"https://d28hgpri8am2if.cloudfront.net/book_images/onix/cvr{isbn}/{kebab}-{isbn}_hr.jpg")]
    if i10:
        urls.insert(1, ("wiley", f"https://media.wiley.com/product_data/coverImage300/{i10[-2:]}/{i10[:8]}/{i10}.jpg"))
    return urls


def wikipedia(book, skip=()):
    """Last resort: the cover shown in the book's own English Wikipedia article (small, but the real jacket)."""
    for title in (book["en"], book["en"] + " (book)"):
        if f"wiki:{title}" in skip:
            continue
        q = {"action": "query", "format": "json", "redirects": "1", "prop": "pageimages|description", "piprop": "original",
             "pilicense": "any", "titles": title}
        raw = get("https://en.wikipedia.org/w/api.php?" + urllib.parse.urlencode(q), tries=2)
        if not raw:
            continue
        for page in json.loads(raw).get("query", {}).get("pages", {}).values():
            src = (page.get("original") or {}).get("source")
            if not src or "book" not in (page.get("description") or "").lower():
                continue
            data = get(src, tries=2)
            im = good(data, 200) if data else None
            if im and is_cover(im):
                return im, {"source": "wikipedia", "id": title, "title": page.get("title"), "author": page.get("description"), "year": book["year"]}
    return None


def by_isbn(book, skip=()):
    """Exact edition first: the ISBNs listed for the book in the catalog."""
    for isbn in book.get("isbn", []):
        for name, url in publisher_urls(book, isbn):
            if f"{name}:{isbn}" in skip:
                continue
            data = get(url, tries=1, quiet=True)
            im = good(data, 280) if data else None
            if im and is_cover(im):
                return im, {"source": f"publisher-{name}", "id": isbn, "title": book["en"], "author": book["authors_en"], "year": book["year"]}
        data = None if f"ol-isbn:{isbn}" in skip else get(f"https://covers.openlibrary.org/b/isbn/{isbn}-L.jpg?default=false", tries=1)
        im = good(data) if data else None
        if im and is_cover(im):
            return im, {"source": "openlibrary-isbn", "id": isbn, "title": book["en"], "author": book["authors_en"], "year": book["year"]}
        for zoom in (3, 2):
            if f"gb-isbn:{isbn}" in skip:
                break
            data = get(f"https://books.google.com/books/content?vid=ISBN{isbn}&printsec=frontcover&img=1&zoom={zoom}", tries=1)
            im = good(data, 300) if data else None
            if im and is_cover(im):
                return im, {"source": "googlebooks-isbn", "id": isbn, "zoom": zoom, "title": book["en"], "author": book["authors_en"], "year": book["year"]}
    return None


def open_library(book, skip=()):
    q = {"title": book["en"], "limit": "20", "fields": "title,author_name,cover_i,first_publish_year,edition_count"}
    a = surname(book["authors_en"])
    if a:
        q["author"] = a
    raw = get("https://openlibrary.org/search.json?" + urllib.parse.urlencode(q))
    if not raw:
        return None
    want = norm(book["en"])
    docs = [d for d in json.loads(raw).get("docs", []) if d.get("cover_i") and f"ol-id:{d['cover_i']}" not in skip]
    exact = [d for d in docs if norm(d.get("title", "")) == want]
    if a:  # a looser title match is only trusted when the author matches too
        exact = exact or [d for d in docs if norm(d.get("title", "")).startswith(want) and a.lower() in " ".join(d.get("author_name") or []).lower()]
    for d in sorted(exact, key=lambda d: -d.get("edition_count", 0))[:6]:
        data = get(f"https://covers.openlibrary.org/b/id/{d['cover_i']}-L.jpg")
        im = good(data) if data else None
        if im and is_cover(im):
            return im, {"source": "openlibrary", "id": d["cover_i"], "title": d.get("title"),
                        "author": (d.get("author_name") or [""])[0], "year": d.get("first_publish_year")}
    return None


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    log = json.loads(LOG.read_text(encoding="utf-8")) if LOG.exists() else {}
    books = json.loads((ROOT / "data" / "books" / "catalog.json").read_text(encoding="utf-8"))["books"]
    only = set(sys.argv[1:])
    for b in books:
        dest = OUT / f"{b['slug']}.jpg"
        if dest.exists() or (only and b["slug"] not in only):
            continue
        if (log.get(b["slug"]) or {}).get("needs_manual") and not only:
            continue  # already tried and reviewed: waits for an image placed by hand
        skip = set((log.get(b["slug"]) or {}).get("rejected", []))   # sources already reviewed and refused
        found = by_isbn(b, skip) or open_library(b, skip) or wikipedia(b, skip)
        if not found:
            log[b["slug"]] = {"source": None, "rejected": sorted(skip), "needs_manual": True}
            print("MISSING", b["n"], b["en"])
            continue
        im, meta = found
        im.save(dest, "JPEG", quality=92)
        meta.update(w=im.width, h=im.height, rejected=sorted(skip))
        log[b["slug"]] = meta
        print("ok", b["n"], b["en"], "|", meta["source"], meta["title"], im.size)
        time.sleep(1)
    LOG.write_text(json.dumps(log, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
