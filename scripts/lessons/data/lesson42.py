LESSON = {
    "slug": "lesson42",
    "number": 42,
    "minutes": 7,
    "badge": ("Future of money • DeFi", "آینده‌ی پول • دیفای"),
    "title": ("What Is DeFi? Lending and Earning Without a Bank", "دیفای چیست؟ وام و سود بدون بانک"),
    "subtitle": (
        "Decentralised finance rebuilds lending, borrowing and trading with smart contracts instead of banks. This lesson shows how a DeFi loan works, why it needs more collateral than it lends, and what can go wrong.",
        "مالی غیرمتمرکز، یا دیفای، وام‌دهی، وام‌گیری و معامله را به‌جای بانک با قرارداد هوشمند می‌سازد. این درس نشان می‌دهد وام دیفای چطور کار می‌کند، چرا بیش از مبلغ وام وثیقه می‌خواهد و چه چیزی ممکن است خراب شود.",
    ),
    "en": """
In a bank, a loan needs a branch, a credit check and a person who approves it. In DeFi, the same loan needs only a smart contract and collateral. Nobody asks who you are.

That is both the promise and the risk.

## What DeFi is
DeFi, short for decentralised finance, is a set of financial services built from smart contracts on public blockchains. Anyone with a wallet can use them, at any hour, from anywhere the network is reachable.

Lesson 32 showed one DeFi service: the decentralised exchange. Lending is another.

## How a DeFi loan works
You deposit an asset as collateral into a lending contract. The contract lets you borrow a different asset, usually a stablecoin, up to a share of your collateral's value. Lenders who supplied that stablecoin earn the interest you pay.

There is no credit score. The collateral is the only guarantee.

## Why it needs more collateral than it lends
Because the contract cannot chase you for repayment, it asks for more collateral than the loan. This is called over-collateralisation.

Say you deposit 1,000 dollars of a token and borrow 500 dollars of a stablecoin. If the token falls 30 percent, your collateral is worth 700 and your loan is 71 percent of it. If it falls 40 percent, the collateral is 600 and the loan is 83 percent.

[[fig]]

## Liquidation
Each market has a limit. If your loan passes it, the contract sells part of your collateral to repay the loan, often with a penalty. This is liquidation, and it happens automatically, at any hour.

In our example, with a limit of 80 percent, the 40 percent fall triggers it.

## Where yields come from, and why they move
Interest in DeFi comes from borrowers. When many want to borrow, rates rise; when few do, they fall. Very high advertised yields usually come with high risk or new reward tokens whose value can drop.

## What can go wrong
A bug in a smart contract can be exploited. A price feed can be wrong for a few minutes and trigger liquidations. A stablecoin can lose its peg. And there is no bank to call. DeFi is useful to understand and powerful to use carefully, with amounts you can afford to lose.

##! What to take from this
DeFi offers lending, borrowing and trading through smart contracts, without a bank.

A DeFi loan is secured by collateral, not by a credit check.

Loans are over-collateralised because the contract cannot chase you.

If your loan passes the limit, the contract liquidates collateral automatically.

Very high yields usually mean high risk; use only amounts you can afford to lose.
""",
    "fa": """
در بانک، وام شعبه، اعتبارسنجی و کسی را می‌خواهد که تأییدش کند. در دیفای همان وام فقط یک قرارداد هوشمند و وثیقه می‌خواهد. کسی نمی‌پرسد شما کیستید.

این هم وعده است و هم خطر.

## دیفای چیست
دیفای، کوتاه‌شده‌ی مالی غیرمتمرکز، مجموعه‌ای از خدمات مالی است که از قراردادهای هوشمند روی بلاکچین‌های عمومی ساخته شده. هر کسی با یک کیف پول، هر ساعتی و از هر جایی که شبکه در دسترس باشد، می‌تواند از آن استفاده کند.

درس ۳۲ یکی از خدمات دیفای را نشان داد: صرافی غیرمتمرکز. وام‌دهی یکی دیگر است.

## وام دیفای چطور کار می‌کند
یک دارایی را به‌عنوان وثیقه در قرارداد وام‌دهی می‌گذارید. قرارداد اجازه می‌دهد دارایی دیگری، معمولاً یک استیبل‌کوین، تا سهمی از ارزش وثیقه‌تان وام بگیرید. وام‌دهندگانی که آن استیبل‌کوین را گذاشته‌اند سودی را که شما می‌پردازید می‌گیرند.

اعتبارسنجی در کار نیست. وثیقه تنها ضمانت است.

## چرا بیش از مبلغ وام وثیقه می‌خواهد
چون قرارداد نمی‌تواند برای بازپرداخت دنبال شما بیاید، وثیقه‌ای بیشتر از وام می‌خواهد. به این وثیقه‌گذاری مازاد می‌گویند.

فرض کنید ۱٬۰۰۰ دلار از یک توکن را می‌گذارید و ۵۰۰ دلار استیبل‌کوین وام می‌گیرید. اگر توکن ۳۰ درصد بریزد، وثیقه ۷۰۰ دلار می‌ارزد و وام ۷۱ درصد آن است. اگر ۴۰ درصد بریزد، وثیقه ۶۰۰ است و وام ۸۳ درصد.

[[fig]]

## نقد کردن اجباری وثیقه
هر بازار یک حد دارد. اگر وام از آن بگذرد، قرارداد بخشی از وثیقه را می‌فروشد تا وام را بپردازد، اغلب با جریمه. به این لیکوئیدیشن یا نقد کردن اجباری می‌گویند و خودکار، در هر ساعتی، انجام می‌شود.

در مثال ما با حد ۸۰ درصد، ریزش ۴۰ درصدی آن را فعال می‌کند.

## سود از کجا می‌آید و چرا تغییر می‌کند
سود در دیفای از وام‌گیرندگان می‌آید. وقتی خیلی‌ها می‌خواهند وام بگیرند نرخ بالا می‌رود و وقتی کم‌اند پایین می‌آید. سودهای خیلی بالایی که تبلیغ می‌شوند معمولاً با خطر بالا یا توکن‌های پاداش تازه‌ای همراه‌اند که ارزششان ممکن است بریزد.

## چه چیزی ممکن است خراب شود
باگ در قرارداد هوشمند می‌تواند سوءاستفاده شود. منبع قیمت ممکن است چند دقیقه اشتباه بدهد و نقد کردن اجباری را راه بیندازد. یک استیبل‌کوین ممکن است از قیمت ثابتش جدا شود. و بانکی نیست که به آن زنگ بزنید. دیفای برای فهمیدن مفید است و برای استفاده‌ی محتاطانه قدرتمند، با مبلغی که از دست دادنش را تحمل می‌کنید.

##! چه برداشتی کنیم
دیفای وام‌دهی، وام‌گیری و معامله را با قرارداد هوشمند و بدون بانک ارائه می‌کند.

وام دیفای با وثیقه تضمین می‌شود، نه با اعتبارسنجی.

وام‌ها وثیقه‌ی مازاد دارند چون قرارداد نمی‌تواند دنبال شما بیاید.

اگر وام از حد بگذرد، قرارداد خودکار وثیقه را نقد می‌کند.

سود خیلی بالا معمولاً یعنی خطر بالا؛ فقط با مبلغی کار کنید که از دست دادنش را تحمل می‌کنید.
""",
    "fig": {
        "type": "table",
        "title": ("A 500-dollar loan on 1,000 dollars of collateral (limit 80%)", "وام ۵۰۰ دلاری روی ۱٬۰۰۰ دلار وثیقه (حد ۸۰٪)"),
        "cols": [("Collateral falls", "ریزش وثیقه"), ("Collateral value", "ارزش وثیقه"), ("Loan ÷ collateral", "وام ÷ وثیقه"), ("Status", "وضعیت")],
        "rows": [
            [("0%", "۰٪"), ("$1,000", "۱٬۰۰۰ دلار"), ("50%", "۵۰٪"), ("Safe", "امن")],
            [("20%", "۲۰٪"), ("$800", "۸۰۰ دلار"), ("63%", "۶۳٪"), ("Safe", "امن")],
            [("30%", "۳۰٪"), ("$700", "۷۰۰ دلار"), ("71%", "۷۱٪"), ("Close to the limit", "نزدیک حد")],
            [("40%", "۴۰٪"), ("$600", "۶۰۰ دلار"), ("83%", "۸۳٪"), ("Liquidated", "نقد اجباری")],
        ],
    },
    "related": {
        "title": ("Two lessons that connect", "دو درس مرتبط"),
        "text": (
            "Lesson 28 explains smart contracts. Lesson 11 explains what backs a stablecoin.",
            "درس ۲۸ قرارداد هوشمند را توضیح می‌دهد. درس ۱۱ توضیح می‌دهد پشتوانه‌ی استیبل‌کوین چیست.",
        ),
        "links": [("lesson28.html", "Ethereum and smart contracts", "اتریوم و قرارداد هوشمند"), ("lesson11.html", "What backs a digital dollar", "پشتوانه‌ی دلار دیجیتال")],
    },
    "concepts": (
        ["DeFi", "Collateral", "Over-collateralisation", "Liquidation", "Variable yield", "Smart contract risk"],
        ["دیفای", "وثیقه", "وثیقه‌گذاری مازاد", "نقد کردن اجباری", "سود متغیر", "خطر قرارداد هوشمند"],
    ),
    "objectives": (
        ["Say what DeFi is.", "Explain how a DeFi loan works.", "Explain over-collateralisation.", "Work out when liquidation happens.", "List the main risks."],
        ["بگویید دیفای چیست.", "توضیح بدهید وام دیفای چطور کار می‌کند.", "وثیقه‌گذاری مازاد را توضیح بدهید.", "حساب کنید نقد کردن اجباری کی رخ می‌دهد.", "خطرهای اصلی را فهرست کنید."],
    ),
    "quiz": [
        {"q": ("What guarantees a DeFi loan?", "چه چیزی وام دیفای را تضمین می‌کند؟"),
         "options": [("The collateral", "وثیقه"), ("A credit score", "اعتبارسنجی"), ("A bank manager", "رئیس بانک")], "answer": 0},
        {"q": ("Why are DeFi loans over-collateralised?", "چرا وام‌های دیفای وثیقه‌ی مازاد دارند؟"),
         "options": [("The contract cannot chase you for repayment", "قرارداد نمی‌تواند برای بازپرداخت دنبال شما بیاید"), ("To make the loan bigger", "تا وام بزرگ‌تر شود"), ("For tax reasons", "به دلیل مالیات")], "answer": 0},
        {"q": ("$500 loan, collateral now $600. Loan ÷ collateral is about:", "وام ۵۰۰ دلار، وثیقه حالا ۶۰۰ دلار. وام ÷ وثیقه حدوداً؟"),
         "options": [("83 percent", "۸۳ درصد"), ("50 percent", "۵۰ درصد"), ("120 percent", "۱۲۰ درصد")], "answer": 0},
        {"q": ("Liquidation means:", "نقد کردن اجباری یعنی:"),
         "options": [("The contract sells collateral to repay the loan", "قرارداد وثیقه را برای بازپرداخت وام می‌فروشد"), ("The loan is forgiven", "وام بخشیده می‌شود"), ("Interest stops", "سود متوقف می‌شود")], "answer": 0},
        {"q": ("Very high advertised DeFi yields usually mean:", "سودهای خیلی بالای تبلیغ‌شده در دیفای معمولاً یعنی:"),
         "options": [("High risk", "خطر بالا"), ("No risk", "بدون خطر"), ("A bank guarantee", "ضمانت بانک")], "answer": 0},
    ],
    "sources": [
        ("https://ethereum.org/en/defi/", "ethereum.org: decentralised finance (lending, borrowing, exchanges, risks)"),
        ("https://ethereum.org/en/smart-contracts/", "ethereum.org: smart contracts"),
    ],
    "source_note": (
        "The loan example and the 80 percent limit are invented to show the arithmetic; real limits differ by platform and asset. Not investment advice.",
        "مثال وام و حد ۸۰ درصد ساختگی‌اند تا محاسبه دیده شود؛ حدهای واقعی در هر پلتفرم و دارایی فرق دارد. توصیه‌ی سرمایه‌گذاری نیست.",
    ),
}
