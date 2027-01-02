"""Financial tools (ابزارهای مالی) — tools.html, twenty calculator pages and their English twins.

The first ten are here; the second ten (25 Dec 2026) are in build_tools_more.py, with a note on what to renew every spring.

    python3 scripts/build_tools.py            # live pages + English twins
    python3 scripts/build_tools.py --draft    # same pages, noindex

Every page is written through build_front.shell (the site's header, menu and footer) and its English twin
through build_en_pages.make_en, like scripts/build_services.py. The calculators themselves are in tools.js
(checked by scripts/tools/test_tools.js) and their look in tools.css; both are loaded only by these pages.
Rates are read in the browser from market/latest.json and market/series/*.json, so the pages need no rebuild
when prices change. Rebuild only when the text, a formula or a legal figure changes:

  - VAT on gold (10% in 1405), seller's profit ceiling (7%): the gold page defaults below.
  - Salary tax brackets: TAX_1405 in tools.js and the list on the salary-tax page (budget law of each year).
  - Customary rent conversion (30,000 tomans a month per million of deposit): the rent page default.

The committed pages are not this script's raw output: they are the pages after the site build (canonical,
hreflang, structured data, Persian-only packing, cross-links), because the pre-publication QA compares every
changed page with what the build exports. After rerunning this script, run the chain in scripts/preflight/build.sh
in a scratch checkout and commit the 42 pages it leaves.

Added 23 Dec 2026 on the manager's instruction (a FREEZE exception, see coordination/CHANGELOG.md).
"""
import html
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import build_front as F  # noqa: E402
F.LIVE = "--draft" not in sys.argv
import build_en_pages as E  # noqa: E402
import build_tools_more as M  # noqa: E402
import tool_icons as I  # noqa: E402

t = F.t
V = "20261225a"   # version of tools.js and tools.css in the page addresses
V_HUB = "20261225s"   # version of tools-hub.js and tools-hub.css (tools.html only)
HUB = "tools.html"
HUB_TITLE = ("ابزارهای مالی؛ ماشین‌حساب طلا، ارز، وام، حقوق و تورم | دیتومان", "Iran Finance Calculators: Gold, Loans, Pay, Inflation | Ditoman")
TOMAN, PCT = ("تومان", "tomans"), ("٪", "%")


# ---------- pieces of a calculator ----------
def num(key, label, value="", unit=None, hint=None, more=""):
    u = "<em>" + t(*unit) + "</em>" if unit else ""
    h = '<small class="ft-h">' + t(*hint) + "</small>" if hint else ""
    return ('<label class="ft-f"' + more + '><span class="ft-l">' + t(*label) + '</span><span class="ft-in">'
            '<input class="ft-n" data-k="' + key + '" inputmode="decimal" autocomplete="off" value="' + value + '" />' + u + "</span>" + h + "</label>")


def sel(key, label, options, default, hint=None):
    h = '<small class="ft-h">' + t(*hint) + "</small>" if hint else ""
    return ('<label class="ft-f"><span class="ft-l">' + t(*label) + '</span><span class="ft-in">'
            '<select data-k="' + key + '" data-set="' + options + '" data-def="' + default + '"></select></span>' + h + "</label>")


def seg(key, name, options, default):
    return '<div class="ft-seg" role="radiogroup">' + "".join(
        '<label><input type="radio" name="' + name + '" data-k="' + key + '" value="' + v + '"' + (" checked" if v == default else "") + ' /><span class="ft-p">' + t(fa, en) + "</span></label>"
        for v, fa, en in options) + "</div>"


def row2(*fields):
    return '<div class="ft-2">' + "".join(fields) + "</div>"


def row2w(*fields):
    """two long amounts side by side; one under the other on phones where the English page has no room for them"""
    return '<div class="ft-2 ft-w">' + "".join(fields) + "</div>"


def row3(*fields):
    return '<div class="ft-3">' + "".join(fields) + "</div>"


def result(label, big, rows, hum=None, tail="", text=False):
    out = '<div class="ft-res" aria-live="polite"><p class="ft-res-l">' + (label if isinstance(label, str) else t(*label)) + "</p>"
    out += '<p class="ft-big' + (" ft-text" if text else "") + '" data-o="' + big + '">—</p>'
    if hum:
        out += '<p class="ft-hum" data-o="' + hum + '"></p>'
    out += '<dl class="ft-rows">' + "".join(
        "<div" + (r[3] if len(r) > 3 else "") + "><dt>" + t(r[1], r[2]) + '</dt><dd data-o="' + r[0] + '">—</dd></div>' for r in rows) + "</dl>"
    return out + tail + "</div>"


def tool(key, form, res, after="", title=None):
    head = '<h2 class="ft-sub">' + t(*title) + "</h2>" if title else ""
    return '<div data-tool="' + key + '"><section class="ft-app"><div class="ft-form">' + head + form + "</div>" + res + "</section>" + after + "</div>"


def table(cap, heads, key):
    return ('<h2 class="ft-cap">' + t(*cap) + '</h2><div class="ft-tbw"><table class="ft-tb"><thead><tr>' + "".join("<th>" + t(*h) + "</th>" for h in heads)
            + '</tr></thead><tbody data-o="' + key + '"></tbody></table></div>')


STAMP = '<p class="ft-stamp" data-rates-stamp></p>'
RATE_HINT = ("با نرخ روز پر می‌شود؛ می‌توانید عوضش کنید.", "Filled in with today's rate; you can change it.")


def how(parts, learn=""):
    out = []
    for p in parts:
        kind = p[0]
        if kind == "h2":
            out.append("<h2>" + t(p[1], p[2]) + "</h2>")
        elif kind == "h3":
            out.append("<h3>" + t(p[1], p[2]) + "</h3>")
        elif kind == "p":
            out.append("<p>" + t(p[1], p[2]) + "</p>")
        elif kind == "fx":
            out.append('<div class="ft-fx">' + t(p[1], p[2]) + "</div>")   # a div: build_links.py adds its cross-links to <p> only
        elif kind == "ul":
            out.append("<ul>" + "".join("<li>" + t(fa, en) + "</li>" for fa, en in p[1]) + "</ul>")
    return '<div class="ft-how">' + "".join(out) + learn + "</div>"


# The lesson that explains the idea behind a calculator (2 Jan 2027): one line at the end of the text, no new element.
LESSON = {
    12: ("چرا پول ما هر سال قدرت خریدش را از دست می‌دهد؟", "Why does money lose its buying power?"),
    15: ("چرا فرستادن پول به یک کشور دیگر هنوز سخت و گران است؟", "Why is sending money abroad still slow and expensive?"),
    18: ("طلا، دلار یا بیت‌کوین؛ فرقشان برای پس‌انداز چیست؟", "Gold, dollars or Bitcoin: how do they differ for saving?"),
    19: ("خرید امروز، پرداخت فردا؛ فرصت یا تله‌ی بدهی؟", "Buy today, pay tomorrow: opportunity or debt trap?"),
    22: ("پول ماهانه‌ام کجا می‌رود؟", "Where does my monthly money go?"),
    23: ("چقدر پول باید همیشه در دسترس باشد؟", "How much money should always be within reach?"),
    24: ("سود بانکی چطور حساب می‌شود؟", "How is bank interest calculated?"),
    25: ("نرخ ارز از کجا می‌آید؟", "Where does an exchange rate come from?"),
    38: ("خرید پله‌ای: آیا تقسیم خرید در زمان کمکی می‌کند؟", "Buying in steps: does spreading a purchase over time help?"),
    40: ("سهام، اوراق و صندوق به زبان ساده", "Stocks, bonds and funds, in plain words"),
    49: ("هزینه‌های پنهان: کارمزد، اسپرد و لغزش قیمت", "Hidden costs: fees, spread and slippage"),
    64: ("چرا شرکت سودده برای پرداخت کرایه پول ندارد؟", "Profit vs cash flow: why cash runs short"),
    69: ("چقدر به یک تأمین‌کننده وابسته‌ایم؟", "Supplier dependence: the risk of one source"),
    74: ("چطور میانگین بالا می‌رود و حقوق بیشتر افراد ثابت می‌ماند؟", "Mean vs median: reading average pay"),
    75: ("چرا تورم من با تورم دیگری فرق دارد؟", "Personal inflation: why mine differs"),
    77: ("هزینه‌ی فرصت یک واگن باری چقدر است؟", "Opportunity cost, with a freight wagon"),
}
LEARN = {
    "currency-converter": (25, 49), "gold-calculator": (18, 49), "gold-unit-converter": (18,), "coin-bubble-calculator": (18,),
    "loan-calculator": (19, 24), "deposit-calculator": (24, 12), "rent-deposit-calculator": (77, 24), "installment-calculator": (19, 64),
    "savings-goal-calculator": (23, 12), "inflation-calculator": (75, 12), "salary-tax-calculator": (22, 74), "payroll-calculator": (22, 74),
    "eidi-severance-calculator": (23, 22), "trade-calculator": (49, 38), "capital-increase-calculator": (40,), "treasury-yield-calculator": (40, 24),
    "remittance-calculator": (15, 49), "import-cost-calculator": (25, 69), "cheque-date-calculator": (64,),
}


def learn_line(slug):
    """Kept as text of its own: links to lesson pages that exist in Persian and English."""
    ns = LEARN.get(slug, ())
    if not ns:
        return ""
    a = lambda i, k, q: q[0] + '<a href="lesson%02d.html">' % i + LESSON[i][k] + "</a>" + q[1]   # build of the English twin turns the address into .en.html
    fa = ("درس کوتاه درباره‌ی همین موضوع: " if len(ns) == 1 else "دو درس کوتاه درباره‌ی همین موضوع: ") + " و ".join(a(i, 0, "«»") for i in ns)
    en = ("A short lesson on this: " if len(ns) == 1 else "Two short lessons on this: ") + " and ".join(a(i, 1, "“”") for i in ns)
    return '<p class="ft-learn">' + t(fa, en) + "</p>"


NOTE = ("<b>این ابزار ماشین‌حساب است، نه توصیه‌ی مالی.</b> عددها برآوردند و تصمیم با خود شماست. محاسبه در مرورگر خودتان انجام می‌شود و دیتومان هیچ عددی را که وارد می‌کنید ذخیره یا ارسال نمی‌کند.",
        "<b>This is a calculator, not financial advice.</b> The figures are estimates and the decision is yours. Everything is calculated in your own browser; Ditoman does not store or send anything you type.")


# ---------- the ten calculators ----------
def app_fx():
    form = (num("amount", ("مبلغ", "Amount"), "1000")
            + sel("from", ("از", "From"), "unit", "USD")
            + '<button type="button" class="ft-btn ft-swap" data-swap>' + t("جابه‌جا کن", "Swap") + "</button>"
            + sel("to", ("به", "To"), "unit", "IRT")
            + row2(num("rate", ("نرخ تبدیل", "Exchange rate"), "", hint=("با نرخ روز پر می‌شود. اگر صرافی شما نرخ دیگری می‌دهد، همان را بنویسید.", "Filled in with today's rate. If your exchange shop quotes another rate, type that.")),
                   num("fee", ("کارمزد صرافی یا حواله", "Exchange or transfer fee"), "0", PCT)))
    tail = ('<p class="ft-word" data-o="line"></p><p class="ft-word" data-o="day"></p><p class="ft-res-l" style="margin-top:16px">' + t("همین مبلغ به واحدهای دیگر", "The same amount in other units")
            + '</p><dl class="ft-rows" data-o="all"></dl>')
    return tool("fx", form, result(("مبلغ دریافتی", "You get"), "res", [("feeAmt", "کارمزد کسرشده", "Fee deducted")], "resH", tail)) + STAMP


