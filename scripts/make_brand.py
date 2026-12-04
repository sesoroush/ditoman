#!/usr/bin/env python3
"""Brand file bank (Final Visual Identity V2.0, 4 Dec 2026).

Run by hand (Pillow, numpy, scipy). Reads the files the owner supplied in brand/source/ and writes everything the site
uses to brand/logo/, brand/web/ and the icon files in the site root. Nothing is redrawn: each logo is the supplied
picture with its white page removed (a transparent background), so shape, colour, font and proportion stay exactly as
approved. Two versions of each wordmark are made, and nothing else changes between them:

    ...            the approved logo: black letters (for cream and white backgrounds)
    ...-reversed   the same logo with the letters white (for the black header, the footer and other dark backgrounds);
                   the round emblem, with its black disc and neon lines, is copied untouched

The Persian logo is cut from the brand board (brand/source/brand-board.png) and enlarged 3x with the edges re-sharpened
(the board holds it at about 600 px wide). A vector original, when supplied, replaces this.
"""
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage as ndi

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "brand" / "source"
LOGO = ROOT / "brand" / "logo"
WEB = ROOT / "brand" / "web"
INK = np.array([10, 17, 18], np.float32)   # the ink of the approved letters
INK_L = float(INK.mean())


def load(name):
    return np.array(Image.open(SRC / name).convert("RGB")).astype(np.float32)


def find_disc(rgb):
    """Centre and radius of the round emblem: the neon ring is the cyan part, the black disc extends a little beyond it."""
    return find_disc4(rgb)[:3]


def find_disc4(rgb):
    """As find_disc, and the radius of the neon ring as a fourth value."""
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


def smooth(a, lo, hi):
    t = np.clip((a - lo) / (hi - lo), 0, 1)
    return t * t * (3 - 2 * t)


TEAL = np.array([78, 194, 168], np.float32)   # the teal ring of header option 2 (taken from the owner's sheet of 4 Dec 2026)


def treat_disc(rgb, cx, cy, rd, mark):
    """Header options 2 and 3 of the brand sheet. The lines of the emblem are the neon cyan on a black disc; only the
    colours change, the drawing is the supplied one.
        "white"  black disc, the lines white (option 3, the light header)
        "ring"   white disc, the lines dark, a teal ring around it (option 2, the dark header)"""
    H, W = rgb.shape[:2]
    yy, xx = np.mgrid[0:H, 0:W]
    d = np.hypot(xx - cx, yy - cy)
    t = smooth(rgb[..., 1], 80, 205)[..., None]                      # how much of each pixel is a neon line
    white = np.array([255, 255, 255], np.float32)
    if mark == "white":
        disc = INK * (1 - t) + white * t
    else:
        inner = white * (1 - t) + INK * t
        bi = rd * 0.855
        m = np.clip((bi - d) / 1.5 + 0.5, 0, 1)[..., None]
        disc = inner * m + TEAL * (1 - m)
    return np.where((d < rd + 2.0)[..., None], disc, rgb)


def cutout(rgb, up=1, reverse=False, mark=None):
    """White page -> transparent. Returns an RGBA array (float 0..255). mark: None (the emblem as supplied), "white" or "ring"."""
    cx, cy, rd = find_disc(rgb)
    if up > 1:
        h, w = rgb.shape[:2]
        im = Image.fromarray(rgb.astype(np.uint8)).resize((w * up, h * up), Image.LANCZOS)
        rgb = np.array(im).astype(np.float32)
        cx, cy, rd = cx * up, cy * up, rd * up
    if mark:
        rgb = treat_disc(rgb, cx, cy, rd, mark)
    H, W = rgb.shape[:2]
    L = rgb.mean(2)
    a = np.clip((248 - L) / (248 - INK_L), 0, 1)
    a = smooth(a, 0.10, 0.90) if up > 1 else np.clip((a - 0.04) / 0.92, 0, 1)
    yy, xx = np.mgrid[0:H, 0:W]
    d = np.hypot(xx - cx, yy - cy)
    inside = np.clip((rd - d) / 1.5 + 0.5, 0, 1)            # the emblem disc: fully opaque, with a soft edge
    alpha = np.maximum(a, inside)
    ink = np.array([255, 255, 255], np.float32) if reverse else INK
    out = np.empty((H, W, 4), np.float32)
    keep = np.clip((rd - 1.0 - d) / 1.5 + 0.5, 0, 1)[..., None]   # inside the disc the pixels are the original ones
    edge = np.clip((rd + 2.5 - d) / 1.0 + 0.5, 0, 1)[..., None]   # the soft rim of the disc stays dark (no light fringe)
    rim = TEAL if mark == "ring" else INK
    base = rim[None, None, :] * edge + ink[None, None, :] * (1 - edge)
    out[..., :3] = rgb * keep + base * (1 - keep)
    out[..., 3] = alpha * 255
    return out


def trim(rgba, pad=0.0):
    a = rgba[..., 3] > 8
    ys, xs = np.where(a)
    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    p = int(round((y1 - y0) * pad))
    H, W = a.shape
    return rgba[max(y0 - p, 0):min(y1 + p, H), max(x0 - p, 0):min(x1 + p, W)]


def save(rgba, path):
    Image.fromarray(np.clip(rgba, 0, 255).astype(np.uint8), "RGBA").save(path, optimize=True)
    return Image.open(path).size


def web(png, name, heights):
    """Small copies for the pages: WebP with alpha, at 1x and 2x of each display height."""
    im = Image.open(LOGO / png)
    out = {}
    for h in heights:
        w = round(im.width * h / im.height)
        im.resize((w, h), Image.LANCZOS).save(WEB / f"{name}-h{h}.webp", "WEBP", quality=92, method=6)
        out[h] = (w, h)
    return out


