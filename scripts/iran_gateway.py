"""Iran Navigator gateway: the sections at the top of iran.html (stage 1).

Data lives in data/iran/navigator.json: areas in groups, each with a licensed photo (no numbers or fixed count on the page: 3 Dec 2026),
the "Iran at a glance" indicators (value, unit, year, source), and the latest updates.
Texts are Persian and English here; the other eight languages come from the site's usual
dictionaries (data/i18n/src). Names of photographers and licences sit inside
<!--i18n:keep--> markers so the page builders leave them as they are.
"""
import html
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
NAV = json.loads((ROOT / "data" / "iran" / "navigator.json").read_text(encoding="utf-8"))
_FA = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")

UI = {
    "kicker": {"fa": "IRAN NAVIGATOR", "en": "IRAN NAVIGATOR"},
    "jump_glance": {"fa": "ایران در یک نگاه", "en": "Iran at a glance"},
    "jump_pillars": {"fa": "حوزه‌ها", "en": "Areas"},
    "jump_bank": {"fa": "بانک شرکت‌ها", "en": "Company database"},
    "jump_search": {"fa": "جست‌وجو", "en": "Search"},
    "glance_title": {"fa": "ایران در یک نگاه", "en": "Iran at a glance"},
    "glance_lead": {"fa": "هر عدد سال و منبع دارد. جایی که منابع با هم فرق دارند، هر دو عدد آمده است.",
                    "en": "Every number carries its year and source. Where sources differ, both figures are shown."},
    "source": {"fa": "منبع", "en": "Source"},
    "map_title": {"fa": "نقشه‌ی استان‌های ایران", "en": "Map of Iran's provinces"},
    "map_text": {"fa": "نقشه‌ی ۳۱ استان با لایه‌های اطلاعاتی در حال ساخت است. تا آن زمان، پراکندگی جمعیت را در گزارش زیر ببینید.",
                 "en": "A map of the 31 provinces with data layers is being built. Until then, see how the population is spread in the report below."},
    "map_layers": {"fa": "لایه‌های آینده", "en": "Layers to come"},
    "map_link": {"fa": "نقشه‌ی جمعیت ایران", "en": "Iran's population map"},
    "soon": {"fa": "به‌زودی", "en": "Coming soon"},
    "pillars_title": {"fa": "حوزه‌های شناخت ایران", "en": "Areas for understanding Iran"},
    "pillars_lead": {"fa": "حوزه‌ها بر اساس موضوع کنار هم آمده‌اند؛ ترتیبشان فقط برای پیدا کردن راحت‌تر است، نه رتبه‌بندی. حوزه‌هایی که صفحه‌ی کامل دارند باز می‌شوند؛ بقیه فعلاً به گزارش مرتبط می‌روند.",
                     "en": "Areas are grouped by subject; the order is only there to make them easy to find, not a ranking. Areas with a full page open directly; the others lead to a related report for now."},
    "enter": {"fa": "ورود به این حوزه", "en": "Open this area"},
    "related": {"fa": "گزارش مرتبط", "en": "Related report"},
    "photo": {"fa": "عکس", "en": "Photo"},
    "compare_title": {"fa": "ایران در مقایسه با جهان", "en": "Iran compared with the world"},
    "compare_text": {"fa": "مقایسه‌ی شاخص‌های ایران با کشورهای منطقه و جهان با آماده شدن داده‌ها اضافه می‌شود. اولین نمونه: برق ایران در کنار ۱۵ همسایه.",
                     "en": "Comparisons of Iran with its region and the world will be added as the data is prepared. A first example: Iran's electricity next to 15 neighbours."},
    "compare_link": {"fa": "صد سال برق در ایران", "en": "A century of electricity in Iran"},
    "updates_title": {"fa": "آخرین به‌روزرسانی‌ها", "en": "Latest updates"},
    "pillar": {"fa": "حوزه", "en": "Area"},
    "search_title": {"fa": "جست‌وجو در ایران نویگیتر", "en": "Search Iran Navigator"},
    "search_ph": {"fa": "نام شرکت، صنعت یا موضوع", "en": "Company, industry or topic"},
    "search_btn": {"fa": "جست‌وجو", "en": "Search"},
    "search_filters": {"fa": "فیلترهای آینده", "en": "Filters to come"},
    "f_province": {"fa": "استان", "en": "Province"},
    "f_industry": {"fa": "صنعت", "en": "Industry"},
    "f_infra": {"fa": "نوع زیرساخت", "en": "Type of infrastructure"},
    "f_year": {"fa": "سال", "en": "Year"},
    "bank_title": {"fa": "بانک شرکت‌ها", "en": "Company database"},
    "bank_text": {"fa": "فهرست ۷۷۳ شرکت بورس و فرابورس، نقشه‌ی ارزش بازار و ۱۸۰ شرکت خصوصی بزرگ فعلاً به فارسی و انگلیسی در دسترس است.",
                  "en": "The list of 773 listed companies, the market value map and the 180 largest private companies are available in English and Persian for now."},
    "bank_en": {"fa": "نسخه‌ی انگلیسی", "en": "English version"},
    "bank_fa": {"fa": "نسخه‌ی فارسی", "en": "Persian version"},
}

