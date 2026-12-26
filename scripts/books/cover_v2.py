#!/usr/bin/env python3
"""Book-summary banner, template v2 (9 Dec 2026, approved layout by Soroush): 16:9 card, 1600 x 900.

Dark header (field label, logo, address) with a gold line; left, the jacket on a linen desk; right, the field and
first-print year, the title in two lines, the authors, one question that hooks the reader, and a footer with the D mark,
the English title and "N lessons - M minutes".

Texts come from scripts/books/data/<slug>/meta.json -> "cover" (gold, white = the two title lines; hook = the question;
bullets[0] is the fallback hook) and data/books/catalog.json (authors, year, English title). The desk background is
brand/book-desk.jpg when it exists, otherwise a generated linen texture (assets/books-template/linen.jpg).

  python3 scripts/books/cover_v2.py <slug> [out_dir]
Writes post.png (1600x900), post.webp, card.webp (1200x675) and thumb.webp (240x240) next to the old files.
"""
import html, json, pathlib, sys

from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
sys.path.append(str(ROOT / "scripts"))
import media_slim  # noqa: E402
FA = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")
F = (ROOT / "fonts" / "iranyekanx").as_uri()
PF = (ROOT / "scripts" / "report" / "fonts").as_uri()
LOGO = (ROOT / "brand" / "logo" / "ditoman-fa-v2-dark.png").as_uri()
DMARK = (ROOT / "brand" / "logo" / "ditoman-d-on-dark.png").as_uri()
LINEN = ROOT / "assets" / "books-template" / "linen.jpg"


