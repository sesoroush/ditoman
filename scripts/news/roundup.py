#!/usr/bin/env python3
"""Render several headlines as one card, each with its own small symbol.

The single-item card suits a story worth a post of its own. This is the other
shape: a handful of items at once, so a quiet hour still reads as full. Same
rule as everywhere else here, the symbols are ours and no outlet's photograph
is used.

    python3 scripts/news/roundup.py --items items.json --out social/news/r.png

items.json: [{"title": "...", "src": "عصر ایران", "icon": "energy"}, ...]
icon may be left out and is then chosen from the headline.
"""
import argparse, base64, json, pathlib, subprocess

from card import DESKS, ICONS, b64, pick_icon, render

FD = pathlib.Path("fonts/iranyekanx")
LOGO = pathlib.Path("tmn-logo-512.png")

ROW_TOP = 300
ROW_H = 132


def build(items, desk="markets", title="خبرهای کوتاه", date_line=""):
    fa, en, colour = DESKS[desk]
    fonts = "".join(
        '@font-face{font-family:IY;src:url(data:font/woff2;base64,%s) format("woff2");font-weight:%s}'
        % (b64(FD / f), w)
        for f, w in (("IRANYekanXFaNum-Black.woff2", 900),
                     ("IRANYekanXFaNum-Bold.woff2", 700),
                     ("IRANYekanXFaNum-Medium.woff2", 500)))

    rows = ""
    # spread the rows over the free height so four items do not leave a hole
    row_h = min(176, (1010 - ROW_TOP) // len(items))
    for n, it in enumerate(items):
        icon = it.get("icon") or pick_icon(it["title"], it.get("summary", ""))
        glyph = ICONS[icon].replace("C", colour)
        top = ROW_TOP + n * row_h
        head = it["title"].strip()
        if len(head) > 72:
            head = head[:71].rsplit(" ", 1)[0] + "…"
        rows += f"""
<div class="row" style="top:{top}px">
  <div class="ic"><svg viewBox="0 0 100 100" width="58" height="58">{glyph}</svg></div>
  <div class="tx"><b>{head}</b><span>{it['src']}</span></div>
</div>"""

    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
{fonts}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1254px;height:1254px;overflow:hidden}}
.w{{position:relative;width:1254px;height:1254px;background:#F4F1EA;direction:rtl}}
.grid{{position:absolute;inset:0;opacity:.45;
 background-image:radial-gradient(circle at center,#CFC6B6 1.4px,transparent 1.5px);background-size:40px 40px}}
.bar{{position:absolute;top:0;right:0;width:14px;height:1254px;background:{colour}}}
.logo{{position:absolute;top:52px;right:78px;width:92px;height:92px;border-radius:50%;
 border:5px solid {colour};display:flex;align-items:center;justify-content:center;overflow:hidden}}
.logo img{{width:70px;height:70px}}
.pill{{position:absolute;top:74px;right:196px;font-family:IY,sans-serif;font-weight:900;font-size:27px;
 color:#fff;background:{colour};padding:9px 26px;border-radius:28px}}
.site{{position:absolute;top:84px;left:78px;font-family:Poppins,sans-serif;font-weight:600;
 font-size:25px;color:#9A9080;letter-spacing:2px;direction:ltr}}
.h{{position:absolute;top:186px;right:78px;font-family:IY,sans-serif;font-weight:900;
 font-size:62px;color:#17242C}}
.d{{position:absolute;top:212px;left:78px;font-family:IY,sans-serif;font-weight:500;
 font-size:28px;color:#8A8577}}
.row{{position:absolute;right:78px;left:78px;height:112px;display:flex;align-items:center;gap:26px}}
.ic{{flex:0 0 92px;height:92px;border-radius:24px;background:#fff;
 box-shadow:0 6px 20px rgba(20,30,40,.06);display:flex;align-items:center;justify-content:center}}
.tx{{flex:1;min-width:0}}
.tx b{{display:block;font-family:IY,sans-serif;font-weight:700;font-size:35px;
 line-height:1.32;color:#1C2A33}}
.tx span{{display:block;font-family:IY,sans-serif;font-weight:500;font-size:24px;
 color:#8A8577;margin-top:6px}}
.rule{{position:absolute;right:78px;left:78px;bottom:150px;height:3px;background:#DCD3C3}}
.note{{position:absolute;right:78px;bottom:92px;font-family:IY,sans-serif;font-weight:500;
 font-size:24px;color:#8A8577}}
.foot{{position:absolute;left:78px;bottom:94px;font-family:Poppins,sans-serif;font-weight:600;
 font-size:22px;color:#9A9080;letter-spacing:3px;direction:ltr}}
</style></head><body><div class="w">
<div class="grid"></div><div class="bar"></div>
<div class="logo"><img src="data:image/png;base64,{b64(LOGO)}"></div>
<div class="pill">{fa}</div><div class="site">ditoman.com</div>
<div class="h">{title}</div><div class="d">{date_line}</div>
{rows}
<div class="rule"></div>
<div class="note">نمادها طراحی دیتومان‌اند · منبع هر خبر زیر همان خط</div>
<div class="foot">LEARN · CONNECT · EVOLVE</div>
</div></body></html>"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--items", required=True)
    ap.add_argument("--desk", default="markets", choices=sorted(DESKS))
    ap.add_argument("--title", default="خبرهای کوتاه")
    ap.add_argument("--date", default="")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    items = json.loads(pathlib.Path(a.items).read_text(encoding="utf-8"))
    assert 3 <= len(items) <= 6, "three to six items fit the card"
    print("wrote:", render(build(items, a.desk, a.title, a.date), a.out))


if __name__ == "__main__":
    main()