CSS = """
.ng-hero { padding: 30px 0 8px; }
.ng-kicker { display: inline-block; font: 800 0.86rem var(--en); letter-spacing: 0.22em; color: var(--mint); direction: ltr; }
.ng-hero h1 { font: 800 clamp(2.8rem, 9vw, 6rem)/1 var(--en); letter-spacing: -0.04em; color: #F2F0E9; margin-top: 10px; }
body[data-lang="fa"] .ng-hero h1 { font: 400 clamp(3rem, 10vw, 6.4rem)/1.2 var(--fa-display); letter-spacing: 0; }
.ng-tagline { font-size: clamp(1.25rem, 2.8vw, 1.8rem); font-weight: 800; color: #FFAD00; margin-top: 10px; line-height: 1.5; }
.ng-sub { color: #F2F0E9; font-size: clamp(1.02rem, 2vw, 1.2rem); margin-top: 6px; line-height: 1.7; }
.ng-intro { color: var(--muted); max-width: 46em; margin-top: 16px; line-height: 1.95; font-size: 1.05rem; }
body[data-lang="en"] .ng-intro { line-height: 1.7; }
.ng-layout { --ng-header-offset: 118px; --ng-anchor-offset: calc(var(--ng-header-offset) + 16px); display: grid; grid-template-columns: minmax(175px, 218px) minmax(0, 1fr); align-items: start; gap: clamp(16px, 3vw, 36px); }
.ng-content { min-width: 0; }
.ng-directory { position: sticky; top: var(--ng-header-offset); z-index: 20; min-width: 0; margin-top: 30px; }
.ng-menu-box { padding: 0; margin: 0; border: 1px solid #c9b9a6; border-radius: 14px; background: #fffaf3; color: #192b26; }
.ng-menu-box summary { cursor: pointer; margin: 0; padding: .8rem 1rem; color: #192b26; font-size: .96rem; font-weight: 800; }
.ng-menu-box summary:hover, .ng-menu-box a:hover { background: #e8eee6; }
.ng-menu-box :is(a, summary):focus-visible { outline: 2px solid #366d5b; outline-offset: -2px; }
.ng-menu-items { display: grid; padding: 0 .45rem .45rem; max-height: max(180px, calc(100dvh - var(--ng-header-offset) - 74px)); overflow: auto; }
.ng-menu-items a { display: block; padding: .55rem .65rem; border-radius: 7px; color: #253e35; font-size: .9rem; line-height: 1.55; }
.ng-menu-items a[href^="markets-atlas"] { font-weight: 800; }
.ng-menu-sub { margin: 0; padding: 0; border: 0; }
.ng-menu-sub summary { padding: .6rem .65rem; font-size: .9rem; border-radius: 7px; }
.ng-menu-sub .ng-menu-areas { border-inline-start: 1px solid #c6d1c5; margin-inline-start: .65rem; padding-inline-start: .35rem; }
.ng-menu-sub a { padding-block: .4rem; }
.ng-layout :is(.ng-sec, .ng-card, .ir-sec)[id] { scroll-margin-top: var(--ng-anchor-offset); }
.ng-content .ng-card:target { outline: 2px solid #366d5b; outline-offset: 3px; }
.ng-sec { margin-top: 64px; }
.ng-sec > h2 { font-size: clamp(1.6rem, 3.4vw, 2.3rem); line-height: 1.25; font-weight: 800; color: #F2F0E9; }
.ng-sec > .ng-lead { color: var(--muted); max-width: 46em; margin-top: 8px; line-height: 1.85; }
.ng-glance { display: grid; grid-template-columns: repeat(auto-fill, minmax(190px, 1fr)); gap: 12px; margin-top: 22px; }
.ng-stat { display: flex; flex-direction: column; gap: 4px; padding: 16px 16px 14px; border-radius: 18px; background: #192B2E; border: 1px solid var(--line); border-top: 3px solid var(--g); }
.ng-stat-l { color: var(--muted); font-size: 0.9rem; font-weight: 700; }
.ng-stat-v { font: 800 clamp(1.6rem, 3vw, 2rem)/1.2 var(--en); color: #F2F0E9; direction: ltr; }
body[data-lang="fa"] .ng-stat-v { font-family: var(--fa); text-align: right; }
.ng-stat-u { color: #F2F0E9; font-size: 0.92rem; font-weight: 700; }
.ng-stat-n { color: var(--muted); font-size: 0.8rem; line-height: 1.6; margin-top: auto; padding-top: 8px; }
.ng-stat-n b { font-weight: 400; }
.ng-src::before { content: " · "; }
.ng-src::after { content: ": "; }
.ng-stat-n a { color: var(--mint); text-decoration: underline; text-underline-offset: 3px; }
a.ng-stat-go { color: var(--g); font-weight: 700; font-size: 0.82rem; }
.ng-band { margin-top: 22px; padding: 22px; border-radius: 22px; border: 1px dashed var(--line-strong); background: rgba(25, 43, 46, 0.55); display: grid; grid-template-columns: minmax(0, 5fr) minmax(0, 7fr); gap: 20px; align-items: center; }
.ng-band p { color: var(--muted); line-height: 1.85; }
.ng-band .ng-go { display: inline-block; margin-top: 12px; padding: 9px 18px; border-radius: 999px; background: #F2F0E9; color: #101F22; font-weight: 800; }
.ng-band .ng-go:hover { background: #FFAD00; }
.ng-pill { display: inline-block; padding: 3px 11px; border-radius: 999px; background: #FFAD00; color: #101F22; font-weight: 800; font-size: 0.78rem; }
.ng-chips { display: flex; flex-wrap: wrap; gap: 7px; margin-top: 10px; }
.ng-chips span { padding: 5px 12px; border-radius: 999px; border: 1px solid var(--line); color: var(--muted); font-size: 0.85rem; }
.ng-chips-k { color: #F2F0E9; font-weight: 700; font-size: 0.9rem; }
.ng-mapart { aspect-ratio: 16 / 10; border-radius: 16px; overflow: hidden; background: #101F22; }
.ng-mapart svg { display: block; }
[translate="no"] { font-family: var(--en); direction: ltr; unicode-bidi: isolate; }
.ng-group { margin-top: 34px; }
.ng-group > h3 { display: flex; align-items: center; gap: 10px; font-size: 1.2rem; font-weight: 800; color: var(--g); }
.ng-group > h3::before { content: ""; width: 26px; height: 4px; border-radius: 2px; background: var(--g); flex: none; }
.ng-cards { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 16px; margin-top: 14px; }
.ng-card { display: flex; flex-direction: column; border-radius: 22px; overflow: hidden; background: #192B2E; border: 1px solid var(--line); border-top: 4px solid var(--g); scroll-margin-top: 90px; transition: transform .15s, border-color .15s; }
.ng-card:hover { transform: translateY(-3px); border-color: var(--g); }
.ng-photo { position: relative; display: block; aspect-ratio: 4 / 3; overflow: hidden; background: #101F22; }
.ng-photo img { width: 100%; height: 100%; object-fit: cover; display: block; transition: transform .3s; }
.ng-card:hover .ng-photo img { transform: scale(1.04); }
.ng-photo::after { content: ""; position: absolute; inset: 0; background: linear-gradient(180deg, rgba(16, 31, 34, 0) 55%, rgba(16, 31, 34, 0.72)); pointer-events: none; }
.ng-body h3 { display: flex; align-items: center; gap: 10px; }
.ng-ic { width: 22px; height: 22px; flex: none; color: #192B78; }
.ng-photo .ng-pill { position: absolute; z-index: 1; inset-inline-end: 12px; top: 12px; }
.ng-body { display: flex; flex-direction: column; gap: 8px; padding: 16px 18px 14px; flex: 1; }
.ng-body h3 { font-size: 1.3rem; line-height: 1.45; font-weight: 800; color: #F2F0E9; }
.ng-body h3 a:hover { color: var(--g); }
.ng-body p { color: var(--muted); line-height: 1.8; font-size: 0.98rem; }
.ng-links { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 4px; }
.ng-links a { padding: 7px 14px; border-radius: 999px; font-weight: 800; font-size: 0.86rem; border: 1px solid var(--line-strong); color: #F2F0E9; }
.ng-links a:hover { border-color: var(--g); color: var(--g); }
.ng-links a.ng-main { background: var(--g); border-color: var(--g); color: #101F22; }
.ng-links a.ng-main:hover { background: #F2F0E9; border-color: #F2F0E9; color: #101F22; }
.ng-credit { margin-top: auto; padding-top: 10px; color: var(--muted); font-size: 0.76rem; line-height: 1.6; }
.ng-credit a { text-decoration: underline; text-underline-offset: 2px; }
.ng-updates { list-style: none; margin-top: 18px; border-top: 1px solid var(--line); }
.ng-updates li { border-bottom: 1px solid var(--line); }
.ng-updates a { display: grid; grid-template-columns: 8.5em minmax(0, 1fr) auto; gap: 14px; align-items: baseline; padding: 14px 4px; }
.ng-updates a:hover b { color: var(--mint); }
.ng-updates time { color: var(--muted); font-size: 0.88rem; }
.ng-updates b { font-weight: 700; line-height: 1.6; }
.ng-updates .ng-tag { color: var(--g); font-size: 0.82rem; font-weight: 700; white-space: nowrap; }
.ng-search { display: flex; gap: 10px; margin-top: 18px; max-width: 640px; }
.ng-search input { flex: 1; min-width: 0; padding: 13px 18px; border-radius: 999px; border: 1px solid var(--line-strong); background: #192B2E; color: #F2F0E9; font: inherit; }
.ng-search input:focus { outline: 2px solid var(--mint); outline-offset: 1px; }
.ng-search button { padding: 13px 24px; border-radius: 999px; border: 0; background: var(--mint); color: #04261f; font: inherit; font-weight: 800; cursor: pointer; }
.ng-alt[hidden] { display: none; }
@media (max-width: 900px) {
  .ng-cards { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .ng-band { grid-template-columns: 1fr; }
}
@media (max-width: 820px) {
  .ng-layout { --ng-anchor-offset: calc(var(--ng-header-offset) + 74px); grid-template-columns: minmax(0, 1fr); gap: 0; }
  .ng-directory { margin-top: 8px; }
  .ng-menu-items { max-height: min(60dvh, calc(100dvh - var(--ng-header-offset) - 72px)); }
}
@media (max-width: 600px) {
  .ng-cards { grid-template-columns: 1fr; }
  .ng-glance { grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 10px; }
  .ng-stat { padding: 14px 12px 12px; }
  .ng-updates a { grid-template-columns: 1fr; gap: 2px; }
  .ng-search { flex-direction: column; }
  .ng-sec { margin-top: 48px; }
}
"""