def app_gold():
    form = (row2(num("w", ("وزن", "Weight"), "5", ("گرم", "g")), sel("carat", ("عیار", "Carat"), "carat", "18"))
            + num("p18", ("قیمت هر گرم طلای ۱۸ عیار", "Price of one gram of 18k gold"), "", TOMAN, RATE_HINT)
            + row3(num("wage", ("اجرت ساخت", "Making charge"), "15", PCT), num("profit", ("سود فروشنده", "Seller's profit"), "7", PCT),
                   num("vat", ("مالیات بر ارزش افزوده", "VAT"), "10", PCT))
            + '<p class="ft-h" style="margin:-6px 0 14px">' + t("اجرت معمولاً بین ۵ تا ۲۵ درصد است و روی فاکتور نوشته می‌شود. طلای دست‌دوم و آب‌شده اجرت ندارد: اجرت را صفر بگذارید.",
                                                             "The making charge is usually 5% to 25% and is written on the invoice. Second-hand and melted gold has none: set it to zero.") + "</p>")
    rows = [("gold", "ارزش طلا", "Gold value"), ("wage", "اجرت ساخت", "Making charge"), ("profit", "سود فروشنده", "Seller's profit"),
            ("vat", "مالیات بر ارزش افزوده", "VAT"), ("perGram", "تمام‌شده‌ی هر گرم", "Cost per gram"),
            ("extra", "پرداختی بالاتر از ارزش طلا", "Paid above the gold value"), ("over", "همان، به درصد", "The same, in per cent")]
    tail = ('<p class="ft-res-l" style="margin-top:16px">' + t("اگر همین امروز بفروشید", "If you sold it back today") + '</p><dl class="ft-rows">'
            "<div><dt>" + t("طلافروش حدوداً می‌پردازد", "The shop pays roughly") + '</dt><dd data-o="resale">—</dd></div>'
            "<div><dt>" + t("هر گرم ۱۸ عیار بر پایه‌ی اونس جهانی و دلار آزاد", "18k gram implied by the world ounce and open-market dollar") + '</dt><dd data-o="world">—</dd></div>'
            "<div><dt>" + t("فاصله‌ی بازار داخلی با این عدد", "Local market against that figure") + '</dt><dd data-o="prem">—</dd></div></dl>')
    return tool("gold", form, result(("قیمت نهایی خرید", "Final purchase price"), "total", rows, "totalH", tail)) + STAMP


def app_coin():
    form = (sel("type", ("نوع سکه", "Coin"), "coin", "emami")
            + '<p class="ft-h" data-bahar-note hidden style="margin:-6px 0 14px">' + t("دیتومان فعلاً نرخ روز سکه‌ی بهار آزادی را ثبت نمی‌کند؛ قیمت بازار آن را خودتان وارد کنید.",
                                                                                       "Ditoman does not record the Bahar Azadi coin's daily price yet; enter its market price yourself.") + "</p>"
            + row2(num("oz", ("اونس جهانی طلا", "World gold ounce"), "", ("دلار", "USD")), num("usd", ("دلار بازار آزاد", "Open-market dollar"), "", TOMAN))
            + num("market", ("قیمت سکه در بازار", "The coin's market price"), "", TOMAN, RATE_HINT)
            + '<p class="ft-h ft-day" data-o="day"></p>'
            + num("mint", ("حق ضرب (اختیاری)", "Minting charge (optional)"), "0", TOMAN,
                  ("برخی فعالان بازار مبلغی برای هزینه‌ی ضرب به ارزش طلا اضافه می‌کنند. اگر نمی‌دانید، صفر بماند.", "Some traders add a sum for minting to the gold value. If unsure, leave it at zero.")))
    rows = [("bubblePct", "حباب، به درصدِ ارزش ذاتی", "Premium, as % of intrinsic value"), ("intrinsic", "ارزش ذاتی", "Intrinsic value"), ("marketOut", "قیمت بازار", "Market price"),
            ("implied", "دلارِ سکه", "Dollar rate implied by the coin"), ("weight", "وزن سکه", "Coin weight"), ("pure", "طلای خالص", "Pure gold")]
    return tool("coin", form, result(("حباب سکه", "Coin premium (bubble)"), "bubble", rows, "bubbleH", '<p class="ft-word" data-o="word"></p>')) + STAMP


def app_loan():
    form = (num("P", ("مبلغ وام", "Loan amount"), "500,000,000", TOMAN)
            + row2(num("rate", ("نرخ سود سالانه", "Annual rate"), "23", PCT), num("term", ("مدت بازپرداخت", "Term"), "36"))
            + seg("unit", "loan-unit", [("month", "ماه", "Months"), ("year", "سال", "Years")], "month")
            + '<p class="ft-h" style="margin:-6px 0 14px">' + t("نرخ را از بانک یا قرارداد خود بگیرید. وام قرض‌الحسنه معمولاً ۴ درصد کارمزد دارد.", "Take the rate from your bank or contract. Qard al-hasan (interest-free) loans usually carry a 4% fee.") + "</p>")
    rows = [("total", "جمع بازپرداخت", "Total repaid"), ("interest", "جمع سود", "Total interest"), ("ratio", "سود نسبت به اصل وام", "Interest as a share of the loan"),
            ("firstI", "سهم سود در قسط اول", "Interest in the first instalment"), ("firstP", "سهم اصل در قسط اول", "Principal in the first instalment")]
    after = table(("جدول سال‌به‌سال (تومان)", "Year by year (tomans)"),
                  [("سال", "Year"), ("اصل پرداخت‌شده", "Principal paid"), ("سود پرداخت‌شده", "Interest paid"), ("مانده‌ی بدهی", "Balance left")], "table")
    return tool("loan", form, result(("قسط ماهانه", "Monthly instalment"), "pay", rows, "payH"), after)


def app_dep():
    form = (num("P", ("مبلغ سپرده", "Deposit"), "100,000,000", TOMAN)
            + row2(num("rate", ("نرخ سود سالانه", "Annual rate"), "20", PCT), num("n", ("مدت", "Term"), "12", ("ماه", "months")))
            + seg("mode", "dep-mode", [("payout", "سود هر ماه برداشت می‌شود", "Interest paid out monthly"), ("compound", "سود روی سپرده می‌ماند (مرکب)", "Interest stays in (compound)")], "payout")
            + num("infl", ("تورم سالانه‌ی مورد انتظار (اختیاری)", "Expected annual inflation (optional)"), "", PCT,
                  ("اگر پر کنید، قدرت خرید پولتان در پایان دوره هم حساب می‌شود. نرخ سود را از بانک خود بپرسید.", "If filled in, the buying power of your money at the end is worked out too. Ask your bank for the rate.")))
    rows = [("profit", "جمع سود دوره", "Total interest"), ("final", "اصل و سود در پایان", "Deposit plus interest at the end"), ("eff", "نرخ مؤثر سالانه", "Effective annual rate"),
            ("real", "بازده واقعی پس از تورم", "Real return after inflation", " data-real hidden"), ("realValue", "ارزش پایان دوره به پول امروز", "End value in today's money", " data-real hidden")]
    return tool("dep", form, result(("سود هر ماه", "Interest each month"), "monthly", rows, "monthlyH"))


def app_rent():
    form = (row2w(num("dep", ("رهن (ودیعه) فعلی", "Current deposit"), "500,000,000", TOMAN), num("rent", ("اجاره‌ی ماهانه‌ی فعلی", "Current monthly rent"), "20,000,000", TOMAN))
            + num("perM", ("نرخ تبدیل: اجاره‌ی ماهانه برای هر یک میلیون تومان رهن", "Conversion rate: monthly rent for each million tomans of deposit"), "30,000", TOMAN,
                  ("عرف بازار ۳۰ هزار تومان است (ماهی ۳ درصد). در برخی محله‌ها ۳۵ هزار تومان و بیشتر هم توافق می‌شود.", "Market custom is 30,000 tomans (3% a month). Some neighbourhoods agree 35,000 or more."))
            + seg("mode", "rent-mode", [("dep", "رهن را تغییر می‌دهم", "I change the deposit"), ("rent", "اجاره را تغییر می‌دهم", "I change the rent")], "dep")
            + num("tDep", ("رهن جدید", "New deposit"), "300,000,000", TOMAN, more=" data-m-dep")
            + num("tRent", ("اجاره‌ی ماهانه‌ی جدید", "New monthly rent"), "10,000,000", TOMAN, more=" data-m-rent hidden"))
    label = "<span data-m-dep>" + t("اجاره‌ی ماهانه‌ی جدید", "New monthly rent") + "</span><span data-m-rent hidden>" + t("رهن جدید", "New deposit") + "</span>"
    rows = [("fullDep", "رهن کامل (بدون اجاره)", "Full deposit (no rent)"), ("fullRent", "اجاره‌ی کامل (بدون رهن)", "Full rent (no deposit)"), ("ratePct", "نرخ تبدیل ماهانه", "Monthly conversion rate")]
    return tool("rent", form, result(label, "main", rows, "mainH", '<p class="ft-word" data-o="note"></p>'))


def app_tax():
    form = num("income", ("حقوق و مزایای مشمول مالیات در یک ماه", "Taxable salary and benefits for one month"), "90,000,000", TOMAN,
               ("جمع حقوق و مزایا، پس از کسر معافیت‌های قانونی.", "Salary plus benefits, after the legal exemptions."))
    rows = [("net", "دریافتی پس از مالیات", "After tax"), ("eff", "نرخ مؤثر مالیات", "Effective tax rate"), ("yearTax", "مالیات یک سال با همین حقوق", "Tax over a year at this salary")]
    after = table(("سهم هر پله (تومان)", "Bracket by bracket (tomans)"),
                  [("پله‌ی درآمد ماهانه", "Monthly income bracket"), ("نرخ", "Rate"), ("بخشی از حقوق شما در این پله", "Your salary in this bracket"), ("مالیات این پله", "Tax in this bracket")], "table")
    return tool("tax", form, result(("مالیات ماهانه", "Monthly tax"), "tax", rows, "taxH"), after)


