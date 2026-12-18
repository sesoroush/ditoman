LESSON = {
    "slug": "lesson31",
    "number": 31,
    "minutes": 6,
    "badge": ("Safe crypto • Wallets", "کریپتوی امن • کیف پول"),
    "title": ("Which Wallet? Software, Hardware or Multi-Signature", "کدام کیف پول؟ نرم‌افزاری، سخت‌افزاری یا چندامضایی"),
    "subtitle": (
        "A crypto wallet does not hold coins. It holds the keys that move them. This lesson compares the three main kinds of wallet and shows which one fits which amount.",
        "کیف پول کریپتو کوین نگه نمی‌دارد؛ کلیدهایی را نگه می‌دارد که کوین را جابه‌جا می‌کنند. این درس سه نوع اصلی کیف پول را مقایسه می‌کند و نشان می‌دهد کدام برای چه مبلغی مناسب است.",
    ),
    "en": """
Sara keeps a little money in her phone wallet for everyday payments, and her savings in a separate place. She does not think of this as a crypto idea. It is just common sense: you do not carry all your savings in your pocket.

Crypto wallets work on the same common sense. The question is only which pocket is which.

## What a wallet really holds
Your coins live on the blockchain, not in the app. The wallet holds the private key, the secret that lets you sign a transaction. Whoever has the key controls the coins.

Most wallets follow a standard called BIP-39 and give you a recovery phrase of 12 or 24 words. From those words, together with an optional passphrase, the wallet computes a starting value called the seed, and it builds every private key from that seed. Whoever has the words (and the passphrase, if you set one) can rebuild the same keys.

## Software wallets: convenient, always online
A software wallet is an app on a phone or a browser. It is free, quick to set up and easy to use for payments and apps.

Its weakness is the same as its strength: it lives on a device that is connected to the internet. Malware, a fake app or a phishing site can reach it.

## Hardware wallets: the key stays offline
A hardware wallet is a small device that keeps the key inside and signs transactions there. The computer sees the transaction, never the key.

It costs money and it is slower to use. In exchange, an infected computer cannot simply copy the key out.

[[fig]]

## Multi-signature: more than one key
A multi-signature wallet needs several keys to approve a transaction, for example two of three. One key can be lost or stolen without losing the funds.

It is the most work to set up and to recover, so it suits larger amounts, companies and families who share savings.

## Matching the wallet to the amount
A simple rule many people use: everyday amounts in a software wallet, savings in a hardware wallet, and shared or very large amounts in a multi-signature setup.

Whatever you choose, the recovery phrase is written on paper, kept offline and never typed into a website, a chat or a photo.

## What a wallet cannot do
No wallet protects you from sending coins to the wrong address or from approving a harmful contract. Lesson 17 and Lesson 34 cover those habits.

##! What to take from this
A wallet holds keys, not coins.

The private keys are built from the 12- or 24-word recovery phrase (and the optional passphrase); whoever has them controls the funds.

Software wallets are convenient but online; hardware wallets keep the key offline.

Multi-signature needs several keys, so one lost key is not a disaster.

Match the wallet to the amount, and never share the recovery phrase.
""",
    "fa": """
سارا کمی پول در کیف پول گوشی‌اش نگه می‌دارد برای خریدهای روزانه، و پس‌اندازش را جای دیگری. این را ایده‌ی کریپتویی نمی‌داند؛ عقل سلیم است: همه‌ی پس‌انداز را در جیب نمی‌گذاریم.

کیف پول کریپتو هم با همین عقل سلیم کار می‌کند. پرسش فقط این است که کدام جیب کدام است.

## کیف پول واقعاً چه چیزی نگه می‌دارد
کوین‌های شما روی بلاکچین‌اند، نه داخل اپ. کیف پول کلید خصوصی را نگه می‌دارد؛ رمزی که با آن تراکنش را امضا می‌کنید. هر کس کلید را داشته باشد، کوین‌ها را در اختیار دارد.

بیشتر کیف پول‌ها طبق استانداردی به نام `BIP-⁠39` یک عبارت بازیابی ۱۲ یا ۲۴ کلمه‌ای به شما می‌دهند. از این کلمه‌ها، همراه با یک گذرواژه‌ی اختیاری، یک مقدار اولیه (`seed`) ساخته می‌شود و کیف پول همه‌ی کلیدهای خصوصی را از آن می‌سازد. هر کس این کلمه‌ها (و گذرواژه، اگر گذاشته‌اید) را داشته باشد، می‌تواند همان کلیدها را دوباره بسازد.

## کیف پول نرم‌افزاری: راحت، همیشه آنلاین
کیف پول نرم‌افزاری یک اپ روی گوشی یا مرورگر است. رایگان است، زود راه می‌افتد و برای پرداخت و کار با اپ‌ها راحت است.

ضعفش همان قوتش است: روی دستگاهی است که به اینترنت وصل است. بدافزار، اپ جعلی یا سایت فیشینگ می‌تواند به آن برسد.

## کیف پول سخت‌افزاری: کلید آفلاین می‌ماند
کیف پول سخت‌افزاری دستگاه کوچکی است که کلید را داخل خودش نگه می‌دارد و تراکنش را همان‌جا امضا می‌کند. کامپیوتر تراکنش را می‌بیند، نه کلید را.

هزینه دارد و کار با آن کندتر است. در عوض، یک کامپیوتر آلوده نمی‌تواند به‌سادگی کلید را بیرون بکشد.

[[fig]]

## چندامضایی: بیش از یک کلید
کیف پول چندامضایی برای تأیید هر تراکنش چند کلید می‌خواهد، مثلاً دو از سه. اگر یک کلید گم یا دزدیده شود، دارایی از دست نمی‌رود.

راه‌اندازی و بازیابی‌اش بیشترین زحمت را دارد، برای همین به درد مبلغ‌های بزرگ‌تر، شرکت‌ها و خانواده‌هایی می‌خورد که پس‌انداز مشترک دارند.

## کیف پول را با مبلغ جور کنیم
قاعده‌ی ساده‌ای که خیلی‌ها به کار می‌برند: مبلغ روزمره در کیف پول نرم‌افزاری، پس‌انداز در کیف پول سخت‌افزاری، و مبلغ مشترک یا خیلی بزرگ در چندامضایی.

هر کدام را که انتخاب کنید، عبارت بازیابی روی کاغذ نوشته می‌شود، آفلاین نگه داشته می‌شود و هرگز در هیچ سایت، چت یا عکسی وارد نمی‌شود.

## کاری که کیف پول نمی‌تواند بکند
هیچ کیف پولی شما را از فرستادن کوین به آدرس اشتباه یا تأیید یک قرارداد مضر حفظ نمی‌کند. درس ۱۷ و درس ۳۴ این عادت‌ها را توضیح می‌دهند.

##! چه برداشتی کنیم
کیف پول کلید نگه می‌دارد، نه کوین.

کلیدهای خصوصی از عبارت بازیابی ۱۲ یا ۲۴ کلمه‌ای (و گذرواژه‌ی اختیاری) ساخته می‌شوند؛ هر کس این‌ها را داشته باشد، دارایی را در اختیار دارد.

کیف پول نرم‌افزاری راحت است ولی آنلاین؛ کیف پول سخت‌افزاری کلید را آفلاین نگه می‌دارد.

چندامضایی چند کلید می‌خواهد، پس گم شدن یک کلید فاجعه نیست.

کیف پول را با مبلغ جور کنید و عبارت بازیابی را با هیچ‌کس در میان نگذارید.
""",
    "fig": {
        "type": "table",
        "title": ("Three kinds of wallet", "سه نوع کیف پول"),
        "cols": [("Kind", "نوع"), ("Where the key is", "کلید کجاست"), ("Good for", "مناسب برای"), ("Main risk", "خطر اصلی")],
        "rows": [
            [("Software", "نرم‌افزاری"), ("On an online phone or browser", "روی گوشی یا مرورگر آنلاین"), ("Everyday amounts", "مبلغ روزمره"), ("Malware, fake apps, phishing", "بدافزار، اپ جعلی، فیشینگ")],
            [("Hardware", "سخت‌افزاری"), ("Inside an offline device", "داخل دستگاه آفلاین"), ("Savings", "پس‌انداز"), ("Losing the device and the phrase", "گم کردن دستگاه و عبارت بازیابی")],
            [("Multi-signature", "چندامضایی"), ("Split across several keys", "تقسیم میان چند کلید"), ("Large or shared funds", "دارایی بزرگ یا مشترک"), ("Complex setup and recovery", "راه‌اندازی و بازیابی پیچیده")],
        ],
    },
    "related": {
        "title": ("Two lessons that connect", "دو درس مرتبط"),
        "text": (
            "Lesson 17 lists the habits that keep digital money safe. Lesson 16 shows what happens when a wallet sends a transaction.",
            "درس ۱۷ عادت‌هایی را می‌گوید که پول دیجیتال را امن نگه می‌دارند. درس ۱۶ نشان می‌دهد وقتی کیف پول تراکنشی می‌فرستد چه اتفاقی می‌افتد.",
        ),
        "links": [("lesson17.html", "How not to lose your digital money", "چطور پول دیجیتالمان را از دست ندهیم؟"), ("lesson16.html", "Address, network, fee", "آدرس، شبکه، کارمزد")],
    },
    "concepts": (
        ["Private key", "Recovery phrase (BIP-39)", "Software wallet", "Hardware wallet", "Multi-signature", "Offline storage"],
        ["کلید خصوصی", "عبارت بازیابی (BIP-39)", "کیف پول نرم‌افزاری", "کیف پول سخت‌افزاری", "چندامضایی", "نگهداری آفلاین"],
    ),
    "objectives": (
        ["Explain what a wallet holds.", "Explain how the keys are built from a recovery phrase.", "Compare software and hardware wallets.", "Say what multi-signature adds.", "Match a wallet to an amount."],
        ["توضیح بدهید کیف پول چه چیزی نگه می‌دارد.", "توضیح بدهید کلیدها چطور از عبارت بازیابی ساخته می‌شوند.", "کیف پول نرم‌افزاری و سخت‌افزاری را مقایسه کنید.", "بگویید چندامضایی چه چیزی اضافه می‌کند.", "کیف پول را با مبلغ جور کنید."],
    ),
    "quiz": [
        {"q": ("What does a crypto wallet actually hold?", "کیف پول کریپتو در واقع چه چیزی نگه می‌دارد؟"),
         "options": [("The private keys, or the seed they are built from", "کلیدهای خصوصی، یا مقدار اولیه‌ای که کلیدها از آن ساخته می‌شوند"), ("The coins themselves", "خود کوین‌ها"), ("A bank account", "یک حساب بانکی")], "answer": 0},
        {"q": ("A BIP-39 recovery phrase usually has:", "عبارت بازیابی BIP-39 معمولاً چند کلمه دارد؟"),
         "options": [("12 or 24 words", "۱۲ یا ۲۴ کلمه"), ("4 digits", "۴ رقم"), ("One password", "یک رمز")], "answer": 0},
        {"q": ("Where does a hardware wallet sign transactions?", "کیف پول سخت‌افزاری تراکنش را کجا امضا می‌کند؟"),
         "options": [("Inside the device", "داخل خود دستگاه"), ("On the website", "روی سایت"), ("On the exchange", "روی صرافی")], "answer": 0},
        {"q": ("A 2-of-3 multi-signature wallet needs:", "کیف پول چندامضایی دو از سه چه می‌خواهد؟"),
         "options": [("Any two of three keys", "دو کلید از سه کلید"), ("All three keys", "هر سه کلید"), ("One key only", "فقط یک کلید")], "answer": 0},
        {"q": ("Where should the recovery phrase be kept?", "عبارت بازیابی کجا باید نگه داشته شود؟"),
         "options": [("On paper, offline", "روی کاغذ، آفلاین"), ("In a chat with yourself", "در چت با خودتان"), ("In a photo on the phone", "در عکسی روی گوشی")], "answer": 0},
    ],
    "sources": [
        ("https://github.com/bitcoin/bips/blob/master/bip-0039.mediawiki", "BIP-39: mnemonic code for generating deterministic keys (12 to 24 words)"),
        ("https://ethereum.org/en/wallets/", "ethereum.org: what is a wallet, and wallet types"),
        ("https://bitcoin.org/en/secure-your-wallet", "bitcoin.org: secure your wallet (offline storage, multi-signature)"),
    ],
    "source_note": (
        "The amount-to-wallet rule is a common practice, not a rule set by any standard. Not investment advice.",
        "قاعده‌ی جور کردن مبلغ با کیف پول یک روش رایج است، نه قاعده‌ی یک استاندارد. توصیه‌ی سرمایه‌گذاری نیست.",
    ),
}
