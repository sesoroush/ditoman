"""Run after build_article.py for this page only: picture descriptions, and tables that fit a phone.
Usage, from the repo root:  python3 data/series/standalone/gold-2027-war-dollar-crypto-outlook/after_build.py"""
import pathlib, re
SLUG = "gold-2027-war-dollar-crypto-outlook"
p = pathlib.Path(__file__).resolve().parents[4] / f"{SLUG}.html"
s = p.read_text(encoding="utf-8")
ALT = [  # (picture, which one on the page, description)
    ("chart-paths-fa", 0, "نمودار قیمت طلا در ۲۰۲۵ و ۲۰۲۶ و سه محدوده ۲۰۲۷: سربالایی ۴٬۰۱۸ تا ۴٬۳۸۴، هموار ۳٬۴۷۰ تا ۳٬۸۳۶ و سرازیری ۳٬۱۰۵ تا ۳٬۲۸۸ دلار"),
    ("chart-paths-en", 0, "Gold price in 2025 and 2026 with three ranges for 2027: uphill $4,018 to $4,384, level $3,470 to $3,836, downhill $3,105 to $3,288"),
    ("chart-eight-fa", 0, "نمودار میله‌ای تغییر طلا یک ماه پس از هشت بحران: چهار رشد از ۲٫۶ تا ۷٫۹ درصد و چهار افت از ۰٫۹ تا ۱۴٫۲ درصد"),
    ("chart-eight-en", 0, "Bar chart of gold one month after eight crises: four rises from 2.6 to 7.9 per cent and four falls from 0.9 to 14.2 per cent"),
    ("chart-war-fa", 0, "نمودار سه خط با مبنای ۱۰۰ در ۲۷ فوریه ۲۰۲۶؛ در پایان سال نفت برنت ۱۲۳، بیت‌کوین ۷۵ و طلا ۶۸"),
    ("chart-war-en", 0, "Three lines set to 100 on 27 February 2026; at year-end Brent stands at 123, Bitcoin at 75 and gold at 68"),
    ("chart-dollar-fa", 0, "نمودار ارزش دلار با مبنای ۱۰۰ در پایان ۲۰۰۶؛ در ۲۰۲۶ برابر ارزهای دیگر ۱۲۸، در سبد خرید آمریکا ۶۰ و در برابر طلا ۱۸"),
    ("chart-dollar-en", 0, "Value of the dollar set to 100 at the end of 2006; in 2026 it is 128 against other currencies, 60 in a US shopping basket and 18 in gold"),
    ("west-point", 0, "ردیف شمش‌های طلا روی چرخ‌های انبار و نوشته‌های یادگاری روی دیوار"),
    ("west-point", 1, "Rows of gold bars on storage carts in front of a wall covered with signatures"),
]
for name, i, alt in ALT:
    hits = list(re.finditer(rf'(<img src="editorial/{SLUG}/{name}\.webp" loading="lazy" alt=")([^"]*)"', s))
    m = hits[i]
    s = s[:m.start(2)] + alt + s[m.end(2):]
s = s.replace('<div class="tw"><table>', '<div class="tw"><table style="min-width:0!important">')
# the English words are longer: smaller type and narrower cells on a phone, so the last column stays in view;
# the tall charts stay inside one screen on a computer
PHONE = '@media (max-width:640px){html[lang="en"] .tw th,html[lang="en"] .tw td{padding:8px 5px!important;font-size:.8rem!important;line-height:1.5!important}}@media (min-width:641px){figure img[src*="/chart-"]{display:block;width:560px!important;max-width:100%;margin:0 auto}}'
if PHONE not in s:
    s = s.replace("@media (max-width:640px){.stats{grid-template-columns:1fr 1fr}}", "@media (max-width:640px){.stats{grid-template-columns:1fr 1fr}}" + PHONE, 1)
assert PHONE in s
p.write_text(s, encoding="utf-8")
print("pictures:", len(ALT), "tables:", s.count("min-width:0!important"))
