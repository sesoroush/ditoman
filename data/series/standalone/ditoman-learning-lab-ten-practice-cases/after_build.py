# -*- coding: utf-8 -*-
"""Run after build_article.py, for this page only: every worked answer closes behind a button, tables fit a phone, and sums keep their order in Persian text.

    python3 data/series/standalone/ditoman-learning-lab-ten-practice-cases/after_build.py          # the page
    python3 data/series/standalone/ditoman-learning-lab-ten-practice-cases/after_build.py --pdf    # the PDF, answers at the end
The PDF is made from a copy of the page that is put back afterwards: the answers move to the last section, so that the
problems can be printed and solved first, and the links inside go to ditoman.com.
"""
import pathlib
import re
import subprocess
import sys

SLUG = "ditoman-learning-lab-ten-practice-cases"
ROOT = pathlib.Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "scripts"))
import fa_only  # noqa: E402

PAGE = ROOT / f"{SLUG}.html"
CSS = ("<style>/* lab */.lab-a{margin:16px 0 20px;padding:0 16px;border:1px solid #e2d5c5;border-radius:4px;background:#fffdf9}"
       ".lab-a summary{cursor:pointer;font-weight:800;min-height:48px;line-height:1.6;padding:12px 0;box-sizing:border-box}"
       ".lab-a summary:focus-visible{outline:3px solid #f4b41a;outline-offset:2px}"
       ".lab-a p:last-child{margin-bottom:14px}"
       "@media(max-width:650px){main .tw th,main .tw td{padding-inline:6px!important}}</style>")


NUM = "[۰-۹]+(?:[٬٫][۰-۹]+)*"
SUM = re.compile(rf"(?:{NUM}|\({NUM}(?: [+−×÷] {NUM})+\))(?: [+−×÷=] {NUM})+")


def formulas(part):
    """Subtraction and division in a Persian sentence keep the order of the sum: first number on the left."""
    def one(m):
        return f'<bdi dir="ltr">{m.group(0)}</bdi>' if re.search("[−÷]", m.group(0)) else m.group(0)
    return "".join(x if x.startswith("<") else SUM.sub(one, x) for x in re.split(r"(<[^>]+>)", part))


def page():
    s = fa_only.restore(PAGE.read_text(encoding="utf-8"))
    cut = s.index('id="en-content"')
    for a, b, word in ((0, cut, "دیدن پاسخ تشریحی"), (cut, None, "See the worked answer")):
        part = s[a:b] if b else s[a:]
        new = part.replace("<p>@@ANSWER</p>", f'<details class="lab-a"><summary>{word}</summary>').replace("<p>@@END</p>", "</details>")
        s = (s[:a] + new + (s[b:] if b else ""))
        cut = s.index('id="en-content"')
    a = s.index('id="fa-content"')
    s = s[:a] + formulas(s[a:cut]) + s[cut:]
    s = s.replace('<div class="tw"><table>', '<div class="tw"><table style="min-width:0!important">')
    if "/* lab */" not in s:
        s = s.replace("</head>", CSS + "\n</head>", 1)
    assert "@@" not in s[s.index("<main"):], "a marker was left in the page"
    assert s.count('<details class="lab-a">') == 20, s.count('<details class="lab-a">')
    PAGE.write_text(s, encoding="utf-8")


def pdf():
    keep = PAGE.read_text(encoding="utf-8")
    try:
        a = keep.index('id="fa-content"')
        b = keep.index("<h2 data-sh>واژه‌نامه کوتاه</h2>", a)
        body, answers = keep[a:b], []
        for m in re.finditer(r'<h2 data-sh id="s(\d+)">(.*?)</h2>.*?<details class="lab-a"><summary>.*?</summary>(.*?)</details>', body, re.S):
            answers.append(f"<h3>{m.group(2)}</h3>{m.group(3)}")
        assert len(answers) == 10, len(answers)
        body = re.sub(r'<details class="lab-a">.*?</details>\n?', "", body, flags=re.S)
        s = keep[:a] + body + "<h2 data-sh>پاسخ‌های تشریحی</h2>" + "\n".join(answers) + "\n" + keep[b:]
        s = re.sub(r'href="((?!https?:|#|mailto:)[a-z0-9-]+(?:\.en)?\.html(?:#[a-z0-9-]+)?)"', r'href="https://ditoman.com/\1"', s)
        PAGE.write_text(s, encoding="utf-8")
        subprocess.run([sys.executable, "scripts/make_pdf.py", SLUG], cwd=ROOT, check=True)
    finally:
        PAGE.write_text(keep, encoding="utf-8")


if __name__ == "__main__":
    pdf() if "--pdf" in sys.argv else page()
