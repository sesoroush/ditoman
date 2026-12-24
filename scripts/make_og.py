#!/usr/bin/env python3
"""Default share images (Open Graph), V4.0 identity, 4 Dec 2026.

og-image.jpg  1200x630  the default card for every page without its own image:
              black ground, the Persian and English logos (dark state, white letters on the black disc),
              the saffron line, and the tagline that was already on the old card (text unchanged).
og-home.jpg   1200x630  a view of the homepage top (used by the prices pages), taken from the built site
              at a fixed hour so the logo's sky is the same every time (noon, Lisbon).

The old files are kept in brand/archive/og-2026-11/. No slogan is put on the logo itself.
Run from the repo root with a local server on :8766 (python3 -m http.server 8766):
    python3 scripts/make_og.py
"""
import base64
import pathlib
from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
import media_slim  # noqa: E402
URL = "http://localhost:8766/"


def b64(p):
    return base64.b64encode((ROOT / p).read_bytes()).decode()


def card_html():
    fa, en = b64("brand/logo/ditoman-fa-v2-dark.png"), b64("brand/logo/ditoman-en-dark.png")
    yk = b64("fonts/iranyekanx/IRANYekanXFaNum-ExtraBold.woff2")
    ykm = b64("fonts/iranyekanx/IRANYekanXFaNum-Medium.woff2")
    mc = next((ROOT / "fonts/marcellus").glob("*.woff*"))
    mcb = base64.b64encode(mc.read_bytes()).decode()
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Y;src:url(data:font/woff2;base64,{yk})}}
@font-face{{font-family:YM;src:url(data:font/woff2;base64,{ykm})}}
@font-face{{font-family:M;src:url(data:font/woff;base64,{mcb})}}
html,body{{margin:0;width:1200px;height:630px;background:#000;overflow:hidden}}
.wrap{{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center}}
.logos{{display:flex;align-items:center;gap:56px}}
.logos img.fa{{height:104px}} .logos img.en{{height:78px}}
.line{{width:760px;height:3px;background:#f2a01f;margin:46px 0 40px}}
.en-t{{font-family:M,Georgia,serif;color:#f3eee3;font-size:44px;letter-spacing:.2px;text-align:center}}
.fa-t{{font-family:Y,Tahoma,sans-serif;color:#f2a01f;font-size:34px;direction:rtl;margin-top:14px;text-align:center}}
.dom{{position:absolute;bottom:34px;left:0;right:0;text-align:center;font-family:YM,sans-serif;color:#9a958b;font-size:22px;letter-spacing:1px}}
</style></head><body><div class="wrap">
<div class="logos"><img class="en" src="data:image/png;base64,{en}"><img class="fa" src="data:image/png;base64,{fa}"></div>
<div class="line"></div>
<div class="en-t">Understand the systems shaping your future.</div>
<div class="fa-t">سیستم‌هایی را که آینده‌ات را می‌سازند، بشناس.</div>
<div class="dom">ditoman.com</div>
</div></body></html>"""


def save(png, out):
    im = Image.open(png).convert("RGB")
    im.save(ROOT / out, "JPEG", quality=88, optimize=True, progressive=True); media_slim.fit(ROOT / out, im)


def main():
    tmp = ROOT / "brand" / "archive" / "_og_tmp.png"
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1200, "height": 630})
        pg.set_content(card_html(), wait_until="load")
        pg.wait_for_timeout(400)
        pg.screenshot(path=str(tmp))
        save(tmp, "og-image.jpg")
        ctx = b.new_context(viewport={"width": 1200, "height": 630}, timezone_id="Europe/Lisbon")
        hp = ctx.new_page()
        hp.route("**/*", lambda r: r.abort() if any(k in r.request.url for k in ("googletagmanager", "goatcounter", "gc.zgo")) else r.continue_())
        hp.clock.install(time="2026-12-04T13:00:00Z")
        hp.goto(URL + "index.html", wait_until="load")
        hp.wait_for_timeout(3800)
        hp.screenshot(path=str(tmp))
        save(tmp, "og-home.jpg")
        save(tmp, "og-site.jpg")   # site-wide share picture: the homepage view (new name so Telegram and WhatsApp fetch it fresh)
        b.close()
    tmp.unlink()
    print("og-image.jpg, og-home.jpg written")


if __name__ == "__main__":
    main()
