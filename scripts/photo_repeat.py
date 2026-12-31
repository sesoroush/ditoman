#!/usr/bin/env python3
"""No report photo goes to the channel twice (management's order, 31 Dec 2026).

publish_check.py --gate asks repeats(<post file>) before a post is sent. A post is stopped when its picture is the
picture of an earlier report post: the same source page in data/photos.json, or the same photograph by eye (a small
fingerprint of the picture, so another crop, size or file format of one photo still counts as that photo).

Looked at: posts whose picture is social/<slug>/... Not looked at: the fixed cards (press, world, calendar, prices,
books), «شرکت روز / درس روز» (social/pick-...), which shows the page's own photo on purpose, and a new post of the same page.

  python3 scripts/photo_repeat.py telegram/<file>.md ...    print what each post repeats (exit 1 if any does)
  python3 scripts/photo_repeat.py --all                     every report post that repeats an earlier one
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
NEAR = 10         # of 128 bits. Measured on 179 report pictures (31 Dec): crops of one photo 0-5, two different photos 30 or more
COVER = re.compile(r"^social/(?!pick-|book-)([^/]+)/[^/]+\.(?:jpg|jpeg|png|webp)$")


def picture(md):
    first = md.read_text(encoding="utf-8", errors="ignore").split("\n", 1)[0]
    m = re.match(r"^images?:\s*([^,\s]+)", first)
    c = COVER.match(m.group(1)) if m else None
    if not c or (ROOT / "scripts/books/data" / c.group(1)).is_dir():
        return None, None
    return c.group(1), m.group(1)


def sources():
    try:
        d = json.loads((ROOT / "data/photos.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    return {s: x["source"].split("?")[0].split("#")[0] for s, x in d.items()
            if isinstance(x, dict) and str(x.get("source", "")).startswith("http")}


def fingerprint(rel):
    from PIL import Image
    im = Image.open(ROOT / rel).convert("L")
    a, b = im.resize((9, 8)).tobytes(), im.resize((8, 9)).tobytes()
    bits = [a[r * 9 + c] > a[r * 9 + c + 1] for r in range(8) for c in range(8)]
    return bits + [b[r * 8 + c] > b[(r + 1) * 8 + c] for r in range(8) for c in range(8)]


def repeats(md, earlier, cache={}):
    """[(earlier post, reason)] for the post file md, looked for in the earlier post files."""
    slug, rel = picture(md)
    if not slug:
        return []
    src = sources()

    def look(r):
        if r not in cache:
            try:
                cache[r] = fingerprint(r)
            except ImportError:
                raise
            except Exception:
                cache[r] = None
        return cache[r]
    try:
        mine = look(rel)
    except ImportError:
        print("::warning::No Pillow: repeated photos are looked for by their source address only.")
        mine = None
    out = []
    for p in earlier:
        s, r = picture(p)
        if not s or s == slug:
            continue
        if src.get(slug) and src.get(slug) == src.get(s):
            out.append((p.name, "same source"))
        elif mine:
            other = look(r)
            if other and sum(x != y for x, y in zip(mine, other)) <= NEAR:
                out.append((p.name, "same photograph"))
    return out


if __name__ == "__main__":
    sys.path.insert(0, str(ROOT / "scripts"))
    from publish_check import posts
    every = posts()
    names = sys.argv[1:]
    todo = every if names == ["--all"] else [ROOT / n for n in names]
    bad = 0
    for md in todo:
        old = every[:every.index(md)] if md in every else every
        for name, why in repeats(md, old):
            bad += 1
            print(f"{md.name}: {why} as {name}")
    print(f"{len(todo)} post(s) looked at, {bad} repeat(s).")
    sys.exit(1 if bad else 0)
