LESSON = {
    "slug": "lesson45",
    "number": 45,
    "minutes": 6,
    "badge": ("Future of money • Identity", "آینده‌ی پول • هویت"),
    "title": ("Digital Identity: How Do We Prove Something Without Showing Everything?", "هویت دیجیتال: چطور بدون نشان دادن همه‌چیز، چیزی را ثابت کنیم؟"),
    "subtitle": (
        "To prove you are over eighteen, you usually show a card with your name, address and birth date. New tools let you prove only the one fact that is needed. This lesson explains how.",
        "برای ثابت کردن این‌که بالای هجده سال دارید، معمولاً کارتی نشان می‌دهید که نام، نشانی و تاریخ تولدتان را دارد. ابزارهای تازه اجازه می‌دهند فقط همان یک واقعیتی را ثابت کنید که لازم است. این درس توضیح می‌دهد چطور.",
    ),
    "en": """
Narges signs up for an online course that is open only to adults. The site asks for a photo of her ID card. To prove one fact, her age, she hands over everything on the card.

Digital identity research asks a better question: what if she could prove only that one fact?

## The problem with sharing everything
Every copy of an ID card stored on some company's server is a risk. Servers get breached, and the data cannot be taken back. Most checks need one answer, yes or no, not the whole document.

## Credentials you hold yourself
A verifiable credential is a digital statement signed by an issuer, such as a university or a registry. It says something about you: this person graduated, this person is over eighteen. You keep it in a digital wallet, much like a crypto wallet.

Anyone can check the issuer's signature without calling the issuer. The W3C, the body that sets web standards, publishes a standard data model for these credentials.

## Showing only what is needed
With selective disclosure, you share one field of a credential and keep the rest hidden. The verifier sees "over 18: yes", not your birth date.

[[fig]]

## Zero-knowledge proofs
A zero-knowledge proof goes further. It lets you prove a statement is true without revealing the data behind it. You can prove your balance is above a threshold without showing the balance, or that you are on a list without saying which entry you are.

On Ethereum, zero-knowledge proofs are already used to bundle many transactions into one proof, which makes the network faster and cheaper.

## What still needs care
The technology protects what you share; it does not decide who may ask. Lost wallets, trusted issuers and fair rules about which checks are allowed all still matter. And as with every wallet, the keys that hold your credentials need the habits of Lesson 31.

##! What to take from this
Most checks need one fact, not the whole document.

A verifiable credential is a signed statement you hold yourself and anyone can check.

Selective disclosure shares one field and hides the rest.

A zero-knowledge proof shows a statement is true without revealing the data.

The keys to your credentials need the same care as any wallet.
""",
    "fa": """
نرگس در یک دوره‌ی آنلاین ثبت‌نام می‌کند که فقط برای بزرگسالان است. سایت عکس کارت شناسایی‌اش را می‌خواهد. برای ثابت کردن یک واقعیت، یعنی سنش، همه‌ی اطلاعات کارت را تحویل می‌دهد.

پژوهش‌های هویت دیجیتال پرسش بهتری می‌پرسند: اگر می‌توانست فقط همان یک واقعیت را ثابت کند چه؟

## مشکل در میان گذاشتن همه‌چیز
هر نسخه از کارت شناسایی که روی سرور شرکتی ذخیره می‌شود یک خطر است. سرورها نفوذ می‌خورند و داده را نمی‌شود پس گرفت. بیشتر بررسی‌ها یک جواب می‌خواهند، بله یا نه، نه کل سند را.

## مدرک‌هایی که خودتان نگه می‌دارید
مدرک قابل‌تأیید یک گزاره‌ی دیجیتال است که یک صادرکننده، مثل دانشگاه یا یک ثبت رسمی، امضایش کرده. چیزی درباره‌ی شما می‌گوید: این فرد فارغ‌التحصیل شده، این فرد بالای هجده سال است. آن را در یک کیف پول دیجیتال نگه می‌دارید، تقریباً مثل کیف پول کریپتو.

هر کسی می‌تواند امضای صادرکننده را بی‌آن‌که با او تماس بگیرد بررسی کند. W3C، نهادی که استانداردهای وب را تعیین می‌کند، یک مدل داده‌ی استاندارد برای این مدرک‌ها منتشر کرده.

## نشان دادن فقط آن‌چه لازم است
با افشای انتخابی، یک بخش از مدرک را نشان می‌دهید و بقیه را پنهان نگه می‌دارید. بررسی‌کننده «بالای ۱۸: بله» را می‌بیند، نه تاریخ تولدتان را.

[[fig]]

## اثبات دانش صفر
اثبات دانش صفر یک قدم جلوتر می‌رود. اجازه می‌دهد درستی یک گزاره را ثابت کنید بی‌آن‌که داده‌ی پشتش را نشان بدهید. می‌توانید ثابت کنید موجودی‌تان از یک حد بالاتر است بی‌آن‌که موجودی را نشان بدهید، یا این‌که در یک فهرست هستید بی‌آن‌که بگویید کدام ردیف.

روی اتریوم، اثبات دانش صفر همین حالا برای بسته‌بندی تراکنش‌های زیاد در یک اثبات به کار می‌رود که شبکه را سریع‌تر و ارزان‌تر می‌کند.

## چیزی که هنوز مراقبت می‌خواهد
فناوری از چیزی که به اشتراک می‌گذارید محافظت می‌کند؛ تعیین نمی‌کند چه کسی حق پرسیدن دارد. کیف پول گم‌شده، صادرکننده‌ی قابل‌اعتماد و قواعد منصفانه درباره‌ی این‌که چه بررسی‌هایی مجاز است همچنان مهم‌اند. و مثل هر کیف پولی، کلیدهایی که مدرک‌هایتان را نگه می‌دارند عادت‌های درس ۳۱ را لازم دارند.

##! چه برداشتی کنیم
بیشتر بررسی‌ها یک واقعیت می‌خواهند، نه کل سند.

مدرک قابل‌تأیید گزاره‌ای امضاشده است که خودتان نگه می‌دارید و هر کسی می‌تواند بررسی‌اش کند.

افشای انتخابی یک بخش را نشان می‌دهد و بقیه را پنهان می‌کند.

اثبات دانش صفر درستی یک گزاره را بدون نشان دادن داده ثابت می‌کند.

کلیدهای مدرک‌هایتان همان مراقبت هر کیف پولی را می‌خواهند.
""",
    "fig": {
        "type": "table",
        "title": ("Proving age three ways", "اثبات سن به سه روش"),
        "cols": [("Method", "روش"), ("What the site sees", "سایت چه می‌بیند"), ("What can leak", "چه چیزی ممکن است نشت کند")],
        "rows": [
            [("Photo of an ID card", "عکس کارت شناسایی"), ("Name, number, address, birth date", "نام، شماره، نشانی، تاریخ تولد"), ("Everything on the card", "همه‌ی اطلاعات کارت")],
            [("Selective disclosure", "افشای انتخابی"), ("Over 18: yes, signed by the issuer", "بالای ۱۸: بله، با امضای صادرکننده"), ("Only that field", "فقط همان بخش")],
            [("Zero-knowledge proof", "اثبات دانش صفر"), ("A proof that the statement is true", "اثباتی که گزاره درست است"), ("Nothing beyond the answer", "چیزی جز جواب")],
        ],
    },
    "related": {
        "title": ("Two lessons that connect", "دو درس مرتبط"),
        "text": (
            "Lesson 31 explains wallets and keys. Lesson 44 shows unique tokens used as certificates.",
            "درس ۳۱ کیف پول و کلید را توضیح می‌دهد. درس ۴۴ توکن‌های یکتا را به‌عنوان گواهی نشان می‌دهد.",
        ),
        "links": [("lesson31.html", "Which wallet?", "کدام کیف پول؟"), ("lesson44.html", "Digital ownership", "مالکیت دیجیتال")],
    },
    "concepts": (
        ["Digital identity", "Verifiable credential", "Issuer and verifier", "Selective disclosure", "Zero-knowledge proof", "Identity wallet"],
        ["هویت دیجیتال", "مدرک قابل‌تأیید", "صادرکننده و بررسی‌کننده", "افشای انتخابی", "اثبات دانش صفر", "کیف پول هویت"],
    ),
    "objectives": (
        ["Explain why sharing a whole ID is risky.", "Describe a verifiable credential.", "Explain selective disclosure.", "Explain a zero-knowledge proof.", "Say what still needs care."],
        ["توضیح بدهید چرا نشان دادن کل کارت شناسایی پرخطر است.", "مدرک قابل‌تأیید را شرح بدهید.", "افشای انتخابی را توضیح بدهید.", "اثبات دانش صفر را توضیح بدهید.", "بگویید چه چیزی هنوز مراقبت می‌خواهد."],
    ),
    "quiz": [
        {"q": ("A verifiable credential is:", "مدرک قابل‌تأیید چیست؟"),
         "options": [("A signed statement you hold and anyone can check", "گزاره‌ای امضاشده که خودتان نگه می‌دارید و هر کسی می‌تواند بررسی کند"), ("A photo of your ID", "عکس کارت شناسایی"), ("A bank account", "حساب بانکی")], "answer": 0},
        {"q": ("Selective disclosure lets you:", "افشای انتخابی اجازه می‌دهد:"),
         "options": [("Share one field and hide the rest", "یک بخش را نشان بدهید و بقیه را پنهان کنید"), ("Change your birth date", "تاریخ تولد را عوض کنید"), ("Skip the issuer", "صادرکننده را دور بزنید")], "answer": 0},
        {"q": ("A zero-knowledge proof shows:", "اثبات دانش صفر چه چیزی را نشان می‌دهد؟"),
         "options": [("That a statement is true, without the data", "درستی یک گزاره، بدون داده"), ("All your data", "همه‌ی داده‌هایتان"), ("Your password", "رمزتان")], "answer": 0},
        {"q": ("Which body publishes a standard for verifiable credentials?", "کدام نهاد استانداردی برای مدرک قابل‌تأیید منتشر کرده؟"),
         "options": [("W3C", "W3C"), ("FIFA", "فیفا"), ("A single exchange", "یک صرافی")], "answer": 0},
        {"q": ("On Ethereum, zero-knowledge proofs are already used to:", "روی اتریوم اثبات دانش صفر همین حالا برای چه به کار می‌رود؟"),
         "options": [("Bundle many transactions into one proof", "بسته‌بندی تراکنش‌های زیاد در یک اثبات"), ("Print money", "چاپ پول"), ("Store ID photos", "نگهداری عکس کارت شناسایی")], "answer": 0},
    ],
    "sources": [
        ("https://ethereum.org/en/zero-knowledge-proofs/", "ethereum.org: zero-knowledge proofs (including ZK rollups)"),
        ("https://ethereum.org/en/decentralized-identity/", "ethereum.org: decentralised identity"),
        ("https://www.w3.org/TR/vc-data-model-2.0/", "W3C: Verifiable Credentials Data Model 2.0"),
    ],
    "source_note": (
        "The age example is an illustration of how these tools work, not a description of any one product. Not legal advice.",
        "مثال سن برای نشان دادن طرز کار این ابزارهاست، نه توصیف یک محصول خاص. مشاوره‌ی حقوقی نیست.",
    ),
}
