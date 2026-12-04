#!/usr/bin/env python3
"""Brand file bank (Final Master Instruction V4.0, 4 Dec 2026).

Run by hand (Pillow, numpy, scipy, opencv). Reads the files the owner supplied in brand/source/ and writes everything the
site uses to brand/logo/, brand/web/, brand/svg/ and the icon files in the site root.

The two wordmarks are the approved ones. Nothing is redrawn except two things the master instruction asks for on the Persian
logo (V2, "gap + line"): a thin black gap around the ring, and the baseline stroke of the letters carried to the ring.

    Persian  fa-v2-master-hires-white.png   the owner's hi-res logo (white on black); V2 is built from it
    English  en-lockup-master.png           the approved serif wordmark; its round O is the geometric T emblem, redrawn as line
                                             art from emblem-neon-1536.png (the same drawing, thin white lines)

Every logo is made in three states from the same layers (letters, ring + lines, disc):
    -dark    white letters, ring and lines; the disc black      (white on black)
    -light   black letters, ring and lines; the disc transparent (black on white or cream, print)
    -live    white; the disc transparent: the header puts the living sky behind it (scripts/build_front.py, menu.js)
brand/web/geometry.json holds where the disc sits inside each logo, in percent, so the sky can be placed behind it.
brand/svg/ holds vector traces of the same layers (traced from the approved rasters: validate before print production).
"""
import json
from pathlib import Path

import cv2
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "brand" / "source"
LOGO = ROOT / "brand" / "logo"
WEB = ROOT / "brand" / "web"
SVG = ROOT / "brand" / "svg"
INK = np.array([10, 17, 18], np.float32)        # the ink of the black-letter logos
WHITE = np.array([255, 255, 255], np.float32)
BLACK_DISC = np.array([0, 0, 0], np.float32)

# Persian master geometry (measured on brand/source/fa-v2-master-hires-white.png, 4 Dec 2026): centre, outer and inner ring radius
FA_CX, FA_CY, FA_RO, FA_RI = 1151.3, 352.0, 160.1, 133.9
FA_GAP = 14            # the black gap between the ring and the letters (V2)
FA_LINE = (357, 424)   # rows of the baseline stroke of the letters (the tail of the "ت"), carried to the ring on both sides (V2)
WEB_HEIGHTS = {"fa": (42, 84, 126), "en": (36, 72, 108)}


def smooth(a, lo, hi):
    t = np.clip((a - lo) / (hi - lo), 0, 1)
    return t * t * (3 - 2 * t)


