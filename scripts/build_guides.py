"""Practical Life & Business Guides (راهنمای زندگی و کسب‌وکار): landing page, 13 section pages,
the "Something happened" page and each written guide.

    python3 scripts/build_guides.py            # draft: every page noindex (the default until the owner approves)
    python3 scripts/build_guides.py --live     # only after the owner says to publish

Data: data/guides/categories.json, topics.json (150 planned topics, permanent ids), agencies.json,
emergency.json and one JSON file per written guide (data/guides/<slug>.json, slug in topics.json).
Planned topics are listed as "being written" and never linked or offered as finished guides.
Pages: guides.html, guides-<section>.html, guides-emergency.html, guide-<name>.html, each with an English twin.
"""
import html
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import build_front as F  # noqa: E402
F.LIVE = "--live" in sys.argv   # shell() adds noindex when not live
import build_en_pages as E  # noqa: E402
import fa_only  # noqa: E402  (the English half of a Persian page, kept packed in it)

D = ROOT / "data" / "guides"
t, esc = F.t, F.esc
CATS = json.loads((D / "categories.json").read_text(encoding="utf-8"))
TOPICS = json.loads((D / "topics.json").read_text(encoding="utf-8"))
AGENCIES = {a["id"]: a for a in json.loads((D / "agencies.json").read_text(encoding="utf-8"))}
NUMBERS = {n["id"]: n for n in json.loads((D / "emergency.json").read_text(encoding="utf-8"))}
BY_ID = {x["id"]: x for x in TOPICS}
CAT = {c["id"]: c for c in CATS}
TAG = ("بدانیم، قبل از اینکه اقدام کنیم.", "Know before you act.")


def fa_num(n):
    return F.fa_num(n)


def pg(c):
    return f'guides-{c["slug"]}.html'


def ready(x):
    return x.get("slug") and x.get("status") in ("draft", "approved", "published")


def topic_link(x, small=False):
    """A written guide is linked; a planned one is shown as being written."""
    if x.get("see") and not ready(x):
        y = BY_ID[x["see"]]
        if ready(y):
            return f'<a class="gd-t" href="{y["slug"]}.html">{t(esc(x["fa"]), esc(x["en"]))}<small>{t("در راهنمای مرجع", "in the main guide")}</small></a>'
    if ready(x):
        badge = "" if x["status"] == "published" else f'<em class="gd-st">{t("پیش‌نویس", "draft")}</em>'
        return f'<a class="gd-t" href="{x["slug"]}.html">{t(esc(x["fa"]), esc(x["en"]))}{badge}</a>'
    return f'<span class="gd-t gd-plan">{t(esc(x["fa"]), esc(x["en"]))}<em>{t("در دست تدوین", "being written")}</em></span>'


DISCLAIMER = t("این راهنما اطلاعات عمومی و آموزشی درباره‌ی ایران است و جای مشاوره‌ی متناسب با پرونده‌ی شما را نمی‌گیرد. دیتومان صدور مجوز، وصول پول یا نتیجه‌ی دعوا را تضمین نمی‌کند. قوانین و مسیرها تغییر می‌کنند؛ تاریخ آخرین بررسی را ببینید.",
               "This guide is general, educational information about Iran and does not replace advice on your own case. Ditoman does not guarantee any licence, payment or legal outcome. Laws and procedures change; check the date of the last review.")
DRAFT = t("پیش‌نمایش: این بخش هنوز منتشر نشده است. راهنماها پیش از انتشار باید با منبع رسمی و متخصص حقوقی بازبینی شوند.",
          "Preview: this section is not published yet. Every guide must be checked against official sources and by a legal professional before publication.")


def numbers_html(ids):
    rows = []
    for i in ids:
        n = NUMBERS[i]
        rows.append(f'<a class="gd-num" href="tel:{n["id"]}"><b translate="no"><!--i18n:keep-->{n["id"]}<!--/i18n:keep--></b><span>{t(n["fa"], n["en"])}</span></a>')
    note = t("شماره‌های ایران‌اند و از خارج ایران ممکن است در دسترس نباشند. فهرست پیش از انتشار با مراجع رسمی تأیید می‌شود.",
             "These are Iranian numbers and may not work from outside Iran. The list is confirmed with the official bodies before publication.")
    return f'<div class="gd-nums">{"".join(rows)}</div><p class="gd-fine">{note}</p>'


