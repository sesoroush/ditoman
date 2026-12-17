"""Faces: the 1080x1080 Telegram card of a person, in the same style as the gallery card.

    python3 scripts/faces_card.py <slug> [<slug> ...]      # data/faces/<slug>.json
    python3 scripts/faces_card.py --samples                # the two samples (preview only, kept out of git and the site)

Writes social/face-<slug>/telegram.png (1080x1080, PNG) and card.webp (640, for the posts page).
Black frame, cream panel, the square black-and-white portrait (faces/<slug>/bw-800.webp, made by build_faces.py)
or the initials, saffron rule, Persian name right-aligned with the English name and the company under it, the D mark.
Fonts are the site's own (IRANYekanX, Poppins). Needs Node with Playwright and Chromium; run locally, like make_editorial.py.
"""
import html
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import faces_data as D  # noqa: E402

esc = lambda s: html.escape(s or "", quote=True)  # noqa: E731

PAGE = """<!DOCTYPE html><html lang="fa"><head><meta charset="utf-8"><base href="{root}/">
<style>
@font-face {{ font-family: "YX"; font-weight: 500; src: url("fonts/iranyekanx/IRANYekanXFaNum-Medium.woff2") format("woff2"); }}
@font-face {{ font-family: "YX"; font-weight: 800; src: url("fonts/iranyekanx/IRANYekanXFaNum-ExtraBold.woff2") format("woff2"); }}
@font-face {{ font-family: "Poppins"; font-weight: 500; src: url("fonts/poppins/Poppins-Medium.woff") format("woff"); }}
@font-face {{ font-family: "Poppins"; font-weight: 600; src: url("fonts/poppins/Poppins-SemiBold.woff") format("woff"); }}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
html, body {{ width: 1080px; height: 1080px; background: #090909; }}
.c {{ position: absolute; inset: 40px; background: #F5EBE1; direction: rtl; }}
.sq {{ position: absolute; top: 64px; right: 64px; width: 500px; height: 500px; background: #090909; padding: 12px; }}
.sq img {{ display: block; width: 100%; height: 100%; object-fit: cover; filter: grayscale(1); }}
.ini {{ position: absolute; top: 40px; right: 64px; left: 64px; height: 540px; display: grid; place-items: center;
        font: 800 300px/1 "YX", sans-serif; color: #090909; }}
.tx {{ position: absolute; right: 64px; left: 200px; bottom: 76px; text-align: right; }}
.rule {{ width: 120px; height: 8px; background: #FFD000; margin: 0 0 30px auto; }}
.nf {{ font: 800 78px/1.3 "YX", sans-serif; color: #090909; }}
.ne {{ font: 500 44px/1.3 "Poppins", sans-serif; color: #090909; direction: ltr; margin-top: 6px; }}
.nc {{ font: 500 32px/1.5 "YX", sans-serif; color: #5c5248; margin-top: 12px; }}
.d {{ position: absolute; left: 64px; bottom: 64px; width: 64px; }}
.tag {{ position: absolute; top: 24px; left: 24px; background: #FFD000; color: #090909; font: 800 28px/1 "YX"; padding: 10px 22px; border-radius: 999px; }}
</style></head><body><div class="c">{top}{tag}
<div class="tx"><div class="rule"></div><div class="nf">{nf}</div><div class="ne">{ne}</div><div class="nc">{nc}</div></div>
<img class="d" src="faces/d-mark.png" alt=""></div></body></html>"""


def html_for(p):
    img = D.card_image(p)
    top = (f'<div class="sq"><img src="{img}" alt=""></div>' if img
           else f'<div class="ini">{esc(p["initials"]["fa"])}</div>')
    tag = '<div class="tag">نمونه؛ منتشر نمی‌شود</div>' if p["status"] == "sample" else ""
    return PAGE.format(root=ROOT.as_uri(), top=top, tag=tag, nf=esc(p["name"]["fa"]), ne=esc(p["name"]["en"]),
                       nc=esc(p["company"]["name"]["fa"]))


SHOOT = """
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const page = await b.newPage({ viewport: { width: 1080, height: 1080 }, deviceScaleFactor: 1 });
  for (const [src, out] of JSON.parse(process.argv[1])) {
    await page.goto(src); await page.evaluate(() => document.fonts.ready); await page.waitForTimeout(200);
    await page.screenshot({ path: out });
  }
  await b.close();
})();
"""


def main():
    import json
    import subprocess
    from PIL import Image
    want = [a for a in sys.argv[1:] if not a.startswith("--")]
    people = [p for p in D.load(samples="--samples" in sys.argv)
              if (p["slug"] in want) or ("--samples" in sys.argv and p["status"] == "sample")]
    if not people:
        raise SystemExit("no such person in data/faces (run build_faces.py first for the portrait)")
    jobs = []
    for p in people:
        out = ROOT / "social" / f"face-{p['slug']}"
        out.mkdir(parents=True, exist_ok=True)
        (out / "_card.html").write_text(html_for(p), encoding="utf-8")
        jobs.append(((out / "_card.html").as_uri(), str(out / "telegram.png")))
    # Playwright for Node (the machine's own Chromium); the Python package is not needed
    subprocess.run(["node", "-e", SHOOT, json.dumps(jobs)], check=True)
    for p in people:
        out = ROOT / "social" / f"face-{p['slug']}"
        (out / "_card.html").unlink()
        with Image.open(out / "telegram.png") as im:
            im.convert("RGB").resize((640, 640), Image.LANCZOS).save(out / "card.webp", quality=82, method=6)
        print(f"social/face-{p['slug']}/telegram.png")


if __name__ == "__main__":
    main()
