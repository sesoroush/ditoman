#!/usr/bin/env python3
"""Desks and editors: who stands behind each report (11 Dec 2026, manager).

    python3 scripts/build_authors.py

data/authors.json lists the editors (by their code: SMA, Sh.Kh, SA, AZ, MA), which desk each one edits and,
when needed, single pages that belong to someone else. From it this script:
  - writes one byline under the headline of every report, lesson and book summary (between the byline markers):
    "Economy & Markets desk · Edited by SMA", linked to the editor's page;
  - writes the editor pages author-<id>.html (who they are, the desks they edit, the reports they edited) and the
    team page authors.html, each with ProfilePage / Person structured data;
  - puts the list of editors on about.html and editorial.html (between the team markers).
build_seo.py reads the same file (author_of) and names the editor as the Person author of each article.
Run before build_en_pages.py: the English twins are made from these pages. Running it twice changes nothing.
"""
import datetime
import html
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from report.jalali import g2j  # noqa: E402
import fa_only  # noqa: E402  (the English half of a Persian page, kept packed in it)
BASE = "https://ditoman.com/"
DATA = json.loads((ROOT / "data" / "authors.json").read_text(encoding="utf-8"))
PEOPLE, DESKS_OF, PAGES, DEFAULT = DATA["people"], DATA["desks"], DATA.get("pages", {}), DATA.get("default", "sma")
BSTART, BEND = "<!-- byline:start (scripts/build_authors.py) -->", "<!-- byline:end -->"
ASTART, AEND = "<!-- author:start (written by scripts/build_authors.py) -->", "<!-- author:end -->"
TSTART, TEND = "<!-- team:start (scripts/build_authors.py) -->", "<!-- team:end -->"
LANGS = re.compile(r"\.(en|ar|zh|tr|ru|pt|es|fr|de)\.html$")


def t(fa, en):
    return f'<span class="i-fa" lang="fa">{fa}</span><span class="i-en" lang="en">{en}</span>'


def esc(s):
    return html.escape(s or "", quote=True)


def desk_names():
    try:
        from build_front import DESKS
        names = {k: (v["fa"], v["en"], v["href"]) for k, v in DESKS.items()}
    except Exception:
        names = {}
    names.setdefault("markets", ("اقتصاد و بازار", "Economy & Markets", "markets.html"))
    names["prices"] = ("قیمت‌های بازار", "Market prices", "prices.html")
    return names


DESK_NAMES = desk_names()


def _story_desks():
    try:
        from build_front import desk_of
        entries = json.loads((ROOT / "search-index.json").read_text(encoding="utf-8"))
    except Exception:
        return {}
    out = {}
    for x in entries:
        if x.get("k") == "story" and x.get("u"):
            try:
                out[x["u"]] = desk_of(x)
            except Exception:
                pass
    return out


STORY_DESK = _story_desks()
STORY_DESK.update({"mers-china-early-detection-2026.html": "technology"})
# reports with no classic card default to markets; these take their own desk (20 Dec 2026)
STORY_DESK.update({"mammoth-carbon-removal-2026.html": "technology"})

STORY_DESK.update({"china-us-iran-electricity-2026.html": "technology"})

def desk_for(base):
    if base.endswith("-price.html") or base == "prices.html":
        return "prices"
    if re.fullmatch(r"lesson\d+\.html", base):
        return "learn"
    if base.startswith("book-"):
        return "library"
    return STORY_DESK.get(base, "markets")


def author_of(name):
    """page (any language) -> (person id, person record, desk key)."""
    base = LANGS.sub(".html", name)
    desk = desk_for(base)
    pid = PAGES.get(base) or DESKS_OF.get(desk) or DEFAULT
    if pid not in PEOPLE:
        pid = DEFAULT
    return pid, PEOPLE[pid], desk


def person_ld(pid, lang="fa"):
    p = PEOPLE[pid]
    return {"@type": "Person", "@id": f"{BASE}author-{pid}.html#person", "name": p["code"], "url": f"{BASE}author-{pid}.html",
            "jobTitle": p["fa"] if lang == "fa" else p["en"], "worksFor": {"@id": BASE + "#organization"}}


_SEO = None
JMONTHS = ["فروردین", "اردیبهشت", "خرداد", "تیر", "مرداد", "شهریور", "مهر", "آبان", "آذر", "دی", "بهمن", "اسفند"]


