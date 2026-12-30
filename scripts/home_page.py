"""The body of the Persian and English home pages, in the layout the manager chose on 28 December 2026 (phone picture, 22:54):
four entries, lead report, three tabs, finance tools, Lights On, Inside Iran, learning and books, other sections, TMN; then the channels and the full five-column footer.
Only the presentation lives here: stories, prices, companies, lessons and books come from build_front.py (F), which calls body().
Styles: home.css."""

import datetime
import json
import re

# Keep the destination and the licence together. The images are resized WebP versions, cropped in CSS; credits: photo-credits.html
ACCESS = (
    ("lights-on", "lights-on.html", "entry-steel-bars", ("چراغ روشن", "Lights On"), ("آن‌چه ایرانی‌ها می‌سازند", "What Iranians build"), ("ببینید", "See"), ("شمش‌های گداخته در فولاد خوزستان", "Glowing steel billets at Khouzestan Steel"), "Qming", "https://commons.wikimedia.org/wiki/File:KSC05.jpg", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0/"),
    ("companies", "companies.html", "entry-exchange", ("بانک شرکت‌ها", "Companies"), ("شرکت‌ها و صنایع ایران", "Firms and industries"), ("پیدا کنید", "Find"), ("ساختمان بورس تهران", "The Tehran Stock Exchange building"), "GTVM92", "https://commons.wikimedia.org/wiki/File:Tehran_Stock_Exchange_new_building_8261.jpg", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0/"),
    ("ditoman-scale", "prices.html#profit", "entry-calculator", ("ترازوی دیتومان", "Ditoman Scale"), ("سود و زیان واقعی", "Real gain or loss"), ("حساب کنید", "Calculate"), ("دکمه‌های یک ماشین‌حساب از نزدیک", "Close-up of calculator keys"), "striegel", "https://commons.wikimedia.org/wiki/File:Macro_of_keyboard_on_HP_50g_calculator_(21203862700).jpg", "CC BY 2.0", "https://creativecommons.org/licenses/by/2.0/"),
    ("learning", "learn.html", "entry-library", ("یادگیری", "Learning"), ("درس‌ها و کتاب‌ها", "Lessons and books"), ("شروع کنید", "Start"), ("کتابخانه‌ی ایران‌مال در تهران", "The Iran Mall library in Tehran"), "ZarlokX", "https://commons.wikimedia.org/wiki/File:Iran_Mall,_Téhéran_(6).jpg", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0/"),
)
TOOLS = (
    ("prices.html#profit", "ترازوی دیتومان", "Ditoman Scale", "M12 4v16M8 20h8M5 7h14M5 7l-3 7a3 3 0 0 0 6 0zM19 7l-3 7a3 3 0 0 0 6 0z"),
    ("currency-converter.html", "مبدل ارز", "Currency", "M4 8h15l-4-4M20 16H5l4 4"),
    ("gold-18k-price.html", "قیمت طلا", "Gold price", "M9 5h6l1.5 5h-9zM4 13h6l1.5 5h-9zM14 13h6l1.5 5h-9z"),
    ("loan-calculator.html", "اقساط وام", "Loan", "M3 9l9-5 9 5zM5 9v8M10 9v8M14 9v8M19 9v8M3 20h18"),
)
IRAN = (
    ("companies.html", "بانک شرکت‌ها", "Companies", "M5 20V5h8v15M13 10h6v10M3 20h18M8 9h2M8 13h2M16 14h.01M16 17h.01"),
    ("markets-atlas.html", "اطلس بازارها", "Markets atlas", "M3 6l6-2 6 2 6-2v14l-6 2-6-2-6 2zM9 4v14M15 6v14"),
    ("navigator.html", "راهنمای مجوزها", "Licence guide", "M6 3h9l4 4v14H6zM9 10h6M9 13.5h6M9 17h4"),
)
AREAS = (   # number in data/iran/navigator.json, short name, photo, and the credit of the photo
    (9, "صنعت و کسب‌وکار", "Industry", "area-industry", ("رول‌های فولاد در فولاد مبارکه‌ی اصفهان", "Steel coils at Mobarakeh Steel, Isfahan"), "Iranian engineer (Wikimedia Commons)", "https://commons.wikimedia.org/wiki/File:Foolad_Mobarakeh59.jpg", "CC BY-SA 3.0", "https://creativecommons.org/licenses/by-sa/3.0/"),
    (11, "فناوری و نوآوری", "Technology", "area-technology", ("شبکه‌ی نور تهران در شب از برج میلاد", "The lights of Tehran at night from Milad Tower"), "Toyota 1999", "https://commons.wikimedia.org/wiki/File:Milad_tower2023.jpg", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0/"),
    (4, "انرژی و آب", "Energy and water", "area-energy", ("پل و دریاچه‌ی سد کارون ۳", "The bridge and lake of the Karun-3 Dam"), "Koorosh Nozad Tehrani", "https://commons.wikimedia.org/wiki/File:Karun_3_Dam_Bridge_(31895628206).jpg", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0/"),
    (3, "منابع و معادن", "Resources", "area-resources", ("خاک و کانی‌های رنگی جزیره‌ی هرمز", "Coloured soil and minerals of Hormuz Island"), "ImanFakhri", "https://commons.wikimedia.org/wiki/File:Picture_8_-_Hormuz_Island.jpg", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0/"),
    (5, "حمل‌ونقل", "Transport", "area-transport", ("تخلیه و بارگیری در بندر شهید کلانتری چابهار", "Loading at Shahid Kalantari port, Chabahar"), "Dadkan1996", "https://commons.wikimedia.org/wiki/File:تخلیه_و_بارگیری_بندر_شهید_کلانتری.jpg", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0/"),
    (12, "فرهنگ و گردشگری", "Culture", "area-culture", ("میدان نقش جهان اصفهان از سردر قیصریه", "Naqsh-e Jahan Square, Isfahan, from the Qeysarieh gate"), "Amir Pashaei", "https://commons.wikimedia.org/wiki/File:Naqsh-e_Jahan_Square_from_the_gheisariye_Vault.jpg", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0/"),
)
# The entry and area photos: width of the file, width of its light copy (scripts/light_pictures.py), and how wide the photo is drawn
SMALL = {"entry-": (800, 480, "(max-width: 480px) 227px, (max-width: 999px) 48vw, 295px"), "area-": (600, 320, "(max-width: 699px) 144px, 190px")}
CAL = "M5 6h14v14H5zM5 10h14M9 3v5M15 3v5"
UP = "M3 17l6-6 4 4 8-8M15 7h6v6"

JS = """<script>(function(){
var b=document.querySelector('.hm-tabs');if(b){b.hidden=false;var t=[].slice.call(b.children),s=function(x){t.forEach(function(y){var on=y===x;y.setAttribute('aria-selected',on);y.tabIndex=on?0:-1;
document.getElementById(y.getAttribute('aria-controls')).hidden=!on})};t.forEach(function(x,i){x.onclick=function(){s(x)};x.onkeydown=function(e){var k=e.key;if(k!=='ArrowLeft'&&k!=='ArrowRight')return;
var d=(k==='ArrowRight')===(document.documentElement.dir==='rtl')?-1:1,n=t[(i+d+t.length)%t.length];s(n);n.focus()}});s(t[0])}
var q=document.querySelector('.hm-find input');if(q&&!/^(fa|ar)$/.test(document.documentElement.lang)){q.placeholder=q.getAttribute('data-en');q.setAttribute('aria-label',q.getAttribute('data-en-label'))}
document.querySelectorAll('.home-tile').forEach(function(a){a.addEventListener('click',function(){var l=document.documentElement.lang||'fa';try{if(window.gtag)window.gtag('event','home_card',{card:a.id,page_lang:l})}catch(e){}
try{if(window.goatcounter&&window.goatcounter.count)window.goatcounter.count({path:'home-card-'+l+'-'+a.id,title:'home-card',event:true})}catch(e){}})})})();</script>"""


def credit_rows(t, keep, esc):
    """The photos of the four entries, for photo-credits.html (the licences ask for the author's name)."""
    return "".join(
        f'<div class="pc-row"><a class="pc-img" href="index.html" tabindex="-1" aria-hidden="true"><img src="img/home/{image}.webp" alt="" loading="lazy" /></a>'
        f'<div class="pc-body"><a class="pc-title" href="index.html">{t("صفحه‌ی اول", "Home page")}</a><p>{t(subject[0] + ". برش و اصلاح رنگ.", subject[1] + ". Cropped, colours adjusted.")}</p>'
        f'<dl><div><dt>{t("عکاس یا صاحب اثر", "Author")}</dt><dd>{keep(esc(author))}</dd></div>'
        f'<div><dt>{t("مجوز", "Licence")}</dt><dd><a href="{terms}" target="_blank" rel="noopener noreferrer">{keep(licence)}</a></dd></div>'
        f'<div><dt>{t("منبع", "Source")}</dt><dd><a href="{esc(source)}" target="_blank" rel="noopener noreferrer">{keep("Pexels" if licence == "Pexels" else "Wikimedia Commons")}</a></dd></div></dl></div></div>'
        for image, subject, author, source, licence, terms in [(a[2], *a[6:]) for a in ACCESS] + [a[3:] for a in AREAS])


def body(F, items, feed, lead_pool):
    t, esc = F.t, F.esc
    icon = lambda d: F._svg_d(d)
    edition, num = getattr(F, "edition_lang", None), getattr(F, "num", str)   # another language: its own way of writing numbers
    chev = '<i class="hm-ch" aria-hidden="true"></i>'

    def head(fa, en, href=None, all_fa="همه", all_en="All"):
        more = f'<a class="hm-all" href="{href}">{t(all_fa, all_en)}{chev}</a>' if href else ""
        return f'<div class="hm-head"><h2>{t(fa, en)}</h2>{more}</div>'

    def day(x):
        ts = x.get("ts")
        if not ts:
            return F.day(x["date"])
        d = ts.astimezone(F.TEHRAN)
        return t(F.solar(d.year, d.month, d.day), f"{d.day} {F.EN_MONTH[d.month - 1]} {d.year}")

    def go(x, cls, level=3):   # one H1 on the page, H2 for the sections and the lead, H3 for the stories
        return f'<h{level} class="{cls}"><a class="dm-go" href="{esc(x["u"])}">{t(esc(x["f"]), esc(x["t"]))}</a></h{level}>'

    def row(x):
        return (f'<div class="hm-row dm-box"><span class="hm-ph">{F.cover(x, kind="row")}</span><div class="hm-tx">'
                f'<p class="hm-meta">{F.cat_label(x)}{F.kind_note(x)}</p>{go(x, "hm-t")}</div></div>')

    def alt(image, subject, lazy=False):   # what the photo shows, in the reader's own language (English pages: scripts read data-en-label)
        late = ' loading="lazy"' if lazy else ""
        big, small, sizes = next((b, w, z) for k, (b, w, z) in SMALL.items() if image.startswith(k))
        src = f'src="img/home/{image}.webp"'
        if (F.ROOT / "img" / "home" / f"{image}-{small}.webp").is_file():
            src += f' srcset="img/home/{image}-{small}.webp {small}w, img/home/{image}.webp {big}w" sizes="{sizes}"'
        return (f'<img class="i-fa" lang="fa" {src} decoding="async"{late} alt="{esc(subject[0])}">'
                f'<img class="i-en" lang="en" {src} decoding="async"{late} alt="{esc(subject[1])}">')

    # 1. the four entries
    tiles = "".join(f'<a id="{key}" class="home-tile" href="{href}">{alt(image, subject)}'
                    f'<h2 class="hm-tt">{t(*title)}</h2><small>{t(*cap)}</small><span class="home-verb">{t(*verb)}<i class="hm-ar" aria-hidden="true"></i></span></a>'
                    for key, href, image, title, cap, verb, subject, *_ in ACCESS)
    out = (f'\n    <nav id="explore" class="hm-tint" aria-labelledby="home-intro"><h1 id="home-intro">'
           f'{t("اقتصاد و صنعت ایران، به زبان ساده و با منبع", "Iran’s economy and industry, explained")}</h1><div class="home-grid">{tiles}</div></nav>')

    # 2. the lead report and the three tabs; a story appears once on the page
    shown = {x["u"] for x in lead_pool[:4]}
    rest = [x for x in feed if x["u"] not in shown]
    stories = [x for x in rest if x["k"] == "story"]
    check = [x for x in stories if x["desk"] == "check"][:3]
    lights = [x for x in stories if x["desk"] == "lights"][:3]
    used = {x["u"] for x in check + lights}
    latest = [x for x in stories if x["u"] not in used][:3]
    used |= {x["u"] for x in latest}
    if lead_pool:
        x = lead_pool[0]
        note = F.kind_note(x)
        lead = (f'<div class="ld-main hm-lead dm-box"><span class="hm-big">{F.cover(x, eager=True, kind="lead")}<span class="hm-flag">{t("گزارش منتخب", "Lead report")}{F.cat_label(x)}</span>'
                f'<span class="hm-cr">{note}{F.credit(x)}</span></span><div class="hm-ltx"><p class="hm-meta"><span>{day(x)}</span></p>'
                f'{go(x, "hm-lt", 2)}<p class="hm-dek">{t(esc(F.dek(x, "fa")), esc(F.dek(x, "en")))}</p>'
                f'<span class="hm-cta" aria-hidden="true">{t("ادامه‌ی گزارش", "Read the report")}<i class="hm-ar"></i></span></div></div>')
        tabs = [("picks", "انتخاب تحریریه", "Editors’ picks", lead_pool[1:4], 'class="ld-picks"', None),
                ("latest", "تازه‌ها", "Latest", latest, 'class="hm-pane"', "posts.html"),
                ("check", "راستی‌آزمایی", "Fact check", check, 'class="hm-pane"', "fact-check.html")]
        tabs = [z for z in tabs if z[3]]
        bar = "".join(f'<button type="button" role="tab" id="t-{k}" aria-controls="{k}" aria-selected="{"false" if i else "true"}">{t(fa, en)}</button>'
                      for i, (k, fa, en, *_) in enumerate(tabs))
        panes = "".join(f'<section {cls} id="{k}" role="tabpanel" aria-labelledby="t-{k}">{"".join(row(z) for z in xs)}'
                        + (f'<a class="hm-all hm-end" href="{u}">{t("همه‌ی " + fa if k == "latest" else "همه‌ی راستی‌آزمایی‌ها", "All")}{chev}</a>' if u else "") + '</section>'
                        for k, fa, en, xs, cls, u in tabs)
        out += (f'\n    <section class="hm-sec hm-top" aria-label="Lead" data-fs="1">{lead}'
                f'<div data-fs="2"><div class="hm-tabs" role="tablist" hidden>{bar}</div>{panes}</div></section>')

    # 3. finance tools, gold and coin
    m = json.loads((F.ROOT / "market" / "latest.json").read_text(encoding="utf-8"))["iran"]

    def price(key, fa, en):
        v = f'{m[key]["value_toman"]:,.0f}'
        return f'<div class="hm-pr"><span>{t(fa, en)}</span><b>{t(F.fa_num(v), num(v))}</b></div>'
    try:
        q = datetime.datetime.fromisoformat(m["gold18_gram"]["quoted_at"])
    except (KeyError, ValueError, TypeError):
        q = datetime.datetime.now(F.TEHRAN)
    fa_q, en_q = F.solar(q.year, q.month, q.day), f"{q.day} {F.EN_MONTH[q.month - 1]} {q.year}"
    quoted = (f'{t(fa_q, en_q)} {t("· به تومان", "· in toman")}' if edition   # two parts: the date has a rule, the unit its translation
              else t(fa_q + " · تومان", en_q + " · toman"))
    cells = "".join(f'<a href="{h}">{icon(d)}<b>{t(fa, en)}</b></a>' for h, fa, en, d in TOOLS)
    out += (f'\n    <section class="hm-sec hm-tint" id="market-tools" data-fs="3">{head("ابزارهای مالی", "Finance tools", "tools.html", "همه‌ی ابزارها", "All tools")}'
            f'<div class="hm-two"><div><div class="hm-cells hm-4">{cells}</div><div class="hm-duo"><a href="bourse.html">{icon(UP)}<b>{t("تالار بورس", "Stock exchange")}</b>{chev}</a>'
            f'<a href="calendar.html">{icon(CAL)}<b>{t("تقویم بازار", "Calendar")}</b>{chev}</a></div></div>'
            f'<div id="living"><div class="hm-box"><div class="hm-pr hm-prh"><b>{t("طلا و سکه", "Gold and coins")}</b><span>{quoted}</span></div>'
            f'{price("gold18_gram", "طلای ۱۸ عیار، هر گرم", "18k gold, gram")}{price("coin_emami", "سکه‌ی امامی", "Emami coin")}</div>'
            f'<p class="hm-cost"><b>{t("هزینه‌ی زندگی", "Cost of living")}</b><a href="rent-deposit-calculator.html">{t("رهن و اجاره", "Rent")}{chev}</a>'
            f'<a href="inflation-calculator.html">{t("قدرت خرید", "Buying power")}{chev}</a></p></div></div></section>')

    # 4. Lights On
    if lights:
        out += (f'\n    <section class="hm-sec" id="lights" data-fs="6">{head("چراغ روشن", "Lights On", "lights-on.html", "همه‌ی گزارش‌ها", "All reports")}'
                f'<div class="hm-list">{"".join(row(x) for x in lights)}</div></section>')

    # 5. Inside Iran: search, three doors, company of the day, six areas (the twelve are on iran.html)
    c = F.company_of_day()
    comp = ""
    if c:
        tag = lambda l: esc(re.split("[؛;.]", F.no_zero(c["tagline"][l], "؛" if l == "fa" else ";"))[0].strip())
        comp = (f'<a class="hm-comp" href="{c["slug"]}.html"><small>{t("شرکت امروز", "Company of the day")}</small><b>{t(esc(c["name"]["fa"]), esc(c["name"]["en"]))}</b>'
                f'<span>{t(tag("fa"), tag("en"))}</span>{chev}</a>')
    pillars = {p["n"]: p for p in json.loads((F.ROOT / "data" / "iran" / "navigator.json").read_text(encoding="utf-8"))["pillars"]}
    areas = "".join(f'<a class="hm-area" href="{pillars[n].get("href") or "iran.html#pillars"}">{alt(image, subject, True)}'
                    f'<b>{t(fa, en)}</b></a>' for n, fa, en, image, subject, *_ in AREAS)
    doors = "".join(f'<a href="{h}">{icon(d)}<b>{t(fa, en)}</b></a>' for h, fa, en, d in IRAN)
    out += f"""
    <section class="hm-sec hm-tint" id="navigator" data-fs="4">
      <div class="hm-iran"><div class="hm-hero">
        <img src="img/hero/tehran-960.webp" srcset="img/hero/tehran-960.webp 960w, img/hero/tehran-1600.webp 1600w" sizes="(max-width: 1200px) 100vw, 1200px" width="1600" height="405" alt="" loading="lazy" decoding="async">
        <h2>{t("درون ایران", "Inside Iran")}</h2><p>{t("ایران را با داده بشناسیم", "Know Iran through data")}</p>
        <a class="hm-herocr" href="https://commons.wikimedia.org/wiki/File:Tehran_in_a_clean_day.jpg" target="_blank" rel="noopener noreferrer">{t("عکس:", "Photo:")} <span translate="no"><!--i18n:keep-->Amir Pashaei, CC BY-SA 4.0<!--/i18n:keep--></span></a></div>
        <form class="hm-find" action="companies.html" method="get" role="search">{icon("M11 4a7 7 0 1 0 0 14a7 7 0 1 0 0-14M16.2 16.2L21 21")}
          <input type="search" name="q" data-fa="نام شرکت، صنعت یا محصول" data-en="Company, industry or product" placeholder="نام شرکت، صنعت یا محصول" aria-label="جست‌وجوی شرکت‌ها" data-en-label="Search companies" />
          <button type="submit">{t("جست‌وجو", "Search")}</button></form>
        <div class="hm-cells hm-3">{doors}</div>{comp}</div>
      <div data-fs="5">{head("حوزه‌های ایران", "Iran by topic", "iran.html", "همه‌ی حوزه‌ها", "All topics")}<div class="hm-areas">{areas}</div></div>
    </section>"""

    # 6. learning and books
    lesson = next((x for x in items if x["k"] == "lesson"), None)
    blocks = ""
    if lesson:
        blocks += (f'<div>{head("یادگیری", "Learn", "learn.html", "همه‌ی درس‌ها", "All lessons")}<div class="hm-row hm-lesson dm-box"><span class="hm-ph">{F.cover(lesson, kind="std")}</span>'
                   f'<div class="hm-tx"><p class="hm-meta">{t("درس امروز", "Lesson of the day")}</p>{go(lesson, "hm-t")}'
                   f'<span class="hm-cta" aria-hidden="true">{t("شروع درس", "Start the lesson")}<i class="hm-ar"></i></span></div></div></div>')
    import sys
    sys.path.insert(0, str(F.ROOT / "scripts" / "books"))
    import common as books_common
    shelf = ""
    kept = getattr(F, "kept", str)   # language editions: the books are read in English, so their titles stay so
    short = lambda s: esc(kept(re.split("[؛:]", s)[0].strip()))
    for b in books_common.recent(12):
        image = f'assets/books/web/{b["slug"]}.webp'
        if shelf.count("<a ") < 3 and (F.ROOT / image).is_file():
            shelf += f'<a href="{b["slug"]}.html"><span><img loading="lazy" decoding="async" src="{image}" width="120" height="184" alt=""></span><b>{t(short(b["en"] if kept is not str else b["fa"]), short(b["en"]))}</b></a>'
    if shelf:
        blocks += f'<div>{head("خلاصه‌ی کتاب‌ها", "Book summaries", "books.html", "کتابخانه", "Library")}<div class="hm-shelf">{shelf}</div></div>'
    if blocks:
        out += f'\n    <section class="hm-sec hm-two hm-learn" id="learn" data-fs="9">{blocks}</section>'

    # 7. one report from each of the other sections
    by = {x["u"]: x for x in feed}
    housing = {u for h in F.HOUSING_CATS for u in h[5]}
    pools = ([x for x in stories if x["desk"] == "technology"], [x for x in stories if "اقتصاد" in F.cat_label(x)], [by[u] for u in F.AUTO_STORIES if u in by],
             [x for x in stories if x["u"] in housing], [by[u] for u in F.TOPICS["culture"]["stories"] if u in by], [by[u] for u in F.TOPICS["health"]["stories"] if u in by])
    if edition:   # few reports exist in these languages: the newest ones left, whatever their section
        pools = [stories] * 6
    other = []
    for p in pools:
        x = next((x for x in p if x["u"] not in used and x["u"] not in shown), None)
        if x:
            other.append(x)
            used.add(x["u"])
    if other:
        out += (f'\n    <section class="hm-sec" id="more" data-fs="8">{head("از دیگر بخش‌ها", "From other sections", "posts.html", "همه‌ی مطالب", "All stories")}'
                f'<div class="hm-list">{"".join(row(x) for x in other)}</div></section>')

    # 8. the token, kept apart from the newsroom; the channels (join-bar.js) and the full footer follow
    out += f"""
    <section class="hm-tmn" id="tmn" aria-labelledby="tmn-title"><img src="img/home/tmn.webp" width="82" height="82" loading="lazy" alt="">
      <h2 id="tmn-title">{t("توکن دیتومان", "Ditoman token")} <bdi>TMN</bdi></h2>
      <p>{t("با نقش توکن در طرح پاداش آموزش آشنا شوید.", "See the token’s role in learning rewards.")}</p>
      <div><a href="tmn.html">{t("معرفی توکن", "About the token" if edition else "About")}</a><a href="learn-earn.html">{t("طرح پاداش آموزش", "Learn and earn")}</a><a class="i-fa" lang="fa" href="whitepaper-v5-fa.pdf">وایت‌پیپر</a><a class="i-en" lang="en" href="whitepaper-v5.pdf">Whitepaper</a></div>
      <small>{t("توکن از تحریریه مستقل است. این معرفی توصیه به خرید نیست.", "The token is separate from editorial coverage. This is not a recommendation to buy.")}</small></section>"""
    return out + JS
