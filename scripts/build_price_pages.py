#!/usr/bin/env python3
"""One page per price: dollar, euro, gold, coins, tether, bitcoin and the rest (11 Dec 2026).

    python3 scripts/build_price_pages.py

People search for one price at a time ("قیمت دلار", "قیمت سکه امامی", "قیمت طلای ۱۸ عیار"), so each asset
gets its own page with the latest daily price, its change over a day, a week, a month and a year, a one-year
chart, the last 30 trading days and one row per Iranian year since the series starts. Everything is read from
market/series/<key>.json (daily closes, TGJU and Yahoo Finance, written by scripts/history.py) and drawn as plain
HTML and SVG: search engines read the numbers without running any script.

First run: writes <slug>.html as a full page (header and footer of contact.html; build_chrome.py, build_en_pages.py
and build_seo.py then give it the site header, its English twin and its metadata).
Every later run (the daily market report, twice a day) only rewrites the part between the price markers in
<slug>.html and <slug>.en.html, so the page keeps its metadata between two Search upkeep runs.
It also keeps the list of price pages on prices.html (between the price-pages markers) and the hand-written
English titles in scripts/meta.json. Running it twice on the same data changes nothing.
"""
import datetime
import html
import json
import pathlib
import re

import fa_only  # noqa: E402  (the English half of a Persian page, kept packed in it)

ROOT = pathlib.Path(__file__).resolve().parent.parent
SERIES = ROOT / "market" / "series"
START, END = "<!-- price:start (written by scripts/build_price_pages.py) -->", "<!-- price:end -->"
LSTART, LEND = "<!-- price-pages:start (written by scripts/build_price_pages.py) -->", "<!-- price-pages:end -->"
TEMPLATE = ROOT / "contact.html"

FA_DIG = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")
J_MONTHS = ["فروردین", "اردیبهشت", "خرداد", "تیر", "مرداد", "شهریور", "مهر", "آبان", "آذر", "دی", "بهمن", "اسفند"]
EN_MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

