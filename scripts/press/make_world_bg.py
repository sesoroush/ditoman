#!/usr/bin/env python3
"""Makes press/bg-world.png: the press background with a cup of coffee on the saucer instead of
the tea glass (the world summary is read by people who follow foreign news; the Iran summary keeps the tea).
The glass and its steam are painted out of press/bg.png, then a drawn porcelain cup is placed on the same saucer.
    python3 scripts/press/make_world_bg.py
"""
import pathlib
import sys

import cv2
import numpy as np
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
SRC, OUT = ROOT / "press" / "bg.png", ROOT / "press" / "bg-world.png"

CUP_SVG = """<svg xmlns="http://www.w3.org/2000/svg" width="360" height="370" viewBox="0 -70 360 370">
<defs>
 <linearGradient id="body" x1="0" x2="1"><stop offset="0" stop-color="#d9d2c6"/><stop offset=".18" stop-color="#fbf8f2"/><stop offset=".55" stop-color="#f1ebe0"/><stop offset="1" stop-color="#b9afa0"/></linearGradient>
 <linearGradient id="inner" x1="0" x2="1"><stop offset="0" stop-color="#c9c0b2"/><stop offset=".5" stop-color="#efe9de"/><stop offset="1" stop-color="#d8d0c2"/></linearGradient>
 <radialGradient id="coffee" cx=".42" cy=".4" r=".7"><stop offset="0" stop-color="#8a5a30"/><stop offset=".45" stop-color="#5b3519"/><stop offset="1" stop-color="#2c170a"/></radialGradient>
 <radialGradient id="crema" cx=".4" cy=".35" r=".5"><stop offset="0" stop-color="#d9a566" stop-opacity=".75"/><stop offset="1" stop-color="#d9a566" stop-opacity="0"/></radialGradient>
 <radialGradient id="shadow"><stop offset="0" stop-color="#2a1d12" stop-opacity=".55"/><stop offset="1" stop-color="#2a1d12" stop-opacity="0"/></radialGradient>
 <filter id="soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="7"/></filter>
 <filter id="soft2"><feGaussianBlur stdDeviation="2.2"/></filter>
</defs>
<!-- shadow on the saucer -->
<ellipse cx="196" cy="262" rx="118" ry="16" fill="url(#shadow)"/>
<!-- handle -->
<path d="M262 148 C318 132 336 196 280 224" fill="none" stroke="#b6ac9c" stroke-width="22" stroke-linecap="round"/>
<path d="M262 148 C318 132 336 196 280 224" fill="none" stroke="#f3eee4" stroke-width="15" stroke-linecap="round"/>
<path d="M266 142 C300 134 316 150 316 166" fill="none" stroke="#fff" stroke-opacity=".7" stroke-width="3" stroke-linecap="round"/>
<!-- foot -->
<path d="M126 246 L254 246 L250 257 Q190 264 130 257 Z" fill="#cfc6b8"/>
<!-- bowl -->
<path d="M70 100 C70 205 84 240 124 250 L256 250 C296 240 310 205 310 100 Z" fill="url(#body)"/>
<path d="M90 150 C94 205 106 232 138 243" fill="none" stroke="#fff" stroke-opacity=".55" stroke-width="7" stroke-linecap="round" filter="url(#soft2)"/>
<!-- rim and inside -->
<ellipse cx="190" cy="100" rx="120" ry="30" fill="url(#inner)"/>
<ellipse cx="190" cy="104" rx="108" ry="25" fill="url(#coffee)"/>
<ellipse cx="170" cy="100" rx="70" ry="14" fill="url(#crema)"/>
<ellipse cx="190" cy="100" rx="120" ry="30" fill="none" stroke="#fffdf8" stroke-width="3" stroke-opacity=".9"/>
<path d="M104 94 C130 80 180 76 224 80" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="3" stroke-linecap="round" filter="url(#soft2)"/>
<!-- steam -->
<g fill="none" stroke="#fff" stroke-linecap="round" filter="url(#soft)" opacity=".95">
 <path d="M150 66 C128 36 176 14 152 -30" stroke-width="12"/>
 <path d="M196 62 C172 30 224 8 200 -40" stroke-width="14" opacity=".85"/>
 <path d="M238 68 C220 44 256 22 240 -14" stroke-width="10" opacity=".75"/>
</g>
</svg>"""


