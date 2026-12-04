LESSON = {
    "slug": "lesson33",
    "number": 33,
    "minutes": 7,
    "badge": ("Safe crypto • Liquidity", "کریپتوی امن • نقدینگی"),
    "title": ("Impermanent Loss: What Do We Risk When We Provide Liquidity?", "ضرر ناپایدار: وقتی نقدینگی می‌دهیم چه چیزی را به خطر می‌اندازیم؟"),
    "subtitle": (
        "Putting two tokens into a pool earns fees. But when prices move, the pool can leave you with less than if you had simply held the tokens. This lesson works through the numbers.",
        "گذاشتن دو توکن در استخر کارمزد می‌آورد. ولی وقتی قیمت‌ها جابه‌جا می‌شوند، استخر ممکن است شما را با چیزی کمتر از نگه داشتن ساده‌ی همان توکن‌ها تنها بگذارد. این درس عددها را با هم حساب می‌کند.",
    ),
    "en": """
Mina reads that a pool pays fees to everyone who adds liquidity. It sounds like interest on a deposit. She puts in two tokens and expects the fees to be her only surprise.

There is a second surprise, and it has a name: impermanent loss.

## Where the fees come from
As Lesson 32 explained, a decentralised exchange pool holds two tokens and prices them with a formula such as x × y = k. Every swap pays a small fee to the people who supplied the tokens. That is the reward for providing liquidity.

## What happens when the price moves
When the price of one token rises outside the pool, traders buy it from the pool until the pool's price matches. The pool ends up holding less of the token that went up and more of the one that did not.

So the pool keeps selling the winner and buying the other one, automatically.

## A worked example
Mina deposits 1 ETH and 2,000 USDT when 1 ETH is 2,000 USDT. Her deposit is worth 4,000 USDT.

ETH doubles to 4,000 USDT. Traders rebalance the pool. Her share is now about 0.707 ETH and 2,828 USDT, worth about 5,657 USDT.

Had she just held 1 ETH and 2,000 USDT, she would have 6,000 USDT. The difference, about 343 USDT or 5.7 percent, is the impermanent loss, before fees.

[[fig]]

## Why "impermanent"
If the price returns to where it was when she deposited, the loss disappears. It only becomes permanent when she withdraws while the price is different.

The name can mislead: the loss is real at the moment of withdrawal.

## Direction does not matter
The loss depends on how far the price ratio moves, not on which way. A halving of the price gives the same 5.7 percent as a doubling.

## Fees against the loss
Whether providing liquidity pays depends on whether the fees earned are larger than the impermanent loss. Pools of two stablecoins move little and lose little. Pools of a volatile token against a stablecoin can lose a lot in a strong move.

Uniswap's own documentation explains that liquidity providers can end up worse off than simply holding, depending on price moves and fees.

##! What to take from this
A pool keeps rebalancing, selling the token that rises.

If prices move, the pool can be worth less than simply holding: that gap is impermanent loss.

A doubling or a halving of the price ratio gives about 5.7 percent; a 4× move gives 20 percent.

The loss becomes permanent when you withdraw at a different price.

Compare expected fees with the possible loss before providing liquidity.
""",
    "fa": """
مینا می‌خواند که استخر به هر کسی که نقدینگی بگذارد کارمزد می‌دهد. شبیه سود سپرده به نظر می‌رسد. دو توکن می‌گذارد و انتظار دارد کارمزد تنها غافلگیری‌اش باشد.

غافلگیری دومی هم هست و اسم دارد: ضرر ناپایدار.

## کارمزد از کجا می‌آید
همان‌طور که درس ۳۲ توضیح داد، استخر صرافی غیرمتمرکز دو توکن نگه می‌دارد و با فرمولی مثل `x × y = k` قیمت می‌دهد. هر معامله کارمزد کوچکی به کسانی می‌دهد که توکن‌ها را گذاشته‌اند. این پاداش تأمین نقدینگی است.

## وقتی قیمت جابه‌جا می‌شود چه می‌شود
وقتی قیمت یکی از توکن‌ها بیرون از استخر بالا می‌رود، معامله‌گرها آن را از استخر می‌خرند تا قیمت استخر هم برسد. استخر در نهایت از توکنی که گران شده کمتر و از دیگری بیشتر دارد.

یعنی استخر خودکار برنده را می‌فروشد و آن یکی را می‌خرد.

## یک مثال عددی
مینا ۱ اتر و ۲٬۰۰۰ تتر می‌گذارد، وقتی هر اتر ۲٬۰۰۰ تتر است. سپرده‌اش ۴٬۰۰۰ تتر می‌ارزد.

اتر دو برابر می‌شود و به ۴٬۰۰۰ تتر می‌رسد. معامله‌گرها استخر را تراز می‌کنند. سهم او حالا حدود ۰٫۷۰۷ اتر و ۲٬۸۲۸ تتر است که حدود ۵٬۶۵۷ تتر می‌ارزد.

اگر فقط ۱ اتر و ۲٬۰۰۰ تتر را نگه داشته بود، ۶٬۰۰۰ تتر داشت. تفاوت، حدود ۳۴۳ تتر یا ۵٫۷ درصد، همان ضرر ناپایدار است، پیش از حساب کارمزد.

[[fig]]

## چرا «ناپایدار»
اگر قیمت به همان جایی برگردد که هنگام سپرده بود، این ضرر از بین می‌رود. فقط وقتی دائمی می‌شود که در قیمتی متفاوت برداشت کند.

اسمش می‌تواند گمراه کند: ضرر در لحظه‌ی برداشت واقعی است.

## جهت حرکت فرقی نمی‌کند
ضرر به این بستگی دارد که نسبت قیمت چقدر جابه‌جا شود، نه به کدام طرف. نصف شدن قیمت همان ۵٫۷ درصد دو برابر شدن را می‌دهد.

## کارمزد در برابر ضرر
این‌که تأمین نقدینگی می‌صرفد یا نه به این بستگی دارد که کارمزد به‌دست‌آمده از ضرر ناپایدار بیشتر باشد. استخر دو استیبل‌کوین کم تکان می‌خورد و کم ضرر می‌کند. استخر یک توکن پرنوسان در برابر استیبل‌کوین در یک حرکت تند می‌تواند زیاد ضرر کند.

مستندات خود یونی‌سواپ توضیح می‌دهد که تأمین‌کننده‌ی نقدینگی بسته به حرکت قیمت و کارمزد ممکن است از نگه داشتن ساده وضع بدتری پیدا کند.

##! چه برداشتی کنیم
استخر مدام خودش را تراز می‌کند و توکنی را که بالا می‌رود می‌فروشد.

اگر قیمت‌ها جابه‌جا شوند، استخر ممکن است از نگه داشتن ساده کمتر بیرزد: این فاصله ضرر ناپایدار است.

دو برابر یا نصف شدن نسبت قیمت حدود ۵٫۷ درصد ضرر می‌دهد؛ حرکت چهار برابری ۲۰ درصد.

ضرر وقتی دائمی می‌شود که در قیمتی متفاوت برداشت کنید.

پیش از تأمین نقدینگی، کارمزد مورد انتظار را با ضرر احتمالی مقایسه کنید.
""",
    "fig": {
        "type": "table",
        "title": ("Impermanent loss by price move (before fees)", "ضرر ناپایدار بر اساس حرکت قیمت (پیش از کارمزد)"),
        "cols": [("Price ratio change", "تغییر نسبت قیمت"), ("Loss against holding", "ضرر در برابر نگه داشتن")],
        "rows": [
            [("1.25×", "۱٫۲۵ برابر"), ("0.6%", "۰٫۶٪")],
            [("1.5×", "۱٫۵ برابر"), ("2.0%", "۲٫۰٪")],
            [("2× (or halved)", "۲ برابر (یا نصف)"), ("5.7%", "۵٫۷٪")],
            [("3×", "۳ برابر"), ("13.4%", "۱۳٫۴٪")],
            [("4×", "۴ برابر"), ("20.0%", "۲۰٫۰٪")],
            [("5×", "۵ برابر"), ("25.5%", "۲۵٫۵٪")],
        ],
    },
    "related": {
        "title": ("Two lessons that connect", "دو درس مرتبط"),
        "text": (
            "Lesson 32 explains how a pool prices tokens. Lesson 9 explains what a liquidity lock does and does not guarantee.",
            "درس ۳۲ توضیح می‌دهد استخر چطور قیمت می‌دهد. درس ۹ توضیح می‌دهد قفل نقدینگی چه چیزی را تضمین می‌کند و چه چیزی را نه.",
        ),
        "links": [("lesson32.html", "Centralised or decentralised exchange", "صرافی متمرکز یا غیرمتمرکز"), ("lesson09.html", "What a liquidity lock means", "قفل لیکوئیدیتی یعنی چه")],
    },
    "concepts": (
        ["Liquidity provider", "Pool rebalancing", "Impermanent loss", "Price ratio", "Swap fees", "Withdrawal"],
        ["تأمین‌کننده‌ی نقدینگی", "تراز شدن استخر", "ضرر ناپایدار", "نسبت قیمت", "کارمزد معامله", "برداشت"],
    ),
    "objectives": (
        ["Explain how a pool rebalances.", "Work out impermanent loss for a doubling.", "Say why the loss is called impermanent.", "Show that direction does not matter.", "Weigh fees against the loss."],
        ["توضیح بدهید استخر چطور خودش را تراز می‌کند.", "ضرر ناپایدار را برای دو برابر شدن حساب کنید.", "بگویید چرا اسمش ناپایدار است.", "نشان بدهید جهت حرکت فرقی نمی‌کند.", "کارمزد را با ضرر مقایسه کنید."],
    ),
    "quiz": [
        {"q": ("When a token's price rises outside the pool, the pool ends up with:", "وقتی قیمت توکنی بیرون از استخر بالا می‌رود، استخر در نهایت:"),
         "options": [("Less of that token", "از آن توکن کمتر دارد"), ("More of that token", "از آن توکن بیشتر دارد"), ("No change", "تغییری نمی‌کند")], "answer": 0},
        {"q": ("If the price ratio doubles, impermanent loss before fees is about:", "اگر نسبت قیمت دو برابر شود، ضرر ناپایدار پیش از کارمزد حدوداً چقدر است؟"),
         "options": [("5.7 percent", "۵٫۷ درصد"), ("50 percent", "۵۰ درصد"), ("0 percent", "صفر")], "answer": 0},
        {"q": ("If the price halves instead, the loss is:", "اگر به‌جایش قیمت نصف شود، ضرر:"),
         "options": [("The same, about 5.7 percent", "همان حدود ۵٫۷ درصد است"), ("Zero", "صفر است"), ("Twice as large", "دو برابر است")], "answer": 0},
        {"q": ("When does impermanent loss become permanent?", "ضرر ناپایدار کی دائمی می‌شود؟"),
         "options": [("When you withdraw at a different price", "وقتی در قیمتی متفاوت برداشت کنید"), ("Every day at midnight", "هر شب ساعت دوازده"), ("Never", "هیچ‌وقت")], "answer": 0},
        {"q": ("Providing liquidity pays when:", "تأمین نقدینگی وقتی می‌صرفد که:"),
         "options": [("Fees earned exceed the impermanent loss", "کارمزد به‌دست‌آمده از ضرر ناپایدار بیشتر باشد"), ("The pool is new", "استخر تازه باشد"), ("The token name is famous", "اسم توکن معروف باشد")], "answer": 0},
    ],
    "sources": [
        ("https://developers.uniswap.org/docs/protocols/v2/concepts/understanding-returns", "Uniswap developer docs: understanding returns for liquidity providers (v2)"),
        ("https://app.uniswap.org/whitepaper.pdf", "Uniswap v2 core whitepaper (constant product formula, 0.30% fee)"),
    ],
    "source_note": (
        "The worked example and the table are our own arithmetic with the constant-product formula: loss = 2√r ÷ (1 + r) − 1, where r is the change in the price ratio; fees not included. Not investment advice.",
        "مثال و جدول حساب خودمان است با فرمول حاصل‌ضرب ثابت: ضرر = ۲√r ÷ (۱ + r) − ۱ که r تغییر نسبت قیمت است؛ کارمزد حساب نشده. توصیه‌ی سرمایه‌گذاری نیست.",
    ),
}
