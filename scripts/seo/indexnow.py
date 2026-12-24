#!/usr/bin/env python3
"""Tell the IndexNow engines (Bing, Yandex and others) which pages are new or changed. Last step of seo.yml.

    python3 scripts/seo/indexnow.py [--since COMMIT] [--dry-run]

Sends the URLs of sitemap.xml (only indexable, canonical pages are in it) that
  - have a lastmod in the last two days, or
  - have another title or description than at COMMIT (the commit the run started from).
The key is public by design: https://ditoman.com/<key>.txt holds it. This script never fails the run: any error is
printed and the exit code is 0.
"""
import datetime
import json
import pathlib
import re
import subprocess
import sys
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[2]
BASE = "https://ditoman.com/"
KEY = "f07a9f4a237067a2126da70440e37a06"
API = "https://api.indexnow.org/indexnow"
MOST = 10000   # the protocol's limit for one request
HEAD = re.compile(r'<title>.*?</title>|<meta\s+name="description"\s+content="[^"]*"', re.S)


def head(text):
    return HEAD.findall(text.split("</head>")[0])


def changed(since):
    """Pages with a new title or description since the commit; new pages too."""
    git = lambda *a: subprocess.run(["git", *a], cwd=ROOT, capture_output=True, text=True, encoding="utf-8")
    out = set()
    for name in git("diff", "--name-only", since, "HEAD", "--", "*.html").stdout.split():
        if (ROOT / name).exists() and head(git("show", f"{since}:{name}").stdout) != head((ROOT / name).read_text(encoding="utf-8")):
            out.add(BASE + ("" if name == "index.html" else name))
    return out


def urls(since=None, today=None):
    first = ((today or datetime.datetime.now(datetime.timezone.utc).date()) - datetime.timedelta(days=2)).isoformat()
    new = changed(since) if since else set()
    rows = re.findall(r"<loc>(.*?)</loc>(?:<lastmod>(.*?)</lastmod>)?", (ROOT / "sitemap.xml").read_text(encoding="utf-8"))
    return [u for u, d in rows if d[:10] >= first or u in new][:MOST]


def main():
    since = sys.argv[sys.argv.index("--since") + 1] if "--since" in sys.argv else None
    found = urls(since)
    print(f"IndexNow: {len(found)} page(s)")
    print("\n".join(found[:50]))
    if not found or "--dry-run" in sys.argv:
        return
    body = json.dumps({"host": "ditoman.com", "key": KEY, "keyLocation": f"{BASE}{KEY}.txt", "urlList": found}).encode()
    req = urllib.request.Request(API, body, {"Content-Type": "application/json; charset=utf-8"})
    with urllib.request.urlopen(req, timeout=30) as r:
        print("IndexNow answered", r.status)


if __name__ == "__main__":
    try:
        main()
    except Exception as e:   # a failed ping must never stop a publish
        print(f"::warning title=IndexNow::not sent ({type(e).__name__}: {e})")
