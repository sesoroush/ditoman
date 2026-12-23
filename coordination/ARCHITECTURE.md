# معماری فنی — ARCHITECTURE

آخرین به‌روزرسانی: 4 Dec 2026 — Claude

## میزبانی و انتشار
- کد و محتوا: مخزن GitHub **`sesoroush/ditoman`** (عمومی)، شاخه‌ی اصلی `main`. مخزن جدای وایت‌پیپر: `sesoroush/ditoman-whitepaper`.
- میزبانی: GitHub Pages، حالت کلاسیک (ساخت Jekyll از `main`)، دامنه‌ی `ditoman.com` از فایل `CNAME`.
- هر push به `main` یعنی انتشار روی سایت زنده، معمولاً در چند دقیقه.
- `_config.yml` فهرست چیزهایی را دارد که منتشر نمی‌شوند: `scripts/`، `.github/`، `calendar/data`، `coordination/`، منابع طراحی و نسخه‌های PNG اصلی تصاویر.

## ساختار سایت
- سایت ایستا: فایل‌های HTML ساخته‌شده در ریشه‌ی مخزن، به‌علاوه‌ی CSS و JS ساده (بدون فریم‌ورک و بدون سرور).
- نام‌گذاری زبان: `page.html` فارسی (پایه)، `page.en.html` انگلیسی، `page.<ar|zh|tr|ru|pt|es|fr|de>.html` برای زبان‌های دیگر. از ۱۰ دسامبر ۲۰۲۶ فقط fa و en فعال‌اند (`SITEMAP_LANGS` در `scripts/build_seo.py`): صفحه‌های هشت زبان دیگر به‌جز `index.<lang>.html` برچسب `noindex, follow` دارند و در sitemap نیستند. ترجمه‌ی روزانه متوقف است (صف `data/i18n/translation-queue.json` سر جایش مانده). بازگرداندن یک زبان: افزودن کدش به `SITEMAP_LANGS` و ساخت دوباره.
- پوشه‌ها:
  - `assets/`، `img/`، `photos/`، `social/` — تصویرها، جلدها، کاورهای شبکه‌های اجتماعی (WebP برای سایت).
  - `data/` — داده‌ی ساختاریافته: `front.json` (تنظیم صفحه‌ی اول)، `tags.json` و `tags-assigned.json`، `companies/`، `books/`، `iran/`، `guides/`، `i18n/`، `photos.json`، `seo/`.
  - `market/` — قیمت‌ها (`latest.json`)، تاریخچه، گزارش روزانه، و فایل‌های trigger که workflowها را راه می‌اندازند.
  - `telegram/` — هر پست تلگرام یک فایل Markdown است. **push یک فایل تازه در `telegram/*.md` به `main` یعنی ارسال به کانال.**
  - `companies/`، `iran/`، `guide/`، `press/`، `calendar/`، `world/` — بخش‌های محتوایی.
  - `preview/` — پیش‌نمایش‌های طراحی (noindex).
  - `scripts/` — همه‌ی سازنده‌ها و ابزارها (Python).
  - `coordination/` — همین مستندات.

## سازنده‌ها (scripts/)
| اسکریپت | کار |
|---|---|
| `build_front.py` | صفحه‌ی اول و صفحه‌های موضوعی (markets، technology، lights-on و …) از داده‌ی موجود |
| `build_articles.py`، `build_lang_pages.py`، `build_en_pages.py`، `build_ar_pages.py`، `lang_unify.py` | مقاله‌ها و نسخه‌های زبانی |
| `build_chrome.py` | یک هدر، یک منو، یک فوتر و یک پوسته برای همه‌ی صفحه‌ها |
| `build_seo.py`، `build_search.py`، `build_links.py`، `build_tags.py`، `build_feed.py` | متادیتا، sitemap، نمایه‌ی جست‌وجو، پیوند داخلی، برچسب‌ها، فید |
| `build_companies.py`، `build_iran.py`، `build_guides.py`، `build_photos.py`، `build_unesco.py` | بخش‌های داده‌محور |
| `books/` | خلاصه‌ی کتاب‌ها (README.md خودش را دارد) |
| `lessons/` | درس‌ها (ROADMAP.md) |
| `seo/audit.py`، `seo/check.py`، `seo/gsc_fetch.py` | ممیزی SEO و خواندن Search Console/GA4 |
| `i18n/` | استخراج و ورود ترجمه‌ها و قواعد زبانی |
| `whitepaper/` | ساخت وایت‌پیپر (V5 فارسی) |

