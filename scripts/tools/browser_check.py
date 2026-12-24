"""Browser check of the financial tools: every page, Persian and English, at phone, tablet and desktop widths.

    python3 -m http.server 8765 &            # from the repo root
    python3 scripts/tools/browser_check.py   # needs playwright and Chrome

    TOOLS_BASE=https://ditoman.com/ TOOLS_SHOTS=shots python3 scripts/tools/browser_check.py
                                             # the published site; TOOLS_SHOTS keeps pictures of every page (390 and 1440)

Fails on a JavaScript error, sideways scroll, an empty result, or a figure that differs from the expected one.
"""
import asyncio
import json
import os
import pathlib
import re
import sys
import urllib.request

from playwright.async_api import async_playwright

ROOT = pathlib.Path(__file__).resolve().parents[2]
BASE = os.environ.get("TOOLS_BASE", "http://localhost:8765/")
LIVE = BASE.startswith("https://")
SHOTS = os.environ.get("TOOLS_SHOTS")
PAGES = ["tools", "currency-converter", "gold-calculator", "coin-bubble-calculator", "loan-calculator", "deposit-calculator",
         "rent-deposit-calculator", "salary-tax-calculator", "trade-calculator", "number-to-words", "import-cost-calculator",
         "inflation-calculator", "payroll-calculator", "eidi-severance-calculator", "cheque-date-calculator", "installment-calculator",
         "gold-unit-converter", "savings-goal-calculator", "capital-increase-calculator", "treasury-yield-calculator", "remittance-calculator"]
WIDTHS = [(320, 640), (390, 844), (768, 1024), (1440, 900)]
FA = str.maketrans("۰۱۲۳۴۵۶۷۸۹٬٫", "0123456789,.")


def data(path):
    """a data file, from the same place as the pages"""
    if LIVE:
        with urllib.request.urlopen(BASE + path, timeout=30) as r:
            return json.loads(r.read().decode("utf-8"))
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


def rates(d):
    """the figures the checks use, from the price file the page itself received"""
    global USD, G18, COIN, OZ, EUR
    EUR = d["iran"]["eur"]["value_toman"]
    USD, G18, COIN = (d["iran"][k]["value_toman"] for k in ("usd", "gold18_gram", "coin_emami"))
    OZ = d["global"]["gold"]["value"]


rates(data("market/latest.json"))


def n(text):
    """the first number in a result, whatever the digits"""
    m = re.search(r"-?[\d,]+(?:\.\d+)?", text.translate(FA).replace("\u200e", "").replace("−", "-"))
    return float(m.group(0).replace(",", "")) if m else None


async def out(pg, tool, key):
    return (await pg.locator(f'[data-tool="{tool}"] [data-o="{key}"]').first.inner_text()).strip()


async def fill(pg, tool, key, value):
    box = pg.locator(f'[data-tool="{tool}"] [data-k="{key}"]').first
    await box.fill("")
    await box.type(value, delay=5)


async def expect(bad, name, got, want, tol=1.0):
    if got is None or abs(got - want) > tol:
        bad.append(f"{name}: got {got}, expected {want}")


