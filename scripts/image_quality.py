"""Fail-closed quality guard for editorial raster covers (not logos/icons).
A passing technical test is necessary, not proof of editorial or visual quality.
"""
from functools import lru_cache
from pathlib import Path
import sys
import subprocess

ROOT = Path(__file__).resolve().parent.parent

@lru_cache(maxsize=4096)
def problem(path, role="cover"):
    try:
        p = (ROOT / path).resolve()
        p.relative_to(ROOT)
        if not p.is_file():
            return "missing file"
        if p.suffix.lower() not in {".webp", ".png", ".jpg", ".jpeg"}:
            return "unsupported raster format"
        from PIL import Image, ImageStat
        with Image.open(p) as im:
            w, h = im.size
            if im.format not in {"WEBP", "PNG", "JPEG"}:
                return "unsupported decoded format"
            if w * h > 30000000:
                return "oversized image"
            im.verify()
        with Image.open(p) as im:
            im.load()
            if role == "thumb":
                if w < 200 or h < 112 or p.stat().st_size < 1500:
                    return f"thumbnail too small: {w}x{h}"
            else:
                if w < 800 or h < 450:
                    return f"cover resolution too low: {w}x{h}"
                if p.stat().st_size < 8000:
                    return f"cover unusually compressed: {p.stat().st_size} bytes"
                if role == "wide" and (abs(w / h - 16 / 9) > 0.035 or w < 1200 or h < 675):
                    return f"wide cover must be at least 1200x675, 16:9: {w}x{h}"
                if role == "square" and (abs(w / h - 1) > 0.02 or min(w,h) < 900):
                    return f"social cover must be square and >=900 px: {w}x{h}"
            sample = im.convert("L")
            sample.thumbnail((256,256))
            if ImageStat.Stat(sample).stddev[0] < 4:
                return "blank or almost uniform image"
        return None
    except Exception as exc:
        return f"image not validated: {type(exc).__name__}"

def valid(path, role="cover"):
    return bool(path) and problem(path, role) is None

def _size(p):
    from PIL import Image
    with Image.open(p) as im:
        return im.size

def changed(base):
    paths = subprocess.check_output(["git","diff","--name-only","--diff-filter=AM",base,"HEAD","--","social","editorial","photos"],cwd=ROOT,text=True).splitlines()
    errors = []
    for path in paths:
        name = Path(path).name
        if name in {"site-16x9.webp","en-site-16x9.webp"}:
            role = "wide"
        elif name in {"card.webp","post.webp"} and Path(path).parent.name.startswith("book-") and (ROOT / path).with_name("post.png").exists() \
                and _size((ROOT / path).with_name("post.png")) == (1600, 900):
            role = "wide"        # book banners, template v2 (cover_v2.py): 1600x900 and 1200x675
        elif name in {"card.webp","en-card.webp","tg.png","tg.webp","post.webp"}:
            role = "square"
        elif name in {"16x9-800.webp","16x9-1600.webp","og.jpg","photo-800.webp","photo-1600.webp"}:
            role = "cover"
        else:
            continue
        error = problem(path,role)
        if error:
            errors.append(f"{path}: {error}")
    return errors

if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: python scripts/image_quality.py BASE_COMMIT")
    errors = changed(sys.argv[1])
    for error in errors:
        print(error)
    if errors:
        raise SystemExit(1)
    print("Changed editorial covers passed technical quality checks; visual review still required.")
