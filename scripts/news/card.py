#!/usr/bin/env python3
"""Render a Ditoman news card: our own symbol, our own type, no borrowed photo.

A news item from another outlet gives us the facts, which carry no copyright,
but its photo does, and crediting a photo is not the same as licensing it. So
every card here is drawn from scratch: a geometric symbol chosen by subject, the
headline in our type, the desk colour, and the source named in full underneath.
Nothing on the card comes from the outlet except the facts.

    python3 scripts/news/card.py --title "..." --source "عصر ایران" \
        --desk markets --icon currency --out social/news/x.png
"""
import argparse, base64, os, pathlib, subprocess, sys

FD = pathlib.Path("fonts/iranyekanx")
LOGO = pathlib.Path("tmn-logo-512.png")

# The six desks of the house style, with their colours.
DESKS = {
    "urgent":  ("فوری",            "FLASH",      "#E5383B"),
    "check":   ("راستی‌آزمایی",    "FACT CHECK", "#F5A100"),
    "markets": ("بازار و اقتصاد",  "MARKETS",    "#2F6BFF"),
    "hope":    ("فرصت و امید",     "OPPORTUNITY","#1FA463"),
    "tech":    ("فناوری",          "TECHNOLOGY", "#7B4DFF"),
    "learn":   ("آموزش",           "LEARN",      "#0B8F88"),
}

