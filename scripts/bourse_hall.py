"""The stock exchange hall (bourse.html, approved 11 Dec 2026): Tehran Stock Exchange and Fara Bourse in one page.

Built by build_front.py (main), from the TSETMC files the tse workflow already fetches (data/iran/tse/marketwatch.json
and stocks.json). Nothing here is typed by hand except the short introduction and the history, which cite their
sources. A number the files do not have (the total index) is said to be missing, never shown as zero.
Near-live data (23 Dec 2026): when market/bourse/live.json (scripts/bourse/live.py) is newer than the TSETMC file,
prices, day changes, the index and the date line come from it, and bourse-live.js refreshes them in the browser
during the session. The page names the source and says whether a price is a closing price or a last trade.
The page starts with a search over every listed company, from the first letter.
"""
import json
import pathlib
import re
import subprocess
from datetime import datetime, timedelta, timezone

ROOT = pathlib.Path(__file__).resolve().parent.parent
TSE = ROOT / "data" / "iran" / "tse"
FA_D = str.maketrans("0123456789.,", "۰۱۲۳۴۵۶۷۸۹٫٬")
MONTHS = ["فروردین", "اردیبهشت", "خرداد", "تیر", "مرداد", "شهریور", "مهر", "آبان", "آذر", "دی", "بهمن", "اسفند"]
MONTHS_EN = ["Farvardin", "Ordibehesht", "Khordad", "Tir", "Mordad", "Shahrivar", "Mehr", "Aban", "Azar", "Dey", "Bahman", "Esfand"]


def fix(s):
    return " ".join((s or "").replace("ي", "ی").replace("ك", "ک").split())