# slug, series key, unit ("toman" or "usd"), decimals, Persian name, English name, group, a short note (fa, en)
ASSETS = [
    ("usd-price", "usd_free", "toman", 0, "دلار آزاد", "US dollar (open market)", "fx",
     "دلار آزاد نرخ خرید و فروش اسکناس دلار آمریکا در بازار غیررسمی تهران است؛ همان نرخی که بیشتر مردم و صرافی‌ها با آن معامله می‌کنند و معمولاً از نرخ‌های رسمی و نرخ سامانه‌های ارزی بالاتر است. تغییر آن روی قیمت کالاهای وارداتی، طلا، سکه، خودرو و انتظار تورمی اثر مستقیم دارد.",
     "The open-market dollar is the rate at which US dollar banknotes change hands in Tehran's unofficial market, the rate most people and exchange shops use. It is usually above the official and system rates, and its moves feed straight into the prices of imports, gold, coins, cars and inflation expectations."),
    ("eur-price", "eur", "toman", 0, "یورو", "Euro", "fx",
     "قیمت یورو در بازار آزاد تهران از دو چیز اثر می‌گیرد: نرخ دلار آزاد در ایران و نرخ برابری یورو به دلار در بازار جهانی.",
     "The euro in Tehran's open market follows two things: the open-market dollar in Iran and the euro-dollar rate on world markets."),
    ("gbp-price", "gbp", "toman", 0, "پوند انگلیس", "British pound", "fx",
     "قیمت پوند انگلیس در بازار آزاد تهران؛ حاصل نرخ دلار آزاد و نرخ برابری پوند به دلار در بازار جهانی.",
     "The British pound in Tehran's open market: the open-market dollar combined with the pound-dollar rate on world markets."),
    ("aed-price", "aed", "toman", 0, "درهم امارات", "UAE dirham", "fx",
     "درهم امارات ارز مهم تجارت ایران با امارات و دبی است. درهم به دلار آمریکا میخ‌کوب است (۳٫۶۷۲۵ درهم برای هر دلار)، پس قیمت آن در تهران تقریباً هم‌پای دلار آزاد حرکت می‌کند.",
     "The UAE dirham is the currency of much of Iran's trade through Dubai. It is pegged to the US dollar (3.6725 dirhams per dollar), so in Tehran it moves almost in step with the open-market dollar."),
    ("try-price", "try", "toman", 0, "لیر ترکیه", "Turkish lira", "fx",
     "لیر ترکیه برای سفر، تحصیل و تجارت با ترکیه اهمیت دارد. قیمت آن در تهران از نرخ دلار آزاد و ارزش لیر در برابر دلار در بازار جهانی اثر می‌گیرد.",
     "The Turkish lira matters for travel, study and trade with Turkey. Its price in Tehran follows the open-market dollar and the lira's own value against the dollar."),
    ("cny-price", "cny", "toman", 0, "یوان چین", "Chinese yuan", "fx",
     "یوان چین ارز بزرگ‌ترین شریک تجاری ایران است. این صفحه نرخ یوان در بازار آزاد تهران را نشان می‌دهد.",
     "The Chinese yuan is the currency of Iran's largest trading partner. This page shows the yuan's open-market rate in Tehran."),
    ("nima-dollar-price", "usd_nima", "toman", 0, "دلار نیما", "NIMA dollar", "fx",
     "نرخ نیما نرخ فروش دلار در سامانه‌ی معاملات ارزی صادرکنندگان و واردکنندگان است و برای بخشی از واردات به کار می‌رود. فاصله‌ی آن با دلار آزاد یکی از نشانه‌های فشار در بازار ارز است.",
     "The NIMA rate is the dollar's sell rate in the exchange system used by exporters and importers, and it prices part of Iran's imports. Its gap with the open-market dollar is one sign of pressure in the currency market."),
    ("usdt-price", "usdt", "toman", 0, "تتر", "Tether (USDT)", "crypto",
     "تتر (USDT) رمزارز پایدار وابسته به دلار است و در صرافی‌های رمزارز ایرانی خرید و فروش می‌شود. چون بازار آن شبانه‌روزی است، قیمتش گاهی زودتر از دلار آزاد جهت بازار ارز را نشان می‌دهد.",
     "Tether (USDT) is a dollar-pegged stablecoin traded on Iranian crypto exchanges. Its market never closes, so its price sometimes shows where the currency market is heading before the open-market dollar does."),
    ("bitcoin-price", "btc", "usd", 0, "بیت‌کوین", "Bitcoin", "crypto",
     "بیت‌کوین بزرگ‌ترین رمزارز جهان است. قیمت آن به دلار در بازار جهانی تعیین می‌شود؛ معادل تومانی در این صفحه از ضرب قیمت دلاری در نرخ تتر همان روز به دست آمده است.",
     "Bitcoin is the world's largest cryptocurrency, priced in dollars on world markets. The toman figure on this page is the dollar price times the same day's tether rate."),
    ("gold-18k-price", "gold18_gram", "toman", 0, "طلای ۱۸ عیار", "18k gold (per gram)", "gold",
     "قیمت هر گرم طلای ۱۸ عیار در بازار تهران، بدون اجرت ساخت، مالیات و سود فروشنده. این قیمت از دو چیز ساخته می‌شود: قیمت جهانی انس طلا و نرخ دلار آزاد.",
     "The price of one gram of 18-karat gold in Tehran, before making charges, tax and the seller's margin. It is built from two things: the world gold price per ounce and the open-market dollar."),
    ("emami-coin-price", "coin_emami", "toman", 0, "سکه امامی", "Emami gold coin", "gold",
     "سکه امامی (طرح جدید) پرمعامله‌ترین سکه‌ی طلای ایران است: ۸٫۱۳۳ گرم طلای ۲۲ عیار. قیمت آن علاوه بر ارزش طلای خودش «حباب» دارد، یعنی بخشی که از تقاضا و انتظار بازار می‌آید.",
     "The Emami coin (new design) is Iran's most traded gold coin: 8.133 grams of 22-karat gold. Its price includes a premium over the gold it contains, which comes from demand and market expectations."),
    ("half-coin-price", "coin_half", "toman", 0, "نیم سکه", "Half gold coin", "gold",
     "نیم سکه‌ی بهار آزادی نصف وزن سکه‌ی تمام دارد (۴٫۰۶۶ گرم طلای ۲۲ عیار). حباب سکه‌های کوچک معمولاً نسبت به وزنشان از سکه‌ی تمام بیشتر است.",
     "The half Bahar Azadi coin weighs half a full coin (4.066 grams of 22-karat gold). Smaller coins usually carry a larger premium for their weight than the full coin."),
    ("quarter-coin-price", "coin_quarter", "toman", 0, "ربع سکه", "Quarter gold coin", "gold",
     "ربع سکه‌ی بهار آزادی یک‌چهارم سکه‌ی تمام است (۲٫۰۳۳ گرم طلای ۲۲ عیار) و برای هدیه و پس‌انداز کوچک محبوب است.",
     "The quarter Bahar Azadi coin is a quarter of a full coin (2.033 grams of 22-karat gold), popular as a gift and for small savings."),
    ("gold-ounce-price", "gold_oz", "usd", 2, "انس طلا", "Gold (per ounce)", "world",
     "انس طلا قیمت جهانی هر اونس تروی (۳۱٫۱ گرم) طلا به دلار است و پایه‌ی قیمت طلا و سکه در ایران.",
     "The world gold price per troy ounce (31.1 grams) in US dollars, the base of gold and coin prices in Iran."),
    ("silver-price", "silver_oz", "usd", 2, "انس نقره", "Silver (per ounce)", "world",
     "قیمت جهانی هر اونس تروی نقره به دلار؛ فلزی که هم سرمایه‌ای است و هم در صنعت، به‌ویژه پنل خورشیدی و الکترونیک، مصرف می‌شود.",
     "The world price of one troy ounce of silver in US dollars, a metal held as savings and used in industry, above all in solar panels and electronics."),
    ("brent-oil-price", "brent", "usd", 2, "نفت برنت", "Brent crude oil", "world",
     "نفت برنت معیار جهانی قیمت نفت خام است. درآمد نفتی ایران، بودجه‌ی دولت و بازار ارز همه به آن حساس‌اند.",
     "Brent is the world benchmark for crude oil. Iran's oil income, the state budget and the currency market are all sensitive to it."),
]
GROUPS = {"fx": ("ارز", "Currencies"), "gold": ("طلا و سکه", "Gold and coins"), "crypto": ("رمزارز", "Crypto"),
          "world": ("بازار جهانی", "World markets")}