## صفحه‌ی فارسی فقط فارسی (۲۳ دسامبر ۲۰۲۶)
- `X.html` منبع دوزبانه‌ی `X.en.html` و زبان‌های دیگر است، ولی از سایت فقط فارسی دیده می‌شود. `scripts/fa_only.py` متن انگلیسی پنهان را از HTML برمی‌دارد و فشرده در یک کامنت همان صفحه نگه می‌دارد (همان روش `nav_v2.py` برای هدر قدیم).
- سازنده‌ها خودکار آن را برمی‌گردانند: `build_chrome.py` در شروع زنجیره و `nav_v2.restore()`؛ `build_links.py` در پایان دوباره جمع می‌کند. `section_index.py`، `build_price_pages.py` و صفحه‌ی اول (`home.yml`) هم خودشان این کار را می‌کنند.
- گزارش تازه مثل قبل دوزبانه push می‌شود؛ Search upkeep آن را تمیز می‌کند.
- **ویرایش دستی متن انگلیسی یک صفحه‌ی منتشرشده:** اول `python3 scripts/fa_only.py --restore X.html`، بعد ویرایش، بعد push. بررسی: `python3 scripts/fa_only.py --check`.
- `?lang=en` روی صفحه‌ی فارسی، و خواننده‌ای که قبلاً انگلیسی را انتخاب کرده، به `X.en.html` می‌رود. `?lang=fa` و لینک‌های تلگرام روی همان صفحه‌ی فارسی می‌مانند.

## GitHub Actions (`.github/workflows/`)
| Workflow | راه‌انداز | کار | Secret |
|---|---|---|---|
| `telegram.yml` | push به `telegram/*.md` یا دستی | ارسال پست تلگرام؛ پیش از ارسال `publish_check.py --gate` (شاخه‌ی homepage-2026-12-04، منتظر تأیید) | `TELEGRAM_BOT_TOKEN` |
| `telegram-edit.yml`، `telegram-delete.yml` | دستی | ویرایش/حذف پست | `TELEGRAM_BOT_TOKEN` |
| `telegram-admin.yml` | push به `telegram/admin/requests/*.json` یا دستی | کارهای مدیریتی کانال با فهرست مجاز (`scripts/tg_admin.py`)، گزارش در Issue | `TELEGRAM_BOT_TOKEN` |
| `daily-report.yml` | `market/trigger-report.txt` | گزارش قیمت روزانه (و عکس تلگرام) | `TELEGRAM_BOT_TOKEN` |
| `market.yml`، `history.yml`، `tse.yml`، `imi.yml` | trigger یا دستی | قیمت‌ها و داده‌ی بورس | — |
| `seo.yml` (Search upkeep) | push صفحه‌های HTML و داده، `data/front.json`؛ هر چهار ساعت (۰۳:۴۰، ۰۷:۴۰ … ۲۳:۴۰ UTC) | بازسازی SEO، جست‌وجو و صفحه‌ی اول؛ بررسی انتشار (`data/publish-log.json`) | — |
| `gsc.yml` | روزانه ۰۵:۱۷ UTC | خواندن Search Console و GA4 و ذخیره در مخزن خصوصی (متغیر `GSC_DATA_REPO`) | `GSC_SERVICE_ACCOUNT` (فقط‌خواندنی)، `GSC_DATA_TOKEN` |
| `book-covers.yml`، `book-jacket-candidates.yml`، `logos.yml`، `fetch-assets.yml`، `wiki.yml`، `video-check.yml`، `diag.yml` | trigger یا دستی | جلد کتاب، لوگو، تصویر، ویکی‌پدیا، ویدیو، وضعیت TMN | — |

