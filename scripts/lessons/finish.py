#!/usr/bin/env python3
"""The last step of every lesson page (1-100): one quiz format, one reading order, links into the rest of the site.

    python3 scripts/lessons/finish.py            # all lessons
    python3 scripts/lessons/finish.py 12 55      # only these
    python3 scripts/lessons/finish.py --check    # says what would change, writes nothing

build.py calls finish() too, so a lesson built again keeps all of this. Running it twice changes nothing.

What it does to lessonNN.html (the bilingual source; the English and other editions are made from it as usual):
  style      figures, tables, answers and buttons come from lesson.css instead of two style blocks in every page
  pictures   a licensed photo from credits100.json at the top (number 100 + lesson); a lesson without one keeps its drawn cover,
             with a Persian description on the Persian page and its size
  quiz       the answer opens under "Show answer"; lessons 3 and 4 have real questions; in lessons 24-50 the right
             option is no longer always the first one
  next       Previous and Next follow the learning paths of learn.html, not the lesson number
  step       the third box under the title is the lesson's step on the learning path (lessons 1-50 showed "learning
             points" there, which nothing counted; removed on the manager's word, 2 January 2027)
  links      links.json: reports, a book, a company or an Iran page, a free tool, and the exercise of the Learning Lab
  progress   lesson.js: "I have read this lesson", kept in the reader's own browser
  search     learn-keys.json, the key ideas behind the search box of learn.html (from keys.json and scripts/meta.json)
The links, lesson.js and the new options of lessons 3 and 4 are in Persian and English only (full:start ... full:end).
"""
import hashlib
import html
import itertools
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.append(str(ROOT / "scripts"))
import fa_only  # noqa: E402

FA = "۰۱۲۳۴۵۶۷۸۹"
LET = {"en": "ABCD", "fa": ["الف", "ب", "ج", "د"]}
P_FA = '<p lang="fa" dir="rtl" style="text-align:right">'
FULL, END = "<!--full:start-->", "<!--full:end-->"
LAB = "ditoman-learning-lab-ten-practice-cases"


def fa_num(n):
    return "".join(FA[int(c)] for c in str(n))


def esc(s):
    return html.escape(s, quote=False)


def slug(n):
    return f"lesson{n:02d}"


def order():
    """Lesson numbers in the order of the learning paths, read from learn.html."""
    s = (ROOT / "learn.html").read_text(encoding="utf-8")
    o = [int(x) for x in re.findall(r'<a class="lesson-card[^"]*" href="lesson(\d+)\.html"', s)]
    assert sorted(o) == list(range(1, 101)), "learn.html must list lessons 1-100 once each"
    return o