SOURCE = {"toman": ("TGJU (tgju.org)، قیمت پایانی روز", "TGJU (tgju.org), daily close"),
          "usd": ("Yahoo Finance، قیمت پایانی روز", "Yahoo Finance, daily close")}


# ---------- dates and numbers ----------
def g2j(gy, gm, gd):
    """Gregorian -> Jalali (the usual arithmetic algorithm)."""
    g_d_m = [0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334]
    gy2 = gy + 1 if gm > 2 else gy
    days = 355666 + 365 * gy + (gy2 + 3) // 4 - (gy2 + 99) // 100 + (gy2 + 399) // 400 + gd + g_d_m[gm - 1]
    jy = -1595 + 33 * (days // 12053)
    days %= 12053
    jy += 4 * (days // 1461)
    days %= 1461
    if days > 365:
        jy += (days - 1) // 365
        days = (days - 1) % 365
    if days < 186:
        jm, jd = 1 + days // 31, 1 + days % 31
    else:
        jm, jd = 7 + (days - 186) // 30, 1 + (days - 186) % 30
    return jy, jm, jd


def jal(d):
    return g2j(d.year, d.month, d.day)


def fa(s):
    return str(s).translate(FA_DIG)


def num(v, dec=0, lang="fa"):
    s = f"{v:,.{dec}f}"
    return fa(s.replace(",", "٬").replace(".", "٫")) if lang == "fa" else s


def pct(v, lang="fa"):
    if v is None:
        return "—"
    s = f"{v:+.1f}%" if abs(v) < 1000 else f"{v:+,.0f}%"
    if lang == "fa":
        s = fa(s.replace(",", "٬").replace(".", "٫").replace("%", "٪"))
        return '<span dir="ltr">' + s + "</span>"
    return s


def jdate(d, lang="fa"):
    y, m, dd = jal(d)
    return f"{fa(dd)} {J_MONTHS[m - 1]} {fa(y)}" if lang == "fa" else f"{d.day} {EN_MONTHS[d.month - 1]} {d.year}"


def t(f, e):
    return f'<span class="i-fa" lang="fa">{f}</span><span class="i-en" lang="en">{e}</span>'


def esc(s):
    return html.escape(s, quote=True)


# ---------- data ----------
def load(key):
    f = SERIES / f"{key}.json"
    if not f.exists():
        return []
    rows = []
    for d, v in json.loads(f.read_text(encoding="utf-8")).get("data", []):
        try:
            if v and float(v) > 0:
                rows.append((datetime.date.fromisoformat(d), float(v)))
        except (TypeError, ValueError):
            continue
    rows.sort()
    return rows


def at_or_before(rows, day):
    lo = None
    for d, v in rows:
        if d <= day:
            lo = (d, v)
        else:
            break
    return lo


def change(rows, days):
    last_d, last_v = rows[-1]
    old = at_or_before(rows, last_d - datetime.timedelta(days=days))
    return (last_v / old[1] - 1) * 100 if old else None


def by_jyear(rows):
    years = {}
    for d, v in rows:
        years.setdefault(jal(d)[0], []).append((d, v))
    return years


# ---------- drawing ----------
def chart(rows, dec, unit):
    pts = rows
    lo, hi = min(v for _, v in pts), max(v for _, v in pts)
    span = (hi - lo) or 1
    W, H, P = 640, 220, 8
    first, last = pts[0][0], pts[-1][0]
    days = max((last - first).days, 1)
    xy = [(P + (d - first).days / days * (W - 2 * P), P + (1 - (v - lo) / span) * (H - 2 * P)) for d, v in pts]
    path = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in xy)
    area = path + f" L{xy[-1][0]:.1f},{H} L{xy[0][0]:.1f},{H} Z"
    up = pts[-1][1] >= pts[0][1]
    col = "#1FA463" if up else "#D64545"
    label = lambda v: num(v, dec, "en")
    return (f'<figure class="pp-chart"><svg viewBox="0 0 {W} {H}" role="img" preserveAspectRatio="none" '
            f'aria-label="{label(lo)} – {label(hi)}"><path d="{area}" fill="{col}" fill-opacity="0.10"/>'
            f'<path d="{path}" fill="none" stroke="{col}" stroke-width="2" vector-effect="non-scaling-stroke"/></svg>'
            f'<figcaption><span>{t("کمترین:", "Low:")} <b>{t(num(lo, dec), label(lo))}</b></span>'
            f'<span>{t("بیشترین:", "High:")} <b>{t(num(hi, dec), label(hi))}</b></span>'
            f'<span>{t(jdate(first) + " تا " + jdate(last), jdate(first, "en") + " to " + jdate(last, "en"))}</span></figcaption></figure>')


def unit_label(unit, lang="fa"):
    return ({"toman": "تومان", "usd": "دلار"} if lang == "fa" else {"toman": "toman", "usd": "USD"})[unit]


# ---------- one page ----------
def BYLINE(name):
    try:
        import sys
        sys.path.insert(0, str(ROOT / "scripts"))
        import build_authors
        return build_authors.byline(name)
    except Exception:
        return ""


def region(a, rows, all_assets, en=False):
    slug, key, unit, dec, name_fa, name_en, group, note_fa, note_en = a
    last_d, last_v = rows[-1]
    prev = rows[-2] if len(rows) > 1 else None
    d1 = (last_v / prev[1] - 1) * 100 if prev else None
    cls = lambda v: "up" if v and v > 0 else "down" if v and v < 0 else "flat"
    u_fa, u_en = unit_label(unit), unit_label(unit, "en")
    link = (lambda n: n[:-5] + ".en.html") if en else (lambda n: n)

    extra = ""
    if key == "btc":
        usdt = load("usdt")
        tp = at_or_before(usdt, last_d)
        if tp and (last_d - tp[0]).days <= 4:
            extra = (f'<p class="pp-alt">{t("معادل تومانی (با نرخ تتر همان روز): ", "In tomans (at that day&#39;s tether rate): ")}'
                     f'<b>{t(num(last_v * tp[1]) + " تومان", num(last_v * tp[1], 0, "en") + " toman")}</b></p>')
    elif unit == "toman":
        extra = (f'<p class="pp-alt">{t("به ریال: ", "In rials: ")}<b>{t(num(last_v * 10) + " ریال", num(last_v * 10, 0, "en") + " rial")}</b></p>')

    # changes
    year_rows = [r for r in rows if r[0] > last_d - datetime.timedelta(days=365)]
    jy = jal(last_d)[0]
    ystart = [r for r in rows if jal(r[0])[0] == jy]
    prev_year_end = [r for r in rows if jal(r[0])[0] == jy - 1]
    ytd = (last_v / prev_year_end[-1][1] - 1) * 100 if prev_year_end else ((last_v / ystart[0][1] - 1) * 100 if ystart else None)
    hi52 = max(year_rows, key=lambda r: r[1])
    lo52 = min(year_rows, key=lambda r: r[1])
    facts = [
        (t("یک هفته", "1 week"), pct(change(rows, 7)), pct(change(rows, 7), "en"), change(rows, 7)),
        (t("یک ماه", "1 month"), pct(change(rows, 30)), pct(change(rows, 30), "en"), change(rows, 30)),
        (t("سه ماه", "3 months"), pct(change(rows, 91)), pct(change(rows, 91), "en"), change(rows, 91)),
        (t("از ابتدای سال " + fa(jy), "Since Iranian new year " + str(jy)), pct(ytd), pct(ytd, "en"), ytd),
        (t("یک سال", "1 year"), pct(change(rows, 365)), pct(change(rows, 365), "en"), change(rows, 365)),
        (t("پنج سال", "5 years"), pct(change(rows, 1826)), pct(change(rows, 1826), "en"), change(rows, 1826)),
    ]
    fact_html = "".join(f'<div class="{cls(v)}"><span>{lab}</span><b>{t(f_, e_)}</b></div>' for lab, f_, e_, v in facts)

    # last 30 trading days, newest first
    last30 = rows[-31:]
    trs = []
    for i in range(len(last30) - 1, 0, -1):
        d, v = last30[i]
        c = (v / last30[i - 1][1] - 1) * 100
        trs.append(f'<tr><td>{t(jdate(d), jdate(d, "en"))}</td><td>{t(num(v, dec), num(v, dec, "en"))}</td>'
                   f'<td class="{cls(c)}">{t(pct(c), pct(c, "en"))}</td></tr>')

    # one row per Iranian year, newest first
    yrs = []
    for y, rs in sorted(by_jyear(rows).items(), reverse=True):
        o, c = rs[0][1], rs[-1][1]
        h, l = max(v for _, v in rs), min(v for _, v in rs)
        ch = (c / o - 1) * 100
        part = "" if (y != jy) else t(" (تا امروز)", " (to date)")
        yrs.append(f'<tr><th scope="row">{t(fa(y), str(y))}{part}</th><td>{t(num(o, dec), num(o, dec, "en"))}</td>'
                   f'<td>{t(num(c, dec), num(c, dec, "en"))}</td><td>{t(num(l, dec), num(l, dec, "en"))}</td>'
                   f'<td>{t(num(h, dec), num(h, dec, "en"))}</td><td class="{cls(ch)}">{t(pct(ch), pct(ch, "en"))}</td></tr>')
    first_d = rows[0][0]

    # related pages: same group first
    rel = [x for x in all_assets if x[0] != slug and x[6] == group] + [x for x in all_assets if x[0] != slug and x[6] != group]
    rel_html = "".join(f'<a class="pp-rel" href="{link(x[0] + ".html")}">{t("قیمت " + x[4], x[5])}</a>' for x in rel[:10])

    # questions people ask, answered from the same numbers
    q1_fa = f"قیمت {name_fa} امروز چقدر است؟"
    a1_fa = (f"در آخرین قیمت ثبت‌شده ({jdate(last_d)}) هر واحد {name_fa} {num(last_v, dec)} {u_fa} بود"
             + (f" که نسبت به روز معاملاتی قبل {re.sub(r'<[^>]+>', '', pct(d1))} تغییر داشت." if d1 is not None else "."))
    q2_fa = f"بیشترین و کمترین قیمت {name_fa} در یک سال گذشته چقدر بوده است؟"
    a2_fa = (f"در ۳۶۵ روز گذشته بیشترین قیمت {num(hi52[1], dec)} {u_fa} ({jdate(hi52[0])}) و "
             f"کمترین {num(lo52[1], dec)} {u_fa} ({jdate(lo52[0])}) بوده است.")
    q3_fa = f"داده‌ی قیمت {name_fa} در دیتومان از کجا می‌آید؟"
    a3_fa = (f"از {SOURCE[unit][0]}، که دیتومان دو بار در روز می‌خواند و از {jdate(first_d)} به این سو بایگانی کرده است. "
             "این صفحه فقط برای آگاهی است و توصیه‌ی خرید یا فروش نیست.")
    q1_en = f"What is the {name_en} price today?"
    a1_en = (f"At the latest recorded price ({jdate(last_d, 'en')}) one unit of {name_en} was {num(last_v, dec, 'en')} {u_en}"
             + (f", a change of {pct(d1, 'en')} on the previous trading day." if d1 is not None else "."))
    q2_en = f"What were the highest and lowest {name_en} prices in the past year?"
    a2_en = (f"Over the past 365 days the highest price was {num(hi52[1], dec, 'en')} {u_en} ({jdate(hi52[0], 'en')}) and the lowest "
             f"{num(lo52[1], dec, 'en')} {u_en} ({jdate(lo52[0], 'en')}).")
    q3_en = f"Where does Ditoman's {name_en} price data come from?"
    a3_en = (f"From {SOURCE[unit][1]}, read twice a day and archived since {jdate(first_d, 'en')}. "
             "This page is for information only and is not advice to buy or sell.")
    qa = [(q1_fa, a1_fa, q1_en, a1_en), (q2_fa, a2_fa, q2_en, a2_en), (q3_fa, a3_fa, q3_en, a3_en)]
    faq_html = "".join(f'<details class="pp-q"><summary>{t(qf, qe)}</summary><p>{t(af, ae)}</p></details>' for qf, af, qe, ae in qa)
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": "en" if en else "fa",
              "mainEntity": [{"@type": "Question", "name": qe if en else qf,
                              "acceptedAnswer": {"@type": "Answer", "text": ae if en else re.sub(r"<[^>]+>", "", af)}}
                             for qf, af, qe, ae in qa]}
    ld = json.dumps(faq_ld, ensure_ascii=False).replace("</", "<\\/")

    src_fa, src_en = SOURCE[unit]
    # a change that is 0.0% once rounded shows no badge (23 Dec 2026)
    day_badge = "" if d1 is None or round(d1, 1) == 0 else (
        f'<span class="pp-chg {cls(d1)}">{t(pct(d1), pct(d1, "en"))} <small>'
        f'{t("نسبت به روز معاملاتی قبل", "on the previous trading day")}</small></span>')
    return f"""{START}
    <div class="k-bar">
      <span><a href="{link('index.html')}">{t("دیتومان", "Ditoman")}</a> <span aria-hidden="true">›</span> <a href="{link('prices.html')}">{t("قیمت‌های بازار", "Market prices")}</a> <span aria-hidden="true">›</span> {t(name_fa, name_en)}</span>
      <div class="k-toggle" role="group" aria-label="Language"><button type="button" lang="fa" data-set="fa">فارسی</button><button type="button" data-set="en">English</button></div>
    </div>
    <section class="tr-hero pp-hero">
      <p class="tr-kicker">{t("قیمت روز · " + GROUPS[group][0], "Today's price · " + GROUPS[group][1])}</p>
      <h1>{t("قیمت " + name_fa + " امروز", name_en + " price today" + (" in Iran" if unit == "toman" else ""))}</h1>
      {BYLINE(slug + ".html")}
      <div class="pp-now">
        <b class="pp-val">{t(num(last_v, dec) + " <small>" + u_fa + "</small>", num(last_v, dec, "en") + " <small>" + u_en + "</small>")}</b>
        {day_badge}
      </div>
      {extra}
      <p class="pp-when">{t("آخرین قیمت پایانی: ", "Latest daily close: ")}<time datetime="{last_d.isoformat()}">{t(jdate(last_d), jdate(last_d, "en"))}</time><br />{t("منبع: " + src_fa, "Source: " + src_en)}</p>
    </section>
    <section class="tr-sec">
      <h2>{t("تغییر قیمت " + name_fa, name_en + ": price change")}</h2>
      <div class="pp-facts">{fact_html}</div>
      <p class="dim pp-range">{t(f"بیشترین قیمت ۳۶۵ روز گذشته: {num(hi52[1], dec)} {u_fa} ({jdate(hi52[0])})؛ کمترین: {num(lo52[1], dec)} {u_fa} ({jdate(lo52[0])}).", f"Past 365 days: high {num(hi52[1], dec, 'en')} {u_en} ({jdate(hi52[0], 'en')}), low {num(lo52[1], dec, 'en')} {u_en} ({jdate(lo52[0], 'en')}).")}</p>
    </section>
    <section class="tr-sec">
      <h2>{t("نمودار یک‌ساله‌ی قیمت " + name_fa, name_en + ": one-year chart")}</h2>
      {chart(year_rows, dec, unit)}
    </section>
    <section class="tr-sec">
      <h2>{t("قیمت " + name_fa + " در ۳۰ روز معاملاتی اخیر", name_en + ": the last 30 trading days")}</h2>
      <div class="pp-tw"><table class="pp-table"><thead><tr><th scope="col">{t("تاریخ", "Date")}</th><th scope="col">{t("قیمت (" + u_fa + ")", "Price (" + u_en + ")")}</th><th scope="col">{t("تغییر روزانه", "Daily change")}</th></tr></thead>
      <tbody>{"".join(trs)}</tbody></table></div>
    </section>
    <section class="tr-sec">
      <h2>{t("قیمت " + name_fa + " در هر سال", name_en + " by Iranian year")}</h2>
      <p class="dim">{t("اولین و آخرین قیمت پایانی هر سال شمسی، کمترین و بیشترین قیمت آن سال و تغییر از اول تا آخر سال.", "First and last daily close of each Iranian (solar Hijri) year, the year's low and high, and the change from first to last.")}</p>
      <div class="pp-tw"><table class="pp-table"><thead><tr><th scope="col">{t("سال", "Year")}</th><th scope="col">{t("اول سال", "First")}</th><th scope="col">{t("آخر سال", "Last")}</th><th scope="col">{t("کمترین", "Low")}</th><th scope="col">{t("بیشترین", "High")}</th><th scope="col">{t("تغییر", "Change")}</th></tr></thead>
      <tbody>{"".join(yrs)}</tbody></table></div>
    </section>
    <section class="tr-sec">
      <h2>{t(name_fa + " چیست؟", "About the " + name_en)}</h2>
      <p>{t(note_fa, note_en)}</p>
      <p class="dim">{t("قیمت‌ها پایانی روز هستند و ممکن است با قیمت لحظه‌ای صرافی یا طلافروشی فرق داشته باشند. این صفحه توصیه‌ی سرمایه‌گذاری نیست.", "Prices are daily closes and can differ from the live price at an exchange shop or jeweller. This page is not investment advice.")}</p>
    </section>
    <section class="tr-sec">
      <h2>{t("پرسش‌های رایج", "Common questions")}</h2>
      {faq_html}
    </section>
    <section class="tr-sec">
      <h2>{t("قیمت‌های دیگر", "Other prices")}</h2>
      <div class="pp-rels">{rel_html}<a class="pp-rel pp-all" href="{link('prices.html')}">{t("همه‌ی قیمت‌ها و گزارش روزانه", "All prices and the daily report")}</a></div>
    </section>
    <script type="application/ld+json">{ld}</script>
    {END}"""


