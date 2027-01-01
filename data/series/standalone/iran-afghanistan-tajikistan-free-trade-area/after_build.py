"""Run after build_article.py for this page only: tables that fit a phone. Without it the last column is off screen
(template minimum 480 px). The wide country tables (five columns, and four in English) also get smaller type and
tighter cells on a phone, and the two long English country names may break in the header.
The builder also copies the credit link of a caption into the picture description; that part is cut off here.
Usage, from the repo root:
  python3 data/series/standalone/iran-afghanistan-tajikistan-free-trade-area/after_build.py"""
import pathlib
import re
SLUG = "iran-afghanistan-tajikistan-free-trade-area"
p = pathlib.Path(__file__).resolve().parents[4] / f"{SLUG}.html"
s = p.read_text(encoding="utf-8")


def fit(m):
    t = m.group(0)
    english = not re.search("[\u0600-\u06ff]", t)
    cols = len(re.findall(r"<th\b", t))
    if cols < (4 if english else 5):
        t = t.replace("<table>", '<table style="min-width:0!important">', 1)
        return re.sub(r"<(t[hd])>", r'<\1 style="padding:9px clamp(6px,1.8vw,10px)">', t) if cols == 4 else t
    t = t.replace("<table>", '<table style="min-width:0!important;font-size:clamp(12px,3.3vw,1rem)">', 1)
    t = re.sub(r"<(t[hd])>", r'<\1 style="padding:9px clamp(4px,1.1vw,10px)">', t)
    return t.replace("Afghanistan</th>", "Afghan&shy;istan</th>").replace("Tajikistan</th>", "Tajik&shy;istan</th>")


s = re.sub(r'<div class="tw"><table>.*?</table>', fit, s, flags=re.S)
s = re.sub(r'(<img\b[^>]*?\balt="[^"]*?)\s(?:Archive photo|Photo|Map|عکس آرشیوی|عکس|نقشه): [^"]*"', r'\1"', s)
p.write_text(s, encoding="utf-8")