# ---------------------------------------------------------------- small corrections, lesson by lesson
TEXT = {
    # overtaken by events, checked on 1 January 2027 (OCC Bulletin 2026-50; Parliament-Council agreement of 10 December 2026)
    7: [("the US Federal Reserve announces its rate decision on Wednesday 28 October 2026, and the US midterm elections take place on 3 November 2026.",
         "the US Federal Reserve announced its rate decision on Wednesday 28 October 2026, and the US midterm elections took place on 3 November 2026."),
        ("آمریکا تصمیم نرخ بهره را چهارشنبه ۲۸ اکتبر ۲۰۲۶ اعلام می‌کند و انتخابات میان‌دوره‌ای آمریکا ۳ نوامبر ۲۰۲۶ برگزار می‌شود.",
         "آمریکا تصمیم نرخ بهره را چهارشنبه ۲۸ اکتبر ۲۰۲۶ اعلام کرد و انتخابات میان‌دوره‌ای آمریکا ۳ نوامبر ۲۰۲۶ برگزار شد."),
        ("And size any position by what you can afford to lose, as in the last lesson.",
         "And size any position by what you can afford to lose."),
        ("و اندازه‌ی هر موقعیت را مثل درس قبل با آنچه توان از دست دادنش را دارید تعیین کنید",
         "و اندازه‌ی هر موقعیت را با آنچه توان از دست دادنش را دارید تعیین کنید")],
    8: [("A European Parliament committee approved its position in June 2026, and the earliest launch being discussed is 2029.",
         "On 10 December 2026 the European Parliament and the Council agreed on its legal framework. The law still needs formal adoption, and the European Central Bank has set no launch date."),
        ("یک کمیسیون پارلمان اروپا در ژوئن ۲۰۲۶ موضعش را تصویب کرد و زودترین زمان راه‌اندازی که مطرح است ۲۰۲۹ است.",
         "پارلمان اروپا و شورای اتحادیه‌ی اروپا ۱۰ دسامبر ۲۰۲۶ بر سر چارچوب قانونی آن به توافق رسیدند. این قانون هنوز تصویب رسمی می‌خواهد و بانک مرکزی اروپا تاریخی برای راه‌اندازی اعلام نکرده است."),
        ("European Parliament committee backs the digital euro (June 2026)</a></li>\n",
         'European Parliament committee backs the digital euro (June 2026)</a></li>\n<li><a href="https://www.eunews.it/en/2026/12/10/european-parliament-and-council-reach-agreement-on-the-digital-euro/" target="_blank" rel="noopener noreferrer">Eunews, Parliament and Council agree on the digital euro (10 December 2026)</a></li>\n')],
    11: [("The law takes effect on the earlier of two dates: 18 months after enactment, or 120 days after the main regulators issue their final rules.",
          "The law takes effect on 18 January 2027, and so does the final rule of the bank regulator OCC."),
         ("این قانون زودتر از دو تاریخ اجرایی می‌شود: ۱۸ ماه پس از تصویب، یا ۱۲۰ روز پس از آنکه نهادهای اصلی ناظر قواعد نهایی را منتشر کنند.",
          "این قانون از ۱۸ ژانویه‌ی ۲۰۲۷ اجرا می‌شود و قاعده‌ی نهایی OCC، نهاد ناظر بانک‌ها، هم از همان روز."),
         ("So the detailed rules are still being written, and they are not the same everywhere.", "Other detailed rules are still being written, and they are not the same everywhere."),
         ("پس قواعد جزئی هنوز در حال نوشته شدن است و در همه‌ی کشورها یکسان نیست.", "قواعد جزئی دیگر هنوز در حال نوشته شدن است و در همه‌ی کشورها یکسان نیست."),
         ("Effective date rule (18 months or 120 days after final regulations)</li>",
          'Effective date rule (18 months or 120 days after final regulations)</li>\n<li><a href="https://www.occ.gov/news-issuances/bulletins/2026/bulletin-2026-50.html" target="_blank" rel="noopener noreferrer">OCC Bulletin 2026-50: GENIUS Act Regulations, Final Rule</a> — The Act and the rule take effect on 18 January 2027</li>')],
    22: [("In her 2005 book *All Your Worth*,", "In her 2005 book “All Your Worth”,")],
    # sums with a minus or a division keep their order (first number on the left) inside a Persian sentence
    41: [("میانگین هزینه‌اش ۵۹۰ ÷ ۰٫۰۲۰ = ۲۹٬۵۰۰ دلار", 'میانگین هزینه‌اش <bdi dir="ltr">۵۹۰ ÷ ۰٫۰۲۰ = ۲۹٬۵۰۰</bdi> دلار')],
    49: [("اتر دریافتی = ۱۰۰ − ۲۰٬۰۰۰٬۰۰۰ ÷ (۲۰۰٬۰۰۰ + مبلغ خرج)،", 'اتر دریافتی برابر است با <bdi dir="ltr">۱۰۰ − ۲۰٬۰۰۰٬۰۰۰ ÷ (۲۰۰٬۰۰۰ + مبلغ خرج)</bdi>،')],
    # a long word in a narrow table may go to the next line at its half-space
    86: [("<th>انرژی (کیلووات‌ساعت)</th>", "<th>انرژی (کیلووات‌<wbr>ساعت)</th>"),
         ("<th>کیلووات‌ساعت بر مترمکعب</th>", "<th>کیلووات‌<wbr>ساعت بر مترمکعب</th>")],
    50: [("Fifty lessons, one page. This last lesson turns what we have learned into a simple ten-year plan",
          "One page. This lesson turns what we have learned into a simple ten-year plan"),
         ("پنجاه درس، یک صفحه. این درس آخر آموخته‌ها را به یک نقشه‌ی ساده‌ی ده‌ساله تبدیل می‌کند",
          "یک صفحه. این درس آموخته‌ها را به یک نقشه‌ی ساده‌ی ده‌ساله تبدیل می‌کند")],
}
OLD_QUIZ = [
    (r">\s*Future Quiz Bank\s*<", ">Quiz<"), (r">\s*Future Quiz\s*<", ">Quiz<"), (r">\s*Knowledge Check\s*<", ">Quiz<"),
    (r">\s*(?:بانک سؤالات آزمون آینده|بانک پرسش‌های آزمونک آینده|آزمون آینده|آزمونک آینده|سنجش دانش)\s*<", ">آزمونک<"),
    (r">\s*۵ سؤال\s*<", ">۵ پرسش<"), (r">\s*۶ سؤال\s*<", ">۶ پرسش<"),
    (r">\s*سؤال ([۰-۹])\s*</h", r">پرسش \1</h"),
    (r">\s*Read the lesson in English or Persian\. This structure is designed for [^<]*<", ">Read the lesson in English or Persian.<"),
    (r">\s*درس را به فارسی یا انگلیسی بخوانید\. این ساختار برای [^<]*<", ">درس را به فارسی یا انگلیسی بخوانید.<"),
]
SUB = ("Check what stayed with you. Open each answer after choosing.",
       "ببین چه چیزی در ذهنت مانده. پس از انتخاب، پاسخ را باز کن.")