def _map_art():
    """A neutral placeholder: a grid of dots in the four group colours, no text."""
    import random
    rnd = random.Random(31)
    cols = [g["color"] for g in NAV["groups"]]
    dots = []
    for y in range(9):
        for x in range(15):
            on = rnd.random() < 0.42
            c = rnd.choice(cols) if on else "#2a4347"
            r = 9 if on else 5
            dots.append(f'<circle cx="{40 + x * 52}" cy="{40 + y * 52}" r="{r}" fill="{c}" fill-opacity="{0.9 if on else 0.6}"/>')
    return f'<svg viewBox="0 0 808 496" preserveAspectRatio="xMidYMid slice" width="100%" height="100%"><rect width="808" height="496" fill="#101F22"/>{"".join(dots)}</svg>'


MAP_ART = _map_art()


def e(s):
    return html.escape(str(s), quote=True)


def t(obj, tag="span"):
    return f'<{tag} class="i-fa" lang="fa">{e(obj["fa"])}</{tag}><{tag} class="i-en" lang="en">{e(obj["en"])}</{tag}>'


def num(n):
    s = f"{n:02d}"
    return {"fa": s.translate(_FA), "en": s}


# one small line icon per area, same stroke and size for all (the order of areas is not a ranking)
ICON = {1: "M3 18l5-9 4 6 3-4 6 7z M7 6a2 2 0 1 0 0.01 0", 2: "M8 11a3 3 0 1 0 0-6a3 3 0 0 0 0 6z M2 20c0-3.3 2.7-6 6-6s6 2.7 6 6 M17 11a2.5 2.5 0 1 0 0-5 M16 14c3 0 6 2.2 6 6",
        3: "M4 20l4-10h8l4 10z M9 10l3-6 3 6", 4: "M13 2L4 14h7l-1 8 9-12h-7z", 5: "M3 17h18 M5 17V9h9l3 4v4 M8 20a2 2 0 1 0 0.01 0 M17 20a2 2 0 1 0 0.01 0",
        6: "M3 21h18 M5 21V9l7-5 7 5v12 M10 21v-6h4v6", 7: "M4 20V10 M10 20V4 M16 20v-8 M22 20H2", 8: "M3 10l9-6 9 6 M5 10v8 M10 10v8 M14 10v8 M19 10v8 M3 21h18",
        9: "M3 21V11l6 4V11l6 4V7l6 4v10z", 10: "M12 21V9 M12 9c0-4 3-6 7-6 0 4-3 6-7 6z M12 13c0-3-2-5-6-5 0 3 2 5 6 5z", 11: "M9 3h6v4H9z M5 7h14v14H5z M9 12h6 M9 16h6",
        12: "M4 21V8l8-5 8 5v13 M9 21v-5a3 3 0 0 1 6 0v5"}


