"""Ditoman daily press review (خلاصه روزنامه‌های ایران): cover image + website archive.

Usage:  python3 scripts/press/build.py press/data/2026-11-13.json   (Iran press, 10:00 Tehran)
        python3 scripts/press/build.py world/data/2026-11-23.json   (world press, 16:00 Tehran; or "kind": "world")

Data file:
{
  "date": "2026-11-13",
  "lead_fa": "...", "lead_en": "...",
  "sections": [ {"fa": "اقتصاد و بازار", "en": "Economy & markets",
                 "items": [ {"fa": "...", "en": "...", "src": "فرارو", "url": "https://..."} ]} ]
}
Writes press/<date>-post.png (+ .webp, 1254 px square, the reference layout on press/bg.png)
and adds the day to press/index.json, which press.html renders.
"""
import json, pathlib, sys, html, datetime
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "report"))
from jalali import g2j  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
sys.path.append(str(ROOT / "scripts"))
import light_pictures, media_slim  # noqa: E402
FONTS = ROOT / "scripts" / "report" / "fonts"
LOGO = ROOT / "tmn-logo-512.png"
BG = ROOT / "press" / "bg.png"
BG_WORLD = ROOT / "press" / "bg-world.png"      # same, with a cup of coffee instead of the tea (scripts/press/make_world_bg.py)
FA_DIG = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")
FA_M = ["فروردین","اردیبهشت","خرداد","تیر","مرداد","شهریور","مهر","آبان","آذر","دی","بهمن","اسفند"]
FA_WD = ["دوشنبه","سه‌شنبه","چهارشنبه","پنجشنبه","جمعه","شنبه","یکشنبه"]

CSS = """
@font-face{font-family:Yekan;src:url(%(f)s/IRANYekanXFaNum-Medium.woff2);font-weight:500}
@font-face{font-family:Yekan;src:url(%(f)s/IRANYekanXFaNum-Bold.woff2);font-weight:700}
@font-face{font-family:Yekan;src:url(%(f)s/IRANYekanXFaNum-ExtraBold.woff2);font-weight:800}
@font-face{font-family:Yekan;src:url(%(f)s/IRANYekanXFaNum-Black.woff2);font-weight:900}
@font-face{font-family:Play;src:url(%(f)s/PlayfairDisplay.ttf);font-weight:400 900}
@font-face{font-family:PlayI;src:url(%(f)s/PlayfairDisplay-Italic.ttf);font-weight:400 900;font-style:italic}
@font-face{font-family:Brico;src:url(%(f)s/BricolageGrotesque.ttf);font-weight:200 800}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1254px;height:1254px;overflow:hidden;position:relative;background:url(%(bg)s) 0 0/1254px 1254px no-repeat;font-family:Yekan,sans-serif;color:#151311}
.abs{position:absolute}
.logo{left:52px;top:36px;width:100px;height:100px}
.wm{left:168px;top:40px;display:flex;flex-direction:column;align-items:flex-start;gap:4px}
.wm .fa{font-weight:800;font-size:46px;line-height:1.1;direction:rtl}
.wm .en{font-family:Brico,sans-serif;font-weight:500;font-size:29px;letter-spacing:.3em;line-height:1;color:#1d1a17;margin-left:2px}
.div{left:440px;top:42px;width:2px;height:92px;background:rgba(40,34,28,.55)}
.badge{right:22px;top:48px;height:80px;padding:0 118px 0 44px;display:flex;align-items:center;background:linear-gradient(180deg,#C8262B,#A51D22);color:#fff;font-weight:700;font-size:38px;clip-path:polygon(0 0,100%% 0,100%% 100%%,22px 100%%);box-shadow:0 6px 14px rgba(0,0,0,.18)}
.badge svg{position:absolute;right:30px;top:11px;width:64px;height:58px}
.head{left:0;right:0;top:500px;text-align:center;direction:rtl;font-weight:900;font-size:112px;line-height:1.2;letter-spacing:-.01em}
.head b{color:#8E1B1B;font-weight:900}
.sub{left:0;right:0;top:642px;text-align:center;direction:rtl;font-weight:500;font-size:32px;color:#2b2622}
.rule{top:699px;height:2px;background:#6f6253}
.en1{left:0;right:0;top:734px;text-align:center;font-family:Play,serif;font-weight:800;font-size:76px;line-height:1.1;color:#141311}
.en2{left:0;right:0;top:822px;text-align:center;font-family:PlayI,serif;font-style:italic;font-weight:500;font-size:31px;line-height:1.3;color:#2b2622}
.date{left:0;right:0;top:900px;text-align:center;font-size:24px;color:#6f6253;font-weight:500}
.date .g{font-family:PlayI,serif;font-style:italic;direction:ltr;unicode-bidi:isolate}
.foot{left:0;right:0;bottom:0;height:92px;background:#121a1c;display:flex;align-items:center;justify-content:space-between;padding:0 52px}
.foot .l{font-family:Brico,sans-serif;font-weight:700;font-size:26px;letter-spacing:.16em;color:#F2F0E9}
.foot .r{font-family:PlayI,serif;font-style:italic;font-size:31px;color:#57D9C7}

/* The backgrounds Soroush supplied on 3 December 2026 carry the Ditoman wordmark
   in the middle of the page, with the Ditoman logo set inside it, so the generated
   block sits underneath that wordmark and the old top-left lockup is dropped. */
.logo,.wm,.div{display:none}
.scrim{left:0;right:0;top:648px;height:420px;background:linear-gradient(180deg,rgba(250,236,214,0),rgba(250,236,214,.94) 11%%,rgba(250,236,214,.94) 82%%,rgba(250,236,214,0))}
.head{top:702px;font-size:74px;line-height:1.18}
.sub{top:794px;font-size:26px}
.rule{top:840px}
.en1{top:864px;font-size:50px}
.en2{top:926px;font-size:24px;line-height:1.3}
.date{top:988px;font-size:21px}
"""

