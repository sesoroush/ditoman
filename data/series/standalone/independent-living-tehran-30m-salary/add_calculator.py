#!/usr/bin/env python3
"""Put the calculator button and block into this article (idempotent).
Run again after scripts/series/build_article.py rebuilds the page. Files: /tehran-calculator.js and .css."""
import pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "scripts"))
import fa_only  # noqa: E402

NAME = "independent-living-tehran-30m-salary.html"
T = {"fa": ("با حقوق خودت حساب کن", "با حقوق خودت می‌توانی در تهران مستقل شوی؟",
            "حقوق، پس‌انداز و خرج خودت را وارد کن تا ببینی چقدر برای اجاره می‌ماند و کدام یک از ۹۹ آگهی بررسی‌شده با جیبت جور است. این بخش در ۹ دی ۱۴۰۵ به گزارش اضافه شد.",
            "برای استفاده از محاسبه‌گر باید جاوااسکریپت مرورگر روشن باشد.", "<h2 data-sh>نقطه امید"),
     "en": ("Run the numbers with your pay", "Can you live on your own in Tehran on your salary?",
            "Enter your pay, savings and spending to see what is left for rent and which of the 99 listings we reviewed fit your budget. This tool was added on 30 December 2026.",
            "The calculator needs JavaScript.", "<h2 data-sh>The hopeful part")}


def add(s, lang):
    cta, title, lead, nojs, before = T[lang]
    a = s.index(f'id="{lang}-content"')
    b = s.index('id="en-content"') if lang == "fa" else s.index("</section>", a)
    part = s[a:b]
    part = re.sub(r"<!-- calc:(\w+) -->.*?<!-- /calc:\1 -->\n?", "", part, flags=re.S)
    button = (f'<!-- calc:cta -->\n<div class="dtc-cta"><a class="dtc-go" href="#calculator">{cta} <span aria-hidden="true">↓</span></a></div>\n<!-- /calc:cta -->\n')
    i = part.index("</p>", part.index("</blockquote>")) + len("</p>\n")
    part = part[:i] + button + part[i:]
    block = (f'<!-- calc:tool -->\n<link rel="stylesheet" href="tehran-calculator.css?v=1">\n'
             f'<div class="dtc" id="calculator" data-lang="{lang}"><h2 data-sh>{title}</h2><p>{lead}</p><noscript><p>{nojs}</p></noscript></div>\n'
             f'<script src="tehran-calculator.js?v=1" defer></script>\n<!-- /calc:tool -->\n')
    j = part.index(before)
    part = part[:j] + block + part[j:]
    return s[:a] + part + s[b:]


# only the two new blocks are inserted: header, footer, links and every other byte of the served pages stay
p = ROOT / NAME
served = p.read_text(encoding="utf-8")
full = fa_only.restore(served)
full = add(add(full, "fa"), "en")
p.write_text(fa_only.apply(full, NAME), encoding="utf-8")
q = ROOT / NAME.replace(".html", ".en.html")
q.write_text(add(q.read_text(encoding="utf-8"), "en"), encoding="utf-8")
print("calculator added")
