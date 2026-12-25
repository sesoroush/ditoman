#!/usr/bin/env python3
"""Release helper for CL-2026-12-25-01 (reference pack). Not part of the site; coordination/ is excluded from publishing.

Run once, from the repository root, after the manager's approval and on a fresh merge with main:
    python3 coordination/release/reference_pack.py
Then python3 scripts/build_search.py once (the tags are chosen from the search index), the usual chain
(scripts/preflight/build.sh), scripts/section_index.py, the two PDFs, and
    python3 coordination/release/reference_pack.py --finish
which puts every file that is not part of the pack back as it is on the branch. Commit, then scripts/build_seo.py and
--finish once more (the two new pages get their publication time from that commit). Then the official QA run: its
browser part, scripts/preflight/browser.py, is the one that sees a page whose text is hidden.
If main moves on after that and none of scripts/, theme.css or the pack's own files changed: merge main, take main's
search-index.json where it conflicts, run scripts/build_search.py and --finish; the pages need no new build.
If the push falls on another day, change DAY.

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
import lang_unify  # noqa: E402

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
# Both photos were already on the site (company pages); "retrieved" is the day the site first took them.
PHOTOS = {
    "iran-top-500-companies": {
        "kind": "archive", "retrieved": "2026-12-10", "title": "Iran Khodro factory.jpg",
        "source": "https://commons.wikimedia.org/wiki/File:Iran_Khodro_factory.jpg",
        "author": "Hamed Malekpour / Tasnim News Agency", "licence": "CC BY 4.0",
        "licence_url": "https://creativecommons.org/licenses/by/4.0/",
        "caption": {"fa": "خط تولید ایران‌خودرو، هفتمین شرکت فهرست. عکس آرشیوی.",
                    "en": "The production line at Iran Khodro, seventh on the list. Archive photo."}},
    "iran-bank-card-sheba-codes": {
        "kind": "archive", "retrieved": "2026-12-11", "title": "Bank Melli, Tabriz.jpg",
        "source": "https://commons.wikimedia.org/wiki/File:Bank_Melli,_Tabriz.jpg",
        "author": "F4fluids", "licence": "CC BY-SA 3.0",
        "licence_url": "https://creativecommons.org/licenses/by-sa/3.0/",
        "caption": {"fa": "شعبه‌ی بانک ملی ایران در تبریز. عکس آرشیوی.",
                    "en": "A Bank Melli Iran branch in Tabriz. Archive photo."}},
}
# The day of the push, as it stands on the two story cards.
DAY = {"fa": "۴ دی ۱۴۰۵", "en": "25 Dec 2026"}
# The tag that leads to a section of the site stands last: lang.js hides it on Persian pages when a word tag follows it.
TAGS = {"iran-top-500-companies": ["iran-economy", "stock-market", "companies"],
        "iran-bank-card-sheba-codes": ["iran-economy", "technology", "personal-finance"]}
# Phrases that scripts/build_links.py turns into a link to the page (it uses only those the page itself contains).
TERMS = {"iran-top-500-companies": {"fa": ["۵۰۰ شرکت برتر ایران", "۵۰۰ شرکت برتر"], "en": ["top 500 companies"]},
         "iran-bank-card-sheba-codes": {"fa": ["شش رقم اول کارت", "کد شبا"], "en": ["card prefix", "SHEBA code"]}}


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
    """The two articles get their picture in data/editorial.json and its credit in data/photos.json; both stay out of
    the lead, so the day's news keeps it."""
    p = ROOT / "data" / "photos.json"
    d = json.loads(p.read_text(encoding="utf-8"))
    for s, ph in PHOTOS.items():
        d.setdefault(s, {"file": f"editorial/{s}/16x9", "sizes": {"400": [400, 225], "800": [800, 450], "1600": [1600, 900]},
                         **ph, "focus": "50% 50%"})
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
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


def card(m, en_page):
    """The story card of an article, in the form the cards of classic.html have (data/series/README.md, step 7)."""
    e, s = html.escape, m["slug"]
    art = "".join(
        f'<img loading="lazy" lang="{lang}" src="editorial/{s}/16x9-800.webp" srcset="'
        + ", ".join(f"editorial/{s}/16x9-{w}.webp {w}w" for w in (400, 800, 1600))
        + f'" sizes="(max-width: 600px) 84px, 112px" width="800" height="450" alt="{e(m["alt_" + lang])}">' for lang in ("fa", "en"))
    fa = lambda x: "" if en_page else x
    return f"""          <a class="co-card" data-kicker="اقتصاد و بازار | ECONOMY &amp; MARKETS" href="{s}{".en" if en_page else ""}.html">
            <div class="co-art">{art}</div>
            <div class="co-body">
              <span class="co-cat cat-markets"><span lang="fa">اقتصاد و بازار</span><span lang="en">Economy &amp; markets</span></span>
              <h3>{e(m["title_en"], quote=False)}{fa(' <span lang="fa">' + e(m["title_fa"], quote=False) + "</span>")}</h3>
              <span class="co-time">{fa(f'<span lang="fa">{DAY["fa"]}</span>')}<span lang="en">{DAY["en"]}</span></span>
              <p>{e(m["desc_en"], quote=False)}</p>
{fa('              <p class="co-fa" lang="fa">' + e(m["desc_fa"], quote=False) + "</p>" + chr(10))}            </div>
          </a>
"""


