#!/usr/bin/env python3
"""Editorial images, 16:9 (Universal Image Display Standard V1.0, 4 Dec 2026).

Run by hand (needs Pillow and numpy; the site workflow only reads the files this writes):

    python3 scripts/make_editorial.py            # every story and lesson shown on the home page
    python3 scripts/make_editorial.py slug ...   # only these

For each report it writes editorial/<slug>/:
    16x9-1600.webp  16x9-800.webp  16x9-400.webp   the picture shown on cards and in the lead: 16:9, no text, no logo
    og.jpg                                          Open Graph, 1200x630 (share previews)
and registers it in data/editorial.json, which build_front.py reads.

Two kinds of picture:
  photo         a real, sourced photograph (data/photos.json): cut to 16:9 around its focal point
                (photos.json "focus", or data/focal.json {"slug": "x% y%"}); the credit stays on the page.
  illustration  no sourced photograph exists: a drawn horizontal picture in the Ditoman palette, one of eight
                motifs chosen by topic, varied by the report's own slug so no two look alike. No text, no logo,
                and the page says so ("Ditoman illustration"). The designed square cover (with its headline) stays
                for social media; it is never cropped to make this picture.

Open Graph (og.jpg): the same picture cut to 1200x630. No headline is drawn on it: the headline travels in og:title, in
every language. The designed square covers are for social posts and are not used here.
Reports not yet in the list above show their desk's default picture (editorial/_desk-<desk>/), so a new report never
breaks the build; make_editorial.py then gives it its own.
"""
import hashlib
import json
import math
import random
import re
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
import media_slim  # noqa: E402
OUT = ROOT / "editorial"
REG = ROOT / "data" / "editorial.json"
W, H = 1600, 900
INK = (11, 20, 23)
SAFFRON = (245, 161, 0)
ACCENT = {"markets": "#2F6BFF", "technology": "#7B4DFF", "lights": "#239F40", "learn": "#0B8F88",
          "library": "#E4B72C", "check": "#F5A100"}
# topic words (slug + title) -> motif; the first match wins, otherwise the desk's own motif
TOPIC = [("rays", r"solar|sun|light|energy|electric|power|hydrogen|battery|oil|gas|fuel|agri|farm|water|desert"),
         ("network", r"\bai\b|ai-|chip|cyber|internet|data|cloud|software|robot|quantum|tech|digital|telegram|sanction|crypto|bitcoin|satoshi|token|block|stable|ether"),
         ("blocks", r"trade|port|ship|rail|export|import|factory|china|freight|supply|logistic|infra|housing|build"),
         ("bars", r"market|stock|invest|inflation|price|bank|econom|gdp|rate|fund|dollar|euro|gold|recession|budget|finance|currency|cost"),
         ("waves", r"climate|sea|ocean|river|rain|heat|weather|flood|world-crosses"),
         ("books", r"^book-|book|library|read"),
         ("steps", r"lesson|learn|course|skill|guide|how-to"),
         ("rings", r"check|fact|verify|myth|why|what|bias|uncertain|cobra|effect|psych")]
DESK_MOTIF = {"markets": "bars", "technology": "network", "lights": "rays", "learn": "steps", "library": "books",
              "check": "rings"}


def rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def mix(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def rng(slug, salt=""):
    return random.Random(int(hashlib.sha1((slug + salt).encode()).hexdigest()[:12], 16))


# ---------------------------------------------------------------- photographs
def focus_of(slug, photos, focal):
    f = focal.get(slug) or photos.get(slug, {}).get("focus") or "50% 50%"
    m = re.match(r"\s*([\d.]+)%\s+([\d.]+)%", f)
    return (float(m.group(1)) / 100, float(m.group(2)) / 100) if m else (0.5, 0.5)


def cut(im, ratio, fx, fy):
    """The largest box of this shape inside the picture, centred as near the focal point as the edges allow."""
    w, h = im.size
    if w / h > ratio:
        cw, ch = round(h * ratio), h
    else:
        cw, ch = w, round(w / ratio)
    x = min(max(round(fx * w - cw / 2), 0), w - cw)
    y = min(max(round(fy * h - ch / 2), 0), h - ch)
    return im.crop((x, y, x + cw, y + ch))


def from_photo(slug, ph, fx, fy):
    im = Image.open(ROOT / (ph["file"] + "-1600.webp")).convert("RGB")
    wide = cut(im, 16 / 9, fx, fy)
    og = cut(im, 1200 / 630, fx, fy)
    return wide, og.resize((1200, 630), Image.LANCZOS), wide.size[0]


# ---------------------------------------------------------------- illustrations
def background(accent, r):
    """Dark Obsidian ground, lit from one corner in the desk colour; fine grain so it does not band."""
    ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
    cx, cy = r.choice([0.15, 0.85]) * W, r.choice([0.1, 0.9]) * H
    d = np.sqrt(((xs - cx) / W) ** 2 + ((ys - cy) / H) ** 2)
    glow = np.clip(1 - d / 0.95, 0, 1) ** 1.8
    base = np.array(INK, np.float32)
    tint = np.array(mix(INK, accent, 0.42), np.float32)
    img = base[None, None, :] * (1 - glow[..., None]) + tint[None, None, :] * glow[..., None]
    vig = np.clip(1.08 - 0.5 * (((xs / W - 0.5) ** 2 + (ys / H - 0.5) ** 2) ** 0.5), 0, 1)
    img *= vig[..., None]
    img += np.random.default_rng(r.randrange(1 << 30)).normal(0, 1.4, img.shape).astype(np.float32)
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA")


def layer():
    s = 2
    im = Image.new("RGBA", (W * s, H * s), (0, 0, 0, 0))
    return im, ImageDraw.Draw(im), s


def grid(d, s, accent):
    step = 80 * s
    c = accent + (22,)
    for x in range(0, W * s, step):
        d.line([(x, 0), (x, H * s)], fill=c, width=s)
    for y in range(0, H * s, step):
        d.line([(0, y), (W * s, y)], fill=c, width=s)


def m_bars(d, s, r, a, b):
    n = r.randint(15, 22)
    bw = W * s / (n * 1.5)
    v, pts = r.uniform(0.18, 0.3), []
    for i in range(n):
        v = min(0.74, max(0.12, v + r.uniform(-0.05, 0.1)))
        x = (i + 0.6) * W * s / n
        top = H * s * (1 - v)
        d.rectangle([x, top, x + bw, H * s * 0.94], fill=a + (r.randint(70, 150),))
        pts.append((x + bw / 2, top - H * s * r.uniform(0.04, 0.1)))
    d.line(pts, fill=b + (255,), width=7 * s, joint="curve")
    for p in pts[-1:]:
        d.ellipse([p[0] - 16 * s, p[1] - 16 * s, p[0] + 16 * s, p[1] + 16 * s], fill=b + (255,))


def m_network(d, s, r, a, b):
    pts = [(r.uniform(0.2, 0.98) * W * s, r.uniform(0.06, 0.94) * H * s) for _ in range(r.randint(40, 54))]
    for i, p in enumerate(pts):
        near = sorted(pts, key=lambda q: (q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2)[1:r.randint(3, 5)]
        for q in near:
            d.line([p, q], fill=a + (120,), width=2 * s)
    for i, p in enumerate(pts):
        rad = r.choice([5, 6, 8, 11, 18]) * s
        col = b if i % 7 == 0 else a
        d.ellipse([p[0] - rad, p[1] - rad, p[0] + rad, p[1] + rad], fill=col + (235,))
        if rad > 10 * s:
            d.ellipse([p[0] - rad * 2, p[1] - rad * 2, p[0] + rad * 2, p[1] + rad * 2], outline=col + (110,), width=2 * s)


def m_rays(d, s, r, a, b):
    cx, cy = r.uniform(0.55, 0.85) * W * s, r.uniform(0.62, 0.8) * H * s
    for k in range(r.randint(18, 26)):
        ang = math.radians(180 + k * 180 / 22 + r.uniform(-2, 2))
        ln = r.uniform(0.55, 1.15) * H * s
        w = r.uniform(0.012, 0.03)
        pts = [(cx, cy), (cx + math.cos(ang - w) * ln * 1.9, cy + math.sin(ang - w) * ln * 1.9),
               (cx + math.cos(ang + w) * ln * 1.9, cy + math.sin(ang + w) * ln * 1.9)]
        d.polygon(pts, fill=a + (r.randint(26, 60),))
    for rad in (70, 130, 200, 290):
        rr = rad * s
        d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], outline=b + (150 - rad // 3,), width=3 * s)
    d.ellipse([cx - 44 * s, cy - 44 * s, cx + 44 * s, cy + 44 * s], fill=b + (255,))


def m_steps(d, s, r, a, b):
    n = r.randint(5, 9)
    sw = W * s * 0.8 / n
    rise = r.uniform(0.4, 0.62) / n
    x0 = W * s * r.uniform(0.07, 0.14)
    for i in range(n):
        top = H * s * (0.84 - i * rise - r.uniform(0, 0.05))
        x = x0 + i * sw
        d.rectangle([x, top, x + sw * 0.9, H * s * 0.95], fill=a + (45 + i * 18,), outline=a + (170,), width=2 * s)
        d.rectangle([x, top, x + sw * 0.9, top + 10 * s], fill=(b if i == n - 1 else a) + (255,))
        if r.random() < 0.5:   # a small mark on the step
            cx, cy = x + sw * 0.45, top - 34 * s
            d.ellipse([cx - 10 * s, cy - 10 * s, cx + 10 * s, cy + 10 * s], outline=a + (200,), width=3 * s)
    x = x0 + (n - 1) * sw + sw * 0.45
    d.polygon([(x, H * s * 0.1), (x - 26 * s, H * s * 0.18), (x + 26 * s, H * s * 0.18)], fill=b + (255,))


def m_books(d, s, r, a, b):
    x, base = W * s * 0.08, H * s * 0.9
    while x < W * s * 0.94:
        bw, bh = r.uniform(34, 70) * s, r.uniform(0.38, 0.78) * H * s
        col = b if r.random() < 0.14 else mix(a, (255, 255, 255), r.uniform(0, 0.25))
        d.rectangle([x, base - bh, x + bw, base], fill=col + (r.randint(110, 215),), outline=INK + (160,), width=2 * s)
        for yy in (0.12, 0.2):
            d.line([(x + 5 * s, base - bh + bh * yy), (x + bw - 5 * s, base - bh + bh * yy)], fill=INK + (130,), width=2 * s)
        x += bw + r.uniform(2, 8) * s
    d.rectangle([W * s * 0.05, base, W * s * 0.97, base + 12 * s], fill=a + (230,))


def m_rings(d, s, r, a, b):
    cx, cy = r.uniform(0.55, 0.78) * W * s, r.uniform(0.4, 0.6) * H * s
    for i, rad in enumerate((90, 170, 260, 360, 470)):
        rr = rad * s
        d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], outline=(b if i == 1 else a) + (220 - i * 28,), width=(5 - i // 2) * s)
    ang = r.uniform(-0.8, 0.8)
    d.line([(cx, cy), (cx + math.cos(ang) * 520 * s, cy + math.sin(ang) * 520 * s)], fill=b + (230,), width=5 * s)
    d.ellipse([cx - 16 * s, cy - 16 * s, cx + 16 * s, cy + 16 * s], fill=b + (255,))
    hx, hy = cx + 190 * s, cy + 190 * s   # the lens handle
    d.line([(hx, hy), (hx + 170 * s, hy + 170 * s)], fill=a + (255,), width=26 * s)


def m_waves(d, s, r, a, b):
    for k in range(9):
        y0 = H * s * (0.28 + k * 0.075)
        amp, per, ph = r.uniform(18, 42) * s, r.uniform(380, 640) * s, r.uniform(0, 6.3)
        pts = [(x, y0 + amp * math.sin(x / per * 6.283 + ph)) for x in range(0, W * s + 1, 8 * s)]
        d.line(pts, fill=(b if k == 4 else a) + (240 - k * 22,), width=(7 - k // 2) * s, joint="curve")
    d.ellipse([W * s * 0.74, H * s * 0.1, W * s * 0.74 + 150 * s, H * s * 0.1 + 150 * s], fill=b + (235,))


def m_blocks(d, s, r, a, b):
    cols, rows = 14, 6
    cw, ch = W * s * 0.84 / cols, H * s * 0.62 / rows
    ox, oy = W * s * 0.08, H * s * 0.2
    for i in range(cols):
        for j in range(rows):
            if r.random() < 0.28:
                continue
            col = b if r.random() < 0.07 else mix(a, (255, 255, 255), r.uniform(0, 0.3))
            x, y = ox + i * cw, oy + j * ch
            d.rectangle([x + 4 * s, y + 4 * s, x + cw - 4 * s, y + ch - 4 * s], fill=col + (r.randint(60, 190),))
    d.line([(ox, oy + rows * ch + 24 * s), (ox + cols * cw, oy + rows * ch + 24 * s)], fill=a + (230,), width=5 * s)


MOTIFS = {"bars": m_bars, "network": m_network, "rays": m_rays, "steps": m_steps, "books": m_books,
          "rings": m_rings, "waves": m_waves, "blocks": m_blocks}


def motif_of(slug, title, desk):
    text = f"{slug} {title}".lower()
    if slug.startswith("book-"):
        return "books"
    for name, pat in TOPIC:
        if re.search(pat, text):
            return name
    return DESK_MOTIF.get(desk, "network")


def illustration(slug, title, desk):
    r = rng(slug)
    accent = rgb(ACCENT.get(desk, "#0B8F88"))
    img = background(accent, r)
    ly, d, s = layer()
    if r.random() < 0.7:
        grid(d, s, accent)
    MOTIFS[motif_of(slug, title, desk)](d, s, r, accent, SAFFRON if desk != "check" else (255, 214, 120))
    ly = ly.resize((W, H), Image.LANCZOS)
    glow = ly.filter(ImageFilter.GaussianBlur(14))
    img = Image.alpha_composite(img, glow)
    img = Image.alpha_composite(img, ly)
    return img.convert("RGB")


# ---------------------------------------------------------------- write
def save(slug, wide, og):
    d = OUT / slug
    d.mkdir(parents=True, exist_ok=True)
    big = wide.resize((W, H), Image.LANCZOS) if wide.size != (W, H) else wide
    sizes = {}
    for w, q in ((1600, 80), (800, 78), (400, 76)):
        im = big.resize((w, round(w * 9 / 16)), Image.LANCZOS) if w != W else big
        im.save(d / f"16x9-{w}.webp", "WEBP", quality=q, method=6); media_slim.fit(d / f"16x9-{w}.webp", im)
        sizes[str(w)] = list(im.size)
    og.save(d / "og.jpg", "JPEG", quality=82, optimize=True, progressive=True); media_slim.fit(d / "og.jpg", og)
    return sizes


def items():
    sys.path.insert(0, str(ROOT / "scripts"))
    import build_front as B
    return B.load(), B


def main(only):
    pool, B = items()
    photos = json.loads((ROOT / "data" / "photos.json").read_text(encoding="utf-8"))
    focal_p = ROOT / "data" / "focal.json"
    focal = {k: v for k, v in json.loads(focal_p.read_text(encoding="utf-8")).items() if not k.startswith("_")} if focal_p.exists() else {}
    reg = json.loads(REG.read_text(encoding="utf-8")) if REG.exists() else {}
    n = 0
    for x in pool:
        slug = x["u"][:-5]
        if only and slug not in only:
            continue
        ph = photos.get(slug)
        fx, fy = focus_of(slug, photos, focal)
        if ph:
            wide, og, src_w = from_photo(slug, ph, fx, fy)
            kind = "photo"
        else:
            wide = illustration(slug, x.get("f") or x.get("t") or slug, x["desk"])
            og = cut(wide, 1200 / 630, 0.5, 0.5).resize((1200, 630), Image.LANCZOS)
            kind, src_w = "illustration", W
        sizes = save(slug, wide, og)
        reg[slug] = {"kind": kind, "file": f"editorial/{slug}/16x9", "sizes": sizes, "og": f"editorial/{slug}/og.jpg",
                     "focus": f"{round(fx * 100)}% {round(fy * 100)}%"}
        if kind == "illustration":
            reg[slug]["motif"] = motif_of(slug, x.get("f") or "", x["desk"])
        elif src_w < W:
            reg[slug]["upscaled_from"] = src_w
        n += 1
    for desk in ACCENT:   # the default picture of each desk
        if only and f"_desk-{desk}" not in only and only != set():
            continue
        slug = f"_desk-{desk}"
        wide = illustration(slug, "", desk)
        sizes = save(slug, wide, cut(wide, 1200 / 630, 0.5, 0.5).resize((1200, 630), Image.LANCZOS))
        reg[slug] = {"kind": "illustration", "file": f"editorial/{slug}/16x9", "sizes": sizes, "og": f"editorial/{slug}/og.jpg",
                     "focus": "50% 50%", "motif": motif_of(slug, "", desk)}
    REG.write_text(json.dumps(dict(sorted(reg.items())), ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{n} reports written")


if __name__ == "__main__":
    main(set(sys.argv[1:]))
