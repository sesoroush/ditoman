#!/usr/bin/env python3
"""Lighter PDFs and pictures in place: same path, same name, same pixel size, no visible difference.

PDFs (pdf/*.pdf): only the pictures inside are compressed again, to about 150 dpi at the lowest JPEG quality that looks the same (logos: 300 dpi, no loss). Text,
fonts, links, bookmarks and page count stay as they were. Every page is rendered before and after and compared; the
original stays when anything differs, or when the whole file would shrink by less than 5%.

Pictures (published .webp and .jpg above 200 KB): same format and pixel size, at the lowest quality step whose
difference stays under the visibility limit (SSIM, whole picture and worst part). When the lossless .png original of
the same picture is in the repository, the new copy is made from it. The old file stays when the saving is under 15%.

Published .png and .jpg of any size (--lossless): packed again without loss. Every pixel, the size, the colour profile and
the photo data (EXIF) stay as they were.

Never touched: anything a Telegram post or workflow names, tg* pictures, telegram/, originals that builders read
(assets/books, assets/brand-src, bank-media, pdf-cover.jpg), and anything added or changed in the last 2 days
(its Telegram post may still be on the way). Copies that make_thumbs.py makes again itself are left to it.

Each file is done once: scripts/media-slim.json remembers the content (hash) of every file already handled.

  python3 scripts/media_slim.py --pdf [--all]        PDFs (--all: also those of the last 2 days)
  python3 scripts/media_slim.py --pictures           published pictures
  python3 scripts/media_slim.py --lossless           published PNG and JPEG files, without loss
  python3 scripts/media_slim.py --report             published size and growth, for the nightly run summary
  add --check to change nothing, or file paths to handle only those files

Needs pillow and numpy; PDFs also need pikepdf and pymupdf, --lossless pyoxipng and
mozjpeg-lossless-optimization (only imported for them).
"""
import base64
import hashlib
import io
import json
import os
import pathlib
import re
import subprocess
import sys
import time
import zlib
from concurrent.futures import ProcessPoolExecutor

import pdf_links

ROOT = pathlib.Path(__file__).resolve().parent.parent
STATE = ROOT / "scripts" / "media-slim.json"
MIN_SAVING = 0.15
SETTLE_DAYS = 2
PIC_BYTES = 200_000
NEW_BYTES = 40_000                   # the same for a new picture: in its builder, and at night for those of the last week
LOSSLESS_SAVING = 0.02
PIC_STEPS = (72, 76, 80, 84, 88)
PIC_MEAN, PIC_LOW = 0.975, 0.90      # whole picture; the worst 1% of its 8x8 areas
PDF_WARN = 3_000_000
PDF_DPI, PDF_Q = 150, (70, 76, 82, 88, 92)
PDF_SAVING = 0.05
PDF_LOGO_DPI = 300
PDF_MIN_PX = 900                     # a small figure keeps this many pixels, so zooming in still shows its detail
PDF_MEAN, PDF_PAGE = 0.96, 0.98      # one picture inside a PDF; a whole rendered page
# manager, 24 Dec 2026: 930 up to and including 7 January 2027 (UTC), then 900 again by itself
SIZE_WARN_MB = 930 if time.strftime("%Y-%m-%d", time.gmtime()) <= "2027-01-07" else 900
MARK = "ditoman-slim"                # written into pictures the builders already made light (EXIF Software)
SOURCES = re.compile(r"^(telegram|preview|assets/books|assets/brand-src|data/iran/wiki/bank-media)/|/tg[^/]*$|/pdf-cover\.jpg$"
                     r"|^social/[^/]+/(thumb|card)\.webp$|^social/[^/]+/[^/]*site-16x9-(800|1600)\.webp$")


def digest(data):
    return hashlib.sha256(data).hexdigest()[:20]


