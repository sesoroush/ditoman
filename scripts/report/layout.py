"""Ditoman price report, layout v2 (9 Dec 2026): 1080 px wide card with the new Persian logo.
Fed by build.py: market data from market/latest.json, staples from market/staples.json."""
import base64, pathlib, datetime
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
FONTS = HERE / "fonts"
FA = str.maketrans("0123456789.", "۰۱۲۳۴۵۶۷۸۹٫")
INK, PAPER, MUTED, RULE = "#0b0b0b", "#f6f3ec", "#6b6a66", "rgba(11,11,11,.85)"
BLUE, GOLD, UP, DOWN = "#2f6bff", "#f5a100", "#1d7a4f", "#9c2a22"


def b64(p):
    return base64.b64encode(pathlib.Path(p).read_bytes()).decode()


def fa_int(v):
    return f"{v:,.0f}".translate(FA)


def fa_dec(v, dp, slash=True):
    s = f"{v:,.{dp}f}"
    s = s.replace(".", "/") if slash else s
    return s.translate(FA)


def chg(pct, fa=True):
    if pct is None or pct == 0:
        return '<span class="chg flat">—</span>'
    cls = "up" if pct > 0 else "down"
    arrow = "▲" if pct > 0 else "▼"
    n = f"{abs(pct):.2f}"
    txt = n.replace(".", "٫").translate(FA) + "٪" if fa else n + "%"
    return f'<span class="chg {cls}" dir="ltr">{arrow} {txt}</span>'


def iran_cell(name, unit, it):
    return (f'<div class="ic"><div class="icl"><b>{name}</b><span>{unit}</span></div>'
            f'<div class="icv">{fa_int(it["value"])}</div>{chg(it.get("chg"))}</div>')


def grow(name, unit, value, dp, c):
    return (f'<div class="gr"><b>{name}</b><span class="u">{unit}</span>'
            f'<span class="v">{fa_dec(value, dp)}</span>{chg(c)}</div>')