def published(name, text):
    """(ISO time, Persian date, English date) of a report: the time build_seo.py gives in its NewsArticle data, in Tehran time.
    None for lessons, book summaries and pages that are not reports. The reader sees the same day that search engines are
    told (manager's order, 1 Jan 2027: a reader who arrives on a report must see how new it is)."""
    global _SEO
    m = re.search(r'"@type": "NewsArticle".*?"datePublished": "([^"]+)"', text, re.S)
    when = m.group(1) if m else ""
    if not when:
        if _SEO is None:
            import build_seo as _SEO
        base = _SEO.base_of(name)
        if base not in _SEO.ARTICLES or base in _SEO.BOOKS:
            return None
        when = _SEO.first_time(base) or _SEO.first_time(name)   # a new report: the same answer build_seo.py gives after this
    if not re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ", when):
        return None
    d = datetime.datetime.strptime(when, "%Y-%m-%dT%H:%M:%SZ") + datetime.timedelta(hours=3, minutes=30)
    y, mo, da = g2j(d.year, d.month, d.day)
    fa = f"{da} {JMONTHS[mo - 1]} {y}".translate(str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹"))
    return when, fa, f"{d.day} {d.strftime('%B')} {d.year}"


def byline(name, text=""):
    pid, p, desk = author_of(name)
    dfa, den, hub = DESK_NAMES.get(desk, DESK_NAMES["markets"])
    link = f'<a href="author-{pid}.html" rel="author" style="color:inherit;text-decoration:underline;text-underline-offset:3px">{esc(p["code"])}</a>'
    day = published(name, text)
    dfa_at = f'<time datetime="{day[0]}">{day[1]}</time> · ' if day else ""
    den_at = f'<time datetime="{day[0]}">{day[2]}</time> · ' if day else ""
    return (f'{BSTART}<p class="dm-by" style="order:4;margin:10px 0 16px;font-size:0.92rem;opacity:0.85">'
            f'{t(f"{dfa_at}میز {esc(dfa)} · ویرایش: {link}", f"{den_at}{esc(den)} desk · Edited by {link}")}</p>{BEND}')


def put_byline(path):
    s = fa_only.restore(path.read_text(encoding="utf-8"))
    s2 = re.sub(r"\n?" + re.escape(BSTART) + r".*?" + re.escape(BEND), "", s, flags=re.S)
    # after the headline, its English twin line and the subtitles (the report hero orders them with CSS; order:4 above)
    m = re.search(r"</h1>((?:\s*<div data-h1[^>]*>.*?</div><!--/h1-->|\s*<p class=\"subtitle\"[^>]*>.*?</p>)*)", s2, flags=re.S)
    if not m:
        return False
    new = s2[:m.end()] + "\n" + byline(path.name, s2) + s2[m.end():]
    if new != s:
        path.write_text(new, encoding="utf-8")
        return True
    return False


# ---------- pages ----------
def titles_of():
    try:
        entries = json.loads((ROOT / "search-index.json").read_text(encoding="utf-8"))
    except Exception:
        return {}
    return {x["u"]: (x.get("f") or x.get("t") or x["u"], x.get("t") or x.get("f") or x["u"]) for x in entries if x.get("u")}


def story_order():
    src = (ROOT / ("classic.html" if (ROOT / "classic.html").exists() else "index.html")).read_text(encoding="utf-8")
    if 'id="stories"' not in src:
        return []
    sec = src[src.index('id="stories"'):]
    sec = sec[:sec.index("</section>")] if "</section>" in sec else sec
    seen, out = set(), []
    for h in re.findall(r'<a class="co-card[^"]*"[^>]*href="([^"#?/:]+\.html)"', sec):
        if h not in seen and (ROOT / h).exists():
            seen.add(h)
            out.append(h)
    return out


def author_region(pid, works, titles):
    p = PEOPLE[pid]
    desks = [k for k, v in DESKS_OF.items() if v == pid]
    desk_links = "".join(f'<a class="pp-rel" href="{DESK_NAMES[k][2]}">{t("میز " + DESK_NAMES[k][0], DESK_NAMES[k][1] + " desk")}</a>'
                         for k in desks if k in DESK_NAMES)
    items = "".join(f'<li><a href="{w}">{t(esc(titles.get(w, (w, w))[0]), esc(titles.get(w, (w, w))[1]))}</a></li>' for w in works[:80])
    extra = []
    if "learn" in desks:
        extra.append(f'<li><a href="learn.html">{t("همه‌ی درس‌های سواد مالی", "All financial literacy lessons")}</a></li>')
    if "library" in desks:
        extra.append(f'<li><a href="books.html">{t("همه‌ی خلاصه‌ی کتاب‌ها", "All book summaries")}</a></li>')
    if "prices" in desks:
        extra.append(f'<li><a href="prices.html">{t("قیمت‌های روزانه‌ی بازار", "Daily market prices")}</a></li>')
    ld = {"@context": "https://schema.org", "@type": "ProfilePage", "@id": f"{BASE}author-{pid}.html#page",
          "url": f"{BASE}author-{pid}.html", "mainEntity": {**person_ld(pid), "description": p["bio_en"]}}
    ld = json.dumps(ld, ensure_ascii=False).replace("</", "<\\/")
    return f"""{ASTART}
    <div class="k-bar">
      <span><a href="index.html">{t("دیتومان", "Ditoman")}</a> <span aria-hidden="true">›</span> <a href="authors.html">{t("تیم تحریریه", "Editors")}</a> <span aria-hidden="true">›</span> {esc(p["code"])}</span>
      <div class="k-toggle" role="group" aria-label="Language"><button type="button" lang="fa" data-set="fa">فارسی</button><button type="button" data-set="en">English</button></div>
    </div>
    <section class="tr-hero">
      <p class="tr-kicker">{t("تیم تحریریه‌ی دیتومان", "Ditoman editors")}</p>
      <h1 dir="ltr">{esc(p["code"])}</h1>
      <p class="tr-lead"><b>{t(esc(p["fa"]), esc(p["en"]))}</b></p>
      <p>{t(esc(p["bio_fa"]), esc(p["bio_en"]))}</p>
      <p class="dim">{t('همه‌ی گزارش‌ها طبق <a class="in" href="editorial.html">اصول تحریریه‌ی دیتومان</a> با منبع منتشر می‌شوند. برای گزارش اشتباه از <a class="in" href="contact.html">صفحه‌ی تماس</a> بنویسید.', 'Every report follows <a class="in" href="editorial.html">Ditoman&#39;s editorial principles</a> and names its sources. To report a mistake, use the <a class="in" href="contact.html">contact page</a>.')}</p>
    </section>
    <section class="tr-sec">
      <h2>{t("میزهای زیر نظر " + esc(p["code"]), "Desks edited by " + esc(p["code"]))}</h2>
      <div class="pp-rels">{desk_links}</div>
    </section>
    <section class="tr-sec">
      <h2>{t("گزارش‌های ویرایش‌شده", "Reports edited")}</h2>
      <ul class="au-list">{items}{"".join(extra)}</ul>
    </section>
    <script type="application/ld+json">{ld}</script>
    {AEND}"""


def team_cards():
    cards = []
    for pid, p in PEOPLE.items():
        cards.append(f'<a class="tr-card" href="author-{pid}.html"><b dir="ltr">{esc(p["code"])}</b><span class="d">{t(esc(p["fa"]), esc(p["en"]))}</span></a>')
    return f'<div class="tr-grid">{"".join(cards)}</div>'


def team_region():
    return f"""{ASTART}
    <div class="k-bar">
      <span><a href="index.html">{t("دیتومان", "Ditoman")}</a> <span aria-hidden="true">›</span> {t("تیم تحریریه", "Editors")}</span>
      <div class="k-toggle" role="group" aria-label="Language"><button type="button" lang="fa" data-set="fa">فارسی</button><button type="button" data-set="en">English</button></div>
    </div>
    <section class="tr-hero">
      <p class="tr-kicker">{t("دیتومان", "Ditoman")}</p>
      <h1>{t("تیم تحریریه‌ی دیتومان", "Ditoman's editors")}</h1>
      <p class="tr-lead">{t("هر گزارش دیتومان در یک میز تهیه می‌شود و یک ویراستار مشخص پاسخ‌گوی آن است. نام ویراستار زیر تیتر هر گزارش آمده است.", "Every Ditoman report is made at one desk, and one named editor answers for it. The editor is named under the headline of each report.")}</p>
    </section>
    <section class="tr-sec">
      <h2>{t("ویراستاران", "Editors")}</h2>
      {team_cards()}
      <p class="dim" style="margin-top:14px">{t('اصول کار ما: <a class="in" href="editorial.html">اصول تحریریه</a> · تماس با ویراستاران: <a class="in" href="contact.html">تماس</a>', 'How we work: <a class="in" href="editorial.html">editorial principles</a> · Write to the editors: <a class="in" href="contact.html">contact</a>')}</p>
    </section>
    {AEND}"""


AUTHOR_STYLE = '<style>.au-list{list-style:none;padding:0;margin:0;display:grid;gap:8px}.au-list a{display:block;border:1px solid var(--line);border-radius:12px;padding:10px 14px;background:var(--surface);color:inherit;text-decoration:none;line-height:1.7}.au-list a:hover{border-color:var(--mint)}</style>'


def write_page(name, title_fa, desc_fa, title_en, desc_en, region, meta):
    import build_price_pages as PP
    path = ROOT / name
    if path.exists() and ASTART in path.read_text(encoding="utf-8"):
        s = fa_only.restore(path.read_text(encoding="utf-8"))
        new = re.sub(re.escape(ASTART) + r".*?" + re.escape(AEND), lambda m: region, s, count=1, flags=re.S)
        if new != s:
            path.write_text(new, encoding="utf-8")
    else:
        page = PP.new_page(None, title_fa, desc_fa, region).replace("</style>", "</style>\n" + AUTHOR_STYLE, 1)
        path.write_text(page, encoding="utf-8")
    meta[name] = {"fa": {"title": title_fa, "desc": desc_fa}, "en": {"title": title_en, "desc": desc_en}}


def put_team(name):
    path = ROOT / name
    if not path.exists():
        return
    s = fa_only.restore(path.read_text(encoding="utf-8"))
    block = (f'{TSTART}<section class="tr-sec dm-team" style="margin:40px 0"><h2>{t("تیم تحریریه", "Editors")}</h2>'
             f'<p>{t("هر گزارش یک ویراستار مشخص دارد که نامش زیر تیتر آمده است.", "Every report has one named editor, shown under its headline.")}</p>'
             f'{team_cards()}<p style="margin-top:12px"><a class="in" href="authors.html">{t("درباره‌ی تیم تحریریه", "About the editors")}</a></p></section>{TEND}')
    if TSTART in s:
        new = re.sub(re.escape(TSTART) + r".*?" + re.escape(TEND), lambda m: block, s, count=1, flags=re.S)
    elif "</main>" in s:
        new = s.replace("</main>", block + "\n</main>", 1)
    else:
        return
    if new != s:
        path.write_text(new, encoding="utf-8")


def main():
    import build_seo as S
    titles = titles_of()
    articles = {a for a in S.ARTICLES if a != "books.html"} | {p.name for p in ROOT.glob("lesson*.html") if re.fullmatch(r"lesson\d+\.html", p.name)}
    n = 0
    for name in sorted(articles):
        p = ROOT / name
        if p.exists() and put_byline(p):
            n += 1
    order = story_order()
    works = {pid: [] for pid in PEOPLE}
    for w in order + sorted(a for a in articles if a not in order and not a.startswith("book-") and not a.startswith("lesson")):
        if (ROOT / w).exists():
            works[author_of(w)[0]].append(w)
    meta = {}
    for pid, p in PEOPLE.items():
        write_page(f"author-{pid}.html",
                   f"{p['code']}، {p['fa']} | دیتومان", f"{p['bio_fa']}"[:160],
                   f"{p['code']}, {p['en']} | Ditoman", f"{p['bio_en']}"[:160],
                   author_region(pid, works[pid], titles), meta)
    write_page("authors.html", "تیم تحریریه‌ی دیتومان: میزها و ویراستاران | دیتومان",
               "ویراستاران دیتومان و میزهایی که هر کدام اداره می‌کنند: اقتصاد و بازار، علم و فناوری، چراغ روشن، راستی‌آزمایی، آموزش و کتابخانه.",
               "Ditoman's editors: desks and the people who edit them | Ditoman",
               "Ditoman's editors and the desks each one runs: Economy & Markets, Science & Technology, Lights On, News Check, Learn and Library.",
               team_region(), meta)
    for name in ("about.html", "editorial.html"):
        put_team(name)
    f = ROOT / "scripts" / "meta.json"
    m = json.loads(f.read_text(encoding="utf-8"))
    if any(m.get(k) != v for k, v in meta.items()):
        m.update(meta)
        f.write_text(json.dumps(m, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"bylines changed on {n} pages; {len(PEOPLE)} editor pages; works: " + ", ".join(f"{PEOPLE[k]['code']} {len(v)}" for k, v in works.items()))


if __name__ == "__main__":
    main()
