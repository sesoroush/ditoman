#!/usr/bin/env python3
"""Make small copies of each story cover for the homepage cards.

social/<slug>/post.webp (or 1-cover.webp / ig1.webp), often 1-2 MB, gets two siblings:
  thumb.webp  240 px, for the compact story cards
  card.webp   900 px, for the featured report card
A wide lead picture, site-16x9.webp or en-site-16x9.webp (sometimes 1.5 MB), gets
  site-16x9-800.webp and site-16x9-1600.webp (en- likewise), which the homepage lead offers by screen width.
Then light_pictures.py writes the light copies that phones get.
Existing copies are only rebuilt when post.webp is newer, and not when it is only a lighter copy of the same picture
(media_slim.py): after a checkout every file looks new. Run from the repo root.
"""
from pathlib import Path
from PIL import Image
import light_pictures
from image_quality import valid
from media_slim import slimmed

ROOT = Path(__file__).resolve().parent.parent
SIZES = {"thumb.webp": (240, 78), "card.webp": (900, 80)}

COVERS = ("post.webp", "1-cover.webp", "ig1.webp")  # first one found in each folder is the cover


def covers():
    for folder in sorted(p for p in (ROOT / "social").iterdir() if p.is_dir()):
        for name in COVERS:
            if (folder / name).exists():
                yield folder / name
                break


made = 0
for post in covers():
    for name, (width, quality) in SIZES.items():
        out = post.with_name(name)
        if out.exists() and (out.stat().st_mtime >= post.stat().st_mtime or slimmed(post)):
            continue
        with Image.open(post) as im:
            im = im.convert("RGB")
            h = round(im.height * width / im.width)
            im.resize((width, h), Image.LANCZOS).save(out, "WEBP", quality=quality, method=6)
        made += 1
WIDE = {"-800.webp": (800, 80), "-1600.webp": (1600, 80)}
for wide in sorted((ROOT / "social").glob("*/*site-16x9.webp")):
    if not valid(str(wide.relative_to(ROOT)), "wide"):   # the homepage does not use a wide picture that fails the check
        continue
    for suffix, (width, quality) in WIDE.items():
        out = wide.with_name(wide.stem + suffix)
        if out.exists() and (out.stat().st_mtime >= wide.stat().st_mtime or slimmed(wide)):
            continue
        with Image.open(wide) as im:
            im = im.convert("RGB")
            if im.width > width:
                im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
            im.save(out, "WEBP", quality=quality, method=6)
        made += 1

made += light_pictures.make()   # the light copies that phones get
print(f"{made} images written")