OLD_SUB = [
    r"These questions are prepared for the future Ditoman quiz and participation system\.[^<]*",
    r"These questions can later become part of Ditoman quizzes[^<]*",
    r"Check what stayed with you\. The answer is under each question\.",
]
OLD_SUB_FA = [
    r"این سؤال‌ها برای سیستم آزمون و مشارکت آینده[^<]*", r"این پرسش‌ها برای سامانه‌ی آزمونک و مشارکت آینده‌ی[^<]*",
    r"این سؤال‌ها ممکن است بعدها بخشی از آزمون‌های دیتومان[^<]*",
    r"ببین چه چیزی در ذهنت مانده\. (?:پاسخ زیر هر پرسش آمده است|پس از انتخاب، پاسخ را باز کنید)\.",
]


def texts(s, n):
    for a, b in TEXT.get(n, []):
        if b not in s:          # a correction that keeps the old words (an added source) is made once
            s = s.replace(a, b)
    for a, b in OLD_QUIZ:
        s = re.sub(a, b, s)
    for rx in OLD_SUB:
        s = re.sub(r">\s*" + rx + r"\s*<", f">{SUB[0]}<", s)
    for rx in OLD_SUB_FA:
        s = re.sub(r">\s*" + rx + r"\s*<", f">{SUB[1]}<", s)
    # lessons 81-100: the note under the sources
    return re.sub(r"درس \d+: اعداد داستان فرضی هستند؛ منبع اصلی جداگانه مشخص شده است\.",
                  f"درس {fa_num(n)}: عددهای داستان فرضی‌اند؛ منبع اصلی جداگانه مشخص شده است.", s)


# ---------------------------------------------------------------- style and pictures
def style(s):
    s = re.sub(r"[ \t]*<style>\s*\.lz-fig \{.*?</style>\n?", "", s, count=1, flags=re.S)
    s = re.sub(r"<style>\.lz-by,\.lz-next\{.*?</style>\n?", "", s, count=1, flags=re.S)
    if "lesson.css" not in s:
        s = re.sub(r'(<link rel="stylesheet" href="theme\.css[^"]*"\s*/?>)', r'\1\n  <link rel="stylesheet" href="lesson.css?v=1" />', s, count=1)
    return s


def h1_fa(s):
    """The Persian heading (in lessons 1-5 it carries no lang of its own)."""
    for t in re.findall(r"<(?:h1|div data-h1)[^>]*>(.*?)</(?:h1|div)>", s, re.S):
        t = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", t)).strip()
        if re.search(r"[\u0600-\u06FF]", t):
            return t
    raise ValueError("no Persian heading")


def photo(n):
    """The real, licensed photo of lesson n: photos/learn100/p<100+n>.jpg, described in credits100.json. No words stand on it, so
    every language shows the same file. Lessons 51-100 get theirs in build.py; lessons 1-50 from here, as soon as credits100.json
    has the number (the older drawn covers stay in the repository, no page shows them)."""
    c = context()["credits"].get(str(100 + n))
    if n > 50 or not c:
        return None
    img = "".join(f'<img lang="{lang}" src="photos/learn100/p{100 + n}.jpg" width="1600" height="900" alt="{html.escape(c["alt"][j], quote=True)}" style="width:100%;height:auto">'
                  for j, lang in enumerate(("en", "fa")))
    who = (f'<!--i18n:keep--><a href="{html.escape(c["url"], quote=True)}"><bdi>{esc(c["author"])}</bdi></a> · '
           f'<a href="{html.escape(c["license_url"], quote=True)}"><bdi>{esc(c["license"])}</bdi></a><!--/i18n:keep-->')
    by = "".join(f'<p class="lz-by credit" lang="{lang}" dir="{d}">{FULL}{esc(c["caption"][j])} {END}<span>{cut}</span> · {who}</p>'
                 for j, (lang, d, cut) in enumerate((("en", "ltr", "Cropped to 16:9"), ("fa", "rtl", "برش افقی"))))
    return f'<div class="hero-image">{img}{by}</div>'