def app_trade():
    in_row = ('<div class="ft-row" data-row><span class="ft-in"><input class="ft-n" data-rp inputmode="decimal" autocomplete="off" aria-label="قیمت خرید | Buy price" value="{p}" /></span>'
              '<span class="ft-in"><input class="ft-n" data-rx inputmode="decimal" autocomplete="off" aria-label="مقدار یا مبلغ | Quantity or amount" value="{q}" /></span>'
              '<button type="button" class="ft-del" data-del aria-label="حذف | Remove">×</button></div>')
    avg = (seg("kind", "avg-kind", [("qty", "مقدار هر خرید را می‌دانم", "I know each quantity"), ("amount", "مبلغ هر خرید را می‌دانم", "I know each amount spent")], "qty")
           + '<div class="ft-rowh"><span>' + t("قیمت خرید", "Buy price") + "</span><span><span data-h-qty>" + t("مقدار", "Quantity") + "</span><span data-h-amt hidden>" + t("مبلغ خرج‌شده", "Amount spent") + "</span></span><span></span></div>"
           + '<div class="ft-rowsin" data-rows>' + in_row.format(p="280,000", q="500") + in_row.format(p="295,000", q="300") + "</div>"
           + '<button type="button" class="ft-btn" data-add>' + t("+ خرید دیگر", "+ Another purchase") + "</button>"
           + num("cur", ("قیمت فعلی (اختیاری)", "Current price (optional)"), "289,500"))
    avg_rows = [("qty", "جمع مقدار", "Total quantity"), ("cost", "جمع پول خرج‌شده", "Total spent"), ("value", "ارزش فعلی", "Value now"),
                ("pl", "سود یا زیان", "Profit or loss"), ("plPct", "به درصد", "In per cent")]
    pl = (row2(num("buy", ("قیمت خرید", "Buy price"), "280,000"), num("sell", ("قیمت فروش", "Sell price"), "300,000"))
          + num("qty", ("مقدار", "Quantity"), "1,000")
          + row2(num("feeBuy", ("کارمزد خرید", "Buy fee"), "0.25", PCT), num("feeSell", ("کارمزد فروش", "Sell fee"), "0.25", PCT))
          + '<p class="ft-h" style="margin:-6px 0 14px">' + t("کارمزد را از صرافی یا کارگزاری خود بگیرید. اگر کارمزد ندارید، صفر بگذارید.", "Take the fees from your exchange or broker. Set them to zero if there are none.") + "</p>")
    pl_rows = [("pct", "بازده نسبت به پول پرداختی", "Return on money paid"), ("fees", "جمع کارمزد", "Total fees"), ("cost", "مبلغ خرید", "Cost"),
               ("proceeds", "مبلغ فروش", "Proceeds"), ("breakeven", "قیمت سربه‌سر", "Break-even sell price")]
    risk = (row2(num("capital", ("کل سرمایه", "Total capital"), "1,000,000,000"), num("risk", ("بیشترین زیان قابل‌قبول", "Most you accept to lose"), "1", PCT))
            + row2(num("entry", ("قیمت ورود", "Entry price"), "50,000"), num("stop", ("حد ضرر", "Stop-loss price"), "47,500"))
            + num("loss", ("اگر سرمایه این‌قدر افت کند، چقدر رشد برای جبران لازم است؟", "If capital falls this much, what gain brings it back?"), "20", PCT))
    risk_rows = [("value", "ارزش معامله", "Value of the position"), ("share", "سهم معامله از سرمایه", "Share of capital"), ("riskAmt", "بیشترین زیان در حد ضرر", "Loss if the stop is hit"),
                 ("stopPct", "فاصله‌ی حد ضرر از ورود", "Distance to the stop"), ("need", "رشد لازم برای جبران افت", "Gain needed to recover the fall")]
    return (tool("avg", avg, result(("میانگین قیمت خرید", "Average buy price"), "avg", avg_rows), title=("میانگین قیمت خرید", "Average buy price"))
            + tool("pl", pl, result(("سود یا زیان خالص", "Net profit or loss"), "net", pl_rows), title=("سود و زیان با کارمزد", "Profit and loss after fees"))
            + tool("risk", risk, result(("حجم مجاز معامله (تعداد واحد)", "Position size (units)"), "qty", risk_rows), title=("حجم معامله و حد ضرر", "Position size and stop-loss")))


def app_words():
    form = (num("n", ("مبلغ به عدد", "Amount in figures"), "25,036,900")
            + seg("unit", "words-unit", [("toman", "تومان", "Tomans"), ("rial", "ریال", "Rials")], "toman"))
    rows = [("figure", "مبلغ به عدد", "In figures"), ("other", "معادل", "Equivalent"), ("otherW", "معادل، به حروف", "Equivalent, in words"), ("en", "به انگلیسی", "In English")]
    tail = '<button type="button" class="ft-copy" data-copy="fa">' + t("کپی مبلغ به حروف", "Copy the Persian words") + "</button>"
    return tool("words", form, result(("مبلغ به حروف فارسی", "The amount in Persian words"), "fa", rows, tail=tail, text=True))


def app_imp():
    form = (row2(num("unit", ("قیمت خرید هر واحد", "Unit price"), "10"), sel("cur", ("ارز خرید", "Currency"), "cur", "USD"))
            + num("qty", ("تعداد", "Quantity"), "1,000")
            + row2(num("freight", ("کرایه‌ی حمل، کل سفارش", "Freight, whole order"), "1,500", ("ارز", "currency")), num("insurance", ("بیمه، کل سفارش", "Insurance, whole order"), "100", ("ارز", "currency")))
            + row2(num("buyRate", ("نرخ ارزی که می‌خرید", "Rate you pay for the currency"), "", TOMAN, RATE_HINT),
                   num("customsRate", ("نرخ ارز محاسباتی گمرک", "Customs valuation rate"), "", TOMAN, ("اگر نمی‌دانید، همان نرخ خرید بماند.", "If unsure, leave it equal to the rate you pay.")))
            + row3(num("duty", ("حقوق ورودی", "Import duty"), "15", PCT), num("vat", ("ارزش افزوده", "VAT"), "10", PCT), num("margin", ("حاشیه‌ی سود", "Margin"), "20", PCT))
            + num("other", ("هزینه‌های داخلی", "Local costs"), "50,000,000", TOMAN, ("ترخیص، انبارداری، حمل داخلی، کارمزد بانک و صرافی.", "Clearance, storage, inland transport, bank and exchange fees.")))
    rows = [("perUnit", "تمام‌شده‌ی هر واحد", "Landed cost per unit"), ("sale", "قیمت فروش با حاشیه‌ی سود", "Selling price with the margin"), ("paid", "پول کالا، حمل و بیمه", "Goods, freight and insurance"),
            ("customsValue", "ارزش گمرکی", "Customs value"), ("duty", "حقوق ورودی", "Import duty"), ("vatAmt", "مالیات بر ارزش افزوده", "VAT"), ("otherOut", "هزینه‌های داخلی", "Local costs"),
            ("cif", "ارزش سیف", "CIF value"), ("factor", "تمام‌شده نسبت به قیمت کالا", "Landed cost against goods price")]
    return tool("imp", form, result(("قیمت تمام‌شده‌ی کل سفارش", "Landed cost of the whole order"), "total", rows, "totalH")) + STAMP