def icon(n):
    d = ICON.get(n, "M4 4h16v16H4z")
    return f'<svg class="ng-ic" viewBox="0 0 24 24" aria-hidden="true"><path d="{d}" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def keep(s):
    return f"<!--i18n:keep-->{s}<!--/i18n:keep-->"


def group_of(p):
    return next(g for g in NAV["groups"] if g["id"] == p["group"])


def pillar(n):
    return next(p for p in NAV["pillars"] if p["n"] == n)


def target(p):
    """Where the card leads: the pillar's own page, or its first related report while the page is not built."""
    return p.get("href") or p["related"][0]["href"]


def img(p, small=True):
    n = f'{p["n"]:02d}'
    attrs = (f'src="iran/pillars/{n}-s.webp" srcset="iran/pillars/{n}-s.webp 640w, iran/pillars/{n}.webp 1200w" '
             f'sizes="(max-width: 600px) 100vw, (max-width: 900px) 50vw, 400px" width="640" height="480" loading="lazy"')
    s = p["photo"]["subject"]
    return f'<img class="i-fa" lang="fa" {attrs} alt="{e(s["fa"])}" /><img class="i-en" lang="en" {attrs} alt="{e(s["en"])}" />'


def section_menu():
    def link(href, label):
        return f'<a href="{href}">{t(label)}</a>'

    intro = link("#glance", UI["jump_glance"]) + link("#map", UI["map_title"])
    areas = link("#pillars", UI["pillars_title"]) + "".join(
        link(f'#p{p["n"]:02d}', p["name"]) for p in NAV["pillars"]
    )
    resources = "".join(link(href, label) for href, label in (
        ("markets-atlas.html", {"fa": "اطلس بازارها", "en": "Markets Atlas"}),
        ("iran-services.html", {"fa": "سامانه‌های ایران", "en": "Iran Services Directory"}),
        ("#top100", UI["jump_bank"]),
    ))
    private = link("#private", {"fa": "شرکت‌های خصوصی", "en": "Private companies"})
    more = "".join(link(href, label) for href, label in (
        ("#compare", UI["compare_title"]),
        ("#updates", UI["updates_title"]),
        ("#search", UI["jump_search"]),
    ))
    return f'''<aside class="ng-directory">
      <nav aria-labelledby="ng-menu-title">
        <details class="ng-menu-box" open>
          <summary id="ng-menu-title">{t({"fa": "بخش‌های ایران نویگیتر", "en": "Iran Navigator sections"})}</summary>
          <div class="ng-menu-items">
            {intro}
            <details class="ng-menu-sub">
              <summary>{t(UI["jump_pillars"])}</summary>
              <div class="ng-menu-areas">{areas}</div>
            </details>
            {resources}
            <!--full:start-->{private}<!--full:end-->
            {more}
          </div>
        </details>
      </nav>
    </aside>'''