def find_disc4(rgb):
    """Centre, black-disc radius and neon-ring radius of the emblem in an English master (the neon ring is the cyan part)."""
    R, G, B = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    cy = (G - R > 45) & (B - R > 35) & (G > 90)
    lab, n = ndi.label(ndi.binary_dilation(cy, iterations=3))
    sizes = ndi.sum(cy, lab, range(1, n + 1))
    k = int(np.argmax(sizes)) + 1
    ys, xs = np.where((lab == k) & cy)
    cx, cyy = (xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2
    ring = (xs.max() - xs.min() + ys.max() - ys.min()) / 4
    H, W = rgb.shape[:2]
    yy, xx = np.mgrid[0:H, 0:W]
    d = np.hypot(xx - cx, yy - cyy)
    L = rgb.mean(2)
    r = ring
    while r < ring * 1.5:
        band = (d >= r) & (d < r + 1.5)
        if (L[band] < 200).mean() < 0.9:
            break
        r += 1
    return cx, cyy, r, ring


def clean(a):
    return np.where(a < 0.12, 0, a)


# ---------------------------------------------------------------- Persian V2
def persian_layers():
    M = np.array(Image.open(SRC / "fa-v2-master-hires-white.png").convert("L")).astype(np.float32) / 255
    H, W = M.shape
    yy, xx = np.mgrid[0:H, 0:W]
    D = np.hypot(xx - FA_CX, yy - FA_CY)
    emb = np.clip((FA_RO + 1.5 - D) / 1.2 + 0.5, 0, 1)         # the emblem (ring + lines), soft edge
    ink = M * emb
    letters = M * (1 - emb)
    letters *= np.clip((D - (FA_RO + FA_GAP)) / 1.2 + 0.5, 0, 1)   # V2: a thin gap all around the ring
    y0, y1 = FA_LINE                                             # V2: the line. The stroke of the letters reaches the ring on both sides
    for sign, extra in ((+1, 60), (-1, 34)):
        xa, xb = sorted((int(FA_CX + sign * 140), int(FA_CX + sign * (FA_RO + FA_GAP + extra))))
        letters[y0:y1 + 1, xa:xb] = 1.0
    letters, ink = clean(letters), clean(ink)
    return letters, ink, FA_CX, FA_CY, FA_RI + 3.0           # last: the radius of the disc that the sky fills (a little under the ring)


# ---------------------------------------------------------------- English
def english_layers():
    rgb = np.array(Image.open(SRC / "en-lockup-master.png").convert("RGB")).astype(np.float32)[:470]   # letters and emblem; the tagline is below
    cx, cy, rd, ring = find_disc4(rgb)
    H, W = rgb.shape[:2]
    yy, xx = np.mgrid[0:H, 0:W]
    D = np.hypot(xx - cx, yy - cy)
    L = rgb.mean(2)
    a = np.clip((248 - L) / (248 - float(INK.mean())), 0, 1)
    a = np.clip((a - 0.04) / 0.92, 0, 1)
    letters = a * np.clip((D - (rd + 5.0)) / 1.2 + 0.5, 0, 1)    # the letters only: the black disc of the master covers the rest
    # the emblem as crisp line art: the same drawing, taken from the owner's hi-res Persian master (its lines inside the disc),
    # scaled to the English O and closed by a thin ring of the same stroke. Nothing is redrawn.
    fa = np.array(Image.open(SRC / "fa-v2-master-hires-white.png").convert("L")).astype(np.float32) / 255
    fyy, fxx = np.mgrid[0:fa.shape[0], 0:fa.shape[1]]
    inner = fa * np.clip((FA_RI + 0.5 - np.hypot(fxx - FA_CX, fyy - FA_CY)) / 1.2 + 0.5, 0, 1)
    ring_c = ring * 0.953                                      # ring = outer glow extent of the master's neon ring; the line is at 0.953
    stroke = 6.0                                               # px at master scale (the thin ring of the English emblem)
    s = (ring_c - stroke / 2) / FA_RI
    r = int(FA_RI) + 3
    crop = inner[int(FA_CY) - r:int(FA_CY) + r + 1, int(round(FA_CX)) - r:int(round(FA_CX)) + r + 1]
    side = int(round((2 * r + 1) * s))
    small = np.array(Image.fromarray((crop * 255).astype("uint8")).resize((side, side), Image.LANCZOS)).astype(np.float32) / 255
    ink = np.zeros((H, W), np.float32)
    ox, oy = int(round(cx - side / 2)), int(round(cy - side / 2))
    ya, xa = max(oy, 0), max(ox, 0)
    yb, xb = min(oy + side, H), min(ox + side, W)
    ink[ya:yb, xa:xb] = small[ya - oy:yb - oy, xa - ox:xb - ox]
    ink = np.maximum(ink, np.clip(stroke / 2 + 0.6 - np.abs(D - ring_c), 0, 1))
    return clean(letters), clean(ink), cx, cy, ring_c - stroke / 2 + 1.0


# ---------------------------------------------------------------- compositing
def tint(mask, rgb):
    out = np.zeros(mask.shape + (4,), np.float32)
    out[..., :3] = rgb
    out[..., 3] = mask * 255
    return out


def over(base, top):
    """Alpha-composite two RGBA float arrays (0..255)."""
    ta, ba = top[..., 3:] / 255, base[..., 3:] / 255
    oa = ta + ba * (1 - ta)
    rgb = np.where(oa > 0, (top[..., :3] * ta + base[..., :3] * ba * (1 - ta)) / np.maximum(oa, 1e-6), 0)
    return np.concatenate([rgb, oa * 255], -1)


def states(letters, ink, cx, cy, rdisc):
    H, W = letters.shape
    yy, xx = np.mgrid[0:H, 0:W]
    disc = np.clip((rdisc - np.hypot(xx - cx, yy - cy)) / 1.2 + 0.5, 0, 1)
    dark = over(over(tint(disc, BLACK_DISC), tint(letters, WHITE)), tint(ink, WHITE))
    live = over(tint(letters, WHITE), tint(ink, WHITE))
    light = over(tint(letters, INK), tint(ink, INK))
    return {"dark": dark, "light": light, "live": live}


def bbox(letters, ink, pad=4):
    m = np.maximum(letters, ink) > 0.04
    ys, xs = np.where(m)
    return max(xs.min() - pad, 0), max(ys.min() - pad, 0), xs.max() + 1 + pad, ys.max() + 1 + pad


def save_png(rgba, path):
    Image.fromarray(np.clip(rgba, 0, 255).astype(np.uint8), "RGBA").save(path, optimize=True)


# ---------------------------------------------------------------- SVG traces
def trace(mask, fill, eps=0.7):
    """One <path> (even-odd) from a 0..1 mask: contours at the 0.5 level, lightly simplified."""
    m = (mask > 0.5).astype(np.uint8) * 255
    cs, hier = cv2.findContours(m, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    d = []
    for c in cs:
        c = cv2.approxPolyDP(c, eps, True)
        if len(c) < 3:
            continue
        d.append("M" + "L".join(f"{p[0][0]},{p[0][1]}" for p in c) + "Z")
    return f'<path fill="{fill}" fill-rule="evenodd" d="{"".join(d)}"/>'


def write_svg(name, w, h, parts):
    (SVG / f"{name}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="Ditoman">'
        f"<!-- traced from the approved raster (scripts/make_brand.py); validate before print production -->\n"
        + "\n".join(parts) + "\n</svg>\n", encoding="utf-8")


def build(lang, letters, ink, cx, cy, rdisc, geometry, sizes, made):
    x0, y0, x1, y1 = bbox(letters, ink)
    L, K = letters[y0:y1, x0:x1], ink[y0:y1, x0:x1]
    cx, cy = cx - x0, cy - y0
    w, h = int(x1 - x0), int(y1 - y0)
    cx, cy, rdisc = float(cx), float(cy), float(rdisc)
    prefix = "ditoman-fa-v2" if lang == "fa" else "ditoman-en"
    for st, rgba in states(L, K, cx, cy, rdisc).items():
        save_png(rgba, LOGO / f"{prefix}-{st}.png")
        made[f"{prefix}-{st}.png"] = (w, h)
        im = Image.open(LOGO / f"{prefix}-{st}.png")
        out = {}
        for hh in WEB_HEIGHTS[lang]:
            ww = round(im.width * hh / im.height)
            im.resize((ww, hh), Image.LANCZOS).save(WEB / f"{prefix}-{st}-h{hh}.webp", "WEBP", quality=92, method=6)
            out[hh] = (ww, hh)
        sizes[f"{prefix}-{st}"] = out
    # the position of the disc inside the logo, in percent (the header puts the sky there)
    geometry[prefix] = {"w": w, "h": h, "left": round((cx - rdisc) / w * 100, 3), "top": round((cy - rdisc) / h * 100, 3),
                        "width": round(2 * rdisc / w * 100, 3)}
    # vectors
    yy, xx = np.mgrid[0:h, 0:w]
    disc = (np.hypot(xx - cx, yy - cy) < rdisc).astype(np.float32)
    for st, ink_c, disc_fill in (("dark", "#fff", True), ("light", "#0a1112", False), ("live", "#fff", False)):
        parts = []
        if disc_fill:
            parts.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{rdisc:.1f}" fill="#000"/>')
        parts += [trace(L, ink_c), trace(K, ink_c)]
        write_svg(f"{prefix}-{st}", w, h, parts)


def main():
    LOGO.mkdir(parents=True, exist_ok=True)
    WEB.mkdir(parents=True, exist_ok=True)
    SVG.mkdir(parents=True, exist_ok=True)
    made, sizes, geometry = {}, {}, {}
    build("fa", *persian_layers(), geometry, sizes, made)
    build("en", *english_layers(), geometry, sizes, made)

    # --- the emblem and the D mark as supplied (the TMN token keeps its turquoise neon emblem, separate from the media brand)
    Image.open(SRC / "emblem-neon-1536.png").convert("RGB").save(LOGO / "ditoman-emblem-neon.png", optimize=True)
    Image.open(SRC / "d-white-on-black.png").convert("RGB").save(LOGO / "ditoman-d-on-dark.png", optimize=True)
    Image.open(SRC / "d-black-on-white.png").convert("RGB").save(LOGO / "ditoman-d-on-light.png", optimize=True)

    # --- icons in the site root: the D mark for the tab, the phone home screen and the manifest (V4: static, the same D)
    d = Image.open(SRC / "d-white-on-black.png").convert("RGB")
    for s in (16, 32, 48):
        d.resize((s, s), Image.LANCZOS).save(ROOT / f"favicon-{s}.png", optimize=True)
    d.resize((48, 48), Image.LANCZOS).save(ROOT / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])
    d.resize((180, 180), Image.LANCZOS).save(ROOT / "apple-touch-icon.png", optimize=True)
    for s in (192, 512):
        d.resize((s, s), Image.LANCZOS).save(ROOT / f"icon-{s}.png", optimize=True)
    (ROOT / "site.webmanifest").write_text(json.dumps({
        "name": "Ditoman", "short_name": "Ditoman", "start_url": "/", "display": "browser",
        "background_color": "#000000", "theme_color": "#000000",
        "icons": [{"src": "/icon-192.png", "sizes": "192x192", "type": "image/png"},
                  {"src": "/icon-512.png", "sizes": "512x512", "type": "image/png"}]}, indent=1) + "\n", encoding="utf-8")

    (WEB / "sizes.json").write_text(json.dumps({k: {str(h): list(v) for h, v in vs.items()} for k, vs in sizes.items()}, indent=1) + "\n", encoding="utf-8")
    (WEB / "geometry.json").write_text(json.dumps(geometry, indent=1) + "\n", encoding="utf-8")
    for k, v in made.items():
        print(k, v)
    print(json.dumps(geometry))


if __name__ == "__main__":
    main()