HTML = """<!doctype html><html><head><meta charset="utf-8"><style>%(css)s%(xcss)s</style></head><body>%(extra)s
<img class="abs logo" src="%(logo)s">
<div class="abs wm"><div class="fa">دیتومان</div><div class="en">DITOMAN</div></div>
<div class="abs div"></div>
<div class="abs badge">مرور روز<svg viewBox="0 0 64 58" fill="none" stroke="#F3ECE0" stroke-width="3.2" stroke-linejoin="round" stroke-linecap="round"><path d="M12 8h44v38a6 6 0 0 1-6 6H14a6 6 0 0 1-6-6V18h4z"/><path d="M12 8v38"/><path d="M20 18h12v12H20zM38 18h12M38 25h12M20 37h30M20 44h30"/></svg></div>
<div class="abs scrim"></div>
<div class="abs head">%(head_fa)s</div>
<div class="abs sub">%(sub_fa)s</div>
<div class="abs rule" style="left:60px;width:536px"></div><div class="abs rule" style="left:672px;width:522px"></div>
<div class="abs en1">%(en1)s</div>
<div class="abs en2">%(en2)s</div>
<div class="abs date" dir="rtl">%(fa_date)s &nbsp;·&nbsp; <span class="g">%(en_date)s</span></div>
<div class="abs foot"><span class="l">DITOMAN | TMN · DITOMAN.COM</span><span class="r">Learn · Connect · Evolve</span></div>
</body></html>"""