def pictures(s, n):
    m = re.search(r'<div class="hero-image">.*?</div>', s, re.S)
    if not m or n > 50:
        return s
    new = photo(n)
    if new:
        return s[:m.start()] + new + s[m.end():]
    alt_fa = html.escape(f"جلد درس {fa_num(n)} دیتومان: {h1_fa(s)}", quote=True)

    def one(t):
        t = t.group(0)
        lang = re.search(r'\blang="(\w+)"', t)
        if lang is None and "data-en-alt" not in t:
            old = re.search(r'\balt="([^"]*)"', t).group(1)
            t = t.replace(f'alt="{old}"', f'alt="{alt_fa}" data-en-alt="{old}"', 1)
        elif lang and lang.group(1) == "fa":
            t = re.sub(r'\balt="[^"]*"', lambda _: f'alt="{alt_fa}"', t, count=1)
        if "width=" not in t:
            from PIL import Image
            w, h = Image.open(ROOT / re.search(r'src="([^"]+)"', t).group(1)).size
            t = t.replace("<img ", f'<img width="{w}" height="{h}" ', 1)
            if "style=" not in t:
                t = re.sub(r"\s*/?>$", ' style="width:100%;height:auto">', t)
        return t
    return s[:m.start()] + re.sub(r"<img\b[^>]*>", one, m.group(0)) + s[m.end():]


# ---------------------------------------------------------------- quiz
Q3 = [
    (["To respond to a deeper problem of trust in institutions and permission", "To make payments slower and safer for banks", "To give one company control of digital money"], 0,
     "The lesson calls Bitcoin a response to a trust problem, not only a new coin.",
     ["پاسخ به مشکلی عمیق‌تر: وابستگی اعتماد به نهادها و اجازه گرفتن", "کندتر و امن‌تر کردن پرداخت برای بانک‌ها", "سپردن کنترل پول دیجیتال به یک شرکت"],
     "درس می‌گوید بیت‌کوین فقط یک سکه‌ی تازه نبود؛ پاسخی به مشکل اعتماد بود."),
    (["A shortage of computers", "Trust that depended too much on institutions, control and permission", "Websites that loaded slowly"], 1,
     "When that trust broke, a system with visible rules looked useful.",
     ["کمبود رایانه", "اعتمادی که بیش از حد به نهادها، کنترل و اجازه وابسته بود", "وب‌سایت‌هایی که دیر باز می‌شدند"],
     "وقتی این اعتماد شکست، سیستمی با قوانین آشکار به کار آمد."),
    (["Nobody may check the records", "A single bank keeps the only copy", "No single authority controls the network"], 2,
     "Control and verification are shared across the network.",
     ["هیچ‌کس حق بررسی سوابق را ندارد", "یک بانک تنها نسخه را نگه می‌دارد", "هیچ مرجع واحدی شبکه را کنترل نمی‌کند"],
     "کنترل و بررسی میان اعضای شبکه پخش شده است."),
    (["They let anyone check whether the system did what it promised", "They make every price go up", "They remove the need to keep records"], 0,
     "Visible rules and verification replace a promise with something we can check.",
     ["هر کسی می‌تواند ببیند سیستم به قولش عمل کرده یا نه", "قیمت همه‌چیز را بالا می‌برند", "نیاز به ثبت سوابق را از بین می‌برند"],
     "قانون آشکار و قابل بررسی، قول را به چیزی تبدیل می‌کند که می‌شود وارسی‌اش کرد."),
    (["Banks stopped keeping accounts", "The idea of a system with open rules and verifiable transactions took shape", "Money could no longer move online"], 1,
     "The lesson links the loss of trust to a new kind of design, not to the end of banks.",
     ["بانک‌ها دیگر حساب نگه نداشتند", "ایده‌ی سیستمی با قوانین باز و تراکنش‌های قابل بررسی شکل گرفت", "پول دیگر نمی‌توانست آنلاین جابه‌جا شود"],
     "درس از دست رفتن اعتماد را به یک طراحی تازه وصل می‌کند، نه به پایان بانک‌ها."),
    (["By sending cash in an email", "By asking one company to approve every payment", "Through a shared ledger whose transactions the network itself can verify"], 2,
     "A distributed ledger lets the network check a transfer without a central gatekeeper.",
     ["با فرستادن اسکناس در ایمیل", "با تأیید هر پرداخت از سوی یک شرکت", "از راه دفتری مشترک که خود شبکه تراکنش‌هایش را بررسی می‌کند"],
     "دفتر توزیع‌شده به شبکه اجازه می‌دهد انتقال را بدون دروازه‌بان مرکزی بررسی کند."),
]
Q4 = [
    (["The chief executive of a central bank", "The unknown creator or creators who introduced Bitcoin", "The owner of the Bitcoin network"], 1,
     ["رئیس یک بانک مرکزی", "سازنده یا سازندگان ناشناسی که بیت‌کوین را معرفی کردند", "مالک شبکه‌ی بیت‌کوین"]),
    (["It shows how Bitcoin grew beyond one person", "It decides the price every morning", "It is needed to open a wallet"], 0,
     ["نشان می‌دهد بیت‌کوین چطور از یک فرد فراتر رفت", "هر صبح قیمت را تعیین می‌کند", "برای ساختن کیف پول لازم است"]),
    (["A smartphone application", "A list of bank customers", "The Bitcoin whitepaper"], 2,
     ["یک برنامه‌ی تلفن همراه", "فهرست مشتریان یک بانک", "وایت‌پیپر بیت‌کوین"]),
    (["A bank took it over", "It was based on open rules, verification and network participation", "Satoshi kept running it in secret"], 1,
     ["یک بانک آن را در دست گرفت", "بر پایه‌ی قوانین باز، بررسی‌پذیری و مشارکت شبکه بنا شده بود", "ساتوشی پنهانی اداره‌اش می‌کرد"]),
    (["The idea became more important than the identity", "A secret founder guarantees success", "Every project needs one leader forever"], 0,
     ["ایده از هویت مهم‌تر شد", "بنیان‌گذار ناشناس ضامن موفقیت است", "هر پروژه برای همیشه به یک رهبر نیاز دارد"]),
]


