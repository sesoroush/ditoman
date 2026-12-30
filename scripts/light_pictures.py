#!/usr/bin/env python3
"""Phones get the picture that is sharp enough for them, not the largest one (30 Dec 2026). Two rules, on every page:

1. A picture shown through a plain <img src> is one large file for every screen: a 1600 px photo of 150 to 1,100 KB, of which
   a phone needs 720 px. It gets a light copy.
2. Where a tag already offers several widths, a phone with a 3x screen (every recent iPhone) took the largest: three times the
   weight of the next one, for a difference nobody sees at that size. It now takes the file that is 2x sharp (cap()). The
   sizes that the builders write stay honest: how wide the picture is really drawn.

  make()            writes <name>-w720.webp next to it (make_thumbs.py calls this in Search upkeep)
  put(text, name)   both rules: names the light copy in the tag, so a phone fetches it (every other screen keeps the full
                    picture, except on the pages in SLOTS, whose cards are small on a computer too), and caps the 3x screens
  take(text)        the page as it was, byte for byte

media_site.served() calls put() in the last step of the page builds and media_site.local() calls take() in the first, so no
builder and no hand edit meets these attributes. The layout never changes: a picture without a fixed width takes its size
from what the tag says, so only a tag with a width, or in a box whose style sets it (BOX), is touched. Every changed Persian
and English page was compared before and after at 390 px, and a sample at 1440 px, on 30 Dec 2026; a new kind of box is left
alone until it has been looked at. A script that changes the src of such a picture has to take its srcset out (build_unesco.py).

  python3 scripts/light_pictures.py          write the copies that are missing
"""
import functools
import json
import multiprocessing
import pathlib
import re

from picture_size import image_size

ROOT = pathlib.Path(__file__).resolve().parent.parent
ON = True   # False = every page as it was: the next Search upkeep takes both rules out. Do this before removing any file or code
MIN_BYTES, MIN_WIDTH, LIGHT = 60 * 1024, 1000, 720
# width of a light copy: the share of a phone's width the tag says it fills. That is a third of the copy on the widest phone
# (440 px), so that a 3x screen takes it too: on a photo 2x is sharp, and the next file is the full picture.
PHONE = {720: 54, 560: 42, 480: 36, 320: 24}
FULL = "1200px"   # what the tag says for every other screen: the full picture, as before
# pages whose cards are small on every screen, measured at 320 to 1440 px: page, folder, light width by the width of the
# picture, and the widest card on a computer
SLOTS = (
    ("art-", "assets/art/", {1000: 720}, "360px"),
    ("iran-unesco.", "iran/tourism/unesco/", {1000: 720}, "580px"),
    ("iran.", "img/iran-visual/", {900: 560, 800: 480}, "520px"),
    ("markets-atlas.", "img/markets-atlas/", {700: 480}, "363px"),
    ("tools.", "img/tools/", {420: 320}, FULL),
)
LAST_TILE = re.compile(r"(?:(?!<a\b).)*?</a>\s*</div>", re.S)   # of a grid of tools: it may fill the whole row, and keeps the full picture
# boxes whose style sheet sets the width of the picture in them, and the one that shows it at its own size: there the light copy
# goes in a <picture>, 480 px wide by its own word, which is more than any phone gives it
BOX = re.compile(r'<(?:figure|div|a)(?: id="[^"]*")? class="(?:k-shot|hero-image|ir-figure|ir-art|ir-coart|featured|home-tile|hm-area)\b[^"]*"[^>]*>\s*(?:<a [^>]*>\s*)?$|<button [^>]*data-src="[^"]*"[^>]*>\s*$')
OWN_SIZE = re.compile(r'<div class="un-main">\s*$')
IMG = re.compile(r'<img\b(?=[^>]*?\ssrc="([^"]+)")(?![^>]*\ssrcset=)([^>]*)>')
SEVERAL = re.compile(r'<img\b(?=[^>]*?\ssrcset="([^"]+)")(?=[^>]*?\ssizes="([^"]+)")[^>]*>')
DENSE = "(max-width: 600px) and (min-resolution: 2.6dppx) "
MARK = re.compile(r' data-light srcset="[^"]*" sizes="[^"]*"|<picture data-light[^>]*><source[^>]*>|</picture><!--light-->|'
                  + re.escape(DENSE) + r"\d+(?:vw|px), ")
LAZY = ' loading="lazy"'
NAME = re.compile(r"[\w./@+~-]+\.(?:webp|jpe?g|png)", re.I)
ZOOMED = re.compile(r"(?:^|/)(?:chart|infographic|timeline|map)\b[^/]*$")   # small text that readers zoom into: always the full picture