TOOLS = [
    dict(slug="currency-converter", group="gold", icon="M4 8h13l-3-3 M20 16H7l3 3", app=app_fx,
         name=("مبدل ارز و تومان", "Currency converter"),
         card=("دلار، یورو، درهم، لیر، یوان، تتر و طلا به تومان، با نرخ بازار آزاد", "Dollar, euro, dirham, lira, yuan, tether and gold in tomans, at open-market rates"),
         title=("مبدل ارز به تومان با نرخ بازار آزاد؛ دلار، یورو، درهم | دیتومان", "Toman Currency Converter at Tehran Market Rates | Ditoman"),
         desc=("دلار، یورو، پوند، درهم، لیر، یوان، تتر و طلا را با نرخ بازار آزاد تهران به تومان و ریال تبدیل کنید؛ با امکان واردکردن نرخ صرافی و کارمزد حواله.",
               "Convert dollars, euros, pounds, dirhams, lira, yuan and tether to Iranian tomans and rials at Tehran open-market rates, with your own rate and fee."),
         h1=("مبدل ارز به تومان با نرخ بازار آزاد", "Toman currency converter at Tehran open-market rates"),
         lede=("مبلغ را بنویسید و دو واحد را انتخاب کنید. نرخ‌ها نرخ بازار آزاد تهران است؛ اگر صرافی شما نرخ دیگری می‌دهد یا حواله کارمزد دارد، همان را وارد کنید تا عدد واقعی‌تری ببینید.",
               "Type an amount and pick two units. Rates are Tehran's open-market rates; if your exchange shop quotes a different rate or the transfer carries a fee, enter it to see what actually arrives."),
         how=[("h2", "نرخ‌ها از کجا می‌آید؟", "Where the rates come from"),
              ("p", 'دلار، یورو، درهم و یوان نرخ بازار آزاد تهران است که <a href="https://www.tgju.org/profile/price_dollar_rl" target="_blank" rel="noopener noreferrer nofollow">شبکه‌ی اطلاع‌رسانی طلا و ارز</a> ثبت می‌کند و دیتومان هر روز نگه می‌دارد. پوند، لیر، فرانک و ین از نرخ جهانی همان ارز در برابر دلار و نرخ دلار آزاد حساب می‌شوند. بیت‌کوین هم از قیمت دلاری جهانی و دلار آزاد به تومان تبدیل می‌شود.',
               'The dollar, euro, dirham and yuan are Tehran open-market rates recorded by <a href="https://www.tgju.org/profile/price_dollar_rl" target="_blank" rel="noopener noreferrer nofollow">TGJU</a> and kept daily by Ditoman. The pound, lira, franc and yen are worked out from each currency\'s world rate against the dollar and the open-market dollar. Bitcoin is converted from its world dollar price in the same way.'),
              ("p", 'نمودار و تاریخچه‌ی هر نرخ را در صفحه‌ی خودش ببینید: <a href="usd-price.html">دلار</a>، <a href="eur-price.html">یورو</a>، <a href="aed-price.html">درهم</a>، <a href="try-price.html">لیر</a>، <a href="cny-price.html">یوان</a> و <a href="usdt-price.html">تتر</a>.',
               'Each rate has its own page with a chart and history: <a href="usd-price.html">dollar</a>, <a href="eur-price.html">euro</a>, <a href="aed-price.html">dirham</a>, <a href="try-price.html">lira</a>, <a href="cny-price.html">yuan</a> and <a href="usdt-price.html">tether</a>.'),
              ("h2", "تومان و ریال", "Toman and rial"),
              ("p", "واحد رسمی پول ایران ریال است، ولی قیمت‌ها در بازار به تومان گفته می‌شود: هر تومان ده ریال است. روی چک، فیش بانکی و فاکتور رسمی معمولاً ریال نوشته می‌شود.",
               "Iran's official currency is the rial, but everyday prices are quoted in tomans: one toman is ten rials. Cheques, bank slips and official invoices are usually written in rials."),
              ("h2", "اگر از خارج پول می‌فرستید", "If you are sending money from abroad"),
              ("p", "مبلغی که به دست گیرنده می‌رسد به دو چیز بستگی دارد: نرخی که صرافی می‌دهد و کارمزد حواله. نرخ صرافی را در کادر «نرخ تبدیل» و کارمزد را به درصد بنویسید تا مبلغ دریافتی را ببینید. نرخ خرید صرافی معمولاً کمی پایین‌تر از نرخ اعلام‌شده‌ی بازار است، پس پیش از حواله از دو سه صرافی نرخ بگیرید.",
               "What reaches the recipient depends on two things: the rate the exchange shop gives and the transfer fee. Put the shop's rate in the rate box and the fee as a percentage to see the amount received. A shop's buying rate is usually a little below the quoted market rate, so ask two or three shops before you send.")]),
    dict(slug="gold-calculator", group="gold", icon="M5 17l3-9h8l3 9z M9 8l1.5-3h3L15 8", app=app_gold,
         name=("قیمت طلا با اجرت", "Gold price calculator"),
         card=("قیمت نهایی طلا در طلافروشی: ارزش طلا، اجرت، سود فروشنده و مالیات", "The full price in a jewellery shop: gold value, making charge, seller's profit and VAT"),
         title=("محاسبه‌ی قیمت طلا با اجرت، سود و مالیات ۱۴۰۵ | دیتومان", "Iran Gold Price Calculator: Wage, Profit and VAT | Ditoman"),
         desc=("وزن، عیار و اجرت را وارد کنید تا قیمت نهایی طلا در طلافروشی را با نرخ روز ببینید: ارزش طلا، اجرت ساخت، سود ۷ درصدی فروشنده و مالیات ۱۰ درصدی سال ۱۴۰۵.",
               "Enter weight, carat and making charge to see the full price of gold jewellery in Iran at today's rate: gold value, wage, 7% seller's profit and 10% VAT."),
         h1=("محاسبه‌ی قیمت طلا با اجرت، سود و مالیات", "Iran gold price calculator: wage, seller's profit and VAT"),
         lede=("وزن و اجرت را وارد کنید تا ببینید یک تکه طلا در طلافروشی چقدر تمام می‌شود و چه مقدار از این پول، ارزش خود طلاست. قیمت هر گرم با نرخ روز پر می‌شود.",
               "Enter the weight and the making charge to see what a piece of gold costs in an Iranian jewellery shop, and how much of that is the gold itself. The price per gram is filled in with today's rate."),
         how=[("h2", "فرمول محاسبه‌ی قیمت طلا", "The formula"),
              ("p", "قیمتی که در طلافروشی می‌پردازید چهار بخش دارد:", "The price you pay in a jewellery shop has four parts:"),
              ("fx", "ارزش طلا = وزن × قیمت هر گرم<br>اجرت ساخت = درصد اجرت × ارزش طلا<br>سود فروشنده = تا ۷ درصد × (ارزش طلا + اجرت)<br>مالیات بر ارزش افزوده = ۱۰ درصد × (اجرت + سود فروشنده)<br>قیمت نهایی = ارزش طلا + اجرت + سود + مالیات",
               "Gold value = weight × price per gram<br>Making charge = wage % × gold value<br>Seller's profit = up to 7% × (gold value + wage)<br>VAT = 10% × (wage + seller's profit)<br>Final price = gold value + wage + profit + VAT"),
              ("p", "مالیات بر ارزش افزوده در سال ۱۴۰۵ ده درصد است و فقط از اجرت و سود گرفته می‌شود؛ خودِ طلا مالیات ندارد. سود هفت درصد سقف است و می‌شود درباره‌ی آن چانه زد.",
               "VAT is 10% in the Iranian year 1405 (March 2026 to March 2027) and applies only to the making charge and the seller's profit; the gold itself is exempt. The 7% profit is a ceiling and can be negotiated."),
              ("h2", "هنگام فروش چه می‌شود؟", "What happens when you sell"),
              ("p", "طلافروش هنگام خرید از شما فقط ارزش طلا را می‌پردازد و اجرت، سود و مالیاتی که داده‌اید برنمی‌گردد. برای همین ابزار نشان می‌دهد چند درصد بالاتر از ارزش طلا پرداخت می‌کنید: قیمت طلا باید دست‌کم همین‌قدر بالا برود تا سربه‌سر شوید. طلای آب‌شده، شمش و سکه اجرت ندارند یا اجرت بسیار کمی دارند.",
               "When you sell back, the shop pays only for the gold; the wage, profit and VAT you paid do not come back. That is why the tool shows how far above the gold value you are paying: the gold price has to rise at least that much for you to break even. Melted gold, bars and coins carry little or no making charge."),
              ("h2", "عیار", "Carat"),
              ("p", 'قیمت بازار برای <a href="gold-18k-price.html">طلای ۱۸ عیار</a> (۷۵۰) اعلام می‌شود. ابزار قیمت عیارهای دیگر را به نسبت خلوص حساب می‌کند: هر گرم طلای ۲۴ عیار، ۲۴ تقسیم بر ۱۸ برابرِ قیمت ۱۸ عیار است.',
               'The market quotes <a href="gold-18k-price.html">18-carat gold</a> (750 fineness). The tool prices other carats by purity: a gram of 24-carat gold is 24 ÷ 18 times the 18-carat price.'),
              ("h2", "طلای داخلی و اونس جهانی", "Local gold and the world ounce"),
              ("fx", "هر گرم ۱۸ عیار بر پایه‌ی بازار جهانی = اونس جهانی × دلار آزاد ÷ ۳۱٫۱۰۳۵ × ۰٫۷۵", "18k gram implied by world markets = world ounce × open-market dollar ÷ 31.1035 × 0.75"),
              ("p", 'فاصله‌ی قیمت بازار داخلی با این عدد را «حباب طلا» می‌گویند و ابزار آن را هم نشان می‌دهد. قیمت <a href="gold-ounce-price.html">اونس جهانی</a> و <a href="usd-price.html">دلار آزاد</a> هر کدام صفحه‌ی خود را دارند.',
               'The gap between the local market price and this figure is known as the gold "bubble", and the tool shows it too. The <a href="gold-ounce-price.html">world ounce</a> and the <a href="usd-price.html">open-market dollar</a> each have their own page.')]),
    dict(slug="coin-bubble-calculator", group="gold", icon="M12 4a8 8 0 1 0 0 16 8 8 0 0 0 0-16z M12 8v8 M9.5 10.5h4a1.5 1.5 0 0 1 0 3h-3", app=app_coin,
         name=("حباب سکه", "Coin premium (bubble)"),
         card=("ارزش ذاتی و حباب سکه‌ی امامی، نیم‌سکه و ربع‌سکه از اونس جهانی و دلار", "Intrinsic value and premium of the Emami, half and quarter coins from the ounce and the dollar"),
         title=("محاسبه‌ی حباب سکه؛ ارزش ذاتی سکه‌ی امامی، نیم و ربع | دیتومان", "Iran Gold Coin Premium (Bubble) Calculator | Ditoman"),
         desc=("حباب و ارزش ذاتی سکه‌ی امامی، بهار آزادی، نیم‌سکه و ربع‌سکه را با اونس جهانی و دلار آزادِ امروز حساب کنید؛ همراه با «دلارِ سکه» و فرمول محاسبه.",
               "Work out the premium (bubble) and intrinsic value of Iran's Emami, half and quarter gold coins from today's world ounce and open-market dollar."),
         h1=("محاسبه‌ی حباب سکه", "Iran gold coin premium calculator"),
         lede=("حباب سکه فاصله‌ی قیمت بازار با ارزش طلای داخل سکه است. نوع سکه را انتخاب کنید؛ اونس جهانی، دلار آزاد و قیمت سکه با نرخ روز پر می‌شود و هر کدام را می‌توانید عوض کنید.",
               "The coin \"bubble\" is the gap between a coin's market price and the value of the gold in it. Pick the coin; the world ounce, the open-market dollar and the coin price are filled in with today's figures, and you can change any of them."),
         how=[("h2", "ارزش ذاتی سکه چطور حساب می‌شود؟", "How intrinsic value is worked out"),
              ("fx", "ارزش ذاتی = اونس جهانی × دلار آزاد × وزن سکه × ۰٫۹ ÷ ۳۱٫۱۰۳۵<br>حباب = قیمت بازار − ارزش ذاتی",
               "Intrinsic value = world ounce × open-market dollar × coin weight × 0.9 ÷ 31.1035<br>Premium = market price − intrinsic value"),
              ("p", "سکه‌ی تمام (امامی و بهار آزادی) ۸٫۱۳۳ گرم وزن و عیار ۹۰۰ دارد؛ یعنی حدود ۷٫۳۲ گرم طلای خالص. نیم‌سکه نصف و ربع‌سکه یک‌چهارم همین وزن است. هر اونس ۳۱٫۱۰۳۵ گرم است.",
               "A full coin (Emami or Bahar Azadi) weighs 8.133 grams at 900 fineness, about 7.32 grams of pure gold. The half coin is half that weight and the quarter coin a quarter. A troy ounce is 31.1035 grams."),
              ("p", "برخی فعالان بازار مبلغی هم برای هزینه‌ی ضرب به ارزش ذاتی اضافه می‌کنند. اگر چنین عددی در نظر دارید، در کادر «حق ضرب» بنویسید.",
               "Some traders also add a sum for the cost of minting. If you use one, put it in the minting-charge box."),
              ("h2", "حباب مثبت و منفی", "Positive and negative premium"),
              ("p", "اگر قیمت بازار بالاتر از ارزش ذاتی باشد حباب مثبت است و اگر پایین‌تر باشد منفی. قطعه‌های کوچک‌تر (نیم و ربع) معمولاً حباب بیشتری دارند، چون با پول کمتری می‌شود آن‌ها را خرید و خریدار بیشتری دارند. درصد حباب در این ابزار نسبت به ارزش ذاتی حساب می‌شود.",
               "When the market price is above intrinsic value the premium is positive; below it, negative. Smaller pieces (half and quarter) usually carry a larger premium because they cost less and have more buyers. The percentage here is measured against intrinsic value."),
              ("h2", "دلارِ سکه", "The coin's implied dollar"),
              ("p", 'اگر فرض کنیم سکه حباب ندارد، قیمت بازارِ آن یک نرخ دلار را نشان می‌دهد. این عدد را «دلارِ سکه» می‌گویند و مقایسه‌اش با <a href="usd-price.html">دلار آزاد</a> نشان می‌دهد بازار سکه از بازار ارز جلوتر است یا عقب‌تر. حباب بزرگ یا کوچک به‌تنهایی نشانه‌ی خرید یا فروش نیست.',
               'If the coin carried no premium, its market price would imply a dollar rate. Traders call it the coin\'s dollar, and comparing it with the <a href="usd-price.html">open-market dollar</a> shows whether the coin market is running ahead of the currency market or behind it. A large or small premium is not, on its own, a signal to buy or sell.'),
              ("p", 'قیمت و نمودار هر سکه: <a href="emami-coin-price.html">سکه‌ی امامی</a>، <a href="half-coin-price.html">نیم‌سکه</a> و <a href="quarter-coin-price.html">ربع‌سکه</a>.',
               'Price and chart of each coin: <a href="emami-coin-price.html">Emami coin</a>, <a href="half-coin-price.html">half coin</a> and <a href="quarter-coin-price.html">quarter coin</a>.')]),
    dict(slug="loan-calculator", group="save", icon="M4 9l8-5 8 5 M6 10v8 M10 10v8 M14 10v8 M18 10v8 M4 20h16", app=app_loan,
         name=("اقساط وام", "Loan instalments"),
         card=("قسط ماهانه، جمع سود و جدول سال‌به‌سال بدهی با فرمول بانک‌ها", "Monthly instalment, total interest and a year-by-year table, with the banks' formula"),
         title=("محاسبه‌ی اقساط وام بانکی با فرمول بانک مرکزی | دیتومان", "Iran Loan Instalment Calculator | Ditoman"),
         desc=("مبلغ وام، نرخ سود و مدت را وارد کنید تا قسط ماهانه، جمع سود پرداختی و جدول سال‌به‌سال بدهی را ببینید؛ با همان فرمولی که بانک‌های ایران به کار می‌برند.",
               "Enter the amount, annual rate and term to see the monthly instalment, total interest and a year-by-year table, using the formula Iranian banks apply."),
         h1=("محاسبه‌ی اقساط وام", "Iran loan instalment calculator"),
         lede=("مبلغ وام، نرخ سود و مدت بازپرداخت را وارد کنید تا قسط ماهانه، جمع سودی که می‌پردازید و جدول سال‌به‌سال بدهی را ببینید. محاسبه با همان فرمولی است که بانک‌های ایران به کار می‌برند.",
               "Enter the loan amount, the annual rate and the term to see the monthly instalment, the total interest and a year-by-year table of the debt. The calculation uses the formula Iranian banks apply."),
         how=[("h2", "فرمول قسط وام", "The instalment formula"),
              ("fx", "قسط ماهانه = <bdi dir=\"ltr\">P × r × (1 + r)ⁿ ÷ ((1 + r)ⁿ − 1)</bdi><br>P = اصل وام<br>r = نرخ سود سالانه (به درصد) ÷ ۱۲۰۰<br>n = تعداد قسط‌ها",
               "Monthly instalment = P × r × (1 + r)ⁿ ÷ ((1 + r)ⁿ − 1)<br>P = loan amount<br>r = annual rate (in per cent) ÷ 1200<br>n = number of instalments"),
              ("p", "در این روش همه‌ی قسط‌ها برابرند، ولی سهم سود و اصل در هر قسط فرق می‌کند: در قسط‌های اول بیشترِ پول بابت سود می‌رود و هرچه جلوتر می‌روید سهم اصل بیشتر می‌شود. جدول سال‌به‌سال همین را نشان می‌دهد.",
               "Every instalment is the same size, but the split between interest and principal changes: early instalments are mostly interest, and the share of principal grows as you go. The year-by-year table shows exactly that."),
              ("h2", "وام قرض‌الحسنه", "Qard al-hasan loans"),
              ("p", "وام قرض‌الحسنه سود ندارد و فقط کارمزد دارد که معمولاً ۴ درصد در سال است. برای این وام‌ها نرخ را ۴ بگذارید.",
               "A qard al-hasan loan carries no interest, only a fee that is usually 4% a year. For these loans set the rate to 4."),
              ("h2", "پیش از گرفتن وام", "Before you borrow"),
              ("p", 'نرخ سود تنها هزینه‌ی وام نیست. اگر بانک بخواهد بخشی از وام را به‌صورت سپرده نگه دارید یا مبلغی را از پیش بلوکه کند، نرخ مؤثر وام بالاتر از نرخ قرارداد می‌شود. جمع بازپرداخت را با درآمد ماهانه‌ی خود بسنجید، نه فقط مبلغ قسط را. برای مقایسه با سود سپرده، <a href="deposit-calculator.html">ابزار سود سپرده</a> را ببینید.',
               'The rate is not the only cost of a loan. If the bank asks you to keep part of it on deposit or blocks a sum in advance, the effective rate is higher than the contract rate. Weigh the total repaid against your monthly income, not only the instalment. To compare with deposit interest, see the <a href="deposit-calculator.html">deposit calculator</a>.')]),
    dict(slug="deposit-calculator", group="save", icon="M5 20V10 M10 20V6 M15 20v-8 M20 20V4 M3 20h18", app=app_dep,
         name=("سود سپرده", "Deposit interest"),
         card=("سود ماهانه، سود مرکب و بازده واقعی سپرده پس از تورم", "Monthly interest, compound interest and the real return after inflation"),
         title=("محاسبه‌ی سود سپرده‌ی بانکی؛ ماهانه، مرکب و واقعی | دیتومان", "Iran Bank Deposit Interest Calculator | Ditoman"),
         desc=("مبلغ، نرخ سود و مدت سپرده را وارد کنید تا سود ماهانه، جمع سود و سود مرکب را ببینید و با واردکردن تورم، بازده واقعی و قدرت خرید پایان دوره را هم حساب کنید.",
               "Enter the amount, annual rate and term to see monthly and compound interest on a bank deposit, and add expected inflation to work out the real return."),
         h1=("محاسبه‌ی سود سپرده‌ی بانکی", "Iran bank deposit interest calculator"),
         lede=("مبلغ، نرخ سود و مدت سپرده را وارد کنید تا سود ماهانه و جمع سود را ببینید. اگر تورم مورد انتظارتان را هم بنویسید، ابزار نشان می‌دهد قدرت خرید پولتان در پایان دوره بیشتر شده یا کمتر.",
               "Enter the amount, the annual rate and the term to see the monthly and total interest. Add the inflation you expect and the tool shows whether your money buys more or less at the end."),
         how=[("h2", "سود ماهانه چطور حساب می‌شود؟", "How monthly interest is worked out"),
              ("fx", "سود هر ماه = مبلغ سپرده × نرخ سود سالانه ÷ ۱۲", "Interest each month = deposit × annual rate ÷ 12"),
              ("p", "بانک‌ها سود را روزشمار حساب می‌کنند؛ برای همین سود ماه‌های ۳۱ روزه کمی بیشتر و ماه‌های کوتاه‌تر کمی کمتر از این عدد است. اگر پیش از سررسید پول را بردارید، بانک معمولاً نرخ پایین‌تری حساب می‌کند.",
               "Banks count interest by the day, so a 31-day month pays slightly more than this figure and a shorter month slightly less. If you withdraw before maturity the bank usually applies a lower rate."),
              ("h2", "سود مرکب", "Compound interest"),
              ("fx", "مبلغ پایان دوره = سپرده × (۱ + نرخ ماهانه) به توان تعداد ماه‌ها", "Amount at the end = deposit × (1 + monthly rate) to the power of the number of months"),
              ("p", "اگر سود هر ماه را برندارید و روی سپرده بماند، ماه بعد به خودِ سود هم سود می‌رسد. در این حالت نرخ مؤثر سالانه بالاتر از نرخ اسمی است.",
               "If you leave each month's interest in the account, the next month's interest is paid on it too. The effective annual rate is then higher than the stated rate."),
              ("h2", "سود واقعی", "Real return"),
              ("fx", "بازده واقعی = (۱ + بازده اسمی) ÷ (۱ + تورم) − ۱", "Real return = (1 + nominal return) ÷ (1 + inflation) − 1"),
              ("p", 'سود واقعی یعنی سود پس از کم‌کردن تورم. اگر نرخ سود ۲۰ درصد و تورم ۳۰ درصد باشد، با وجود سودی که گرفته‌اید قدرت خرید پولتان کم شده است. برای سنجیدن یک سپرده‌ی گذشته در برابر دلار و طلا، <a href="prices.html#profit">ترازوی دیتومان</a> را امتحان کنید.',
               'Real return is what is left after inflation. At 20% interest and 30% inflation, your money buys less despite the interest you received. To measure a past deposit against the dollar and gold, try <a href="prices.html#profit">the Ditoman scale</a>.')]),
    dict(slug="rent-deposit-calculator", group="save", icon="M4 11l8-7 8 7 M6 10v10h12V10 M10 20v-5h4v5", app=app_rent,
         name=("تبدیل رهن و اجاره", "Rent and deposit"),
         card=("رهن را کم یا زیاد کنید و اجاره‌ی جدید را ببینید؛ رهن کامل و اجاره‌ی کامل", "Raise or lower the deposit and see the new rent; full deposit and full rent"),
         title=("تبدیل رهن به اجاره و اجاره به رهن؛ فرمول و ماشین‌حساب | دیتومان", "Iran Rent and Deposit (Rahn) Converter | Ditoman"),
         desc=("رهن و اجاره‌ی فعلی را وارد کنید و ببینید با کم یا زیادکردن رهن، اجاره‌ی ماهانه چقدر می‌شود؛ با نرخ عرف بازار (۳۰ هزار تومان برای هر میلیون) یا نرخ خودتان.",
               "Convert between deposit (rahn) and monthly rent (ejareh) in Iran: enter the current terms and the change you want, at the customary 3% a month."),
         h1=("تبدیل رهن به اجاره و اجاره به رهن", "Rent and deposit converter (rahn and ejareh)"),
         lede=("رهن و اجاره‌ی فعلی را بنویسید و بگویید می‌خواهید رهن را چقدر کم یا زیاد کنید؛ ابزار اجاره‌ی جدید را حساب می‌کند. برعکسِ آن هم ممکن است: اجاره‌ی دلخواه را بدهید و رهن لازم را ببینید.",
               "In Iran a tenant can trade a larger refundable deposit (rahn) for a lower monthly rent (ejareh), or the other way round. Enter the current deposit and rent and the change you want; the tool works out the other side."),
         how=[("h2", "فرمول تبدیل رهن و اجاره", "The conversion formula"),
              ("fx", "اجاره‌ی جدید = اجاره‌ی فعلی + (رهن فعلی − رهن جدید) × نرخ تبدیل<br>رهن جدید = رهن فعلی + (اجاره‌ی فعلی − اجاره‌ی جدید) ÷ نرخ تبدیل",
               "New rent = current rent + (current deposit − new deposit) × rate<br>New deposit = current deposit + (current rent − new rent) ÷ rate"),
              ("p", "عرف بازار این است که برای هر یک میلیون تومان رهن، ماهی ۳۰ هزار تومان اجاره حساب شود؛ یعنی هر ۱۰۰ میلیون تومان رهن برابر ۳ میلیون تومان اجاره‌ی ماهانه. این عدد قانون نیست و با توافق مالک و مستأجر تعیین می‌شود؛ در برخی محله‌ها ۳۵ هزار تومان و بیشتر هم رایج است. نرخ را می‌توانید در ابزار عوض کنید.",
               "Market custom counts 30,000 tomans of monthly rent for each million tomans of deposit, so 100 million tomans of deposit equals 3 million tomans of rent a month. This is custom, not law, and is settled between landlord and tenant; some neighbourhoods use 35,000 or more. You can change the rate in the tool."),
              ("h2", "رهن کامل و اجاره‌ی کامل", "Full deposit and full rent"),
              ("p", "رهن کامل یعنی همه‌ی اجاره به رهن تبدیل شود و ماهانه چیزی نپردازید. اجاره‌ی کامل یعنی بدون رهن، فقط اجاره بدهید. این دو عدد دو سرِ بازه‌ای هستند که می‌توانید درباره‌اش توافق کنید. برای مقایسه‌ی دو خانه با رهن و اجاره‌ی متفاوت هم به کار می‌آیند: اجاره‌ی کامل هر دو را کنار هم بگذارید.",
               "Full deposit means all the rent is converted and you pay nothing each month. Full rent means no deposit at all. They are the two ends of what you can negotiate, and they let you compare two homes with different terms: put the full rent of each side by side."),
              ("h2", "هر طرف چه در نظر بگیرد؟", "What each side should weigh"),
              ("p", 'برای مستأجر، رهن بیشتر یعنی پرداخت ماهانه‌ی کمتر، ولی پولی که در رهن است در آن مدت کار دیگری نمی‌کند. برای مالک، رهن بیشتر یعنی نقدینگی امروز و اجاره‌ی ماهانه‌ی کمتر. نرخ تبدیلی که توافق می‌کنید در عمل نرخ سود همین پول است: ۳۰ هزار تومان برای هر میلیون یعنی ماهی ۳ درصد. گزارش‌های <a href="housing.html">معماری، ساختمان و مسکن</a> دیتومان را هم ببینید.',
               'For the tenant, a larger deposit means a lower monthly payment, but the money sits idle for the term. For the landlord it means cash today and less rent each month. The rate you agree is in effect the interest rate on that money: 30,000 tomans per million is 3% a month. See also Ditoman\'s reports on <a href="housing.html">architecture, building and housing</a>.')]),
    dict(slug="salary-tax-calculator", group="work", icon="M6 3h12v18l-3-2-3 2-3-2-3 2z M9 8h6 M9 12h6", app=app_tax,
         name=("مالیات حقوق ۱۴۰۵", "Salary tax 1405"),
         card=("مالیات ماهانه‌ی حقوق با جدول پلکانی قانون بودجه‌ی ۱۴۰۵، پله‌به‌پله", "Monthly salary tax under the 1405 budget-law brackets, step by step"),
         title=("محاسبه‌ی مالیات حقوق ۱۴۰۵ با جدول پلکانی | دیتومان", "Iran Salary Tax Calculator 1405 (2026–27) | Ditoman"),
         desc=("حقوق ماهانه را وارد کنید تا مالیات حقوق سال ۱۴۰۵ را پله‌به‌پله ببینید: تا ۴۰ میلیون تومان معاف، سپس ۱۰ تا ۳۰ درصد، همراه با دریافتی پس از مالیات.",
               "Enter a monthly salary to see Iran's 1405 (2026–27) salary tax bracket by bracket: the first 40 million tomans exempt, then 10% to 30%, with take-home pay."),
         h1=("محاسبه‌ی مالیات حقوق ۱۴۰۵", "Iran salary tax calculator for 1405 (2026–27)"),
         lede=("حقوق و مزایای مشمول مالیات یک ماه را بنویسید تا مالیات آن را پله‌به‌پله ببینید. جدول بر پایه‌ی قانون بودجه‌ی ۱۴۰۵ است: تا ۴۰ میلیون تومان در ماه معاف است.",
               "Enter one month's taxable salary and benefits to see the tax, bracket by bracket. The table follows Iran's 1405 budget law (March 2026 to March 2027): the first 40 million tomans a month is exempt."),
         how=[("h2", "جدول مالیات حقوق ۱۴۰۵", "The 1405 brackets"),
              ("ul", [("تا ۴۰ میلیون تومان در ماه: معاف", "Up to 40 million tomans a month: exempt"), ("از ۴۰ تا ۸۰ میلیون تومان: ۱۰ درصد", "40 to 80 million tomans: 10%"),
                      ("از ۸۰ تا ۱۰۰ میلیون تومان: ۱۵ درصد", "80 to 100 million tomans: 15%"), ("از ۱۰۰ تا ۱۲۰ میلیون تومان: ۲۰ درصد", "100 to 120 million tomans: 20%"),
                      ("از ۱۲۰ تا ۱۴۰ میلیون تومان: ۲۵ درصد", "120 to 140 million tomans: 25%"), ("بیش از ۱۴۰ میلیون تومان: ۳۰ درصد", "Above 140 million tomans: 30%")]),
              ("p", "سقف معافیت سالانه ۴۸۰ میلیون تومان است که ماهانه ۴۰ میلیون تومان می‌شود.", "The annual exemption is 480 million tomans, which is 40 million tomans a month."),
              ("h2", "مالیات پلکانی یعنی چه؟", "What progressive means"),
              ("p", "هر نرخ فقط روی همان بخش از حقوق اعمال می‌شود که در آن پله می‌افتد، نه روی کل حقوق. برای حقوق ۹۰ میلیون تومانی: ۴۰ میلیون اول معاف است، ۴۰ میلیون بعدی با ۱۰ درصد (۴ میلیون تومان) و ۱۰ میلیون آخر با ۱۵ درصد (۱٫۵ میلیون تومان) حساب می‌شود؛ جمعاً ۵٫۵ میلیون تومان.",
               "Each rate applies only to the slice of salary that falls in its bracket, not to the whole salary. On 90 million tomans: the first 40 million is exempt, the next 40 million is taxed at 10% (4 million tomans) and the last 10 million at 15% (1.5 million tomans), 5.5 million tomans in all."),
              ("h2", "چه چیزی مشمول مالیات است؟", "What counts as taxable"),
              ("p", 'مبنای محاسبه جمع حقوق و مزایا پس از کسر معافیت‌های قانونی است. کارفرما مالیات را هر ماه از حقوق کم می‌کند و به سازمان امور مالیاتی می‌پردازد. اگر در طول سال حقوق شما تغییر کند یا پاداش و عیدی بگیرید، محاسبه‌ی کارفرما ممکن است با این برآورد ماهانه کمی فرق داشته باشد. نشانی سامانه‌های مالیاتی در <a href="iran-services.html">سامانه‌های ایران</a> آمده است.',
               'The base is salary plus benefits after the legal exemptions. The employer withholds the tax each month and pays it to the tax administration. If your pay changes during the year, or you receive a bonus, the employer\'s calculation can differ a little from this monthly estimate. Addresses of the tax systems are in the <a href="iran-services.html">Iran Services Directory</a>.'),
              ("p", "جدول سال ۱۴۰۶ پس از تصویب قانون بودجه‌ی آن سال به این صفحه اضافه می‌شود.", "The 1406 table will be added to this page once that year's budget law is passed.")]),
    dict(slug="trade-calculator", group="market", icon="M4 19h16 M6 15l4-5 3 3 5-7 M18 6v4h-4", app=app_trade,
         name=("ماشین‌حساب معامله", "Trade calculator"),
         card=("میانگین خرید پله‌ای، سود و زیان پس از کارمزد، حجم معامله و حد ضرر", "Average cost of staged buys, profit and loss after fees, position size and stop-loss"),
         title=("ماشین‌حساب معامله؛ میانگین خرید، سود و زیان، حد ضرر | دیتومان", "Trade Calculator: Average Cost, Profit, Position Size | Ditoman"),
         desc=("سه ماشین‌حساب برای ارز، طلا، سهام و رمزارز: میانگین قیمت خریدهای پله‌ای، سود و زیان خالص پس از کارمزد و قیمت سربه‌سر، و حجم معامله بر پایه‌ی حد ضرر.",
               "Three calculators for currency, gold, shares and crypto: average cost of staged buys, net profit and loss after fees, and position size from a stop-loss."),
         h1=("ماشین‌حساب معامله", "Trade calculator: average cost, profit and loss, position size"),
         lede=("سه محاسبه‌ای که پیش و پس از هر خرید و فروش به کار می‌آید: میانگین قیمت خریدهای پله‌ای، سود و زیان خالص پس از کارمزد، و حجم معامله بر پایه‌ی حد ضرر. برای ارز، طلا، سهام و رمزارز یکسان کار می‌کند.",
               "Three sums that help before and after any purchase or sale: the average price of staged buys, net profit and loss after fees, and position size from a stop-loss. They work the same for currency, gold, shares and crypto."),
         how=[("h2", "میانگین قیمت خرید", "Average buy price"),
              ("fx", "میانگین قیمت = جمع پول خرج‌شده ÷ جمع مقدار خریده‌شده", "Average price = total spent ÷ total quantity bought"),
              ("p", "وقتی یک دارایی را در چند نوبت و با قیمت‌های مختلف می‌خرید، قیمت سربه‌سر شما میانگین وزنی خریدهاست، نه میانگین ساده‌ی قیمت‌ها. خریدی که مقدارش بیشتر است وزن بیشتری دارد.",
               "When you buy something in several rounds at different prices, your break-even is the weighted average of the purchases, not the plain average of the prices. A larger purchase weighs more."),
              ("h2", "سود و زیان خالص", "Net profit and loss"),
              ("fx", "سود خالص = مبلغ فروش − مبلغ خرید − کارمزد خرید − کارمزد فروش<br>قیمت سربه‌سر = قیمت خرید × (۱ + کارمزد خرید) ÷ (۱ − کارمزد فروش)",
               "Net profit = proceeds − cost − buy fee − sell fee<br>Break-even price = buy price × (1 + buy fee) ÷ (1 − sell fee)"),
              ("p", "کارمزد در هر دو سرِ معامله گرفته می‌شود. در معامله‌های کوتاه‌مدت و پرتکرار، همین کارمزدهای کوچک بخش بزرگی از سود را می‌برد.",
               "Fees are charged at both ends of a trade. In short, frequent trades these small fees eat a large part of the profit."),
              ("h2", "چرا جبران زیان سخت‌تر از خودِ زیان است؟", "Why recovering a loss is harder than making it"),
              ("fx", "رشد لازم برای جبران = افت ÷ (۱ − افت)", "Gain needed to recover = fall ÷ (1 − fall)"),
              ("p", "اگر سرمایه ۲۰ درصد افت کند، برای برگشتن به نقطه‌ی اول ۲۵ درصد رشد لازم است؛ برای افت ۵۰ درصدی، ۱۰۰ درصد.",
               "After a 20% fall, capital needs a 25% gain to get back to where it started; after a 50% fall, 100%."),
              ("h2", "حجم معامله و حد ضرر", "Position size and stop-loss"),
              ("fx", "حجم معامله = (سرمایه × درصد ریسک) ÷ فاصله‌ی قیمت ورود تا حد ضرر", "Position size = (capital × risk %) ÷ distance from entry to stop-loss"),
              ("p", 'در این روش اول تعیین می‌کنید در بدترین حالت چند درصد از سرمایه را حاضرید از دست بدهید، بعد حجم خرید را طوری می‌گیرید که اگر قیمت به حد ضرر رسید، زیان از همان مقدار بیشتر نشود. درس‌های رایگان سواد مالی دیتومان را در <a href="learn.html">بخش آموزش</a> ببینید.',
               'You first decide what share of your capital you are prepared to lose in the worst case, then size the purchase so that a move to the stop-loss costs no more than that. Ditoman\'s free finance lessons are in the <a href="learn.html">Learn section</a>.')]),
    dict(slug="number-to-words", group="business", icon="M5 6h14 M5 12h9 M5 18h12 M17 10l2 2-2 2", app=app_words,
         name=("عدد به حروف", "Number to words"),
         card=("مبلغ را به حروف فارسی ببینید؛ برای چک، قرارداد و فاکتور، به تومان و ریال", "An amount written out in Persian words for cheques, contracts and invoices, in tomans and rials"),
         title=("تبدیل عدد به حروف؛ مبلغ چک به تومان و ریال | دیتومان", "Number to Persian Words: Toman and Rial Amounts | Ditoman"),
         desc=("مبلغ را به عدد بنویسید و همان را به حروف فارسی ببینید؛ برای نوشتن چک، قرارداد، فاکتور و رسید، همراه با معادل تومان و ریال و خوانش انگلیسی.",
               "Type an amount in figures and get it written out in Persian words for Iranian cheques, contracts and invoices, with the toman and rial equivalent."),
         h1=("تبدیل عدد به حروف", "Number to Persian words: toman and rial amounts"),
         lede=("مبلغ را به عدد بنویسید تا به حروف فارسی ببینید؛ برای نوشتن چک، قرارداد، فاکتور و رسید. معادل ریالی یا تومانی هم کنارش می‌آید.",
               "Type an amount in figures to see it written out in Persian words, as needed on Iranian cheques, contracts and invoices, with the English reading and the rial or toman equivalent beside it."),
         how=[("h2", "چرا مبلغ را به حروف می‌نویسند؟", "Why amounts are written in words"),
              ("p", "روی چک و قرارداد، مبلغ هم به عدد و هم به حروف نوشته می‌شود تا با افزودن یا پاک‌کردن یک صفر نشود آن را تغییر داد. طبق ماده‌ی ۲۲۵ قانون تجارت ایران، اگر عدد و حروف با هم نخوانند مبلغِ به حروف معتبر است.",
               "On cheques and contracts the amount is written in both figures and words, so that it cannot be changed by adding or removing a zero. Under Article 225 of Iran's Commercial Code, if the figures and the words disagree, the words prevail."),
              ("h2", "تومان یا ریال؟", "Tomans or rials?"),
              ("p", "واحد رسمی ریال است و روی چک و اسناد بانکی مبلغ به ریال نوشته می‌شود. هر تومان ده ریال است: برای تبدیل تومان به ریال یک صفر اضافه کنید.",
               "The official unit is the rial, and cheques and bank documents are written in rials. One toman is ten rials: to turn tomans into rials, add a zero."),
              ("h2", "چند نکته برای نوشتن چک", "A few points on writing a cheque"),
              ("ul", [("مبلغ را از ابتدای خط و بدون جای خالی بنویسید و در پایان، واحد پول را بیاورید.", "Start the amount at the beginning of the line with no gaps, and end it with the currency unit."),
                      ("بسیاری بعد از مبلغ کلمه‌ی «تمام» را هم می‌نویسند تا چیزی به آن اضافه نشود.", "Many people write the word tamam (\"in full\") after the amount so nothing can be added."),
                      ("عدد را با جداکننده‌ی هزارگان بنویسید تا خواندنش ساده باشد.", "Write the figures with thousands separators so they are easy to read."),
                      ("چک صیادی باید در سامانه‌ی صیاد هم ثبت شود؛ مبلغی که آنجا ثبت می‌کنید باید با مبلغ روی برگه‌ی چک یکی باشد.", "A Sayad cheque must also be registered in the Sayad system; the amount you register there has to match the amount on the cheque.")])]),
    dict(slug="import-cost-calculator", group="business", icon="M3 8l9-4 9 4v9l-9 4-9-4z M3 8l9 4 9-4 M12 12v9", app=app_imp,
         name=("قیمت تمام‌شده‌ی واردات", "Import landed cost"),
         card=("از قیمت کارخانه تا انبار شما: حمل، بیمه، حقوق ورودی، ارزش افزوده و هزینه‌های داخلی", "From factory price to your warehouse: freight, insurance, duty, VAT and local costs"),
         title=("قیمت تمام‌شده‌ی واردات؛ حقوق ورودی و ارزش افزوده | دیتومان", "Iran Import Landed Cost Calculator: Duty and VAT | Ditoman"),
         desc=("قیمت خرید، کرایه‌ی حمل، بیمه، حقوق ورودی، مالیات بر ارزش افزوده و هزینه‌های داخلی را وارد کنید تا قیمت تمام‌شده‌ی هر واحد کالای وارداتی را به تومان ببینید.",
               "Estimate the landed cost of goods imported into Iran: unit price, freight, insurance, import duty, VAT and local costs, per unit in tomans at today's rate."),
         h1=("محاسبه‌ی قیمت تمام‌شده‌ی واردات", "Iran import landed-cost calculator"),
         lede=("قیمت خرید، کرایه‌ی حمل، بیمه، حقوق ورودی و هزینه‌های داخلی را وارد کنید تا قیمت تمام‌شده‌ی هر واحد کالا در انبار خودتان را به تومان ببینید. برای برآورد اولیه‌ی یک سفارش، پیش از گرفتن پیش‌فاکتور.",
               "Enter the purchase price, freight, insurance, import duty and local costs to see what each unit costs in tomans once it reaches your warehouse. Built for a first estimate of an order, before you ask for a pro-forma invoice."),
         how=[("h2", "چه چیزهایی حساب می‌شود؟", "What is counted"),
              ("fx", "ارزش سیف = قیمت کالا + کرایه‌ی حمل + بیمه<br>ارزش گمرکی = ارزش سیف × نرخ ارز محاسباتی گمرک<br>حقوق ورودی = ارزش گمرکی × درصد حقوق ورودی<br>مالیات بر ارزش افزوده = (ارزش گمرکی + حقوق ورودی) × درصد مالیات<br>قیمت تمام‌شده = پول کالا، حمل و بیمه + حقوق ورودی + مالیات + هزینه‌های داخلی",
               "CIF value = goods + freight + insurance<br>Customs value = CIF value × customs valuation rate<br>Import duty = customs value × duty %<br>VAT = (customs value + duty) × VAT %<br>Landed cost = goods, freight and insurance + duty + VAT + local costs"),
              ("p", 'حقوق ورودی هر کالا به کد تعرفه‌ی آن بستگی دارد و در کتاب مقررات صادرات و واردات هر سال اعلام می‌شود. درصد آن را از ترخیص‌کار یا سامانه‌ی جامع تجارت بگیرید و در ابزار وارد کنید. نشانی سامانه‌های تجارت و گمرک در <a href="iran-services.html">سامانه‌های ایران</a> آمده است.',
               'The duty on each product depends on its tariff code and is published every year in the export and import regulations. Take the percentage from your customs broker or the Comprehensive Trade System and enter it here. Addresses of the trade and customs systems are in the <a href="iran-services.html">Iran Services Directory</a>.'),
              ("h2", "چرا دو نرخ ارز؟", "Why two exchange rates"),
              ("p", 'پولی که برای خرید کالا می‌پردازید با نرخی است که ارز را تهیه می‌کنید، ولی گمرک ارزش کالا را با نرخ محاسباتی خودش به ریال تبدیل می‌کند. این دو نرخ همیشه یکی نیستند و فاصله‌ی آن‌ها روی حقوق ورودی و مالیات اثر می‌گذارد. نرخ‌های روز: <a href="usd-price.html">دلار آزاد</a>، <a href="nima-dollar-price.html">دلار نیما</a> و <a href="cny-price.html">یوان</a>.',
               'You pay for the goods at the rate at which you obtain the currency, but customs converts the value of the goods at its own valuation rate. The two are not always the same, and the gap affects the duty and the VAT. Today\'s rates: <a href="usd-price.html">open-market dollar</a>, <a href="nima-dollar-price.html">NIMA dollar</a> and <a href="cny-price.html">yuan</a>.'),
              ("h2", "آنچه در این برآورد نیست", "What this estimate leaves out"),
              ("p", "عوارض ویژه‌ی برخی کالاها، هزینه‌ی ثبت سفارش، بازرسی و استاندارد، دموراژ کانتینر و خواب سرمایه در این برآورد نیست، مگر آن‌که خودتان در «هزینه‌های داخلی» بیاورید. مالیات بر ارزش افزوده‌ای که هنگام واردات می‌پردازید، معمولاً هنگام فروش به‌عنوان اعتبار مالیاتی حساب می‌شود؛ جزئیات را از مشاور مالیاتی خود بپرسید.",
               "Special levies on some goods, order-registration costs, inspection and standards, container demurrage and the cost of capital tied up are not in this estimate unless you add them under local costs. VAT paid on import is usually credited against VAT on sales; check the details with your tax adviser.")]),
]