KINDS = {
    "iran": dict(dir="press",
        head_fa="خلاصه <b>روزنامه‌های</b> ایران",
        sub_fa="مرور مهم‌ترین خبرهای امروز در اقتصاد، فناوری، جامعه، صنعت، سلامت و ورزش",
        en1="Iran Daily Press Summary",
        en2="Key headlines from today’s Iranian newspapers<br>in economy, technology, society, industry, health and sports",
        e_head="Iran Daily <b>Press</b> Summary", e_sub="Key headlines from today’s Iranian newspapers",
        e_en1="ECONOMY · TECHNOLOGY · SOCIETY", e_en2="industry, health and sports, reviewed every day at 10:00 Tehran",
        extra="", xcss="", e_xcss=""),
    "world": dict(dir="world",
        head_fa="خلاصه <b>رسانه‌های</b> جهان",
        sub_fa="مرور مهم‌ترین خبرهای امروز دنیا در اقتصاد، صنعت، نوآوری، هوش مصنوعی و تجارت",
        en1="World Daily Press Summary",
        en2="Key stories from today’s global media<br>in economy, industry, innovation, AI and trade",
        e_head="World Daily <b>Press</b> Summary", e_sub="Key stories from today’s global media",
        e_en1="ECONOMY · AI · TRADE", e_en2="industry and innovation, reviewed every day at 16:00 Tehran",
        extra='', xcss='', e_xcss=''),
}


def dates(d):
    g = datetime.date.fromisoformat(d)
    jy, jm, jd = g2j(g.year, g.month, g.day)
    fa = f"{FA_WD[g.weekday()]} {jd} {FA_M[jm-1]} {jy}".translate(FA_DIG)
    en = g.strftime("%A, %-d %B %Y")
    return fa, en, f"{jy}/{jm:02d}/{jd:02d}", FA_WD[g.weekday()]


HTML_EN = """<!doctype html><html><head><meta charset="utf-8"><style>%(css)s
.wm{top:58px}.badge{font-family:Brico,sans-serif;font-weight:700;font-size:30px;letter-spacing:.12em;padding-right:122px}
.head{font-family:Play,serif;font-weight:800;font-size:66px;line-height:1.16;direction:ltr;top:702px;letter-spacing:-.01em}
.sub{font-family:PlayI,serif;font-style:italic;direction:ltr;font-size:27px;top:800px}
.en1{font-family:Brico,sans-serif;font-weight:700;font-size:31px;letter-spacing:.16em;top:872px;color:#2b2622}
.en2{top:924px;font-size:24px}
%(xcss)s%(e_xcss)s</style></head><body>%(extra)s
<img class="abs logo" src="%(logo)s">
<div class="abs wm"><div class="en">DITOMAN</div></div>
<div class="abs div"></div>
<div class="abs badge">DAILY REVIEW<svg viewBox="0 0 64 58" fill="none" stroke="#F3ECE0" stroke-width="3.2" stroke-linejoin="round" stroke-linecap="round"><path d="M12 8h44v38a6 6 0 0 1-6 6H14a6 6 0 0 1-6-6V18h4z"/><path d="M12 8v38"/><path d="M20 18h12v12H20zM38 18h12M38 25h12M20 37h30M20 44h30"/></svg></div>
<div class="abs scrim"></div>
<div class="abs head">%(e_head)s</div>
<div class="abs sub">%(e_sub)s</div>
<div class="abs rule" style="left:60px;width:536px"></div><div class="abs rule" style="left:672px;width:522px"></div>
<div class="abs en1">%(e_en1)s</div>
<div class="abs en2">%(e_en2)s</div>
<div class="abs date"><span class="g">%(en_date)s</span></div>
<div class="abs foot"><span class="l">DITOMAN | TMN · DITOMAN.COM</span><span class="r">Learn · Connect · Evolve</span></div>
</body></html>"""


