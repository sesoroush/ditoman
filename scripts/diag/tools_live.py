"""The financial tools on the published site: answers, files, the tile on the markets page, the sitemap. Read-only."""
import hashlib
import pathlib
import re
import urllib.error
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[2]
BASE = "https://ditoman.com/"
PAGES = [p + e for p in ("tools", "currency-converter", "gold-calculator", "coin-bubble-calculator", "loan-calculator", "deposit-calculator",
                         "rent-deposit-calculator", "salary-tax-calculator", "trade-calculator", "number-to-words", "import-cost-calculator") for e in (".html", ".en.html")]


def get(path):
    try:
        with urllib.request.urlopen(BASE + path, timeout=30) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, b""


ok = 0
for p in PAGES:
    code, body = get(p)
    text = body.decode("utf-8", "replace")
    title = re.search(r"<title>(.*?)</title>", text, re.S)
    good = code == 200 and f'<link rel="canonical" href="{BASE}{p}"' in text and "noindex" not in text[:6000]
    ok += good
    if not good:
        print("FAIL", p, code, title.group(1) if title else "")
print(f"{ok} of {len(PAGES)} pages answer, with their own canonical address and open to search")
for f in ("tools.js", "tools.css"):
    code, body = get(f + "?v=20261224a")
    same = hashlib.md5(body).hexdigest() == hashlib.md5((ROOT / f).read_bytes()).hexdigest()
    print("ok  " if code == 200 and same else "FAIL", f, code, "same as the repository" if same else "differs")
for p, link in (("markets.html", 'href="tools.html"'), ("markets.en.html", 'href="tools.en.html"')):
    code, body = get(p)
    there = link in body.decode("utf-8", "replace")
    print("ok  " if there else "FAIL", p, code, "has the tile" if there else "no tile yet")
code, body = get("sitemap.xml")
n = sum(f"<loc>{BASE}{p}</loc>" in body.decode("utf-8", "replace") for p in PAGES)
print("ok  " if n == len(PAGES) else "FAIL", "sitemap.xml", code, n, "of", len(PAGES), "pages listed")