CSS = """<style>
.gd { max-width: 1080px; margin: 0 auto; }
.gd-draft { background: #fff7cc; border: 1px solid #e9d68a; border-radius: 6px; padding: 10px 14px; font-size: 0.88rem; color: #3b332c; margin-bottom: 18px; }
.gd-hero { padding: 18px 0 6px; }
.gd-crumb { font-size: 0.84rem; color: #5c5248; margin-bottom: 12px; } .gd-crumb a { color: #192B78; }
.gd-kick { display: inline-block; font-size: 0.8rem; font-weight: 500; color: #192B78; letter-spacing: 0.04em; margin-bottom: 8px; }
.gd-hero h1 { font-size: clamp(1.9rem, 4.4vw, 3rem); font-weight: 800; line-height: 1.35; color: #090909; }
html[data-lang="en"] .gd-hero h1 { font-family: "Marcellus", Georgia, serif; font-weight: 400; line-height: 1.15; }
.gd-hero p { color: #3b332c; font-size: 1.08rem; line-height: 1.9; margin-top: 10px; max-width: 60ch; }
.gd-tag { color: #5c5248 !important; font-size: 0.98rem !important; }
.gd-act { display: flex; flex-wrap: wrap; gap: 10px; margin-top: 20px; align-items: center; }
.gd-urgent { display: flex; align-items: center; gap: 14px; margin-top: 22px; padding: 16px 18px; background: #090909; color: #fff !important; border-radius: 6px; border-inline-start: 5px solid #C8102E; text-decoration: none; }
.gd-urgent b { font-size: 1.12rem; font-weight: 600; } .gd-urgent small { display: block; color: #cfc8c0; font-size: 0.86rem; margin-top: 2px; }
.gd-urgent:hover { background: #151515; } .gd-urgent i { margin-inline-start: auto; color: #FFD000; font-style: normal; }
.gd-search { margin-top: 22px; }
.gd-search label { display: block; font-size: 0.86rem; color: #5c5248; margin-bottom: 6px; }
.gd-search input { width: 100%; }
.gd-res { list-style: none; padding: 0; margin: 10px 0 0; }
.gd-res li { border-bottom: 1px solid #e2d5c5; }
.gd-sec { margin-top: 40px; }
.gd-sec > h2 { font-size: 1.35rem; font-weight: 700; color: #090909; border-top: 2px solid #090909; padding-top: 12px; margin-bottom: 14px; }
html[data-lang="en"] .gd-sec > h2 { font-family: "Marcellus", Georgia, serif; font-weight: 400; font-size: 1.6rem; }
.gd-cats { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 0 28px; }
.gd-cat { display: grid; grid-template-columns: 36px minmax(0, 1fr); gap: 2px 12px; padding: 14px 2px; border-bottom: 1px solid #e2d5c5; color: #090909 !important; text-decoration: none; align-items: start; }
.gd-cat:hover b { color: #192B78; text-decoration: underline; text-decoration-color: #FFD000; text-decoration-thickness: 2px; text-underline-offset: 5px; }
.gd-cat i { grid-row: span 2; font-style: normal; font: 500 0.85rem "Poppins", sans-serif; color: #6f655b; padding-top: 3px; }
.gd-cat b { font-weight: 600; font-size: 1rem; line-height: 1.6; } .gd-cat small { color: #5c5248; font-size: 0.84rem; line-height: 1.7; }
.gd-cat.em i { color: #C8102E; }
.gd-list { list-style: none; padding: 0; margin: 0; }
.gd-list li { border-bottom: 1px solid #e2d5c5; }
.gd-t { display: flex; align-items: center; gap: 10px; padding: 12px 2px; color: #090909 !important; text-decoration: none; font-weight: 500; line-height: 1.7; }
a.gd-t:hover { color: #192B78 !important; }
.gd-t em, .gd-t small { margin-inline-start: auto; font-style: normal; font-size: 0.74rem; font-weight: 500; color: #5c5248; border: 1px solid #d6c8b6; border-radius: 999px; padding: 1px 9px; white-space: nowrap; }
.gd-t .gd-st { color: #7a5b00; border-color: #e9d68a; background: #fff7cc; }
.gd-plan { color: #6f655b !important; font-weight: 400; }
.gd-grp { font-size: 0.8rem; font-weight: 500; color: #5c5248; margin: 22px 0 4px; letter-spacing: 0.04em; }
.gd-two { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: 0 40px; }
.gd-nums { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 8px; }
.gd-num { display: flex; align-items: baseline; gap: 10px; padding: 12px 14px; background: #fff; border: 1px solid #e2d5c5; border-radius: 6px; color: #090909 !important; text-decoration: none; }
.gd-num b { font: 600 1.25rem "Poppins", sans-serif; direction: ltr; } .gd-num span { font-size: 0.88rem; color: #3b332c; min-width: 0; overflow-wrap: anywhere; }
.gd-num:hover { border-color: #090909; }
.gd-fine { font-size: 0.82rem; color: #5c5248; margin-top: 8px; line-height: 1.8; }
.gd-ag { list-style: none; padding: 0; margin: 0; }
.gd-ag li { display: grid; grid-template-columns: minmax(0, 1fr) auto; gap: 2px 16px; padding: 12px 2px; border-bottom: 1px solid #e2d5c5; }
.gd-ag b { font-weight: 600; } .gd-ag small { color: #5c5248; font-size: 0.84rem; } .gd-ag a { grid-row: span 2; align-self: center; font: 500 0.84rem "Poppins", sans-serif; color: #192B78; direction: ltr; }
.gd-ag em { font-style: normal; font-size: 0.72rem; color: #7a5b00; }
.gd-note { background: #fff; border: 1px solid #e2d5c5; border-radius: 6px; padding: 14px 16px; font-size: 0.9rem; line-height: 1.9; color: #3b332c; margin-top: 30px; }
/* guide page */
.gd-short { background: #fff; border: 1px solid #e2d5c5; border-inline-start: 5px solid #FFD000; border-radius: 6px; padding: 18px 20px; font-size: 1.08rem; line-height: 2; color: #090909; margin-top: 22px; }
html[data-lang="en"] .gd-short { line-height: 1.7; }
.gd-meta { display: flex; flex-wrap: wrap; gap: 6px 18px; font-size: 0.84rem; color: #5c5248; margin-top: 14px; }
.gd-meta b { color: #090909; font-weight: 500; }
.gd-toc { display: flex; flex-wrap: wrap; gap: 6px 16px; margin-top: 16px; font-size: 0.88rem; }
.gd-toc a { color: #192B78; }
.gd-body h2 { font-size: 1.25rem; font-weight: 700; margin: 36px 0 10px; padding-top: 12px; border-top: 1px solid #090909; color: #090909; }
html[data-lang="en"] .gd-body h2 { font-family: "Marcellus", Georgia, serif; font-weight: 400; font-size: 1.5rem; }
.gd-body p, .gd-body li { font-size: 1.04rem; line-height: 2; color: #1d1a17; }
html[data-lang="en"] .gd-body p, html[data-lang="en"] .gd-body li { line-height: 1.7; }
.gd-body ul { padding-inline-start: 20px; }
.gd-steps { list-style: none; counter-reset: s; padding: 0; }
.gd-steps li { counter-increment: s; position: relative; padding: 12px 44px 12px 0; border-bottom: 1px solid #e2d5c5; }
html[data-lang="en"] .gd-steps li { padding: 12px 0 12px 44px; }
.gd-steps li::before { content: counter(s); position: absolute; inset-inline-start: 0; top: 12px; width: 28px; height: 28px; border-radius: 50%; background: #FFD000; color: #090909; font: 600 0.9rem "Poppins", sans-serif; display: grid; place-items: center; }
.gd-who { display: inline-block; font-size: 0.74rem; font-weight: 500; color: #192B78; border: 1px solid #c9cfe6; border-radius: 999px; padding: 0 8px; margin-inline-end: 8px; }
.gd-warn { list-style: none; padding: 0; } .gd-warn li { padding: 8px 0 8px; border-bottom: 1px solid #e2d5c5; }
.gd-warn li::before { content: "✕"; color: #C8102E; font-weight: 700; margin-inline-end: 10px; }
.gd-faq details { border-bottom: 1px solid #e2d5c5; padding: 10px 0; } .gd-faq summary { cursor: pointer; font-weight: 500; }
.gd-src li { font-size: 0.92rem !important; } .gd-src a { color: #192B78; }
.gd-check { list-style: none; padding: 0; } .gd-check label { display: flex; gap: 10px; align-items: flex-start; padding: 8px 0; border-bottom: 1px solid #e2d5c5; cursor: pointer; }
.gd-check input { min-height: 0 !important; width: 18px; height: 18px; margin-top: 6px; accent-color: #090909; }
/* emergency page */
.em-pick { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 8px; margin-top: 18px; }
.em-pick a { display: flex; align-items: center; min-height: 48px; padding: 0 14px; background: #fff; border: 1px solid #d6c8b6; border-radius: 6px; color: #090909 !important; font-weight: 500; text-decoration: none; }
.em-pick a:hover { border-color: #090909; }
.em-first { background: #090909; color: #fff; border-radius: 6px; padding: 16px 18px; margin-top: 18px; border-inline-start: 5px solid #FFD000; }
.em-first b { color: #FFD000; font-weight: 600; } .em-first p { color: #f1ece6 !important; margin: 4px 0 0; line-height: 1.9; }
.em-case { scroll-margin-top: 130px; }
.em-case ol { padding-inline-start: 22px; } .em-case li { margin-bottom: 4px; }
.em-exit { position: fixed; bottom: 16px; inset-inline-start: 16px; z-index: 70; min-height: 40px; padding: 0 16px; border-radius: 6px; border: 0; background: #C8102E; color: #fff; font-weight: 500; cursor: pointer; box-shadow: 0 6px 18px rgba(0,0,0,0.25); }
@media (max-width: 860px) { .gd-cats { grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); } .gd-two { grid-template-columns: minmax(0, 1fr); } .em-pick { grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); } .gd-nums { grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); } }
@media (max-width: 560px) { .gd-cats { grid-template-columns: minmax(0, 1fr); } }
@media print { header, footer, .tk, .gd-act, .gd-urgent, .em-exit, .gd-search { display: none !important; } body { background: #fff !important; } .gd-body a::after { content: " (" attr(href) ")"; font-size: 0.8em; } }
</style>"""

