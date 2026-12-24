#!/usr/bin/env python3
"""Put the article ai-bill-january-2027 on a fresh checkout of main (content only, no template or script is touched).

    python3 apply.py <repo> site       copy the article files and add its entries to the site's lists
    python3 apply.py <repo> telegram   add telegram/ai-bill-january-2027.md (only after the page is live)
    python3 apply.py <repo> check      list what differs from HEAD; fails if anything outside the article changed

It works on whatever main looks like now: the shared lists are edited by adding one entry, never replaced,
so nothing another session published is lost. Running it twice changes nothing.
"""
import json
import pathlib
import re
import shutil
import subprocess
import sys

S = "ai-bill-january-2027"
HERE = pathlib.Path(__file__).resolve().parent
PAY = HERE / "payload"
DAY, DAY_FA, DAY_EN = "2026-12-25", "۴ دی ۱۴۰۵", "25 Dec 2026"
OWN = [f"{S}.html", f"{S}.en.html", f"pdf/{S}.pdf", f"data/series/standalone/{S}/", f"editorial/{S}/", f"social/{S}/", f"telegram/{S}.md"]
SHARED = ["classic.html", "classic.en.html", "coordination/CHANGELOG.md", "data/editorial.json", "data/links.json", "data/photos.json",
          "data/tags-assigned.json", "pdf/index.json", "search-index.json", "sitemap.xml"]


def read(p):
    return p.read_text(encoding="utf-8")


def write(p, t):
    p.write_text(t, encoding="utf-8")


def entry(obj, pad):
    """json text of one entry, indented like the file it goes into (one more level than its key)."""
    return json.dumps(obj, ensure_ascii=False, indent=1).replace("\n", "\n" + pad)


def copy_files(root):
    for d in (f"data/series/standalone/{S}", f"editorial/{S}", f"social/{S}"):
        shutil.copytree(PAY / d, root / d, dirs_exist_ok=True)
    shutil.copy2(PAY / "pdf" / f"{S}.pdf", root / "pdf" / f"{S}.pdf")
    for n in (f"{S}.html", f"{S}.en.html"):
        if (PAY / "pages" / n).exists():
            shutil.copy2(PAY / "pages" / n, root / n)


def lists(root):
    key = f'"{S}"'
    # front of data/editorial.json
    p = root / "data/editorial.json"; t = read(p)
    if key not in t:
        assert t.startswith("{\n "), "editorial.json layout changed"
        write(p, "{\n " + key + ": " + entry(json.loads(read(PAY / "editorial-entry.json")), " ") + ",\n" + t[2:])
    # end of data/photos.json
    p = root / "data/photos.json"; t = read(p)
    if key not in t:
        body = t.rstrip(); tail = t[len(body):]
        assert body.endswith("\n }\n}"), "photos.json layout changed"
        write(p, body[:-2] + ",\n " + key + ": " + entry(json.loads(read(PAY / "photos-entry.json")), " ") + "\n}" + tail)
    # link terms: first in "topics"
    p = root / "data/links.json"; t = read(p)
    if key not in t:
        a = '"topics": {\n'; assert t.count(a) == 1, "links.json layout changed"
        terms = {"fa": ["جریان نقد آزاد", "بازده اوراق ده‌ساله", "خرج هوش مصنوعی"], "en": ["free cash flow", "ten-year yield", "AI spending"]}
        write(p, t.replace(a, a + "  " + key + ": " + entry(terms, "  ") + ",\n", 1))
    # topic tags, in the file's own order (by page name)
    p = root / "data/tags-assigned.json"; t = read(p); name = f'"{S}.html"'
    if name not in t:
        tags = json.loads(read(PAY / "tags-entry.json"))
        block = name + ": [\n" + ",\n".join(json.dumps(x) for x in tags) + "\n],\n"
        keys = [(m.group(1), m.start()) for m in re.finditer(r'^"([^"]+\.html)": \[', t, re.M)]
        at = next((pos for k, pos in keys if k > f"{S}.html"), None)
        assert at is not None, "tags-assigned.json layout changed"
        write(p, t[:at] + block + t[at:])
    # list of PDFs behind the download button
    p = root / "pdf/index.json"; j = json.loads(read(p))
    if S not in j:
        write(p, json.dumps(sorted(set(j) | {S}), ensure_ascii=False, indent=1) + "\n")
    # sitemap: two lines, in address order
    p = root / "sitemap.xml"; t = read(p)
    if f"/{S}.html" not in t:
        rows = t.split("\n")
        new = [f"  <url><loc>https://ditoman.com/{S}{x}.html</loc><lastmod>{DAY}</lastmod></url>" for x in (".en", "")]
        at = next((i for i, r in enumerate(rows) if (m := re.search(r"<loc>https://ditoman\.com/([^<]+)</loc>", r)) and "/" not in m.group(1) and m.group(1) > f"{S}.html"), None)
        assert at is not None, "sitemap.xml layout changed"
        write(p, "\n".join(rows[:at] + new + rows[at:]))
    # site search
    p = root / "search-index.json"; j = json.loads(read(p))
    if not any(x.get("u") == f"{S}.html" for x in j):
        j.insert(0, json.loads(read(PAY / "search-entry.json")))
        write(p, json.dumps(j, ensure_ascii=False, separators=(",", ":")))


