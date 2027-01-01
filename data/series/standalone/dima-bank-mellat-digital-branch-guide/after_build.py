"""Run after build_article.py for this page only: tables that fit a phone (the last column was off screen at the
template's 480 px minimum) and full picture descriptions for the three charts and the photo. Usage, from the repo root:
  python3 data/series/standalone/dima-bank-mellat-digital-branch-guide/after_build.py"""
import pathlib, re
SLUG = "dima-bank-mellat-digital-branch-guide"
p = pathlib.Path(__file__).resolve().parents[4] / f"{SLUG}.html"
s = p.read_text(encoding="utf-8")
ALT = {
    "chart-growth-fa": "نمودار رشد دیما: نزدیک ۲ میلیون در اسفند ۱۴۰۴، ۲٫۳ در اردیبهشت، ۲٫۵ در خرداد، ۳٫۵ در شهریور و ۵ میلیون در آبان ۱۴۰۵",
    "chart-growth-en": "Chart of Dima’s growth: about 2 million in February 2026, 2.3 in May, 2.5 in June, 3.5 in August and 5 million in November",
    "chart-fee-fa": "نمودار کارمزد فرستادن ۱۵ میلیون تومان: پایا ۱٬۵۰۰، پل ۳٬۰۰۰ و کارت‌به‌کارت ۶٬۰۰۰ تومان",
    "chart-fee-en": "Chart of the fee for sending 15 million tomans: Paya 1,500, Pol 3,000 and card-to-card 6,000 tomans",
    "chart-world-fa": "نمودار مشتری به ازای هر ۱۰۰ نفر جمعیت: نوبانک برزیل ۵۶، کاکائوبانک کره جنوبی ۵۴، انپارا ترکیه ۱۰، یونو هند ۷ و دیما ایران ۵",
    "chart-world-en": "Chart of customers per 100 people: Nubank in Brazil 56, KakaoBank in South Korea 54, Enpara in Türkiye 10, YONO in India 7 and Dima in Iran 5",
}
for name, alt in ALT.items():
    s, n = re.subn(rf'(<img src="editorial/{SLUG}/{name}\.webp" loading="lazy" alt=")[^"]*"', lambda m: m.group(1) + alt + '"', s)
    assert n == 1, (name, n)
hq = iter(("ساختمان شیشه‌ای بانک ملت در یک چهارراه مرکز تهران، با تاکسی سبز در پیش‌زمینه",
           "The glass Bank Mellat building at a crossroads in central Tehran, with a green taxi in the foreground"))
s, n = re.subn(rf'(<img src="photos/{SLUG}/headquarters\.webp" loading="lazy" alt=")[^"]*"', lambda m: m.group(1) + next(hq) + '"', s)
assert n == 2, n
s = s.replace('<div class="tw"><table>', '<div class="tw"><table style="min-width:0!important">')
p.write_text(s, encoding="utf-8")
