#!/usr/bin/env python3
"""Download every jacket image we can find for the books in data/books/jacket-candidates.json (runs on the GitHub runner).

Nothing here is used on a banner directly. Each image that downloads and looks like a jacket is saved as
assets/books/candidates/<slug>/<n>-<source>.jpg and listed in assets/books/candidates/index.json, so a person (or a
session) can look at them and copy the right one to assets/books/<slug>.jpg, mark it "reviewed" in
data/books/covers.json, and delete the candidates folder.

data/books/jacket-candidates.json:
  {"<slug>": {"isbns": ["978…", …], "urls": ["https://…jpg", …], "pdf": ["https://…pdf"], "landscape": false}, …}
The ISBNs in the catalog are always tried too. "pdf": the book's own PDF, whose first page is its cover.
"""
import io, urllib.parse, json, pathlib, subprocess, sys, tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from fetch_covers import ROOT, get, is_cover, isbn10  # noqa: E402

from PIL import Image

OUT = ROOT / "assets" / "books" / "candidates"
LIST = ROOT / "data" / "books" / "jacket-candidates.json"


def isbn_urls(isbn):
    urls = [("oreilly", f"https://learning.oreilly.com/covers/urn:orm:book:{isbn}/400w/"),
            ("bookshop", f"https://images-us.bookshop.org/ingram/{isbn}.jpg?height=1000&v=v2"),
            ("openlibrary", f"https://covers.openlibrary.org/b/isbn/{isbn}-L.jpg?default=false"),
            ("biblio-l", f"https://d3525k1ryd2155.cloudfront.net/f/{isbn[-3:]}/{isbn[-6:-3]}/{isbn}.IN.0.l.jpg"),
            ("biblio-m", f"https://d3525k1ryd2155.cloudfront.net/f/{isbn[-3:]}/{isbn[-6:-3]}/{isbn}.IN.0.m.jpg"),
            ("prh", f"https://images.penguinrandomhouse.com/cover/{isbn}"),
            ("google", f"https://books.google.com/books/content?vid=ISBN{isbn}&printsec=frontcover&img=1&zoom=1")]
    if isbn.startswith("978"):
        i10 = isbn10(isbn)
        urls += [("amazon", f"https://images-na.ssl-images-amazon.com/images/P/{i10}.01.LZZZZZZZ.jpg"),
                 ("wiley", f"https://media.wiley.com/product_data/coverImage300/{i10[-2:]}/{i10[:8]}/{i10}.jpg"),
                 ("mheducation", f"https://www.mheducation.com/cover-images/Jpeg_400-high/{i10}.jpeg")]
    return urls


def accept(data, landscape=False):
    try:
        im = Image.open(io.BytesIO(data))
        im.load()
    except Exception:  # noqa: BLE001
        return None
    w, h = im.size
    if landscape:                                   # a few books (Wiley's FINTECH series) are wider than tall
        if w < 300 or not (w * 0.6 <= h <= w * 0.95):
            return None
    elif w < 200 or h < w * 1.05 or h > w * 2.2:   # 1x1 "not found" gifs, banners, spreads
        return None
    im = im.convert("RGB")
    return im if is_cover(im) else None


def pdf_cover(url):
    data = get(url, tries=2)
    if not data:
        return None
    with tempfile.TemporaryDirectory() as d:
        p = pathlib.Path(d) / "book.pdf"
        p.write_bytes(data)
        r = subprocess.run(["pdftoppm", "-f", "1", "-l", "1", "-r", "130", "-jpeg", str(p), str(pathlib.Path(d) / "page")],
                           capture_output=True, text=True)
        pages = sorted(pathlib.Path(d).glob("page*.jpg"))
        if r.returncode or not pages:
            print("  pdftoppm failed", r.stderr[:200])
            return None
        return Image.open(pages[0]).convert("RGB")


def main():
    want = json.loads(LIST.read_text(encoding="utf-8"))
    books = {b["slug"]: b for b in json.loads((ROOT / "data" / "books" / "catalog.json").read_text(encoding="utf-8"))["books"]}
    index = {}
    debug = bool(want.get("_debug"))
    for slug, spec in want.items():
        if slug.startswith("_"):
            continue
        b = books[slug]
        isbns = list(dict.fromkeys([*(b.get("isbn") or []), *spec.get("isbns", [])]))
        if spec.get("lookup"):
            t = b["en"].split(":")[0]
            a = b["authors_en"].split(",")[0].split(" and ")[0]
            for api in (f"https://openlibrary.org/search.json?title={urllib.parse.quote(t)}&author={urllib.parse.quote(a)}&limit=5&fields=title,isbn",
                        f"https://www.googleapis.com/books/v1/volumes?q={urllib.parse.quote('intitle:' + t + ' inauthor:' + a)}&maxResults=8"):
                raw = get(api, tries=1, quiet=False)
                try:
                    j = json.loads(raw)
                    found_i = [i for d in j.get("docs", []) for i in d.get("isbn", []) if len(i) == 13][:6]
                    found_i += [x["identifier"] for v in j.get("items", []) for x in v["volumeInfo"].get("industryIdentifiers", []) if x["type"] == "ISBN_13"]
                except Exception as e:  # noqa: BLE001
                    print("  lookup failed", api[:40], e)
                    continue
                print("  lookup", len(found_i), "isbns")
                for i in found_i:
                    if i not in isbns and len(isbns) < 12:
                        isbns.append(i)
        tries = [("given", u) for u in spec.get("urls", [])] + [t for i in isbns for t in isbn_urls(i)]
        folder = OUT / slug
        folder.mkdir(parents=True, exist_ok=True)
        found, seen = [], set()
        print(f"== {b['n']} {b['en']}")
        for k, url in enumerate(spec.get("pdf", [])):
            im = pdf_cover(url)
            if im:
                name = f"{len(found) + 1:02d}-pdf.jpg"
                im.save(folder / name, "JPEG", quality=92)
                found.append({"file": name, "url": url, "w": im.width, "h": im.height})
                print("  ok pdf", im.size)
        for src, url in tries:
            data = get(url, tries=1, quiet=not debug)
            if not data:
                continue
            im = accept(data, spec.get("landscape", False))
            if not im:
                if debug:
                    try:
                        size = Image.open(io.BytesIO(data)).size
                    except Exception:  # noqa: BLE001
                        size = f"not an image ({len(data)} bytes)"
                    print("  refused", src, size, url[:100])
                continue
            key = (im.width, im.height, im.resize((8, 12)).tobytes())
            if key in seen:
                continue
            seen.add(key)
            name = f"{len(found) + 1:02d}-{src}.jpg"
            im.save(folder / name, "JPEG", quality=92)
            found.append({"file": name, "url": url, "w": im.width, "h": im.height})
            print("  ok", src, im.size, url[:100])
        if not found:
            folder.rmdir()
            print("  nothing found")
        index[slug] = found
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "index.json").write_text(json.dumps(index, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
