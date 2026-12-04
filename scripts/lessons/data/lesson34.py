LESSON = {
    "slug": "lesson34",
    "number": 34,
    "minutes": 6,
    "badge": ("Safe crypto • Approvals", "کریپتوی امن • مجوزها"),
    "title": ("How Do We See and Revoke Wallet Approvals?", "مجوزهای کیف پول را چطور ببینیم و لغو کنیم؟"),
    "subtitle": (
        "Many apps ask permission to spend your tokens. That permission stays after you leave the app. This lesson shows what an approval is, why unlimited ones are risky, and how to check and cancel them.",
        "خیلی از اپ‌ها اجازه می‌خواهند توکن‌های شما را خرج کنند. این اجازه بعد از بستن اپ هم باقی می‌ماند. این درس نشان می‌دهد مجوز چیست، چرا مجوز نامحدود خطرناک است و چطور آن را ببینیم و لغو کنیم.",
    ),
    "en": """
Ali used a swap app once, months ago. Today some of his tokens have gone, and he never signed a transfer.

What he did sign, months ago, was an approval. It was still open.

## What an approval is
Tokens on Ethereum and similar networks follow a standard called ERC-20. It has a function called approve: you allow another address, usually an app's smart contract, to spend up to a certain amount of your token.

The app needs this to move your tokens when you swap or deposit. That is normal.

## Why approvals stay open
An approval does not expire when you close the app. It stays on the blockchain until you change it. The standard records it as an allowance: how much that contract may still take.

## The problem with unlimited approvals
To save you a step next time, many apps ask for an unlimited allowance. If that contract is later hacked, or if the app was a scam from the start, it can take all of that token from your wallet without asking again.

[[fig]]

## How to see your approvals
Approval checkers read the blockchain and list every open allowance for your address: which token, which contract, and how much.

Etherscan has a token approval checker for Ethereum; BscScan has one for BNB Smart Chain; Revoke.cash covers many networks. You only paste your public address. None of them ever needs your recovery phrase.

## How to revoke
Revoking sets the allowance back to zero. It is a transaction, so it costs a small network fee, and you sign it in your own wallet.

Start with approvals you do not recognise, unlimited ones, and ones for apps you no longer use.

## Habits that prevent the problem
When an app asks for approval, read the amount. Where the wallet allows, approve only what you are about to use. Check your approvals every few months, and always after using a new app.

##! What to take from this
An approval lets a contract spend your tokens; it stays open until you change it.

Unlimited approvals are convenient and risky.

Approval checkers list every open allowance from your public address alone.

Revoking costs a small network fee and sets the allowance to zero.

No checker ever needs your recovery phrase; a site that asks for it is a scam.
""",
    "fa": """
علی ماه‌ها پیش یک بار با یک اپ معامله کرد. امروز بخشی از توکن‌هایش رفته و او هیچ انتقالی امضا نکرده.

چیزی که ماه‌ها پیش امضا کرد یک مجوز بود. هنوز باز بود.

## مجوز چیست
توکن‌ها روی اتریوم و شبکه‌های مشابه از استانداردی به نام `ERC-20` پیروی می‌کنند. این استاندارد تابعی به نام `approve` دارد: به آدرس دیگری، معمولاً قرارداد هوشمند یک اپ، اجازه می‌دهید تا سقف مشخصی از توکنتان را خرج کند.

اپ برای جابه‌جا کردن توکن‌ها هنگام معامله یا سپرده‌گذاری به این نیاز دارد. این عادی است.

## چرا مجوزها باز می‌مانند
مجوز با بستن اپ منقضی نمی‌شود. روی بلاکچین می‌ماند تا وقتی خودتان تغییرش بدهید. استاندارد آن را به شکل «سقف مجاز» ثبت می‌کند: این‌که آن قرارداد هنوز چقدر می‌تواند بردارد.

## مشکل مجوز نامحدود
خیلی از اپ‌ها برای این‌که دفعه‌ی بعد یک قدم کمتر بردارید، مجوز نامحدود می‌خواهند. اگر آن قرارداد بعدها هک شود، یا اپ از اول کلاهبرداری بوده باشد، می‌تواند همه‌ی آن توکن را بدون پرسش دوباره از کیف پولتان بردارد.

[[fig]]

## چطور مجوزها را ببینیم
ابزارهای بررسی مجوز بلاکچین را می‌خوانند و هر سقف مجاز باز آدرس شما را فهرست می‌کنند: کدام توکن، کدام قرارداد و چه مقدار.

اتراسکن برای اتریوم ابزار بررسی مجوز دارد؛ بی‌اس‌سی‌اسکن برای بی‌ان‌بی‌چین؛ و `Revoke.cash` شبکه‌های زیادی را پوشش می‌دهد. فقط آدرس عمومی‌تان را وارد می‌کنید. هیچ‌کدام هرگز به عبارت بازیابی شما نیاز ندارند.

## چطور لغو کنیم
لغو، سقف مجاز را به صفر برمی‌گرداند. این خودش یک تراکنش است، پس کارمزد کوچک شبکه دارد و آن را در کیف پول خودتان امضا می‌کنید.

از مجوزهایی شروع کنید که نمی‌شناسید، مجوزهای نامحدود، و مجوز اپ‌هایی که دیگر با آن‌ها کار نمی‌کنید.

## عادت‌هایی که جلوی مشکل را می‌گیرند
وقتی اپی مجوز می‌خواهد، مقدار را بخوانید. هر جا کیف پول اجازه می‌دهد، فقط همان مقداری را تأیید کنید که الان لازم دارید. هر چند ماه یک بار، و همیشه بعد از کار با اپی تازه، مجوزهایتان را بررسی کنید.

##! چه برداشتی کنیم
مجوز به یک قرارداد اجازه می‌دهد توکن شما را خرج کند و تا وقتی تغییرش ندهید باز می‌ماند.

مجوز نامحدود راحت است و خطرناک.

ابزارهای بررسی فقط با آدرس عمومی همه‌ی سقف‌های مجاز باز را فهرست می‌کنند.

لغو کارمزد کوچک شبکه دارد و سقف مجاز را صفر می‌کند.

هیچ ابزار بررسی‌ای به عبارت بازیابی نیاز ندارد؛ سایتی که آن را بخواهد کلاهبرداری است.
""",
    "fig": {
        "type": "flow",
        "title": ("Checking and revoking an approval", "بررسی و لغو یک مجوز"),
        "steps": [
            ("Open an approval checker for your network", "ابزار بررسی مجوز شبکه‌تان را باز کنید"),
            ("Enter your public address only", "فقط آدرس عمومی‌تان را وارد کنید"),
            ("Find unknown, unlimited or unused approvals", "مجوزهای ناشناخته، نامحدود یا بی‌استفاده را پیدا کنید"),
            ("Click revoke and sign in your own wallet", "لغو را بزنید و در کیف پول خودتان امضا کنید"),
            ("Pay the small network fee; the allowance is now zero", "کارمزد کوچک شبکه را بپردازید؛ سقف مجاز حالا صفر است"),
        ],
    },
    "related": {
        "title": ("Two lessons that connect", "دو درس مرتبط"),
        "text": (
            "Lesson 17 lists the everyday habits that keep digital money safe. Lesson 31 compares wallets and explains the recovery phrase.",
            "درس ۱۷ عادت‌های روزمره‌ای را می‌گوید که پول دیجیتال را امن نگه می‌دارند. درس ۳۱ کیف پول‌ها را مقایسه و عبارت بازیابی را توضیح می‌دهد.",
        ),
        "links": [("lesson17.html", "How not to lose your digital money", "چطور پول دیجیتالمان را از دست ندهیم؟"), ("lesson31.html", "Which wallet?", "کدام کیف پول؟")],
    },
    "concepts": (
        ["ERC-20", "approve", "Allowance", "Unlimited approval", "Approval checker", "Revoke"],
        ["ERC-20", "approve", "سقف مجاز", "مجوز نامحدود", "ابزار بررسی مجوز", "لغو"],
    ),
    "objectives": (
        ["Explain what an approval is.", "Say why approvals stay open.", "Describe the risk of unlimited approvals.", "Check your approvals from a public address.", "Revoke an approval safely."],
        ["توضیح بدهید مجوز چیست.", "بگویید چرا مجوزها باز می‌مانند.", "خطر مجوز نامحدود را شرح بدهید.", "مجوزهایتان را با آدرس عمومی بررسی کنید.", "یک مجوز را امن لغو کنید."],
    ),
    "quiz": [
        {"q": ("An ERC-20 approval lets a contract:", "مجوز ERC-20 به یک قرارداد اجازه می‌دهد:"),
         "options": [("Spend up to an amount of your token", "تا سقف مشخصی از توکن شما را خرج کند"), ("Read your recovery phrase", "عبارت بازیابی شما را بخواند"), ("Change your password", "رمز شما را عوض کند")], "answer": 0},
        {"q": ("When does an approval expire?", "مجوز کی منقضی می‌شود؟"),
         "options": [("Only when you change or revoke it", "فقط وقتی تغییرش بدهید یا لغوش کنید"), ("When you close the app", "وقتی اپ را ببندید"), ("After 24 hours", "بعد از ۲۴ ساعت")], "answer": 0},
        {"q": ("What does an approval checker need from you?", "ابزار بررسی مجوز از شما چه می‌خواهد؟"),
         "options": [("Your public address only", "فقط آدرس عمومی"), ("Your recovery phrase", "عبارت بازیابی"), ("Your private key", "کلید خصوصی")], "answer": 0},
        {"q": ("Revoking an approval:", "لغو یک مجوز:"),
         "options": [("Is a transaction with a small network fee", "یک تراکنش با کارمزد کوچک شبکه است"), ("Is free and needs no signature", "رایگان است و امضا نمی‌خواهد"), ("Deletes your wallet", "کیف پول را پاک می‌کند")], "answer": 0},
        {"q": ("Which approvals should you check first?", "کدام مجوزها را اول بررسی کنیم؟"),
         "options": [("Unknown, unlimited and unused ones", "ناشناخته، نامحدود و بی‌استفاده"), ("The newest only", "فقط جدیدترین"), ("None", "هیچ‌کدام")], "answer": 0},
    ],
    "sources": [
        ("https://eips.ethereum.org/EIPS/eip-20", "EIP-20: the ERC-20 token standard (approve, allowance)"),
        ("https://revoke.cash/learn/approvals/what-are-token-approvals", "Revoke.cash: what are token approvals"),
        ("https://etherscan.io/tokenapprovalchecker", "Etherscan: token approval checker"),
    ],
    "source_note": (
        "Tool names are examples, not endorsements; check that you are on the real address of any tool. Not investment advice.",
        "نام ابزارها نمونه است، نه توصیه؛ مطمئن شوید روی نشانی واقعی ابزار هستید. توصیه‌ی سرمایه‌گذاری نیست.",
    ),
}