STYLE = """<style>
.tr-main { padding: 0 0 90px; max-width: 980px; }
body[data-lang="fa"] .tr-main { direction: rtl; font-family: var(--fa); }
body[data-lang="fa"] .i-en, body[data-lang="en"] .i-fa { display: none !important; }
.k-bar { display: flex; justify-content: space-between; align-items: center; gap: 16px; margin: 24px 0 8px; color: var(--muted); font-size: 0.95rem; }
.k-bar a:hover { color: var(--mint); }
.k-toggle { display: inline-flex; border: 1px solid var(--line-strong); border-radius: 999px; padding: 3px; direction: ltr; flex: none; }
.k-toggle button { font: 700 0.86rem var(--en); color: var(--muted); background: none; border: 0; border-radius: 999px; padding: 6px 14px; cursor: pointer; }
.k-toggle button[lang="fa"] { font-family: var(--fa); }
.k-toggle button[aria-pressed="true"] { background: var(--mint); color: #04261f; }
.tr-hero { padding: 34px 0 10px; }
.tr-kicker { color: var(--mint); font-weight: 700; font-size: 0.95rem; }
.tr-hero h1 { font-size: clamp(1.9rem, 5vw, 2.8rem); line-height: 1.35; margin: 10px 0 14px; }
.tr-sec { margin-top: 40px; }
.tr-sec h2 { font-size: 1.35rem; margin: 0 0 14px; display: flex; align-items: center; gap: 12px; }
.tr-sec h2::before { content: ""; width: 22px; height: 2px; background: var(--mint); flex: none; }
.tr-sec p { line-height: 1.95; color: var(--text); margin: 0 0 12px; max-width: 46em; }
.tr-sec p.dim, .dim { color: var(--muted); font-size: 0.95rem; }
.pp-now { display: flex; flex-wrap: wrap; align-items: baseline; gap: 10px 18px; }
.pp-val { font-size: clamp(2.2rem, 7vw, 3.4rem); font-weight: 900; line-height: 1.2; }
.pp-val small { font-size: 1rem; font-weight: 700; color: var(--muted); }
.pp-chg { font-weight: 800; font-size: 1.1rem; }
.pp-chg small { font-weight: 500; font-size: 0.85rem; color: var(--muted); }
.pp-alt, .pp-when { color: var(--muted); margin: 8px 0 0; font-size: 0.95rem; }
.pp-alt b { color: var(--text); }
.up { color: #138a50; } .down { color: #c83a3a; } .flat { color: var(--muted); }
.pp-facts { display: grid; grid-template-columns: repeat(auto-fit, minmax(140px, 1fr)); gap: 10px; }
.pp-facts div { border: 1px solid var(--line); border-radius: 14px; padding: 12px 14px; background: var(--surface); }
.pp-facts span { display: block; color: var(--muted); font-size: 0.88rem; }
.pp-facts b { display: block; font-size: 1.35rem; font-weight: 800; margin-top: 2px; }
.pp-chart { margin: 0; border: 1px solid var(--line); border-radius: 16px; background: var(--surface); padding: 12px; }
.pp-chart svg { display: block; width: 100%; height: 220px; }
.pp-chart figcaption { display: flex; flex-wrap: wrap; gap: 6px 18px; color: var(--muted); font-size: 0.88rem; margin-top: 8px; }
.pp-chart figcaption b { color: var(--text); }
.pp-tw { overflow-x: auto; border: 1px solid var(--line); border-radius: 14px; background: var(--surface); }
.pp-table { width: 100%; border-collapse: collapse; font-size: 0.95rem; }
.pp-table th, .pp-table td { padding: 9px 12px; border-bottom: 1px solid var(--line); text-align: start; white-space: nowrap; }
.pp-table thead th { color: var(--muted); font-weight: 700; font-size: 0.86rem; }
.pp-table tbody tr:last-child th, .pp-table tbody tr:last-child td { border-bottom: 0; }
.pp-q { border: 1px solid var(--line); border-radius: 14px; background: var(--surface); padding: 12px 16px; margin-bottom: 10px; }
.pp-q summary { cursor: pointer; font-weight: 700; }
.pp-q p { margin: 10px 0 0; }
.pp-rels { display: flex; flex-wrap: wrap; gap: 8px; }
.pp-rel { border: 1px solid var(--line-strong); border-radius: 999px; padding: 7px 14px; font-size: 0.93rem; color: var(--text); text-decoration: none; }
.pp-rel:hover { border-color: var(--mint); color: var(--mint); }
.pp-all { background: var(--mint); color: #04261f; border-color: var(--mint); font-weight: 700; }
.pp-list { display: grid; grid-template-columns: repeat(auto-fit, minmax(170px, 1fr)); gap: 8px; margin: 18px 0; }
.pp-list a { border: 1px solid var(--line-strong); border-radius: 12px; padding: 10px 12px; text-decoration: none; color: inherit; font-weight: 700; }
.pp-list a:hover { border-color: var(--mint); }
</style>"""

