#!/usr/bin/env python3
"""Release helper for CL-2026-12-25-01 (reference pack). Not part of the site; coordination/ is excluded from publishing.

Run once, from the repository root, after the manager's approval and on a fresh merge with main:
    python3 coordination/release/reference_pack.py
Then the usual chain (scripts/preflight/build.sh or the steps in data/series/README.md) and the official QA run.

Why not scripts/build_companies.py: it rewrites all 178 company pages and drops the "questions" section that was put
straight into the pages of 128 companies (786aa70a, 13 Dec 2026) and exists in no data file. This helper builds only the
pages of this pack and keeps that section: from the record's "faq" when it has one, otherwise from the page as it is now.
"""
import html
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import build_companies as B  # noqa: E402
import fa_only  # noqa: E402  (Persian pages keep their English packed away; it is unpacked before the change)

ARTICLES = ["iran-top-500-companies", "iran-bank-card-sheba-codes"]
PAGES = """
alvand-tile aparat arvan-cloud arvand-omid aryasasol asan-pardakht bahman-group bank-day bank-eghtesad-novin
bank-gardeshgari bank-iran-venezuela bank-iran-zamin bank-karafarin bank-keshavarzi bank-khavarmianeh
bank-maskan bank-mehr-iran bank-mellat bank-melli bank-parsian bank-pasargad bank-refah bank-resalat
bank-saderat bank-saman bank-sanat-madan bank-sarmayeh bank-sepah bank-shahr bank-sina bank-tejarat
bank-tosee-saderat bank-tosee-taavon behpardakht-mellat cafebazaar central-bank-of-iran chadormalu
chuka-iran-wood-and-paper digikala divar dotin eitaa fanap golgohar hamkaran-system hepco iran-khodro
iran-transfo irisl kaveh-south-kish-steel kayson machine-sazi-arak mapna melal-credit mobarakeh-steel mobinnet
nicico pardakht-novin-arian pasargad-payment paxan post-bank-iran rail-seir-kowsar sabaidea saipa
saman-kish-payment snapp tookarail
""".split()
# One-line descriptions that changed, as they stand on the pages that repeat them.
OLD = {
    "divar": {
        "fa": "نیازمندی‌ها و تجارت الکترونیک؛ از ۲۰۱۲",
        "en": "Classified ads and e-commerce; since 2012"
    },
    "snapp": {
        "fa": "درخواست خودرو؛ قیمت از پیش مشخص؛ آغاز فوریه‌ی ۲۰۱۴",
        "en": "Ride hailing with fixed prices; launched February 2014"
    },
    "digikala": {
        "fa": "بزرگ‌ترین فروشگاه اینترنتی ایران؛ از ۲۰۰۶",
        "en": "Iranian e-commerce; since 2006"
    },
    "cafebazaar": {
        "fa": "فروشگاه برنامه‌ی اندروید برای فارسی‌زبانان؛ بیش از ۵۰۰ هزار برنامه",
        "en": "Android app store for Persian speakers; 500,000+ apps"
    },
    "eitaa": {
        "fa": "پیام‌رسان ابری ایرانی؛ بیش از ۷۰ میلیون کاربر",
        "en": "Iranian cloud messenger; 70 million+ users"
    },
    "sabaidea": {
        "fa": "شرکت پشت آپارات و فیلیمو",
        "en": "The company behind Aparat and Filimo"
    },
    "aparat": {
        "fa": "پربازدیدترین سکوی ویدیوی ایران؛ ۶۰ میلیون کاربر ماهانه",
        "en": "Iran's most-visited video platform; 60 million monthly users"
    },
    "mobinnet": {
        "fa": "اینترنت پهن‌باند بی‌سیم LTE",
        "en": "Wireless broadband internet on LTE"
    },
    "hamkaran-system": {
        "fa": "نرم‌افزار سازمانی؛ بیش از ۵۳ هزار مشتری از ۱۹۸۷",
        "en": "Enterprise software; 53,000+ clients since 1987"
    },
    "iran-khodro": {
        "fa": "بزرگ‌ترین خودروساز ایران؛ از پیکان تا تارا",
        "en": "Iran's largest carmaker, from Paykan to Tara"
    }
}
REPEAT = ["companies", "classic", "iran-technology"]