async def checks(pg, page, lang, bad):
    if page == "currency-converter":
        await expect(bad, "1000 USD in tomans", n(await out(pg, "fx", "res")), 1000 * USD)
        await fill(pg, "fx", "fee", "2")
        await expect(bad, "with a 2% fee", n(await out(pg, "fx", "res")), 1000 * USD * 0.98)
        await pg.locator('[data-tool="fx"] [data-swap]').click()
        await expect(bad, "swapped: 1000 tomans in USD", n(await out(pg, "fx", "res")), 1000 / USD * 0.98, 1e-4)
        await fill(pg, "fx", "rate", "0.5")
        await expect(bad, "typed rate", n(await out(pg, "fx", "res")), 1000 * 0.5 * 0.98, 1e-6)
    if page == "gold-calculator":
        g = 5 * G18; w = g * .15; p = (g + w) * .07; v = (w + p) * .10
        await expect(bad, "gold total", n(await out(pg, "gold", "total")), g + w + p + v)
        await pg.locator('[data-tool="gold"] [data-k="carat"]').select_option("24")
        await expect(bad, "24 carat value", n(await out(pg, "gold", "gold")), 5 * G18 * 24 / 18)
        await fill(pg, "gold", "wage", "۰")   # Persian digit typed
        g = 5 * G18 * 24 / 18
        await expect(bad, "no wage", n(await out(pg, "gold", "total")), g + g * .07 + g * .07 * .10)
    if page == "coin-bubble-calculator":
        intr = OZ * USD * 8.133 * 0.9 / 31.1035
        await expect(bad, "coin intrinsic", n(await out(pg, "coin", "intrinsic")), intr)
        await expect(bad, "coin bubble", n(await out(pg, "coin", "bubble")), COIN - intr)
        await pg.locator('[data-tool="coin"] [data-k="type"]').select_option("half")
        await pg.wait_for_timeout(400)
        half = data("market/series/coin_half.json")["data"][-1][1]
        await expect(bad, "half coin bubble", n(await out(pg, "coin", "bubble")), half - intr / 2)
        if not re.search(r"۱۴" if lang == "fa" else r"20\d\d", await out(pg, "coin", "day")): bad.append("no day beside the half coin's price")
    if page == "loan-calculator":
        r = 23 / 1200; pay = 500e6 * r * (1 + r) ** 36 / ((1 + r) ** 36 - 1)
        await expect(bad, "loan instalment", n(await out(pg, "loan", "pay")), pay)
        rows = await pg.locator('[data-tool="loan"] tbody tr').count()
        if rows != 3: bad.append(f"loan table rows {rows}")
        await pg.locator('[data-tool="loan"] input[value="year"]').check(force=True)
        await fill(pg, "loan", "term", "3")
        await expect(bad, "loan 3 years", n(await out(pg, "loan", "pay")), pay)
    if page == "deposit-calculator":
        await expect(bad, "deposit monthly", n(await out(pg, "dep", "monthly")), 100e6 * 0.20 / 12)
        await pg.locator('[data-tool="dep"] input[value="compound"]').check(force=True)
        await expect(bad, "deposit compound", n(await out(pg, "dep", "final")), 100e6 * (1 + 0.2 / 12) ** 12)
        await fill(pg, "dep", "infl", "40")
        await expect(bad, "deposit real", n(await out(pg, "dep", "real")), ((1 + 0.2 / 12) ** 12 / 1.4 - 1) * 100, 0.06)
    if page == "rent-deposit-calculator":
        await expect(bad, "new rent", n(await out(pg, "rent", "main")), 20e6 + 200e6 * 0.03)
        await pg.locator('[data-tool="rent"] input[value="rent"]').check(force=True)
        await expect(bad, "new deposit", n(await out(pg, "rent", "main")), 500e6 + 10e6 / 0.03)
        await expect(bad, "full deposit", n(await out(pg, "rent", "fullDep")), 500e6 + 20e6 / 0.03)
    if page == "salary-tax-calculator":
        await expect(bad, "tax on 90m", n(await out(pg, "tax", "tax")), 5.5e6)
        await fill(pg, "tax", "income", "150000000")
        await expect(bad, "tax on 150m", n(await out(pg, "tax", "tax")), 19e6)
        await expect(bad, "net", n(await out(pg, "tax", "net")), 131e6)
    if page == "trade-calculator":
        await expect(bad, "average", n(await out(pg, "avg", "avg")), (280000 * 500 + 295000 * 300) / 800)
        await pg.locator('[data-tool="avg"] [data-add]').click()
        row = pg.locator('[data-tool="avg"] [data-row]').nth(2)
        await row.locator("[data-rp]").type("300000"); await row.locator("[data-rx]").type("200")
        await expect(bad, "average of three", n(await out(pg, "avg", "avg")), (280000 * 500 + 295000 * 300 + 300000 * 200) / 1000)
        await expect(bad, "p/l net", n(await out(pg, "pl", "net")), 300e6 - 280e6 - 280e6 * .0025 - 300e6 * .0025)
        await expect(bad, "position size", n(await out(pg, "risk", "qty")), 1e9 * .01 / 2500)
        await expect(bad, "recovery", n(await out(pg, "risk", "need")), 25, 0.01)
    if page == "number-to-words":
        got = await out(pg, "words", "fa")
        if got != "بیست و پنج میلیون و سی و شش هزار و نهصد تومان": bad.append("words: " + got)
        await pg.locator('[data-tool="words"] input[value="rial"]').check(force=True)
        if "ریال" not in await out(pg, "words", "fa"): bad.append("words rial")
    if page == "import-cost-calculator":
        cif = 10 * 1000 + 1500 + 100; cv = cif * USD
        want = cif * USD + cv * .15 + cv * 1.15 * .10 + 50e6
        await expect(bad, "landed cost", n(await out(pg, "imp", "total")), want, 2)
        await expect(bad, "per unit", n(await out(pg, "imp", "perUnit")), want / 1000, 1)
    if page == "inflation-calculator":
        cpi = json.loads((ROOT / "data/cpi-iran.json").read_text(encoding="utf-8"))
        await expect(bad, "100m of 1400 now", n(await out(pg, "infl", "value")), 100e6 * cpi["m"][cpi["last"]] / 100)
        await pg.locator('[data-tool="infl"] [data-k="at"]').select_option("1403-08"); await pg.locator('[data-tool="infl"] [data-k="to"]').select_option("1405-08")
        await expect(bad, "month to month", n(await out(pg, "infl", "times")), round(cpi["m"]["1405-08"] / cpi["m"]["1403-08"], 2), 0.001)
        await expect(bad, "yearly", n(await out(pg, "infl", "yearly")), ((cpi["m"]["1405-08"] / cpi["m"]["1403-08"]) ** 0.5 - 1) * 100, 0.06)
    if page == "payroll-calculator":
        await expect(bad, "net pay", n(await out(pg, "pay", "net")), 22325550 * 0.93)
        await pg.locator('[data-tool="pay"] input[value="yes"]').check(force=True); await fill(pg, "pay", "children", "2"); await fill(pg, "pay", "overtime", "20")
        extra = 20 * 17125550 / 30 / 7.33 * 1.4
        await expect(bad, "married, two children, overtime", n(await out(pg, "pay", "net")), (22825550 + extra) * 0.93 + 2 * 1662555)
        await fill(pg, "pay", "base", "10000000")
        if not await out(pg, "pay", "low"): bad.append("no warning below the minimum wage")
    if page == "eidi-severance-calculator":
        await expect(bad, "bonus and severance", n(await out(pg, "eidi", "total")), 33251100 + 16625550)
        await fill(pg, "eidi", "wage", "60000000")
        await expect(bad, "ceiling", n(await out(pg, "eidi", "bonus")), 49876650)
        await expect(bad, "taxable", n(await out(pg, "eidi", "taxable")), 9876650)
    if page == "cheque-date-calculator":
        await expect(bad, "days to the average", n(await out(pg, "ras", "days")), 87, 0)
        await pg.locator('[data-tool="ras"] [data-add]').click()
        row = pg.locator('[data-tool="ras"] [data-row]').nth(3)
        await row.locator("[data-ra]").type("450000000"); await row.locator("[data-rd]").type("1410/01/01")
        await fill(pg, "ras", "base", "1409/12/29")
        if not re.search(r"۱۴۰" if lang == "fa" else r"20[23]\d", await out(pg, "ras", "day")): bad.append("average date: " + await out(pg, "ras", "day"))
        await row.locator("[data-rd]").fill("1405/12/30")
        if not await out(pg, "ras", "note"): bad.append("a day that does not exist passes")
    if page == "installment-calculator":
        lo, hi = 1e-9, 1.0
        for _ in range(200):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if 7e6 * (1 - (1 + m) ** -12) / m > 60e6 else (lo, m)
        await expect(bad, "real yearly rate", n(await out(pg, "inst", "yearly")), ((1 + lo) ** 12 - 1) * 100, 0.06)
        await expect(bad, "extra", n(await out(pg, "inst", "extra")), 24e6)
    if page == "gold-unit-converter":
        await expect(bad, "a mesghal", n(await out(pg, "gunit", "value")), 4.6083 * G18)
        await expect(bad, "quote", n(await out(pg, "quote", "g18")), G18, 1)
        await fill(pg, "quote", "q", "۱۰۰۰۰۰۰۰۰")
        await expect(bad, "typed quote", n(await out(pg, "quote", "g18")), 1e8 / 4.331802)
    if page == "savings-goal-calculator":
        have, price, m, months = 3e8, 1e9, 25e6, 0
        while have < price:
            have = have * 1.25 ** (1 / 12) + m; price *= 1.35 ** (1 / 12); months += 1
            if months % 12 == 0: m *= 1.3
        await expect(bad, "price by then", n(await out(pg, "goal", "then")), price, 2)
        await fill(pg, "goal", "monthly", "0"); await fill(pg, "goal", "have", "1000")
        if (await out(pg, "goal", "time")) not in ("نمی‌رسید", "Out of reach"): bad.append("goal out of reach: " + await out(pg, "goal", "time"))
    if page == "capital-increase-calculator":
        await expect(bad, "theoretical price", n(await out(pg, "cap", "after")), 266.7, 0.05)
        await expect(bad, "right", n(await out(pg, "cap", "right")), 166.7, 0.05)
        await fill(pg, "cap", "cash", "0"); await fill(pg, "cap", "bonus", "50")
        await expect(bad, "bonus shares", n(await out(pg, "cap", "after")), 400, 0.05)
    if page == "treasury-yield-calculator":
        await expect(bad, "yield", n(await out(pg, "ytm", "yearly")), (1.25 ** (365 / 300) - 1) * 100, 0.01)
        await fill(pg, "ytm", "mat", "1390/01/01")
        if not await out(pg, "ytm", "note"): bad.append("a maturity in the past passes")
    if page == "remittance-calculator":
        a, b = round(EUR * 0.985 / 10) * 10, round(EUR * 0.995 / 10) * 10
        await expect(bad, "offer one", n(await out(pg, "remit", "gotA")), 1000 * a, 10001)
        await expect(bad, "offer two", n(await out(pg, "remit", "gotB")), 985 * b, 10001)
        await fill(pg, "remit", "rateA", "300000"); await fill(pg, "remit", "rateB", "299000"); await fill(pg, "remit", "fixB", "0")
        await expect(bad, "typed offers", n(await out(pg, "remit", "gotA")), 300e6)


