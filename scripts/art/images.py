#!/usr/bin/env python3
"""Turn the fetched art images (assets/art/<id>.jpg) into the files pages use: assets/art/<id>.webp, at most 1600 px wide.

The .jpg originals are removed afterwards; their licence and source stay in data/art-culture/media.json.
"""
import pathlib
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
import sys
sys.path.append(str(ROOT / "scripts"))
import media_slim  # noqa: E402
ART = ROOT / "assets" / "art"


def main():
    n = 0
    for src in sorted(ART.glob("*.jpg")):
        im = Image.open(src).convert("RGB")
        if im.width > 1600:
            im = im.resize((1600, round(im.height * 1600 / im.width)), Image.LANCZOS)
        im.save(ART / (src.stem + ".webp"), "WEBP", quality=82, method=6); media_slim.fit(ART / (src.stem + ".webp"), im)
        src.unlink()
        n += 1
    print(n, "images converted")


if __name__ == "__main__":
    main()
