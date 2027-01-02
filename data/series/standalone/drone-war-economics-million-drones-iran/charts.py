"""The price ladder of this page. From the repo root: python3 data/series/standalone/drone-war-economics-million-drones-iran/charts.py
US dollars each, published estimates of 2026: The National citing Ynet ($500), AP ($1,000-2,000), European Policy Centre (Shahed, Patriot,
THAAD), US Central Command (LUCAS), Carnegie Endowment (Tomahawk). Log scale: every vertical line is ten times the one before."""
import math, pathlib
from PIL import Image
from playwright.sync_api import sync_playwright
ROOT = pathlib.Path(__file__).resolve().parents[4]; S = "drone-war-economics-million-drones-iran"; OUT = ROOT / "editorial" / S
GOLD, BLUE = "#C17B00", "#22599F"
INK, SUB, GRID, BG = "#14130F", "#5A564C", "#D5D0C4", "#F3EFE2"
F = lambda p: (ROOT / p).as_uri()
CSS = ("".join(f"@font-face{{font-family:X;font-weight:{w};src:url({F('fonts/iranyekanx/IRANYekanXFaNum-'+f+'.woff2')})}}" for w, f in ((400, "Regular"), (500, "Medium"), (800, "ExtraBold")))
       + "".join(f"@font-face{{font-family:P;font-weight:{w};src:url({F('fonts/poppins/Poppins-'+f+'.woff')})}}" for w, f in ((400, "Regular"), (500, "Medium"), (800, "SemiBold"))))
ROWS = [  # Persian name, English name, low, high, missile?, Persian value, English value
    ("هدف برای برخی سامانه‌ها", "Goal for some systems", 500, 500, 0, "۵۰۰ دلار", "$500"),
    ("پهپاد رهگیر اوکراین", "Ukrainian interceptor drone", 1000, 2000, 0, "۱٬۰۰۰ تا ۲٬۰۰۰", "$1,000 to $2,000"),
    ("شاهد ۱۳۶، برآورد", "Shahed-136, estimates", 20000, 50000, 0, "۲۰ تا ۵۰ هزار", "$20,000 to $50,000"),
    ("لوکاس، نسخه آمریکایی", "LUCAS, the US version", 35000, 35000, 0, "۳۵ هزار", "$35,000"),
    ("موشک تاماهاوک", "Tomahawk missile", 2.5e6, 2.5e6, 1, "۲٫۵ میلیون", "$2.5m"),
    ("موشک پاتریوت", "Patriot missile", 4e6, 4e6, 1, "۴ میلیون", "$4m"),
    ("موشک تاد", "THAAD missile", 12e6, 15e6, 1, "۱۲ تا ۱۵ میلیون", "$12m to $15m"),
]
TICKS = [(1e3, "هزار", "1K"), (1e4, "۱۰ هزار", "10K"), (1e5, "۱۰۰ هزار", "100K"), (1e6, "میلیون", "1M"), (1e7, "۱۰ میلیون", "10M")]


def page(fa):
    sv, tx = [], []
    def t(x, y, text, size, w=400, c=INK, a="s"):
        if a == "s": a = "r" if fa else "l"
        if a == "e": a = "l" if fa else "r"
        pos = {"r": f"right:{900-x}px;text-align:right", "l": f"left:{x}px;text-align:left", "c": f"left:{x-200}px;width:400px;text-align:center"}[a]
        tx.append(f'<div style="position:absolute;top:{y}px;{pos};font-size:{size}px;font-weight:{w};color:{c};line-height:1.35;white-space:nowrap;direction:{"rtl" if fa else "ltr"}">{text}</div>')
    st, en = (860, 40) if fa else (40, 860)
    t(st, 40, "نردبان قیمت جنگ" if fa else "The price ladder of war", 44 if fa else 38, 800)
    t(st, 112 if fa else 104, "قیمت هر واحد به دلار؛ هر خط عمودی ده برابر خط قبلی" if fa else "US dollars each; every vertical line is ten times the last", 28 if fa else 24, 400, SUB)
    x = st
    for name, col, w in ((("پهپاد", GOLD, 170), ("موشک", BLUE, 150)) if fa else (("Drone", GOLD, 170), ("Missile", BLUE, 150))):
        sv.append(f'<circle cx="{x-10 if fa else x+10}" cy="{196}" r="10" fill="{col}"/>')
        t(x - 30 if fa else x + 30, 176 if fa else 180, name, 29 if fa else 25, 500); x += -w if fa else w
    x0, x1, top, h = 70, 830, 240, 92
    X = lambda v: x0 + (x1 - x0) * (math.log10(v) - math.log10(300)) / (math.log10(3e7) - math.log10(300))
    bottom = top + h * len(ROWS)
    for v, f_, e_ in TICKS:
        sv.append(f'<line x1="{X(v):.1f}" x2="{X(v):.1f}" y1="{top}" y2="{bottom+6}" stroke="{GRID}" stroke-width="1"/>')
        t(X(v), bottom + 12, f_ if fa else e_, 25 if fa else 22, 400, SUB, "c")
    for i, (f_, e_, lo, hi, miss, vf, ve) in enumerate(ROWS):
        y = top + i * h; cy = y + 70; col = BLUE if miss else GOLD
        # the words sit on the page colour, so the vertical lines do not run through them
        bgs = '<span style="background:%s;padding-inline-%s:8px">%s</span>'
        t(st, y + 6, bgs % (BG, "end", f_ if fa else e_), 29 if fa else 25, 400); t(en, y + 5, bgs % (BG, "start", vf if fa else ve), 31 if fa else 27, 800, INK, "e")
        if hi > lo: sv.append(f'<line x1="{X(lo):.1f}" x2="{X(hi):.1f}" y1="{cy}" y2="{cy}" stroke="{col}" stroke-width="8" stroke-linecap="round"/>')
        for v in {lo, hi}: sv.append(f'<circle cx="{X(v):.1f}" cy="{cy}" r="11" fill="{col}" stroke="{BG}" stroke-width="3"/>')
    y = bottom + 66
    t(st, y, "پول یک پاتریوت، پول ۱۱۴ پهپاد ۳۵ هزار دلاری است." if fa else "One Patriot costs as much as 114 drones at $35,000.", 29 if fa else 25, 800)
    t(st, y + 48, "برآوردهای منتشرشده در ۲۰۲۶. محاسبه و نمودار: دیتومان" if fa else "Published estimates, 2026. Calculation and chart: Ditoman", 25 if fa else 21, 400, SUB)
    H = y + 110
    return H, f'<html><head><meta charset="utf-8"><style>{CSS}body{{margin:0;width:900px;height:{H}px;background:{BG};position:relative;font-family:{"X" if fa else "P"};overflow:hidden}}</style></head><body><svg width="900" height="{H}" style="position:absolute;left:0;top:0">{"".join(sv)}</svg>{"".join(tx)}</body></html>'


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        br = p.chromium.launch(); ctx = br.new_context(device_scale_factor=1.2, viewport={"width": 900, "height": 1200})
        for fa in (True, False):
            H, doc = page(fa); pg = ctx.new_page(); pg.set_viewport_size({"width": 900, "height": H}); f = OUT / "_t.html"; f.write_text(doc, encoding="utf-8")
            pg.goto(f.as_uri()); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(300); pg.screenshot(path=str(OUT / "_t.png"))
            Image.open(OUT / "_t.png").convert("RGB").save(OUT / f"chart-ladder-{'fa' if fa else 'en'}.webp", quality=90, method=6); pg.close(); f.unlink(); (OUT / "_t.png").unlink()
        br.close()