def main():
    im = cv2.imread(str(SRC))
    h, w = im.shape[:2]
    # 1. paint the glass and its steam out. The wall behind it is plain paper: rebuild it from a clean strip
    #    of the same wall (mirrored tiles), the saucer part is smoothed over.
    mask = np.zeros((h, w), np.uint8)
    cv2.fillPoly(mask, [np.array([[84, 800], [240, 800], [240, 985], [231, 1040], [100, 1040], [97, 985], [84, 960]], np.int32)], 255)
    x0, x1, y0, y1 = 70, 250, 790, 1045
    strip = im[722:818, x0:x1]
    tex = np.zeros((y1 - y0, x1 - x0, 3), np.uint8)
    yy = 0
    k = 0
    while yy < tex.shape[0]:
        piece = strip[::-1] if k % 2 else strip
        piece = piece[:, ::-1] if (k // 2) % 2 else piece
        n = min(piece.shape[0], tex.shape[0] - yy)
        tex[yy:yy + n] = piece[:n]
        yy += n
        k += 1
    wall = im.copy()
    wall[y0:y1, x0:x1] = tex
    soft = cv2.GaussianBlur(mask, (0, 0), 5).astype(np.float32)[..., None] / 255.0
    out = im.astype(np.float32) * (1 - soft) + wall.astype(np.float32) * soft
    # the glass base and its tea sit in the saucer: smooth the saucer over them
    # only the tea-coloured and glass pixels are repainted, so the saucer keeps its own shading
    b_, g_, r_ = [im[..., i].astype(np.int32) for i in range(3)]
    tea = ((r_ - b_ > 45) & (g_ < r_ - 25)) | ((r_ + g_ + b_) < 330)
    m2 = np.zeros((h, w), np.uint8)
    m2[1000:1079, 98:232] = (tea[1000:1079, 98:232] * 255).astype(np.uint8)
    keep = np.zeros((h, w), np.uint8)
    cv2.ellipse(keep, (160, 1068), (116, 40), 0, 0, 360, 255, -1)
    m2 = cv2.bitwise_and(m2, keep)
    m2[:, :100] = 0
    m2[:, 228:] = 0
    m2 = cv2.dilate(m2, np.ones((5, 5), np.uint8))
    fill = cv2.inpaint(np.clip(out, 0, 255).astype(np.uint8), m2, 5, cv2.INPAINT_TELEA).astype(np.float32)
    s2 = cv2.GaussianBlur(m2, (0, 0), 1.5).astype(np.float32)[..., None] / 255.0
    out = out * (1 - s2) + fill * s2
    base_png = pathlib.Path("/tmp/_bg_clean.png")
    cv2.imwrite(str(base_png), np.clip(out, 0, 255).astype(np.uint8))

    # 2. the cup, drawn and rendered with transparent background
    from playwright.sync_api import sync_playwright
    cup_png = pathlib.Path("/tmp/_cup.png")
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 360, "height": 370}, device_scale_factor=2)
        pg.set_content(f"<body style='margin:0;background:transparent'>{CUP_SVG}</body>")
        pg.screenshot(path=str(cup_png), omit_background=True)
        b.close()
    bg = Image.open(base_png).convert("RGBA")
    cup = Image.open(cup_png).convert("RGBA")
    k = 0.6 / 2                                   # 720x740 render -> about 216x222 px on the 1254 canvas
    cup = cup.resize((round(cup.width * k), round(cup.height * k)), Image.LANCZOS)
    cx, foot = 158, 1082                          # centre of the saucer and the line the foot stands on
    x, y = cx - round(190 * 0.6), foot - round((262 + 70) * 0.6)
    bg.alpha_composite(cup, (x, y))
    bg.convert("RGB").save(OUT, optimize=True)
    print(OUT)


if __name__ == "__main__":
    sys.exit(main())