TOGGLE = """<script>
(function () {
  var saved = null;
  try { saved = localStorage.getItem("ditoman-karnameh-lang"); } catch (e) {}
  function set(l) {
    document.body.setAttribute("data-lang", l);
    document.querySelectorAll(".k-toggle button").forEach(function (b) {
      b.setAttribute("aria-pressed", b.getAttribute("data-set") === l ? "true" : "false");
    });
    try { localStorage.setItem("ditoman-karnameh-lang", l); } catch (e) {}
  }
  document.querySelectorAll(".k-toggle button").forEach(function (b) {
    b.addEventListener("click", function () { set(b.getAttribute("data-set")); });
  });
  set(document.documentElement.getAttribute("data-lang-lock") === "en" || saved === "en" ? "en" : "fa");
})();
</script>"""


def titles(a, first_year):
    slug, key, unit, dec, name_fa, name_en = a[:6]
    fy = jal(datetime.date(first_year, 6, 1))[0]
    title_fa = f"قیمت {name_fa} امروز؛ نمودار، جدول و تاریخچه | دیتومان"
    desc_fa = (f"قیمت روز {name_fa} به {unit_label(unit)}، تغییر روزانه، هفتگی، ماهانه و سالانه، نمودار یک‌ساله، "
               f"جدول ۳۰ روز اخیر و قیمت {name_fa} در هر سال از {fa(fy)} تا امروز.")
    title_en = f"{name_en} price today" + (" in Iran" if unit == "toman" else "") + ": chart and history | Ditoman"
    desc_en = (f"Today's {name_en} price in {unit_label(unit, 'en')}, its daily, weekly, monthly and yearly change, a one-year chart, "
               f"the last 30 trading days and the price in every Iranian year since {fy}.")
    return title_fa, desc_fa, title_en, desc_en


