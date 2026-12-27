#!/usr/bin/env python3
"""Put the current Ditoman logo on a book banner that was drawn before the logo changed (final Persian logo, 26 Dec 2026).

Every banner of template v2 (cover_v2.py) has the same dark top bar: field label, logo, address. That bar is kept ready in
brand/book-top.png (1600 x 104, cut from a fresh cover_v2.py banner); it replaces the bar of social/<slug>/post.png, and
post.webp and card.webp are made again from it. Everything under the bar stays pixel for pixel. A banner in another
template, or one that already has the current logo, is left alone. publish.py calls this for the book it is about to send.

  python3 scripts/books/logo_stamp.py <slug> [<slug> ...]
"""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
TOP = ROOT / "brand" / "book-top.png"


def stamp(slug):
    from PIL import Image, ImageChops
    d = ROOT / "social" / slug
    top, im = Image.open(TOP).convert("RGB"), Image.open(d / "post.png").convert("RGB")
    if im.size != (1600, 900):
        return "other template, left alone"
    bar = im.crop((0, 0, 1600, top.height))
    diff = ImageChops.difference(bar, top).convert("L").point(lambda v: 255 if v > 40 else 0)
    box = diff.getbbox()
    if box is None:
        return "already has the current logo"
    if box[0] < 560 or box[2] > 1040:            # the label and the address must be the same: only the logo may differ
        return "other template, left alone"
    im.paste(top, (0, 0))
    im.save(d / "post.png", optimize=True)
    sys.path.append(str(ROOT / "scripts"))
    import media_slim
    im.save(d / "post.webp", "WEBP", quality=90, method=6)
    media_slim.fit(d / "post.webp", im)
    im.resize((1200, 675), Image.LANCZOS).save(d / "card.webp", "WEBP", quality=82, method=6)
    return "logo renewed"


if __name__ == "__main__":
    for s in sys.argv[1:]:
        print(s, stamp(s))
