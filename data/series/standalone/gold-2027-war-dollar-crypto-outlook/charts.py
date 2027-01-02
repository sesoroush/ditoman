"""Charts of this page only. From the repo root: python3 data/series/standalone/gold-2027-war-dollar-crypto-outlook/charts.py
Prices: market/series (TGJU, closing). US prices: BLS CPI-U, November of each year. Broad dollar index: Federal Reserve
(FRED DTWEXBGS, last month of each year, January 2006 = 100). 2027 ranges: World Gold Council, base 30 Nov 2026."""
import json, pathlib, datetime as D, bisect
from PIL import Image
from playwright.sync_api import sync_playwright
ROOT = pathlib.Path(__file__).resolve().parents[4]; S = "gold-2027-war-dollar-crypto-outlook"; OUT = ROOT / "editorial" / S
GOLD, BLUE, BRICK, GREEN, PLUM, GREY = "#C17B00", "#22599F", "#A0332B", "#0F8A6D", "#8B3A62", "#8A8579"
INK, SUB, GRID, BG = "#14130F", "#5A564C", "#D5D0C4", "#F3EFE2"
ser = lambda k: [(D.date.fromisoformat(a), b) for a, b in json.loads((ROOT / f"market/series/{k}.json").read_text())["data"]]
g, o, b = ser("gold_oz"), ser("brent"), ser("btc")
FA = str.maketrans("0123456789,.", "۰۱۲۳۴۵۶۷۸۹٬٫")
n = lambda v, fa, d=0: (f"{v:,.{d}f}".translate(FA) if fa else f"{v:,.{d}f}")
F = lambda p: (ROOT / p).as_uri()
CSS = ("".join(f"@font-face{{font-family:X;font-weight:{w};src:url({F('fonts/iranyekanx/IRANYekanXFaNum-'+f+'.woff2')})}}" for w, f in ((400, "Regular"), (500, "Medium"), (800, "ExtraBold")))
       + "".join(f"@font-face{{font-family:P;font-weight:{w};src:url({F('fonts/poppins/Poppins-'+f+'.woff')})}}" for w, f in ((400, "Regular"), (500, "Medium"), (800, "SemiBold"))))


class C:
    def __init__(s, fa, h): s.fa, s.h, s.sv, s.tx = fa, h, [], []
    def t(s, x, y, text, size, w=400, c=INK, a="s"):
        """a: s = start of the line (right edge in Persian), e = end, c = centre, l / r = that physical edge at x"""
        if a == "s": a = "r" if s.fa else "l"
        if a == "e": a = "l" if s.fa else "r"
        pos = {"r": f"right:{900-x}px;text-align:right", "l": f"left:{x}px;text-align:left", "c": f"left:{x-400}px;width:800px;text-align:center"}[a]
        s.tx.append(f'<div style="position:absolute;top:{y}px;{pos};font-size:{size}px;font-weight:{w};color:{c};line-height:1.35;white-space:nowrap;direction:{'rtl' if s.fa else 'ltr'}">{text}</div>')
    def add(s, x): s.sv.append(x)
    def line(s, pts, c, w=3): s.add(f'<path d="M{" L".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>')
    def dot(s, x, y, c): s.add(f'<circle cx="{x}" cy="{y}" r="8" fill="{c}" stroke="{BG}" stroke-width="3"/>')
    def hl(s, x1, x2, y, c=GRID): s.add(f'<line x1="{x1}" x2="{x2}" y1="{y}" y2="{y}" stroke="{c}" stroke-width="1"/>')
    def head(s, title, sub):
        x = 860 if s.fa else 40
        s.t(x, 40, title, 44 if s.fa else 37, 800); s.t(x, 112 if s.fa else 104, sub, 29 if s.fa else 24, 400, SUB)
    def html(s):
        fam = "X" if s.fa else "P"
        return f'<html><head><meta charset="utf-8"><style>{CSS}body{{margin:0;width:900px;height:{s.h}px;background:{BG};position:relative;font-family:{fam};overflow:hidden}}</style></head><body><svg width="900" height="{s.h}" style="position:absolute;left:0;top:0">{"".join(s.sv)}</svg>{"".join(s.tx)}</body></html>'


