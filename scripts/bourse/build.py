"""Ditoman Tehran-exchange midday summary: card image (1080 wide) + Telegram caption.

Input : data/iran/tse/marketwatch.json (official TSETMC market watch, fetched by scripts/tse/fetch.py or
        scripts/bourse/fetch.py), data/iran/tse/stocks.json (market-value ranking), optional
        market/bourse/index.json (TEDPIX / Farabourse index, written by fetch.py when available) and
        market/bourse/notes.json (editor notes: notices, rules, new listings; shown only when present).
Output: market/bourse/latest.png, market/bourse/caption.txt
Usage : python3 scripts/bourse/build.py [--sample] [--date YYYY-MM-DD]
Prices are rial in the source; shown in toman (/10). Nothing is invented: a block with no data is left out."""
import json, sys, pathlib, datetime, base64
ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT / "scripts" / "report"))
from jalali import g2j
FONTS = ROOT / "scripts" / "report" / "fonts"
OUT = ROOT / "market" / "bourse"
FA = str.maketrans("0123456789.,", "۰۱۲۳۴۵۶۷۸۹٫٬")
FA_MONTHS = ["فروردین","اردیبهشت","خرداد","تیر","مرداد","شهریور","مهر","آبان","آذر","دی","بهمن","اسفند"]
FA_DAYS = ["دوشنبه","سه‌شنبه","چهارشنبه","پنجشنبه","جمعه","شنبه","یکشنبه"]


def fix(s):
    return (s or "").replace("ي", "ی").replace("ك", "ک").replace("‌", " ").strip()


def n0(v):
    return f"{v:,.0f}".translate(FA)


def n1(v):
    return f"{v:,.1f}".replace(".", "٫").translate(FA) if False else f"{v:,.1f}".translate(str.maketrans("0123456789.,", "۰۱۲۳۴۵۶۷۸۹٫٬"))


def pct(p):
    if p is None:
        return '<span class="chg flat">—</span>'
    if abs(p) < 0.005:
        return '<span class="chg flat">۰٫۰۰٪</span>'
    cls, ar = ("up", "▲") if p > 0 else ("down", "▼")
    return f'<span class="chg {cls}" dir="ltr">{ar} {abs(p):.2f}٪</span>'.translate(FA)


def load(sample):
    import os
    mw = json.load(open(os.environ.get("BOURSE_MW") or ROOT / "data/iran/tse/marketwatch.json"))["marketwatch"]
    st = {c["insCode"]: c for c in json.load(open(ROOT / "data/iran/tse/stocks.json"))["companies"]}
    rows = []
    for r in mw:
        c = st.get(r["insCode"])
        if not c or not r.get("py") or not r.get("pcl"):
            continue
        sym = fix(r["lva"])
        rows.append(dict(sym=sym, name=fix(c["name"]), mcap=c["mcap"], close=r["pcl"] / 10, last=r["pdv"] / 10,
                         chg=(r["pcl"] - r["py"]) / r["py"] * 100, last_chg=(r["pdv"] - r["py"]) / r["py"] * 100,
                         value=r["qtc"] / 10 / 1e9, vol=r["qtj"], trades=r["ztt"], sector=c.get("sector", ""),
                         hi=r["pmx"], lo=r["pmn"], flow=r["flow"]))
    return rows


TEHRAN = datetime.timezone(datetime.timedelta(hours=3, minutes=30))


def fetched_at():
    """When the market data was fetched: $BOURSE_MW.meta.json (this run), else data/iran/tse/meta.json."""
    import os
    for f in ([os.environ["BOURSE_MW"] + ".meta.json"] if os.environ.get("BOURSE_MW") else []) + [str(ROOT / "data/iran/tse/meta.json")]:
        try:
            return datetime.datetime.fromisoformat(json.loads(pathlib.Path(f).read_text(encoding="utf-8"))["fetched_utc"])
        except (OSError, ValueError, KeyError, TypeError):
            continue
    return None


def b64(p):
    return base64.b64encode(pathlib.Path(p).read_bytes()).decode()