SEARCH_JS = """<script>
(function(){
  var box=document.getElementById('gdQ'), out=document.getElementById('gdRes'); if(!box) return;
  var data=JSON.parse(document.getElementById('gdData').textContent);
  function norm(s){ return (s||'').toLowerCase().replace(/[يى]/g,'ی').replace(/ك/g,'ک').replace(/[\\u200c\\u200f\\u200e\\s]+/g,' ')
    .replace(/[۰-۹]/g,function(d){return '۰۱۲۳۴۵۶۷۸۹'.indexOf(d)}).replace(/[٠-٩]/g,function(d){return '٠١٢٣٤٥٦٧٨٩'.indexOf(d)})
    .replace(/[ًٌٍَُِّْ]/g,'').replace(/[؟?!،,.:؛]/g,'').trim(); }
  data.forEach(function(d){ d.k=norm(d.fa+' '+d.en+' '+d.cat); });
  var en=document.documentElement.getAttribute('data-lang')==='en';
  box.addEventListener('input', function(){
    var q=norm(box.value); out.innerHTML=''; if(q.length<2) return;
    var words=q.split(' '), hits=data.filter(function(d){ return words.every(function(w){ return d.k.indexOf(w)>-1; }); }).slice(0,12);
    if(!hits.length){ out.innerHTML='<li class="gd-t gd-plan">'+(en?'No guide yet for this; try other words.':'هنوز راهنمایی برای این پیدا نشد؛ کلمه‌ی دیگری امتحان کنید.')+'</li>'; return; }
    hits.forEach(function(d){ var li=document.createElement('li'); var label=en?d.en:d.fa;
      li.innerHTML=d.href?'<a class="gd-t" href="'+d.href+'">'+label+'</a>':'<span class="gd-t gd-plan">'+label+'<em>'+(en?'being written':'در دست تدوین')+'</em></span>'; out.appendChild(li); });
  });
})();
</script>"""


def search_block():
    data = [dict(fa=x["fa"], en=x["en"], cat=CAT[x["cat"]]["fa"] + " " + CAT[x["cat"]]["en"],
                 href=(x["slug"] + ".html") if ready(x) else ((BY_ID[x["see"]]["slug"] + ".html") if x.get("see") and ready(BY_ID[x["see"]]) else ""))
            for x in TOPICS]
    js = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    return (f'<div class="gd-search"><label for="gdQ">{t("جست‌وجو در راهنماها: مثلاً «چک»، «پلاک»، «اجاره»", "Search the guides: e.g. cheque, plate, lease")}</label>'
            f'<input id="gdQ" type="search" autocomplete="off" />'
            f'<ul class="gd-res" id="gdRes" aria-live="polite"></ul></div>'
            f'<script type="application/json" id="gdData">{js}</script>{SEARCH_JS}')