def hero():
    return f'''<section class="ng-hero">
      <span class="ng-kicker" translate="no">{keep("IRAN NAVIGATOR")}</span>
      <h1>{t(NAV["title"])}</h1>
      <p class="ng-tagline">{t(NAV["tagline"])}</p>
      <p class="ng-sub">{t(NAV["subtitle"])}</p>
      <p class="ng-intro">{t(NAV["intro"])}</p>
    </section>'''


def t_keep_en(obj):
    """Bilingual pair whose English side is a name that stays as it is in every language."""
    fa = keep(e(obj["fa"])) if obj["fa"] == obj["en"] else e(obj["fa"])
    return f'<span class="i-fa" lang="fa">{fa}</span><span class="i-en" lang="en" translate="no">{keep(e(obj["en"]))}</span>'


def glance():
    cards = []
    for g in NAV["glance"]:
        color = group_of(pillar(g["pillar"]))["color"]
        unit = ""
        if g["unit"]["en"]:
            unit = f'<span class="ng-stat-u">{t_keep_en(g["unit"]) if g.get("keep_unit") else t(g["unit"])}</span>'
        name = t_keep_en(g["source"]) if g.get("keep_source") else t(g["source"])
        go = ""
        if g.get("href"):
            go = f' <a class="ng-stat-go" href="{e(g["href"])}">{t({"fa": "بیشتر ←", "en": "More →"})}</a>'
        link = f'<b>{name}</b>' if g["url"].startswith("#") else f'<a href="{e(g["url"])}" target="_blank" rel="noopener">{name}</a>'
        cards.append(
            f'<div class="ng-stat" style="--g:{color}"><span class="ng-stat-l">{t(g["label"])}</span>'
            f'<span class="ng-stat-v">{t(g["value"])}</span>{unit}'
            f'<span class="ng-stat-n"><span>{t(g["note"])}</span><span class="ng-src">{t(UI["source"])}</span>{link}{go}</span></div>')
    return f'''<section class="ng-sec" id="glance">
      <h2>{t(UI["glance_title"])}</h2>
      <p class="ng-lead">{t(UI["glance_lead"])}</p>
      <div class="ng-glance">{"".join(cards)}</div>
    </section>'''


