# معماری فنی — ARCHITECTURE

آخرین به‌روزرسانی: 4 Dec 2026 — Claude

## میزبانی و انتشار
- کد و محتوا: مخزن GitHub **`sesoroush/ditoman`** (عمومی)، شاخه‌ی اصلی `main`. مخزن جدای وایت‌پیپر: `sesoroush/ditoman-whitepaper`.
- میزبانی: GitHub Pages، حالت کلاسیک (ساخت Jekyll از `main`)، دامنه‌ی `ditoman.com` از فایل `CNAME`.
- هر push به `main` یعنی انتشار روی سایت زنده، معمولاً در چند دقیقه.
- `_config.yml` فهرست چیزهایی را دارد که منتشر نمی‌شوند: `scripts/`، `.github/`، `calendar/data`، `coordination/`، منابع طراحی و نسخه‌های PNG اصلی تصاویر.

## ساختار سایت
- سایت ایستا: فایل‌های HTML ساخته‌شده در ریشه‌ی مخزن، به‌علاوه‌ی CSS و JS ساده (بدون فریم‌ورک و بدون سرور).
- نام‌گذاری زبان: `page.html` فارسی (پایه)، `page.en.html` انگلیسی، `page.<ar|zh|tr|ru|pt|es|fr|de>.html` برای زبان‌های دیگر. همه‌ی صفحه‌ها هنوز در هر ده زبان نیستند؛ ترجمه به‌تدریج و روزانه انجام می‌شود (صف: `data/i18n/translation-queue.json`).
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

## GitHub Actions (`.github/workflows/`)
| Workflow | راه‌انداز | کار | Secret |
|---|---|---|---|
| `telegram.yml` | push به `telegram/*.md` یا دستی | ارسال پست تلگرام | `TELEGRAM_BOT_TOKEN` |
| `telegram-edit.yml`، `telegram-delete.yml` | دستی | ویرایش/حذف پست | `TELEGRAM_BOT_TOKEN` |
| `telegram-admin.yml` | push به `telegram/admin/requests/*.json` یا دستی | کارهای مدیریتی کانال با فهرست مجاز (`scripts/tg_admin.py`)، گزارش در Issue | `TELEGRAM_BOT_TOKEN` |
| `daily-report.yml` | `market/trigger-report.txt` | گزارش قیمت روزانه (و عکس تلگرام) | `TELEGRAM_BOT_TOKEN` |
| `market.yml`، `history.yml`، `tse.yml`، `imi.yml` | trigger یا دستی | قیمت‌ها و داده‌ی بورس | — |
| `seo.yml` (Search upkeep) | push صفحه‌های HTML و داده، روزانه ۱۹:۴۰ UTC | بازسازی SEO و جست‌وجو | — |
| `gsc.yml` | روزانه ۰۵:۱۷ UTC | خواندن Search Console و GA4 | `GSC_SERVICE_ACCOUNT` (فقط‌خواندنی) |
| `book-covers.yml`، `book-jacket-candidates.yml`، `logos.yml`، `fetch-assets.yml`، `wiki.yml`، `video-check.yml`، `diag.yml` | trigger یا دستی | جلد کتاب، لوگو، تصویر، ویکی‌پدیا، ویدیو، وضعیت TMN | — |

کامیت‌های خودکار با نام `ditoman-bot` ثبت می‌شوند.

## داده‌ی مخاطب
- Search Console و GA4 (حساب جدای «Ditoman») با یک حساب سرویس فقط‌خواندنی؛ کلید فقط در GitHub Secrets است.

## بازگشت (Rollback)
- پیش از هر تغییر مهم: `git branch backup-YYYY-MM-DD-<name> main && git push origin backup-...`.
- برای بازگشت یک تغییر: `git revert <commit>` روی `main` (تاریخچه پاک نمی‌شود).
- برای بازگشت کامل به یک نقطه: محتوای شاخه‌ی پشتیبان با یک کامیت تازه روی `main` برگردانده می‌شود، نه با force-push.
- هر ورودی CHANGELOG.md نقطه‌ی بازگشت خودش را نام می‌برد.

## آزمون پس از هر تغییر
خزش کامل سایت ساخته‌شده (لینک و تصویر خراب، صفحه‌ی یتیم، عنوان/توضیح تکراری، H1، canonical/hreflang، JSON-LD)، آزمون مرورگر بی‌سر در عرض‌های موبایل تا دسکتاپ (اسکرول افقی، خطای JS، نشت متن فارسی در زبان‌های دیگر)، و بررسی موفقیت GitHub Pages و `seo.yml`.