def crumbs(*parts):
    bits = [f'<a href="learn.html">{t("آموزش", "Learn")}</a>']
    for href, fa, en in parts:
        bits.append(f'<a href="{href}">{t(fa, en)}</a>' if href else f"<span>{t(fa, en)}</span>")
    sep = '<i aria-hidden="true"> › </i>'
    return f'<nav class="gd-crumb" aria-label="breadcrumb">{sep.join(bits)}</nav>'


def counts(cat):
    xs = [x for x in TOPICS if x["cat"] == cat["id"]]
    r = sum(1 for x in xs if ready(x))
    return len(xs), r


def landing():
    cats = []
    for c in CATS:
        n, r = counts(c)
        cnt = t(f"{fa_num(n)} موضوع" + (f"، {fa_num(r)} آماده" if r else ""), f"{n} topics" + (f", {r} ready" if r else ""))
        cats.append(f'<a class="gd-cat{" em" if c["slug"] == "emergency" else ""}" href="{pg(c)}"><i>{c["id"]}</i><b>{t(c["fa"], c["en"])}</b>'
                    f'<small>{t(c["desc"]["fa"], c["desc"]["en"])} · {cnt}</small></a>')
    done = [x for x in TOPICS if ready(x)]
    first = [x for x in TOPICS if x["priority"] in ("core", "urgent") and not ready(x)]
    ag = "".join(f'<li><b>{t(a["fa"], a["en"])}</b><small>{t(a["use"]["fa"], a["use"]["en"])} <em>· {t("نشانی در حال تأیید", "address being confirmed")}</em></small>'
                 f'<a href="{a["url"]}" target="_blank" rel="noopener noreferrer">{esc(a["url"].split("//")[1].rstrip("/"))}</a></li>' for a in AGENCIES.values())
    body = f"""
    <div class="gd">
      <p class="gd-draft">{DRAFT}</p>
      <section class="gd-hero">
        {crumbs((None, "راهنمای زندگی و کسب‌وکار", "Practical Life & Business Guides"))}
        <span class="gd-kick">{t("راهنمای زندگی و کسب‌وکار", "Practical Life & Business Guides")}</span>
        <h1>{t("کارهای مهم زندگی و کسب‌وکار در ایران، قدم‌به‌قدم", "Life and business in Iran, step by step")}</h1>
        <p>{t("خرید خانه و خودرو، چک، شکایت، ثبت شرکت، مجوز، برق کارخانه، بیمه و مالیات؛ و اینکه وقتی اتفاقی افتاد چه کنیم. هر راهنما می‌گوید همین حالا چه کنید، چه نکنید، چه مدرکی نگه دارید، به کدام سامانه بروید و مهلت‌تان چقدر است.",
              "Buying a home or a car, cheques, complaints, registering a company, licences, factory power, insurance and tax; and what to do when something goes wrong. Each guide says what to do now, what not to do, which papers to keep, which system to use and how long you have.")}</p>
        <p class="gd-tag">{t(*TAG)}</p>
        <a class="gd-urgent" href="guides-emergency.html"><span><b>{t("اتفاقی افتاده؛ چه کار کنم؟", "Something happened: what do I do?")}</b>
          <small>{t("سرقت، تصادف، درگیری، تهدید، خسارت، کلاهبرداری", "Theft, accident, assault, threats, damage, fraud")}</small></span><i aria-hidden="true">{t("←", "→")}</i></a>
        {search_block()}
      </section>
      <section class="gd-sec"><h2>{t("۱۳ بخش", "13 sections")}</h2><div class="gd-cats">{"".join(cats)}</div></section>
      <section class="gd-sec"><h2>{t("راهنماهای آماده", "Ready guides")}</h2><ul class="gd-list">{"".join(f"<li>{topic_link(x)}</li>" for x in done)}</ul>
        <p class="gd-fine">{t(f"{fa_num(len(done))} راهنما از {fa_num(len(TOPICS))} موضوع برنامه‌ریزی‌شده نوشته شده و هنوز در انتظار بازبینی حقوقی است.", f"{len(done)} of {len(TOPICS)} planned topics written so far, still awaiting legal review.")}</p></section>
      <section class="gd-sec"><h2>{t("در نوبت نوشتن", "Being written next")}</h2><ul class="gd-list gd-two">{"".join(f"<li>{topic_link(x)}</li>" for x in first)}</ul></section>
      <section class="gd-sec"><h2>{t("شماره‌های ضروری", "Emergency numbers")}</h2>{numbers_html(list(NUMBERS))}</section>
      <section class="gd-sec"><h2>{t("سامانه‌ها و مراجع", "Systems and official bodies")}</h2><ul class="gd-ag">{ag}</ul>
        <p class="gd-fine">{t("برخی سامانه‌ها از خارج ایران باز نمی‌شوند. نشانی هر خدمت پیش از انتشار با منبع رسمی بررسی می‌شود.", "Some systems cannot be opened from outside Iran. Each address is checked with the official source before publication.")}</p></section>
      <p class="gd-note">{DISCLAIMER}</p>
    </div>"""
    return F.shell("guides.html", "راهنمای زندگی و کسب‌وکار | دیتومان", "Practical Life & Business Guides | Ditoman",
                   "راهنمای قدم‌به‌قدم کارهای مهم زندگی و کسب‌وکار در ایران: ملک، خودرو، چک، شکایت، ثبت شرکت، مجوز، بیمه، مالیات و مواجهه با حوادث.", CSS + body, active="learn",
                   desc_en="Step-by-step guides to everyday life and business in Iran: property, cars, cheques, complaints, companies, licences, insurance, tax and emergencies.")