def details(answer, lang):
    label = ("Show answer", "نمایش پاسخ")[lang == "fa"]
    return f"<details><summary>{label}</summary>{answer}</details>"


def options(opts, right, lang, note):
    j = lang == "fa"
    out = "".join(f"<p>{LET[lang][k]}. {esc(o)}</p>\n" for k, o in enumerate(opts))
    word = ("Correct answer: ", "پاسخ درست: ")[j]
    return out + details(f'<p class="answer">{word}{LET[lang][right]}. {esc(note)}</p>', lang)


def quiz3(s):
    """Six open questions become six questions with options; the other languages keep the questions alone."""
    for lang in ("en", "fa"):
        m = re.search(r'<div class="quiz-box">\s*<ul[^>]*>\s*<li>(?:%s).*?</ul>\s*</div>' % ("Why was Bitcoin" if lang == "en" else "بیت‌کوین چرا"), s, re.S)
        if not m:
            continue
        qs = [re.sub(r"\s+", " ", x).strip() for x in re.findall(r"<li>(.*?)</li>", m.group(0), re.S)]
        out = ['<div class="quiz-list">']
        for k, q in enumerate(qs):
            o = Q3[k]
            opts, note = (o[0], o[2]) if lang == "en" else (o[3], o[4])
            head = f"Question {k + 1}" if lang == "en" else f"پرسش {fa_num(k + 1)}"
            out.append(f'<div class="quiz-item">\n<h3>{head}</h3>\n<p>{q}</p>\n{FULL}{options(opts, o[1], lang, note)}{END}\n</div>')
        out.append("</div>")
        s = s[:m.start()] + "\n".join(out) + s[m.end():]
    return s


def quiz4(s):
    """Questions whose answer stood in the open: options to choose from, and the same answer behind the button."""
    for lang in ("en", "fa"):
        first = "Who is Satoshi Nakamoto?" if lang == "en" else "ساتوشی ناکاموتو کیست؟"
        i = s.find(f"<h4>{first}")
        if i < 0:
            continue
        a = s.rindex('<div class="quiz-grid">', 0, i)
        cards = list(re.finditer(r'<div class="quiz-card">\s*<span[^>]*>.*?</span>\s*<h4>(.*?)</h4>\s*<p>(.*?)</p>\s*</div>', s[a:], re.S))[:5]
        b = a + cards[-1].end()
        b = s.index("</div>", b) + len("</div>")
        out = ['<div class="quiz-list">']
        for k, c in enumerate(cards):
            q, ans = (re.sub(r"\s+", " ", x).strip() for x in c.groups())
            opts, right = (Q4[k][0] if lang == "en" else Q4[k][2]), Q4[k][1]
            j = lang == "fa"
            head = f"پرسش {fa_num(k + 1)}" if j else f"Question {k + 1}"
            body = FULL + "".join(f"<p>{LET[lang][x]}. {esc(o)}</p>\n" for x, o in enumerate(opts)) + END
            word = f"{FULL}{('Correct answer: ', 'پاسخ درست: ')[j]}{LET[lang][right]}. {END}"
            out.append(f'<div class="quiz-item">\n<h3>{head}</h3>\n<p>{q}</p>\n{body}\n' + details(f'<p class="answer">{word}{ans}</p>', lang) + "\n</div>")
        out.append("</div>")
        s = s[:a] + "\n".join(out) + s[b:]
    return s