def map_band():
    layers = "".join(f"<span>{t(x)}</span>" for x in NAV["map_layers"])
    return f'''<section class="ng-sec" id="map">
      <h2>{t(UI["map_title"])} <span class="ng-pill">{t(UI["soon"])}</span></h2>
      <div class="ng-band">
        <div class="ng-mapart" aria-hidden="true">{MAP_ART}</div>
        <div><p>{t(UI["map_text"])}</p>
          <p class="ng-chips-k" style="margin-top:14px">{t(UI["map_layers"])}</p>
          <div class="ng-chips">{layers}</div>
          <a class="ng-go" href="iran-population-map.html">{t(UI["map_link"])}</a></div>
      </div>
    </section>'''


def card(p):
    g = group_of(p)
    main = target(p)
    soon = "" if p.get("href") else f'<span class="ng-pill">{t(UI["soon"])}</span>'
    links = []
    if p.get("href"):
        links.append(f'<a class="ng-main" href="{e(p["href"])}">{t(UI["enter"])}</a>')
    for r in p["related"]:
        links.append(f'<a href="{e(r["href"])}">{t(r["name"])}</a>')
    ph = p["photo"]
    credit = (f'<span>{t(ph["subject"])}</span><span class="ng-src">{t(UI["photo"])}</span><span translate="no">'
              + keep(f'<a href="{e(ph["url"])}" target="_blank" rel="noopener">{e(ph["author"])}</a>, {e(ph["licence"])}') + "</span>")
    return (f'<article class="ng-card" id="p{p["n"]:02d}" style="--g:{g["color"]}">'
            f'<a class="ng-photo" href="{e(main)}" tabindex="-1" aria-hidden="true">{img(p)}'
            f'{soon}</a>'
            f'<div class="ng-body"><h3>{icon(p["n"])}<a href="{e(main)}">{t(p["name"])}</a></h3><p>{t(p["desc"])}</p>'
            f'<div class="ng-links">{"".join(links)}</div><small class="ng-credit">{credit}</small></div></article>')