def category(c):
    xs = [x for x in TOPICS if x["cat"] == c["id"]]
    items, grp = [], None
    for x in xs:
        if x.get("group") and x["group"]["fa"] != grp:
            grp = x["group"]["fa"]
            items.append(f'</ul><p class="gd-grp">{t(x["group"]["fa"], x["group"]["en"])}</p><ul class="gd-list">')
        items.append(f"<li>{topic_link(x)}</li>")
    extra = (f'<a class="gd-urgent" href="guides-emergency.html"><span><b>{t("اتفاقی افتاده؛ چه کار کنم؟", "Something happened: what do I do?")}</b>'
             f'<small>{t("اول اقدام‌های فوری و شماره‌ها", "First steps and numbers first")}</small></span><i aria-hidden="true">{t("←", "→")}</i></a>') if c["slug"] == "emergency" else ""
    n, r = counts(c)
    body = f"""
    <div class="gd">
      <p class="gd-draft">{DRAFT}</p>
      <section class="gd-hero">
        {crumbs(("guides.html", "راهنمای زندگی و کسب‌وکار", "Life & Business Guides"), (None, c["fa"], c["en"]))}
        <span class="gd-kick">{t(f"بخش {fa_num(int(c['id']))}", f"Section {int(c['id'])}")}</span>
        <h1>{t(c["fa"], c["en"])}</h1>
        <p>{t(c["desc"]["fa"], c["desc"]["en"])}. {t(f"{fa_num(n)} موضوع؛ {fa_num(r)} راهنما آماده.", f"{n} topics; {r} guides ready.")}</p>
        {extra}
      </section>
      <section class="gd-sec"><h2>{t("موضوع‌ها", "Topics")}</h2><ul class="gd-list">{"".join(items)}</ul></section>
      <p class="gd-note">{DISCLAIMER}</p>
    </div>"""
    return F.shell(pg(c), f'{c["fa"]} | راهنمای زندگی و کسب‌وکار | دیتومان', f'{c["en"]} | Life & Business Guides | Ditoman',
                   f'{c["fa"]}: {c["desc"]["fa"]}؛ راهنمای قدم‌به‌قدم دیتومان.', CSS + body, active="learn",
                   desc_en=f'{c["en"]}: {c["desc"]["en"]}. Step-by-step guides from Ditoman.')


