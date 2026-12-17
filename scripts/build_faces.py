"""Faces (چهره‌ها): the gallery faces.html, one page per person face-<slug>.html, and their English twins.

    python3 scripts/build_faces.py             # published and draft records (data/faces/*.json)
    python3 scripts/build_faces.py --samples   # also the two labelled samples, for a local preview only:
                                               # do not commit what it writes (.gitignore keeps the sample pages out)

Records and their checks: scripts/faces_data.py and data/faces/README.md.
- Gallery: same-size cards, black-and-white portrait in one frame (4:5), the name under it and the company on a
  second line. No numbers and no ranking: the cards are in alphabetical order of the page's language.
- Person page, fixed order: names in Persian and English, company (linked to its record in the companies bank),
  starting point, key numbers each with its date and source, turning point, comparison, lesson for the reader,
  sources, date of review and the line asking for corrections.
- No licensed photo: a card with the initials, in the same frame.
- The gallery is linked only from iran.html and companies.html (block between faces:start / faces:end), and only
  once at least one person is published. Menu, footer and homepage are not touched.
- The gallery stays noindex until a person is published; drafts and samples are always noindex.
Then build_en_pages.py and build_seo.py (seo.yml) write hreflang, canonical, Person structured data and the sitemap.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import build_front as F  # noqa: E402
import build_en_pages as E  # noqa: E402
import faces_data as D  # noqa: E402

t, esc, fa_num = F.t, F.esc, F.fa_num
SAMPLES = "--samples" in sys.argv
START, END = "<!-- faces:start -->", "<!-- faces:end -->"

CSS = """
.fc { max-width: 1080px; width: 100%; min-width: 0; margin: 0 auto; }
.fc-sample { background: #fff; border: 1px solid #e2d5c5; border-inline-start: 5px solid #FFD000; border-radius: 6px; padding: 10px 14px; font-size: .9rem; color: #090909; margin: 18px 0 6px; line-height: 1.8; }
.fc-hero { padding: 18px 0 6px; }
.fc-crumb { font-size: .84rem; color: #5c5248; margin-bottom: 12px; } .fc-crumb a { color: #192B78; }
.fc-kick { display: inline-block; font-size: .8rem; font-weight: 500; color: #192B78; letter-spacing: .04em; margin-bottom: 8px; }
.fc-hero h1 { font-size: clamp(1.9rem, 4.4vw, 3rem); font-weight: 800; line-height: 1.35; color: #090909; }
.fc-hero > p { color: #3b332c; font-size: 1.08rem; line-height: 1.9; margin-top: 10px; max-width: 62ch; }
/* the card (style approved 17 Dec 2026): black frame, cream panel, square black-and-white photo or initials,
   saffron rule, Persian name right-aligned with the English name and the company under it, the D mark */
.fc-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(220px, 1fr)); gap: 26px 22px; list-style: none; margin: 26px 0 0; padding: 0; }
.fc-card { container-type: inline-size; position: relative; display: flex; flex-direction: column; height: 100%; background: #090909; padding: 8px; color: #090909 !important; text-decoration: none !important; direction: rtl; }
.fc-sq { container-type: inline-size; position: relative; aspect-ratio: 1 / 1; width: 100%; overflow: hidden; background: #090909; }
.fc-sq img { display: block; width: 100%; height: 100%; object-fit: cover; filter: grayscale(1); }
.fc-sq.ini { background: #F5EBE1; }
.fc-ini { position: absolute; inset: 0; display: grid; place-items: center; color: #090909; font-family: var(--fa, "IRANYekanX Fa"), sans-serif; font-weight: 800; font-size: 34cqi; line-height: 1; }
.fc-ini.en { font-family: "Poppins", sans-serif; font-weight: 600; font-size: 28cqi; }
.fc-tag { position: absolute; top: 8px; right: 8px; z-index: 1; background: #FFD000; color: #090909; font-size: .74rem; font-weight: 700; padding: 2px 9px; border-radius: 999px; }
.fc-txt { position: relative; flex: 1; background: #F5EBE1; padding: 14px 14px 44px; text-align: right; }
.fc-card.has-ph .fc-txt { margin-top: 8px; }
.fc-rule { display: block; width: 34px; height: 3px; background: #FFD000; margin: 0 0 10px auto; }
.fc-nf { display: block; font-family: var(--fa, "IRANYekanX Fa"), sans-serif; font-weight: 800; font-size: 1.28rem; line-height: 1.45; }
.fc-ne { display: block; direction: ltr; text-align: right; font-family: "Poppins", sans-serif; font-weight: 500; font-size: .98rem; line-height: 1.45; margin-top: 2px; }
.fc-nc { display: block; color: #5c5248; font-size: .84rem; line-height: 1.6; margin-top: 4px; }
.fc-nc.en { direction: ltr; text-align: right; font-family: "Poppins", sans-serif; }
.fc-d { position: absolute; left: 12px; bottom: 12px; width: 20px; height: 25px; background: url("faces/d-mark.png") center / contain no-repeat; }
.fc-card:hover .fc-nf, .fc-card:focus-visible .fc-nf { text-decoration: underline; text-underline-offset: 5px; text-decoration-thickness: 2px; }
.fc-card:focus-visible { outline: 3px solid #192B78; outline-offset: 3px; }
.fc-port { width: 100%; background: #090909; padding: 8px; }
.fc-empty { margin-top: 26px; padding: 18px; border: 1px dashed #e2d5c5; color: #5c5248; border-radius: 6px; }
.fc-how { color: #5c5248; font-size: .92rem; line-height: 1.85; margin-top: 34px; padding-top: 14px; border-top: 1px solid #e2d5c5; max-width: 72ch; }
.fc-how a, .fc-end a, .fc-src a { color: #192B78; }
.fc-id { display: grid; grid-template-columns: 220px minmax(0, 1fr); gap: 28px; align-items: end; margin-top: 8px; }
.fc-id figure { margin: 0; }
.fc-id figcaption { font-size: .74rem; color: #5c5248; margin-top: 6px; line-height: 1.6; }
.fc-id h1 { margin: 0; }
.fc-alt { font-size: 1.15rem; color: #3b332c; margin-top: 2px; }
.fc-co { margin-top: 14px; font-size: 1rem; line-height: 1.8; }
.fc-co a { color: #192B78; font-weight: 700; }
.fc-lede { color: #3b332c; font-size: 1.05rem; line-height: 1.9; margin-top: 10px; }
.fc-sec { margin-top: 40px; max-width: 760px; }
.fc-sec > h2 { font-size: 1.3rem; font-weight: 700; color: #090909; border-top: 2px solid #090909; padding-top: 12px; margin-bottom: 12px; }
.fc-sec p { line-height: 1.95; margin: 0; }
.fc-x { font-style: normal; }
.fc-when { display: inline-block; font-weight: 700; color: #192B78; margin-inline-end: 8px; }
sup.fc-ref { font-size: .72em; margin-inline-start: 2px; } sup.fc-ref a { color: #192B78; padding: 0 1px; }
.fc-nums { list-style: none; margin: 0; padding: 0; display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 0 24px; }
.fc-nums li { padding: 14px 0; border-bottom: 1px solid #e2d5c5; }
.fc-nums .v { display: block; font-size: 1.6rem; font-weight: 800; line-height: 1.35; color: #090909; }
.fc-nums .l { display: block; font-weight: 500; }
.fc-nums .m { display: block; font-size: .82rem; color: #5c5248; margin-top: 2px; }
.fc-lesson { background: #fff; border: 1px solid #e2d5c5; border-inline-start: 5px solid #239F40; padding: 14px 16px; border-radius: 6px; }
.fc-src { margin: 0; padding-inline-start: 1.4em; line-height: 1.9; font-size: .94rem; }
.fc-src li { padding: 3px 0; }
.fc-src span { color: #5c5248; font-size: .86rem; }
.fc-end { margin-top: 30px; padding-top: 14px; border-top: 1px solid #e2d5c5; color: #5c5248; font-size: .92rem; line-height: 1.9; max-width: 760px; }
@media (max-width: 560px) {
  .fc-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 24px 14px; }
  .fc-card b { font-size: .95rem; }
  .fc-id { grid-template-columns: 120px minmax(0, 1fr); gap: 16px; align-items: start; }
  .fc-alt { font-size: 1rem; }
}
"""

UI = {
    "faces": ("چهره‌ها", "Faces"),
    "nav": ("ایران نویگیتر", "Iran Navigator"),
    "companies": ("شرکت‌های ایرانی", "Iranian companies"),
    "start": ("نقطه‌ی شروع", "Starting point"),
    "numbers": ("عددهای کلیدی", "Key numbers"),
    "turn": ("نقطه‌ی عطف", "Turning point"),
    "compare": ("مقایسه", "Comparison"),
    "lesson": ("درس برای خواننده", "The lesson for the reader"),
    "sources": ("منابع", "Sources"),
    "sample": ("نمونه", "Sample"),
}


SEP = '<i class="fc-x"> · </i>'   # shared text sits in its own element: lang.js treats loose text beside a Persian span as English


def tt(key):
    return t(*UI[key])


def tx(obj):
    return t(esc(obj["fa"]), esc(obj["en"]))


def refs(ids):
    return '<sup class="fc-ref">' + "".join(f'<a href="#src{i}">{t("[" + fa_num(str(i)) + "]", f"[{i}]")}</a>' for i in ids) + "</sup>"


def square(p, lang=None, eager=False):
    """The square: black-and-white photo cut to head and shoulders, or the initials on cream."""
    tag = f'<span class="fc-tag">{tt("sample")}</span>' if p["status"] == "sample" else ""
    img = D.card_image(p)
    if img:
        load = ' fetchpriority="high"' if eager else ' loading="lazy"'
        return (f'<div class="fc-sq">{tag}<img src="{img}" alt="{esc(p["name"]["fa"])} / {esc(p["name"]["en"])}"'
                f' width="800" height="800"{load} /></div>')
    ini = p["initials"]
    if lang is None:   # the person page: both, the site shows the one of the page's language
        inner = f'<span class="i-fa" lang="fa">{esc(ini["fa"])}</span><span class="i-en" lang="en">{esc(ini["en"])}</span>'
    else:
        inner = esc(ini[lang])
    return (f'<div class="fc-sq ini">{tag}<span class="fc-ini{" en" if lang == "en" else ""}" aria-hidden="true">'
            f'{inner}</span></div>')


def card(p, lang):
    """A gallery card. No lang attributes inside: lang.js and the site's language CSS would hide one of the names."""
    co = p["company"]["name"][lang]
    return (f'<a class="fc-card{" has-ph" if D.card_image(p) else ""}" href="{D.page_of(p)}">{square(p, lang)}'
            f'<div class="fc-txt"><i class="fc-rule" aria-hidden="true"></i>'
            f'<b class="fc-nf" dir="rtl">{esc(p["name"]["fa"])}</b>'
            f'<span class="fc-ne" dir="ltr">{esc(p["name"]["en"])}</span>'
            f'<small class="fc-nc{" en" if lang == "en" else ""}">{esc(co)}</small>'
            f'<i class="fc-d" aria-hidden="true"></i></div></a>')


D_MARK = "faces/d-mark.png"


def d_mark():
    """The site's D (brand/logo/ditoman-d-on-light.png) as a transparent black mark for the cards."""
    out = ROOT / D_MARK
    if out.exists():
        return
    from PIL import Image, ImageOps
    with Image.open(ROOT / "brand/logo/ditoman-d-on-light.png") as im:
        ink = ImageOps.invert(im.convert("L"))
        ink = ink.crop(ink.point(lambda v: 255 if v > 40 else 0).getbbox())
    ink = ink.resize((round(ink.width * 160 / ink.height), 160), Image.LANCZOS)
    mark = Image.new("RGBA", ink.size, (9, 9, 9, 0))
    mark.putalpha(ink)
    out.parent.mkdir(parents=True, exist_ok=True)
    mark.save(out, optimize=True)


def make_images(p):
    """Square black-and-white portrait (head and shoulders, cut around the focal point) and a text-free share picture."""
    if not p.get("photo"):
        return
    from PIL import Image, ImageOps
    src = ROOT / p["photo"]["file"]
    out = ROOT / "faces" / p["slug"]
    out.mkdir(parents=True, exist_ok=True)
    fx, fy = (float(v.rstrip("%")) / 100 for v in (p["photo"].get("focal") or "50% 35%").split())
    with Image.open(src) as im:
        im = ImageOps.exif_transpose(im).convert("L")
        w, h = im.size
        side = min(w, h)
        x = min(max(round(fx * w - side / 2), 0), w - side)
        y = min(max(round(fy * h - side / 2), 0), h - side)
        bw = im.crop((x, y, x + side, y + side)).resize((800, 800), Image.LANCZOS)
    bw.convert("RGB").save(out / "bw-800.webp", quality=82, method=6)
    og = Image.new("RGB", (1200, 630), (9, 9, 9))
    og.paste(bw.resize((630, 630), Image.LANCZOS).convert("RGB"), (1200 - 630 - 60, 0))
    og.save(out / "og.jpg", quality=84, optimize=True, progressive=True)


def sample_note():
    return (f'<p class="fc-sample">{t("<b>نمونه‌ی ساختگی.</b> این شخص، شرکت، عددها و منابع واقعی نیستند و فقط برای آزمون قالب ساخته شده‌اند. این صفحه منتشر نمی‌شود.", "<b>Fictional sample.</b> This person, company, figures and sources are not real; they exist only to test the template. This page is not published.")}</p>')


def crumb(*items):
    parts = [f'<a href="{href}">{label}</a>' if href else f"<span>{label}</span>" for label, href in items]
    return f'<nav class="fc-crumb" aria-label="breadcrumb">{" › ".join(parts)}</nav>'


def gallery(people):
    shown = [p for p in people if p["status"] in ("published", "sample")]
    def grid(lang):
        cards = "".join(
            f'<li>{card(p, lang)}</li>'
            for p in sorted(shown, key=lambda p: p["name"][lang]))
        return f'<ul class="fc-grid i-{lang}" lang="{lang}">{cards}</ul>'
    listing = (grid("fa") + grid("en")) if shown else (
        f'<p class="fc-empty">{t("نخستین چهره‌ها پس از بررسی منابع اضافه می‌شوند.", "The first faces will be added once their sources are checked.")}</p>')
    note = sample_note() if any(p["status"] == "sample" for p in shown) else ""
    return (f'<style>{CSS}</style><div class="fc">{note}'
            f'<div class="fc-hero">{crumb((tt("nav"), "iran.html"), (tt("faces"), ""))}'
            f'<span class="fc-kick">{tt("nav")}</span>'
            f'<h1>{tt("faces")}</h1>'
            f'<p>{t("آدم‌هایی که پشت شرکت‌های ایرانی ایستاده‌اند: از کجا شروع کردند، کجا مسیرشان عوض شد و چه درسی برای ما دارند؛ هر عدد با تاریخ و منبع.", "The people behind Iranian companies: where they started, where their path turned and what they can teach us; every figure with its date and source.")}</p></div>'
            f'{listing}'
            f'<p class="fc-how">{t("ترتیب کارت‌ها الفبایی است و رتبه‌بندی نیست. هر نفر یک صفحه دارد که به پرونده‌ی شرکتش در <a href=\"companies.html\">بانک شرکت‌ها</a> پیوند می‌دهد. وقتی عکس آزاد و مجاز در دست نیست، کارت حروف اول نام را نشان می‌دهد.", "Cards are in alphabetical order, not a ranking. Each person has a page linked to their company record in the <a href=\"companies.html\">companies bank</a>. Where no free, licensed photo is available, the card shows the initials.")}</p>'
            f'</div>')


def person(p):
    c, ph = p["company"], p.get("photo")
    credit = ""
    if ph:
        lic = esc(ph["licence"])
        if ph.get("licence_url"):
            lic = f'<a href="{esc(ph["licence_url"])}" target="_blank" rel="noopener noreferrer">{lic}</a>'
        src = f'{SEP}<a href="{esc(ph["source"])}" target="_blank" rel="noopener noreferrer">{t("منبع", "Source")}</a>' if ph.get("source") else ""
        credit = f'<figcaption>{t("عکس: ", "Photo: ")}<span class="fc-x">{esc(ph["author"])}</span>{SEP}<span class="fc-x">{lic}</span>{src}</figcaption>'
    nums = "".join(
        f'<li><span class="v">{tx(n["value"])}</span><span class="l">{tx(n["label"])}</span>'
        f'<span class="m">{t("تاریخ: ", "Date: ")}{tx(n["date"])}{SEP}{t("منبع", "Source")}{refs(n["src"])}</span></li>'
        for n in p["numbers"])
    sources = "".join(
        f'<li id="src{s["id"]}"><a href="{esc(s["url"])}" target="_blank" rel="noopener noreferrer nofollow">'
        f'{t(esc(s["title"]), esc(s.get("title_en") or s["title"]))}</a> <span>· {esc(s["publisher"])} · {esc(s["date"])}</span></li>'
        for s in p["sources"])
    tp = p["turning_point"]
    note = sample_note() if p["status"] == "sample" else ""
    return (f'<style>{CSS}</style><div class="fc">{note}'
            f'<div class="fc-hero">{crumb((tt("nav"), "iran.html"), (tt("faces"), D.GALLERY), (tx(p["name"]), ""))}'
            f'<span class="fc-kick">{tt("faces")}</span>'
            f'<div class="fc-id"><figure><div class="fc-port">{square(p, eager=True)}</div>{credit}</figure><div>'
            f'<h1>{tx(p["name"])}</h1>'
            f'<p class="fc-alt"><span class="i-fa" lang="fa"><bdi dir="ltr">{esc(p["name"]["en"])}</bdi></span><span class="i-en" lang="en"><bdi dir="rtl">{esc(p["name"]["fa"])}</bdi></span></p>'
            f'<p class="fc-co">{tx(c["role"])}{SEP}<a href="{D.company_href(p)}">{tx(c["name"])}</a></p>'
            f'<p class="fc-lede">{tx(p["summary"])}</p></div></div></div>'
            f'<section class="fc-sec"><h2>{tt("start")}</h2><p>{tx(p["start"]["text"])}{refs(p["start"]["src"])}</p></section>'
            f'<section class="fc-sec"><h2>{tt("numbers")}</h2><ul class="fc-nums">{nums}</ul></section>'
            f'<section class="fc-sec"><h2>{tt("turn")}</h2><p><span class="fc-when">{tx(tp["when"])}</span>{tx(tp["text"])}{refs(tp["src"])}</p></section>'
            f'<section class="fc-sec"><h2>{tt("compare")}</h2><p>{tx(p["comparison"]["text"])}{refs(p["comparison"]["src"])}</p></section>'
            f'<section class="fc-sec"><h2>{tt("lesson")}</h2><p class="fc-lesson">{tx(p["lesson"])}</p></section>'
            f'<section class="fc-sec"><h2>{tt("sources")}</h2><ol class="fc-src">{sources}</ol></section>'
            f'<p class="fc-end">{t("تاریخ بررسی: ", "Reviewed on: ")}{tx(p["reviewed"])}<br />'
            f'<a href="contact.html">{t("اگر اصلاحی دارید بنویسید", "If you have a correction, write to us")}</a></p>'
            f'</div>')


def write(name, title_fa, title_en, desc_fa, desc_en, body, live, og=None):
    F.LIVE = live
    src = F.shell(name, esc(title_fa), title_en, desc_fa, body, active="iran", desc_en=desc_en)
    if not live and 'name="robots"' not in src:
        src = src.replace("</head>", '<meta name="robots" content="noindex, nofollow" />\n</head>', 1)
    if og:
        src = re.sub(r'(<meta (?:property="og:image"|name="twitter:image") content=")[^"]*"', rf'\g<1>{D.BASE}{og}"', src)
    return src


# the same band as the Iran Services link (build_services.py), so the two read as one family
LINK_CSS = ('.fc-link{max-width:1180px;margin:26px auto;padding:0 20px}.fc-link>a.fc-lk{display:block;background:#fff;border:1px solid #e2d5c5;'
            'border-inline-start:5px solid #192B78;border-radius:6px;padding:16px 18px;color:#090909!important;text-decoration:none}'
            '.fc-link>a.fc-lk:hover{border-color:#090909}.fc-link b{display:block;font-weight:700;font-size:1.12rem}'
            '.fc-link small{display:block;color:#5c5248;font-size:.92rem;margin-top:3px;line-height:1.8}')


def link_block():
    return (f'{START}<section class="fc-link" aria-label="Faces"><style>{LINK_CSS}</style><a class="fc-lk" href="{D.GALLERY}">'
            f'<b>{tt("faces")} <span aria-hidden="true">{t("←", "→")}</span></b>'
            f'<small>{t("آدم‌های پشت شرکت‌های ایرانی: نقطه‌ی شروع، نقطه‌ی عطف و درسی که برای ما دارند؛ با تاریخ و منبع هر عدد.", "The people behind Iranian companies: where they started, the turning point and the lesson; every figure dated and sourced.")}</small></a></section>{END}')


def link_if_published():
    """For build_iran.py (iran_gateway.top) and build_companies.py: the band, once someone is published."""
    return link_block() if D.published() else ""


def put_block(name, anchor_re, show):
    p = ROOT / name
    if not p.exists():
        return False
    s = p.read_text(encoding="utf-8")
    new = re.sub(re.escape(START) + r".*?" + re.escape(END) + r"\n?", "", s, flags=re.S)
    if show:
        m = re.search(anchor_re, new, re.S)
        if not m:
            print(f"no anchor in {name}")
            return False
        new = new[:m.start()] + link_block() + "\n" + new[m.start():]
    if new != s:
        p.write_text(new, encoding="utf-8")
    return show




def main():
    people = D.load(samples=SAMPLES)
    if SAMPLES:
        print("--samples: preview build; do not commit faces.html or iran/companies changes from this run")
    names = {p.name for p in ROOT.glob("*.html")} | {D.GALLERY} | {D.page_of(p) for p in people}
    pub = [p for p in people if p["status"] == "published"]
    out, titles_en = [], {}
    d_mark()
    for p in people:
        make_images(p)
        name = D.page_of(p)
        title_fa = f'{p["name"]["fa"]}، {p["company"]["name"]["fa"]} | چهره‌ها | دیتومان'
        title_en = f'{p["name"]["en"]}, {p["company"]["name"]["en"]} | Faces | Ditoman'
        src = write(name, title_fa, title_en, p["summary"]["fa"], p["summary"]["en"], person(p),
                    p["status"] == "published", D.og_image(p))
        out.append((name, src))
        titles_en[name] = title_en
    live_gallery = bool(pub) and not SAMPLES
    titles_en[D.GALLERY] = "Faces: the people behind Iranian companies | Ditoman"
    out.append((D.GALLERY, write(D.GALLERY, "چهره‌ها؛ آدم‌های پشت شرکت‌های ایرانی | دیتومان",
                                 "Faces: the people behind Iranian companies | Ditoman",
                                 "آدم‌های پشت شرکت‌های ایرانی: نقطه‌ی شروع، عددهای کلیدی با تاریخ و منبع، نقطه‌ی عطف و درسی که برای ما دارند.",
                                 "The people behind Iranian companies: starting point, key figures with date and source, turning point and the lesson.",
                                 gallery(people), live_gallery)))
    for name, src in out:
        E.META.setdefault(name, {})["en"] = {"title": titles_en[name], "desc": ""}   # make_en otherwise shortens it
        src = E.put_hreflang(src, name)
        (ROOT / name).write_text(src, encoding="utf-8")
        (ROOT / E.en_name(name)).write_text(E.make_en(src, name, names), encoding="utf-8")
    import nav_v2   # navigation v2 on these pages now (build_lang_pages.py also does it for every page later in seo.yml)
    nav_v2.run([ROOT / n for name, _ in out for n in (name, E.en_name(name))])
    show = bool(pub) or SAMPLES
    done = [n for n, a in (("iran.html", r'<section class="ng-sec" id="compare">'),
                           ("companies.html", r'<section class="k-start" id="start">')) if put_block(n, a, show)]
    print(f"{len(people)} people ({len(pub)} published); wrote {len(out)} pages + English twins; "
          f"gallery {'indexed' if live_gallery else 'noindex'}; link blocks: {', '.join(done) or 'none (nothing published)'}")


if __name__ == "__main__":
    main()