def render_legacy(d, out_png, en_only=False, kind="iran"):
    from playwright.sync_api import sync_playwright
    fa, en, _, _ = dates(d)
    tpl = HTML_EN if en_only else HTML
    doc = tpl % dict(css=CSS % dict(f=FONTS.as_uri(), bg=(BG_WORLD if kind == "world" else BG).as_uri()), logo=LOGO.as_uri(), fa_date=fa, en_date=en, **KINDS[kind])
    tmp = out_png.with_suffix(".html"); tmp.write_text(doc, encoding="utf-8")
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1254, "height": 1254})
        pg.goto(tmp.as_uri()); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(300)
        pg.screenshot(path=str(out_png), full_page=False); b.close()
    tmp.unlink()
    from PIL import Image
    im = Image.open(out_png).convert("RGB")
    im.save(out_png.with_suffix(".webp"), "WEBP", quality=88, method=6); media_slim.fit(out_png.with_suffix(".webp"), im)


# ---- Layout v2 (9 Dec 2026): the new template, the same for Iran press and world media ----
import base64
V2 = {
 "iran": dict(fa_t="خلاصه روزنامه‌های ایران", fa_s="اقتصاد، فناوری، جامعه، صنعت، سلامت و ورزش",
              en_t="Iran Press Summary", en_s="Economy, technology, society, industry, health and sport"),
 "world": dict(fa_t="خلاصه رسانه‌های جهان", fa_s="اقتصاد، صنعت، نوآوری، هوش مصنوعی و تجارت",
               en_t="World Media Summary", en_s="Economy, industry, innovation, AI and trade"),
}
def _b64(p): return base64.b64encode(pathlib.Path(p).read_bytes()).decode()

def render(d, out_png, en_only=False, kind="iran"):
    from playwright.sync_api import sync_playwright
    fa, en, _, _ = dates(d)
    v = V2[kind]; rtl = not en_only
    top = _b64(ROOT / "press" / f"art-{kind}-top.jpg"); bot = _b64(ROOT / "press" / f"art-{kind}-bottom.jpg")
    logo = _b64(ROOT / "brand" / "logo" / ("ditoman-fa-v2-dark.png" if rtl else "ditoman-en-dark.png"))
    dmark = _b64(ROOT / "brand" / "logo" / "ditoman-d-on-dark.png")
    f = FONTS.as_uri()
    title, sub = (v["fa_t"], v["fa_s"]) if rtl else (v["en_t"], v["en_s"])
    date = fa if rtl else en
    badge = "مرور روز" if rtl else "DAILY REVIEW"
    tag = "یادگیری، ارتباط، تکامل" if rtl else "Learn · Connect · Evolve"
    fam = "Yekan" if rtl else "Brico"
    doc = f"""<!doctype html><html lang="{'fa' if rtl else 'en'}" dir="{'rtl' if rtl else 'ltr'}"><head><meta charset="utf-8"><style>
@font-face{{font-family:Yekan;src:url({f}/IRANYekanXFaNum-Medium.woff2);font-weight:500}}
@font-face{{font-family:Yekan;src:url({f}/IRANYekanXFaNum-Bold.woff2);font-weight:700}}
@font-face{{font-family:Yekan;src:url({f}/IRANYekanXFaNum-Black.woff2);font-weight:900}}
@font-face{{font-family:Play;src:url({f}/PlayfairDisplay.ttf);font-weight:400 900}}
@font-face{{font-family:PlayI;src:url({f}/PlayfairDisplay-Italic.ttf);font-weight:400 900;font-style:italic}}
@font-face{{font-family:Brico;src:url({f}/BricolageGrotesque.ttf);font-weight:200 800}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1066px;height:1334px;background:#101212;font-family:{fam},sans-serif;overflow:hidden;position:relative}}
.top{{height:101px;display:flex;align-items:center;justify-content:space-between;padding:0 40px;color:#f3efe6;position:relative}}
.top .u{{font-family:Play,serif;font-style:italic;font-size:29px;direction:ltr;color:#e8e4da}}
.top .b{{font-weight:700;font-size:27px}}
.top img{{position:absolute;left:50%;top:50%;height:58px;transform:translate(-50%,-50%)}}
.gold{{height:4px;background:#e5b54e}}
.art{{display:block;width:1066px;background-size:cover}}
.mid{{height:277px;background:#f8f5ee;padding:46px 52px 0;border-top:1px solid #bfb9aa;border-bottom:1px solid #bfb9aa}}
.dt{{display:flex;align-items:center;gap:0;color:#525950;font-weight:700;font-size:25px;direction:{'rtl' if rtl else 'ltr'}}}
.dt i{{display:block;height:2px;background:#e9b23e;width:72px;margin:0 22px}}
.dt u{{display:block;flex:1;height:1px;background:#b8b6ab;text-decoration:none}}
h1{{font-weight:{900 if rtl else 800};font-size:{88 if rtl else 80}px;line-height:1.25;color:#101313;margin-top:{6 if rtl else 14}px;{'font-family:Play,serif;' if not rtl else ''}}}
.sb{{font-weight:500;font-size:{30 if rtl else 27}px;color:#6a6e65;margin-top:{0 if rtl else 6}px}}
.ft{{height:85px;background:#f8f5ee;display:flex;align-items:center;justify-content:space-between;padding:0 36px;border-top:1px solid #bfb9aa;border-bottom:1px solid #bfb9aa;direction:{'rtl' if rtl else 'ltr'}}}
.ft img{{width:56px;height:56px}}
.ft span{{font-weight:{800 if rtl else 700};font-size:26px;color:#101313}}
</style></head><body>
<header class="top"><span class="b">{badge}</span><img src="data:image/png;base64,{logo}"><span class="u">ditoman.com</span></header>
<div class="gold"></div>
<img class="art" style="height:407px" src="data:image/jpeg;base64,{top}">
<section class="mid"><div class="dt"><span>{date}</span><i></i><u></u></div><h1>{title}</h1><p class="sb">{sub}</p></section>
<img class="art" style="height:460px" src="data:image/jpeg;base64,{bot}">
<footer class="ft"><span>{tag}</span><img src="data:image/png;base64,{dmark}"></footer>
</body></html>"""
    tmp = out_png.with_suffix(".html"); tmp.write_text(doc, encoding="utf-8")
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1066, "height": 1334}, device_scale_factor=2)
        pg.goto(tmp.as_uri()); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(300)
        pg.screenshot(path=str(out_png), full_page=False); b.close()
    tmp.unlink()
    from PIL import Image
    im = Image.open(out_png).convert("RGB")
    im.save(out_png.with_suffix(".webp"), "WEBP", quality=88, method=6); media_slim.fit(out_png.with_suffix(".webp"), im)