def new_page(a, title, desc, body_region):
    src = fa_only.restore(TEMPLATE.read_text(encoding="utf-8"))
    head = src[:src.index("<style>")]
    head = re.sub(r"<title>.*?</title>", f"<title>{html.escape(title, quote=False)}</title>", head, flags=re.S)
    head = re.sub(r'<meta name="description" content="[^"]*"', f'<meta name="description" content="{esc(desc)}"', head)
    # metadata is written by build_seo.py / build_en_pages.py: keep only the basic head
    head = re.sub(r"\s*<!-- hreflang:start -->.*?<!-- hreflang:end -->", "", head, flags=re.S)
    head = re.sub(r'\s*<(?:link rel="canonical"|meta property="og:[^"]*")[^>]*>', "", head)
    header = src[src.index("<body"):src.index('<main class="tr-main wrap">')]
    footer = src[src.index("</main>"):src.index("<script>\n(function () {\n  var saved")]
    tail = "\n".join(re.findall(r'<script src="[^"]+"[^>]*></script>|<script data-goatcounter[^>]*></script>', src[src.index("</footer>"):]))
    return (head + STYLE + '\n  <link rel="stylesheet" href="theme.css?v=20261204b" />\n</head>\n' + header
            + '<main class="tr-main wrap pp-main">\n' + body_region + "\n  " + footer + TOGGLE + "\n" + tail + "\n</body>\n</html>\n")


