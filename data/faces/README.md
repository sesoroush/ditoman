# چهره‌ها (Faces) — داده

هر نفر یک فایل: `data/faces/<slug>.json`. سازنده: `scripts/build_faces.py` (در `seo.yml` خودکار اجرا می‌شود)؛ بررسی و داده‌ی ساختاری: `scripts/faces_data.py`.

| خروجی | چه |
|---|---|
| `faces.html` و `faces.en.html` | گالری: کارت‌های هم‌اندازه، قاب مشکی، عکس مربع سیاه‌وسفید (سر و شانه) یا حروف اول، خط زعفرانی، نام فارسی راست‌چین و زیر آن نام انگلیسی و شرکت، نشان D. بدون شماره و رتبه؛ ترتیب الفبایی. |
| `face-<slug>.html` و `.en.html` | صفحه‌ی هر نفر با قالب ثابت (ترتیب پایین). |
| `faces/<slug>/bw-800.webp` و `og.jpg` | عکس مربع سیاه‌وسفید بریده‌شده دور نقطه‌ی تمرکز (سر و شانه)، و تصویر اشتراک بدون متن. |
| `social/face-<slug>/telegram.png` | کارت مربع ۱۰۸۰×۱۰۸۰ برای تلگرام: `python3 scripts/faces_card.py <slug>` (Playwright، محلی) |

قالب صفحه‌ی نفر، به همین ترتیب: نام فارسی و انگلیسی → سمت و شرکت با لینک به پرونده‌اش در بانک شرکت‌ها → نقطه‌ی شروع → عددهای کلیدی (هر عدد با تاریخ و منبع) → نقطه‌ی عطف → مقایسه → درس برای خواننده → منابع → تاریخ بررسی و «اگر اصلاحی دارید بنویسید».

## وضعیت‌ها
- `published`: در گالری، قابل نمایه، در sitemap. از نخستین نفرِ منتشرشده، پیوند گالری در `iran.html` و `companies.html` می‌آید (فقط این دو صفحه؛ منو، فوتر و صفحه‌ی اول دست نمی‌خورند). تا آن موقع گالری `noindex` است.
- `draft`: صفحه با `noindex` ساخته می‌شود و در گالری نیست.
- `sample`: فقط در `data/faces/samples/`، با شناسه‌ی `sample-…`؛ فقط با `python3 scripts/build_faces.py --samples` برای پیش‌نمایش محلی ساخته می‌شود. صفحه‌هایش در `.gitignore` و `_config.yml` کنار گذاشته شده‌اند و هرگز منتشر نمی‌شوند. خروجی `--samples` (گالری و بلوک پیوند) را commit نکنید.

## فیلدها
```json
{
 "slug": "firstname-lastname",
 "status": "draft",
 "name": {"fa": "", "en": ""},
 "company": {"slug": "<slug در data/companies>", "name": {"fa": "", "en": ""}, "role": {"fa": "", "en": ""}},
 "photo": {"file": "faces/<slug>/photo.jpg", "allowed": true, "author": "", "licence": "CC BY-SA 4.0",
           "licence_url": "https://…", "source": "https://commons.wikimedia.org/wiki/File:…", "focal": "50% 35%"},
 "initials": {"fa": "", "en": ""},
 "summary": {"fa": "", "en": ""},
 "start": {"text": {"fa": "", "en": ""}, "src": [1]},
 "numbers": [{"label": {"fa": "", "en": ""}, "value": {"fa": "", "en": ""}, "date": {"fa": "", "en": ""}, "src": [1]}],
 "turning_point": {"when": {"fa": "", "en": ""}, "text": {"fa": "", "en": ""}, "src": [1]},
 "comparison": {"text": {"fa": "", "en": ""}, "src": [1]},
 "lesson": {"fa": "", "en": ""},
 "sources": [{"id": 1, "title": "", "title_en": "", "publisher": "", "date": "YYYY-MM-DD", "url": "https://…"}],
 "reviewed": {"iso": "YYYY-MM-DD", "fa": "", "en": ""}
}
```
- عکس فقط با مجوز آزاد و مستند (همان قاعده‌ی DESIGN_SYSTEM: Commons با CC BY، CC BY-SA، CC0 یا مالکیت عمومی) و فقط عکسِ خودِ همان شخص. اگر نیست: `"photo": null` و `initials` پر شود؛ کارت حروف اول در همان قاب می‌آید.
- `company.slug` باید در `data/companies/` باشد؛ برای `published` آن پرونده هم باید `published` باشد.
- عدد بدون تاریخ یا منبع، و منبعی که در فهرست `sources` نیست، پذیرفته نمی‌شود و ساخت متوقف می‌شود.