TOOLS += M.tools(sys.modules[__name__])
GROUPS = [("gold", "طلا، ارز و حواله", "Gold, currency and transfers"), ("save", "وام، پس‌انداز، خرید و اجاره", "Loans, savings, purchases and rent"),
          ("work", "حقوق و کار", "Pay and work"), ("market", "بورس و معامله", "Stocks and trading"), ("business", "چک، واردات و کسب‌وکار", "Cheques, imports and business")]
assert {x["group"] for x in TOOLS} == {g[0] for g in GROUPS}

MORE = [("prices.html", "قیمت‌های زنده", "Live prices", "دلار، طلا، سکه، رمزارز و مواد غذایی", "Dollar, gold, coins, crypto and food staples", "M4 16l5-6 4 3 7-8"),
        ("prices.html#when", "قیمت در تاریخ خرید", "Price on the day you bought", "قیمت آن ماه، قیمت امروز و درصد تغییر", "The price that month, today's price and the change", "M12 7v5l3 2 M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18z"),
        ("prices.html#profit", "ترازوی دیتومان", "The Ditoman scale", "سود واقعی یک معامله در برابر دلار، طلا و سپرده", "The real gain on a deal against the dollar, gold and deposits", "M12 4v16 M5 8h14 M5 8l-2 6h4z M19 8l-2 6h4z M8 20h8"),
        ("prices.html#compare", "مقایسه‌ی بازارها", "Markets compared", "دلار، طلا، سکه، نفت و بیت‌کوین روی یک نمودار", "Dollar, gold, coin, oil and bitcoin on one chart", "M4 19h16 M6 16l4-6 4 3 4-8"),
        ("calendar.html", "تقویم بازار", "Market calendar", "رویدادهایی که بازار را تکان می‌دهند", "The events that move markets", "M5 5h14v15H5zM5 10h14M9 3v4M15 3v4"),
        ("bourse.html", "تالار بورس", "Stock exchange", "بورس و فرابورس تهران", "Tehran Stock Exchange and Fara Bourse", "M4 20V6l8-3v17M12 9l8 3v8M3 20h18")]