# Geometry only, so the symbol scales cleanly and owes nothing to anyone.
# Each entry draws inside a 100x100 box.
ICONS = {
    "currency": '<circle cx="50" cy="50" r="34" fill="none" stroke="C" stroke-width="7"/>'
                '<path d="M50 24v52M38 38h18a9 9 0 0 1 0 18H44a9 9 0 0 0 0 18h18" fill="none" stroke="C" stroke-width="7" stroke-linecap="round"/>',
    "gold":     '<path d="M24 66l12-30h28l12 30z" fill="none" stroke="C" stroke-width="7" stroke-linejoin="round"/>'
                '<path d="M36 36l14 30 14-30M24 66h52" fill="none" stroke="C" stroke-width="7" stroke-linejoin="round"/>',
    "oil":      '<path d="M50 18c14 18 22 29 22 40a22 22 0 0 1-44 0c0-11 8-22 22-40z" fill="none" stroke="C" stroke-width="7" stroke-linejoin="round"/>',
    "car":      '<path d="M22 60l6-18a8 8 0 0 1 8-6h28a8 8 0 0 1 8 6l6 18" fill="none" stroke="C" stroke-width="7" stroke-linejoin="round"/>'
                '<rect x="18" y="58" width="64" height="18" rx="6" fill="none" stroke="C" stroke-width="7"/>'
                '<circle cx="32" cy="80" r="5" fill="C"/><circle cx="68" cy="80" r="5" fill="C"/>',
    "house":    '<path d="M22 50L50 26l28 24" fill="none" stroke="C" stroke-width="7" stroke-linejoin="round"/>'
                '<path d="M30 48v28h40V48" fill="none" stroke="C" stroke-width="7" stroke-linejoin="round"/>',
    "chip":     '<rect x="30" y="30" width="40" height="40" rx="6" fill="none" stroke="C" stroke-width="7"/>'
                '<rect x="43" y="43" width="14" height="14" fill="C"/>'
                '<path d="M38 30V18M50 30V18M62 30V18M38 82V70M50 82V70M62 82V70M30 38H18M30 50H18M30 62H18M82 38H70M82 50H70M82 62H70" stroke="C" stroke-width="6" stroke-linecap="round"/>',
    "energy":   '<path d="M56 16L28 56h18l-4 30 30-42H54z" fill="none" stroke="C" stroke-width="7" stroke-linejoin="round"/>',
    "water":    '<path d="M50 18c13 17 21 27 21 38a21 21 0 0 1-42 0c0-11 8-21 21-38z" fill="none" stroke="C" stroke-width="7" stroke-linejoin="round"/>'
                '<path d="M40 56a10 10 0 0 0 10 10" fill="none" stroke="C" stroke-width="6" stroke-linecap="round"/>',
    "ship":     '<path d="M20 62h60l-8 18H28z" fill="none" stroke="C" stroke-width="7" stroke-linejoin="round"/>'
                '<path d="M34 62V40h32v22M50 40V24" fill="none" stroke="C" stroke-width="7" stroke-linejoin="round"/>',
    "chart_up": '<path d="M20 74h60" stroke="C" stroke-width="7" stroke-linecap="round"/>'
                '<path d="M26 62l16-18 12 12 20-26" fill="none" stroke="C" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/>'
                '<path d="M62 30h16v16" fill="none" stroke="C" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/>',
    "chart_dn": '<path d="M20 74h60" stroke="C" stroke-width="7" stroke-linecap="round"/>'
                '<path d="M26 32l16 18 12-12 20 26" fill="none" stroke="C" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/>'
                '<path d="M62 64h16V48" fill="none" stroke="C" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/>',
    "bank":     '<path d="M18 42L50 22l32 20" fill="none" stroke="C" stroke-width="7" stroke-linejoin="round"/>'
                '<path d="M28 46v26M44 46v26M56 46v26M72 46v26M20 78h60" stroke="C" stroke-width="7" stroke-linecap="round"/>',
    "factory":  '<path d="M20 78V48l20 12V48l20 12V30h20v48z" fill="none" stroke="C" stroke-width="7" stroke-linejoin="round"/>',
    "phone":    '<rect x="34" y="18" width="32" height="64" rx="7" fill="none" stroke="C" stroke-width="7"/>'
                '<path d="M44 70h12" stroke="C" stroke-width="6" stroke-linecap="round"/>',
    "cart":     '<path d="M20 26h10l10 34h32l8-24H34" fill="none" stroke="C" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/>'
                '<circle cx="44" cy="76" r="5" fill="C"/><circle cx="68" cy="76" r="5" fill="C"/>',
    "plane":    '<path d="M18 56l64-22-14 24 8 20-14-10-10 14-6-18z" fill="none" stroke="C" stroke-width="7" stroke-linejoin="round"/>',
    "wheat":    '<path d="M50 84V36" stroke="C" stroke-width="7" stroke-linecap="round"/>'
                '<path d="M50 36c-12 0-18 8-18 16 12 0 18-8 18-16zM50 36c12 0 18 8 18 16-12 0-18-8-18-16zM50 20c-10 2-14 9-13 16 10-2 14-9 13-16zM50 20c10 2 14 9 13 16-10-2-14-9-13-16z" fill="none" stroke="C" stroke-width="6" stroke-linejoin="round"/>',
    "people":   '<circle cx="38" cy="36" r="12" fill="none" stroke="C" stroke-width="7"/>'
                '<circle cx="68" cy="42" r="9" fill="none" stroke="C" stroke-width="6"/>'
                '<path d="M18 78c0-13 9-22 20-22s20 9 20 22" fill="none" stroke="C" stroke-width="7" stroke-linecap="round"/>'
                '<path d="M62 78c0-10 5-16 12-16s10 6 10 16" fill="none" stroke="C" stroke-width="6" stroke-linecap="round"/>',
    "road":     '<path d="M30 84L42 22h16l12 62" fill="none" stroke="C" stroke-width="7" stroke-linejoin="round"/>'
                '<path d="M50 30v10M50 50v10M50 70v10" stroke="C" stroke-width="7" stroke-linecap="round"/>',
    "pylon":    '<path d="M34 84L44 20h12l10 64" fill="none" stroke="C" stroke-width="7" stroke-linejoin="round"/>'
                '<path d="M39 52h22M37 66h26M41 38h18" stroke="C" stroke-width="6" stroke-linecap="round"/>'
                '<path d="M18 30h64" stroke="C" stroke-width="6" stroke-linecap="round"/>',
    "battery":  '<rect x="20" y="34" width="56" height="32" rx="7" fill="none" stroke="C" stroke-width="7"/>'
                '<path d="M80 44v12" stroke="C" stroke-width="7" stroke-linecap="round"/>'
                '<rect x="30" y="44" width="22" height="12" rx="3" fill="C"/>',
    "cloud":    '<path d="M34 70a16 16 0 0 1 2-32 20 20 0 0 1 38 6 14 14 0 0 1-4 26z" fill="none" stroke="C" stroke-width="7" stroke-linejoin="round"/>',
    "rocket":   '<path d="M50 16c12 10 18 24 18 38l-8 12H40l-8-12c0-14 6-28 18-38z" fill="none" stroke="C" stroke-width="7" stroke-linejoin="round"/>'
                '<circle cx="50" cy="42" r="7" fill="none" stroke="C" stroke-width="6"/>'
                '<path d="M40 70l-6 14 12-6M60 70l6 14-12-6" fill="none" stroke="C" stroke-width="6" stroke-linejoin="round"/>',
    "crane":    '<path d="M24 84V28h44M24 28l22 18" fill="none" stroke="C" stroke-width="7" stroke-linejoin="round"/>'
                '<path d="M62 28v18M56 46h12l-6 12z" fill="none" stroke="C" stroke-width="6" stroke-linejoin="round"/>'
                '<path d="M14 84h30" stroke="C" stroke-width="7" stroke-linecap="round"/>',
    "scales":   '<path d="M50 20v60M30 80h40" stroke="C" stroke-width="7" stroke-linecap="round"/>'
                '<path d="M22 32h56" stroke="C" stroke-width="7" stroke-linecap="round"/>'
                '<path d="M22 32l-8 20h16zM78 32l-8 20h16z" fill="none" stroke="C" stroke-width="6" stroke-linejoin="round"/>',
    "box":      '<path d="M50 22l28 14v28L50 78 22 64V36z" fill="none" stroke="C" stroke-width="7" stroke-linejoin="round"/>'
                '<path d="M22 36l28 14 28-14M50 50v28" fill="none" stroke="C" stroke-width="6" stroke-linejoin="round"/>',
    "globe":    '<circle cx="50" cy="50" r="32" fill="none" stroke="C" stroke-width="7"/>'
                '<path d="M18 50h64M50 18c10 11 10 53 0 64M50 18c-10 11-10 53 0 64" fill="none" stroke="C" stroke-width="6"/>',
    "clock":    '<circle cx="50" cy="50" r="32" fill="none" stroke="C" stroke-width="7"/>'
                '<path d="M50 30v22l15 10" fill="none" stroke="C" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>',
    "news":     '<rect x="20" y="26" width="52" height="50" rx="5" fill="none" stroke="C" stroke-width="7"/>'
                '<path d="M72 40h8v28a8 8 0 0 1-8 8" fill="none" stroke="C" stroke-width="7" stroke-linejoin="round"/>'
                '<path d="M30 40h32M30 52h32M30 64h20" stroke="C" stroke-width="6" stroke-linecap="round"/>',
}