def slot(page, picture):
    return next((s for s in SLOTS if page.startswith(s[0]) and picture.startswith(s[1])), None)


def light_width(page, picture, width):
    """How wide the light copy of a picture is on this page, or None: small enough already, or one to zoom into."""
    if ZOOMED.search(picture):
        return None
    s = slot(page, picture)
    if s:
        return next((light for least, light in sorted(s[2].items(), reverse=True) if width >= least), None)
    return LIGHT if width >= MIN_WIDTH else None


def copy_of(picture, light):
    return re.sub(r"\.\w+$", f"-w{light}.webp", picture)


@functools.lru_cache(None)
def width_of(picture):
    size = image_size(ROOT / picture)
    return size[0] if size else 0


@functools.lru_cache(None)
def there(path):
    return (ROOT / path).is_file()


def box(m):
    """What sets the width of this picture: "fixed" (its tag, or the style of its box), "own" (the file) or None (not known)."""
    if re.search(r'\swidth="\d', m.group(0)):
        return "fixed"
    before = re.sub(r"(?:<img\b[^>]*>\s*)+$", "", m.string[max(0, m.start() - 1500):m.start()])   # a pair of languages in one box
    return "fixed" if BOX.search(before) else "own" if OWN_SIZE.search(before) else None


def tags(text):
    """(match, picture, own size?) of the plain picture tags of a page that a light copy can serve."""
    for m in IMG.finditer(text):
        kind = box(m) if NAME.fullmatch(m.group(1)) else None
        if kind:
            yield m, m.group(1), kind == "own"


@functools.lru_cache(None)
def drawn(sizes, screen=390):
    """(width on a phone, "vw" or "px") that a sizes attribute gives, or None when it is written another way."""
    for part in sizes.split(","):
        m = re.fullmatch(r"\s*(?:\((max|min)-width:\s*(\d+)px\)\s+)?(\d+(?:\.\d+)?)(vw|px)\s*", part)
        if not m:
            return None
        if not m.group(1) or (screen <= int(m.group(2)) if m.group(1) == "max" else screen >= int(m.group(2))):
            return (float(m.group(3)) * (screen / 100 if m.group(4) == "vw" else 1), m.group(4))
    return None


def cap(m):
    """A 3x phone: the smallest file that is about 2x sharp, instead of the next larger one. Safari takes the first file of at
    least 3 pixels a point, so the width it is told is a third of the file (vw: on the widest phone, 440 px)."""
    files = sorted(int(w) for w in re.findall(r"\s(\d+)w\b", m.group(1)))
    width, unit = drawn(m.group(2)) or (0, "")
    enough = next((w for w in files if w >= 1.75 * width), None)
    if not width or not enough or enough == files[-1] or enough >= 3 * width * (440 / 390 if unit == "vw" else 1) or box(m) != "fixed":
        return m.group(0)
    told = f"{enough * 100 // (3 * 440)}vw" if unit == "vw" else f"{enough // 3 - 1}px"
    return m.group(0).replace(' sizes="', f' sizes="{DENSE}{told}, ', 1)


def put(text, name="page.html"):
    if not ON:
        return text
    text = SEVERAL.sub(cap, text)
    out, at = [], 0
    for m, picture, own in tags(text):
        width = width_of(picture)
        light = light_width(name, picture, width)
        if not light or not there(copy_of(picture, light)) or picture.startswith("img/tools/") and LAST_TILE.match(text, m.end()):
            continue
        small, s = copy_of(picture, light), slot(name, picture)
        if own:
            tag = (f'<picture data-light style="display:contents"><source media="(max-width: 600px)" srcset="{small} {light / 480:g}x" />'
                   f'{m.group(0)}</picture><!--light-->')
        else:
            # loading="lazy" stays the first word of the tag: Chrome's preload scanner otherwise fetches it at once (build_seo.lazy_first)
            lazy = LAZY if m.group(2).startswith(LAZY) else ""
            tag = (f'<img{lazy} data-light srcset="{small} {light}w, {picture} {width}w" '
                   f'sizes="(max-width: 600px) {PHONE[light]}vw, {s[3] if s else FULL}"{m.group(2)[len(lazy):]}>')
        out += [text[at:m.start()], tag]
        at = m.end()
    return "".join(out) + text[at:] if out else text


def take(text):
    return MARK.sub("", text)


