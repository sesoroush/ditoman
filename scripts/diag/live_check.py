#!/usr/bin/env python3
"""Live check of ditoman.com from a GitHub runner (Issue #11, 4 Dec 2026): every picture the homepages and the newest
reports ask for must answer 200, and http:// must lead to https://. Prints a Markdown report; exit 1 on any failure."""
import re, sys, urllib.request, urllib.error, html

BASE = "https://ditoman.com/"
PAGES = sys.argv[1:] or ["", "index.en.html", "index.de.html", "index.ar.html",
                         "bitcoin-50k-trust-or-new-era.html", "xdrive-personalized-cancer-treatment.html", "markets.html", "technology.html",
                         "learn.html", "lesson31.html", "lesson50.en.html", "companies.html", "iran-khodro.html",
                         "culture.html", "art-works.html", "art-artists.en.html", "art-museums.html", "artwork-w331-ardabil-carpet.html", "artist-a178-kayhan-kalhor.en.html"]

def get(url, method="GET"):
    req = urllib.request.Request(url, method=method, headers={"User-Agent": "DitomanLiveCheck/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, r.geturl(), (r.read() if method == "GET" else b""), dict(r.headers)
    except urllib.error.HTTPError as e:
        return e.code, url, b"", {}
    except Exception as e:
        return 0, url, str(e).encode(), {}

fails, lines = [], ["## Live check, ditoman.com", ""]
st, final, _, hdr = get("http://ditoman.com/")
lines.append(f"- http://ditoman.com/ -> {st} {final} ({'HTTPS' if final.startswith('https://') else 'NOT redirected to HTTPS'})")
if not final.startswith("https://"):
    fails.append("http does not redirect to https")
st, _, _, hdr = get(BASE)
lines.append(f"- https://ditoman.com/ -> {st}; Strict-Transport-Security: {hdr.get('Strict-Transport-Security', 'none')}")
seen = {}
for p in PAGES:
    st, _, body, _ = get(BASE + p)
    src = body.decode("utf-8", "ignore")
    refs = set(re.findall(r'<img\b[^>]*\bsrc="([^"]+)"', src))
    for ss in re.findall(r'\bsrcset="([^"]+)"', src):
        refs.update(x.strip().split(" ")[0] for x in ss.split(","))
    for m in re.findall(r'<meta property="og:image" content="([^"]+)"', src):
        refs.add(m)
    bad = []
    for u in sorted(refs):
        u = html.unescape(u)
        if u.startswith("data:"):
            continue
        full = u if u.startswith("http") else BASE + u.lstrip("/")
        if full not in seen:
            seen[full] = get(full, "HEAD")[0]
        if seen[full] != 200:
            bad.append(f"{seen[full]} {full}")
    og = re.search(r'<meta property="og:image" content="([^"]+)"', src)
    lines.append(f"- /{p} -> {st}; pictures {len(refs)}, failing {len(bad)}; og:image {og.group(1) if og else 'none'}")
    lines += [f"  - {b}" for b in bad]
    fails += bad
    if st != 200:
        fails.append(f"/{p} {st}")
lines += ["", f"Pictures checked: {len(seen)}. Failures: {len(fails)}."]
print("\n".join(lines))
sys.exit(1 if fails else 0)