def answers(s, n):
    """Lessons 1-50: the answer no longer stands in the open under the options."""
    if n in (3, 4) or n > 50:
        return s
    if n <= 5:
        for lang in ("en", "fa"):
            word = "Correct answer" if lang == "en" else "پاسخ"
            s = re.sub(r'(?<!</summary>)<p class="answer">\s*(?=%s)[^<]*</p>' % word, lambda m: details(m.group(0), lang), s)
        return s
    return re.sub(r'(?<!</summary>)(<p class="answer" lang="en"[^>]*>.*?</p>)\s*(<p class="answer" lang="fa"[^>]*>.*?</p>)',
                  r'<details><summary><span lang="en">Show answer</span><span lang="fa">نمایش پاسخ</span></summary>\1\2</details>', s, flags=re.S)


SEQ = sorted(set(itertools.permutations([0, 0, 1, 1, 2])) | set(itertools.permutations([0, 1, 1, 2, 2])) | set(itertools.permutations([0, 0, 1, 2, 2])))


def places(n):
    """Where the right answer stands in the five questions of lesson n: every letter at least once, none more than twice."""
    return SEQ[int(hashlib.md5(f"ditoman-{n}".encode()).hexdigest(), 16) % len(SEQ)]


OPT = re.compile(r'<p lang="en">([ABC])\. (.*?)</p>\s*<p lang="fa"([^>]*)>(الف|ب|ج)\. (.*?)</p>', re.S)


def mix(s, n):
    if not 24 <= n <= 50 or 'class="quiz-list" data-mixed' in s:
        return s
    a = s.index('<div class="quiz-list">')
    parts = s[a:].split('<div class="quiz-item">')
    want = places(n)
    for q in range(1, 6):
        p = parts[q]
        rows = list(OPT.finditer(p))
        assert len(rows) == 3, (n, q, len(rows))
        right = "ABC".index(re.search(r"Correct answer: ([ABC])", p).group(1))
        keep = [r for k, r in enumerate(rows) if k != right]
        keep.insert(want[q - 1], rows[right])
        new = "\n".join(f'<p lang="en">{"ABC"[k]}. {r.group(2)}</p>\n<p lang="fa"{r.group(3)}>{LET["fa"][k]}. {r.group(5)}</p>' for k, r in enumerate(keep))
        p = p[:rows[0].start()] + new + p[rows[-1].end():]
        p = re.sub(r"(Correct answer: )[ABC]", lambda m: m.group(1) + "ABC"[want[q - 1]], p, count=1)
        p = re.sub(r"(پاسخ درست: )(?:الف|ب|ج)", lambda m: m.group(1) + LET["fa"][want[q - 1]], p, count=1)
        parts[q] = p
    return s[:a] + '<div class="quiz-item">'.join(parts).replace('<div class="quiz-list">', '<div class="quiz-list" data-mixed="1">', 1)


# ---------------------------------------------------------------- previous and next
def steps(s, n, seq):
    i = seq.index(n)
    prev, nxt = (seq[i - 1] if i else None), (seq[i + 1] if i + 1 < len(seq) else None)
    if n <= 4:   # the two languages stand in two boxes
        for lang, back, p_, n_ in (("en", "Back to Learn", "Previous Lesson", "Next Lesson"), ("fa", "بازگشت به آموزش", "درس قبلی", "درس بعدی")):
            s = re.sub(r'[ \t]*<a class="button" href="lesson\d+\.html">\s*%s\s*</a>\n?' % p_, "", s)
            m = re.search(r'[ \t]*<a\b(?=[^>]*class="button[^"]*")[^>]*href="lesson\d+\.html"[^>]*>\s*%s\s*</a>' % n_, s)
            new = (f'<a class="button" href="{slug(prev)}.html">{p_}</a>\n' if prev else "") + f'<a class="button" href="{slug(nxt)}.html">{n_}</a>'
            s = s[:m.start()] + new + s[m.end():]
        if n == 4:
            s = re.sub(r'<a class="xl" href="lesson\d+\.en\.html">Lesson \d+</a>\s*(?:moves from history to practice|shows who keeps the network running today):',
                       f'<a class="xl" href="{slug(nxt)}.en.html">Lesson {nxt:02d}</a> shows who keeps the network running today:', s)
            s = re.sub(r'<a class="xl" href="lesson\d+\.html">درس [۰-۹]+</a>\s*(?:از تاریخ به سمت عمل می‌رود|نشان می‌دهد امروز چه کسانی شبکه را سر پا نگه می‌دارند):',
                       f'<a class="xl" href="{slug(nxt)}.html">درس {fa_num(nxt)}</a> نشان می‌دهد امروز چه کسانی شبکه را سر پا نگه می‌دارند:', s)
            s = re.sub(r"How to Check Any Token Before You Touch It(?=\s*</p>\s*<div class=\"cta-row\">)", "Who Runs a Blockchain?", s)
            s = re.sub(r"پیش از دست زدن به هر توکن، این‌ها را بررسی کنید(?=\s*</p>\s*<div class=\"cta-row\">)", "چه کسی بلاکچین را اداره می‌کند؟", s)
        return s
    rx = r'[ \t]*<a class="button" href="lesson\d+\.html"><span lang="en">(?:Previous|Next) Lesson</span><span lang="fa">درس (?:قبلی|بعدی)</span></a>\n?'
    if n == 5:
        rx = r'[ \t]*<a class="button" href="lesson\d+\.html">(?:Previous Lesson|Next Lesson|درس قبلی|درس بعدی)</a>\n?'
        for lang, p_, n_ in (("en", "Previous Lesson", "Next Lesson"), ("fa", "درس قبلی", "درس بعدی")):
            hits = list(re.finditer(r'[ \t]*<a class="button" href="lesson\d+\.html">(?:%s|%s)</a>\n?' % (p_, n_), s))
            new = f'<a class="button" href="{slug(prev)}.html">{p_}</a>\n<a class="button" href="{slug(nxt)}.html">{n_}</a>\n'
            s = s[:hits[0].start()] + new + "".join(s[hits[k].end():(hits[k + 1].start() if k + 1 < len(hits) else len(s))] for k in range(len(hits)))
        return s
    hits = list(re.finditer(rx, s))
    new = ""
    if prev:
        new += f'<a class="button" href="{slug(prev)}.html"><span lang="en">Previous Lesson</span><span lang="fa">درس قبلی</span></a>\n'
    if nxt:
        new += f'<a class="button" href="{slug(nxt)}.html"><span lang="en">Next Lesson</span><span lang="fa">درس بعدی</span></a>\n'
    return s[:hits[0].start()] + new + "".join(s[hits[k].end():(hits[k + 1].start() if k + 1 < len(hits) else len(s))] for k in range(len(hits)))