def render(data, out_png, sample=False):
    I = {x["fa"]: x for x in data["iran"]}
    G = {x["fa"]: x for x in data["global"]}
    F = {x["fa"]: x for x in data["food"]}
    S = data.get("staples") or {}
    css_font = lambda w, f: (f'@font-face{{font-family:Vz;font-weight:{w};'
                             f'src:url(data:font/woff2;base64,{b64(FONTS / f)})}}')
    fonts = "".join(css_font(w, f"IRANYekanXFaNum-{n}.woff2") for w, n in
                    [(400, "Regular"), (500, "Medium"), (700, "Bold"), (800, "ExtraBold"), (900, "Black")])
    logo = b64(ROOT / "brand" / "logo" / "ditoman-fa-v2-dark.png")
    dmark = b64(ROOT / "brand" / "logo" / "ditoman-d-on-dark.png")

    basket = ""
    if S.get("show"):
        ir, fr = S["rice_iran"], S["rice_foreign"]
        diff = (ir - fr) * 5 / 1e6
        diff_t = f"{diff:.2f}".replace(".", "/").translate(FA)
        basket = f'''
<section class="blk"><div class="bh"><h2>سبد خرید خانوار</h2><span class="sub">میانگین ماهانه ▪ {S["period"]}</span></div>
 <div class="sub2">مناطق شهری ایران ▪ قیمت تقریبی هر کیلو به تومان</div>
 <div class="rice"><div class="rc ir"><b>برنج ایرانی درجه‌یک</b><i>{fa_int(ir)}</i><u></u></div>
 <div class="rc fo"><b>برنج خارجی درجه‌یک</b><i>{fa_int(fr)}</i><u></u></div></div>
 <p class="note">برای ۵ کیلو، برنج ایرانی حدود {diff_t} میلیون تومان بیشتر هزینه دارد.</p>
 <div class="trio"><div><b>مرغ ماشینی</b><i>{fa_int(S["chicken"])}</i></div>
 <div><b>تخم‌مرغ ماشینی</b><i>{fa_int(S["eggs"])}</i></div>
 <div><b>گوشت گوسفندی</b><i>{fa_int(S["lamb"])}</i></div></div></section>'''

    css = f'''{fonts}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;background:{PAPER};color:{INK};font-family:Vz,sans-serif;direction:rtl}}
.top{{background:#0c0c0c;color:#f2f0ea;height:108px;display:flex;align-items:center;justify-content:space-between;padding:0 40px;border-bottom:6px solid {GOLD}}}
.top span{{font-size:25px;font-weight:500;width:300px}}
.top .tm{{text-align:left;direction:rtl}}
.top img{{height:72px}}
main{{padding:0 50px}}
.title{{display:flex;justify-content:space-between;align-items:baseline;padding:22px 0 8px;border-bottom:3px solid {INK}}}
.title h1{{font-size:62px;font-weight:900;line-height:1.1}}
.title em{{font-family:Georgia,serif;font-style:italic;font-size:42px;color:{MUTED};direction:ltr}}
.blk{{padding:16px 0 14px;border-bottom:2px solid {RULE}}}
.bh{{display:flex;justify-content:space-between;align-items:baseline}}
.bh h2{{font-size:46px;font-weight:900}}
.sub{{font-size:25px;color:{MUTED};font-weight:500}}
.sub2{{font-size:25px;color:{MUTED};margin:2px 0 10px;text-align:right}}
.iran{{display:grid;grid-template-columns:1fr 1fr;column-gap:46px;margin-top:12px}}
.iran .col{{border-top:5px solid {BLUE}}}
.ic{{display:grid;grid-template-columns:auto 1fr;grid-template-rows:auto auto;align-items:baseline;padding:8px 0 6px;border-bottom:1px solid rgba(11,11,11,.22)}}
.ic:last-child{{border-bottom:0}}
.icl{{display:contents}}
.icl b{{grid-column:2;grid-row:1;font-size:29px;font-weight:800;text-align:right}}
.icl span{{grid-column:1;grid-row:1;font-size:21px;color:{MUTED};justify-self:start}}
.icv{{grid-column:2;grid-row:2;font-size:46px;font-weight:900;text-align:right;line-height:1.1}}
.ic .chg{{grid-column:1;grid-row:2;justify-self:start;font-size:22px}}
.chg{{font-size:24px;font-weight:700;white-space:nowrap}}
.chg.up{{color:{UP}}} .chg.down{{color:{DOWN}}} .chg.flat{{color:{MUTED}}}
.rice{{display:grid;grid-template-columns:1fr 1fr;background:#e9e8e1;margin-top:4px;padding:12px 22px}}
.rc{{padding:0 6px}} .rc b{{display:block;font-size:31px;font-weight:800}} .rc i{{display:block;font-style:normal;font-size:54px;font-weight:900;margin-top:6px}}
.rc u{{display:block;height:6px;margin-top:10px;background:{BLUE}}} .rc.fo u{{background:#5f635c}}
.note{{font-size:27px;font-weight:700;color:#1f3a8a;margin:10px 0 10px}}
.trio{{display:grid;grid-template-columns:repeat(3,1fr)}}
.trio div{{padding:0 20px;border-left:1px solid rgba(11,11,11,.25)}} .trio div:last-child{{border-left:0}}
.trio b{{display:block;font-size:30px;font-weight:800}} .trio i{{display:block;font-style:normal;font-size:42px;font-weight:900;margin-top:4px}}
.gr{{display:grid;grid-template-columns:330px 1fr 250px 190px;align-items:center;gap:0;padding:3px 0;border-bottom:1px solid rgba(11,11,11,.22)}}
.gr:last-child{{border-bottom:0}}
.gr b{{font-size:32px;font-weight:800}} .gr .u{{font-size:23px;color:{MUTED}}}
.gr .v{{font-size:38px;font-weight:900;direction:ltr;text-align:left}}
.gr .chg{{text-align:left;direction:ltr}}
.two{{display:grid;grid-template-columns:1fr 1fr;column-gap:30px;margin-top:10px}}
.cm{{padding:0 12px}} .cm b{{display:block;font-size:34px;font-weight:900}} .cm i{{display:block;font-style:normal;font-size:42px;font-weight:900;margin:2px 0}}
.fxg{{display:grid;grid-template-columns:repeat(3,1fr);direction:ltr;margin-top:12px}}
.fx{{padding:4px 4px 6px;border-bottom:1px solid rgba(11,11,11,.22)}} .fx:nth-last-child(-n+3){{border-bottom:0}}
.fx .p{{font-size:24px;font-weight:700;color:{MUTED};direction:ltr}} .fx .r{{display:flex;justify-content:space-between;align-items:baseline;padding-right:30px;font-family:Georgia,serif}}
.fx .r b{{font-size:38px;font-weight:700}} .fx .r .chg{{font-family:Vz}}
.foot{{display:flex;align-items:center;gap:22px;background:#0c0c0c;color:#f2f0ea;padding:16px 40px;margin-top:0;direction:rtl}}
.foot img{{width:72px;height:72px;border-radius:6px}}
.foot .url{{font-size:27px;font-weight:700;direction:ltr;font-family:Vz}}
.foot .src{{margin-right:auto;text-align:right;font-size:21px;color:#cfcbc2;line-height:1.7}} .foot .src b{{color:#fff}}
.sample{{position:absolute;top:130px;left:50%;transform:translateX(-50%);background:#ffcc4d;color:#1a1300;font:800 22px Vz;padding:8px 22px;border-radius:999px}}
'''
    ucol = lambda keys: '<div class="col">' + "".join(
        iran_cell(I[k]["fa"], u, I[k]) for k, u in keys) + "</div>"
    fx = "".join(f'<div class="fx"><div class="p">{it["en"]}</div><div class="r"><b>{it["value"]:.{it.get("dp", 4)}f}</b>{chg(it.get("chg"))}</div></div>'
                 for it in data["forex"])
    grows = [("نفت برنت", "بشکه", "نفت برنت", 2), ("طلای جهانی", "اونس تروا", "طلا · هر اونس", 2),
             ("بیت‌کوین", "واحد", "بیت‌کوین", 0), ("نقره", "اونس تروا", "نقره · هر اونس", 2),
             ("مس", "تن متریک", "مس · هر تن", 0), ("روی", "تن متریک", "روی · هر تن", 0),
             ("گاز طبیعی آمریکا", "میلیون BTU", "گاز طبیعی", 3)]
    gh = "".join(grow(n, u, G[k]["value"], dp, G[k].get("chg")) for n, u, k, dp in grows if k in G)
    dt_html = data["fa_date"]
    html = f'''<!doctype html><html lang="fa" dir="rtl"><head><meta charset="utf-8"><style>{css}</style></head><body>
{'<div class="sample">SAMPLE · نمونه</div>' if sample else ''}
<header class="top"><span>{dt_html}</span><img src="data:image/png;base64,{logo}" alt="دیتومان"><span class="tm">{data["time_fa"]}</span></header>
<main>
<div class="title"><h1>{data["title_fa"]}</h1><em>{data["title_en"]}</em></div>
<section class="blk"><div class="bh"><h2>ارز و طلای ایران</h2><span class="sub">تومان ▪ {data["iran_updated"]}</span></div>
<div class="iran">{ucol([("دلار آزاد", "هر دلار"), ("یورو", "هر یورو"), ("درهم امارات", "هر درهم")])}
{ucol([("طلای ۱۸ عیار · گرمی", "هر گرم"), ("سکه امامی", "هر قطعه"), ("یوان چین", "هر یوان")])}</div></section>
{basket}
<section class="blk"><div class="bh"><h2>بازار جهانی</h2><span class="sub">دلار آمریکا</span></div>{gh}</section>
<section class="blk"><div class="bh"><h2>غلات و دانه‌های روغنی</h2><span class="sub">بورس شیکاگو ▪ دلار برای هر تن</span></div>
<div class="two" style="grid-template-columns:repeat(3,1fr)">{"".join(f'<div class="cm"><b>{k}</b><i>{fa_dec(F[k]["value"],1)}</i>{chg(F[k].get("chg"))}</div>' for k in ("گندم","ذرت","سویا") if k in F)}</div></section>
<section class="blk" style="border-bottom:0"><div class="bh"><h2>جفت‌ارزهای جهانی</h2><span class="sub">ارز دوم به‌ازای یک واحد ارز اول</span></div><div class="fxg">{fx}</div></section>
</main>
<footer class="foot"><img src="data:image/png;base64,{dmark}" alt="D"><span class="url">ditoman.com/prices.html</span>
<div class="src"><b>بازارها:</b> {data["src_markets"]}<br>{data["src_food"]}</div></footer>
</body></html>'''
    html_path = ROOT / "market" / ".card.html"
    html_path.write_text(html, encoding="utf-8")
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 2000})
        pg.goto(html_path.as_uri())
        pg.wait_for_timeout(400)
        h = pg.evaluate("document.documentElement.scrollHeight")
        pg.screenshot(path=str(out_png), full_page=True)
        b.close()
    return h