def card(top, ups, downs, active, adv, dec, flat, total_val, idx, notes, date, sample, label):
    jy, jm, jd = g2j(date.year, date.month, date.day)
    fa_date = f"{FA_DAYS[date.weekday()]} {str(jd).translate(FA)} {FA_MONTHS[jm-1]} {str(jy).translate(FA)}"
    f = lambda w, n: f"@font-face{{font-family:Vz;font-weight:{w};src:url(data:font/woff2;base64,{b64(FONTS / f'IRANYekanXFaNum-{n}.woff2')})}}"
    fonts = "".join(f(w, n) for w, n in [(400, "Regular"), (500, "Medium"), (700, "Bold"), (800, "ExtraBold"), (900, "Black")])
    logo = b64(ROOT / "brand/logo/ditoman-fa-v2-dark.png")
    dmark = b64(ROOT / "brand/logo/ditoman-d-on-dark.png")
    css = fonts + """
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;background:#000;color:#f2f0ea;font-family:Vz,sans-serif;direction:rtl}
.frame{margin:0 10px 10px;background:#171a1a;width:1060px}
.top{margin:0 -10px;background:#000;color:#f2f0ea;height:112px;display:flex;align-items:center;justify-content:space-between;padding:0 40px;border-bottom:6px solid #e9b23e}
.top span{font-size:25px;font-weight:500;width:300px;white-space:nowrap}.top .tm{text-align:left}.top img{height:70px}
main{padding:0 40px}
.title{display:flex;justify-content:space-between;align-items:baseline;padding:18px 0 14px;border-bottom:4px solid #f2f0ea}
.title h1{font-size:58px;font-weight:900;line-height:1.15}.title em{font-size:26px;color:#a9ada7;font-style:normal;font-weight:500}
.blk{border-bottom:3px solid #f2f0ea;padding-bottom:14px}
.bh{display:flex;justify-content:space-between;align-items:baseline;padding-top:20px}.bh h2{font-size:42px;font-weight:900}.sub{font-size:24px;color:#a9ada7;font-weight:500}
.kpi{display:grid;grid-template-columns:repeat(var(--n),1fr);margin-top:14px;border-top:6px solid #2f6bff}
.kpi div{padding:10px 14px 4px;border-left:1px solid #3b403e}.kpi div:last-child{border-left:0}
.kpi b{display:block;font-size:24px;font-weight:600;color:#a9ada7}.kpi i{display:block;font-style:normal;font-size:44px;font-weight:900;line-height:1.25}
.kpi .chg{font-size:24px}
.chg{font-size:24px;font-weight:700;white-space:nowrap}.chg.up{color:#35d0a5}.chg.down{color:#ff4d45}.chg.flat{color:#a9ada7}
table{width:100%;border-collapse:collapse;margin-top:10px}
th{font-size:21px;color:#a9ada7;font-weight:500;text-align:right;padding:4px 6px;border-bottom:1px solid #f2f0ea}
td{font-size:28px;font-weight:700;padding:6px 6px;border-bottom:1px solid #2d3231;white-space:nowrap}
td.s{font-weight:900;font-size:30px}td.n{font-weight:500;font-size:22px;color:#a9ada7;max-width:300px;overflow:hidden;text-overflow:ellipsis}
td.l{text-align:left}
.two{display:grid;grid-template-columns:1fr 1fr;column-gap:36px}
.two table td{font-size:26px}.two h3{font-size:30px;font-weight:900;margin-top:16px}
.notes li{font-size:26px;font-weight:600;line-height:1.7;margin-right:26px}
.foot{display:flex;align-items:center;gap:16px;padding:0 40px;height:96px;direction:ltr}.foot img{width:64px;height:64px}
.foot .url{font-size:25px;font-weight:700}.foot .src{margin-left:auto;text-align:right;direction:rtl;font-size:21px;color:#a9ada7;line-height:1.55}
.sample{position:absolute;top:128px;left:50%;transform:translateX(-50%);background:#ffcc4d;color:#1a1300;font:800 22px Vz;padding:8px 22px;border-radius:999px;z-index:9}
"""
    import os
    if os.environ.get("BOURSE_THEME", "dark") != "light":  # reverse of the price card: black body, white text, cream header
        logo = b64(ROOT / "brand/logo/ditoman-fa-v2-light.png")
        css = css.replace(".top{margin:0 -10px;background:#000;color:#f2f0ea;", ".top{margin:0 -10px;background:#f4f1ea;color:#111;")
    if os.environ.get("BOURSE_THEME") == "light":  # cream ground, black text (like the price card)
        for a, b in [("body{width:1080px;background:#000;color:#f2f0ea", "body{width:1080px;background:#f4f1ea;color:#111"),
                     (".frame{margin:0 10px 10px;background:#171a1a", ".frame{margin:0 10px 10px;background:#f4f1ea"),
                     ("border-bottom:4px solid #f2f0ea", "border-bottom:4px solid #111"), ("border-bottom:3px solid #f2f0ea", "border-bottom:3px solid #111"),
                     ("border-bottom:1px solid #f2f0ea", "border-bottom:1px solid #111"), ("border-bottom:1px solid #2d3231", "border-bottom:1px solid #d8d2c3"),
                     ("border-left:1px solid #3b403e", "border-left:1px solid #d8d2c3"), ("color:#a9ada7", "color:#5d625e"),
                     (".chg.up{color:#35d0a5}", ".chg.up{color:#0d8a62}"), (".chg.down{color:#ff4d45}", ".chg.down{color:#d4281f}")]:
            css = css.replace(a, b)
    def tbl(rows, cols):
        h = "<tr>" + "".join(f"<th>{c[0]}</th>" for c in cols) + "</tr>"
        for r in rows:
            h += "<tr>" + "".join(f'<td class="{c[2]}">{c[1](r)}</td>' for c in cols) + "</tr>"
        return f"<table>{h}</table>"
    t20 = tbl(top, [("نماد", lambda r: r["sym"], "s"), ("شرکت", lambda r: r["name"], "n"),
                    ("قیمت پایانی (تومان)", lambda r: n0(r["close"]), "l"), ("تغییر", lambda r: pct(r["chg"]), "l"),
                    ("ارزش معاملات (میلیارد تومان)", lambda r: n0(r["value"]), "l")])
    mini = lambda rows: tbl(rows, [("نماد", lambda r: r["sym"], "s"), ("قیمت (تومان)", lambda r: n0(r["close"]), "l"),
                                   ("تغییر", lambda r: pct(r["chg"]), "l")])
    kp = ""
    if idx:
        kp += f'<div><b>{idx["name"]}</b><i dir="ltr">{n0(idx["value"])}</i>{pct(idx.get("pct"))}</div>'
    kp += f'<div><b>معاملات · میلیارد تومان</b><i>{n0(total_val)}</i></div>'
    kp += f'<div><b>مثبت / منفی</b><i>{n0(adv)} / {n0(dec)}</i></div>'
    kp += f'<div><b>نماد بدون تغییر</b><i>{n0(flat)}</i></div>'
    ncell = kp.count('<div>')
    nt = ""
    if notes:
        nt = '<section class="blk"><div class="bh"><h2>اطلاعیه‌ها و رویدادها</h2><span class="sub">کدال · سازمان بورس</span></div><ul class="notes">' + "".join(f"<li>{x}</li>" for x in notes) + "</ul></section>"
    sam = '<div class="sample">SAMPLE · نمونه</div>' if sample else ""
    return f'''<!doctype html><html lang="fa" dir="rtl"><head><meta charset="utf-8"><style>{css}</style></head><body>{sam}
<div class="frame"><header class="top"><span>{fa_date}</span><img src="data:image/png;base64,{logo}"><span class="tm">{label}</span></header>
<main><div class="title"><h1>بورس تهران</h1><em>گزارش میان‌روز · قیمت پایانی</em></div>
<section class="blk"><div class="bh"><h2>تصویر کلی بازار</h2><span class="sub">بورس + فرابورس · سهام</span></div><div class="kpi" style="--n:{ncell}">{kp}</div></section>
<section class="blk"><div class="bh"><h2>۲۰ شرکت بزرگ بورس</h2><span class="sub">بر پایه ارزش بازار</span></div>{t20}</section>
<section class="blk"><div class="two"><div><h3>بیشترین رشد</h3>{mini(ups)}</div><div><h3>بیشترین افت</h3>{mini(downs)}</div></div>
<div class="bh"><h2>بیشترین ارزش معاملات</h2><span class="sub">میلیارد تومان</span></div>
{tbl(active, [("نماد", lambda r: r["sym"], "s"), ("ارزش معاملات", lambda r: n0(r["value"]), "l"), ("قیمت (تومان)", lambda r: n0(r["close"]), "l"), ("تغییر", lambda r: pct(r["chg"]), "l")])}</section>
{nt}</main>
<footer class="foot"><img src="data:image/png;base64,{dmark}"><span class="url">ditoman.com</span>
<div class="src"><b>منبع:</b> سامانه رسمی TSETMC (شرکت مدیریت فناوری بورس تهران)<br>تغییر نسبت به پایانی روز قبل · توصیه سرمایه‌گذاری نیست</div></footer></div></body></html>'''