def listing():
    """What every report gets on the day it is published: its card at the top of the story grid (the desks, the photo
    credits, the feeds and the tags read the cards), its tags and the phrases that link to it. Safe to run twice."""
    metas = [json.loads((ROOT / "data" / "series" / "standalone" / s / "meta.json").read_text(encoding="utf-8")) for s in ARTICLES]
    for name, en_page in (("classic.html", False), ("classic.en.html", True)):
        p = ROOT / name
        t = p.read_text(encoding="utf-8")
        grid = '<div class="co-grid story-grid">\n'
        assert t.count(grid) == 1, name
        new = "".join(card(m, en_page) for m in metas if f'href="{m["slug"]}{".en" if en_page else ""}.html"' not in t)
        p.write_text(t.replace(grid, grid + new), encoding="utf-8")
    p = ROOT / "data" / "tags.json"   # the automatic choice was wrong for both (oil and gas; world trade), so it is set by hand
    d = json.loads(p.read_text(encoding="utf-8"))
    d["override"].update({f"{s}.html": v for s, v in TAGS.items()})
    p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    p = ROOT / "data" / "tags-assigned.json"
    d = json.loads(p.read_text(encoding="utf-8"))
    d.update({f"{s}.html": v for s, v in TAGS.items()})
    p.write_text(json.dumps(dict(sorted(d.items())), ensure_ascii=False, indent=0) + "\n", encoding="utf-8")
    p = ROOT / "data" / "links.json"
    t, head = p.read_text(encoding="utf-8"), ' "topics": {\n'
    assert t.count(head) == 1
    known = json.loads(t)["topics"]
    new = {s: v for s, v in TERMS.items() if s not in known}
    if new:
        rows = "\n".join("  " + x for x in json.dumps(new, ensure_ascii=False, indent=1)[2:-2].splitlines())
        t = t.replace(head, head + "\n".join(x[1:] for x in rows.splitlines()) + ",\n")
        assert set(json.loads(t)["topics"]) == set(known) | set(new)
        p.write_text(t, encoding="utf-8")


def repeat():
    """The one-line descriptions that changed, on the pages that repeat them. Safe to run twice."""
    n = 0
    for name in REPEAT:
        for ext, langs in ((".html", ("fa", "en")), (".en.html", ("en",))):
            p = ROOT / (name + ext)
            src = p.read_text(encoding="utf-8")
            t = back = fa_only.restore(src)
            for slug, old in OLD.items():
                new = json.loads((ROOT / "data" / "companies" / f"{slug}.json").read_text(encoding="utf-8"))["tagline"]
                for lang in langs:
                    pairs = {}   # each spelling once; a new line that begins with the old one must not grow on every pass
                    for esc in (html.escape, lambda s: html.escape(s, quote=False), str):
                        pairs.setdefault(esc(old[lang]), esc(new[lang]))
                    for a, b in pairs.items():
                        either = re.compile("|".join(sorted((re.escape(a), re.escape(b)), key=len, reverse=True)))
                        n += sum(m.group(0) == a for m in either.finditer(t))
                        t = either.sub(lambda m: b, t)
            if t != back:
                p.write_text(t, encoding="utf-8")
    return n


def finish():
    """After the chain: only the pack's own files stay changed; the site's own upkeep run does the rest after the push."""
    def git(*a):
        return subprocess.run(["git", *a], cwd=ROOT, capture_output=True, text=True, check=True).stdout
    keep = {f"{s}{e}" for s in PAGES + ARTICLES + REPEAT for e in (".html", ".en.html")} | {f"pdf/{s}.pdf" for s in ARTICLES}
    keep |= {"search-index.json", "sitemap.xml", *(f"data/{x}.json" for x in ("editorial", "front", "photos", "links", "tags"))}
    rows = [(x[:2].strip(), x[3:]) for x in git("status", "--porcelain", "-uall").splitlines()]
    rows = [(st, p) for st, p in rows if p not in keep and not p.startswith(("coordination/", "data/companies/", "data/series/"))]
    back = [p for st, p in rows if st in ("M", "D")]
    for i in range(0, len(back), 200):
        git("checkout", "--", *back[i:i + 200])
    for st, p in rows:
        if st == "??":
            (ROOT / p).unlink()
    p = ROOT / "search-index.json"             # entries of other pages stay as the site's own run last wrote them
    old = {x["u"]: x for x in json.loads(git("show", "HEAD:search-index.json"))}
    mine = {f"{s}.html" for s in PAGES + ARTICLES + REPEAT}
    rows = [x if x["u"] in mine or x["u"] not in old else old[x["u"]] for x in json.loads(p.read_text(encoding="utf-8"))]
    p.write_text(json.dumps(rows, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    p = ROOT / "data" / "tags-assigned.json"   # the list of the branch plus the two pages
    d = json.loads(p.read_text(encoding="utf-8"))
    d.update({f"{s}.html": v for s, v in TAGS.items()})
    p.write_text(json.dumps(dict(sorted(d.items())), ensure_ascii=False, indent=0) + "\n", encoding="utf-8")
    p = ROOT / "pdf" / "index.json"            # the download button: the list of the branch plus the two files
    names = set(json.loads(p.read_text(encoding="utf-8"))) | {s for s in ARTICLES if (ROOT / "pdf" / f"{s}.pdf").exists()}
    p.write_text(json.dumps(sorted(names), ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{len(back)} other files put back; {len(git('status', '--porcelain', '-uall').splitlines())} files in the pack")


def main():
    if "--finish" in sys.argv:
        return finish()
    register()
    listing()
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
        lang_unify.fix(ROOT / f"{slug}.html")   # the generator leaves out lang.js; without it the English page hides its text
    n = repeat()
    for slug in ARTICLES:
        subprocess.run([sys.executable, "scripts/series/build_article.py", f"data/series/standalone/{slug}"], cwd=ROOT, check=True)
    print(f"{len(PAGES)} company pages (questions kept on {kept}, new on {fresh}); {n} one-line descriptions; {len(ARTICLES)} articles")


if __name__ == "__main__":
    main()