def scenarios(fa):
    c = C(fa, 1150); c.head("سه مسیر طلا در ۲۰۲۷" if fa else "Three paths for gold in 2027", "قیمت هر اونس به دلار" if fa else "US dollars an ounce")
    x0, x1, y0, y1, lo, hi = 120, 862, 190, 720, 2400, 5700
    a, z = D.date(2025, 1, 1), D.date(2028, 1, 1)
    X = lambda d: x0 + (x1 - x0) * (d - a).days / (z - a).days
    Y = lambda v: y1 - (y1 - y0) * (v - lo) / (hi - lo)
    for v in (3000, 4000, 5000): c.hl(x0, x1, Y(v)); c.t(x0 - 14, Y(v) - 20, n(v, fa), 26, 400, SUB, "r")
    m = X(D.date(2027, 1, 1)); c.add(f'<line x1="{m}" x2="{m}" y1="{y0}" y2="{y1}" stroke="{GREY}" stroke-width="1"/>')
    for l, h, col in ((4018, 4384, GREEN), (3470, 3836, GREY), (3105, 3288, BRICK)):
        c.add(f'<rect x="{m+6}" y="{Y(h)}" width="{x1-m-6}" height="{Y(l)-Y(h)}" rx="4" fill="{col}" fill-opacity=".32"/>')
    mid = (m + 6 + x1) / 2
    for v, nm, sz in ((4201, "سربالایی" if fa else "Uphill", 29), (3653, "هموار" if fa else "Level", 29), (3196, "سرازیری" if fa else "Downhill", 22 if fa else 20)):
        c.t(mid, Y(v) - sz * .68, nm, sz, 800, INK, "c")
    pts = [(X(d), Y(v)) for d, v in g if d >= a]; c.line(pts, GOLD)
    d, v = max((q for q in g if q[0] >= a), key=lambda q: q[1]); c.dot(X(d), Y(v), GOLD); c.t(X(d), Y(v) - 56, n(v, fa), 30, 800, INK, "c")
    d, v = g[-1]; c.dot(X(d), Y(v), GOLD); c.t(X(d) - 18, Y(v) + 16, n(v, fa), 30, 800, INK, "r")
    for yr in (2025, 2026, 2027): c.t(X(D.date(yr, 7, 1)), y1 + 14, n(yr, fa).replace("٬", "").replace(",", ""), 27, 400, SUB, "c")
    rows = [(GREEN, "اقتصاد کند، بهره پایین‌تر" if fa else "Slow economy, lower yields", 4018, 4384), (GREY, "همان که بازار انتظار دارد" if fa else "What markets already expect", 3470, 3836), (BRICK, "تورم سمج، دلار قوی‌تر" if fa else "Stubborn inflation, strong dollar", 3105, 3288)]
    y = 800
    for col, nm, l, h in rows:
        c.hl(40, 860, y); sx = 832 if fa else 40
        c.add(f'<rect x="{sx}" y="{y+26}" width="28" height="28" rx="4" fill="{col}" fill-opacity=".55"/>')
        c.t(818 if fa else 84, y + 18 if fa else y + 23, nm, 30 if fa else 25, 400); c.t(40 if fa else 860, y + 18 if fa else y + 22, f"{n(l, fa)} {'تا' if fa else 'to'} {n(h, fa)}", 31 if fa else 27, 800, INK, "e"); y += 80
    c.hl(40, 860, y)
    c.t(860 if fa else 40, y + 24, "مبنا: ۳٬۶۵۳ دلار در ۳۰ نوامبر ۲۰۲۶. سناریوست، نه پیش‌بینی." if fa else "Base: $3,653 on 30 November 2026. Scenarios, not forecasts.", 26 if fa else 22, 400, SUB)
    c.t(860 if fa else 40, y + 64, "محدوده‌ها: شورای جهانی طلا. قیمت‌ها: TGJU، پایانی." if fa else "Ranges: World Gold Council. Prices: TGJU, closing.", 26 if fa else 22, 400, SUB)
    return c


def legend(c, items, y):
    if c.fa:
        x = 860
        for nm, col, w in items: c.add(f'<rect x="{x-46}" y="{y+17}" width="46" height="9" rx="4" fill="{col}"/>'); c.t(x - 60, y, nm, 29, 500, INK, "r"); x -= w
    else:
        x = 40
        for nm, col, w in items: c.add(f'<rect x="{x}" y="{y+15}" width="46" height="9" rx="4" fill="{col}"/>'); c.t(x + 58, y, nm, 25, 500, INK, "l"); x += w


