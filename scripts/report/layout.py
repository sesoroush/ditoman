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
        M = S.get("market") or {}
        def rng(lo, hi, mill=False):
            if mill:
                f = lambda v: f"{v / 1e6:.2f}".replace(".", "/").translate(FA)
                return f"{f(lo)}–{f(hi)} میلیون"
            g = lambda v: str(round(v / 1000)).translate(FA)
            return f"{g(lo)}–{g(hi)} هزار"
        row2 = ""
        if M:
            row2 = f'''
 <div class="trio t2"><div><b>تخم‌مرغ<small>شانه ۳۰ عددی</small></b><i>{rng(M["egg_tray_low"], M["egg_tray_high"])}</i></div>
 <div><b>چای ایرانی<small>بسته ۴۵۰ گرمی</small></b><i>{rng(M["tea_iran_low"], M["tea_iran_high"])}</i></div>
 <div><b>چای خارجی<small>بسته ۵۰۰ گرمی</small></b><i>{rng(M["tea_foreign_low"], M["tea_foreign_high"], True)}</i></div></div>
 <p class="note2">{M["label"]}</p>'''
        basket = f'''
<section class="blk b2"><div class="bh"><h2>سبد خرید خانوار</h2><span class="sub">میانگین ماهانه<i class="sep"></i>{S["period"]}</span></div>
 <div class="sub2">مناطق شهری ایران<i class="sep"></i>قیمت تقریبی به تومان، هر کیلو مگر واحد دیگری نوشته شده باشد</div>
 <div class="rice"><div class="rc ir"><b>برنج ایرانی درجه‌یک</b><i>{fa_int(ir)}</i><u></u></div>
 <div class="rc fo"><b>برنج خارجی درجه‌یک</b><i>{fa_int(fr)}</i><u></u></div></div>
 <p class="note">برای ۵ کیلو، برنج ایرانی حدود {diff_t} میلیون تومان بیشتر هزینه دارد.</p>
 <div class="trio"><div><b>مرغ<small>هر کیلو</small></b><i>{fa_int(S["chicken"])}</i></div>
 <div><b>تخم‌مرغ<small>هر کیلو</small></b><i>{fa_int(S["eggs"])}</i></div>
 <div><b>گوشت گوسفندی<small>هر کیلو</small></b><i>{fa_int(S["lamb"])}</i></div></div>{row2}</section>'''

    css = f'''{fonts}
@font-face{{font-family:Pf;font-weight:400 900;src:url(data:font/ttf;base64,{b64(FONTS / "PlayfairDisplay.ttf")})}}
@font-face{{font-family:Pf;font-style:italic;font-weight:400 900;src:url(data:font/ttf;base64,{b64(FONTS / "PlayfairDisplay-Italic.ttf")})}}
@font-face{{font-family:Br;font-weight:200 800;src:url(data:font/ttf;base64,{b64(FONTS / "BricolageGrotesque.ttf")})}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;background:#101313;color:#101313;font-family:Vz,sans-serif;direction:rtl}}
.frame{{margin:0 10px 10px;background:#fffefb;width:1060px}}
.top{{margin:0 -10px;background:#101313;color:#f2f0ea;height:112px;display:flex;align-items:center;justify-content:space-between;padding:0 40px;border-bottom:6px solid #e9b23e}}
.top span{{font-size:25px;font-weight:500;width:300px;white-space:nowrap}}
.top .tm{{text-align:left}}
.top img{{height:70px}}
main{{padding:0 40px}}
.title{{display:flex;justify-content:space-between;align-items:baseline;height:105px;padding-top:18px;border-bottom:4px solid #101313}}
.title h1{{font-size:64px;font-weight:900;line-height:1.1}}
.title em{{font-family:Pf,serif;font-style:italic;font-size:42px;color:#3a403a;direction:ltr;font-weight:400}}
.blk{{border-bottom:3px solid #101313;position:relative;overflow:hidden}}
.b1{{height:422px}} .b2{{height:auto;padding-bottom:6px;border-bottom:3px solid #101313}} .b3{{height:462px}} .b4{{height:205px}} .b5{{height:262px}}
.bh{{display:flex;justify-content:space-between;align-items:baseline;padding-top:22px}}
.bh h2{{font-size:46px;font-weight:900;line-height:1.2}}
.sub{{font-size:26px;color:#3a403a;font-weight:500}}
.sep{{display:inline-block;width:6px;height:6px;border:1.5px solid #b9b8b0;margin:0 12px;vertical-align:middle}}
.sub2{{font-size:26px;color:#3a403a;font-weight:500;text-align:right;margin-top:2px}}
.iran{{display:grid;grid-template-columns:1fr 1fr;column-gap:45px;margin-top:20px;position:relative;height:316px}}
.iran:after{{content:"";position:absolute;left:50%;margin-left:-1px;top:8px;bottom:0;border-left:1px solid #b8b6ad}}
.iran .col{{border-top:6px solid #2f6bff;display:flex;flex-direction:column}}
.ic{{display:grid;grid-template-columns:1fr auto;grid-template-rows:auto auto;align-items:baseline;height:103px;padding-top:8px;border-bottom:1px solid #b8b6ad}}
.ic:last-child{{border-bottom:0}}
.icl{{display:contents}}
.icl b{{grid-column:1;grid-row:1;font-size:31px;font-weight:800;text-align:right;line-height:1.3}}
.icl span{{grid-column:2;grid-row:1;font-size:24px;color:#3a403a;justify-self:start;font-weight:500}}
.icv{{grid-column:1;grid-row:2;font-size:46px;font-weight:900;text-align:right;line-height:1.1}}
.ic .chg{{grid-column:2;grid-row:2;justify-self:start;font-size:24px}}
.chg{{font-size:24px;font-weight:700;white-space:nowrap;font-family:Vz}}
.chg.up{{color:#0b6a52}} .chg.down{{color:#b32c25}} .chg.flat{{color:#3a403a}}
.rice{{display:grid;grid-template-columns:1fr 1fr;background:#e3e9e0;margin-top:16px;height:148px;position:relative}}
.rice:after{{content:"";position:absolute;left:50%;top:18px;bottom:20px;border-left:1px solid #b8b6ad}}
.rc{{padding:14px 22px 0}} .rc b{{display:block;font-size:31px;font-weight:800;line-height:1.4}}
.rc i{{display:block;font-style:normal;font-size:54px;font-weight:900;line-height:1.1;margin-top:2px}}
.rc u{{display:block;height:6px;margin-top:6px}}
.rc.ir u{{background:#2f6bff}} .rc.fo u{{background:linear-gradient(to left,#636e66 0,#636e66 57%,#c7cbbe 57%,#c7cbbe 100%)}}
.note{{font-size:31px;font-weight:700;color:#213d76;margin:12px 0 6px;text-align:right}}
.trio{{display:grid;grid-template-columns:repeat(3,1fr);height:auto;padding:6px 0 8px}}
.trio div{{padding:0 20px;border-left:1px solid #b8b6ad}} .trio div:last-child{{border-left:0}}
.trio b{{display:block;font-size:33px;font-weight:800;line-height:1.25;white-space:nowrap}} .trio small{{display:block;font-size:23px;font-weight:500;color:#3a403a;line-height:1.25;white-space:nowrap}} .trio.t2{{margin-top:6px;border-top:1px solid #b8b6ad;padding-top:6px}} .trio.t2 i{{font-size:35px;white-space:nowrap}} .note2{{font-size:22px;color:#3a403a;margin:4px 0 10px;text-align:right;line-height:1.5}} .trio i{{display:block;font-style:normal;font-size:46px;font-weight:900;line-height:1.1}}
.gl{{margin-top:14px}}
.gr{{display:grid;grid-template-columns:365px 225px 240px 150px;height:50px;align-items:center;border-bottom:1px solid #b8b6ad}}
.gr:last-child{{border-bottom:0}}
.gr .chg{{grid-column:4;justify-self:end}}
.gr .v{{grid-column:3;font-size:37px;font-weight:800;direction:ltr;text-align:right;justify-self:start;font-family:Vz}}
.gr .u{{grid-column:2;font-size:25px;color:#3a403a;text-align:right;font-weight:500}}
.gr b{{grid-column:1;font-size:34px;font-weight:800;text-align:right}}
.cmg{{display:grid;grid-template-columns:repeat(3,1fr);margin-top:14px;height:110px}}
.cm{{padding:0 14px;border-left:1px solid #b8b6ad}} .cm:last-child{{border-left:0}}
.cm b{{display:block;font-size:35px;font-weight:800;line-height:1.5}}
.cm .row2{{display:flex;justify-content:space-between;align-items:baseline}}
.cm i{{font-style:normal;font-size:46px;font-weight:800;line-height:1}}
.fxg{{display:grid;grid-template-columns:repeat(3,1fr);direction:ltr;margin-top:8px}}
.fx{{padding:0 4px 6px;border-bottom:1px solid #b8b6ad;margin-right:12px}} .fx:nth-child(3n){{margin-right:0}} .fx:nth-last-child(-n+3){{border-bottom:0}}
.fx .p{{line-height:1.25;font-family:Br;font-size:26px;font-weight:600;color:#3a403a;direction:ltr;letter-spacing:.03em}}
.fx .r{{display:flex;justify-content:space-between;align-items:baseline;font-family:Pf,serif}}
.fx .r b{{font-size:39px;font-weight:700;line-height:1.1;font-variant-numeric:lining-nums}} .fx .r .chg{{font-family:Vz;font-size:23px}}
.foot{{display:flex;align-items:center;gap:16px;padding:0 40px;height:96px;direction:ltr}}
.foot img{{width:64px;height:64px}}
.foot .url{{font-size:25px;font-weight:700;font-family:Vz}}
.foot .src{{margin-left:auto;text-align:right;direction:rtl;font-size:22px;color:#3a403a;line-height:1.55}} .foot .src b{{color:#101313;font-weight:700;font-size:23px}} .foot .src .l1{{color:#101313;font-weight:700;font-size:23px}}
.sample{{position:absolute;top:130px;left:50%;transform:translateX(-50%);background:#ffcc4d;color:#1a1300;font:800 22px Vz;padding:8px 22px;border-radius:999px;z-index:9}}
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
    SEP = '<i class="sep"></i>'
    cmh = "".join(f'<div class="cm"><b>{k}</b><div class="row2"><i>{fa_dec(F[k]["value"],1)}</i>{chg(F[k].get("chg"))}</div></div>' for k in ("گندم","ذرت","سویا") if k in F)
    html = f'''<!doctype html><html lang="fa" dir="rtl"><head><meta charset="utf-8"><style>{css}</style></head><body>
{'<div class="sample">SAMPLE · نمونه</div>' if sample else ''}
<div class="frame">
<header class="top"><span>{dt_html}</span><img src="data:image/png;base64,{logo}" alt="دیتومان"><span class="tm">{data["time_fa"]}</span></header>
<main>
<div class="title"><h1>{data["title_fa"]}</h1><em>{data["title_en"]}</em></div>
<section class="blk b1"><div class="bh"><h2>ارز و طلای ایران</h2><span class="sub">تومان{SEP}{data["iran_updated"]}</span></div>
<div class="iran">{ucol([("دلار آزاد", "هر دلار"), ("یورو", "هر یورو"), ("درهم امارات", "هر درهم")])}
{ucol([("طلای ۱۸ عیار · گرمی", "هر گرم"), ("سکه امامی", "هر قطعه"), ("یوان چین", "هر یوان")])}</div></section>
<section class="blk b3"><div class="bh"><h2>بازار جهانی</h2><span class="sub">دلار آمریکا</span></div><div class="gl">{gh}</div></section>
<section class="blk b5"><div class="bh"><h2>جفت‌ارزهای جهانی</h2><span class="sub">ارز دوم به‌ازای یک واحد ارز اول</span></div><div class="fxg">{fx}</div></section>
<section class="blk b4"><div class="bh"><h2>غلات و دانه‌های روغنی</h2><span class="sub">بورس شیکاگو{SEP}دلار برای هر تن</span></div>
<div class="cmg">{cmh}</div></section>
{basket}
</main>
<footer class="foot"><img src="data:image/png;base64,{dmark}" alt="D"><span class="url">ditoman.com/prices.html</span>
<div class="src"><span class="l1"><b>بازارها:</b> {data["src_markets"]}</span><br>{data["src_food"]}</div></footer>
</div>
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
        cuts = pg.evaluate("[...document.querySelectorAll('.blk')].map(b=>Math.round(b.getBoundingClientRect().bottom+window.scrollY+3))")
        (ROOT / "market" / ".cuts.json").write_text(__import__("json").dumps({"height": h, "cuts": cuts}))
        pg.screenshot(path=str(out_png), full_page=True)
        b.close()
    return h