def main():
    LOGO.mkdir(parents=True, exist_ok=True)
    WEB.mkdir(parents=True, exist_ok=True)
    made = {}

    # --- English: the master lockup, with and without the tagline
    en = load("en-lockup-master.png")
    for rev in (False, True):
        sfx = "-reversed" if rev else ""
        full = cutout(en, reverse=rev)
        made[f"ditoman-en-lockup{sfx}.png"] = save(trim(full, 0.0), LOGO / f"ditoman-en-lockup{sfx}.png")
        mark = full[:470]   # letters and emblem only: the tagline starts below y = 470
        made[f"ditoman-en-wordmark{sfx}.png"] = save(trim(mark, 0.0), LOGO / f"ditoman-en-wordmark{sfx}.png")

    # --- Persian, from the brand board (3x, edges re-sharpened)
    board = load("brand-board.png")
    for rev in (False, True):
        sfx = "-reversed" if rev else ""
        lock = board[466:672, 852:1500]          # wordmark with tagline
        full = cutout(lock, up=3, reverse=rev)
        made[f"ditoman-fa-lockup{sfx}.png"] = save(trim(full, 0.0), LOGO / f"ditoman-fa-lockup{sfx}.png")
        word = board[466:610, 852:1500]          # wordmark only
        made[f"ditoman-fa-wordmark{sfx}.png"] = save(trim(cutout(word, up=3, reverse=rev), 0.0), LOGO / f"ditoman-fa-wordmark{sfx}.png")

    # --- Persian alternative: the emblem beside the word (kept in the bank, not used on the site)
    alt = load("fa-wordmark-emblem-side.png")
    for rev in (False, True):
        sfx = "-reversed" if rev else ""
        made[f"ditoman-fa-alt-emblem-side{sfx}.png"] = save(trim(cutout(alt, reverse=rev), 0.0), LOGO / f"ditoman-fa-alt-emblem-side{sfx}.png")

    # --- header options 2 and 3 of the brand sheet (4 Dec 2026): same letters, the emblem recoloured
    #     -reversed-ring  white letters, white disc with dark lines inside a teal ring   (for the black header and footer)
    #     -whitemark      black letters, black disc with white lines                      (for a light header)
    for sfx, rev, mark in (("-reversed-ring", True, "ring"), ("-whitemark", False, "white")):
        full = cutout(en, reverse=rev, mark=mark)
        made[f"ditoman-en-lockup{sfx}.png"] = save(trim(full, 0.0), LOGO / f"ditoman-en-lockup{sfx}.png")
        made[f"ditoman-en-wordmark{sfx}.png"] = save(trim(full[:470], 0.0), LOGO / f"ditoman-en-wordmark{sfx}.png")
        made[f"ditoman-fa-lockup{sfx}.png"] = save(trim(cutout(board[466:672, 852:1500], up=3, reverse=rev, mark=mark), 0.0), LOGO / f"ditoman-fa-lockup{sfx}.png")
        made[f"ditoman-fa-wordmark{sfx}.png"] = save(trim(cutout(board[466:610, 852:1500], up=3, reverse=rev, mark=mark), 0.0), LOGO / f"ditoman-fa-wordmark{sfx}.png")

    # --- emblem and D mark
    Image.open(SRC / "emblem-neon-1536.png").convert("RGB").save(LOGO / "ditoman-emblem-neon.png", optimize=True)
    Image.open(SRC / "d-white-on-black.png").convert("RGB").save(LOGO / "ditoman-d-on-dark.png", optimize=True)
    Image.open(SRC / "d-black-on-white.png").convert("RGB").save(LOGO / "ditoman-d-on-light.png", optimize=True)

    # --- web copies (display heights in CSS px; the 2x copy is the sharper one on phones)
    sizes = {}
    for kind, hs in (("ditoman-en-wordmark", (36, 72, 108)), ("ditoman-fa-wordmark", (42, 84, 126)),
                     ("ditoman-en-lockup", (56, 112, 168)), ("ditoman-fa-lockup", (56, 112, 168))):
        for rev in ("", "-reversed", "-reversed-ring", "-whitemark"):
            sizes[kind + rev] = web(f"{kind}{rev}.png", kind + rev, hs)

    # --- icons in the site root (the file names are the ones browsers ask for)
    d = Image.open(SRC / "d-white-on-black.png").convert("RGB")
    for s in (16, 32, 48):
        d.resize((s, s), Image.LANCZOS).save(ROOT / f"favicon-{s}.png", optimize=True)
    d.resize((48, 48), Image.LANCZOS).save(ROOT / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])
    em = Image.open(SRC / "emblem-neon-1536.png").convert("RGB")
    em.resize((180, 180), Image.LANCZOS).save(ROOT / "apple-touch-icon.png", optimize=True)
    for s in (192, 512):
        em.resize((s, s), Image.LANCZOS).save(ROOT / f"icon-{s}.png", optimize=True)
    (ROOT / "site.webmanifest").write_text(json.dumps({
        "name": "Ditoman", "short_name": "Ditoman", "start_url": "/", "display": "browser",
        "background_color": "#0B1417", "theme_color": "#000000",
        "icons": [{"src": "/icon-192.png", "sizes": "192x192", "type": "image/png"},
                  {"src": "/icon-512.png", "sizes": "512x512", "type": "image/png"}]}, indent=1) + "\n", encoding="utf-8")

    (ROOT / "brand" / "web" / "sizes.json").write_text(json.dumps(
        {k: {str(h): list(v) for h, v in vs.items()} for k, vs in sizes.items()}, indent=1) + "\n", encoding="utf-8")
    for k, v in made.items():
        print(k, v)


if __name__ == "__main__":
    main()
