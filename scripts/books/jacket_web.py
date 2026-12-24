#!/usr/bin/env python3
"""A light WebP copy of every book jacket, ready for the day pages show jackets (manager, 23 Dec 2026).

assets/books/<slug>.jpg stays the original for the banner builder. The copy is assets/books/web/<slug>.webp:
480 pixels wide at most (a jacket shown up to 240 CSS pixels wide stays sharp on a phone), never larger than the original.

A page that shows a jacket names assets/books/web/<slug>.webp; the next Search upkeep run (scripts/pages_trim.py) then
publishes that file. Until a page does, none of assets/books is on the site.

  python3 scripts/books/jacket_web.py          make the missing copies, and those older than a changed jacket
  python3 scripts/books/jacket_web.py --check  only count them

Only jackets reviewed by eye (data/books/covers.json) get a copy. The nightly media run calls this. Needs pillow.
"""
import hashlib, io, json, pathlib, sys
from concurrent.futures import ProcessPoolExecutor

ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
SRC, OUT = ROOT / "assets" / "books", ROOT / "assets" / "books" / "web"
STATE = ROOT / "scripts" / "books" / "jacket-web.json"
WIDTH, QUALITY = 480, 80


def make(slug):
    from PIL import Image
    data = (SRC / f"{slug}.jpg").read_bytes()
    im = Image.open(io.BytesIO(data)).convert("RGB")
    if im.width > WIDTH:
        im = im.resize((WIDTH, round(im.height * WIDTH / im.width)), Image.LANCZOS)
    im.save(OUT / f"{slug}.webp", "WEBP", quality=QUALITY, method=6)
    return slug, hashlib.sha256(data).hexdigest()[:16], im.width, im.height


def main():
    covers = json.loads((ROOT / "data" / "books" / "covers.json").read_text(encoding="utf-8"))
    state = json.loads(STATE.read_text(encoding="utf-8")) if STATE.exists() else {}
    todo = []
    for slug, c in sorted(covers.items()):
        src = SRC / f"{slug}.jpg"
        if c.get("reviewed") and src.exists() and not ((OUT / f"{slug}.webp").exists() and
                state.get(slug, {}).get("sha") == hashlib.sha256(src.read_bytes()).hexdigest()[:16]):
            todo.append(slug)
    if "--check" in sys.argv:
        print(f"jackets: {len(todo)} light copies to make")
        return
    OUT.mkdir(parents=True, exist_ok=True)
    with ProcessPoolExecutor() as ex:
        for slug, sha, w, h in ex.map(make, todo, chunksize=8):
            state[slug] = {"sha": sha, "w": w, "h": h}
    if todo:
        STATE.write_text(json.dumps(dict(sorted(state.items())), indent=0) + "\n", encoding="utf-8")
    size = sum(p.stat().st_size for p in OUT.glob("*.webp"))
    print(f"jackets: {len(todo)} light copies made, {len(state)} in all, {size / 1e6:.1f} MB (not published until a page names them)")


if __name__ == "__main__":
    main()