def warpath(fa):
    c = C(fa, 1000); c.head("از آغاز درگیری تا پایان سال" if fa else "From the start of the war to year-end", "قیمت ۲۷ فوریه ۲۰۲۶ = ۱۰۰" if fa else "Price on 27 February 2026 = 100")
    legend(c, [("نفت برنت", BRICK, 240), ("بیت‌کوین", BLUE, 240), ("طلا", GOLD, 150)] if fa else [("Brent crude", BRICK, 260), ("Bitcoin", BLUE, 210), ("Gold", GOLD, 150)], 178)
    a, z = D.date(2026, 2, 27), D.date(2026, 12, 31); x0, x1, y0, y1, lo, hi = 100, 760, 250, 800, 55, 165
    X = lambda d: x0 + (x1 - x0) * (d - a).days / (z - a).days
    Y = lambda v: y1 - (y1 - y0) * (v - lo) / (hi - lo)
    for v in (75, 100, 125, 150): c.hl(x0, x1, Y(v), GREY if v == 100 else GRID); c.t(x0 - 14, Y(v) - 20, n(v, fa), 26, 400, SUB, "r")
    for s, col in ((b, BLUE), (o, BRICK), (g, GOLD)):
        base = next(v for d, v in reversed(s) if d <= a); p = [(X(d), Y(v / base * 100)) for d, v in s if a <= d <= z]; c.line(p, col); last = s[-1][1] / base * 100 if s[-1][0] <= z else None
        v = next(v for d, v in reversed(s) if d <= z) / base * 100; c.dot(x1, Y(v), col); dy = {BLUE: -34, BRICK: -22, GOLD: -10}[col]; c.t(x1 + 20, Y(v) + dy, n(v, fa), 33, 800, INK, "l")
    for (yy, mm), f_, e_ in (((2026, 4), "آوریل", "Apr"), ((2026, 7), "ژوئیه", "Jul"), ((2026, 10), "اکتبر", "Oct")): c.t(X(D.date(yy, mm, 1)), y1 + 14, f_ if fa else e_, 26, 400, SUB, "c")
    c.t(860 if fa else 40, 880, "طلا در همین ده ماه ۳۲ درصد پایین آمد و نفت ۲۳ درصد بالا رفت." if fa else "Over those ten months gold fell 32% while oil rose 23%.", 27 if fa else 23, 500)
    c.t(860 if fa else 40, 924, "داده: TGJU، قیمت پایانی تا ۳۱ دسامبر ۲۰۲۶. نمودار: دیتومان" if fa else "Data: TGJU, closing prices to 31 December 2026. Chart: Ditoman", 25 if fa else 21, 400, SUB)
    return c


EV = [("کویت، اوت ۱۹۹۰", "Kuwait, August 1990", "1990-08-02"), ("خلیج فارس، ژانویه ۱۹۹۱", "Persian Gulf, January 1991", "1991-01-17"), ("۱۱ سپتامبر ۲۰۰۱", "11 September 2001", "2001-09-11"), ("عراق، مارس ۲۰۰۳", "Iraq, March 2003", "2003-03-20"),
      ("اوکراین، فوریه ۲۰۲۲", "Ukraine, February 2022", "2022-02-24"), ("غزه، اکتبر ۲۰۲۳", "Gaza, October 2023", "2023-10-07"), ("خرداد ۱۴۰۴ (ژوئن ۲۰۲۵)", "June 2025", "2025-06-13"), ("اسفند ۱۴۰۴ (فوریه ۲۰۲۶)", "February 2026", "2026-02-28")]


def after(s, day, k):
    d0 = D.date.fromisoformat(day); ds = [x[0] for x in s]; base = s[bisect.bisect_left(ds, d0) - 1][1]; return (s[bisect.bisect_right(ds, d0 + D.timedelta(days=k)) - 1][1] / base - 1) * 100


def eight(fa):
    c = C(fa, 1010); c.head("طلا یک ماه بعد از آغاز هشت بحران" if fa else "Gold one month after eight crises began", "درصد تغییر از آخرین قیمت پیش از آغاز" if fa else "Per cent change from the last price before")
    # names on the start side, bars around a zero line; falls to the left, rises to the right in both languages
    zero, k = (352 if fa else 640), 16; y = 200; nx = 860 if fa else 40
    c.t(zero + 14, y - 6, "رشد" if fa else "Up", 25 if fa else 22, 500, SUB, "l"); c.t(zero - 14, y - 6, "افت" if fa else "Down", 25 if fa else 22, 500, SUB, "r"); y += 42
    top = y
    for f_, e_, d in EV:
        v = after(g, d, 30); c.hl(40, 860, y); w = abs(v) * k; col = GOLD if v > 0 else GREY
        x = zero if v > 0 else zero - w
        r = f'M{x},{y+22} h{w-4} q4,0 4,4 v16 q0,4 -4,4 h-{w-4} z' if v > 0 else f'M{zero},{y+22} h-{w-4} q-4,0 -4,4 v16 q0,4 4,4 h{w-4} z'
        c.add(f'<path d="{r}" fill="{col}"/>'); c.t(nx, y + 13 if fa else y + 17, f_ if fa else e_, 28 if fa else 24, 400)
        lab = n(abs(v), fa, 1)
        c.t(zero + w + 12 if v > 0 else zero - w - 12, y + 12 if fa else y + 15, lab, 30 if fa else 26, 800, INK, "l" if v > 0 else "r"); y += 70
    c.hl(40, 860, y); c.add(f'<line x1="{zero}" x2="{zero}" y1="{top}" y2="{y}" stroke="{INK}" stroke-width="1.5"/>')
    c.t(nx, y + 24, "چهار بار بالاتر، چهار بار پایین‌تر." if fa else "Higher four times, lower four times.", 28 if fa else 24, 500)
    c.t(nx, y + 70, "داده: TGJU، قیمت پایانی. محاسبه و نمودار: دیتومان" if fa else "Data: TGJU, closing prices. Calculation and chart: Ditoman", 25 if fa else 21, 400, SUB)
    return c


