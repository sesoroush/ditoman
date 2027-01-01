"""Run after build_article.py for this page only: picture descriptions, and tables that fit a phone (the Bitcoin column
was off screen at the template's 480 px minimum). Usage, from the repo root:
  python3 data/series/standalone/gold-vs-bitcoin-full-comparison/after_build.py"""
import pathlib, re
SLUG = "gold-vs-bitcoin-full-comparison"
p = pathlib.Path(__file__).resolve().parents[4] / f"{SLUG}.html"
s = p.read_text(encoding="utf-8")
ALT = [  # (picture, which one on the page, description)
    ("daric", 0, "دو روی سکه طلای دریک هخامنشی؛ یک رو نقش شاه کمان‌دار و روی دیگر جای ضرب"),
    ("daric", 1, "Both sides of an Achaemenid gold daric: a kneeling archer king on one side and a punch mark on the other"),
    ("chart-size-fa", 0, "نمودار دو مربع هم‌مقیاس: همه طلای روی زمین ۲۵٫۴ تریلیون دلار و همه بیت‌کوین‌ها ۹۸۱ میلیارد دلار، نسبت ۲۶ به ۱"),
    ("chart-size-en", 0, "Two squares on one scale: all the gold above ground at $25.4 trillion and all the bitcoin at $981 billion, a ratio of 26 to 1"),
    ("chart-drawdown-fa", 0, "نمودار فاصله هر روز از قله قبلی: بیت‌کوین ۸۳ درصد در ۲۰۱۸، ۷۷ درصد در ۲۰۲۲ و ۶۵ درصد در ۲۰۲۶؛ طلا ۳۵ درصد در ۲۰۲۶"),
    ("chart-drawdown-en", 0, "Chart of the distance from the previous high: Bitcoin down 83 per cent in 2018, 77 in 2022 and 65 in 2026; gold down 35 per cent in 2026"),
    ("chart-iran-fa", 0, "نمودار یک میلیون تومان پس از پنج سال: طلای ۱۸ عیار ۱۹٫۴، سکه امامی ۱۹٫۳، بیت‌کوین ۱۰٫۱ و دلار آزاد ۹٫۷ میلیون تومان"),
    ("chart-iran-en", 0, "One million tomans after five years: 18-karat gold 19.4 million, Emami coin 19.3, Bitcoin 10.1 and the US dollar 9.7 million"),
    ]
for name, i, alt in ALT:
    hits = list(re.finditer(rf'(<img src="editorial/{SLUG}/{name}\.webp" loading="lazy" alt=")([^"]*)"', s))
    m = hits[i]
    s = s[:m.start(2)] + alt + s[m.end(2):]
s = s.replace('<div class="tw"><table>', '<div class="tw"><table style="min-width:0!important">')
p.write_text(s, encoding="utf-8")
