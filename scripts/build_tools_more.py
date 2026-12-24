"""The second ten calculators (25 Dec 2026), used by build_tools.py: their forms and texts.

What has to be renewed, and when:
  - every spring: the Labour Code figures of the year. LABOUR in tools.js (daily minimum wage, housing, food, marriage and seniority
    pay, insurance shares and ceiling, the tax-free part of the new-year bonus) and the same figures in the texts of the
    payroll and eidi pages below. Source for 1405: the Supreme Labour Council's decision of 24 Esfand 1404 and the budget law.
  - when the Statistical Centre of Iran publishes a new month: data/cpi-iran.json, which says how.
"""
import html
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
CPI = json.loads((ROOT / "data" / "cpi-iran.json").read_text(encoding="utf-8"))
SOLAR = ["فروردین", "اردیبهشت", "خرداد", "تیر", "مرداد", "شهریور", "مهر", "آبان", "آذر", "دی", "بهمن", "اسفند"]
SOLAR_EN = ["Farvardin", "Ordibehesht", "Khordad", "Tir", "Mordad", "Shahrivar", "Mehr", "Aban", "Azar", "Dey", "Bahman", "Esfand"]
FA = str.maketrans("0123456789,.", "۰۱۲۳۴۵۶۷۸۹٬٫")
LAST_Y, LAST_M = int(CPI["last"][:4]), int(CPI["last"][5:])
LAST = (SOLAR[LAST_M - 1] + " " + str(LAST_Y).translate(FA), SOLAR_EN[LAST_M - 1] + " " + str(LAST_Y))
LAST_I = CPI["m"][CPI["last"]]


def fa(n, d=0):
    return f"{n:,.{d}f}".translate(FA)


def en(n, d=0):
    return f"{n:,.{d}f}"