def make_linen():
    """A warm linen desk: fine woven grain, soft light from the upper left, vignette."""
    import numpy as np
    LINEN.parent.mkdir(parents=True, exist_ok=True)
    w, h = 800, 800
    rng = np.random.default_rng(7)
    base = np.array([190, 178, 156], dtype=float)
    yy, xx = np.mgrid[0:h, 0:w]
    weave = 3 * rng.normal(size=(h, w))
    slub_h = rng.normal(size=(h, 1)) * 3.5      # horizontal threads
    slub_v = rng.normal(size=(1, w)) * 3      # vertical threads
    light = 22 * (1 - (xx / w * 0.6 + yy / h * 0.4)) - 8
    vig = -38 * (((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (h / 2)) ** 2) / 2
    arr = base[None, None, :] + (weave + slub_h + slub_v + light + vig)[..., None] * np.array([1, 0.98, 0.93])
    from PIL import ImageFilter
    Image.fromarray(np.clip(arr, 0, 255).astype("uint8")).convert("RGB").filter(ImageFilter.GaussianBlur(0.8)).save(LINEN, quality=92)


# the site's standard desk colours, one per book field
DESK = {"red": "#E5383B", "orange": "#F5A100", "blue": "#2F6BFF", "green": "#1FA463", "violet": "#7B4DFF",
        "teal": "#0B8F88", "brick": "#C44B27"}
FIELD_DESK = {"crypto": "orange", "investing": "orange", "trade": "orange", "fintech": "violet", "philosophy": "violet",
              "future": "violet", "economics": "teal", "science": "teal", "water": "teal", "development": "green",
              "clean-energy": "green", "technology": "blue", "programming": "blue", "law": "blue",
              "resources": "brick", "culture": "brick", "political-economy": "red",
              "architecture": "brick", "health": "green", "household": "orange", "iran-mideast": "brick"}


def facts(meta):
    """The most useful book-specific fact for the footer: the first stat that is not the year, the 10-lesson frame or the
    reading time (those are the same for every book and say nothing)."""
    for v, _en, label, *_ in meta.get("stats", []):
        if any(w in label for w in ("سال انتشار", "چاپ اول", "نخست", "درس", "خلاصه")) or "دقیقه" in v or "درس" in v:
            continue
        return v, label
    return None


def e(s):
    return html.escape(str(s))


def fa(n):
    return str(n).translate(FA)


def page_html(slug, meta, book, cat):
    c = meta["cover"]
    desk = ROOT / "brand" / "book-desk.jpg"
    if not desk.exists():
        if not LINEN.exists():
            make_linen()
        desk = LINEN
    jacket = ROOT / "assets" / "books" / f"{slug}.jpg"
    tags = c.get("tags") or []
    field = c.get("field") or (" و ".join(tags[:2]) if len(tags) >= 2 else (tags[0] if tags else cat))
    year = book.get("year") if book else None
    authors = " و ".join(a.strip() for a in (book["authors_fa"].replace("،", ",").split(",")))if book else c.get("author", "")
    hook = c.get("hook") or (c.get("bullets") or [c.get("teal", "")])[0]
    en = book["en"] if book else ""
    accent = DESK[FIELD_DESK.get(book["cat"], "orange")] if book else DESK["orange"]
    fact = facts(meta)
    fact_html = f'<b>{e(fact[0])}</b><span>{e(fact[1])}</span>' if fact else ""
    t2 = f'<span class="w">{e(c["white"])}</span>' if c.get("white") else ""
    return f"""<!doctype html><html lang="fa" dir="rtl"><head><meta charset="utf-8"><style>
@font-face{{font-family:Y;src:url({F}/IRANYekanXFaNum-Regular.woff2);font-weight:400}}
@font-face{{font-family:Y;src:url({F}/IRANYekanXFaNum-Medium.woff2);font-weight:500}}
@font-face{{font-family:Y;src:url({F}/IRANYekanXFaNum-Bold.woff2);font-weight:700}}
@font-face{{font-family:Y;src:url({F}/IRANYekanXFaNum-ExtraBold.woff2);font-weight:800}}
@font-face{{font-family:Y;src:url({F}/IRANYekanXFaNum-Black.woff2);font-weight:900}}
@font-face{{font-family:Pf;src:url({PF}/PlayfairDisplay-Italic.ttf);font-style:italic;font-weight:400 900}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1600px;height:900px;overflow:hidden;background:#f6f4ee;font-family:Y;color:#101313;position:relative}}
.top{{position:absolute;left:0;right:0;top:0;height:104px;background:#101313;border-bottom:5px solid #e9b23e;display:flex;align-items:center;justify-content:space-between;padding:0 54px;direction:rtl;color:#f2f0ea}}
.top .k{{font-size:30px;font-weight:700;width:420px}}
.top img{{height:58px}}
.top .u{{font-family:Pf;font-style:italic;font-size:30px;color:#c9c8c2;width:420px;direction:ltr}}
.desk{{position:absolute;left:0;top:109px;width:720px;height:686px;background:url({desk.as_uri()}) -398px 0/1205px 686px no-repeat}}
.bk{{position:absolute;left:92px;top:104px;width:{{BW}}px;transform:rotate(-6deg);box-shadow:-4px 14px 26px rgba(40,28,10,.45),0 2px 4px rgba(0,0,0,.35)}}
.bk img{{display:block;width:100%}}
.R{{position:absolute;left:720px;right:0;top:109px;height:686px;padding:0 52px 0 56px;direction:rtl}}
.f1{{display:flex;justify-content:space-between;align-items:center;margin-top:44px;font-size:29px;font-weight:700;color:#525950}}
.f1 b{{display:flex;align-items:center;gap:16px;font-weight:700}}
.f1 b:after{{content:"";width:9px;height:32px;background:{accent};order:2}}
.f1 span{{font-weight:500;font-size:27px;color:#6b6a66}}
.t{{margin-top:44px;font-size:130px;font-weight:900;line-height:1.14;letter-spacing:-.01em}}
.t .w{{display:block}}
.au{{margin-top:6px;font-size:40px;font-weight:800}}
.hr{{margin:26px 0 24px;height:2px;background:#cfcdc6}}
.hk{{font-size:39px;font-weight:500;line-height:1.55;color:#101313}}
.foot{{position:absolute;left:0;right:0;bottom:10px;height:95px;border-top:2px solid #101313;background:#f6f4ee;display:flex;align-items:center;justify-content:space-between;padding:0 54px;direction:rtl}}
.foot .l{{display:flex;align-items:baseline;gap:16px}}
.foot .l b{{font-size:36px;font-weight:900}} .foot .l span{{font-size:28px;font-weight:500;color:#525950}}
.stripe{{position:absolute;left:0;right:0;bottom:0;height:10px;background:{accent}}}
.foot .e{{display:flex;align-items:center;gap:22px;direction:ltr}}
.foot .e img{{width:62px;height:62px}}
.foot .e em{{font-family:Pf;font-style:italic;font-size:34px;color:#525950}}
</style></head><body>
<div class="top"><span class="k">خلاصهٔ کتاب</span><img src="{LOGO}"><span class="u">ditoman.com</span></div>
<div class="desk"><div class="bk"><img src="{jacket.as_uri()}"></div></div>
<div class="R">
 <div class="f1"><b>{e(field)}</b><span>{("چاپ نخست " + fa(year)) if year else ""}</span></div>
 <div class="t"><span class="g">{e(c["gold"])}</span>{t2}</div>
 <div class="au">{e(authors)}</div><div class="hr"></div>
 <div class="hk">{e(hook)}</div>
</div>
<div class="foot"><div class="l">{fact_html}</div><div class="e"><img src="{DMARK}"><em>{e(en)}</em></div></div>
<div class="stripe"></div></body></html>"""


def make(slug, out=None, english=None):
    from playwright.sync_api import sync_playwright
    meta = json.loads((ROOT / "scripts" / "books" / "data" / slug / "meta.json").read_text(encoding="utf-8"))
    cat = json.loads((ROOT / "data" / "books" / "catalog.json").read_text(encoding="utf-8"))
    book = next((b for b in cat["books"] if b["slug"] == slug), None)
    jacket = Image.open(ROOT / "assets" / "books" / f"{slug}.jpg")
    jw, jh = jacket.size
    bw = min(430, int(500 * jw / jh))            # jacket about 500 px tall, never cropped, never wider than 430
    english = (out is None) if english is None else english
    out = pathlib.Path(out) if out else ROOT / "social" / slug
    out.mkdir(parents=True, exist_ok=True)
    tmp = out / "cover2.tmp.html"
    tmp.write_text(page_html(slug, meta, book, "").replace("{BW}", str(bw)).replace("width:{BW}px", f"width:{bw}px"), encoding="utf-8")
    with sync_playwright() as p:
        try:
            b = p.chromium.launch()
        except Exception:  # noqa: BLE001
            b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg = b.new_page(viewport={"width": 1600, "height": 900})
        pg.goto(tmp.as_uri(), wait_until="load")
        pg.evaluate("document.fonts.ready")
        pg.wait_for_timeout(400)
        # A title over two lines, or text that reaches the footer: step the title down from 130 px (never below 90).
        size = pg.evaluate("""()=>{const t=document.querySelector('.t'),h=document.querySelector('.hk'),f=document.querySelector('.foot');
          let s=130; const fits=()=>Math.round(t.getBoundingClientRect().height/(s*1.14))<=2 && h.getBoundingClientRect().bottom<=f.getBoundingClientRect().top-20;
          while(s>90 && !fits()){s-=5; t.style.fontSize=s+'px'}
          return s}""")
        ok = pg.evaluate("""()=>{const r=document.querySelector('.hk').getBoundingClientRect(),f=document.querySelector('.foot').getBoundingClientRect();
          const t=document.querySelector('.t').getBoundingClientRect(),R=document.querySelector('.R').getBoundingClientRect();
          return [Math.round(r.bottom),Math.round(f.top),Math.round(t.left),Math.round(R.left)]}""")
        pg.screenshot(path=str(out / "post.png"), clip={"x": 0, "y": 0, "width": 1600, "height": 900})
        if english:   # the English set (en.webp, en-card.webp, en-thumb.webp) keeps its own square template
            sys.path.insert(0, str(ROOT / "scripts"))
            sys.path.insert(0, str(ROOT / "scripts" / "books"))
            import en_covers
            job = dict(kind="story", page=slug + ".html", folder=slug, title=meta["card_en_title"], dek=meta["sub_en"],
                       kicker="Book summary", accent="yellow", size=(1080, 1080), out=out / "en.png")
            en_covers.render(pg, job)
            en_covers.finish(job)
        b.close()
    tmp.unlink()
    im = Image.open(out / "post.png").convert("RGB")
    im.save(out / "post.png", optimize=True)
    im.save(out / "post.webp", "WEBP", quality=90, method=6); media_slim.fit(out / "post.webp", im)
    im.resize((1200, 675), Image.LANCZOS).save(out / "card.webp", "WEBP", quality=82, method=6)
    im.crop((60, 150, 700, 790)).resize((240, 240), Image.LANCZOS).save(out / "thumb.webp", "WEBP", quality=78, method=6)
    print(f"cover v2 {slug}: title {size}px, hook ends {ok[0]}, footer starts {ok[1]}")
    if ok[0] > ok[1] - 20:
        print("COVER TEXT DOES NOT FIT: shorten the hook or the title")
        return 2
    return 0


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    sys.exit(make(args[0], args[1] if len(args) > 1 else None, english=False if "--no-en" in sys.argv else None))