def put_region(path, region_html):
    s = path.read_text(encoding="utf-8")
    new = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda m: region_html, fa_only.restore(s), count=1, flags=re.S)
    new = fa_only.apply(new, path.name)   # a Persian page is served in Persian only
    if new != s:
        path.write_text(new, encoding="utf-8")
        return True
    return False


def prices_list(built, en=False):
    link = (lambda n: n[:-5] + ".en.html") if en else (lambda n: n)
    groups = []
    for g, (gf, ge) in GROUPS.items():
        items = "".join(f'<a href="{link(a[0] + ".html")}">{t("قیمت " + a[4], a[5])}</a>' for a in built if a[6] == g)
        if items:
            groups.append(items)
    return (f'{LSTART}<section class="pp-index" aria-label="Price pages"><h2>{t("قیمت هر دارایی، جداگانه", "One page for each price")}</h2>'
            f'<div class="pp-list">{"".join(groups)}</div></section>{LEND}')


def update_prices_hub(built):
    css = ('<style>.pp-index{margin:28px auto;max-width:1180px;padding:0 16px}.pp-index h2{font-size:1.3rem;margin:0 0 6px}'
           '.pp-list{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:8px;margin:12px 0}'
           '.pp-list a{border:1px solid rgba(127,127,127,.35);border-radius:12px;padding:10px 12px;text-decoration:none;color:inherit;font-weight:700}'
           '.pp-list a:hover{border-color:currentColor}</style>')
    for name, en in (("prices.html", False), ("prices.en.html", True)):
        p = ROOT / name
        if not p.exists():
            continue
        old = p.read_text(encoding="utf-8")
        s = fa_only.restore(old)
        block = prices_list(built, en).replace(LSTART, LSTART + css, 1)
        if LSTART in s:
            new = re.sub(re.escape(LSTART) + r".*?" + re.escape(LEND), lambda m: block, s, count=1, flags=re.S)
        elif "</main>" in s:
            new = s.replace("</main>", block + "\n</main>", 1)
        else:
            continue
        new = fa_only.apply(new, name)
        if new != old:
            p.write_text(new, encoding="utf-8")