def main():
    a = sys.argv[1:]
    sample = "--sample" in a
    date = datetime.date.fromisoformat(a[a.index("--date") + 1]) if "--date" in a else datetime.date.today()
    rows = [r for r in load(sample) if r["flow"] in (1, 2)]
    top = sorted(rows, key=lambda r: -r["mcap"])[:20]
    liquid = [r for r in rows if r["value"] >= 20]  # at least 20 bn toman traded, so thin symbols do not dominate
    ups = sorted(liquid, key=lambda r: -r["chg"])[:7]
    downs = sorted(liquid, key=lambda r: r["chg"])[:7]
    active = sorted(rows, key=lambda r: -r["value"])[:7]
    adv = sum(1 for r in rows if r["chg"] > 0.005); dec = sum(1 for r in rows if r["chg"] < -0.005); flat = len(rows) - adv - dec
    total = sum(r["value"] for r in rows)
    at = fetched_at()
    idx = None
    p = OUT / "index.json"
    if p.exists():
        idx = json.loads(p.read_text())
        # an index left over from an earlier day (the index API did not answer today) is not shown
        if not idx.get("fetched_utc") or not at or abs((datetime.datetime.fromisoformat(idx["fetched_utc"]) - at).total_seconds()) > 3600:
            print("index.json is not from this fetch; left out"); idx = None
    notes = json.loads((OUT / "notes.json").read_text()) if (OUT / "notes.json").exists() else []
    # the real time of the data, never a fixed hour (PLAN-2027-Q1, route D step 4)
    label = (f"ساعت {at.astimezone(TEHRAN):%H:%M} به وقت تهران".translate(FA) if at else "زمان داده نامعلوم")
    html = card(top, ups, downs, active, adv, dec, flat, total, idx, notes, date, sample, label)
    OUT.mkdir(parents=True, exist_ok=True)
    jy, jm, jd = g2j(date.year, date.month, date.day)
    L = lambda r: f"{r['sym']} {r['chg']:+.1f}٪".replace("+", "▲ ").replace("-", "▼ ").translate(FA)
    cap = (f"📊 بورس تهران · گزارش میان‌روز\n{FA_DAYS[date.weekday()]} {jd} {FA_MONTHS[jm-1]} {jy}".translate(FA) + "\n\n"
           + (f"شاخص کل: {n0(idx['value'])} ({idx.get('pct', 0):+.2f}٪)\n".translate(FA) if idx else "")
           + f"ارزش معاملات سهام: {n0(total)} میلیارد تومان\nنمادهای مثبت {n0(adv)} · منفی {n0(dec)}\n\n"
           + "🟢 بیشترین رشد: " + "، ".join(L(r) for r in ups[:4]) + "\n🔴 بیشترین افت: " + "، ".join(L(r) for r in downs[:4])
           + "\n💰 بیشترین ارزش معاملات: " + "، ".join(r["sym"] for r in active[:4])
           + ("\n\n" + "\n".join("• " + x for x in notes) if notes else "")
           + "\n\nمنبع: TSETMC · اطلاعات آماری است و توصیه سرمایه‌گذاری نیست.\nیادگیری • ارتباط • تکامل\nLearn • Connect • Evolve\n@Ditoman_tm")
    (OUT / "caption.txt").write_text(cap, encoding="utf-8")
    (OUT / ".card.html").write_text(html, encoding="utf-8")
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        b = pw.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 2000})
        pg.goto((OUT / ".card.html").as_uri()); pg.wait_for_timeout(400)
        pg.screenshot(path=str(OUT / "latest.png"), full_page=True); b.close()
    if total < 1000 and "--sample" not in a:
        print("SKIP: market closed or no trades"); sys.exit(3)
    print("rows", len(rows), "adv", adv, "dec", dec, "value bn", round(total))
    print("top1", top[0]["sym"], "ups", [r["sym"] for r in ups], "downs", [r["sym"] for r in downs])


main()