def svg(d):
    return '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="' + d + '" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def card(href, name, sub, icon):
    return '<a class="ft-card" href="' + href + '">' + svg(icon) + "<span><b>" + t(*name) + "</b><small>" + t(*sub) + "</small></span></a>"


def head(crumbs, kick, h1, lede):
    trail = " › ".join(('<a href="' + h + '">' + t(*n) + "</a>") if h else ("<span>" + t(*n) + "</span>") for h, n in crumbs)
    return ('<div class="ft-hero"><nav class="ft-crumb" aria-label="breadcrumb">' + trail + '</nav><span class="ft-kick">' + t(*kick) + "</span><h1>" + t(*h1) + "</h1><p>" + t(*lede) + "</p></div>")


def wrap(inner, hub=False):
    own = '<link rel="stylesheet" href="tools-hub.css?v=' + V_HUB + '" />' if hub else ""
    js = "tools-hub.js?v=" + V_HUB if hub else "tools.js?v=" + V
    return '<link rel="stylesheet" href="tools.css?v=' + V + '" />' + own + '<div class="ft">' + inner + '</div><script src="' + js + '" defer></script>'


def tool_page(x):
    near = [o for o in TOOLS if o is not x and o["group"] == x["group"]] + [o for o in TOOLS if o["group"] != x["group"]]   # the closest tools first
    others = "".join('<a href="' + o["slug"] + '.html">' + t(*o["name"]) + "</a>" for o in near)
    body = (head([("markets.html", ("اقتصاد و بازار", "Economy &amp; Markets")), (HUB, ("ابزارهای مالی", "Financial tools")), (None, x["name"])],
                 ("ابزارهای مالی دیتومان", "Ditoman financial tools"), x["h1"], x["lede"])
            + x["app"]() + how(x["how"], learn_line(x["slug"])) + '<div class="ft-note">' + t(*NOTE) + "</div>"
            + '<h2 class="ft-sec">' + t("ابزارهای دیگر", "More tools") + '</h2><nav class="ft-more" aria-label="tools">' + others
            + '<a href="' + HUB + '">' + t("همه‌ی ابزارها", "All tools") + "</a></nav>")
    return F.shell(x["slug"] + ".html", x["title"][0], x["title"][1], x["desc"][0], wrap(body), active="markets", desc_en=x["desc"][1])