def two(fa, en):
    return f'<span class="i-fa" lang="fa">{fa}</span><span class="i-en" lang="en">{en}</span>'


def from_page(slug):
    """The questions now on the page: Persian from X.html, English from X.en.html."""
    out = []
    for name, cls in ((f"{slug}.html", "i-fa"), (f"{slug}.en.html", "i-en")):
        m = re.search(r'<section class="k-sec k-faq">.*?</section>', (ROOT / name).read_text(encoding="utf-8"), re.S)
        if not m:
            return []
        span = rf'<span class="{cls}"[^>]*>(.*?)</span>'
        out.append([(re.search(r"<dt[^>]*>.*?" + span, d, re.S).group(1), re.search(r"<dd[^>]*>.*?" + span, d, re.S).group(1))
                    for d in re.findall(r'<div style="margin:0 0 20px">(.*?)</div>', m.group(0), re.S)])
    assert len(out[0]) == len(out[1]), slug
    return [(q, qe, a, ae) for (q, a), (qe, ae) in zip(*out)]


def questions(c):
    if c.get("faq"):
        return [tuple(html.escape(x) for x in (f["q"]["fa"], f["q"]["en"], f["a"]["fa"], f["a"]["en"])) for f in c["faq"]]
    return from_page(c["slug"])


def section(rows):
    body = "".join(f'<div style="margin:0 0 20px"><dt style="font-weight:800;margin:0 0 6px">{two(q, qe)}</dt>'
                   f'<dd style="margin:0;line-height:1.9">{two(a, ae)}</dd></div>' for q, qe, a, ae in rows)
    return ('<section class="k-sec k-faq"><h2>' + two("پرسش‌های متداول", "Questions") +
            f'</h2><dl class="k-faq-list" style="display:block;margin:0">{body}</dl></section>\n    ')


def register():
    """The two articles get their picture in data/editorial.json; both stay out of the lead, so the day's news keeps it."""
    p = ROOT / "data" / "editorial.json"
    d = json.loads(p.read_text(encoding="utf-8"))
    for s in ARTICLES:
        d.setdefault(s, {"kind": "photo", "file": f"editorial/{s}/16x9",
                         "sizes": {"400": [400, 225], "800": [800, 450], "1600": [1600, 900]},
                         "og": f"editorial/{s}/og.jpg", "focus": "50% 50%", "pdf_focus": "50% 50%"})
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    p = ROOT / "data" / "front.json"
    d = json.loads(p.read_text(encoding="utf-8"))
    d["not_lead"] += [f"{s}.html" for s in ARTICLES if f"{s}.html" not in d["not_lead"]]
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def main():
    register()
    kept = fresh = 0
    for slug in PAGES:
        c = json.loads((ROOT / "data" / "companies" / f"{slug}.json").read_text(encoding="utf-8"))
        rows, page = questions(c), B.company_page(c)
        if rows:
            at = re.search(r'<section class="k-sec">\s*<h2>' + re.escape(B.t(B.UI["sources"])), page)
            assert at, f"no sources section: {slug}"
            page = page[:at.start()] + section(rows) + page[at.start():]
            fresh, kept = fresh + bool(c.get("faq")), kept + (not c.get("faq"))
        (ROOT / f"{slug}.html").write_text(page, encoding="utf-8")
    n = 0
    for name in REPEAT:
        for ext, langs in ((".html", ("fa", "en")), (".en.html", ("en",))):
            p = ROOT / (name + ext)
            src = p.read_text(encoding="utf-8")
            t = back = fa_only.restore(src)
            for slug, old in OLD.items():
                new = json.loads((ROOT / "data" / "companies" / f"{slug}.json").read_text(encoding="utf-8"))["tagline"]
                for lang in langs:
                    for esc in (html.escape, lambda s: html.escape(s, quote=False), str):
                        n += t.count(esc(old[lang]))
                        t = t.replace(esc(old[lang]), esc(new[lang]))
            if t != back:
                p.write_text(t, encoding="utf-8")
    for slug in ARTICLES:
        subprocess.run([sys.executable, "scripts/series/build_article.py", f"data/series/standalone/{slug}"], cwd=ROOT, check=True)
    print(f"{len(PAGES)} company pages (questions kept on {kept}, new on {fresh}); {n} one-line descriptions; {len(ARTICLES)} articles")


if __name__ == "__main__":
    main()
