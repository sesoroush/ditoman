"""Typographic cover for a Ditoman series article (Playwright + IRANYekanX). Usage:
python3 scripts/series/cover.py <slug> "<big fa line 1>|<line 2>|<line 3>" "<EN LINE>" "<faint background word>"
Writes social/<slug>/tg.png (1080 square) and the post/card/thumb/en webp set, plus editorial/<slug>/16x9-*.webp, og.jpg, pdf-cover.jpg.
Look: deep navy, gold Persian words, English as large as the Persian (Soroush's bilingual rule), the D badge bottom-left."""
import sys, pathlib, asyncio
from PIL import Image
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.append(str(ROOT / "scripts"))
import media_slim  # noqa: E402
slug, fa, en, ghost = sys.argv[1], sys.argv[2].split("|"), sys.argv[3], sys.argv[4]
FONT = (ROOT / "fonts/iranyekanx/IRANYekanXFaNum-Black.woff2").as_uri()
FONTB = (ROOT / "fonts/iranyekanx/IRANYekanXFaNum-Bold.woff2").as_uri()
def page(w, h, scale):
    ens = [x.strip() for x in en.split("·")]
    lines = "".join(f'<div class="row"><span class="fa">{x}</span><span class="en">{ens[i] if i < len(ens) else ""}</span></div>' for i, x in enumerate(fa))
    return f"""<html><head><style>
@font-face{{font-family:Y;src:url({FONT})}} @font-face{{font-family:YB;src:url({FONTB})}}
body{{margin:0;width:{w}px;height:{h}px;overflow:hidden;background:radial-gradient(120% 90% at 70% 20%,#2a2a2a 0%,#141414 55%,#0a0a0a 100%);font-family:Y}}
.g{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-size:{int(620*scale)}px;color:rgba(255,208,0,.06);direction:rtl}}
.wrap{{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:{int(6*scale)}px}}
.row{{display:flex;align-items:center;justify-content:space-between;width:{int(860*scale)}px;direction:rtl;padding:{int(14*scale)}px 0;border-bottom:{max(2,int(3*scale))}px solid rgba(255,208,0,.35)}}
.row:last-child{{border-bottom:0}}
.fa{{direction:rtl;color:#f2a01f;font-size:{int(118*scale)}px;line-height:1.15;text-shadow:0 6px 30px rgba(0,0,0,.45)}}
.en{{font-family:YB;color:#fff;font-size:{int(96*scale)}px;font-weight:800;letter-spacing:.02em;line-height:1.15}}
.row:nth-child(2) .fa{{color:#f7f1e3}} .row:nth-child(2) .en{{color:#f2a01f}}
</style></head><body><div class="g">{ghost}</div><div class="wrap">{lines}</div></body></html>"""
async def main():
    from playwright.async_api import async_playwright
    out = ROOT / "social" / slug; out.mkdir(parents=True, exist_ok=True)
    ed = ROOT / "editorial" / slug; ed.mkdir(parents=True, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for name, w, h, sc in (("sq", 1080, 1080, 1.0), ("wide", 1600, 900, 0.95), ("tall", 900, 1200, 0.86)):
            pg = await b.new_page(viewport={"width": w, "height": h})
            hf = out / f"_{name}.html"; hf.write_text(page(w, h, sc), encoding="utf-8")
            await pg.goto(hf.as_uri()); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(400); hf.unlink()
            await pg.screenshot(path=str(out / f"_{name}.png")); await pg.close()
        await b.close()
    badge = Image.open(ROOT / "social/laser-grid-vegetation-iran/tg.png").convert("RGB").crop((38, 943, 138, 1038))
    sq = Image.open(out / "_sq.png").convert("RGB"); sq.paste(badge, (38, 943)); sq.save(out / "tg.png")
    for n, z in (("post.webp", 1080), ("card.webp", 900), ("thumb.webp", 240), ("en.webp", 1080), ("en-card.webp", 900), ("en-thumb.webp", 240)):
        x = sq.resize((z, z), Image.LANCZOS); x.save(out / n, quality=88); media_slim.fit(out / n, x)
    wd = Image.open(out / "_wide.png").convert("RGB")
    for w in (1600, 800, 400): x = wd.resize((w, w * 9 // 16), Image.LANCZOS); x.save(ed / f"16x9-{w}.webp", quality=88); media_slim.fit(ed / f"16x9-{w}.webp", x)
    wd.resize((1200, 675), Image.LANCZOS).crop((0, 22, 1200, 652)).save(ed / "og.jpg", quality=88)
    Image.open(out / "_tall.png").convert("RGB").save(ed / "pdf-cover.jpg", quality=92)
    for n in ("_sq.png", "_wide.png", "_tall.png"): (out / n).unlink()
asyncio.run(main())