PHOTOS = json.loads((ROOT / "data/tools-photos.json").read_text(encoding="utf-8"))


def tile_card(key, href, name, sub, words=""):
    """A card of the hub: one real object on a plain ground, its icon on the edge, a bold name and one line on what it answers.
    `words` helps the search box (both languages). The photo is decoration: the name says the same thing."""
    return ('<a class="tl-c" href="' + href + '"' + (' data-w="' + html.escape(words, quote=True) + '"' if words else "") + '><span class="tl-p"><img src="img/tools/' + PHOTOS[key]["file"]
            + '" alt="" width="' + str(PHOTOS[key]["width"]) + '" height="' + str(PHOTOS[key]["height"]) + '" loading="lazy" decoding="async" /></span>' + I.tile(key)
            + '<span class="tl-t"><b>' + t(*name) + "</b><small>" + t(*sub) + "</small></span></a>")


def credits():
    """Who took each photo, under which licence (data/tools-photos.json)."""
    e, rows = lambda x: html.escape(x, quote=True), []
    names = {x["slug"]: x["name"] for x in TOOLS} | {m[0]: (m[1], m[2]) for m in MORE}
    for key, p in PHOTOS.items():
        lic = "<span>" + (t("مالکیت عمومی", "Public domain") if p["licence"] == "Public domain" else e(p["licence"])) + "</span>"
        if p["licence_url"]:
            lic = '<a href="' + e(p["licence_url"]) + '" rel="noopener license">' + lic + "</a>"
        rows.append("<li><span>" + t(*names[key]) + '</span> <a href="' + e(p["page"]) + '" rel="noopener"><bdi translate="no">' + e(p["author"] or "Wikimedia Commons") + "</bdi></a> " + lic + "</li>")
    return '<details class="tl-cr"><summary>' + t("عکس‌های این صفحه", "Photos on this page") + "</summary><p>" + t("عکس‌ها از ویکی‌مدیا کامنز است (پرچم‌ها از مجموعه‌ی flag-icons) و برای این کارت‌ها از زمینه جدا، بریده و کوچک شده. رنگ قلک به فیروزه‌ای تغییر داده شده است.", "The photos come from Wikimedia Commons (the flags from flag-icons), cut out from their backgrounds, cropped and resized for these cards. The money jar was recoloured in turquoise.") + "</p><ul>" + "".join(rows) + "</ul></details>"