# ---------------------------------------------------------------- the third box under the title
def step(s, k):
    """k: the lesson's place in the reading order of learn.html, the number its card shows there."""
    s = re.sub(r'(<div class="meta-box">\s*)<span lang="en">(?:Learning Points|Step)</span>.*?</div>',
               lambda m: f'{m.group(1)}<span lang="en">Step</span><span lang="fa">قدم</span><strong lang="en">{k}</strong><strong lang="fa">{fa_num(k)}</strong></div>', s, count=1, flags=re.S)
    # lessons 1-5: the two languages stand in two boxes
    s = re.sub(r'(<div class="meta-box">\s*<span[^>]*>)(?:Learning Points|Step)(</span>\s*<strong>)[^<]*(</strong>)', lambda m: f"{m.group(1)}Step{m.group(2)}{k}{m.group(3)}", s, count=1)
    return re.sub(r'(<div class="meta-box">\s*<span[^>]*>)(?:امتیاز یادگیری|قدم)(</span>\s*<strong>)[^<]*(</strong>)', lambda m: f"{m.group(1)}قدم{m.group(2)}{fa_num(k)}{m.group(3)}", s, count=1)


# ---------------------------------------------------------------- links into the rest of the site
KIND = {"report": ("Report", "گزارش"), "book": ("Book", "خلاصه‌ی کتاب"), "company": ("Company", "شرکت"), "tool": ("Free tool", "ابزار رایگان"),
        "iran": ("Iran Navigator", "ایران نویگیتر"), "page": ("On Ditoman", "در دیتومان"), "lab": ("Exercise", "تمرین عملی")}
PLACES = {"navigator", "markets-atlas", "iran", "iran-energy", "iran-industry", "iran-technology", "iran-transport", "iran-tourism", "iran-population-map",
          "iran-services", "iran-peoples-languages-atlas"}
NAMES = {   # short, plain names where the page title is made for search engines
    "iran": ("Iran's economy, industry and resources in data", "اقتصاد، صنعت و منابع ایران با داده"),
    "navigator": ("Iran Navigator: a map for starting a business", None),
    "calendar": ("The week's market calendar", "تقویم بازار هفته"),
    "fact-check": ("Fact checks, claim by claim", "راستی‌آزمایی خبرها و ادعاها"),
}


def index():
    return {x["u"][:-5]: x for x in json.loads((ROOT / "search-index.json").read_text(encoding="utf-8"))}


def kind(t, x):
    if t.startswith("book-"):
        return "book"
    if t.endswith("-calculator") or t in ("currency-converter",):
        return "tool"
    if x["k"] == "company":
        return "company"
    if t in PLACES or x["k"] == "iran":
        return "iran"
    return "report" if x["k"] in ("story", "report") else "page"