def main(path):
    data = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    d = data["date"]
    kind = data.get("kind", "world" if "/world/" in str(pathlib.Path(path).resolve()) else "iran")
    od = KINDS[kind]["dir"]
    (ROOT / od).mkdir(exist_ok=True)
    out = ROOT / od / f"{d}-post.png"
    render(d, out, kind=kind)
    render(d, ROOT / od / f"{d}-post-en.png", en_only=True, kind=kind)
    fa, en, jal, wd = dates(d)
    idx_p = ROOT / od / "index.json"
    idx = json.loads(idx_p.read_text(encoding="utf-8")) if idx_p.exists() else []
    idx = [x for x in idx if x["date"] != d]
    idx.append({"date": d, "jalali": jal, "weekday_fa": wd, "post": f"{od}/{d}-post.webp", "post_en": f"{od}/{d}-post-en.webp",
                "lead_fa": data.get("lead_fa", ""), "lead_en": data.get("lead_en", ""),
                "front_fa": data.get("front_fa", ""), "front_en": data.get("front_en", ""), "sections": data["sections"]})
    idx.sort(key=lambda x: x["date"], reverse=True)
    light_pictures.daily(idx)   # the 720 px copies that phones get
    idx_p.write_text(json.dumps(idx, ensure_ascii=False, indent=1), encoding="utf-8")
    print("wrote", out, f"and {od}/index.json", f"({len(idx)} days)")


if __name__ == "__main__":
    main(sys.argv[1])