CASES = [
 ("theft", "سرقت و مفقودی", "Theft and loss", ["110"], [121, 122, 123, 124, 125],
  [("اگر ممکن است سارق هنوز آنجا باشد، وارد نشوید؛ از محل دور شوید و با ۱۱۰ تماس بگیرید.", "If the thief may still be there, do not go in; move away and call 110."),
   ("به صحنه و اشیای جابه‌جاشده دست نزنید تا مأموران راهنمایی کنند.", "Do not touch the scene or moved items until officers tell you what to do."),
   ("اگر امن است، از خسارت عکس بگیرید و فهرست اموال، رسیدها و شماره‌سریال‌ها را جمع کنید.", "If it is safe, photograph the damage and gather a list of items, receipts and serial numbers."),
   ("برای کارت بانکی یا گوشی گم‌شده، فوراً از شماره‌ی رسمی بانک و اپراتور مسدودش کنید.", "For a lost bank card or phone, block it at once through the bank's and operator's official numbers."),
   ("شماره‌ی پیگیری گزارش را بگیرید و نگه دارید؛ برای شکایت و بیمه لازم می‌شود.", "Get the report's tracking number and keep it; you will need it for a complaint and for insurance.")]),
 ("accident", "تصادف و خسارت خودرو", "Accidents and car damage", ["110", "115"], [126, 127, 128, 129, 130],
  [("اول ایمنی: خودرو را در صورت امکان از مسیر خطر کنار بکشید، چراغ خطر بزنید و از خودرو فاصله بگیرید.", "Safety first: if possible move out of danger, switch on hazard lights and step away from traffic."),
   ("اگر کسی مصدوم است با ۱۱۵ و برای تصادف با ۱۱۰ تماس بگیرید. مصدوم را جابه‌جا نکنید مگر خطر جانی فوری باشد.", "If anyone is hurt call 115, and 110 for the crash. Do not move an injured person unless there is immediate danger."),
   ("اگر راننده‌ی مقصر فرار کرد، تعقیبش نکنید. پلاک، رنگ و مدل خودرو را اگر دیدید یادداشت کنید.", "If the driver at fault flees, do not chase them. Note the plate, colour and model if you saw them."),
   ("از صحنه، خسارت و موقعیت خودروها در حد امن عکس بگیرید و نام و شماره‌ی شاهدان را بگیرید.", "Photograph the scene, damage and positions of the cars where safe, and take witnesses' names and numbers."),
   ("گزارش یا کروکی و شماره‌ی پیگیری را نگه دارید؛ مهلت اعلام خسارت به بیمه را از بیمه‌ی خود بپرسید.", "Keep the report or sketch and its tracking number; ask your insurer about the deadline for claiming.")]),
 ("assault", "درگیری و حمله", "Assault", ["110", "115"], [131, 134, 135],
  [("از خطر دور شوید؛ درگیری را ادامه ندهید و تلافی نکنید.", "Get away from danger; do not continue the fight or retaliate."),
   ("در خطر فوری با ۱۱۰ و برای مصدومیت با ۱۱۵ تماس بگیرید.", "In immediate danger call 110, and 115 for injuries."),
   ("مدارک درمانی را نگه دارید؛ برای ثبت آسیب، مسیر ارجاع به پزشکی قانونی را از مرجع رسیدگی بپرسید.", "Keep medical records; ask the authority handling the case how referral to the Legal Medicine Organization works."),
   ("در خشونت خانگی، امنیت خودتان اول است؛ برای جمع‌کردن مدرک به محل خطر برنگردید. اورژانس اجتماعی ۱۲۳.", "In domestic violence your safety comes first; do not go back into danger to collect evidence. Social emergency: 123.")]),
 ("threat", "تهدید", "Threats", ["110", "096380"], [132, 133],
  [("اگر تهدید فوری است با ۱۱۰ تماس بگیرید.", "If the threat is immediate, call 110."),
   ("پیام‌ها و تماس‌های تهدید را پاک نکنید؛ در حد امن از آن‌ها نسخه نگه دارید.", "Do not delete threatening messages or call logs; keep copies where it is safe."),
   ("تهدید اینترنتی را به پلیس فتا گزارش کنید.", "Report online threats to the FATA cyber police."),
   ("اطلاعات یا اتهام علیه کسی را در فضای عمومی منتشر نکنید؛ از مسیر رسمی شکایت کنید.", "Do not post accusations or someone's details publicly; complain through the official route.")]),
 ("property", "خسارت ملکی و همسایگی", "Property and neighbours", ["110", "125"], [136, 137, 138, 139, 140],
  [("اگر خطر آتش، ریزش یا نشت گاز هست، از محل خارج شوید و با ۱۲۵ تماس بگیرید.", "If there is fire, collapse or a gas leak, leave and call 125."),
   ("از خسارت با تاریخ عکس و فیلم بگیرید و صحنه را تا حد ممکن دست‌نخورده نگه دارید.", "Photograph and film the damage with dates, and keep the scene as untouched as you can."),
   ("با همسایه یا سازنده آرام صحبت کنید و توافق را کتبی کنید؛ اگر نشد، از مسیر رسمی اقدام کنید.", "Talk calmly with the neighbour or builder and put any agreement in writing; if that fails, use the official route."),
   ("قرارداد اجاره، رسیدهای پرداخت و پیام‌ها را نگه دارید.", "Keep the lease, payment receipts and messages.")]),
 ("money", "پول و کلاهبرداری", "Money and fraud", ["096380"], [141, 142, 143, 144, 145],
  [("فوراً از شماره‌ی رسمی بانک (نه شماره‌ای که در پیام آمده) تماس بگیرید و کارت یا دسترسی را مسدود کنید.", "Call your bank at once on its official number (not one sent to you in a message) and block the card or access."),
   ("رمز، کد یکبارمصرف یا اطلاعات کارت را به هیچ‌کس ندهید؛ دیتومان هرگز چنین چیزی نمی‌خواهد.", "Never give your password, one-time code or card details to anyone; Ditoman never asks for them."),
   ("پیامک‌ها، شماره‌ی تراکنش، تاریخ و ساعت را نگه دارید.", "Keep the texts, transaction numbers, dates and times."),
   ("کلاهبرداری اینترنتی را به پلیس فتا گزارش کنید.", "Report online fraud to the FATA cyber police.")]),
 ("business", "اختلاف کسب‌وکار", "Business disputes", [], [146, 147, 148, 149, 150],
  [("در اختلاف قراردادی یا مالی، ۱۱۰ معمولاً مرجع شروع نیست؛ اول قرارداد و مکاتبات را جمع کنید.", "In a contract or money dispute, 110 is usually not where you start; first gather the contract and correspondence."),
   ("مطالبه را کتبی و با تاریخ بفرستید؛ اظهارنامه‌ی رسمی یکی از راه‌های ثبت آن است.", "Make your demand in writing and dated; a formal legal notice is one way to record it."),
   ("فاکتورها، رسیدها، چک‌ها و پیام‌ها را مرتب و با نسخه‌ی پشتیبان نگه دارید.", "Keep invoices, receipts, cheques and messages in order, with a backup."),
   ("اگر قرارداد شرط داوری دارد، مسیر داوری را بررسی کنید.", "If the contract has an arbitration clause, look at the arbitration route.")]),
]


def emergency():
    pick = "".join(f'<a href="#{k}">{t(fa, en)}</a>' for k, fa, en, *_ in CASES)
    cases = []
    for k, fa, en, nums, rel, steps in CASES:
        lst = "".join(f"<li>{t(a, b)}</li>" for a, b in steps)
        relh = "".join(f"<li>{topic_link(BY_ID[i])}</li>" for i in rel)
        cases.append(f'<section class="gd-sec em-case" id="{k}"><h2>{t(fa, en)}</h2>{numbers_html(nums) if nums else ""}'
                     f'<div class="gd-body"><ol>{lst}</ol></div><p class="gd-grp">{t("راهنماهای این موضوع", "Guides on this")}</p><ul class="gd-list">{relh}</ul></section>')
    body = f"""
    <div class="gd">
      <p class="gd-draft">{DRAFT}</p>
      <section class="gd-hero">
        {crumbs(("guides.html", "راهنمای زندگی و کسب‌وکار", "Life & Business Guides"), (None, "اتفاقی افتاده", "Something happened"))}
        <h1>{t("اتفاقی افتاده؛ چه کار کنم؟", "Something happened: what do I do?")}</h1>
        <div class="em-first"><b>{t("اول جان و امنیت.", "Life and safety first.")}</b>
          <p>{t("در خطر فوری، اول تماس بگیرید و بعد بخوانید: پلیس ۱۱۰، اورژانس ۱۱۵، آتش‌نشانی ۱۲۵.", "In immediate danger, call first and read later: police 110, ambulance 115, fire 125.")}</p></div>
        <div class="em-pick">{pick}</div>
      </section>
      {"".join(cases)}
      <section class="gd-sec"><h2>{t("همه‌ی شماره‌ها", "All numbers")}</h2>{numbers_html(list(NUMBERS))}</section>
      <p class="gd-note">{t("گزارش پلیس مدرک مهمی است، اما نداشتنش همیشه به معنای از دست رفتن حق نیست. تماس با ۱۱۰ جای ثبت رسمی شکایت، اعلام خسارت به بیمه یا رعایت مهلت قانونی را نمی‌گیرد.", "A police report is important evidence, but not having one does not always mean losing your rights. Calling 110 does not replace filing a formal complaint, claiming from insurance or meeting a legal deadline.")}</p>
      <p class="gd-note">{DISCLAIMER}</p>
      <button class="em-exit" type="button" onclick="location.replace('https://www.google.com/')">{t("خروج سریع", "Quick exit")}</button>
    </div>"""
    return F.shell("guides-emergency.html", "اتفاقی افتاده؛ چه کار کنم؟ | دیتومان", "Something happened: what do I do? | Ditoman",
                   "اقدام‌های فوری و شماره‌های ضروری برای سرقت، تصادف، درگیری، تهدید، خسارت ملکی، کلاهبرداری و اختلاف کسب‌وکار در ایران.", CSS + body, active="learn",
                   desc_en="First steps and emergency numbers in Iran for theft, accidents, assault, threats, property damage, fraud and business disputes.")