async def main():
    bad_all, seen = [], 0
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        for page in PAGES:
            for lang in ("fa", "en"):
                for w, h in WIDTHS:
                    ctx = await b.new_context(viewport={"width": w, "height": h})
                    pg = await ctx.new_page()
                    bad, errs = [], []
                    pg.on("pageerror", lambda e: errs.append(str(e)))
                    pg.on("console", lambda m: errs.append(m.text) if m.type == "error" and "Failed to load resource" not in m.text else None)
                    await pg.route("**/*", lambda r: r.continue_() if r.request.url.startswith(BASE) else r.abort())
                    got = []
                    pg.on("response", lambda r: got.append(r) if "/market/latest.json" in r.url else None)
                    answer = await pg.goto(BASE + page + (".en.html" if lang == "en" else ".html"), wait_until="load")
                    if not answer or answer.status != 200:
                        seen += 1; bad_all.append(f"{page} [{lang} {w}] HTTP {answer.status if answer else 'no answer'}"); await ctx.close(); continue
                    await pg.wait_for_timeout(2000 if LIVE else 700)
                    try:
                        if got: rates(json.loads(await got[-1].text()))
                    except Exception:   # the body is gone from the browser's memory: the file read at the start is used
                        pass
                    over = await pg.evaluate("document.documentElement.scrollWidth - document.documentElement.clientWidth")
                    if over > 1: bad.append(f"sideways scroll of {over}px")
                    out_of_box = await pg.evaluate("""[...document.querySelectorAll('.ft-res dd, .ft-res dt, .ft-big')].filter(e => {
                        const b = e.closest('.ft-res').getBoundingClientRect(), r = e.getBoundingClientRect();
                        return e.offsetParent && (r.left < b.left + 8 || r.right > b.right - 8 || e.scrollWidth > e.clientWidth + 1) }).map(e => e.textContent.slice(0, 30))""")
                    if out_of_box: bad.append("figure outside its card: " + "; ".join(out_of_box[:3]))
                    double = await pg.evaluate("[...document.querySelectorAll('.ft-in input, .ft-in select')].filter(e => parseFloat(getComputedStyle(e).borderTopWidth)).length")
                    if double: bad.append(f"{double} field(s) with a second border")
                    empty = await pg.evaluate("[...document.querySelectorAll('.ft-big')].filter(e => e.textContent.trim() === '—' || !e.textContent.trim()).length")
                    if empty: bad.append(f"{empty} empty main result(s)")
                    fa_left = await pg.evaluate("[...document.querySelectorAll('main *')].filter(e => e.children.length === 0 && e.offsetParent && /[\\u0600-\\u06FF]/.test(e.textContent) && !e.closest('[data-o]')).map(e => e.textContent.slice(0, 40))")
                    if lang == "en" and fa_left: bad.append("Persian text on the English page: " + "; ".join(fa_left[:4]))
                    stamps = await pg.evaluate("[...document.querySelectorAll('[data-rates-stamp]')].map(e => e.textContent)")
                    for x in stamps:   # the day is always there, not only a clock time
                        if not re.search(r"۱۴\d\d" if lang == "fa" else r"\d{1,2} [A-Z][a-z]{2} 20\d\d", x): bad.append("no date in the rates line: " + x[:60])
                    if SHOTS and w in (390, 1440):
                        pathlib.Path(SHOTS).mkdir(exist_ok=True)
                        await pg.screenshot(path=f"{SHOTS}/{page}-{lang}-{w}.jpg", type="jpeg", quality=70, full_page=w == 390)
                    if w == 390: await checks(pg, page, lang, bad)
                    bad += ["JS: " + e for e in errs]
                    seen += 1
                    for x in bad: bad_all.append(f"{page} [{lang} {w}] {x}")
                    await ctx.close()
        await b.close()
    for x in bad_all: print("FAIL", x)
    print(f"{seen} page views checked; {len(bad_all)} problem(s)")
    sys.exit(1 if bad_all else 0)

asyncio.run(main())