def state():
    try:
        return json.loads(STATE.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return {}


def slimmed(path):
    """True when this exact file is a lighter copy made here: the picture is the same, nothing to rebuild from it."""
    rel = pathlib.Path(path).resolve().relative_to(ROOT).as_posix()
    e = state().get(rel)
    return bool(e and "sha" in e and e["to"] < e["from"] and e["sha"] == digest((ROOT / rel).read_bytes()))


# ---------------------------------------------------------------- how different two pictures look

def ssim(a, b):
    """(mean, worst 1%) structural similarity of the brightness of two pictures of the same size, 8x8 areas."""
    import numpy as np
    x, y = (np.asarray(i.convert("L"), dtype=np.float32) for i in (a, b))
    h, w = (x.shape[0] - 8) // 4 * 4 + 8, (x.shape[1] - 8) // 4 * 4 + 8
    if min(x.shape) < 16:
        return (1.0, 1.0) if abs(x - y).max() < 8 else (0.0, 0.0)

    def mean(m):   # 8x8 means every 4 pixels, from 4x4 sums
        s = m[:h, :w].reshape(h // 4, 4, w // 4, 4).sum((1, 3))
        return (s[:-1, :-1] + s[1:, :-1] + s[:-1, 1:] + s[1:, 1:]) / 64

    mx, my = mean(x), mean(y)
    vx, vy, cv = mean(x * x) - mx * mx, mean(y * y) - my * my, mean(x * y) - mx * my
    m = ((2 * mx * my + 6.5025) * (2 * cv + 58.5225)) / ((mx * mx + my * my + 6.5025) * (vx + vy + 58.5225))
    return float(m.mean()), float(np.percentile(m, 1))


def color_shift(a, b):
    """Largest mean colour difference (0-255) over 16x16 areas: catches a colour cast that brightness alone misses."""
    import numpy as np
    s = (max(1, a.width // 16), max(1, a.height // 16))
    x, y = (np.asarray(i.convert("RGB").resize(s, 4), dtype=np.float32) for i in (a, b))   # 4 = box filter
    return float(np.percentile(abs(x - y).max(2), 99.5))


def looks_same(a, b, mean=PIC_MEAN, low=PIC_LOW):
    m, lo = ssim(a, b)
    return m >= mean and lo >= low and color_shift(a, b) <= 4


# ---------------------------------------------------------------- pictures

def encode(im, fmt, q, info):
    buf = io.BytesIO()
    kw = {k: info[k] for k in ("icc_profile", "exif", "xmp") if info.get(k)}
    if fmt == "WEBP":
        im.save(buf, "WEBP", quality=q, method=6, **kw)
    else:
        im.save(buf, "JPEG", quality=q, optimize=True, progressive=True, **kw)
    return buf.getvalue()


def lighter(im, fmt, info, limit):
    """The lightest encoding of im that still looks the same and is smaller than limit bytes, or None."""
    from PIL import Image
    for q in PIC_STEPS:
        data = encode(im, fmt, q, info)
        if len(data) > limit:
            return None
        if looks_same(im, Image.open(io.BytesIO(data))):
            return data
    return None


def fit(path, im):
    """For the picture builders, right after im was saved to path: above 40 KB, save it again as light as it can be
    without a visible difference. im is the picture in memory, so nothing is compressed twice. Never stops a builder."""
    path = pathlib.Path(path)
    if path.stat().st_size <= NEW_BYTES:
        return
    try:
        from PIL import Image
        exif = Image.Exif()
        exif[0x0131] = MARK
        data = lighter(im if im.mode in ("RGB", "RGBA") else im.convert("RGB"), "WEBP" if path.suffix.lower() == ".webp" else "JPEG",
                       {"exif": exif.tobytes()}, path.stat().st_size)
        if data:
            path.write_bytes(data)
        if path.stat().st_size > PIC_BYTES:
            print(f"note: {path.name} stays {path.stat().st_size // 1000} KB; less would show")
    except ImportError as exc:
        print(f"note: {path.name} is above 40 KB and was not made lighter ({exc.name} is missing); the nightly run will do it")


def original(rel, im):
    """The lossless PNG this picture was made from, when it is in the repository and really the same picture."""
    from PIL import Image
    png = (ROOT / rel).with_suffix(".png")
    if not png.exists():
        return None
    try:
        with Image.open(png) as o:
            if o.size != im.size:
                return None
            if o.mode == "RGBA" and o.getextrema()[3][0] < 255:
                return None
            o = o.convert("RGB")
    except Exception:
        return None
    return o if looks_same(o, im, 0.95, 0.75) else None


def cover_role(rel):
    n = rel.rsplit("/", 1)[-1]
    if n in ("site-16x9.webp", "en-site-16x9.webp"):
        return "wide"
    return "square" if n in ("tg.webp", "post.webp") else "cover"


def do_picture(rel, write=True):
    """-> (rel, bytes before, bytes after, note)"""
    from PIL import Image
    import image_quality
    p = ROOT / rel
    old = p.read_bytes()
    if b"c2pa" in old:   # signed Content Credentials: a new copy would lose them
        return rel, len(old), len(old), "kept: signed Content Credentials"
    try:
        with Image.open(io.BytesIO(old)) as f:
            if getattr(f, "n_frames", 1) > 1 or f.format not in ("WEBP", "JPEG") or f.mode not in ("RGB", "RGBA"):
                return rel, len(old), len(old), "kept: format"
            f.load()
            fmt, info, im = f.format, dict(f.info), f.copy()
        if info.get("exif") and Image.open(io.BytesIO(old)).getexif().get(0x0131) == MARK:
            return rel, len(old), len(old), "kept: already light"
        src = (original(rel, im) if im.mode == "RGB" else None)
        data = lighter(src or im, fmt, info, len(old) * (1 - MIN_SAVING))
        if not data:
            return rel, len(old), len(old), "kept: saving under 15% or the difference would show"
        new = Image.open(io.BytesIO(data))
        # the reader compares with what is on the site today, not with the original
        if new.size != im.size or not looks_same(im, new, 0.96, 0.85):
            return rel, len(old), len(old), "kept: differs from today's picture"
        if write:
            role = cover_role(rel)
            before = image_quality.problem(rel, role)
            p.write_bytes(data)
            image_quality.problem.cache_clear()
            if not before and image_quality.problem(rel, role):
                p.write_bytes(old)
                return rel, len(old), len(old), "kept: cover gate"
        return rel, len(old), len(data), "from the PNG original" if src else "recompressed"
    except Exception as exc:
        p.write_bytes(old)
        return rel, len(old), len(old), f"kept: {type(exc).__name__}: {exc}"


def do_lossless(rel, write=True):
    """The same pixels, packed better. -> (rel, bytes before, bytes after, note)"""
    from PIL import Image
    p = ROOT / rel
    old = p.read_bytes()
    try:
        if b"c2pa" in old or b"caBX" in old:
            return rel, len(old), len(old), "kept: signed Content Credentials"
        if old[:4] == b"\x89PNG":
            import oxipng
            new = oxipng.optimize_from_memory(old, level=3, strip=oxipng.StripChunks.none())
        elif old[:2] == b"\xff\xd8":
            import mozjpeg_lossless_optimization as mz
            new = mz.optimize(old, copy=mz.COPY_MARKERS.ALL)
        else:
            return rel, len(old), len(old), "kept: the name does not match the format"
        if len(new) > len(old) * (1 - LOSSLESS_SAVING):
            return rel, len(old), len(old), "kept: already packed well"
        with Image.open(io.BytesIO(old)) as a, Image.open(io.BytesIO(new)) as b:
            if a.size != b.size or getattr(a, "n_frames", 1) != 1 or any(a.info.get(k) != b.info.get(k) for k in
                                                                         ("gamma", "icc_profile", "exif", "transparency")):
                return rel, len(old), len(old), "kept: format"
            if any(str(i.mode).startswith("I") for i in (a, b)):   # 16 bits a channel: Pillow cannot compare it here
                return rel, len(old), len(old), "kept: 16 bits"
            x, y = (i.convert("CMYK" if a.mode == "CMYK" else "RGBA") for i in (a, b))
            if x.tobytes() != y.tobytes():
                return rel, len(old), len(old), "kept: a pixel would change"
        if write:
            p.write_bytes(new)
        return rel, len(old), len(new), "same pixels"
    except Exception as exc:
        return rel, len(old), len(old), f"kept: {type(exc).__name__}: {exc}"


# ---------------------------------------------------------------- PDFs

def has_credentials(path):
    """A signed Content Credentials record (who made it, with which tool): any change would break the signature."""
    import pymupdf
    with pymupdf.open(path) as d:
        return any("Content Credentials" in n for n in d.embfile_names())


def drawn_sizes(path):
    """Largest size (points) each picture object is drawn at, over all pages."""
    import pymupdf
    out = {}
    with pymupdf.open(path) as d:
        for page in d:
            for im in page.get_image_info(xrefs=True):
                b, x = im["bbox"], im["xref"]
                if x:
                    o = out.get(x, (0, 0))
                    out[x] = (max(o[0], b[2] - b[0]), max(o[1], b[3] - b[1]))
    return out


def slim_image(obj, pts):
    """Compress one picture object of a PDF in place (never a transparency mask: the caller leaves those out)."""
    from PIL import Image
    import pikepdf
    raw = len(obj.read_raw_bytes())
    if raw < 15000 or obj.get("/ImageMask") or "/Mask" in obj or "/Decode" in obj or int(obj.get("/BitsPerComponent", 8)) != 8:
        return 0
    cs = obj.get("/ColorSpace")
    n = {"/DeviceRGB": 3, "/DeviceGray": 1}.get(str(cs)) or (int(cs[1].get("/N", 0)) if isinstance(cs, pikepdf.Array) and
                                                            str(cs[0]) == "/ICCBased" else 0)
    if n not in (1, 3):
        return 0
    w, h = int(obj.Width), int(obj.Height)
    dct = "DCT" in str(obj.get("/Filter"))
    if dct:
        im = Image.open(io.BytesIO(obj.read_raw_bytes()))
        if im.mode != ("RGB" if n == 3 else "L"):
            return 0
        im.load()
    else:
        data = obj.read_bytes()
        if len(data) != w * h * n:
            return 0
        im = Image.frombytes("RGB" if n == 3 else "L", (w, h), data)
    target = im
    dpi = min(w / (pts[0] / 72), h / (pts[1] / 72)) if pts and min(pts) > 1 else 0
    k = max(PDF_DPI / dpi, PDF_MIN_PX / max(w, h)) if dpi else 1
    if k < 0.8:
        target = im.resize((round(w * k), round(h * k)), Image.LANCZOS)
    for q in PDF_Q:
        buf = io.BytesIO()
        target.save(buf, "JPEG", quality=q, optimize=True, progressive=False, subsampling=0 if q > 82 else 2)
        if len(buf.getvalue()) > raw * (1 - MIN_SAVING):
            return 0
        if looks_same(target, Image.open(io.BytesIO(buf.getvalue())), PDF_MEAN, 0.80):
            break
    else:
        return 0
    obj.write(buf.getvalue(), filter=pikepdf.Name("/DCTDecode"))   # also drops /DecodeParms
    obj.Width, obj.Height = target.size
    return raw - len(buf.getvalue())


def slim_logo(obj, pts):
    """A logo or cut-out with transparency: never JPEG. Its pixels go down to 300 dpi, stored without loss."""
    from PIL import Image
    import pikepdf
    mask, w, h = obj.SMask, int(obj.Width), int(obj.Height)
    if not pts or min(pts) <= 1 or "/Matte" in mask or "DCT" in str(obj.get("/Filter")) + str(mask.get("/Filter")) or \
            (int(mask.Width), int(mask.Height)) != (w, h) or int(obj.get("/BitsPerComponent", 0)) != 8 or int(mask.get("/BitsPerComponent", 0)) != 8:
        return
    k = PDF_LOGO_DPI / min(w / (pts[0] / 72), h / (pts[1] / 72))
    rgb, a = obj.read_bytes(), mask.read_bytes()
    if k > 0.8 or len(rgb) != w * h * 3 or len(a) != w * h:
        return
    im = Image.frombytes("RGB", (w, h), rgb).convert("RGBA")
    im.putalpha(Image.frombytes("L", (w, h), a))
    im = im.resize((round(w * k), round(h * k)), Image.LANCZOS)   # Pillow weighs colours by transparency: no dark edge
    for o, data in ((obj, im.convert("RGB").tobytes()), (mask, im.getchannel("A").tobytes())):
        o.write(zlib.compress(data, 9), filter=pikepdf.Name("/FlateDecode"))
        o.Width, o.Height = im.size


def repack(obj):
    """The same pixels of a logo, mask or drawing, packed as PNG does it (each row stored as the difference to its neighbours)."""
    import numpy as np
    import pikepdf
    n = {"/DeviceRGB": 3, "/DeviceGray": 1}.get(str(obj.get("/ColorSpace"))) or \
        (int(obj.ColorSpace[1].get("/N", 0)) if isinstance(obj.get("/ColorSpace"), pikepdf.Array) and str(obj.ColorSpace[0]) == "/ICCBased" else 0)
    if not n or str(obj.get("/Filter")) != "/FlateDecode" or int(obj.get("/BitsPerComponent", 0)) != 8:
        return
    w, h, raw, data = int(obj.Width), int(obj.Height), len(obj.read_raw_bytes()), obj.read_bytes()
    if len(data) != w * h * n:
        return
    a = np.frombuffer(data, np.uint8).reshape(h, w * n).astype(np.int16)
    left = np.pad(a, ((0, 0), (n, 0)))[:, :-n]
    up = np.pad(a, ((1, 0), (0, 0)))[:-1]
    rows = [(a - x).astype(np.uint8) for x in (0 * a, left, up, (left + up) // 2)]   # PNG filters 0, 1, 2, 3
    cost = np.stack([np.minimum(r, 256 - r.astype(np.int16)).sum(1) for r in rows])
    best = min((zlib.compress(np.concatenate([np.array([k], np.uint8).repeat(h)[:, None] if isinstance(k, int) else k[:, None].astype(np.uint8),
                np.stack(rows)[k if isinstance(k, np.ndarray) else np.full(h, k), np.arange(h)]], 1).tobytes(), 9)
                for k in (0, 1, 2, 3, cost.argmin(0))), key=len)
    if len(best) < raw * 0.95:
        obj.write(best, filter=pikepdf.Name("/FlateDecode"),
                  decode_parms=pikepdf.Dictionary(Predictor=15, Colors=n, BitsPerComponent=8, Columns=w))


def merge_twins(pdf):
    """A font or picture that is in the file several times is kept once."""
    import pikepdf
    first, twin = {}, {}
    for o in pdf.objects:
        if isinstance(o, pikepdf.Stream) and len(o.read_raw_bytes()) > 2000:
            key = (o.read_raw_bytes(), str(sorted((k, v.unparse() if hasattr(v, "unparse") else v) for k, v in o.stream_dict.items() if k != "/SMask")),
                   digest(o.SMask.read_raw_bytes()) if "/SMask" in o else "")
            if first.setdefault(key, o).objgen != o.objgen:
                twin[o.objgen] = first[key]

    def swap(c):
        for k, v in (list(c.items()) if isinstance(c, pikepdf.Dictionary) else list(enumerate(c))):
            if isinstance(v, pikepdf.Object) and v.is_indirect and v.objgen in twin:
                c[k] = twin[v.objgen]
            elif isinstance(v, (pikepdf.Dictionary, pikepdf.Array)) and not v.is_indirect:
                swap(v)
    if twin:
        for o in pdf.objects:
            if isinstance(o, pikepdf.Stream):
                swap(o.stream_dict)
            elif isinstance(o, (pikepdf.Dictionary, pikepdf.Array)):
                swap(o)


def facts(path):
    """What must not change: pages, page sizes, text, links, bookmarks, fonts, title and attachments."""
    import pymupdf
    with pymupdf.open(path) as d:
        pages = []
        for p in d:
            links = sorted((l.get("uri") or str(l.get("page")), tuple(round(v, 1) for v in l["from"])) for l in p.get_links())
            fonts = sorted((f[3], f[2], f[1]) for f in p.get_fonts(full=True))
            pages.append((tuple(round(v, 2) for v in p.rect), p.get_text(), links, fonts))
        return pages, d.get_toc(), {k: v for k, v in d.metadata.items() if k != "format"}, d.embfile_names()


def same_look(a, b):
    """Every page rendered at 110 dpi before and after. -> lowest page similarity"""
    import pymupdf
    from PIL import Image
    low = 1.0
    with pymupdf.open(a) as x, pymupdf.open(b) as y:
        for p, q in zip(x, y):
            i, j = (Image.frombytes("RGB", (m.width, m.height), m.samples) for m in (p.get_pixmap(dpi=110), q.get_pixmap(dpi=110)))
            if i.tobytes() == j.tobytes():
                continue
            if color_shift(i, j) > 5:
                return 0.0
            low = min(low, ssim(i, j)[0])
    return low


def do_pdf(rel, write=True):
    """-> (rel, bytes before, bytes after, note)"""
    import pikepdf
    p = ROOT / rel
    size = p.stat().st_size
    tmp = p.with_name(p.name + ".slim")
    try:
        if b"c2pa" in p.read_bytes().lower() or has_credentials(p):
            return rel, size, size, "kept: signed Content Credentials"
        if write and any(pdf_links.fix(p)):   # made by an older copy of make_pdf.py: links into the folder of that computer
            size = p.stat().st_size
        sizes = drawn_sizes(p)
        with pikepdf.open(p) as pdf:
            if pdf.is_encrypted:
                return rel, size, size, "kept: encrypted"
            pics = [o for o in pdf.objects if isinstance(o, pikepdf.Stream) and o.get("/Subtype") == "/Image"]
            masks = {o.SMask.objgen for o in pics if "/SMask" in o}
            for o in pics:
                if "/SMask" in o:
                    slim_logo(o, sizes.get(o.objgen[0]))
                elif o.objgen not in masks:
                    slim_image(o, sizes.get(o.objgen[0]))
            for o in pics:
                repack(o)
            merge_twins(pdf)
            pdf.save(tmp, compress_streams=True, recompress_flate=True,
                     object_stream_mode=pikepdf.ObjectStreamMode.generate)
        new = tmp.stat().st_size
        if new > size * (1 - PDF_SAVING):
            return rel, size, size, "kept: saving under 5%"
        if facts(p) != facts(tmp):
            return rel, size, size, "kept: text, links, fonts or pages would change"
        look = same_look(p, tmp)
        if look < PDF_PAGE:
            return rel, size, size, f"kept: a page would look different ({look:.3f})"
        if write:
            os.replace(tmp, p)
        return rel, size, new, f"lowest page similarity {look:.4f}"
    except Exception as exc:
        return rel, size, size, f"kept: {type(exc).__name__}: {exc}"
    finally:
        tmp.unlink(missing_ok=True)


def slim_new_pdf(dest):
    """Last step of a PDF builder (make_pdf.py): the same compression, and a warning above 3 MB."""
    rel = pathlib.Path(dest).resolve().relative_to(ROOT).as_posix()
    try:
        import pikepdf, pymupdf, numpy   # noqa: F401
        _, a, b, note = do_pdf(rel)
        print(f"  pictures inside: {a // 1000} -> {b // 1000} KB ({note})")
    except ImportError as exc:
        print(f"  not compressed here ({exc.name} is missing: pip install pikepdf pymupdf numpy); the nightly run will do it")
    size = (ROOT / rel).stat().st_size
    if size > PDF_WARN:
        print(f"::warning::{rel} is {size / 1e6:.1f} MB (limit 3 MB): use fewer or smaller pictures")


# ---------------------------------------------------------------- which files

def published_filter(cfg):
    """A test for "GitHub Pages publishes this path", from the text of _config.yml (same rules as pages_trim.py)."""
    from pages_trim import config_lists
    inc, exc = config_lists(cfg)
    exc = set(exc) | {"Gemfile", "Gemfile.lock", "node_modules", "vendor/bundle", "vendor/cache", "vendor/gems", "vendor/ruby"}

    def test(rel):
        segs = rel.split("/")
        if any(s.startswith((".", "_")) for s in segs) and \
                not any(rel == i or rel.startswith(i + "/") or ("/" + i + "/") in ("/" + rel) for i in inc):
            return False
        return not any("/".join(segs[:k]) in exc for k in range(1, len(segs) + 1))
    return test


def git(*a):
    return subprocess.run(["git", *a], cwd=ROOT, capture_output=True, text=True, check=True).stdout


def telegram_text():
    """Everything that names a picture for Telegram: posts, admin requests, and the workflows themselves."""
    files = [*(ROOT / "telegram").glob("*.md"), *(ROOT / "telegram").glob("admin/**/*.json"),
             *(ROOT / ".github/workflows").glob("*.yml")]
    return "\n".join(f.read_text(encoding="utf-8", errors="ignore") for f in files)


def candidates(kind, everything):
    test, done = published_filter((ROOT / "_config.yml").read_text(encoding="utf-8")), state()
    tracked = [r for r in git("ls-files", "-z").split("\0") if r]
    fresh = set()
    if not everything:
        if git("rev-parse", "--is-shallow-repository").strip() == "true" and "--allow-shallow" not in sys.argv:
            sys.exit("media slim: needs the git history (fetch-depth: 0) to leave recent files alone")
        fresh = set(git("-c", "core.quotepath=off", "log", f"--since={SETTLE_DAYS}.days", "--name-only", "--pretty=format:").splitlines())
    tg, pages = "", ""
    if kind == "lossless":
        tg = telegram_text()
    if kind == "pictures":
        from pages_trim import corpus
        tg, pages = telegram_text(), corpus(media=True)   # a picture no page names may be somebody's original: left alone
    week = set(git("-c", "core.quotepath=off", "log", "--since=7.days", "--diff-filter=A", "--name-only", "--pretty=format:").splitlines()) \
        if kind == "pictures" and not everything else set()
    for rel in tracked:
        p = ROOT / rel
        low = rel.lower()
        if kind == "pdf":
            if not (rel.startswith("pdf/") and low.endswith(".pdf")):
                continue
        elif kind == "lossless":
            if not low.endswith((".png", ".jpg", ".jpeg")) or rel.startswith(("telegram/", "assets/books/")) or rel in tg:
                continue
        elif not low.endswith((".webp", ".jpg", ".jpeg")) or SOURCES.search(rel):
            continue
        if rel in fresh or not p.is_file() or not test(rel):
            continue
        if kind == "pictures" and (p.stat().st_size <= (NEW_BYTES if rel in week else PIC_BYTES) or rel in tg or rel not in pages):
            continue
        e = done.get(rel)
        if e and e.get("ll" if kind == "lossless" else "sha") == digest(p.read_bytes()):
            continue
        yield rel


def run(kind, files, write, budget=None):
    job = {"pdf": do_pdf, "pictures": do_picture, "lossless": do_lossless}[kind]
    done, a, b, changed, t0 = state(), 0, 0, 0, time.time()
    before = {rel: digest((ROOT / rel).read_bytes()) for rel in files} if kind == "lossless" else {}
    with ProcessPoolExecutor() as ex:
        todo = {rel: ex.submit(job, rel, write) for rel in files}
        for rel, f in todo.items():
            if budget and time.time() - t0 > budget:   # the rest waits for the next night
                if f.cancel():
                    continue
            _, old, new, note = f.result()
            a, b, changed = a + old, b + new, changed + (new < old)
            print(f"{old / 1000:8.0f} -> {new / 1000:6.0f} KB  {rel}  {note}", flush=True)
            if write:
                now = digest((ROOT / rel).read_bytes())
                if kind == "lossless":   # keeps what the lossy step noted, so that step never handles the file twice
                    e = done.setdefault(rel, {})
                    if e.get("sha") and e["sha"] == before[rel]:
                        e.update(sha=now, to=new)
                    e["ll"] = now
                else:
                    done[rel] = {"sha": now, "from": old, "to": new}
    if write and files:
        STATE.write_text(json.dumps(dict(sorted(done.items())), indent=0) + "\n", encoding="utf-8")
    line = f"{dict(pdf='PDFs', pictures='Pictures', lossless='PNG and JPEG, no loss')[kind]}: {len(files)} new, {changed} made lighter, {a / 1e6:.1f} -> {b / 1e6:.1f} MB"
    print(line)
    summary(f"- {line}")


# ---------------------------------------------------------------- the nightly report

def summary(text):
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as fh:
            fh.write(text + "\n")


def sizes_now():
    test = published_filter((ROOT / "_config.yml").read_text(encoding="utf-8"))
    rows = [(r, (ROOT / r).stat().st_size) for r in git("ls-files", "-z").split("\0") if r and (ROOT / r).is_file()]
    return sum(s for r, s in rows if test(r)), sum(s for _, s in rows)


def sizes_before(days):
    """(published, repository) bytes of main that many days ago, from the GitHub API: file sizes without downloading."""
    def api(u):
        return json.loads(subprocess.run(["gh", "api", f"repos/{os.environ['GITHUB_REPOSITORY']}/{u}"], capture_output=True,
                                         text=True, check=True).stdout)
    when = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(time.time() - days * 86400))
    sha = api(f"commits?sha=main&until={when}&per_page=1")[0]["sha"]
    tree = api(f"git/trees/{sha}?recursive=1")
    if tree["truncated"]:
        raise RuntimeError("file list too long")
    test = published_filter(base64.b64decode(api(f"contents/_config.yml?ref={sha}")["content"]).decode())
    rows = [(x["path"], x["size"]) for x in tree["tree"] if x["type"] == "blob"]
    return sum(s for r, s in rows if test(r)), sum(s for _, s in rows)


def report():
    pub, repo = sizes_now()
    lines = [f"- Published site (estimate; the real build is about 8 MB more): {pub / 1e6:.0f} MB. Repository files: {repo / 1e6:.0f} MB."]
    for days in (1, 7):
        try:
            p, r = sizes_before(days)
            lines.append(f"- Growth over {days} day{'s' if days > 1 else ''}: published {(pub - p) / days / 1e6:+.1f} MB a day, "
                         f"repository {(repo - r) / days / 1e6:+.1f} MB a day.")
        except Exception as exc:
            lines.append(f"- Growth over {days} day(s): not measured ({type(exc).__name__}).")
    import media_site
    lines += media_site.report()
    import pdf_media
    lines += pdf_media.report()
    if pub > SIZE_WARN_MB * 1e6:
        msg = f"The published site is {pub / 1e6:.0f} MB, over the {SIZE_WARN_MB} MB warning line (GitHub Pages limit 1 GB)."
        print(f"::warning::{msg}")
        lines.append(f"- WARNING: {msg}")
    print("\n".join(lines))
    summary("### Site size\n" + "\n".join(lines))


if __name__ == "__main__":
    sys.path.insert(0, str(ROOT / "scripts"))
    opts = {a for a in sys.argv[1:] if a.startswith("--")}
    paths = [a for a in sys.argv[1:] if not a.startswith("--")]
    for kind in ("pdf", "pictures", "lossless"):
        if "--" + kind in opts:
            files = paths or list(candidates(kind, "--all" in opts))
            run(kind, files, "--check" not in opts, budget=1200 if "--nightly" in opts else None)
    if "--report" in opts:
        report()