def guide(slug):
    g = json.loads((D / f"{slug}.json").read_text(encoding="utf-8"))
    x = BY_ID[g["topic"]]
    c = CAT[x["cat"]]
    who = {"issuer": ("صادرکننده", "Issuer"), "receiver": ("گیرنده", "Receiver"), "both": ("هر دو", "Both")}
    L = lambda items: "".join(f"<li>{t(i['fa'], i['en'])}</li>" for i in items)
    steps = "".join(f'<li><span class="gd-who">{t(*who[s["who"]])}</span>{t(s["fa"], s["en"])}</li>' for s in g["steps"])
    check = "".join(f'<li><label><input type="checkbox" />{t(i["fa"], i["en"])}</label></li>' for i in g["documents"])
    faq = "".join(f'<details><summary>{t(f["q"]["fa"], f["q"]["en"])}</summary><p>{t(f["a"]["fa"], f["a"]["en"])}</p></details>' for f in g["faq"])
    src = "".join(f'<li><a href="{s["url"]}"{"" if s["url"].endswith(".html") else " target=\"_blank\" rel=\"noopener noreferrer\""}>{t(s["fa"], s["en"])}</a></li>' for s in g["sources"])
    ag = "".join(f'<li><b>{t(AGENCIES[a]["fa"], AGENCIES[a]["en"])}</b><small>{t(g["agency_note"]["fa"], g["agency_note"]["en"])}</small><a href="{AGENCIES[a]["url"]}" target="_blank" rel="noopener noreferrer">{AGENCIES[a]["url"].split("//")[1].rstrip("/")}</a></li>' for a in g["agencies"])
    rel = "".join(f"<li>{topic_link(BY_ID[i])}</li>" for i in g["related"])
    hist = "".join(f'<li>{t(F.day(h["date"]) + " ۲۰۲۶", h["date"])}: {t(h["fa"], h["en"])}</li>' for h in g["history"])
    sec = [("short", "پاسخ کوتاه", "Short answer"), ("steps", "مراحل", "Steps"), ("docs", "مدارک", "Documents"), ("mistakes", "اشتباه‌های رایج", "Common mistakes"),
           ("problem", "اگر کار پیش نرفت", "If it goes wrong"), ("faq", "پرسش‌های رایج", "Questions"), ("sources", "منابع", "Sources")]
    toc = "".join(f'<a href="#{k}">{t(fa, en)}</a>' for k, fa, en in sec[1:])
    body = f"""
    <div class="gd">
      <p class="gd-draft">{t("پیش‌نویس: این راهنما هنوز بازبینی حقوقی نشده و منتشر نمی‌شود.", "Draft: this guide has not had its legal review and is not published.")}</p>
      <section class="gd-hero">
        {crumbs(("guides.html", "راهنمای زندگی و کسب‌وکار", "Life & Business Guides"), (pg(c), c["fa"], c["en"]))}
        <span class="gd-kick">{t(c["fa"], c["en"])}</span>
        <h1>{t(g["title"]["fa"], g["title"]["en"])}</h1>
        <div class="gd-meta"><span><b>{t("آخرین بررسی منابع", "Sources last checked")}:</b> {t(F.day(g["checked"]) + " ۲۰۲۶", g["checked"])}</span>
          <span><b>{t("وضعیت", "Status")}:</b> {t(g["review"]["fa"], g["review"]["en"])}</span><span><b>{t("محدوده", "Where")}:</b> {t("ایران", "Iran")}</span></div>
        <div class="gd-short" id="short">{t(g["short"]["fa"], g["short"]["en"])}</div>
        <nav class="gd-toc">{toc}</nav>
        <div class="gd-act"><button class="btn-ghost" type="button" onclick="window.print()">{t("چاپ یا ذخیره به PDF", "Print or save as PDF")}</button></div>
      </section>
      <div class="gd-body">
        <h2>{t("برای چه کسی", "Who this is for")}</h2><p>{t(g["audience"]["fa"], g["audience"]["en"])}</p>
        <h2>{t("پیش از اقدام", "Before you start")}</h2><ul>{L(g["before"])}</ul>
        <h2 id="steps">{t("مراحل", "Steps")}</h2><ol class="gd-steps">{steps}</ol>
        <h2 id="docs">{t("مدارک و چک‌لیست", "Documents and checklist")}</h2><ul class="gd-check">{check}</ul>
        <p class="gd-fine">{t("تیک‌ها فقط روی همین صفحه‌اند و جایی ذخیره یا فرستاده نمی‌شوند.", "Ticks stay on this page only; nothing is saved or sent.")}</p>
        <h2>{t("مرجع مسئول", "Responsible body")}</h2><ul class="gd-ag">{ag}</ul>
        <h2>{t("هزینه و زمان", "Cost and time")}</h2><p>{t(g["cost"]["fa"], g["cost"]["en"])}</p><p>{t(g["time"]["fa"], g["time"]["en"])}</p>
        <h2>{t("نتیجه", "What you end up with")}</h2><p>{t(g["result"]["fa"], g["result"]["en"])}</p>
        <h2 id="mistakes">{t("اشتباه‌های رایج", "Common mistakes")}</h2><ul class="gd-warn">{L(g["mistakes"])}</ul>
        <h2 id="problem">{t("اگر کار پیش نرفت", "If it goes wrong")}</h2><p>{t(g["appeal"]["fa"], g["appeal"]["en"])}</p>
        <h2 id="faq">{t("پرسش‌های رایج", "Questions")}</h2><div class="gd-faq">{faq}</div>
        <h2 id="sources">{t("منابع", "Sources")}</h2><ul class="gd-src">{src}</ul>
        <h2>{t("تاریخچه و بازبینی", "History and review")}</h2><ul>{hist}</ul><p>{t(g["review"]["fa"], g["review"]["en"])}</p>
        <h2>{t("راهنماهای مرتبط", "Related guides")}</h2><ul class="gd-list">{rel}</ul>
      </div>
      <p class="gd-note">{DISCLAIMER}</p>
    </div>"""
    return F.shell(f"{slug}.html", f'{g["title"]["fa"]} | دیتومان', f'{g["title"]["en"]} | Ditoman', g["short"]["fa"][:155], CSS + body, active="learn", desc_en=g["short"]["en"][:155])