def pillars():
    groups = []
    for g in NAV["groups"]:
        cards = "".join(card(p) for p in NAV["pillars"] if p["group"] == g["id"])
        groups.append(f'<div class="ng-group" style="--g:{g["color"]}"><h3>{t(g["name"])}</h3><div class="ng-cards">{cards}</div></div>')
    return f'''<section class="ng-sec" id="pillars">
      <h2>{t(UI["pillars_title"])}</h2>
      <p class="ng-lead">{t(UI["pillars_lead"])}</p>
      {"".join(groups)}
    </section>'''


def compare():
    return f'''<section class="ng-sec" id="compare">
      <h2>{t(UI["compare_title"])} <span class="ng-pill">{t(UI["soon"])}</span></h2>
      <div class="ng-band" style="grid-template-columns:1fr"><div><p>{t(UI["compare_text"])}</p>
        <a class="ng-go" href="iran-electricity-century.html">{t(UI["compare_link"])}</a></div></div>
    </section>'''


def updates():
    rows = []
    for u in NAV["updates"]:
        p = pillar(u["pillar"])
        rows.append(f'<li><a href="{e(u["href"])}" style="--g:{group_of(p)["color"]}"><time>{t(u["date"])}</time>'
                    f'<b>{t(u["name"])}</b><span class="ng-tag">{t(p["name"])}</span></a></li>')   # area name, not its number (3 Dec 2026)
    return f'''<section class="ng-sec" id="updates">
      <h2>{t(UI["updates_title"])}</h2>
      <ul class="ng-updates">{"".join(rows)}</ul>
    </section>'''


def search():
    chips = "".join(f"<span>{t(UI[k])}</span>" for k in ("f_province", "f_industry", "f_infra", "f_year"))
    return f'''<section class="ng-sec" id="search">
      <h2>{t(UI["search_title"])}</h2>
      <form class="ng-search" method="get" action="" role="search">
        <input type="search" name="q" data-fa="{e(UI["search_ph"]["fa"])}" data-en="{e(UI["search_ph"]["en"])}" placeholder="{e(UI["search_ph"]["fa"])}" aria-label="{e(UI["search_btn"]["en"])}" />
        <button type="submit">{t(UI["search_btn"])}</button>
      </form>
      <p class="ng-chips-k" style="margin-top:18px">{t(UI["search_filters"])} <span class="ng-pill">{t(UI["soon"])}</span></p>
      <div class="ng-chips">{chips}</div>
    </section>'''


def bank_alt():
    """Shown only in the eight other languages, where the heavy company tables are left out."""
    return f'''<section class="ng-sec ng-alt" id="bank" hidden>
      <h2>{t(UI["bank_title"])}</h2>
      <div class="ng-band" style="grid-template-columns:1fr"><div><p>{t(UI["bank_text"])}</p>
        <a class="ng-go" href="./iran.en.html#top100">{t(UI["bank_en"])}</a>
        <a class="ng-go" href="./iran.html#top100" style="margin-inline-start:8px">{t(UI["bank_fa"])}</a></div></div>
    </section>'''


def top():
    return "\n    ".join((hero(), glance(), map_band(), pillars(), services_link(), faces_link(), compare(), updates(), search()))


def faces_link():
    """Link to the Faces gallery (scripts/build_faces.py), only once someone is published; kept when the hub is rebuilt."""
    try:
        import build_faces
        return build_faces.link_if_published()
    except Exception:
        return ""


def services_link():
    """Link to the Iran Services Directory (scripts/build_services.py), kept when the hub is rebuilt."""
    try:
        import build_services
        return build_services.link_block()
    except Exception:
        return ""


def pillar_for_branch(slug):
    """The pillar that an existing branch page belongs to."""
    href = f"iran-{slug}.html"
    return next((p for p in NAV["pillars"] if p.get("href") == href), None)