# Which symbol a headline earns, checked in order, so a subject beats a
# direction: a headline about shipping that happens to say «افزایش» should
# get the ship, not the rising chart. The movement and the catch-all
# symbols therefore sit at the bottom.
MATCH = [
    # subjects, most specific first
    ("water",     ["آب ", "آبی", "سد ", "خشکسالی", "بارش", "کم‌آبی", "فاضلاب", "آبرسانی"]),
    ("car",       ["خودرو", "ماشین", "پژو", "سایپا", "موتورسیکلت", "تیبا", "شاهین", "تویوتا"]),
    ("house",     ["مسکن", "خانه", "اجاره", "ملک", "ساختمان", "رهن", "آپارتمان"]),
    ("oil",       ["نفت", "پالایش", "بنزین", "گازوئیل", "اوپک", "پتروشیمی", "نفتکش"]),
    ("pylon",     ["شبکه برق", "خط انتقال", "پست برق", "دکل"]),
    ("energy",    ["برق", "انرژی", "نیروگاه", "خورشید", "بادی", "گاز", "سوخت", "قطعی"]),
    ("battery",   ["باتری", "ذخیره‌ساز", "لیتیوم", "شارژ"]),
    ("chip",      ["هوش مصنوعی", "تراشه", "پردازنده", "دیتاسنتر", "ابری", "الگوریتم", "رباتیک"]),
    ("cloud",     ["رایانش ابری", "سرور", "میزبانی ابری", "ابررایانه"]),
    ("phone",     ["موبایل", "گوشی", "اینترنت", "اپلیکیشن", "اپراتور", "پهنای باند", "فیلترینگ", "سامانه"]),
    ("rocket",    ["ماهواره", "فضا", "پرتاب ماهواره", "فضایی"]),
    ("gold",      ["طلا", "سکه", "مسکوک", "اونس"]),
    ("currency",  ["دلار", "ارز", "یورو", "تتر", "درهم", "نرخ ارز", "صرافی", "رمزارز", "بیت‌کوین"]),
    ("bank",      ["بانک", "وام", "تسهیلات", "سپرده", "بهره", "مالیات", "بودجه", "اوراق"]),
    ("ship",      ["صادرات", "واردات", "ترانزیت", "بندر", "گمرک", "کشتیرانی",
                   "کشتی باری", "کشتی تجاری", "تجارت", "ترخیص"]),
    ("box",       ["بسته‌بندی", "مرسوله", "انبار", "لجستیک"]),
    ("factory",   ["صنعت", "کارخانه", "تولید", "فولاد", "سیمان", "معدن", "خط تولید"]),
    ("crane",     ["عمران", "پیمانکار", "زیرساخت", "احداث", "پروژه"]),
    ("road",      ["جاده", "آزادراه", "بزرگراه", "اتوبان", "راه‌سازی", "تونل"]),
    ("plane",     ["هواپیما", "پرواز", "فرودگاه", "ایرلاین", "بلیت"]),
    ("wheat",     ["کشاورزی", "گندم", "برنج", "دام", "محصول", "باغ", "میوه", "تره‌بار"]),
    ("people",    ["اشتغال", "کارگر", "حقوق", "بیمه", "بازنشست", "استخدام", "جمعیت"]),
    ("scales",    ["قانون", "مقررات", "آیین‌نامه", "مصوبه", "لایحه", "دستورالعمل"]),
    ("globe",     ["بین‌المللی", "سازمان ملل", "اوپک پلاس", "بانک جهانی", "صندوق بین‌المللی"]),
    ("clock",     ["مهلت", "موعد", "تمدید", "زمان‌بندی"]),
    # direction and the general market, only once no subject matched
    ("chart_dn",  ["سقوط", "ریزش", "کاهش", "افت", "منفی", "زیان", "رکود"]),
    ("chart_up",  ["رشد", "افزایش", "رکورد", "صعود", "سود", "جهش", "بورس", "شاخص", "سهام"]),
    ("cart",      ["قیمت", "بازار", "خرید", "فروش", "کالا", "مصرف", "گرانی", "تورم"]),
]