def names(t, x, k):
    en, fa = x["t"], x["f"]
    if k == "book":
        en = re.sub(r"^Book [Ss]ummary:?\s*", "", en)
        fa = re.sub(r"^خلاصه(?:‌ی)? کتاب\s*", "", fa)
    if k == "company":
        en = re.sub(r"(?::\s|\s\().*$", "", en)
        fa = re.sub(r"(?:\s?چیست؟|:\s|\s\().*$", "", fa)
    own = NAMES.get(t, (None, None))
    return own[0] or en, own[1] or fa


def block(n, idx, links, labs):
    rows = []
    for no, case_en, case_fa in labs.get(str(n), []):
        rows.append(("lab", no, case_en, case_fa))
    for t in links[str(n)]:
        x = idx.get(t)
        if not x or not (ROOT / f"{t}.html").exists() or not (ROOT / f"{t}.en.html").exists():
            continue
        k = kind(t, x)
        rows.append((k, f"{t}.html", *names(t, x, k)))
    lis = []
    for k, u, en, fa in rows:
        tag = f'<span class="lz-k"><span lang="en">{KIND[k][0]}</span><span lang="fa">{KIND[k][1]}</span></span>'
        if k == "lab":   # the two editions of the exercise page have their own anchors
            a = f'<a lang="en" href="{LAB}.en.html#en-s{u}">{esc(en)}</a><a lang="fa" href="{LAB}.html#s{u}">{esc(fa)}</a>'
        else:
            a = f'<a href="{u}"><span lang="en">{esc(en)}</span><span lang="fa">{esc(fa)}</span></a>'
        lis.append(f"<li>{tag}{a}</li>")
    lis = "\n".join(lis)
    return f"""{FULL}<!-- lesson-links:start -->
<section class="section">
<div class="container">
<div class="card lz-links">
<h2 data-sh lang="en">Where to go from here</h2>
<h2 data-sh lang="fa" dir="rtl" style="text-align:right">از این درس به کجا برویم؟</h2>
<ul>
{lis}
</ul>
</div>
</div>
</section>
<script defer src="lesson.js?v=1"></script>
<!-- lesson-links:end -->{END}
"""


def onward(s, n, idx, links, labs):
    s = re.sub(re.escape(FULL) + r"<!-- lesson-links:start -->.*?<!-- lesson-links:end -->" + re.escape(END) + r"\n?", "", s, flags=re.S)
    i = s.rindex('<div class="quiz-list"')
    j = s.index("</section>", i) + len("</section>\n")
    return s[:j] + block(n, idx, links, labs) + s[j:]


_ctx = {}


def context():
    if not _ctx:
        lab = HERE / "lab_cases.json"
        _ctx.update(seq=order(), idx=index(), credits=json.loads((HERE / "credits100.json").read_text(encoding="utf-8")), links=json.loads((HERE / "links.json").read_text(encoding="utf-8")),
                    labs=json.loads(lab.read_text(encoding="utf-8"))["lessons"] if lab.exists() and (ROOT / f"{LAB}.html").exists() else {})
    return _ctx


def finish(s, n):
    c = context()
    s = pictures(style(texts(s, n)), n)
    if n == 3:
        s = quiz3(s)
    if n == 4:
        s = quiz4(s)
    s = mix(answers(s, n), n)
    s = step(steps(s, n, c["seq"]), c["seq"].index(n) + 1)
    return onward(s, n, c["idx"], c["links"], c["labs"])


def write_keys():
    """learn-keys.json: what the search box of learn.html also looks through (key ideas and search titles of every lesson)."""
    keys = json.loads((HERE / "keys.json").read_text(encoding="utf-8"))
    meta = json.loads((ROOT / "scripts/meta.json").read_text(encoding="utf-8"))
    out = {"fa": {}, "en": {}}
    for n in range(1, 101):
        for lang in out:
            title = meta.get(f"{slug(n)}.html", {}).get(lang, {}).get("title", "").rsplit(" | ", 1)[0]
            out[lang][str(n)] = " · ".join(([title] if title else []) + keys[str(n)][lang])
    (ROOT / "learn-keys.json").write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    check = "--check" in sys.argv
    changed = 0
    for n in ([int(a) for a in args] or range(1, 101)):
        p = ROOT / f"{slug(n)}.html"
        s = fa_only.restore(p.read_text(encoding="utf-8"))
        out = finish(s, n)
        assert finish(out, n) == out, f"{p.name}: a second run would change it again"
        if out != s:
            changed += 1
            if not check:
                p.write_text(fa_only.apply(out, p.name), encoding="utf-8")
    if not check and not args:
        write_keys()
    print(("would change" if check else "changed"), changed, "lesson pages")


if __name__ == "__main__":
    main()