def tools(K):
    t, num, sel, seg, row2, row2w, row3, result, tool, STAMP, TOMAN, PCT, RATE_HINT = (
        K.t, K.num, K.sel, K.seg, K.row2, K.row2w, K.row3, K.result, K.tool, K.STAMP, K.TOMAN, K.PCT, K.RATE_HINT)

    def day(key, label, hint=None):
        h = '<small class="ft-h">' + t(*hint) + "</small>" if hint else ""
        return ('<label class="ft-f"><span class="ft-l">' + t(*label) + '</span><span class="ft-in"><input class="ft-d" data-k="' + key
                + '" inputmode="numeric" autocomplete="off" value="" /></span>' + h + "</label>")

    def blank(key, label, hint=None):
        """a list the script fills in"""
        h = '<small class="ft-h">' + t(*hint) + "</small>" if hint else ""
        return '<label class="ft-f"><span class="ft-l">' + t(*label) + '</span><span class="ft-in"><select data-k="' + key + '"></select></span>' + h + "</label>"

    def hint(fa_, en_):
        return '<p class="ft-h" style="margin:-6px 0 14px">' + t(fa_, en_) + "</p>"

    def fixed_table(cap, heads, rows):
        return ('<h2 class="ft-cap">' + t(*cap) + '</h2><div class="ft-tbw"><table class="ft-tb"><thead><tr>' + "".join("<th>" + t(*h) + "</th>" for h in heads)
                + "</tr></thead><tbody>" + "".join("<tr>" + "".join("<td>" + t(*c) + "</td>" for c in r) + "</tr>" for r in rows) + "</tbody></table></div>")

    NOTE_LINE = '<p class="ft-word" data-o="note"></p>'

    # ---------- inflation ----------
    def app_infl():
        form = (num("amount", ("مبلغ", "Amount"), "100,000,000", TOMAN)
                + blank("at", ("پولِ کدام زمان؟", "Money of which time?"))
                + blank("to", ("ارزش آن در", "Its value in"), ("آخرین عدد مرکز آمار: " + LAST[0], "Latest figure from the Statistical Centre: " + LAST[1])))
        rows = [("times", "قیمت‌ها چند برابر شده", "Prices multiplied by"), ("growth", "رشد قیمت‌ها", "Rise in prices"), ("yearly", "تورم میانگین سالانه", "Average inflation a year"),
                ("left", "اگر نقد مانده باشد، قدرت خریدش به پول زمان اول", "If kept in cash, its buying power in first-date money"), ("lost", "قدرت خرید از‌دست‌رفته", "Buying power lost")]
        head = [("سال", "Year"), ("شاخص (میانگین ۱۴۰۰ = ۱۰۰)", "Index (1400 = 100)"), ("تورم سالانه", "Inflation"), ("یک میلیون تومان آن سال، در " + LAST[0], "1m tomans of that year, in " + LAST[1])]
        table = [[(y.translate(FA), f"{y} ({int(y) + 621}/{str(int(y) + 622)[2:]})"), (fa(CPI["y"][y], 1), en(CPI["y"][y], 1)), (fa(CPI["rate"][y], 1) + "٪", en(CPI["rate"][y], 1) + "%"),
                  (fa(round(LAST_I / CPI["y"][y] * 1e6, -4)), en(round(LAST_I / CPI["y"][y] * 1e6, -4)))] for y in sorted(CPI["y"], reverse=True)]
        out = tool("infl", form, result(("معادل همان پول", "The equivalent sum"), "value", rows, "valueH", '<p class="ft-word" data-o="word"></p>'),
                   fixed_table(("تورم ایران، سال‌به‌سال", "Inflation in Iran, year by year"), head, table))
        cpi = html.escape(json.dumps({"y": CPI["y"], "m": CPI["m"]}, separators=(",", ":")), quote=True)
        return out.replace('data-tool="infl"', 'data-tool="infl" data-cpi="' + cpi + '"', 1)

    # ---------- pay slip ----------
    def app_pay():
        form = (row2w(num("base", ("مزد پایه برای ۳۰ روز", "Base wage for 30 days"), "16,625,550", TOMAN, ("حداقل مزد ۱۴۰۵", "The 1405 minimum")),
                     num("seniority", ("پایه‌ی سنوات ماهانه", "Seniority pay a month"), "500,000", TOMAN, ("زیر یک سال سابقه: صفر", "Under a year of service: zero")))
                + row2(num("days", ("روزهای کارکرد", "Days worked"), "30", ("روز", "days")), num("children", ("تعداد فرزند", "Children"), "0"))
                + seg("married", "pay-married", [("no", "مجرد", "Single"), ("yes", "متأهل", "Married")], "no")
                + row3(num("overtime", ("اضافه‌کاری", "Overtime"), "0", ("ساعت", "h")), num("night", ("شب‌کاری", "Night work"), "0", ("ساعت", "h")), num("friday", ("کار جمعه", "Friday work"), "0", ("ساعت", "h")))
                + sel("shift", ("نوبت‌کاری", "Shift work"), "shift", "0")
                + num("other", ("مزایای دیگر (اختیاری)", "Other benefits (optional)"), "0", TOMAN, ("پاداش، حق مسئولیت، حق فنی و مانند آن.", "Bonus, responsibility or technical allowance and the like.")))
        rows = [("gross", "جمع حقوق و مزایا", "Gross pay"), ("baseOut", "مزد پایه و سنوات", "Base wage and seniority"), ("allow", "مسکن، بن، تأهل و اولاد", "Housing, food, marriage, children"),
                ("extra", "اضافه‌کاری و مزایای دیگر", "Overtime and other benefits"), ("insurance", "بیمه، ۷٪ سهم شما", "Insurance, your 7%"), ("tax", "مالیات", "Tax"),
                ("hour", "مزد یک ساعت", "One hour's wage"), ("over", "یک ساعت اضافه‌کاری", "One hour of overtime"), ("employer", "هزینه‌ی کارفرما با ۲۳٪ بیمه", "Cost to the employer with 23% insurance")]
        return tool("pay", form, result(("خالص دریافتی ماه", "Take-home pay"), "net", rows, "netH", '<p class="ft-word" data-o="low"></p>'))

    # ---------- bonus and severance ----------
    def app_eidi():
        form = (num("wage", ("مزد ماهانه: پایه و سنوات", "Monthly wage: base plus seniority"), "16,625,550", TOMAN, ("بدون حق مسکن، بن، اولاد و اضافه‌کاری.", "Without the housing, food and child allowances and overtime."))
                + row2(num("days", ("روزهای کار امسال", "Days worked this year"), "365", ("روز", "days")), num("years", ("سال‌های کار برای سنوات", "Years of service for severance"), "1", ("سال", "years"), ("نیم سال: ۰٫۵", "Half a year: 0.5")))
                + num("leave", ("مرخصی استفاده‌نشده", "Unused leave"), "0", ("روز", "days")))
        rows = [("bonus", "عیدی", "New-year bonus"), ("severance", "سنوات", "Severance"), ("leave", "مرخصی مانده", "Unused leave"), ("taxable", "بخش مشمول مالیات عیدی", "Taxable part of the bonus"),
                ("floor", "کف عیدی یک سال کامل", "Lowest bonus for a full year"), ("cap", "سقف عیدی یک سال کامل", "Highest bonus for a full year")]
        return tool("eidi", form, result(("جمع عیدی، سنوات و مرخصی", "Bonus, severance and leave together"), "total", rows, "totalH", NOTE_LINE))

    # ---------- average cheque date ----------
    def app_ras():
        in_row = ('<div class="ft-row" data-row><span class="ft-in"><input class="ft-n" data-ra inputmode="decimal" autocomplete="off" aria-label="مبلغ چک | Cheque amount" value="{a}" /></span>'
                  '<span class="ft-in"><input class="ft-d" data-rd data-in="{d}" inputmode="numeric" autocomplete="off" aria-label="تاریخ سررسید | Due date" value="" /></span>'
                  '<button type="button" class="ft-del" data-del aria-label="حذف | Remove">×</button></div>')
        form = ('<div class="ft-rowh"><span>' + t("مبلغ چک (تومان)", "Amount (tomans)") + "</span><span>" + t("تاریخ سررسید", "Due date") + "</span><span></span></div>"
                + '<div class="ft-rowsin" data-rows>' + in_row.format(a="100,000,000", d=30) + in_row.format(a="200,000,000", d=90) + in_row.format(a="150,000,000", d=120) + "</div>"
                + '<button type="button" class="ft-btn" data-add>' + t("+ چک دیگر", "+ Another cheque") + "</button>"
                + hint("تاریخ را مثل ۱۴۰۵/۱۱/۱۵ بنویسید؛ تاریخ میلادی مثل <bdi dir=\"ltr\">2027-02-04</bdi> هم پذیرفته می‌شود.", "Write the date like 1405/11/15; a Gregorian date like 2027-02-04 works too.")
                + row2(day("base", ("مبنای محاسبه", "Count from"), ("معمولاً امروز یا روز معامله", "Usually today, or the day of the deal")),
                       num("monthly", ("بازده ماهانه‌ی پول نقد (اختیاری)", "Monthly return on cash (optional)"), "", PCT, ("برای دیدن ارزش امروز چک‌ها", "To see what the cheques are worth today"))))
        rows = [("total", "جمع چک‌ها", "Total of the cheques"), ("days", "فاصله تا راس", "Days to the average date"), ("firstLast", "فاصله‌ی اولین تا آخرین چک", "First cheque to last"),
                ("now", "ارزش امروز چک‌ها", "Worth today", " data-now hidden")]
        return tool("ras", form, result(("تاریخ راس", "Average due date"), "day", rows, "dayH", NOTE_LINE))

    # ---------- instalment purchase ----------
    def app_inst():
        form = (row2w(num("cash", ("قیمت نقدی", "Cash price"), "80,000,000", TOMAN), num("down", ("پیش‌پرداخت", "Down payment"), "20,000,000", TOMAN))
                + row2w(num("pay", ("مبلغ هر قسط", "Each instalment"), "7,000,000", TOMAN), num("n", ("تعداد قسط", "Number of instalments"), "12", ("ماه", "months")))
                + hint("قسط‌ها ماهانه و قسط اول یک ماه پس از خرید است.", "Instalments are monthly and the first falls a month after the purchase."))
        rows = [("total", "جمع پرداخت شما", "You pay in total"), ("extra", "بیشتر از قیمت نقدی", "Above the cash price"), ("extraPct", "همان، به درصد", "The same, in per cent"),
                ("monthly", "نرخ واقعی ماهانه", "Real monthly rate"), ("nominal", "نرخ سالانه‌ی ساده (۱۲ × ماهانه)", "Simple yearly rate (12 × monthly)"),
                ("fair", "قسط همین بدهی با وام ۲۳ درصدی", "Instalment on a 23% loan")]
        return tool("inst", form, result(("نرخ واقعی سالانه‌ی این خرید", "Real yearly rate of this purchase"), "yearly", rows, tail=NOTE_LINE))

    # ---------- gold units and the quote ----------
    def app_gunit():
        form = (row2(num("w", ("مقدار", "Quantity"), "1"), sel("unit", ("واحد", "Unit"), "weight", "mesghal")) + sel("carat", ("عیار", "Carat"), "carat", "18")
                + num("p18", ("قیمت هر گرم طلای ۱۸ عیار", "Price of one gram of 18k gold"), "", TOMAN, RATE_HINT))
        rows = [("grams", "به گرم", "In grams"), ("mesghal", "به مثقال", "In mesghals"), ("ounce", "به اونس", "In troy ounces"), ("sut", "به سوت", "In suts (milligrams)"),
                ("pure", "طلای خالص (۲۴ عیار)", "Pure gold (24k)"), ("g18", "معادل طلای ۱۸ عیار", "Equal to 18k gold")]
        q = num("q", ("مظنه‌ی بازار", "Market quote (mazanneh)"), "", TOMAN, ("از قیمت روز هر گرم ۱۸ عیار حساب شده است؛ مظنه‌ای را که شنیده‌اید بنویسید.", "Worked out from today's 18k gram price; type the quote you were given."))
        qrows = [("g24", "هر گرم ۲۴ عیار", "One gram of 24k"), ("g705", "هر گرم با عیار ۷۰۵", "One gram of 705 gold"), ("market", "نرخ روز هر گرم ۱۸ عیار", "Today's 18k gram price"), ("gap", "فاصله با نرخ روز", "Difference from today's price")]
        return (tool("gunit", form, result(("ارزش طلا به نرخ روز", "Value at today's price"), "value", rows, "valueH"), title=("تبدیل واحد", "Convert units"))
                + tool("quote", q, result(("قیمت هر گرم طلای ۱۸ عیار", "Price of one gram of 18k gold"), "g18", qrows, "g18H"), title=("مظنه به قیمت هر گرم", "Quote to gram price")) + STAMP)

    # ---------- savings goal ----------
    def app_goal():
        form = (num("price", ("قیمت امروز چیزی که می‌خواهید", "Today's price of what you want"), "1,000,000,000", TOMAN)
                + row2w(num("have", ("پس‌انداز فعلی", "Saved so far"), "300,000,000", TOMAN), num("monthly", ("پس‌انداز هر ماه", "Saved each month"), "25,000,000", TOMAN))
                + row3(num("priceUp", ("رشد سالانه‌ی قیمت", "Price rises a year"), "35", PCT), num("earn", ("بازده سالانه‌ی پس‌انداز", "Return on savings a year"), "25", PCT),
                       num("saveUp", ("رشد سالانه‌ی پس‌انداز ماهانه", "Monthly saving rises a year"), "30", PCT))
                + num("want", ("می‌خواهید در چند ماه برسید؟", "In how many months do you want it?"), "24", ("ماه", "months")))
        rows = [("then", "قیمت در آن زمان", "Price by then"), ("put", "پولی که خودتان گذاشته‌اید", "Money you put in"), ("grown", "رشد پس‌انداز", "Growth of the savings"),
                ("need", "پس‌انداز ماهانه برای مدت دلخواه", "Monthly saving for the time you want")]
        return tool("goal", form, result(("زمان رسیدن به هدف", "Time to reach the goal"), "time", rows, "timeH", NOTE_LINE))

    # ---------- capital increase ----------
    def app_cap():
        form = (row2(num("price", ("قیمت سهم پیش از مجمع", "Share price before"), "600", TOMAN), num("qty", ("تعداد سهم شما", "Your shares"), "10,000"))
                + row2(num("cash", ("از آورده‌ی نقدی و مطالبات", "From cash and claims"), "200", PCT), num("bonus", ("از سود انباشته یا تجدید ارزیابی", "From retained earnings or revaluation"), "0", PCT))
                + num("dps", ("سود نقدی مصوب هر سهم (اختیاری)", "Approved dividend per share (optional)"), "0", TOMAN))
        rows = [("change", "تغییر قیمت", "Change in price"), ("right", "ارزش هر حق تقدم", "Value of one right"), ("rights", "تعداد حق تقدم شما", "Your rights"), ("pay", "پول لازم برای پذیره‌نویسی", "Money needed to take them up"),
                ("bonusQty", "سهم جایزه‌ی شما", "Your bonus shares"), ("before", "ارزش سهام پیش از مجمع", "Value of your shares before"), ("value", "ارزش سهام پس از پذیره‌نویسی", "Value after taking up the rights")]
        return tool("cap", form, result(("قیمت تئوریک هر سهم", "Theoretical price per share"), "after", rows, tail=NOTE_LINE))

    # ---------- treasury bills ----------
    def app_ytm():
        form = (row2(num("price", ("قیمت امروز هر ورقه", "Price today"), "80,000", TOMAN), num("face", ("ارزش اسمی", "Face value"), "100,000", TOMAN))
                + row2(day("mat", ("تاریخ سررسید", "Maturity date"), ("مثل ۱۴۰۶/۰۸/۱۵ یا <bdi dir=\"ltr\">2027-11-06</bdi>", "Like 1406/08/15 or 2027-11-06")), num("fee", ("کارمزد خرید", "Buying fee"), "0", PCT, ("از کارگزاری بپرسید.", "Ask your broker.")))
                + num("sum", ("مبلغ سرمایه‌گذاری", "Amount to invest"), "100,000,000", TOMAN))
        rows = [("simple", "بازده ساده‌ی سالانه", "Simple yearly return"), ("total", "بازده تا سررسید", "Return to maturity"), ("days", "روز تا سررسید", "Days to maturity"),
                ("qty", "تعداد ورقه با این مبلغ", "Bills this buys"), ("spent", "پول پرداختی", "You pay"), ("gain", "سود در سررسید", "Profit at maturity")]
        return tool("ytm", form, result(("بازده مؤثر سالانه (YTM)", "Effective yearly yield (YTM)"), "yearly", rows, tail=NOTE_LINE))

    # ---------- transfers compared ----------
    def app_remit():
        def offer(k, title):
            return ('<h3 class="ft-of">' + t(*title) + "</h3>" + num("rate" + k, ("نرخ هر واحد ارز", "Rate per unit"), "", TOMAN)
                    + row2(num("fix" + k, ("کارمزد ثابت", "Fixed fee"), "0" if k == "A" else "15", ("<bdi data-unit>EUR</bdi>", "<bdi data-unit>EUR</bdi>")), num("pct" + k, ("کارمزد درصدی", "Percentage fee"), "0", PCT)))
        form = (row2(num("amount", ("مبلغ ارسالی", "Amount sent"), "1,000"), sel("cur", ("ارز", "Currency"), "rcur", "EUR"))
                + num("market", ("نرخ بازار آزاد", "Open-market rate"), "", TOMAN, RATE_HINT)
                + offer("A", ("پیشنهاد اول", "Offer one")) + offer("B", ("پیشنهاد دوم", "Offer two"))
                + hint("عددهای دو پیشنهاد نمونه است؛ نرخ و کارمزدی را که خودتان گرفته‌اید بنویسید.", "The two offers are examples; type the rates and fees you were quoted."))
        rows = [("gotA", "دریافتی با پیشنهاد اول", "Received, offer one"), ("gotB", "دریافتی با پیشنهاد دوم", "Received, offer two"), ("costA", "هزینه‌ی واقعی اول", "Real cost, offer one"),
                ("costB", "هزینه‌ی واقعی دوم", "Real cost, offer two"), ("realA", "نرخ نهایی اول", "Final rate, offer one"), ("realB", "نرخ نهایی دوم", "Final rate, offer two")]
        return tool("remit", form, result(("پیشنهاد بهتر", "The better offer"), "best", rows, "bestH")) + STAMP

    GOV = ' target="_blank" rel="noopener noreferrer nofollow"'
    WAGE_LINK = "https://www.ekhtebar.ir/%D9%85%D8%B5%D9%88%D8%A8%D9%87-%D8%B4%D9%88%D8%B1%D8%A7%DB%8C-%D8%B9%D8%A7%D9%84%DB%8C-%DA%A9%D8%A7%D8%B1-%D8%AF%D8%B1-%D8%AE%D8%B5%D9%88%D8%B5-%D8%AA%D8%B9%DB%8C%DB%8C%D9%86-%D8%AD%D8%AF%D8%A7%D9%82/"
    return [
        dict(slug="inflation-calculator", group="save", icon="M4 18l5-5 4 3 7-9 M15 7h5v5", app=app_infl,
             name=("تورم و قدرت خرید", "Inflation and buying power"),
             card=("پول سال‌های گذشته امروز چقدر می‌ارزد، با شاخص مرکز آمار", "What money from past years is worth today, by the official price index"),
             title=("محاسبه‌ی تورم و قدرت خرید پول از ۱۳۹۵ تا ۱۴۰۵ | دیتومان", "Iran Inflation Calculator: Toman Buying Power | Ditoman"),
             desc=("ببینید پول سال‌های گذشته امروز معادل چند تومان است؛ محاسبه با شاخص قیمت مصرف‌کننده‌ی مرکز آمار ایران، از سال ۱۳۹۵ تا " + LAST[0] + "، همراه جدول تورم هر سال.",
                   "See what tomans from past years are worth today, using the Statistical Centre of Iran's consumer price index from 1395 (2016) to " + LAST[1] + "."),
             h1=("محاسبه‌ی تورم و قدرت خرید پول", "Iran inflation and buying-power calculator"),
             lede=("مبلغ را بنویسید و دو زمان را انتخاب کنید. ابزار با شاخص قیمت مصرف‌کننده‌ی مرکز آمار نشان می‌دهد همان خرید در زمان دوم چقدر تمام می‌شود و پول نقد چقدر از ارزشش را از دست داده است.",
                   "Type an amount and pick two dates. Using the Statistical Centre's consumer price index, the tool shows what the same shopping costs at the second date and how much value the cash has lost."),
             how=[("h2", "فرمول", "The formula"),
                  ("fx", "معادل = مبلغ × شاخص زمان دوم ÷ شاخص زمان اول<br>تورم میانگین سالانه = (شاخص دوم ÷ شاخص اول) به توان (۱ ÷ تعداد سال‌ها) − ۱",
                   "Equivalent = amount × index at the second date ÷ index at the first<br>Average yearly inflation = (second index ÷ first index) to the power (1 ÷ years) − 1"),
                  ("h2", "شاخص از کجا می‌آید؟", "Where the index comes from"),
                  ("p", 'شاخص قیمت مصرف‌کننده را <a href="https://amar.org.ir/"' + GOV + '>مرکز آمار ایران</a> هر ماه اعلام می‌کند. این عدد قیمت یک سبد از کالاها و خدمات خانوار را نشان می‌دهد و میانگین سال ۱۴۰۰ در آن ۱۰۰ است. شاخص در ' + LAST[0] + " به " + fa(LAST_I, 1) + " رسید؛ یعنی همان سبد " + fa(LAST_I / 100, 1) + " برابرِ میانگین سال ۱۴۰۰ قیمت داشت.",
                   'The <a href="https://amar.org.ir/"' + GOV + '>Statistical Centre of Iran</a> publishes the consumer price index every month. It follows the price of a basket of household goods and services, with the average of the year 1400 set at 100. In ' + LAST[1] + " it reached " + en(LAST_I, 1) + ": the same basket cost " + en(LAST_I / 100, 1) + " times its average price in 1400 (2021/22)."),
                  ("p", "برای سال‌های ۱۳۹۵ تا ۱۴۰۴ میانگین سالانه آمده است و از آبان ۱۴۰۲ به بعد، عدد هر ماه هم هست. اگر زمان اول را «میانگین سال» بگذارید، وسط آن سال مبنای حساب است.",
                   "Yearly averages cover 1395 to 1404, and from Aban 1402 (Oct–Nov 2023) each month has its own figure. If you choose a yearly average, the middle of that year is the starting point."),
                  ("h2", "تورم شما با تورم رسمی یکی نیست", "Your inflation is not the official one"),
                  ("p", "شاخص، میانگین کشور است. اگر اجاره، خوراک یا درمان سهم بیشتری از خرج شما دارد، تورم شما هم فرق می‌کند. بانک مرکزی هم شاخص جداگانه‌ای برای شهرها منتشر می‌کند که عددهایش با مرکز آمار یکی نیست.",
                   "The index is a national average. If rent, food or medicine takes a larger share of your spending, your own inflation is different. The Central Bank also publishes its own index for cities, and its figures differ from the Statistical Centre's."),
                  ("h2", "تورم در برابر دلار و طلا", "Inflation against the dollar and gold"),
                  ("p", 'قیمت دلار، طلا و سکه همیشه همراه تورم جلو نمی‌رود؛ گاهی تندتر و گاهی کندتر است. قیمت هر ماه را در <a href="prices.html#when">قیمت در تاریخ خرید</a> ببینید و بازارها را در <a href="prices.html#compare">این نمودار</a> کنار هم بگذارید.',
                   'The dollar, gold and coins do not always move with inflation; at times they run ahead, at times they lag. See any month\'s price in <a href="prices.html#when">price on the day you bought</a>, and set the markets side by side in <a href="prices.html#compare">this chart</a>.')]),
        dict(slug="payroll-calculator", group="work", icon="M5 4h14v16H5z M8 8h8 M8 12h8 M8 16h4", app=app_pay,
             name=("حقوق خالص کارگر", "Take-home pay"),
             card=("فیش حقوقی ۱۴۰۵: مزد، مسکن، بن، اولاد، اضافه‌کاری، بیمه و مالیات", "The 1405 pay slip: wage, allowances, overtime, insurance and tax"),
             title=("محاسبه‌ی حقوق ۱۴۰۵؛ اضافه‌کاری، بیمه و خالص دریافتی | دیتومان", "Iran Salary Calculator 1405: Overtime and Net Pay | Ditoman"),
             desc=("حقوق خالص کارگران در سال ۱۴۰۵ را حساب کنید: مزد پایه، حق مسکن، بن، حق تأهل و اولاد، اضافه‌کاری، شب‌کاری، جمعه‌کاری و نوبت‌کاری، بیمه و مالیات.",
                   "Work out take-home pay in Iran for 1405: base wage, housing, food, marriage and child allowances, overtime, night, Friday and shift work, insurance and tax."),
             h1=("محاسبه‌ی حقوق خالص کارگران در سال ۱۴۰۵", "Iran take-home pay calculator, year 1405"),
             lede=("مزد پایه و وضعیت خود را وارد کنید تا فیش یک ماه را ببینید: مزایا، اضافه‌کاری، بیمه، مالیات و مبلغی که به حسابتان می‌آید. پیش‌فرض، حداقل مزد سال ۱۴۰۵ است.",
                   "Enter the base wage and your circumstances to see one month's pay slip: allowances, overtime, insurance, tax and what reaches your account. It starts from the 1405 minimum wage (March 2026 to March 2027)."),
             how=[("h2", "عددهای رسمی سال ۱۴۰۵", "The official figures for 1405"),
                  ("ul", [("حداقل مزد روزانه: ۵۵۴٬۱۸۵ تومان؛ برای ۳۰ روز ۱۶٬۶۲۵٬۵۵۰ تومان", "Daily minimum wage: 554,185 tomans; 16,625,550 for 30 days"),
                          ("حق مسکن: ۳٬۰۰۰٬۰۰۰ تومان در ماه", "Housing allowance: 3,000,000 tomans a month"),
                          ("بن کارگری (کمک‌هزینه‌ی اقلام مصرفی): ۲٬۲۰۰٬۰۰۰ تومان در ماه", "Food and household allowance (bon): 2,200,000 tomans a month"),
                          ("حق تأهل: ۵۰۰٬۰۰۰ تومان در ماه", "Marriage allowance: 500,000 tomans a month"),
                          ("حق اولاد: سه روز حداقل مزد، یعنی ۱٬۶۶۲٬۵۵۵ تومان برای هر فرزند؛ شرطش ۷۲۰ روز سابقه‌ی بیمه است", "Child allowance: three days of the minimum wage, 1,662,555 tomans for each child, after 720 days of insurance"),
                          ("پایه‌ی سنوات: ۵۰۰٬۰۰۰ تومان در ماه، پس از یک سال کار", "Seniority pay: 500,000 tomans a month, after one year of work")]),
                  ("p", 'این رقم‌ها از <a href="' + WAGE_LINK + '"' + GOV + ">مصوبه‌ی شورای عالی کار</a> برای سال ۱۴۰۵ است.", 'The figures come from the <a href="' + WAGE_LINK + '"' + GOV + ">Supreme Labour Council's decision</a> for 1405."),
                  ("h2", "اضافه‌کاری، شب، جمعه و نوبت", "Overtime, nights, Fridays and shifts"),
                  ("fx", "مزد هر ساعت = (مزد پایه + پایه‌ی سنوات) ÷ ۳۰ ÷ ۷٫۳۳<br>اضافه‌کاری (ماده‌ی ۵۹) = مزد ساعت × ۱٫۴<br>شب‌کاری (ماده‌ی ۵۸) = ۳۵ درصد بیشتر برای هر ساعت<br>کار جمعه (ماده‌ی ۶۲) = ۴۰ درصد بیشتر برای هر ساعت<br>نوبت‌کاری (ماده‌ی ۵۶) = ۱۰، ۱۵ یا ۲۲٫۵ درصد مزد ماه",
                   "Hourly wage = (base wage + seniority) ÷ 30 ÷ 7.33<br>Overtime (Article 59) = hourly wage × 1.4<br>Night work (Article 58) = 35% extra for each hour<br>Friday work (Article 62) = 40% extra for each hour<br>Shift work (Article 56) = 10, 15 or 22.5% of the month's wage"),
                  ("p", "اگر جمعه اضافه‌کاری کرده‌اید، ساعت‌ها را در هر دو کادر بنویسید: هم ۴۰ درصد اضافه‌کاری دارد و هم ۴۰ درصد جمعه‌کاری.", "If your overtime fell on a Friday, enter the hours in both boxes: the 40% for overtime and the 40% for Friday both apply."),
                  ("h2", "بیمه و مالیات", "Insurance and tax"),
                  ("p", 'سهم بیمه‌ی کارگر ۷ درصد است و از مزد و همه‌ی مزایا جز حق اولاد کم می‌شود؛ سقف دستمزد مشمول بیمه هفت برابر حداقل مزد است. کارفرما ۲۳ درصد دیگر می‌پردازد. مالیات پس از کسر بیمه حساب می‌شود و تا ۴۰ میلیون تومان در ماه صفر است؛ پله‌ها را در <a href="salary-tax-calculator.html">مالیات حقوق</a> ببینید.',
                   'The worker pays 7% insurance on the wage and every allowance except the child allowance, up to a ceiling of seven times the minimum wage. The employer pays another 23%. Tax is worked out after insurance and is zero up to 40 million tomans a month; the brackets are in the <a href="salary-tax-calculator.html">salary tax tool</a>.'),
                  ("h2", "اگر فیش شما فرق دارد", "If your pay slip differs"),
                  ("p", 'طرح طبقه‌بندی مشاغل، قرارداد و عرف کارگاه می‌تواند رقم‌ها را بالاتر ببرد، ولی مزد و مزایا نباید از حداقل قانون کمتر باشد. اگر اختلاف زیاد است، ریز محاسبه را از کارفرما بخواهید؛ اداره‌ی کار به شکایت مزدی رسیدگی می‌کند. برای پایان سال، <a href="eidi-severance-calculator.html">عیدی و سنوات</a> را ببینید.',
                   'A job-grading plan, your contract or workplace custom can raise the figures, but pay may not fall below the legal minimum. If the gap is large, ask your employer for the breakdown; the labour office hears wage complaints. For the end of the year, see <a href="eidi-severance-calculator.html">bonus and severance</a>.')]),
        dict(slug="eidi-severance-calculator", group="work", icon="M4 10h16v10H4z M3 6h18v4H3z M12 6v14 M12 6c-2-4-6-3-5 0 M12 6c2-4 6-3 5 0", app=app_eidi,
             name=("عیدی و سنوات", "Bonus and severance"),
             card=("عیدی پایان سال، سنوات و مرخصی مانده با مزد ۱۴۰۵", "New-year bonus, severance and unused leave at 1405 wages"),
             title=("محاسبه‌ی عیدی و سنوات ۱۴۰۵ با کف و سقف قانونی | دیتومان", "Iran Eidi and Severance Pay Calculator 1405 | Ditoman"),
             desc=("عیدی، سنوات و پول مرخصی مانده را با مزد خودتان حساب کنید. کف عیدی ۱۴۰۵ برای یک سال کامل ۳۳٬۲۵۱٬۱۰۰ تومان و سقف آن ۴۹٬۸۷۶٬۶۵۰ تومان است.",
                   "Work out the Iranian new-year bonus (eidi), severance and unused leave. For 1405 the bonus for a full year runs from 33,251,100 to 49,876,650 tomans."),
             h1=("محاسبه‌ی عیدی، سنوات و مرخصی مانده", "Eidi, severance and unused-leave calculator"),
             lede=("مزد ماهانه و روزهای کار امسال را وارد کنید تا عیدی قانونی، سنوات و پول مرخصی مانده را ببینید. کف و سقف عیدی سال ۱۴۰۵ در حساب آمده است.",
                   "Enter the monthly wage and the days worked this year to see the legal new-year bonus, severance and pay for unused leave. The 1405 floor and ceiling of the bonus are built in."),
             how=[("h2", "عیدی کارگران", "The new-year bonus (eidi)"),
                  ("p", "کارگران مشمول قانون کار برای یک سال کامل، ۶۰ روز مزد عیدی می‌گیرند و سقف آن ۹۰ روزِ حداقل مزد است. با حداقل مزد ۱۴۰۵، کف عیدی ۳۳٬۲۵۱٬۱۰۰ تومان و سقف آن ۴۹٬۸۷۶٬۶۵۰ تومان می‌شود. کارکرد کمتر از یک سال به نسبت روزها حساب می‌شود.",
                   "Workers covered by the Labour Code receive 60 days' wage for a full year, capped at 90 days of the minimum wage. At the 1405 minimum the bonus runs from 33,251,100 to 49,876,650 tomans. Less than a year is counted in proportion to the days worked."),
                  ("fx", "عیدی = ۶۰ × مزد روزانه × روزهای کار ÷ ۳۶۵؛ حداکثر ۹۰ × ۵۵۴٬۱۸۵ × روزهای کار ÷ ۳۶۵<br>سنوات = ۳۰ × آخرین مزد روزانه × سال‌های کار<br>مرخصی مانده = مزد روزانه × روزهای مانده",
                   "Bonus = 60 × daily wage × days worked ÷ 365, at most 90 × 554,185 × days worked ÷ 365<br>Severance = 30 × last daily wage × years of service<br>Unused leave = daily wage × days left"),
                  ("h2", "مالیات و بیمه", "Tax and insurance"),
                  ("p", 'عیدی تا یک‌دوازدهم معافیت سالانه‌ی حقوق مالیات ندارد؛ این رقم برای سال ۱۴۰۵، ۴۰ میلیون تومان است و فقط بخش بالاتر از آن مشمول مالیات می‌شود. از عیدی و سنوات حق بیمه کم نمی‌شود و سنوات مالیات هم ندارد.',
                   "The bonus is tax-free up to a twelfth of the yearly salary exemption: 40 million tomans in 1405. Only the part above that is taxed. No insurance is deducted from the bonus or the severance, and severance carries no tax."),
                  ("h2", "سنوات", "Severance"),
                  ("p", "سنوات هنگام پایان کار پرداخت می‌شود: برای هر سال، یک ماه از آخرین مزد. بعضی کارگاه‌ها آن را هر سال تسویه می‌کنند؛ در این صورت فقط سال‌هایی را بنویسید که هنوز نگرفته‌اید.",
                   "Severance is paid when the job ends: one month of the last wage for each year. Some workplaces settle it every year; in that case enter only the years you have not been paid for."),
                  ("h2", "مرخصی مانده", "Unused leave"),
                  ("p", "مرخصی سالانه با مزد، با احتساب چهار جمعه، یک ماه است و بیش از ۹ روز آن به سال بعد نمی‌رود. هنگام پایان کار، مزد روزهای مانده پرداخت می‌شود.",
                   "Paid yearly leave is one month including four Fridays, and no more than nine days of it can be carried into the next year. When the job ends, the days left are paid."),
                  ("h2", "کارمندان دولت و بازنشستگان", "State employees and pensioners"),
                  ("p", "عیدی کارمندان دولت و بازنشستگان رقم ثابتی است که هیئت وزیران در ماه‌های پایانی سال اعلام می‌کند و با این فرمول حساب نمی‌شود.",
                   "For state employees and pensioners the bonus is a fixed sum that the cabinet announces near the end of the year; this formula does not apply to them.")]),
        dict(slug="cheque-date-calculator", group="business", icon="M3 7h18v11H3z M6 11h7 M6 14h4 M16 14h2 M7 4v3 M17 4v3", app=app_ras,
             name=("راس‌گیری چک", "Average cheque date"),
             card=("میانگین سررسید چند چک، به تاریخ شمسی و میلادی", "The average due date of several cheques, in Solar and Gregorian dates"),
             title=("راس‌گیری چک آنلاین؛ میانگین سررسید چند چک | دیتومان", "Cheque Averaging: Average Due Date Calculator | Ditoman"),
             desc=("مبلغ و تاریخ چک‌ها را وارد کنید تا تاریخ راس را به شمسی و میلادی ببینید؛ همراه ارزش امروز چک‌ها با بازده ماهانه‌ی دلخواه. رایگان و بدون ثبت‌نام.",
                   "Enter the amounts and dates of several cheques to see their weighted average due date in the Solar and Gregorian calendars, and what they are worth today."),
             h1=("راس‌گیری چک: میانگین سررسید چند چک", "Average due date of several cheques"),
             lede=("مبلغ و تاریخ هر چک را بنویسید تا تاریخ راس را ببینید: روزی که اگر همه‌ی پول یک‌جا پرداخت شود، برای دو طرف با همین چک‌ها برابر است.",
                   "Enter the amount and date of each cheque to see the average date (ras): the day on which one single payment would be equal, for both sides, to all of these cheques."),
             how=[("h2", "راس چک چیست؟", "What the average date means"),
                  ("p", "وقتی به‌جای پول نقد چند چک با تاریخ‌های مختلف داده می‌شود، «راس» میانگین سررسید آن‌هاست و چک بزرگ‌تر وزن بیشتری دارد. با راس می‌شود دو پیشنهاد متفاوت را با یک عدد مقایسه کرد.",
                   "When a purchase is paid with several post-dated cheques, the ras is their average due date, with larger cheques weighing more. It lets two different offers be compared with one figure."),
                  ("fx", "راس (روز) = جمعِ (مبلغ هر چک × روز مانده تا سررسید) ÷ جمع مبلغ‌ها", "Average (days) = sum of (amount × days to the due date) ÷ sum of the amounts"),
                  ("p", "مثال: یک چک ۱۰۰ میلیونی برای ۳۰ روز دیگر و یک چک ۲۰۰ میلیونی برای ۹۰ روز دیگر. راس می‌شود (۱۰۰ × ۳۰ + ۲۰۰ × ۹۰) ÷ ۳۰۰ = ۷۰ روز.",
                   "Example: a cheque for 100 million in 30 days and one for 200 million in 90 days. The average is (100 × 30 + 200 × 90) ÷ 300 = 70 days."),
                  ("h2", "ارزش امروز چک‌ها", "What the cheques are worth today"),
                  ("p", "اگر بازده ماهانه‌ای را که از پول نقد انتظار دارید بنویسید، ابزار نشان می‌دهد این چک‌ها امروز به چه مبلغ نقدی می‌ارزد. این عدد هنگام گرفتن تخفیف خرید نقدی به کار می‌آید.",
                   "Enter the monthly return you expect on cash and the tool shows what the cheques are worth in cash today. It helps when you negotiate a discount for paying cash."),
                  ("h2", "پیش از گرفتن چک", "Before you accept a cheque"),
                  ("ul", [("وضعیت صادرکننده را در سامانه‌ی صیاد استعلام کنید و ثبت و تأیید چک را فراموش نکنید.", "Check the issuer's record in the Sayad system, and make sure the cheque is registered and confirmed there."),
                          ('روش ثبت و استعلام را در <a href="guide-sayad-cheque.html">راهنمای چک صیادی</a> ببینید.', 'How to register and check one is in the <a href="guide-sayad-cheque.html">Sayad cheque guide</a>.'),
                          ('مبلغ را به عدد و حروف یکسان بنویسید؛ ابزار <a href="number-to-words.html">مبلغ به حروف</a> کمک می‌کند.', 'Write the same amount in figures and in words; the <a href="number-to-words.html">amount in words</a> tool helps.')])]),
        dict(slug="installment-calculator", group="save", icon="M4 5h16v14H4z M4 9h16 M8 13h3 M8 16h3 M15 13l2 2 3-4", app=app_inst,
             name=("خرید قسطی", "Buying in instalments"),
             card=("نرخ سود پنهان خرید قسطی موبایل، خودرو و لوازم خانه", "The real yearly rate behind paying for a phone, car or appliance monthly"),
             title=("سود واقعی خرید قسطی؛ محاسبه‌ی نرخ پنهان اقساط | دیتومان", "Instalment Purchase Calculator: The Real Rate | Ditoman"),
             desc=("قیمت نقدی، پیش‌پرداخت و مبلغ قسط را وارد کنید تا ببینید خرید قسطی سالی چند درصد تمام می‌شود و چقدر بیشتر از قیمت نقدی می‌پردازید.",
                   "Enter the cash price, down payment and monthly instalment to see the real yearly rate of buying in instalments and how much more than the cash price you pay."),
             h1=("خرید قسطی: نرخ واقعی سود چقدر است؟", "Buying in instalments: what is the real rate?"),
             lede=("قیمت نقدی، پیش‌پرداخت، مبلغ هر قسط و تعداد قسط‌ها را بنویسید تا ببینید خرید قسطی سالی چند درصد برایتان تمام می‌شود و چقدر بیشتر از قیمت نقدی می‌پردازید.",
                   "Enter the cash price, the down payment, the instalment and the number of months to see what the purchase really costs a year, and how much more than the cash price you pay."),
             how=[("h2", "چرا «ماهی ۳ درصد» سالی ۳۶ درصد نیست؟", "Why \"3% a month\" is not 36% a year"),
                  ("p", "بسیاری از فروشنده‌ها سود را روی کل بدهی اولیه حساب می‌کنند، در حالی که شما هر ماه بخشی از بدهی را پس می‌دهید. بدهی ۱۰۰ میلیون تومانی در ۱۲ ماه با «ماهی ۳ درصد» می‌شود ۱۲ قسط ۱۱٬۳۳۳٬۳۳۳ تومانی. نرخ واقعی این خرید ماهی ۵٫۱ درصد و سالی ۸۱ درصد است.",
                   "Many sellers charge interest on the whole original debt, although you repay part of it every month. A debt of 100 million tomans over 12 months at \"3% a month\" becomes 12 instalments of 11,333,333 tomans. The real rate is 5.1% a month, or 81% a year."),
                  ("h2", "روش حساب", "How it is worked out"),
                  ("fx", "قیمت نقدی − پیش‌پرداخت = جمعِ (هر قسط ÷ (۱ + نرخ ماهانه) به توان شماره‌ی ماه)<br>نرخ واقعی سالانه = (۱ + نرخ ماهانه) به توان ۱۲ − ۱",
                   "Cash price − down payment = sum of (each instalment ÷ (1 + monthly rate) to the power of its month)<br>Real yearly rate = (1 + monthly rate) to the power 12 − 1"),
                  ("p", "ابزار نرخی را پیدا می‌کند که دو طرف این رابطه را برابر کند.", "The tool finds the rate that makes the two sides equal."),
                  ("h2", "قسطی بخریم یا نقد؟", "Instalments or cash?"),
                  ("p", 'نرخ واقعی را با بازدهی که از پولتان می‌گیرید و با نرخ <a href="loan-calculator.html">وام بانکی</a> مقایسه کنید. ردیف آخر نشان می‌دهد همین بدهی با وام ۲۳ درصدی چه قسطی داشت. در تورم بالا قسط‌های آخر سبک‌تر می‌شود؛ اثر تورم را در <a href="inflation-calculator.html">ابزار تورم</a> ببینید.',
                   'Compare the real rate with what your money earns elsewhere and with a <a href="loan-calculator.html">bank loan</a>. The last row shows the instalment the same debt would carry on a 23% loan. When inflation is high the last instalments weigh less; see the <a href="inflation-calculator.html">inflation tool</a>.'),
                  ("h2", "پیش از امضا", "Before you sign"),
                  ("ul", [("هزینه‌ی تشکیل پرونده، بیمه و ضمانت را به پیش‌پرداخت اضافه کنید تا نرخ درست دربیاید.", "Add file charges, insurance and guarantee costs to the down payment, so that the rate is right."),
                          ("جریمه‌ی دیرکرد و شرط تسویه‌ی زودتر را در قرارداد بخوانید.", "Read the late-payment penalty and the terms for settling early."),
                          ("قیمت نقدی را از دو سه فروشگاه دیگر هم بپرسید؛ گاهی قیمت نقدیِ اعلام‌شده بالاتر از بازار است.", "Ask two or three other shops for the cash price; sometimes the quoted cash price is above the market.")])]),
        dict(slug="gold-unit-converter", group="gold", icon="M12 4v16 M5 8h14 M5 8l-3 6h6z M19 8l-3 6h6z M8 20h8", app=app_gunit,
             name=("واحدهای طلا و مظنه", "Gold units and quote"),
             card=("مثقال، گرم، اونس و سوت به هم؛ تبدیل مظنه به قیمت هر گرم", "Mesghal, gram, ounce and sut; the market quote turned into a gram price"),
             title=("تبدیل مثقال به گرم و مظنه به قیمت طلای ۱۸ عیار | دیتومان", "Gold Units: Mesghal, Gram, Ounce and Quote | Ditoman"),
             desc=("مثقال، گرم، اونس، سوت، نخود و توله را به هم تبدیل کنید و مظنه‌ی بازار تهران را به قیمت هر گرم طلای ۱۸ عیار؛ با نرخ روز طلا.",
                   "Convert mesghal, gram, troy ounce, sut, nokhod and tola, and turn Tehran's market quote (mazanneh) into the price of a gram of 18k gold at today's rate."),
             h1=("تبدیل واحدهای طلا: مثقال، گرم، اونس و مظنه", "Gold unit converter: mesghal, gram, ounce and quote"),
             lede=("وزن طلا را از هر واحدی به واحدهای دیگر تبدیل کنید و ارزش آن را به نرخ روز ببینید. ابزار دوم، مظنه‌ی بازار را به قیمت هر گرم طلای ۱۸ عیار برمی‌گرداند.",
                   "Turn a weight of gold from any unit into the others and see its value at today's price. The second tool turns the market quote into the price of a gram of 18-carat gold."),
             how=[("h2", "هر واحد چند گرم است؟", "How many grams in each unit"),
                  ("ul", [("مثقال طلا (صیرفی): ۴٫۶۰۸۳ گرم", "Mesghal (goldsmiths'): 4.6083 grams"), ("اونس تروا: ۳۱٫۱۰۳۵ گرم", "Troy ounce: 31.1035 grams"), ("نخود: یک بیست‌وچهارم مثقال، ۰٫۱۹۲ گرم", "Nokhod: a 24th of a mesghal, 0.192 grams"),
                          ("سوت: یک هزارم گرم", "Sut: a thousandth of a gram"), ("توله: ۱۱٫۶۶۴ گرم؛ در بازار دبی و هند رایج است", "Tola: 11.664 grams, common in Dubai and India")]),
                  ("h2", "مظنه چیست؟", "What the quote (mazanneh) is"),
                  ("p", "مظنه قیمت یک مثقال طلای آب‌شده با عیار ۷۰۵ (نزدیک به ۱۷ عیار) است و بازار تهران قیمت طلا را با آن می‌گوید. برای رسیدن به قیمت هر گرم طلای ۱۸ عیار، مظنه را بر ۴٫۳۳۱۸ تقسیم کنید.",
                   "The mazanneh is the price of one mesghal of melted gold of 705 fineness, close to 17 carats, and it is how Tehran's market quotes gold. Divide it by 4.3318 to get the price of a gram of 18-carat gold."),
                  ("fx", "قیمت هر گرم ۱۸ عیار = مظنه × ۷۵۰ ÷ (۴٫۶۰۸۳ × ۷۰۵) = مظنه ÷ ۴٫۳۳۱۸<br>طلای خالص = وزن × عیار ÷ ۲۴", "18k gram price = quote × 750 ÷ (4.6083 × 705) = quote ÷ 4.3318<br>Pure gold = weight × carat ÷ 24"),
                  ("h2", "دو عددی که با هم اشتباه می‌شوند", "Two figures that get mixed up"),
                  ("p", "وزن یک مثقال همیشه ۴٫۶۰۸۳ گرم است، با هر عیاری. عدد ۴٫۳۳۱۸ فقط برای تبدیل قیمت مظنه به قیمت گرم ۱۸ عیار است، چون عیار این دو فرق دارد.",
                   "A mesghal always weighs 4.6083 grams, whatever the carat. The figure 4.3318 only turns the quoted price into the 18-carat gram price, because the two have different fineness."),
                  ("p", 'برای خرید از طلافروشی، اجرت و سود و مالیات هم هست: <a href="gold-calculator.html">قیمت طلا با اجرت</a>. نمودار قیمت: <a href="gold-18k-price.html">طلای ۱۸ عیار</a> و <a href="gold-ounce-price.html">اونس جهانی</a>.',
                   'A shop adds a making charge, profit and VAT: see the <a href="gold-calculator.html">gold price calculator</a>. Price charts: <a href="gold-18k-price.html">18-carat gold</a> and the <a href="gold-ounce-price.html">world ounce</a>.')]),
        dict(slug="savings-goal-calculator", group="save", icon="M5 21V4 M5 4h12l-3 4 3 4H5", app=app_goal,
             name=("هدف پس‌انداز", "Savings goal"),
             card=("چند ماه تا خرید خانه، خودرو یا طلا، وقتی قیمت هم بالا می‌رود", "How long until you can buy, while the price keeps rising"),
             title=("هدف پس‌انداز؛ چند ماه تا خرید خانه یا خودرو؟ | دیتومان", "Savings Goal Calculator with Rising Prices | Ditoman"),
             desc=("قیمت هدف و پس‌انداز ماهانه را وارد کنید تا ببینید چند ماه طول می‌کشد؛ با حساب‌کردن رشد قیمت، بازده پس‌انداز و افزایش سالانه‌ی پس‌انداز شما.",
                   "See how many months it takes to save for a home, a car or gold when the price itself keeps rising, and how much to put aside to get there on time."),
             h1=("هدف پس‌انداز: چقدر طول می‌کشد؟", "Savings goal: how long will it take?"),
             lede=("قیمت امروز چیزی که می‌خواهید و پس‌انداز خود را بنویسید. ابزار رشد قیمت را هم حساب می‌کند، چون در تورم بالا هدف هم جلو می‌رود.",
                   "Enter today's price of what you want and what you save. The tool also counts the rise in the price, because with high inflation the goal keeps moving."),
             how=[("h2", "روش حساب", "How it works"),
                  ("p", "هر ماه پس‌انداز تازه به پول شما اضافه می‌شود و موجودی با بازدهی که نوشته‌اید رشد می‌کند. هم‌زمان قیمت هدف هم بالا می‌رود. زمان رسیدن، اولین ماهی است که موجودی به قیمت برسد.",
                   "Each month the new saving is added and the balance grows at the return you entered, while the price of the goal rises too. The answer is the first month in which the balance reaches the price."),
                  ("fx", "موجودی ماه بعد = موجودی × (۱ + بازده سالانه) به توان ۱/۱۲ + پس‌انداز ماه<br>قیمت ماه بعد = قیمت × (۱ + رشد سالانه) به توان ۱/۱۲",
                   "Next month's balance = balance × (1 + yearly return) to the power 1/12 + monthly saving<br>Next month's price = price × (1 + yearly rise) to the power 1/12"),
                  ("h2", "چه نرخ‌هایی بنویسم؟", "Which rates to enter"),
                  ("p", 'آینده را کسی نمی‌داند و نرخ‌های این صفحه فرض است. برای رشد قیمت، تورم سال‌های گذشته را در <a href="inflation-calculator.html">ابزار تورم</a> ببینید و برای بازده، سود <a href="deposit-calculator.html">سپرده</a> یا گذشته‌ی طلا و دلار را در <a href="prices.html#compare">مقایسه‌ی بازارها</a>. بهتر است یک بار خوش‌بینانه و یک بار بدبینانه حساب کنید.',
                   'Nobody knows the future, and the rates here are assumptions. For the rise in prices, look at past years in the <a href="inflation-calculator.html">inflation tool</a>; for the return, at <a href="deposit-calculator.html">deposit</a> interest or the past of gold and the dollar in <a href="prices.html#compare">markets compared</a>. Try one hopeful and one cautious set.'),
                  ("h2", "وقتی هدف دورتر می‌شود", "When the goal moves away"),
                  ("p", "اگر قیمت تندتر از پس‌انداز بالا برود، ابزار می‌نویسد «نمی‌رسید». ردیف آخر نشان می‌دهد برای رسیدن در مدت دلخواه، از ماه اول چقدر باید کنار بگذارید.",
                   "If the price rises faster than your savings, the tool says the goal is out of reach. The last row shows how much to put aside from the first month to get there in the time you want.")]),
        dict(slug="capital-increase-calculator", group="market", icon="M4 20h16 M7 20v-6 M12 20V9 M17 20V4 M14 6l3-3 3 3", app=app_cap,
             name=("افزایش سرمایه و حق تقدم", "Capital increase and rights"),
             card=("قیمت تئوریک سهم پس از افزایش سرمایه و ارزش حق تقدم", "The theoretical share price after a capital increase, and the value of the rights"),
             title=("قیمت تئوریک سهم پس از افزایش سرمایه و حق تقدم | دیتومان", "Tehran Stocks: Capital Increase Price Calculator | Ditoman"),
             desc=("قیمت تئوریک سهم پس از افزایش سرمایه از آورده‌ی نقدی، سود انباشته یا تجدید ارزیابی، ارزش حق تقدم و پول لازم برای پذیره‌نویسی را حساب کنید.",
                   "Work out the theoretical price of a Tehran-listed share after a capital increase, the value of the rights and the money needed to take them up."),
             h1=("افزایش سرمایه: قیمت تئوریک سهم و ارزش حق تقدم", "Capital increase: theoretical price and value of the rights"),
             lede=("قیمت سهم پیش از مجمع و درصد افزایش سرمایه را وارد کنید تا قیمت تئوریک بازگشایی، ارزش حق تقدم و پولی را که برای پذیره‌نویسی لازم دارید ببینید.",
                   "Enter the share price before the meeting and the size of the increase to see the theoretical reopening price, the value of the rights and the money needed to take them up."),
             how=[("h2", "فرمول", "The formula"),
                  ("fx", "قیمت تئوریک = (قیمت پیش از مجمع − سود نقدی هر سهم + ۱۰۰ × درصد آورده‌ی نقدی) ÷ (۱ + درصد آورده‌ی نقدی + درصد سود انباشته یا تجدید ارزیابی)<br>ارزش حق تقدم = قیمت تئوریک − ۱۰۰ تومان",
                   "Theoretical price = (price before − dividend per share + 100 × cash %) ÷ (1 + cash % + retained-earnings or revaluation %)<br>Value of a right = theoretical price − 100 tomans"),
                  ("p", "۱۰۰ تومان (۱٬۰۰۰ ریال) ارزش اسمی هر سهم است و دارنده‌ی حق تقدم آن را برای هر سهم جدید می‌پردازد. مثال: سهم ۶۰۰ تومانی با ۲۰۰ درصد افزایش از آورده‌ی نقدی، به قیمت تئوریک ۲۶۶٫۷ تومان می‌رسد و هر حق تقدم ۱۶۶٫۷ تومان می‌ارزد.",
                   "The 100 tomans (1,000 rials) is the par value, which the holder of a right pays for each new share. Example: a 600-toman share with a 200% increase in cash has a theoretical price of 266.7 tomans, and each right is worth 166.7 tomans."),
                  ("h2", "سه راه افزایش سرمایه", "Three ways to raise capital"),
                  ("ul", [("آورده‌ی نقدی و مطالبات: حق تقدم می‌گیرید و برای هر سهم جدید ۱۰۰ تومان می‌پردازید.", "Cash and shareholders' claims: you receive rights and pay 100 tomans for each new share."),
                          ("سود انباشته یا اندوخته: شرکت سود سال‌های گذشته را به سهم جایزه تبدیل می‌کند و شما پولی نمی‌پردازید.", "Retained earnings or reserves: the company turns past profits into bonus shares and you pay nothing."),
                          ("تجدید ارزیابی دارایی‌ها: ارزش دفتری دارایی‌ها به‌روز می‌شود و سهم جدید می‌گیرید؛ پول تازه‌ای وارد شرکت نمی‌شود.", "Revaluation of assets: book values are brought up to date and you receive new shares; no new money enters the company.")]),
                  ("h2", "با افزایش سرمایه پولدارتر می‌شوم؟", "Does it make me richer?"),
                  ("p", 'خودِ افزایش سرمایه ارزش دارایی شما را عوض نمی‌کند: تعداد سهم بیشتر و قیمت هر سهم کمتر می‌شود. قیمت پس از بازگشایی به عرضه و تقاضا بستگی دارد و می‌تواند بالاتر یا پایین‌تر از قیمت تئوریک باشد. وضعیت بازار را در <a href="bourse.html">تالار بورس</a> ببینید.',
                   'The increase itself does not change what you own: there are more shares, each at a lower price. The price after reopening depends on supply and demand and can be above or below the theoretical one. Follow the market in the <a href="bourse.html">stock exchange hall</a>.'),
                  ("h2", "مهلت حق تقدم", "The deadline for rights"),
                  ("p", "پذیره‌نویسی حق تقدم مهلت دارد، معمولاً ۶۰ روز. تا پایان مهلت باید مبلغ اسمی را بپردازید یا حق تقدم را بفروشید. تاریخ دقیق در اطلاعیه‌ی شرکت در سامانه‌ی کدال آمده است.",
                   "Rights must be taken up within a set period, usually 60 days: by then you either pay the par value or sell the rights. The exact dates are in the company's notice on the Codal disclosure system.")]),
        dict(slug="treasury-yield-calculator", group="market", icon="M4 7h16v11H4z M12 10a2.5 2.5 0 1 0 0 5 2.5 2.5 0 0 0 0-5z M7 7v11 M17 7v11", app=app_ytm,
             name=("بازده اسناد خزانه", "Treasury bill yield"),
             card=("بازده سالانه‌ی اخزا و اوراق بدون کوپن تا سررسید", "Yearly yield to maturity of Islamic Treasury bills and other zero-coupon paper"),
             title=("محاسبه‌ی بازده اسناد خزانه‌ی اسلامی (اخزا) | دیتومان", "Iran Treasury Bill Yield to Maturity Calculator | Ditoman"),
             desc=("قیمت و سررسید اخزا را وارد کنید تا بازده مؤثر و ساده‌ی سالانه، تعداد ورقه با پول شما و سود تا سررسید را ببینید و با سپرده‌ی بانکی مقایسه کنید.",
                   "Enter the price and maturity of an Islamic Treasury bill (Akhza) to see its effective and simple yearly yield, how many you can buy and the profit at maturity."),
             h1=("بازده اسناد خزانه‌ی اسلامی (اخزا) تا سررسید", "Islamic Treasury bills: yield to maturity"),
             lede=("قیمت امروز و تاریخ سررسید ورقه را بنویسید تا بازده سالانه‌ی آن را ببینید و با سود سپرده یا صندوق درآمد ثابت مقایسه کنید.",
                   "Enter today's price and the maturity date to see the yearly yield, and compare it with a deposit or a fixed-income fund."),
             how=[("h2", "اسناد خزانه چیست؟", "What Treasury bills are"),
                  ("p", "دولت بدهی خود به پیمانکاران را با این اوراق می‌پردازد و آن‌ها ورقه را در بازار می‌فروشند. ورقه سود میان‌دوره‌ای ندارد: ارزان‌تر از ارزش اسمی خریده می‌شود و در سررسید، ارزش اسمی آن (۱۰۰ هزار تومان) به حساب دارنده می‌آید. سود شما همین فاصله است.",
                   "The government pays contractors with these bills, and the contractors sell them on the market. A bill pays no interest along the way: it is bought below its face value, and at maturity the holder receives the face value of 100,000 tomans. The difference is your profit."),
                  ("fx", "بازده مؤثر سالانه = (ارزش اسمی ÷ قیمت خرید با کارمزد) به توان (۳۶۵ ÷ روز تا سررسید) − ۱<br>بازده ساده‌ی سالانه = (ارزش اسمی ÷ قیمت خرید با کارمزد − ۱) × ۳۶۵ ÷ روز تا سررسید",
                   "Effective yearly yield = (face value ÷ price with fee) to the power (365 ÷ days to maturity) − 1<br>Simple yearly return = (face value ÷ price with fee − 1) × 365 ÷ days to maturity"),
                  ("h2", "کدام عدد را مقایسه کنم؟", "Which figure to compare"),
                  ("p", 'نرخی که برای اخزا گفته می‌شود معمولاً بازده مؤثر (YTM) است. سود سپرده‌ی بانکی نرخ ساده‌ای است که ماهانه پرداخت می‌شود؛ پیش از مقایسه، نرخ مؤثر آن را در <a href="deposit-calculator.html">سود سپرده</a> با گزینه‌ی مرکب ببینید.',
                   'The rate quoted for these bills is usually the effective yield (YTM). Bank deposit interest is a simple rate paid monthly; before comparing, find its effective rate in the <a href="deposit-calculator.html">deposit tool</a> with the compound option.'),
                  ("h2", "ریسک‌ها", "The risks"),
                  ("p", "اگر تا سررسید نگه دارید، مبلغ دریافتی از پیش معلوم است. اگر زودتر بفروشید، قیمت همان روز بازار ملاک است و با بالا رفتن نرخ‌ها قیمت ورقه پایین می‌آید. تورم هم مهم است: بازدهی کمتر از <a href=\"inflation-calculator.html\">تورم</a> یعنی قدرت خرید پولتان کم می‌شود.",
                   "Held to maturity, the sum you receive is known in advance. Sold earlier, it brings that day's market price, which falls when rates rise. Inflation matters too: a yield below <a href=\"inflation-calculator.html\">inflation</a> means your money buys less."),
                  ("p", "این فرمول برای اوراق کوپن‌دار مثل مرابحه کافی نیست، چون سودهای میان‌دوره‌ای هم باید در حساب بیاید.", "The formula is not enough for paper with coupons, such as murabaha bonds, because the interim payments have to be counted as well.")]),
        dict(slug="remittance-calculator", group="gold", icon="M3 12h14 M13 7l5 5-5 5 M20 5v14", app=app_remit,
             name=("مقایسه‌ی حواله", "Compare transfers"),
             card=("دو پیشنهاد حواله کنار هم: نرخ، کارمزد ثابت و کارمزد درصدی", "Two offers to send money side by side: rate, fixed fee and percentage"),
             title=("مقایسه‌ی حواله‌ی ارز به ایران؛ نرخ و کارمزد صرافی‌ها | دیتومان", "Sending Money to Iran: Compare Rates and Fees | Ditoman"),
             desc=("دو پیشنهاد حواله را با هم مقایسه کنید: چند تومان به دست گیرنده می‌رسد و هزینه‌ی پنهان نرخ و کارمزد در برابر بازار آزاد چقدر است.",
                   "Compare two offers for sending money to Iran: how many tomans reach the recipient, and what the rate and fees really cost against Tehran's open market."),
             h1=("کدام حواله به‌صرفه‌تر است؟", "Which transfer delivers more?"),
             lede=("مبلغ ارز و دو پیشنهادی را که گرفته‌اید بنویسید: نرخ، کارمزد ثابت و کارمزد درصدی. ابزار نشان می‌دهد با هر کدام چند تومان به دست گیرنده می‌رسد و هزینه‌ی پنهان آن چقدر است.",
                   "Enter the amount and the two offers you were given: rate, fixed fee and percentage fee. The tool shows how many tomans each one delivers and what it really costs."),
             how=[("h2", "هزینه‌ی واقعی حواله", "What a transfer really costs"),
                  ("p", "حواله دو هزینه دارد: کارمزدی که روی کاغذ می‌بینید و فاصله‌ی نرخ صرافی با نرخ بازار. «بدون کارمزد» گاهی یعنی همه‌ی هزینه در نرخ پنهان شده است.",
                   "A transfer has two costs: the fee you see on paper, and the gap between the shop's rate and the market. \"No fee\" sometimes means that the whole cost is hidden in the rate."),
                  ("fx", "دریافتی = (مبلغ − کارمزد ثابت) × (۱ − درصد کارمزد) × نرخ پیشنهادی<br>هزینه‌ی واقعی = مبلغ × نرخ بازار آزاد − دریافتی", "Received = (amount − fixed fee) × (1 − percentage fee) × offered rate<br>Real cost = amount × open-market rate − received"),
                  ("h2", "مبلغ کم یا زیاد؟", "Small sums and large ones"),
                  ("p", "کارمزد ثابت روی مبلغ کوچک سنگین است و روی مبلغ بزرگ تقریباً به چشم نمی‌آید. همیشه با مبلغ واقعی خودتان حساب کنید؛ پیشنهادی که برای ۲۰۰ یورو بهتر است، شاید برای ۵ هزار یورو بهتر نباشد.",
                   "A fixed fee is heavy on a small sum and almost invisible on a large one. Always use your real amount: the offer that wins for 200 euros may lose for 5,000."),
                  ("h2", "پیش از فرستادن پول", "Before you send"),
                  ("ul", [("نرخ را کتبی بگیرید و بپرسید تا چه ساعتی معتبر است.", "Get the rate in writing and ask until when it holds."),
                          ("زمان رسیدن پول و شیوه‌ی پرداخت به گیرنده را بپرسید.", "Ask when the money arrives and how the recipient is paid."),
                          ("سراغ صرافی مجاز بروید، رسید بگیرید و مقررات کشوری را که از آن پول می‌فرستید رعایت کنید.", "Use a licensed exchange, keep the receipt, and follow the rules of the country you send from.")]),
                  ("p", 'نرخ روز ارزها: <a href="usd-price.html">دلار</a>، <a href="eur-price.html">یورو</a>، <a href="gbp-price.html">پوند</a>، <a href="aed-price.html">درهم</a> و <a href="try-price.html">لیر</a>. تبدیل ساده‌ی یک مبلغ در <a href="currency-converter.html">مبدل ارز</a> است.',
                   'Today\'s rates: <a href="usd-price.html">dollar</a>, <a href="eur-price.html">euro</a>, <a href="gbp-price.html">pound</a>, <a href="aed-price.html">dirham</a> and <a href="try-price.html">lira</a>. For a plain conversion use the <a href="currency-converter.html">currency converter</a>.')]),
    ]
