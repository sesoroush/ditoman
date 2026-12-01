#!/usr/bin/env python3
"""Review the jacket candidates that .github/workflows/book-jacket-candidates.yml downloaded.

  python3 scripts/books/jackets.py sheet               one contact sheet per book in /tmp/jackets/<slug>.jpg: LOOK at each
                                                       with the Read tool; every image is labelled with its file name
  python3 scripts/books/jackets.py use <slug> <file>   that candidate becomes assets/books/<slug>.jpg, marked reviewed
  python3 scripts/books/jackets.py none <slug> [isbn...] no candidate is right: forget them; optional ISBNs to try next time
  python3 scripts/books/jackets.py clean               remove the candidates folder and the handled entries of
                                                       data/books/jacket-candidates.json (run after the use/none calls)

Only use an image that is clearly the cover of THIS book (title and author readable, not another book, not an
audiobook square, not a placeholder). A book without a reviewed jacket is never prepared or posted.
"""
import json, shutil, sys, pathlib

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from common import COVERS, ROOT, load, save  # noqa: E402

from PIL import Image, ImageDraw

CANDS = ROOT / "assets" / "books" / "candidates"
LIST = ROOT / "data" / "books" / "jacket-candidates.json"


def index():
    p = CANDS / "index.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}


def main():
    cmd, args = (sys.argv[1] if len(sys.argv) > 1 else ""), sys.argv[2:]
    if cmd == "sheet":
        out = pathlib.Path("/tmp/jackets")
        out.mkdir(exist_ok=True)
        for slug, items in index().items():
            if not items:
                print(f"{slug}: no candidates")
                continue
            W, H = 200, 300
            sheet = Image.new("RGB", (W * min(len(items), 6), (H + 22) * ((len(items) + 5) // 6)), (40, 40, 40))
            d = ImageDraw.Draw(sheet)
            for i, it in enumerate(items):
                im = Image.open(CANDS / slug / it["file"]).convert("RGB")
                im.thumbnail((W - 6, H))
                x, y = (i % 6) * W, (i // 6) * (H + 22)
                sheet.paste(im, (x, y))
                d.text((x + 3, y + H + 4), f"{it['file']} {it['w']}x{it['h']}", fill=(255, 255, 0))
            sheet.save(out / f"{slug}.jpg", quality=85)
            print(out / f"{slug}.jpg")
    elif cmd == "use" and len(args) == 2:
        slug, f = args
        it = next(x for x in index()[slug] if x["file"] == f)
        im = Image.open(CANDS / slug / f).convert("RGB")
        if im.height > 1400:
            im = im.resize((round(im.width * 1400 / im.height), 1400), Image.LANCZOS)
        im.save(ROOT / "assets" / "books" / f"{slug}.jpg", "JPEG", quality=92)
        cv = load(COVERS, {})
        cv[slug] = {"source": "web", "url": it["url"], "w": im.width, "h": im.height, "reviewed": True, "note": "checked by eye"}
        save(COVERS, cv)
        lst = load(LIST, {})
        lst.pop(slug, None)
        save(LIST, lst)
        print(f"{slug}: {f} ({im.width}x{im.height})")
    elif cmd == "none" and args:
        slug, isbns = args[0], args[1:]
        lst = load(LIST, {})
        if isbns:
            lst[slug] = {"isbns": isbns}
        else:
            lst.pop(slug, None)
            cv = load(COVERS, {})
            cv[slug] = {**cv.get(slug, {}), "needs_manual": True}
            save(COVERS, cv)
        save(LIST, lst)
    elif cmd == "clean":
        shutil.rmtree(CANDS, ignore_errors=True)
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
