"""Run after build_article.py for this page only: picture descriptions, and tables that fit a phone.
Usage, from the repo root:  python3 data/series/standalone/drone-war-economics-million-drones-iran/after_build.py"""
import pathlib, re
SLUG = "drone-war-economics-million-drones-iran"
p = pathlib.Path(__file__).resolve().parents[4] / f"{SLUG}.html"
s = p.read_text(encoding="utf-8")
ALT = [  # (picture, which one on the page, description)
    ("chart-ladder-fa", 0, "نمودار نردبان قیمت به دلار: هدف ۵۰۰، پهپاد رهگیر ۱٬۰۰۰ تا ۲٬۰۰۰، شاهد ۱۳۶ از ۲۰ تا ۵۰ هزار، لوکاس ۳۵ هزار، تاماهاوک ۲٫۵ میلیون، پاتریوت ۴ میلیون، تاد ۱۲ تا ۱۵ میلیون"),
    ("chart-ladder-en", 0, "Price ladder in US dollars: goal 500, interceptor drone 1,000 to 2,000, Shahed-136 20,000 to 50,000, LUCAS 35,000, Tomahawk 2.5 million, Patriot 4 million, THAAD 12 to 15 million"),
    ("iran-army-drones", 0, "ردیف پهپادهای قرمز جت روی پایه‌های زرد در سالن، با پرچم ایران روی دیوار"),
    ("iran-army-drones", 1, "A row of red jet drones on yellow stands in a hall, with the flag of Iran along the wall"),
]
for name, i, alt in ALT:
    hits = list(re.finditer(rf'(<img src="editorial/{SLUG}/{name}\.webp" loading="lazy" alt=")([^"]*)"', s))
    m = hits[i]
    s = s[:m.start(2)] + alt + s[m.end(2):]
s = s.replace('<div class="tw"><table>', '<div class="tw"><table style="min-width:0!important">')
PHONE = '@media (max-width:640px){html[lang="en"] .tw th,html[lang="en"] .tw td{padding:8px 5px!important;font-size:.8rem!important;line-height:1.5!important}}@media (min-width:641px){figure img[src*="/chart-"]{display:block;width:560px!important;max-width:100%;margin:0 auto}}'
if PHONE not in s:
    s = s.replace("@media (max-width:640px){.stats{grid-template-columns:1fr 1fr}}", "@media (max-width:640px){.stats{grid-template-columns:1fr 1fr}}" + PHONE, 1)
assert PHONE in s
p.write_text(s, encoding="utf-8")
print("pictures:", len(ALT), "tables:", s.count("min-width:0!important"))