# other words people type for the same tool
WORDS = {"currency-converter": "دلار یورو درهم لیر پوند ارز تتر dollar euro exchange", "gold-calculator": "اجرت طلافروشی مالیات jewellery", "coin-bubble-calculator": "امامی بهار آزادی emami",
         "gold-unit-converter": "مثقال گرم اونس سوت ounce", "remittance-calculator": "صرافی ارسال پول transfer money", "loan-calculator": "بانک قسط تسهیلات mortgage bank",
         "deposit-calculator": "بانک سود مرکب interest", "rent-deposit-calculator": "خانه مستاجر مسکن ودیعه house", "inflation-calculator": "گرانی ارزش پول cpi",
         "installment-calculator": "موبایل خودرو نسیه instalment", "savings-goal-calculator": "خرید خانه ماشین save", "salary-tax-calculator": "مالیات کارمند tax",
         "payroll-calculator": "دستمزد کارگر بیمه اضافه کاری wage", "eidi-severance-calculator": "پاداش تسویه حساب مرخصی bonus", "trade-calculator": "سهام حد ضرر میانگین stop loss",
         "capital-increase-calculator": "سهام عدالت حق تقدم rights", "treasury-yield-calculator": "اخزا اوراق بدهی bond", "number-to-words": "چک مبلغ حروف amount",
         "import-cost-calculator": "گمرک ترخیص چین حمل customs", "cheque-date-calculator": "راس گیری سررسید cheque check"}


def quick():
    """A working converter on the hub itself; tools-hub.js fills it from market/latest.json. Hidden until the rate has arrived."""
    opt = "".join(f'<option value="{v}">{fa} | {en}</option>' for v, fa, en in (("usd", "دلار", "US dollar"), ("eur", "یورو", "Euro"), ("aed", "درهم", "UAE dirham"), ("cny", "یوان", "Chinese yuan"),
                                                                               ("gold18_gram", "گرم طلای ۱۸", "18k gold, gram"), ("coin_emami", "سکه امامی", "Emami coin")))
    return ('<form class="tl-q" id="tlQuick" hidden><label class="tl-ql" for="tlAmt">' + t("همین حالا حساب کنید", "Try it now") + "</label>"
            '<div class="tl-qf"><input id="tlAmt" type="text" inputmode="decimal" autocomplete="off" value="100" dir="ltr" />'
            '<select id="tlCur" aria-label="ارز | Currency">' + opt + '</select></div><output class="tl-qo" id="tlOut" for="tlAmt tlCur" aria-live="polite"></output>'
            '<p class="tl-qn"><span id="tlWhen"></span> <a href="currency-converter.html">' + t("مبدل کامل", "Full converter") + "</a></p></form>")


def hub_page():
    groups = [(g, fa, en, [(x["slug"], x["slug"] + ".html", x["name"], x["card"], WORDS.get(x["slug"], "")) for x in TOOLS if x["group"] == g]) for g, fa, en in GROUPS]
    groups.append(("prices", "قیمت‌ها و نمودارها", "Prices and charts", [(h, h, (fa, en), (sfa, sen), "") for h, fa, en, sfa, sen, _ in MORE]))
    chip = {"gold": ("طلا و ارز", "Gold and currency"), "save": ("وام و پس‌انداز", "Loans and savings"), "work": ("حقوق", "Pay"), "market": ("بورس", "Stocks"),
            "business": ("چک و واردات", "Cheques and imports"), "prices": ("قیمت‌ها", "Prices")}
    bar = ('<div class="tl-bar" id="tlBar" hidden><label class="tl-s"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M11 4a7 7 0 1 0 0 14 7 7 0 0 0 0-14zM16 16l5 5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>'
           '<input id="tlFind" type="search" autocomplete="off" aria-label="جست‌وجوی ابزار | Find a tool" data-fa="دنبال چه حسابی هستید؟" data-en="What do you need to work out?" placeholder="دنبال چه حسابی هستید؟" /></label>'
           '<div class="tl-chips" role="group"><button type="button" class="on" data-g="" aria-pressed="true">' + t("همه", "All") + "</button>"
           + "".join('<button type="button" data-g="' + g + '" aria-pressed="false">' + t(*chip[g]) + "</button>" for g, *_ in groups) + "</div></div>")
    cards = "".join('<section class="tl-g" data-g="' + g + '"><h2>' + t(fa, en) + '</h2><div class="tl-grid">' + "".join(tile_card(*c) for c in cs) + "</div></section>" for g, fa, en, cs in groups)
    cards += '<p class="tl-none" id="tlNone" hidden>' + t("ابزاری با این نام پیدا نشد. واژه‌ی ساده‌تری بنویسید، مثل «طلا» یا «حقوق».", "No tool matches that. Try a simpler word, such as gold or pay.") + "</p>"
    body = (head([("markets.html", ("اقتصاد و بازار", "Economy &amp; Markets")), (None, ("ابزارهای مالی", "Financial tools"))],
                 ("اقتصاد و بازار", "Economy &amp; Markets"), ("ابزارهای مالی دیتومان", "Financial tools and calculators for Iran"),
                 ("بیست ماشین‌حساب برای تصمیم‌های مالی روزمره: از قیمت طلا و حباب سکه تا قسط وام، رهن و اجاره، حقوق و عیدی، تورم و راس چک. نرخ‌ها از بازار آزاد تهران می‌آید، فرمول هر ابزار زیر آن نوشته شده و هیچ عددی از شما ذخیره نمی‌شود.",
                  "Twenty calculators for everyday money decisions in Iran: gold and coins, loans and deposits, rent, take-home pay and the new-year bonus, inflation, cheques and more. Rates come from Tehran's open market, each tool shows its formula, and nothing you type is stored."))
            + quick() + bar + cards
            + '<div class="ft-note">' + t("<b>این ابزارها ماشین‌حساب‌اند، نه توصیه‌ی مالی، مالیاتی یا حقوقی.</b> عددها برآوردند و تصمیم با خود شماست. همه‌ی محاسبه‌ها در مرورگر خودتان انجام می‌شود. اگر عددی نادرست دیدید یا ابزار دیگری لازم دارید، از صفحه‌ی <a href=\"contact.html\">تماس</a> به ما بگویید.",
                                         "<b>These are calculators, not financial, tax or legal advice.</b> The figures are estimates and the decision is yours. Every calculation runs in your own browser. If you spot a wrong figure or need another tool, tell us through the <a href=\"contact.html\">contact page</a>.") + "</div>" + credits())
    return F.shell(HUB, HUB_TITLE[0], HUB_TITLE[1],
                   "بیست ماشین‌حساب مالی رایگان با نرخ روز بازار آزاد: قیمت طلا با اجرت، حباب سکه، مبدل ارز، وام، سپرده، رهن و اجاره، حقوق و عیدی ۱۴۰۵، تورم و راس چک.",
                   wrap(body, hub=True), active="markets",
                   desc_en="Twenty free calculators at Tehran market rates: gold with making charge, coin premium, currency, loans, rent, take-home pay, bonus, inflation and cheques.")


def main():
    pages = {HUB: hub_page()}
    for x in TOOLS:
        pages[x["slug"] + ".html"] = tool_page(x)
    names = {p.name for p in ROOT.glob("*.html")} | set(pages)
    titles = {HUB: HUB_TITLE[1]}
    titles.update({x["slug"] + ".html": x["title"][1] for x in TOOLS})
    for name, src in pages.items():
        (ROOT / name).write_text(src, encoding="utf-8")
        en = E.make_en(src, name, names)
        # the English title written here, not the one make_en keeps from an older twin or takes from the H1
        # (build_seo.py drops the brand from a title over 65 characters, so these stay under it)
        title = html.escape(titles[name], quote=False)
        assert len(titles[name]) <= 65, name
        en = re.sub(r"<title>.*?</title>", lambda m: "<title>" + title + "</title>", en, count=1, flags=re.S)
        en = re.sub(r'(<meta (?:property="og:title"|name="twitter:title") content=")[^"]*(")', lambda m: m.group(1) + html.escape(titles[name]) + m.group(2), en)
        (ROOT / name.replace(".html", ".en.html")).write_text(en, encoding="utf-8")
    print(f"{len(TOOLS)} calculators + {HUB}: wrote {len(pages)} pages and their English twins ({'live' if F.LIVE else 'draft, noindex'})")


if __name__ == "__main__":
    main()