def cards(root):
    m = json.loads(read(PAY / "data/series/standalone" / S / "meta.json"))
    e = lambda x: x.replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;")
    b = f"editorial/{S}/16x9"

    def img(lang, alt):
        return (f'<img loading="lazy" lang="{lang}" src="{b}-800.webp" srcset="{b}-400.webp 400w, {b}-800.webp 800w, {b}-1600.webp 1600w" '
                f'sizes="(max-width: 600px) 84px, 112px" width="800" height="450" alt="{e(alt)}">')

    for name, en in (("classic.html", False), ("classic.en.html", True)):
        p = root / name; t = read(p); href = f"{S}.en.html" if en else f"{S}.html"
        if f'href="{href}"' in t:
            continue
        a = '        <div class="co-grid story-grid">\n'
        assert t.count(a) == 1, f"{name} layout changed"
        card = [f'          <a class="co-card" data-kicker="اقتصاد و بازار | ECONOMY &amp; MARKETS" href="{href}">',
                f'            <div class="co-art">{img("fa", m["alt_fa"])}{img("en", m["alt_en"])}</div>',
                '            <div class="co-body">',
                '              <span class="co-cat cat-markets"><span lang="fa">اقتصاد و بازار</span><span lang="en">Economy &amp; markets</span></span>',
                f'              <h3>{e(m["title_en"])}</h3>' if en else f'              <h3>{e(m["title_en"])} <span lang="fa">{e(m["title_fa"])}</span></h3>',
                f'              <span class="co-time"><span lang="en">{DAY_EN}</span></span>' if en else f'              <span class="co-time"><span lang="fa">{DAY_FA}</span><span lang="en">{DAY_EN}</span></span>',
                f'              <p>{e(m["desc_en"])}</p>']
        if not en:
            card.append(f'              <p class="co-fa" lang="fa">{e(m["desc_fa"])}</p>')
        card += ['            </div>', '          </a>', '']
        write(p, t.replace(a, a + "\n".join(card), 1))


def changelog(root):
    p = root / "coordination/CHANGELOG.md"; t = read(p)
    if f"`{S}`" in t:
        return
    new = read(PAY / "changelog-entry.md").strip() + "\n\n"
    i = t.index("## FREEZE"); at = t.index("\n### ", i) + 1
    write(p, t[:at] + new + t[at:])


def check(root):
    out = subprocess.run(["git", "status", "--porcelain", "--untracked-files=all"], cwd=root, capture_output=True, text=True, check=True).stdout
    names = [x[3:].strip('"') for x in out.splitlines()]
    bad = [n for n in names if n not in SHARED and not any(n == o or (o.endswith("/") and n.startswith(o)) for o in OWN)]
    for n in names:
        print("  ", n)
    if bad:
        raise SystemExit("STOP: files outside the article changed: " + ", ".join(bad[:10]))
    for n in ("data/editorial.json", "data/photos.json", "data/links.json", "data/tags-assigned.json", "pdf/index.json", "search-index.json"):
        json.loads(read(root / n))
    num = subprocess.run(["git", "diff", "--numstat"], cwd=root, capture_output=True, text=True, check=True).stdout
    for line in num.splitlines():
        a, d, n = line.split("\t")
        if n in SHARED and n != "search-index.json" and d not in ("0", "1", "2"):
            raise SystemExit(f"STOP: {n} lost {d} lines")
    print("OK:", len(names), "files, all part of the article")


if __name__ == "__main__":
    root = pathlib.Path(sys.argv[1]).resolve(); what = sys.argv[2]
    if what == "site":
        copy_files(root); lists(root); cards(root); changelog(root); check(root)
    elif what == "telegram":
        assert (root / f"{S}.html").exists(), "the page is not on main yet: publish the site first"
        shutil.copy2(PAY / "telegram" / f"{S}.md", root / "telegram" / f"{S}.md"); check(root)
    elif what == "check":
        check(root)
    else:
        raise SystemExit(__doc__)