BOUND = "\u200c\u200f \t\n\r.,:;!?()[]{}«»\"'/\\|-–—=+<>*&^%$#@~`"


def _has(blob, word):
    """True when word appears as its own word, not inside a longer one.

    Persian has no case and few delimiters, so a bare substring test puts
    «بسته» inside «وابسته» and «ابر» inside «برابر». But Persian does attach
    suffixes, and «بانکی» should still count as «بانک». So the word has to
    begin at a boundary while anything may follow it.
    """
    start = 0
    while True:
        i = blob.find(word, start)
        if i < 0:
            return False
        if i == 0 or blob[i - 1] in BOUND:
            return True
        start = i + 1


def pick_icon(title, summary=""):
    blob = title + " " + summary
    for key, words in MATCH:
        if any(_has(blob, w) for w in words):
            return key
    return "news"


def b64(p):
    return base64.b64encode(pathlib.Path(p).read_bytes()).decode()


def build_html(title, source, desk, icon, kicker=None, meaning=None):
    fa, en, colour = DESKS[desk]
    glyph = ICONS[icon].replace("C", colour)
    fonts = "".join(
        '@font-face{font-family:IY;src:url(data:font/woff2;base64,%s) format("woff2");font-weight:%s}'
        % (b64(FD / f), w)
        for f, w in (("IRANYekanXFaNum-Black.woff2", 900),
                     ("IRANYekanXFaNum-Bold.woff2", 700),
                     ("IRANYekanXFaNum-Medium.woff2", 500)))
    size = 74 if len(title) < 52 else (64 if len(title) < 78 else 56)
    mean_html = (f'<div class="mean"><b>یعنی</b><span>{meaning}</span></div>'
                 if meaning else '')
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
.sym{{position:absolute;top:232px;right:78px;width:206px;height:206px;border-radius:32px;
 background:#fff;box-shadow:0 10px 36px rgba(20,30,40,.07);display:flex;align-items:center;justify-content:center}}
.kick{{position:absolute;top:258px;right:320px;font-family:IY,sans-serif;font-weight:700;
 font-size:31px;color:{colour}}}
.t{{position:absolute;top:312px;right:320px;left:88px;font-family:IY,sans-serif;font-weight:900;
 font-size:{size}px;line-height:1.26;color:#17242C}}
.mean{{position:absolute;right:78px;left:78px;top:618px;padding:34px 38px 34px 34px;
 border-right:9px solid {colour};background:#FFFDF8;border-radius:18px;
 box-shadow:0 8px 30px rgba(20,30,40,.05)}}
.mean b{{display:block;font-family:IY,sans-serif;font-weight:900;font-size:29px;color:{colour};margin-bottom:14px}}
.mean span{{display:block;font-family:IY,sans-serif;font-weight:500;font-size:37px;line-height:1.52;color:#28363F}}
.rule{{position:absolute;right:78px;left:78px;bottom:258px;height:3px;background:#DCD3C3}}
.src{{position:absolute;right:78px;bottom:170px;font-family:IY,sans-serif;font-weight:700;
 font-size:34px;color:#4C5A63}}
.srcnote{{position:absolute;right:78px;bottom:122px;font-family:IY,sans-serif;font-weight:500;
 font-size:25px;color:#8A8577}}
.foot{{position:absolute;left:78px;bottom:124px;font-family:Poppins,sans-serif;font-weight:600;
 font-size:22px;color:#9A9080;letter-spacing:3px;direction:ltr}}
</style></head><body><div class="w">
<div class="grid"></div><div class="bar"></div>
<div class="logo"><img src="data:image/png;base64,{b64(LOGO)}"></div>
<div class="pill">{fa}</div><div class="site">ditoman.com</div>
<div class="sym"><svg viewBox="0 0 100 100" width="138" height="138">{glyph}</svg></div>
<div class="kick">{kicker or 'خبر'}</div>
<div class="t">{title}</div>
{mean_html}
<div class="rule"></div>
<div class="src">به نقل از {source}</div>
<div class="srcnote">تصویر، نماد طراحی‌شده‌ی دیتومان است</div>
<div class="foot">LEARN · CONNECT · EVOLVE</div>
</div></body></html>"""


def render(html, out):
    out = pathlib.Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    h = out.with_suffix(".html")
    h.write_text(html, encoding="utf-8")
    js = out.with_suffix(".js")
    js.write_text(
        "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();"
        "const p=await b.newPage({viewport:{width:1254,height:1254},deviceScaleFactor:1});"
        "await p.goto('file://%s');await p.waitForTimeout(600);"
        "await p.screenshot({path:'%s'});await b.close();})();"
        % (h.resolve(), out.resolve()))
    subprocess.run(["node", str(js)], check=True)
    h.unlink(missing_ok=True)
    js.unlink(missing_ok=True)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--title", required=True)
    ap.add_argument("--source", required=True)
    ap.add_argument("--desk", default="markets", choices=sorted(DESKS))
    ap.add_argument("--icon", default=None, choices=sorted(ICONS))
    ap.add_argument("--kicker", default=None)
    ap.add_argument("--meaning", default=None,
                    help="the one Ditoman line that says why it matters")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    icon = a.icon or pick_icon(a.title)
    print("icon:", icon)
    print("wrote:", render(build_html(a.title, a.source, a.desk, icon, a.kicker, a.meaning), a.out))


if __name__ == "__main__":
    main()