def update_meta(entries):
    f = ROOT / "scripts" / "meta.json"
    meta = json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}
    changed = False
    for name, v in entries.items():
        if meta.get(name) != v:
            meta[name] = v
            changed = True
    if changed:
        f.write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def main():
    built, metas, created = [], {}, []
    for a in ASSETS:
        rows = load(a[1])
        if len(rows) < 40 or (datetime.date.today() - rows[-1][0]).days > 30:   # missing or stale series: no page
            continue
        built.append(a)
    for a in built:
        rows = load(a[1])
        tf, df, te, de = titles(a, rows[0][0].year)
        name = a[0] + ".html"
        metas[name] = {"fa": {"title": tf, "desc": df}, "en": {"title": te, "desc": de}}
        fa_path, en_path = ROOT / name, ROOT / (a[0] + ".en.html")
        if not fa_path.exists():
            fa_path.write_text(new_page(a, tf, df, region(a, rows, built)), encoding="utf-8")
            created.append(name)
        else:
            put_region(fa_path, region(a, rows, built))
        if en_path.exists():
            put_region(en_path, region(a, rows, built, en=True))
    update_meta(metas)
    update_prices_hub(built)
    print(f"{len(built)} price pages; new: {', '.join(created) or 'none'}")


if __name__ == "__main__":
    main()
