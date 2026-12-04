LESSON = {
    "slug": "lesson32",
    "number": 32,
    "minutes": 6,
    "badge": ("Safe crypto • Exchanges", "کریپتوی امن • صرافی"),
    "title": ("Centralised or Decentralised Exchange: What Is the Difference?", "صرافی متمرکز و غیرمتمرکز چه فرقی دارند؟"),
    "subtitle": (
        "Both let you swap one asset for another. One holds your coins for you; the other lets you swap straight from your own wallet. This lesson shows what you gain and what you give up with each.",
        "هر دو اجازه می‌دهند یک دارایی را با دیگری عوض کنید. یکی کوین‌هایتان را برایتان نگه می‌دارد؛ دیگری اجازه می‌دهد مستقیم از کیف پول خودتان معامله کنید. این درس نشان می‌دهد با هر کدام چه به دست می‌آورید و چه از دست می‌دهید.",
    ),
    "en": """
Reza wants to swap some tether for bitcoin. One friend tells him to open an account on a well-known exchange. Another says he can do it from his own wallet, without any account at all.

Both friends are right. They are describing two different kinds of exchange.

## The centralised exchange: an account, like a bank
On a centralised exchange you sign up, verify your identity and deposit your coins. The exchange keeps the coins in its own wallets and records your balance in its database.

Trades are matched in an order book: buyers and sellers post prices, and the exchange pairs them. It is fast, has customer support and usually lets you deposit and withdraw ordinary money.

## The price of convenience: custody
While your coins sit on the exchange, the exchange holds the keys. You hold a promise. If the exchange is hacked, freezes withdrawals or fails, you depend on it to give the coins back.

This is the old saying of the crypto world: not your keys, not your coins.

## The decentralised exchange: swap from your own wallet
A decentralised exchange is a set of smart contracts, the programs from Lesson 28. You connect your own wallet, choose the swap and sign it. The coins never leave your control until the swap happens.

There is usually no account and no order book. Instead, users called liquidity providers deposit pairs of tokens into a pool, and a formula sets the price.

## How a pool sets the price
In the classic design used by Uniswap version 2, the pool keeps the product of its two token amounts constant: x × y = k. Buying one token makes it scarcer in the pool, so its price rises with every unit you take.

Each swap in that design pays a 0.3 percent fee to the liquidity providers.

[[fig]]

## The risks on the other side
A decentralised exchange removes the custody risk but adds others. Anyone can create a pool, so fake tokens with real-looking names exist. Large swaps in small pools move the price against you. And a mistake you sign cannot be reversed by a support desk.

## Which one, when
Many people use both: a centralised exchange to move between ordinary money and crypto, and their own wallet with a decentralised exchange for swaps, keeping long-term savings in their own wallet rather than on any exchange.

##! What to take from this
A centralised exchange holds your coins; you hold a promise.

A decentralised exchange lets you swap from your own wallet through smart contracts.

Pools price tokens with a formula such as x × y = k, with a fee per swap.

On a decentralised exchange, check the token's contract address: names can be copied.

Keep long-term savings in your own wallet, not on an exchange.
""",
    "fa": """
رضا می‌خواهد مقداری تتر را با بیت‌کوین عوض کند. یک دوستش می‌گوید در یک صرافی معروف حساب باز کند. دوست دیگری می‌گوید می‌تواند از کیف پول خودش این کار را بکند، بدون هیچ حسابی.

هر دو دوست درست می‌گویند. دارند دو نوع صرافی متفاوت را توصیف می‌کنند.

## صرافی متمرکز: حساب کاربری، مثل بانک
در صرافی متمرکز ثبت‌نام می‌کنید، هویتتان را تأیید می‌کنید و کوین واریز می‌کنید. صرافی کوین‌ها را در کیف پول‌های خودش نگه می‌دارد و موجودی شما را در پایگاه داده‌اش ثبت می‌کند.

معامله‌ها در دفتر سفارش جفت می‌شوند: خریداران و فروشندگان قیمت می‌گذارند و صرافی آن‌ها را به هم می‌رساند. سریع است، پشتیبانی دارد و معمولاً واریز و برداشت پول معمولی را هم ممکن می‌کند.

## بهای راحتی: امانت
تا وقتی کوین‌هایتان روی صرافی است، کلیدها دست صرافی است. دست شما یک تعهد است. اگر صرافی هک شود، برداشت را ببندد یا ورشکست شود، برای پس گرفتن کوین‌ها به آن وابسته‌اید.

این همان جمله‌ی قدیمی دنیای کریپتو است: کلید دست تو نیست، کوین هم مال تو نیست.

## صرافی غیرمتمرکز: معامله از کیف پول خودتان
صرافی غیرمتمرکز مجموعه‌ای از قراردادهای هوشمند است، همان برنامه‌های درس ۲۸. کیف پول خودتان را وصل می‌کنید، معامله را انتخاب و امضا می‌کنید. کوین‌ها تا لحظه‌ی معامله از اختیار شما بیرون نمی‌روند.

معمولاً نه حساب کاربری در کار است و نه دفتر سفارش. به‌جایش کاربرانی به نام تأمین‌کننده‌ی نقدینگی، جفت‌توکن‌ها را در یک استخر می‌گذارند و یک فرمول قیمت را تعیین می‌کند.

## استخر چطور قیمت را تعیین می‌کند
در طرح کلاسیک نسخه‌ی ۲ یونی‌سواپ، استخر حاصل‌ضرب مقدار دو توکنش را ثابت نگه می‌دارد: `x × y = k`. خرید یک توکن آن را در استخر کمیاب‌تر می‌کند، پس قیمتش با هر واحدی که برمی‌دارید بالا می‌رود.

در همان طرح، هر معامله ۰٫۳ درصد کارمزد به تأمین‌کننده‌های نقدینگی می‌دهد.

[[fig]]

## خطرهای طرف دیگر
صرافی غیرمتمرکز خطر امانت را برمی‌دارد ولی خطرهای دیگری می‌آورد. هر کسی می‌تواند استخر بسازد، پس توکن جعلی با اسم آشنا وجود دارد. معامله‌ی بزرگ در استخر کوچک قیمت را به ضرر شما جابه‌جا می‌کند. و اشتباهی که امضا کرده‌اید با هیچ پشتیبانی برنمی‌گردد.

## کدام، کی
خیلی‌ها از هر دو استفاده می‌کنند: صرافی متمرکز برای رفت‌وآمد میان پول معمولی و کریپتو، و کیف پول خودشان همراه صرافی غیرمتمرکز برای معامله؛ و پس‌انداز بلندمدت را در کیف پول خودشان نگه می‌دارند، نه روی هیچ صرافی.

##! چه برداشتی کنیم
صرافی متمرکز کوین‌های شما را نگه می‌دارد؛ دست شما یک تعهد است.

صرافی غیرمتمرکز اجازه می‌دهد از کیف پول خودتان و با قرارداد هوشمند معامله کنید.

استخرها با فرمولی مثل `x × y = k` قیمت می‌دهند و هر معامله کارمزد دارد.

در صرافی غیرمتمرکز آدرس قرارداد توکن را بررسی کنید: اسم را می‌شود کپی کرد.

پس‌انداز بلندمدت را در کیف پول خودتان نگه دارید، نه روی صرافی.
""",
    "fig": {
        "type": "table",
        "title": ("Centralised and decentralised exchanges side by side", "صرافی متمرکز و غیرمتمرکز کنار هم"),
        "cols": [("", ""), ("Centralised", "متمرکز"), ("Decentralised", "غیرمتمرکز")],
        "rows": [
            [("Who holds the coins", "کوین‌ها دست کیست"), ("The exchange", "صرافی"), ("You, until the swap", "شما، تا لحظه‌ی معامله")],
            [("Account and ID check", "حساب و احراز هویت"), ("Yes", "دارد"), ("Usually none", "معمولاً ندارد")],
            [("How price is set", "قیمت چطور تعیین می‌شود"), ("Order book", "دفتر سفارش"), ("Pool formula", "فرمول استخر")],
            [("Ordinary money in and out", "واریز و برداشت پول معمولی"), ("Usually yes", "معمولاً دارد"), ("No", "ندارد")],
            [("Main risk", "خطر اصلی"), ("Custody: hack, freeze, failure", "امانت: هک، توقف برداشت، ورشکستگی"), ("Fake tokens, slippage, own mistakes", "توکن جعلی، لغزش قیمت، اشتباه خودمان")],
        ],
    },
    "related": {
        "title": ("Two lessons that connect", "دو درس مرتبط"),
        "text": (
            "Lesson 28 explains the smart contracts a decentralised exchange is made of. Lesson 33 shows what liquidity providers risk in a pool.",
            "درس ۲۸ قراردادهای هوشمندی را توضیح می‌دهد که صرافی غیرمتمرکز از آن‌ها ساخته شده. درس ۳۳ نشان می‌دهد تأمین‌کننده‌ی نقدینگی در استخر چه چیزی را به خطر می‌اندازد.",
        ),
        "links": [("lesson28.html", "Ethereum and smart contracts", "اتریوم و قرارداد هوشمند"), ("lesson33.html", "Impermanent loss", "ضرر ناپایدار")],
    },
    "concepts": (
        ["Centralised exchange", "Custody", "Order book", "Decentralised exchange", "Liquidity pool", "x × y = k"],
        ["صرافی متمرکز", "امانت", "دفتر سفارش", "صرافی غیرمتمرکز", "استخر نقدینگی", "x × y = k"],
    ),
    "objectives": (
        ["Explain custody on a centralised exchange.", "Describe how a decentralised swap works.", "Explain the constant-product formula.", "Name the risks of each kind.", "Choose where to keep long-term savings."],
        ["امانت در صرافی متمرکز را توضیح بدهید.", "شرح بدهید معامله‌ی غیرمتمرکز چطور انجام می‌شود.", "فرمول حاصل‌ضرب ثابت را توضیح بدهید.", "خطرهای هر نوع را نام ببرید.", "جای نگهداری پس‌انداز بلندمدت را انتخاب کنید."],
    ),
    "quiz": [
        {"q": ("On a centralised exchange, who holds the keys to your deposited coins?", "در صرافی متمرکز، کلید کوین‌هایی که واریز کرده‌اید دست کیست؟"),
         "options": [("The exchange", "صرافی"), ("You", "شما"), ("Nobody", "هیچ‌کس")], "answer": 0},
        {"q": ("A decentralised exchange is made of:", "صرافی غیرمتمرکز از چه ساخته شده؟"),
         "options": [("Smart contracts", "قراردادهای هوشمند"), ("Bank branches", "شعبه‌های بانک"), ("A customer database", "پایگاه داده‌ی مشتریان")], "answer": 0},
        {"q": ("In a Uniswap v2 pool, x × y = k means:", "در استخر یونی‌سواپ نسخه‌ی ۲، x × y = k یعنی:"),
         "options": [("The product of the two amounts stays constant", "حاصل‌ضرب دو مقدار ثابت می‌ماند"), ("Prices never change", "قیمت هیچ‌وقت تغییر نمی‌کند"), ("Fees are zero", "کارمزد صفر است")], "answer": 0},
        {"q": ("The swap fee in that Uniswap v2 design is:", "کارمزد هر معامله در آن طرح یونی‌سواپ نسخه‌ی ۲ چقدر است؟"),
         "options": [("0.3 percent", "۰٫۳ درصد"), ("3 percent", "۳ درصد"), ("None", "ندارد")], "answer": 0},
        {"q": ("On a decentralised exchange, how do you avoid a fake token?", "در صرافی غیرمتمرکز چطور از توکن جعلی دوری کنیم؟"),
         "options": [("Check the contract address from an official source", "آدرس قرارداد را از منبع رسمی بررسی کنیم"), ("Trust the name", "به اسمش اعتماد کنیم"), ("Pick the cheapest one", "ارزان‌ترین را انتخاب کنیم")], "answer": 0},
    ],
    "sources": [
        ("https://app.uniswap.org/whitepaper.pdf", "Uniswap v2 core whitepaper (constant product x × y = k, 0.30% fee to liquidity providers)"),
        ("https://ethereum.org/en/defi/", "ethereum.org: decentralised finance and decentralised exchanges"),
        ("https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins/crypto-asset-custody-basics-retail-investors-investor-bulletin-0", "Investor.gov (US SEC): crypto asset custody basics for retail investors"),
    ],
    "source_note": (
        "The comparison describes typical services; individual exchanges differ. Not investment advice.",
        "مقایسه خدمات معمول را توصیف می‌کند و هر صرافی ممکن است فرق داشته باشد. توصیه‌ی سرمایه‌گذاری نیست.",
    ),
}