def _wanted(page):
    """The pictures of a page that need a light copy: {(picture, light width)}."""
    import media_site
    out = set()
    for _, picture, _ in tags(media_site.read(page)):
        file = ROOT / picture
        light = light_width(page.name, picture, width_of(picture))
        if light and file.is_file() and file.stat().st_size >= (MIN_BYTES if light == LIGHT else MIN_BYTES // 2):
            out.add((picture, light))
    return out


def clear(im):
    return "A" in im.getbands() or "transparency" in im.info


def shows(light, big, limit=170):
    """Is this light copy still the picture of the large file? After a checkout the dates say nothing, and a cover may be
    corrected under the same name. Measured on 100 covers: compression alone moves this under 75, one changed stroke of
    a digit over 105 (limit 90). A photo has no text, only more detail: another photo gives over 200."""
    from PIL import Image, ImageChops
    if not light.exists():
        return False
    try:
        Image.open(light).load()
    except Exception:   # noqa: BLE001  (a damaged copy is written again)
        return False
    with Image.open(light) as a, Image.open(big) as b:
        a, b = (Image.alpha_composite(Image.new("RGBA", im.size, "#090909"), im.convert("RGBA")) if clear(im) else im for im in (a, b))
        a, b = (im.convert("RGB").resize((240, 240), Image.LANCZOS) for im in (a, b))
    return max(top for _, top in ImageChops.difference(a, b).getextrema()) < limit


def write(job):
    """One copy. A picture that cannot be read gets none (the page then shows the picture itself) and never stops the run."""
    try:
        return _write(*job)
    except Exception as e:   # noqa: BLE001
        print(f"::warning::light copy of {job[0].relative_to(ROOT)} not made: {e}")
        job[1].unlink(missing_ok=True)
        return 0


def _write(big, out, width, quality, limit):
    from PIL import Image
    if shows(out, big, limit):
        return 0
    with Image.open(big) as im:
        im = im.convert("RGBA" if clear(im) else "RGB")
        im.resize((width, round(im.height * width / im.width)), Image.LANCZOS).save(out, "WEBP", quality=quality, method=6)
    if out.stat().st_size > big.stat().st_size * 0.7:   # the picture is light already
        out.unlink()
        return 0
    return 1


def make():
    """Write the copies that are missing, and those whose picture has changed. -> how many"""
    import media_site
    jobs = {}
    # covers over 60 KB that stand on the topic pages (their story has no editorial photo): on a phone 480 px looks the same
    # as the 900 px card at a third of the weight, where the 240 px thumb is soft. build_front.cover() names them
    index = json.loads(media_site.read(ROOT / "search-index.json"))
    photos = json.loads((ROOT / "data" / "photos.json").read_text(encoding="utf-8"))
    for card in {x.get(k) or "" for x in index if x["u"][:-5] not in photos for k in ("i", "ie")}:
        if re.fullmatch(r"social/[^/]+/(?:en-)?card\.webp", card) and (ROOT / card).exists() and (ROOT / card).stat().st_size >= MIN_BYTES:
            jobs[ROOT / card.replace("card.webp", "card-480.webp")] = (ROOT / card, 480, 78, 90)
    # the entry and area photos of the home page (home_page.py), older report photos and lesson photos (build_front.cover)
    for pattern, width in (("img/home/entry-*.webp", 480), ("img/home/area-*.webp", 320), ("photos/*/photo-800.webp", 400), ("photos/learn100/p*.jpg", 400)):
        for big in ROOT.glob(pattern):
            if not re.search(r"-\d{3}$", big.stem.removesuffix("-800")):
                jobs[big.with_name(f"{big.stem.removesuffix('-800')}-{width}.webp")] = (big, width, 74, 170)
    with multiprocessing.get_context("fork").Pool() as pool:
        for picture, light in set().union(*pool.map(_wanted, sorted(ROOT.glob("*.html")), chunksize=32)):
            jobs[ROOT / copy_of(picture, light)] = (ROOT / picture, light, 76, 170)
        return sum(pool.map(write, [(j[0], out, *j[1:]) for out, j in sorted(jobs.items())], chunksize=4))


def daily(days):
    """The picture of a day in the press and world digests (text on a 2132 px page, 540 KB): a 720 px copy, 100 KB, named in
    the list that the page reads. press/build.py calls this; a day without a copy shows the full picture. -> copies written"""
    made = 0
    for d in days:
        for key in ("post", "post_en"):
            big = ROOT / (d.get(key) or "-")
            small = big.with_name(f"{big.stem}-w{LIGHT}.webp")
            if big.is_file():
                made += write((big, small, LIGHT, 76, 90))
            d.pop(key + "_light", None)
            if ON and small.is_file():
                d[key + "_light"] = small.relative_to(ROOT).as_posix()
    return made


if __name__ == "__main__":
    print(f"{make()} light copies written")
