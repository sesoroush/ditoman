LESSON = {
    "slug": "lesson49",
    "number": 49,
    "minutes": 6,
    "badge": ("Markets • Costs", "بازار • هزینه‌ها"),
    "title": ("Hidden Costs: Fees, Spread and Slippage", "هزینه‌های پنهان: کارمزد، اسپرد و لغزش قیمت"),
    "subtitle": (
        "The price on the screen is rarely the price you pay. This lesson separates the three costs that sit between them and shows, with numbers, how a large order in a small market pays more.",
        "قیمتی که روی صفحه می‌بینید به‌ندرت همان قیمتی است که می‌پردازید. این درس سه هزینه‌ای را که میانشان نشسته از هم جدا می‌کند و با عدد نشان می‌دهد چرا سفارش بزرگ در بازار کوچک گران‌تر تمام می‌شود.",
    ),
    "en": """
Parisa sees a price of 2,000 on the screen and spends 20,000 expecting 10 units. She receives 9.07. Nothing was stolen and nothing broke. She met the three hidden costs of trading.

## Cost one: the fee
The fee is the visible part: a percentage the exchange or the pool takes on each trade, plus, on a blockchain, the network fee for the transaction. In the classic Uniswap version 2 design, each swap pays 0.3 percent to the pool.

Fees are usually listed. The next two costs usually are not.

## Cost two: the spread
On an exchange there is a buying price and a selling price. The gap between them is the spread. If you can buy at 2,010 and sell at 1,990, buying and immediately selling would lose 20, about 1 percent, without the price moving at all.

Busy markets have narrow spreads. Quiet ones have wide spreads.

## Cost three: slippage
Slippage is how far the price moves against you while your own order fills. Large orders eat through the cheaper offers first and then pay more for the rest.

In a pool priced by x × y = k, as Lesson 32 explained, the effect can be calculated exactly.

[[fig]]

## Working through the pool example
A pool holds 100 ETH and 200,000 USDT, so the price is 2,000. Spending 2,000 USDT gets about 0.990 ETH: an average price of 2,020, about 1 percent worse than the screen, before the fee.

Spending 20,000 USDT gets about 9.09 ETH: an average price of 2,200, about 10 percent worse. With the 0.3 percent fee taken first, Parisa got about 9.07.

## How to pay less
Compare the total you receive, not the headline price. Split large orders, or use markets with more liquidity. On decentralised exchanges, set a maximum slippage so the trade cancels instead of filling at a bad price. And avoid trading at quiet hours in thin markets when you can wait.

##! What to take from this
Three costs sit between the screen price and your price: fee, spread and slippage.

The spread is the gap between buying and selling prices.

Slippage grows with order size relative to market depth.

In a 100 ETH pool, a 20,000 USDT purchase pays about 10 percent above the screen price.

Compare what you receive, set slippage limits, and split large orders.
""",
    "fa": """
پریسا قیمت ۲٬۰۰۰ را روی صفحه می‌بیند و ۲۰٬۰۰۰ خرج می‌کند به امید ۱۰ واحد. ۹٫۰۷ واحد می‌گیرد. چیزی دزدیده نشده و چیزی خراب نشده. او با سه هزینه‌ی پنهان معامله روبه‌رو شده.

## هزینه‌ی اول: کارمزد
کارمزد بخش دیدنی است: درصدی که صرافی یا استخر از هر معامله برمی‌دارد، به‌علاوه‌ی کارمزد شبکه برای تراکنش روی بلاکچین. در طرح کلاسیک نسخه‌ی ۲ یونی‌سواپ، هر معامله ۰٫۳ درصد به استخر می‌دهد.

کارمزدها معمولاً اعلام می‌شوند. دو هزینه‌ی بعدی معمولاً نه.

## هزینه‌ی دوم: اسپرد
در صرافی یک قیمت خرید و یک قیمت فروش هست. فاصله‌ی این دو اسپرد است. اگر بتوانید به ۲٬۰۱۰ بخرید و به ۱٬۹۹۰ بفروشید، خریدن و بلافاصله فروختن ۲۰ واحد، حدود ۱ درصد، ضرر می‌دهد بی‌آن‌که قیمت اصلاً تکان بخورد.

بازارهای شلوغ اسپرد باریک دارند. بازارهای خلوت اسپرد پهن.

## هزینه‌ی سوم: لغزش قیمت
لغزش یعنی قیمت تا وقتی سفارش خودتان پر می‌شود چقدر به ضررتان جابه‌جا می‌شود. سفارش بزرگ اول پیشنهادهای ارزان‌تر را می‌خورد و برای بقیه بیشتر می‌پردازد.

در استخری که با `x × y = k` قیمت می‌دهد، همان‌طور که درس ۳۲ توضیح داد، این اثر را می‌شود دقیق حساب کرد.

[[fig]]

## مثال استخر را حساب کنیم
استخری ۱۰۰ اتر و ۲۰۰٬۰۰۰ تتر دارد، پس قیمت ۲٬۰۰۰ است. خرج کردن ۲٬۰۰۰ تتر حدود ۰٫۹۹۰ اتر می‌دهد: میانگین قیمت ۲٬۰۲۰، حدود ۱ درصد بدتر از صفحه، پیش از کارمزد.

خرج کردن ۲۰٬۰۰۰ تتر حدود ۹٫۰۹ اتر می‌دهد: میانگین قیمت ۲٬۲۰۰، حدود ۱۰ درصد بدتر. با کسر ۰٫۳ درصد کارمزد در ابتدا، سهم پریسا حدود ۹٫۰۷ شد.

## چطور کمتر بپردازیم
مبلغ کلی را که دریافت می‌کنید مقایسه کنید، نه قیمت تیتر را. سفارش بزرگ را تقسیم کنید یا از بازارهای پرنقدینگی‌تر استفاده کنید. در صرافی غیرمتمرکز حداکثر لغزش را تعیین کنید تا معامله به‌جای پر شدن در قیمت بد لغو شود. و هر وقت می‌توانید صبر کنید، در ساعت‌های خلوت در بازارهای کم‌عمق معامله نکنید.

##! چه برداشتی کنیم
سه هزینه میان قیمت صفحه و قیمت شما نشسته: کارمزد، اسپرد و لغزش.

اسپرد فاصله‌ی قیمت خرید و فروش است.

لغزش با بزرگی سفارش نسبت به عمق بازار بیشتر می‌شود.

در استخری با ۱۰۰ اتر، خرید ۲۰٬۰۰۰ تتری حدود ۱۰ درصد بالاتر از قیمت صفحه تمام می‌شود.

مبلغ دریافتی را مقایسه کنید، سقف لغزش بگذارید و سفارش بزرگ را تقسیم کنید.
""",
    "fig": {
        "type": "table",
        "title": ("Buying from a pool of 100 ETH and 200,000 USDT (screen price 2,000)", "خرید از استخری با ۱۰۰ اتر و ۲۰۰٬۰۰۰ تتر (قیمت صفحه ۲٬۰۰۰)"),
        "cols": [("Spend (USDT)", "خرج (تتر)"), ("ETH received, before fee", "اتر دریافتی، پیش از کارمزد"), ("Average price", "میانگین قیمت"), ("Worse than screen", "بدتر از صفحه")],
        "rows": [
            [("2,000", "۲٬۰۰۰"), ("0.990", "۰٫۹۹۰"), ("2,020", "۲٬۰۲۰"), ("1%", "۱٪")],
            [("10,000", "۱۰٬۰۰۰"), ("4.762", "۴٫۷۶۲"), ("2,100", "۲٬۱۰۰"), ("5%", "۵٪")],
            [("20,000", "۲۰٬۰۰۰"), ("9.091", "۹٫۰۹۱"), ("2,200", "۲٬۲۰۰"), ("10%", "۱۰٪")],
        ],
    },
    "related": {
        "title": ("Two lessons that connect", "دو درس مرتبط"),
        "text": (
            "Lesson 32 explains how a pool sets prices. Lesson 37 explains liquidity and trading volume.",
            "درس ۳۲ توضیح می‌دهد استخر چطور قیمت می‌دهد. درس ۳۷ نقدشوندگی و حجم معامله را توضیح می‌دهد.",
        ),
        "links": [("lesson32.html", "Centralised or decentralised exchange", "صرافی متمرکز یا غیرمتمرکز"), ("lesson37.html", "Market cap and volume", "ارزش بازار و حجم معامله")],
    },
    "concepts": (
        ["Trading fee", "Network fee", "Spread", "Slippage", "Price impact", "Slippage limit"],
        ["کارمزد معامله", "کارمزد شبکه", "اسپرد", "لغزش قیمت", "اثر قیمتی", "سقف لغزش"],
    ),
    "objectives": (
        ["Separate fee, spread and slippage.", "Compute a spread cost.", "Compute slippage in a pool.", "Explain why size matters.", "Use ways to pay less."],
        ["کارمزد، اسپرد و لغزش را از هم جدا کنید.", "هزینه‌ی اسپرد را حساب کنید.", "لغزش را در استخر حساب کنید.", "توضیح بدهید چرا اندازه‌ی سفارش مهم است.", "از راه‌های کمتر پرداختن استفاده کنید."],
    ),
    "quiz": [
        {"q": ("Buy at 2,010, sell at 1,990. The spread is:", "خرید ۲٬۰۱۰، فروش ۱٬۹۹۰. اسپرد چقدر است؟"),
         "options": [("20, about 1 percent", "۲۰، حدود ۱ درصد"), ("2,000", "۲٬۰۰۰"), ("Zero", "صفر")], "answer": 0},
        {"q": ("Slippage is:", "لغزش قیمت یعنی:"),
         "options": [("How far the price moves against you while your order fills", "چقدر قیمت تا پر شدن سفارشتان به ضررتان جابه‌جا می‌شود"), ("A type of wallet", "نوعی کیف پول"), ("The network fee", "کارمزد شبکه")], "answer": 0},
        {"q": ("In the 100 ETH pool, spending 20,000 USDT gives an average price of about:", "در استخر ۱۰۰ اتری، خرج کردن ۲۰٬۰۰۰ تتر میانگین قیمت حدوداً چقدر می‌دهد؟"),
         "options": [("2,200", "۲٬۲۰۰"), ("2,000", "۲٬۰۰۰"), ("1,800", "۱٬۸۰۰")], "answer": 0},
        {"q": ("What does a slippage limit do?", "سقف لغزش چه کار می‌کند؟"),
         "options": [("Cancels the trade instead of filling at a bad price", "به‌جای پر شدن در قیمت بد، معامله را لغو می‌کند"), ("Removes all fees", "همه‌ی کارمزدها را حذف می‌کند"), ("Guarantees profit", "سود را تضمین می‌کند")], "answer": 0},
        {"q": ("What should you compare between two places to trade?", "میان دو جای معامله چه چیزی را مقایسه کنیم؟"),
         "options": [("The total amount you receive", "مبلغ کلی که دریافت می‌کنید"), ("The headline price only", "فقط قیمت تیتر"), ("The logo", "لوگو")], "answer": 0},
    ],
    "sources": [
        ("https://app.uniswap.org/whitepaper.pdf", "Uniswap v2 core whitepaper (constant product formula, 0.30% swap fee)"),
        ("https://www.investor.gov/introduction-investing/investing-basics/glossary/bid-ask-spread", "Investor.gov (US SEC): bid-ask spread"),
    ],
    "source_note": (
        "The pool table is our own arithmetic with x × y = k: ETH received = 100 − 20,000,000 ÷ (200,000 + spend), before the 0.3% fee. Not investment advice.",
        "جدول استخر حساب خودمان با `x × y = k` است: اتر دریافتی = ۱۰۰ − ۲۰٬۰۰۰٬۰۰۰ ÷ (۲۰۰٬۰۰۰ + مبلغ خرج)، پیش از کارمزد ۰٫۳٪. توصیه‌ی سرمایه‌گذاری نیست.",
    ),
}