کامیت‌های خودکار با نام `ditoman-bot` ثبت می‌شوند.

## صفحه‌ی اول و انتشار
- یک گزارش یک بار منتشر می‌شود: صفحه‌ی فارسی `slug.html` (با کاور در `social/slug/`)، سپس پست تلگرام در `telegram/*.md` که به همان صفحه لینک می‌دهد و همان کاور را نشان می‌دهد.
- زمان انتشار = زمان نخستین کامیت صفحه روی main (`git log --diff-filter=A`). صفحه‌ی اول، `datePublished` و news-sitemap از همین می‌خوانند.
- صفحه‌ی اول (`build_front.py`، از `build_search.py` در Search upkeep): تیتر اول = جدیدترین گزارش، مگر pin معتبر در `data/front.json`؛ سه گزارش بعدی انتخاب تحریریه؛ بقیه تازه‌ها و بخش‌ها.
- `scripts/publish_check.py`: گزارش هماهنگی سایت و تلگرام و دروازه‌ی پیش از ارسال تلگرام.

## تصویر خبری (۴ دسامبر)
- `editorial/<slug>/16x9-{400,800,1600}.webp` و `og.jpg` ساخته‌ی `scripts/make_editorial.py` (محلی، Pillow + numpy)؛ ثبت در `data/editorial.json`؛ نقطه‌ی تمرکز در `data/focal.json`.
- `build_front.py` تصویر را از `data/editorial.json` می‌خواند و همیشه داخل `.dm-frame` (۱۶:۹) می‌گذارد؛ گزارشِ بی‌فایل تصویر پیش‌فرض دسته را می‌گیرد. `build_seo.py` og:image را روی `editorial/<slug>/og.jpg` می‌گذارد؛ فهرست جست‌وجو کاور مربع کوچک را نگه می‌دارد.

## داده‌ی مخاطب
- Search Console و GA4 (حساب جدای «Ditoman») با یک حساب سرویس فقط‌خواندنی؛ کلید فقط در GitHub Secrets است.

## بازگشت (Rollback)
- پیش از هر تغییر مهم: `git branch backup-YYYY-MM-DD-<name> main && git push origin backup-...`.
- برای بازگشت یک تغییر: `git revert <commit>` روی `main` (تاریخچه پاک نمی‌شود).
- برای بازگشت کامل به یک نقطه: محتوای شاخه‌ی پشتیبان با یک کامیت تازه روی `main` برگردانده می‌شود، نه با force-push.
- هر ورودی CHANGELOG.md نقطه‌ی بازگشت خودش را نام می‌برد.

## آزمون پس از هر تغییر
خزش کامل سایت ساخته‌شده (لینک و تصویر خراب، صفحه‌ی یتیم، عنوان/توضیح تکراری، H1، canonical/hreflang، JSON-LD)، آزمون مرورگر بی‌سر در عرض‌های موبایل تا دسکتاپ (اسکرول افقی، خطای JS، نشت متن فارسی در زبان‌های دیگر)، و بررسی موفقیت GitHub Pages و `seo.yml`.

## بانک لوگو و آسمان زنده (V4.0)
- `scripts/make_brand.py` از `brand/source/` سه حالت هر لوگو (`dark`, `light`, `live`)، WebP در سه اندازه، `geometry.json` و SVG ردیابی‌شده می‌سازد.
- `scripts/build_front.py`: `logo_img()` (تصویر `live` با دیسک شفاف + عنصر `.lg-sky` پشت آن)، `SKY` (شش حالت)، `live_css()` (CSS آسمان، به `theme.css` از طریق `build_chrome.py` می‌رود).
- `menu.js`: ساعت محلی با `Intl` (بازگشت به لیسبون، سپس UTC) → `html[data-sky]`؛ هنگام بارگذاری، هر دقیقه، بازگشت به تب. بدون JS دیسک مشکی. `occasion()` برای مناسبت‌ها آماده ولی غیرفعال.