LEARN_START, LEARN_END = "<!-- guides:start -->", "<!-- guides:end -->"


def learn_block():
    """Two paths on learn.html: the existing lessons (unchanged) and the guides. Until the guides are verified
    (data/front.json "guides_public"), the second path leads to the published licence guide."""
    pub = json.loads((ROOT / "data" / "front.json").read_text(encoding="utf-8")).get("guides_public") if (ROOT / "data" / "front.json").exists() else False
    if pub:
        GUIDES_PATH = (f'<a class="gd-path" href="guides.html"><b>{t("راهنمای زندگی و کسب‌وکار", "Life & business guides")}</b>'
                       f'<span>{t("ملک، خودرو، چک، شکایت، مجوز، حوادث؛ قدم‌به‌قدم", "Property, cars, cheques, complaints, licences, emergencies; step by step")}</span></a>')
    else:
        GUIDES_PATH = (f'<a class="gd-path" href="navigator.html"><b>{t("ثبت شرکت و مجوزها", "Starting a business and licences")}</b>'
                       f'<span>{t("کدام نهاد، کدام مجوز، از کجا شروع کنم", "Which body, which licence, where to start")}</span></a>')
    return f"""{LEARN_START}
<section class="gd-paths" aria-label="Learning paths">
  <div class="wrap">
    <a class="gd-path" href="#topics"><b>{t("سواد مالی و کریپتو", "Money and crypto literacy")}</b><span>{t("۵۰ درس کوتاه با آزمونک", "50 short lessons with quizzes")}</span></a>
    {GUIDES_PATH}
  </div>
</section>
<style>.gd-paths{{padding:0 0 30px}}.gd-paths .wrap{{display:grid;grid-template-columns:1fr 1fr;gap:10px}}.gd-path{{display:block;padding:16px 18px;background:#fff;border:1px solid #e2d5c5;border-radius:6px;color:#090909!important;text-decoration:none}}
.gd-path:hover{{border-color:#090909}}.gd-path b{{display:block;font-weight:600;font-size:1.05rem}}.gd-path span{{display:block;color:#5c5248;font-size:.9rem;margin-top:2px}}
@media (max-width:640px){{.gd-paths .wrap{{grid-template-columns:1fr}}}}</style>
{LEARN_END}"""


def put_learn():
    p = ROOT / "learn.html"
    s = fa_only.restore(p.read_text(encoding="utf-8"))
    s = re.sub(re.escape(LEARN_START) + r".*?" + re.escape(LEARN_END) + r"\n?", "", s, flags=re.S)
    i = s.find('class="page-hero"')
    j = s.find("</section>", i) + len("</section>")
    s = s[:j] + "\n" + learn_block() + "\n" + s[j:]
    p.write_text(s, encoding="utf-8")


def main():
    pages = {"guides.html": landing(), "guides-emergency.html": emergency()}
    for c in CATS:
        pages[pg(c)] = category(c)
    for x in TOPICS:
        if ready(x) and (D / f'{x["slug"].replace("guide-", "")}.json').exists():
            pages[x["slug"] + ".html"] = guide(x["slug"].replace("guide-", ""))
    names = {p.name for p in ROOT.glob("*.html")} | set(pages)
    for name, src in pages.items():
        (ROOT / name).write_text(src, encoding="utf-8")
        (ROOT / name.replace(".html", ".en.html")).write_text(E.make_en(src, name, names), encoding="utf-8")
    if "--learn" in sys.argv:   # the link from learn.html goes in only with the owner's approval
        put_learn()
        names.add("learn.html")
        src = fa_only.restore((ROOT / "learn.html").read_text(encoding="utf-8"))
        (ROOT / "learn.en.html").write_text(E.make_en(src, "learn.html", names), encoding="utf-8")
    print(f"{len(pages)} guide pages + English twins ({'live' if F.LIVE else 'draft, noindex'})")


if __name__ == "__main__":
    main()