def g2j(gy, gm, gd):
    g_d_m = [0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334]
    gy2 = gy + 1 if gm > 2 else gy
    days = 355666 + 365 * gy + (gy2 + 3) // 4 - (gy2 + 99) // 100 + (gy2 + 399) // 400 + gd + g_d_m[gm - 1]
    jy = -1595 + 33 * (days // 12053); days %= 12053
    jy += 4 * (days // 1461); days %= 1461
    if days > 365:
        jy += (days - 1) // 365; days = (days - 1) % 365
    if days < 186:
        return jy, 1 + days // 31, 1 + days % 31
    return jy, 7 + (days - 186) // 30, 1 + (days - 186) % 30


TEHRAN = timezone(timedelta(hours=3, minutes=30))   # Iran has kept standard time all year since 2022
def close_of(day):
    """End of the continuous session, Tehran time: 13:00 from Tuesday 8 Dey 1405 (29 Dec 2026), 12:30 before that
    (Tehran Stock Exchange notice of 23 Azar 1405). A day counts as a session only after it."""
    return (13, 0) if (day.year, day.month, day.day) >= (2026, 12, 29) else (12, 30)


TRADING = {5, 6, 0, 1, 2}   # Saturday to Wednesday (Python weekday numbers)
LATE_AFTER = 1          # PLAN-2027-Q1 task 1: "delayed" when the data is more than one trading day old


def meta():
    """data/iran/tse/meta.json, written by scripts/tse/fetch.py: fetch time and trading session date (or null)."""
    try:
        return json.loads((TSE / "meta.json").read_text(encoding="utf-8"))
    except Exception:
        return {}


def fetched_at():
    """When the TSETMC file was fetched: meta.json, else the last commit that touched it (needs full git history)."""
    iso = meta().get("fetched_utc")
    if not iso:
        try:
            iso = subprocess.run(["git", "log", "-1", "--format=%cI", "--", "data/iran/tse/marketwatch.json"], cwd=ROOT,
                                 capture_output=True, text=True, timeout=20).stdout.strip()
        except Exception:
            iso = ""
    try:
        return datetime.fromisoformat(iso).astimezone(TEHRAN)
    except ValueError:
        return None


def live():
    """market/bourse/live.json when it is usable and not older than the TSETMC file, else None."""
    try:
        j = json.loads((ROOT / "market" / "bourse" / "live.json").read_text(encoding="utf-8"))
        day = datetime.strptime(j["session_date"], "%Y-%m-%d").date()
        datetime.fromisoformat(j["fetched_utc"])
        if j.get("v") != 1 or sum(1 for r in j["rows"].values() if r[1] is not None) < 100:
            return None
    except Exception:
        return None
    m, at = meta(), fetched_at()
    old = m.get("session_date") or (at.date().isoformat() if at else "")
    return j if day.isoformat() >= old else None


SOURCES = {"tsetmc": ("سامانه‌ی معاملات (TSETMC)", "TSETMC", "قیمت پایانی", "closing prices"),
           "rahavard": ("ره‌آورد ۳۶۵", "Rahavard 365", "قیمت آخرین معامله", "last-trade prices")}


def jdate(gy, gm, gd):
    y, m, d = g2j(gy, gm, gd)
    return f"{d} {MONTHS[m - 1]} {y}".translate(FA_D), f"{d} {MONTHS_EN[m - 1]} {y}"


def sessions_after(day, now):
    """Trading sessions completed after `day` (a date) up to `now` (Tehran time). Official holidays are not known
    here, so they count as sessions: during a holiday the label can appear a day early, never late."""
    n, d = 0, day + timedelta(days=1)
    while d <= now.date():
        if d.weekday() in TRADING and (d < now.date() or (now.hour, now.minute) >= close_of(d)):
            n += 1
        d += timedelta(days=1)
    return n


def stamp():
    """Session date, fetch time and the delay flag, both languages; the page script recomputes the flag on view."""
    at, m, lv = fetched_at(), meta(), live()
    src = SOURCES["tsetmc"]
    if lv:
        at, m = datetime.fromisoformat(lv["fetched_utc"]).astimezone(TEHRAN), {"session_date": lv["session_date"]}
        src = SOURCES.get(lv.get("source"), src)
    session = None
    if m.get("session_date"):
        try:
            session = datetime.strptime(m["session_date"], "%Y-%m-%d").date()
        except ValueError:
            session = None
    if session:
        s_fa, s_en = jdate(session.year, session.month, session.day)
        s_fa, s_en = f"آخرین جلسه‌ی معاملاتی: {s_fa}", f"Last trading session: {s_en}"
    else:
        s_fa, s_en = "تاریخ جلسه‌ی معاملاتی در این دریافت ثبت نشده است", "Trading session date not recorded in this fetch"
    if at:
        f_fa, f_en = jdate(at.year, at.month, at.day)
        f_fa = f"دریافت داده از {src[0]}: {f_fa}، ساعت {at:%H:%M}".translate(FA_D)
        f_en = f"{src[1]} data fetched: {f_en}, {at:%H:%M} Tehran time"
    else:
        f_fa, f_en = "زمان دریافت داده معلوم نیست", "Fetch time unknown"
    ref = session or (at.date() if at else None)
    late = ref is None or sessions_after(ref, datetime.now(TEHRAN)) > LATE_AFTER
    return {"session": s_fa, "session_en": s_en, "fetched": f_fa, "fetched_en": f_en, "late": late,
            "ref": ref.isoformat() if ref else "", "at": at.isoformat() if at else "", "src": src}


def company_pages():
    """Ditoman's own company pages whose facts name a Tehran Stock Exchange symbol: symbol -> page."""
    out = {}
    for f in sorted((ROOT / "data" / "companies").glob("*.json")):
        try:
            d = json.loads(f.read_text(encoding="utf-8"))
        except Exception:
            continue
        for x in d.get("facts", []):
            lab = json.dumps(x.get("label", ""), ensure_ascii=False)
            val = x.get("value", {})
            val = val.get("fa", "") if isinstance(val, dict) else str(val)
            m = re.search(r"\(([^()]+)\)\s*$", val)
            if "بورس" in lab and m and (ROOT / f"{d['slug']}.html").exists():
                out[fix(m.group(1))] = f"{d['slug']}.html"
    return out


def data():
    mw = json.loads((TSE / "marketwatch.json").read_text(encoding="utf-8"))["marketwatch"]
    st = json.loads((TSE / "stocks.json").read_text(encoding="utf-8"))["companies"]
    by = {r["insCode"]: r for r in mw}
    pages = company_pages()
    lv = live()
    cos = []
    for c in st:
        r = by.get(c["insCode"])
        traded = bool(r and r.get("py") and r.get("pcl") and r.get("flow") in (1, 2))
        close = (r["pcl"] / 10) if r and r.get("pcl") else c["price_rial"] / 10
        chg, value, mcap = (r["pcl"] - r["py"]) / r["py"] * 100 if traded else None, r["qtc"] / 10 / 1e9 if traded else 0, c["mcap"]
        if lv:   # the newer file decides: its price, its change, or "no trade" in that session
            x = lv["rows"].get(fix(c["sym"]))
            chg, value = (x[1], x[2]) if x else (None, 0)
            if x and x[0]:
                close = x[0]
                if c.get("shares"):
                    mcap = round(close * c["shares"] / 1e9)   # billion toman, as scripts/tse/fetch.py counts it
        cos.append({"sym": fix(c["sym"]), "name": fix(c["name"]), "market": c["flow"], "close": close, "mcap": mcap,
                    "chg": chg, "value": value, "page": pages.get(fix(c["sym"]), "")})
    cos.sort(key=lambda x: -x["mcap"])
    return cos


def stamp_html(t, count):
    """The date line under the search: session date, fetch time, company count and the delayed flag."""
    st = stamp()
    return (f'<p class="bh-stamp" id="bh-stamp" data-ref="{st["ref"]}" data-at="{st["at"]}" data-late-after="{LATE_AFTER}">'
            f'<span class="bh-sd">{t(st["session"], st["session_en"])}</span> <span class="bh-sep" aria-hidden="true">·</span> '
            f'<span class="bh-fd">{t(st["fetched"], st["fetched_en"])}</span> <span class="bh-sep" aria-hidden="true">·</span> '
            f'<span>{t(f"{count:,} شرکت در جست‌وجو".translate(FA_D), f"{count:,} companies in the search")}</span>'
            f'<b class="bh-late" id="bh-late"{"" if st["late"] else " hidden"}>{t("با تأخیر", "Delayed")}</b>'
            f'<b class="bh-open" id="bh-open" hidden>{t("بازار باز است", "Market open")}</b></p>')


def body(t, esc):
    """The page body; t(fa, en) and esc come from build_front so both languages share one page."""
    cos = data()
    # counted like the Telegram card: bourse and Fara Bourse (flow 1 and 2), without the base market, whose
    # symbols stay in the search with their price (manager's decision, 23 Dec 2026)
    traded = [c for c in cos if c["chg"] is not None and c["market"] in (1, 2)]
    if not traded:
        return f'<section class="bh"><h1>{t("تالار بورس", "Stock exchange hall")}</h1><p>{t("داده‌ی بازار فعلاً در دسترس نیست.", "Market data is not available right now.")}</p></section>'
    liquid = [c for c in traded if c["value"] >= 20]
    ups, downs = sorted(liquid, key=lambda c: -c["chg"])[:5], sorted(liquid, key=lambda c: c["chg"])[:5]
    active = sorted(traded, key=lambda c: -c["value"])[:5]
    adv = sum(1 for c in traded if c["chg"] > 0.005)
    dec = sum(1 for c in traded if c["chg"] < -0.005)
    total = sum(c["value"] for c in traded)
    mcap = sum(c["mcap"] for c in cos)
    top10 = sum(c["mcap"] for c in cos[:10]) / mcap * 100 if mcap else 0
    st = stamp()
    lv = live()
    ix = (lv or {}).get("index") or {}
    sr = st["src"]
    source_line = t(f"منبع داده: {sr[0]}، {sr[2]}.", f"Data source: {sr[1]}, {sr[3]}.")

    def num(v, d=0):
        s = f"{v:,.{d}f}"
        return t(s.translate(FA_D), s)

    def pct(p):
        if p is None:
            return f'<span class="c">{t("بدون معامله", "No trade")}</span>'
        if abs(p) < 0.005:
            return f'<span class="c">{num(0, 2)}%</span>'
        cls, ar = ("up", "▲") if p > 0 else ("dn", "▼")
        return f'<span class="c {cls}" dir="ltr">{ar} {num(abs(p), 2)}%</span>'

    def co(c):
        inner = f'<b>{esc(c["sym"])}</b><span class="nm">{esc(c["name"])}</span>'
        return f'<a href="{c["page"]}">{inner}</a>' if c["page"] else f"<span>{inner}</span>"

    def movers(fa, en, items, value=False):
        last_cell = (lambda c: f'<span class="c">{num(c["value"])}</span>') if value else (lambda c: pct(c["chg"]))
        li = "".join(f'<li>{co(c)}<span class="px">{num(c["close"])}</span>{last_cell(c)}</li>' for c in items)
        last = t("ارزش، میلیارد تومان", "Value, bn toman") if value else t("تغییر", "Change")
        return (f'<div class="bh-box"><h3>{t(fa, en)}</h3><div class="bh-lh"><span>{t("نماد", "Symbol")}</span>'
                f'<span>{t("قیمت، تومان", "Price, toman")}</span><span>{last}</span></div><ul class="bh-ml">{li}</ul></div>')

    def index_kpi():
        """The main index when the newer file has it; otherwise the page says the number is missing."""
        x = ix.get("tedpix")
        if not x:
            return (f'<div class="bh-kpi na" id="bh-idx"><span class="l">{t("شاخص کل", "TEDPIX")}</span><b>{t("داده‌ی شاخص در این دریافت نیست", "No index figure in this fetch")}</b>'
                    f'<span class="s">{t("عددی نشان داده نمی‌شود", "No number is shown")}</span></div>')
        more = " · ".join(f'{t(fa, en)} {num(ix[k]["v"])}' for k, fa, en in (("equal", "هم‌وزن", "Equal-weight"), ("ifb", "فرابورس", "Fara Bourse")) if ix.get(k))
        p = "" if x.get("p") is None else pct(x["p"]).replace('class="c', 'class="c ip')
        return (f'<div class="bh-kpi" id="bh-idx"><span class="l">{t("شاخص کل", "TEDPIX")}</span><b>{num(x["v"])}</b>{p}'
                f'<span class="s">{more}</span></div>')

    rows = "".join(f'<tr data-s="{esc(c["sym"])}"><td class="rk">{num(i + 1)}</td><td>{co(c)}</td><td class="nu">{num(c["mcap"] / 1000)}</td><td class="dc">{pct(c["chg"])}</td></tr>'
                   for i, c in enumerate(cos[:10]))
    index_json = json.dumps([[c["sym"], c["name"], c["market"], round(c["close"]), None if c["chg"] is None else round(c["chg"], 2), c["page"]]
                             for c in cos], ensure_ascii=False, separators=(",", ":"))
    adv_w, dec_w = adv / len(traded) * 100, dec / len(traded) * 100
    return f"""
    <style>{CSS}</style>
    <section class="bh">
      <div class="bh-head">
        <div><h1>{t("تالار بورس", "Stock exchange hall")}</h1>
        <p class="bh-sub">{t("بورس و فرابورس تهران: نمای بازار، شرکت‌ها، آموزش و تاریخچه", "Tehran Stock Exchange and Fara Bourse: market view, companies, learning and history")}</p></div>
        <div class="bh-q" id="bhq">
          <label for="bh-in">{t("جست‌وجو در شرکت‌های بورس و فرابورس", "Search listed companies")}</label>
          <div class="bh-qb"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7" fill="none" stroke="currentColor" stroke-width="2"/><path d="M20 20l-4-4" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>
          <input id="bh-in" type="search" autocomplete="off" role="combobox" aria-expanded="false" aria-controls="bh-res" aria-autocomplete="list"
            placeholder="نماد یا نام شرکت، مثلاً فولاد" data-ph-en="Symbol or company name, e.g. فولاد" /></div>
          <div class="bh-res" id="bh-res" role="listbox" hidden></div>
        </div>
      </div>
      {stamp_html(t, len(cos))}

      <div class="bh-intro">
        <h2>{t("بورس ایران در یک نگاه", "Iran's stock market at a glance")}</h2>
        <p>{t("بورس تهران از بهمن ۱۳۴۶ فعالیت خود را آغاز کرد و امروز بزرگ‌ترین بازار سهام ایران است. سهام شرکت‌های بزرگ کشور، از مس و فولاد و پتروشیمی تا پالایشگاه‌ها، بانک‌ها و هلدینگ‌های سرمایه‌گذاری، هر روز در آن خرید و فروش می‌شود و قیمتشان بر پایه‌ی عرضه و تقاضا شکل می‌گیرد.",
               "The Tehran Stock Exchange began trading in February 1968 and is Iran's largest equity market. Shares of the country's big companies, from copper, steel and petrochemicals to refineries, banks and investment holdings, change hands there every day at prices set by supply and demand.")}</p>
        <p>{t("پس از سال‌های رکود دوران جنگ، بورس از سال ۱۳۶۸ و در قالب برنامه‌ی اول توسعه دوباره فعال شد تا زمینه‌ی واگذاری شرکت‌های دولتی و جذب پس‌انداز مردم برای سرمایه‌گذاری فراهم شود. امروز بازار سرمایه‌ی ایران چهار بورس دارد: بورس تهران و فرابورس برای سهام، بورس کالا و بورس انرژی برای کالا و حامل‌های انرژی، که همه زیر نظر سازمان بورس و اوراق بهادار کار می‌کنند.",
               "After the slump of the war years, the exchange was revived in 1989 under the First Development Plan, to make room for the sale of state companies and to channel savings into investment. Iran's capital market now has four exchanges: the Tehran Stock Exchange and Fara Bourse for shares, the Iran Mercantile Exchange and the Iran Energy Exchange for commodities and energy, all supervised by the Securities and Exchange Organization.")}</p>
        <div class="bh-facts">
          <div><b>{num(len(cos))}</b><span>{t("شرکت در بورس و فرابورس", "listed companies")}</span></div>
          <div><b>{num(mcap / 1000)}</b><span>{t("هزار میلیارد تومان ارزش بازار", "trillion toman market value")}</span></div>
          <div><b>{num(top10)}%</b><span>{t("سهم ده شرکت بزرگ از کل بازار", "share of the ten largest companies")}</span></div>
        </div>
      </div>

      <nav class="bh-sub-nav" aria-label="{esc("بخش‌های تالار بورس")}"><a href="#bh-market">{t("نمای بازار", "Market view")}</a><a href="#bh-top">{t("بزرگ‌ترین شرکت‌ها", "Largest companies")}</a><a href="#bh-learn">{t("آموزش", "Learn")}</a><a href="#bh-history">{t("تاریخچه", "History")}</a></nav>

      <section class="bh-sec" id="bh-market"><h2>{t("نمای بازار", "Market view")}</h2>
        <div class="bh-kpis">
          {index_kpi()}
          <div class="bh-kpi"><span class="l">{t("ارزش معاملات سهام", "Equity trading value")}</span><b id="bh-val">{num(total)}</b><span class="s">{t("میلیارد تومان", "billion toman")}</span></div>
          <div class="bh-kpi wide"><span class="l">{t("نمادهای مثبت و منفی", "Advancers and decliners")}</span><b id="bh-ad"><span class="up">{num(adv)}</span> · <span class="dn">{num(dec)}</span></b>
            <span class="bh-bar" id="bh-bar"><i style="width:{adv_w:.1f}%;background:#239F40"></i><i style="width:{100 - adv_w - dec_w:.1f}%;background:#bbb"></i><i style="width:{dec_w:.1f}%;background:#C8102E"></i></span></div>
        </div>
        <div class="bh-grid3" id="bh-movers">{movers("بیشترین رشد", "Top gainers", ups)}{movers("بیشترین افت", "Top losers", downs)}{movers("بیشترین ارزش معاملات", "Most traded", active, value=True)}</div>
      </section>

      <section class="bh-sec" id="bh-top"><h2>{t("بزرگ‌ترین شرکت‌های بورس", "Largest listed companies")} <small>{t("ارزش بازار، هزار میلیارد تومان", "market value, trillion toman")}</small></h2>
        <div class="bh-tw"><table><thead><tr><th>#</th><th>{t("نماد و شرکت", "Symbol and company")}</th><th>{t("ارزش بازار", "Market value")}</th><th>{t("تغییر روز", "Day")}</th></tr></thead><tbody>{rows}</tbody></table></div>
      </section>

      <div class="bh-two">
        <section class="bh-sec" id="bh-learn"><h2>{t("آموزش بورس", "Learn")}</h2>
          <ul class="bh-ml bh-links"><li><a href="lesson40.html"><b>{t("سهام، اوراق و صندوق به زبان ساده", "Shares, bonds and funds made simple")}</b></a></li>
          <li><a href="lesson10.html"><b>{t("چرا قیمت یک‌دفعه می‌ریزد؟", "Why do prices suddenly fall?")}</b></a></li>
          <li><a href="book-the-intelligent-investor.html"><b>{t("خلاصه‌ی کتاب سرمایه‌گذار هوشمند", "The Intelligent Investor, summarised")}</b></a></li></ul>
        </section>
        <section class="bh-sec" id="bh-history"><h2>{t("تاریخچه‌ی بورس تهران", "A short history")}</h2>
          <ul class="bh-tl">
            <li><b>{t("دهه‌ی ۶۰", "1980s")}</b><p>{t("رکود شدید بازار در سال‌های جنگ و معاملات بسیار محدود.", "A deep slump during the war years, with very little trading.")}</p></li>
            <li><b>{t("۱۳۶۸", "1989")}</b><p>{t("تجدید فعالیت بورس در قالب برنامه‌ی اول توسعه، به‌عنوان زمینه‌ی خصوصی‌سازی.", "The exchange is revived under the First Development Plan, to prepare for privatisation.")}</p></li>
            <li><b>{t("۱۳۸۴", "2005")}</b><p>{t("تصویب قانون بازار اوراق بهادار در آذر ۱۳۸۴؛ نظارت از اداره‌ی بازار جدا شد و سازمان بورس شکل گرفت.", "The Securities Market Act (December 2005) separates supervision from operation and creates the Securities and Exchange Organization.")}</p></li>
            <li><b>{t("۱۳۸۶", "2007")}</b><p>{t("تأسیس بورس کالای ایران.", "The Iran Mercantile Exchange is founded.")}</p></li>
            <li><b>{t("۱۳۸۷", "2008")}</b><p>{t("تأسیس فرابورس ایران؛ آغاز رسمی معاملات از مهر ۱۳۸۸.", "Fara Bourse is founded; official trading starts in September 2009.")}</p></li>
            <li><b>{t("۱۳۹۱", "2012")}</b><p>{t("تأسیس بورس انرژی، چهارمین بورس رسمی کشور.", "The Iran Energy Exchange, the fourth exchange, is founded.")}</p></li>
            <li><b>{t("۱۳۹۹", "2020")}</b><p>{t("شاخص کل در ۱۹ مرداد به حدود ۲٫۱ میلیون واحد رسید و سپس در سه ماه بیش از ۴۰ درصد افت کرد.", "The index peaks near 2.1 million points on 9 August, then falls more than 40% in three months.")}</p></li>
            <li><b>{t("۱۴۰۲", "2023")}</b><p>{t("بورس اوراق بهادار تهران به «بورس تهران» تغییر نام داد.", "The exchange is renamed Tehran Stock Exchange (Bourse-e Tehran).")}</p></li>
          </ul>
          <p class="bh-src">{t("منابع: همشهری آنلاین، اقتصادآنلاین، دنیای اقتصاد، فرارو", "Sources: Hamshahri Online, Eghtesad Online, Donya-e Eqtesad, Fararu")}</p>
        </section>
      </div>
      <p class="bh-disc">{t("اطلاعات این صفحه آماری است و توصیه‌ی خرید یا فروش نیست. قیمت‌ها به تومان‌اند و با تأخیر نمایش داده می‌شوند.",
                             "This page is statistical information, not advice to buy or sell. Prices are in toman and are shown with a delay.")}
        <span id="bh-source">{source_line}</span></p>
    </section>
    <script>
{{
/* delayed flag, recomputed on view: the page is rebuilt only now and then (PLAN-2027-Q1, task 1) */
const st=document.getElementById("bh-stamp"),late=document.getElementById("bh-late");
if(st&&late){{const ref=st.getAttribute("data-ref"),lim=+st.getAttribute("data-late-after")||1;let n=Infinity;
 if(ref){{const tn=new Date(Date.now()+12600000),today=Date.UTC(tn.getUTCFullYear(),tn.getUTCMonth(),tn.getUTCDate()),
  closed=tn.getUTCHours()*60+tn.getUTCMinutes()>=(today>=Date.UTC(2026,11,29)?780:750);n=0;
  for(let d=Date.parse(ref+"T00:00:00Z")+864e5;d<=today;d+=864e5){{const w=new Date(d).getUTCDay();
   if(w!==4&&w!==5&&(d<today||closed))n++;}}}}
 late.hidden=!(n>lim);}}
const CO={index_json};
window.BH_CO=CO;
const EN=document.documentElement.getAttribute("data-lang")==="en";
const q=document.getElementById("bh-in"),box=document.getElementById("bh-res");
if(EN)q.placeholder=q.getAttribute("data-ph-en");
const FAD=s=>EN?String(s):String(s).replace(/[0-9]/g,d=>"۰۱۲۳۴۵۶۷۸۹"[d]);
const fmt=n=>FAD(Math.round(n).toLocaleString("en-US")).replace(/,/g,EN?",":"٬");
const norm=s=>String(s).replace(/[يى]/g,"ی").replace(/ك/g,"ک").replace(/[آأإ]/g,"ا").replace(/[ۀة]/g,"ه").replace(/\\u200c/g," ").replace(/\\s+/g," ").trim().toLowerCase();
const IDX=CO.map(c=>({{c,s:norm(c[0]),n:norm(c[1])}}));
const E=s=>String(s).replace(/[&<>"]/g,c=>({{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}})[c]);
let act=-1;
function hl(t,qq){{const nt=norm(t);let i=nt.startsWith(qq)?0:nt.indexOf(" "+qq);if(i>0)i++;if(i<0&&qq.length>1)i=nt.indexOf(qq);if(i<0)return E(t);return E(t.slice(0,i))+"<mark>"+E(t.slice(i,i+qq.length))+"</mark>"+E(t.slice(i+qq.length));}}
function run(){{const qq=norm(q.value);act=-1;
 if(!qq){{box.hidden=true;q.setAttribute("aria-expanded","false");return;}}
 const a=[],b=[],c=[];
 for(const x of IDX){{if(x.s.startsWith(qq))a.push(x.c);else if(x.n.startsWith(qq)||(qq.length>1&&x.n.split(" ").some(w=>w.startsWith(qq))))b.push(x.c);else if(qq.length>1&&(x.s.includes(qq)||x.n.includes(qq)))c.push(x.c);}}
 const res=a.concat(b,c);
 let h='<div class="bh-rh">'+(EN?res.length+" companies":FAD(res.length)+" شرکت پیدا شد")+"</div>";
 if(!res.length)h+='<div class="bh-re">'+(EN?"No listed company matches this name or symbol.":"شرکتی با این نام یا نماد پیدا نشد.")+"</div>";
 res.forEach((c,i)=>{{const ch=c[4]==null?(EN?"no trade":"بدون معامله"):((c[4]>0?"▲ ":c[4]<0?"▼ ":"")+FAD(Math.abs(c[4]).toFixed(2))+"%");
  const cls=c[4]>0?"up":c[4]<0?"dn":"";
  h+='<a class="bh-ri" role="option" id="bho'+i+'" href="'+(c[5]||"#bh-top")+'"><span><b>'+hl(c[0],qq)+'</b><em>'+(c[2]===1?(EN?"TSE":"بورس"):(EN?"IFB":"فرابورس"))+'</em></span><span class="px">'+fmt(c[3])+'</span><span class="nm">'+hl(c[1],qq)+'</span><span class="c '+cls+'" dir="ltr">'+ch+"</span></a>";}});
 box.innerHTML=h;box.hidden=false;q.setAttribute("aria-expanded","true");}}
function mv(d){{const it=box.querySelectorAll(".bh-ri");if(!it.length)return;if(act>=0)it[act].classList.remove("act");act=(act+d+it.length)%it.length;it[act].classList.add("act");it[act].scrollIntoView({{block:"nearest"}});q.setAttribute("aria-activedescendant","bho"+act);}}
q.addEventListener("input",run);q.addEventListener("focus",run);
q.addEventListener("keydown",e=>{{if(e.key==="ArrowDown"){{e.preventDefault();mv(1)}}else if(e.key==="ArrowUp"){{e.preventDefault();mv(-1)}}else if(e.key==="Enter"&&act>=0){{e.preventDefault();box.querySelectorAll(".bh-ri")[act].click()}}else if(e.key==="Escape"){{box.hidden=true;q.setAttribute("aria-expanded","false")}}}});
document.addEventListener("click",e=>{{if(!document.getElementById("bhq").contains(e.target)){{box.hidden=true;q.setAttribute("aria-expanded","false")}}}});
}}
    </script>
    <script src="bourse-live.js?v=20261229" defer></script>"""


CSS = """
.bh{color:#090909}
.bh a{color:inherit;text-decoration:none}
.bh-head{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:flex-end;gap:14px;padding:8px 0 10px;border-bottom:2px solid #090909}
.bh h1{margin:0;font-size:2rem;font-weight:900;line-height:1.3}
.bh-sub{margin:4px 0 0;color:#5C5248;font-size:.92rem}
.bh-q{position:relative;width:min(440px,100%)}
.bh-q label{display:block;font-size:.78rem;font-weight:800;color:#5C5248;margin-bottom:5px}
.bh-qb{display:flex;align-items:center;gap:8px;background:#fff;border:2px solid #090909;border-radius:8px;padding:0 12px;height:50px}
.bh-qb svg{width:20px;height:20px;color:#5C5248;flex:none}
.bh-qb input{flex:1;min-width:0;border:0;outline:0;font:inherit;font-size:16px;background:transparent;color:#090909}
.bh-qb:focus-within{box-shadow:0 0 0 3px #FFD000}
.bh-res{position:absolute;top:100%;inset-inline:0;margin-top:6px;background:#fff;border:1px solid #cdbfae;border-radius:8px;box-shadow:0 12px 28px rgba(0,0,0,.18);z-index:20;max-height:420px;overflow-y:auto}
.bh-rh{font-size:.78rem;color:#5C5248;padding:8px 12px;border-bottom:1px solid #f0e7dc;position:sticky;top:0;background:#fff}
.bh-re{padding:14px 12px;font-size:.88rem;color:#5C5248}
.bh-ri{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:2px 10px;padding:9px 12px;border-bottom:1px solid #f4ede4;min-height:48px}
.bh-ri:hover,.bh-ri.act{background:#FBF6EF}
.bh-ri b{font-weight:900} .bh-ri mark{background:#FFE98A;color:inherit;border-radius:2px}
.bh-ri em{font-style:normal;font-size:.68rem;border:1px solid #cdbfae;border-radius:4px;padding:0 5px;margin-inline-start:6px;color:#5C5248}
.bh-ri .nm{font-size:.78rem;color:#5C5248} .bh-ri .px{text-align:end;font-weight:700;font-size:.85rem} .bh-ri .c{text-align:end;font-size:.78rem}
.bh-stamp{display:inline-block;margin:10px 0 0;font-size:.76rem;line-height:1.9;color:#5C5248;background:#FBF6EF;border:1px solid #E2D5C5;border-radius:999px;padding:5px 11px}
.bh-stamp .bh-sd{font-weight:800;color:#090909}
.bh-late{display:inline-block;margin-inline-start:6px;background:#090909;color:#FFD000;border-radius:999px;padding:0 9px;font-size:.72rem;font-weight:900}
.bh-late[hidden]{display:none}
@media (max-width:600px){.bh-stamp{border-radius:12px}.bh-stamp .bh-sep{display:none}.bh-stamp>span{display:block}}
.bh-intro{margin-top:16px;background:#fff;border:1px solid #E2D5C5;border-radius:8px;padding:16px 18px}
.bh-intro h2,.bh-sec>h2{margin:0 0 8px;font-size:1.25rem;font-weight:900}
.bh-intro p{margin:0 0 10px;line-height:1.95;max-width:820px}
.bh-facts{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}
.bh-facts div{border-top:3px solid #FFD000;padding-top:6px} .bh-facts b{display:block;font-size:1.35rem;font-weight:900} .bh-facts span{font-size:.76rem;color:#5C5248}
.bh-sub-nav{display:flex;gap:8px;overflow-x:auto;padding:14px 0 4px}
.bh-sub-nav a{flex:none;font-size:.85rem;font-weight:800;padding:8px 14px;border-radius:999px;border:1px solid #cdbfae;background:#fff;min-height:40px;display:inline-flex;align-items:center}
.bh-sec{margin-top:26px} .bh-sec>h2{padding-top:8px;border-top:2px solid #090909} .bh-sec>h2 small{font-size:.75rem;font-weight:500;color:#5C5248}
.bh-kpis{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}
.bh-kpi{background:#fff;border:1px solid #E2D5C5;border-radius:8px;padding:12px 14px;display:flex;flex-direction:column;gap:2px}
.bh-kpi .l,.bh-kpi .s{font-size:.78rem;color:#5C5248} .bh-kpi b{font-size:1.5rem;font-weight:900} .bh-kpi.na b{font-size:.95rem;color:#5C5248}
.bh-kpi .ip{text-align:start}
.bh-open{display:inline-block;margin-inline-start:6px;background:#1b7a34;color:#fff;border-radius:999px;padding:0 9px;font-size:.72rem;font-weight:900}
.bh-open[hidden]{display:none}
.bh-bar{display:flex;height:8px;border-radius:4px;overflow:hidden;margin-top:8px} .bh-bar i{display:block}
.bh-grid3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin-top:12px}
.bh-box{background:#fff;border:1px solid #E2D5C5;border-radius:8px;padding:12px 14px} .bh-box h3{margin:0 0 6px;font-size:1rem;font-weight:900}
.bh-lh{display:grid;grid-template-columns:1fr 90px 84px;font-size:.7rem;color:#5C5248;padding-bottom:4px;border-bottom:1px solid #E2D5C5}
.bh-lh span:not(:first-child){text-align:end}
.bh-ml{list-style:none;margin:0;padding:0}
.bh-ml li{display:grid;grid-template-columns:minmax(0,1fr) 90px 84px;align-items:center;padding:8px 0;border-bottom:1px solid #f0e7dc;min-height:44px}
.bh-ml li:last-child{border-bottom:0} .bh-links li{grid-template-columns:1fr}
.bh b{font-weight:900} .bh .nm{display:block;font-size:.72rem;color:#5C5248;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:190px}
.bh .px,.bh .nu{text-align:end;font-weight:700;font-size:.85rem} .bh .c{text-align:end;font-weight:700;font-size:.8rem;display:block}
.bh .up{color:#1b7a34} .bh .dn{color:#C8102E}
.bh-tw{overflow-x:auto;background:#fff;border:1px solid #E2D5C5;border-radius:8px}
.bh table{width:100%;border-collapse:collapse}
.bh th{font-size:.72rem;color:#5C5248;font-weight:500;text-align:start;padding:10px 12px;border-bottom:1px solid #E2D5C5}
.bh td{padding:9px 12px;border-bottom:1px solid #f0e7dc;font-size:.85rem} .bh td.rk{color:#5C5248;width:30px} .bh td .c{text-align:start}
.bh-two{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}
.bh-tl{list-style:none;margin:0;padding:0 18px 0 0;border-inline-start:2px solid #090909;padding-inline-start:18px}
.bh-tl li{position:relative;padding:0 0 12px} .bh-tl li::before{content:"";position:absolute;inset-inline-start:-25px;top:6px;width:12px;height:12px;border-radius:50%;background:#FFD000;border:2px solid #090909}
.bh-tl p{margin:2px 0 0;font-size:.88rem;line-height:1.75;color:#3d3832}
.bh-src{font-size:.72rem;color:#5C5248}
.bh-disc{margin-top:26px;font-size:.8rem;color:#5C5248;border-top:1px solid #E2D5C5;padding-top:12px}
@media (max-width:1020px){.bh-grid3{grid-template-columns:minmax(0,1fr)}}
@media (max-width:760px){.bh-kpis{grid-template-columns:repeat(2,minmax(0,1fr))}.bh-kpi.wide{grid-column:1/-1}.bh-grid3,.bh-two{grid-template-columns:minmax(0,1fr)}.bh h1{font-size:1.7rem}.bh .nm{max-width:150px}}
"""