BROAD = dict(zip(range(2006, 2027), (97.0, 89.6, 98.7, 92.9, 90.5, 92.4, 91.1, 93.6, 102.3, 113.3, 118.3, 110.1, 115.6, 114.7, 111.3, 115.3, 121.4, 118.4, 129.3, 119.7, 124.0)))
CPI = dict(zip(range(2006, 2027), (201.5, 210.177, 212.425, 216.330, 218.803, 226.230, 230.221, 233.069, 236.151, 237.336, 241.353, 246.669, 252.038, 257.208, 260.229, 277.948, 297.711, 307.051, 315.493, 324.122, 336.040)))


def dollar(fa):
    c = C(fa, 1040); c.head("یک دلار، سه خط‌کش" if fa else "One dollar, three rulers", "ارزش دلار؛ پایان ۲۰۰۶ = ۱۰۰" if fa else "Value of the dollar; end of 2006 = 100")
    legend(c, [("ارزهای دیگر", GREEN, 270), ("سبد خرید آمریکا", PLUM, 320), ("طلا", GOLD, 150)] if fa else [("Other currencies", GREEN, 310), ("US shopping basket", PLUM, 340), ("Gold", GOLD, 120)], 178)
    x0, x1, y0, y1, lo, hi = 100, 760, 250, 800, 0, 140
    X = lambda yr: x0 + (x1 - x0) * (yr - 2006) / 20
    Y = lambda v: y1 - (y1 - y0) * (v - lo) / (hi - lo)
    for v in (0, 50, 100): c.hl(x0, x1, Y(v), GREY if v == 100 else GRID); c.t(x0 - 14, Y(v) - 20, n(v, fa), 26, 400, SUB, "r")
    ye = {y: next(v for d, v in reversed(g) if d.year == y) for y in range(2006, 2027)}
    for vals, col in (({y: BROAD[y] / 97.0 * 100 for y in BROAD}, GREEN), ({y: 201.5 / CPI[y] * 100 for y in CPI}, PLUM), ({y: ye[2006] / ye[y] * 100 for y in ye}, GOLD)):
        c.line([(X(y), Y(v)) for y, v in vals.items()], col); c.dot(x1, Y(vals[2026]), col); c.t(x1 + 20, Y(vals[2026]) - 23, n(vals[2026], fa), 33, 800, INK, "l")
    for yr in (2006, 2011, 2016, 2021, 2026): c.t(X(yr), y1 + 14, str(yr).translate(FA) if fa else str(yr), 26, 400, SUB, "c")
    c.t(860 if fa else 40, 872, "قوی‌تر در برابر ارزها، ضعیف‌تر در فروشگاه، خیلی ضعیف‌تر در برابر طلا." if fa else "Stronger against currencies, weaker in the shop, far weaker in gold.", 26 if fa else 22, 500)
    c.t(860 if fa else 40, 920, "داده: فدرال رزرو (شاخص گسترده دلار)، اداره آمار کار آمریکا، TGJU." if fa else "Data: Federal Reserve broad dollar index, US Bureau of Labor Statistics,", 24 if fa else 21, 400, SUB)
    c.t(860 if fa else 40, 958, "محاسبه و نمودار: دیتومان" if fa else "TGJU. Calculation and chart: Ditoman", 24 if fa else 21, 400, SUB)
    return c


if __name__ == "__main__":
    with sync_playwright() as p:
        br = p.chromium.launch(); ctx = br.new_context(device_scale_factor=1.2, viewport={"width": 900, "height": 1200})
        for name, fn in (("paths", scenarios), ("war", warpath), ("eight", eight), ("dollar", dollar)):
            for fa in (True, False):
                c = fn(fa); pg = ctx.new_page(); pg.set_viewport_size({"width": 900, "height": c.h}); t = OUT / "_t.html"; t.write_text(c.html(), encoding="utf-8"); pg.goto(t.as_uri()); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(250)
                pg.screenshot(path=str(OUT / "_t.png")); Image.open(OUT / "_t.png").convert("RGB").save(OUT / f"chart-{name}-{'fa' if fa else 'en'}.webp", quality=90, method=6); pg.close(); t.unlink(); (OUT / "_t.png").unlink()
        br.close()
    for f_, e_, d in EV: print(e_, [round(after(g, d, k), 1) for k in (7, 30, 180)])
