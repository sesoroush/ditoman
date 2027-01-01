"""Build the Iranian companies section from data/companies/*.json.

Each JSON file is one company record. This script writes:
  <slug>.html       one bilingual profile page per company
  companies.html    the directory, grouped by sector
  index.html        the homepage block between the companies:start and companies:end markers

Header and footer are copied from posts.html so the section always matches the site.
Records with "status": "draft" are built too; set "published" once a record is approved.
Photos go in companies/<slug>/ and are named in the record's "file" fields.
"""
import html, json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "companies"
BASE = "https://ditoman.com/"

EVIDENCE = {
    "company": {"fa": "گفته‌ی خود شرکت", "en": "Company statement"},
    "press": {"fa": "گزارش رسانه", "en": "Press report"},
    "independent": {"fa": "آمار مستقل تجارت", "en": "Independent trade data"},
    "wiki": {"fa": "ویکی‌پدیا", "en": "Wikipedia"},
    "official": {"fa": "آمار رسمی", "en": "Official statistics"},
}

ART = {
    "bottles": '<svg viewBox="0 0 800 500" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><rect width="800" height="500" fill="#0d3a40"/><rect y="400" width="800" height="100" fill="#06222a"/><g fill="#eef6f2"><path d="M120 400V230q0-34 34-44v-46h52v46q34 10 34 44v170z"/><path d="M450 400V210q0-30 30-40v-60h40v60q30 10 30 40v190z"/></g><g fill="#7ff5de"><path d="M280 400V260q0-40 40-52v-58h60v58q40 12 40 52v140z"/><rect x="590" y="220" width="110" height="180" rx="16"/><rect x="618" y="180" width="54" height="40"/></g><g fill="#0d3a40"><rect x="140" y="280" width="80" height="60"/><rect x="310" y="290" width="80" height="60"/><rect x="470" y="270" width="60" height="60"/><rect x="610" y="280" width="70" height="60"/></g></svg>',
    "store": '<svg viewBox="0 0 400 300" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><rect width="400" height="300" fill="#eef6f2"/><rect x="60" y="110" width="280" height="190" fill="#2fb9a4"/><path d="M60 110 84 62h232l24 48z" fill="#0d3a40"/><rect x="90" y="150" width="130" height="90" fill="#eef6f2"/><rect x="246" y="150" width="64" height="150" fill="#0d3a40"/><g fill="#7ff5de"><rect x="102" y="166" width="24" height="60"/><rect x="142" y="166" width="24" height="60"/><rect x="182" y="166" width="24" height="60"/></g></svg>',
    "cinema": '<svg viewBox="0 0 400 300" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><rect width="400" height="300" fill="#12505a"/><rect x="70" y="54" width="260" height="124" rx="6" fill="#eef6f2"/><g fill="#06222a"><circle cx="90" cy="244" r="26"/><circle cx="162" cy="244" r="26"/><circle cx="234" cy="244" r="26"/><circle cx="306" cy="244" r="26"/></g><path d="M178 90v52l46-26z" fill="#2fb9a4"/></svg>',
    "reactor": '<svg viewBox="0 0 800 500" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><rect width="800" height="500" fill="#0d3a40"/><g stroke="#12505a" stroke-width="6"><path d="M0 60h800M0 120h800"/></g><rect x="90" y="190" width="560" height="150" rx="75" fill="#7ff5de"/><ellipse cx="650" cy="265" rx="70" ry="75" fill="#2fb9a4"/><g fill="#0d3a40"><rect x="230" y="190" width="10" height="150"/><rect x="380" y="190" width="10" height="150"/><rect x="520" y="190" width="10" height="150"/><circle cx="650" cy="265" r="22"/></g><g fill="#eef6f2"><rect x="160" y="160" width="24" height="30"/><rect x="300" y="160" width="24" height="30"/><rect x="450" y="160" width="24" height="30"/></g><g fill="#06222a"><rect x="170" y="340" width="70" height="60"/><rect x="480" y="340" width="70" height="60"/></g><rect y="400" width="800" height="100" fill="#06222a"/></svg>',
    "pellets": '<svg viewBox="0 0 400 300" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><rect width="400" height="300" fill="#eef6f2"/><path d="M90 250 140 120h120l50 130z" fill="#2fb9a4"/><g fill="#eef6f2"><circle cx="170" cy="200" r="12"/><circle cx="205" cy="180" r="12"/><circle cx="235" cy="210" r="12"/><circle cx="195" cy="225" r="12"/></g><g fill="#7ff5de"><circle cx="300" cy="90" r="16"/><circle cx="330" cy="120" r="12"/><circle cx="280" cy="125" r="10"/></g><rect x="130" y="100" width="140" height="24" rx="6" fill="#0d3a40"/></svg>',
    "olefin": '<svg viewBox="0 0 400 300" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><rect width="400" height="300" fill="#12505a"/><g fill="#7ff5de"><rect x="70" y="60" width="34" height="240" rx="17"/><rect x="130" y="100" width="44" height="200" rx="22"/><rect x="200" y="40" width="28" height="260" rx="14"/></g><g fill="#eef6f2"><rect x="250" y="170" width="110" height="130"/><path d="M60 140h300" stroke="#eef6f2" stroke-width="6"/></g><circle cx="330" cy="70" r="26" fill="#f5c86b"/></svg>',
    "plant": '<svg viewBox="0 0 800 500" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><rect width="800" height="500" fill="#0d3a40"/><circle cx="640" cy="110" r="52" fill="#7ff5de"/><g fill="#06222a"><rect x="110" y="170" width="86" height="210" rx="43"/><rect x="214" y="130" width="86" height="250" rx="43"/><rect x="318" y="190" width="86" height="190" rx="43"/><rect x="430" y="250" width="270" height="130"/><path d="M430 250l54-46v46l54-46v46l54-46v46l54-46v46z"/></g><path d="M0 345c90-44 170 26 270 2s150-74 262-34 180 40 268-6v193H0z" fill="#eef6f2"/></svg>',
    "cheese": '<svg viewBox="0 0 400 300" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><rect width="400" height="300" fill="#eef6f2"/><path d="M70 196 300 92c18 26 28 58 28 104z" fill="#7ff5de"/><path d="M70 196h258v44H70z" fill="#2fb9a4"/><circle cx="238" cy="160" r="15" fill="#2fb9a4"/><circle cx="288" cy="143" r="9" fill="#2fb9a4"/><circle cx="176" cy="218" r="10" fill="#0d3a40"/><circle cx="270" cy="222" r="7" fill="#0d3a40"/></svg>',
    "wood": '<svg viewBox="0 0 800 500" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><rect width="800" height="500" fill="#0d3a40"/><g fill="#c9a06a"><rect x="120" y="250" width="560" height="40" rx="6"/><rect x="140" y="295" width="540" height="40" rx="6"/><rect x="110" y="340" width="580" height="40" rx="6"/></g><g fill="#a77b45"><circle cx="680" cy="270" r="20"/><circle cx="680" cy="315" r="20"/><circle cx="690" cy="360" r="20"/></g><g fill="#7ff5de"><path d="M220 240 260 120 300 240z"/><path d="M330 240 380 80 430 240z"/><path d="M460 240 500 140 540 240z"/></g><rect y="400" width="800" height="100" fill="#06222a"/></svg>',
    "paper": '<svg viewBox="0 0 400 300" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><rect width="400" height="300" fill="#eef6f2"/><circle cx="150" cy="160" r="80" fill="#2fb9a4"/><circle cx="150" cy="160" r="26" fill="#0d3a40"/><path d="M150 80h180v160H150" fill="#7ff5de"/><g stroke="#0d3a40" stroke-width="6"><path d="M200 120h100M200 150h100M200 180h80"/></g></svg>',
    "recycle": '<svg viewBox="0 0 400 300" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><rect width="400" height="300" fill="#12505a"/><g fill="none" stroke="#7ff5de" stroke-width="18" stroke-linecap="round"><path d="M150 210a70 70 0 0 1 10-110"/><path d="M230 90a70 70 0 0 1 40 100"/><path d="M250 230a70 70 0 0 1-100-10"/></g><g fill="#7ff5de"><path d="M160 70l30 30-42 6z"/><path d="M300 200l-40 12 12-40z"/><path d="M120 230l20-38 16 40z"/></g></svg>',
    "office": '<svg viewBox="0 0 400 300" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><rect width="400" height="300" fill="#12505a"/><g fill="#7ff5de"><rect x="138" y="62" width="124" height="238"/></g><g fill="#0d3a40"><rect x="156" y="84" width="24" height="30"/><rect x="188" y="84" width="24" height="30"/><rect x="220" y="84" width="24" height="30"/><rect x="156" y="128" width="24" height="30"/><rect x="188" y="128" width="24" height="30"/><rect x="220" y="128" width="24" height="30"/><rect x="156" y="172" width="24" height="30"/><rect x="188" y="172" width="24" height="30"/><rect x="220" y="172" width="24" height="30"/><rect x="184" y="240" width="32" height="60"/></g></svg>',
}

CSS = """
.k-main { padding: 28px 0 80px; }
body[data-lang="fa"] .k-main, body[data-lang="fa"] .k-dir { direction: rtl; font-family: var(--fa); }
body[data-lang="fa"] .i-en, body[data-lang="en"] .i-fa { display: none !important; }
.k-bar { display: flex; justify-content: space-between; align-items: center; gap: 16px; margin-bottom: 20px; color: var(--muted); font-size: 0.95rem; }
.k-bar a:hover { color: var(--mint); }
.k-toggle { display: inline-flex; border: 1px solid var(--line-strong); border-radius: 999px; padding: 3px; direction: ltr; flex: none; }
.k-toggle button { font: 700 0.86rem var(--en); color: var(--muted); background: none; border: 0; border-radius: 999px; padding: 6px 14px; cursor: pointer; }
.k-toggle button[lang="fa"] { font-family: var(--fa); }
.k-toggle button[aria-pressed="true"] { background: var(--mint); color: #04261f; }

.k-gallery { display: grid; grid-template-columns: 2fr 1fr; grid-template-rows: 1fr 1fr; gap: 10px; height: clamp(300px, 46vw, 540px); }
.k-shot { position: relative; overflow: hidden; margin: 0; border-radius: 14px; background: var(--surface); }
.k-shot.main { grid-row: 1 / 3; border-radius: 22px; }
.k-shot svg, .k-shot img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; display: block; }
.k-shot img[src$="product.webp"] { object-fit: contain; background: #fff; }
.k-shot figcaption small.k-credit { display: block; opacity: 0.7; font-size: 0.68rem; }
.k-card .k-shot figcaption { display: none; }
.k-shot figcaption { position: absolute; bottom: 10px; inset-inline-start: 10px; padding: 3px 10px; border-radius: 999px; background: rgba(4, 9, 12, 0.72); color: #eaf6f5; font-size: 0.76rem; }

.k-id { display: flex; align-items: center; gap: 20px; margin-top: 26px; }
.k-logo { flex: none; width: 92px; height: 92px; border-radius: 22px; background: #eef6f2; overflow: hidden; }
.k-logo img { width: 100%; height: 100%; object-fit: contain; padding: 8px; box-sizing: border-box; }
.k-id h1 { font-size: clamp(2.6rem, 7vw, 4.6rem); line-height: 1; letter-spacing: -0.03em; font-weight: 800; }
body[data-lang="fa"] .k-id h1 { font-family: var(--fa-display); font-weight: 400; letter-spacing: 0; }
.k-tagline { font-size: clamp(1.1rem, 2.2vw, 1.4rem); color: var(--text); max-width: 34em; margin: 14px 0 26px; line-height: 1.6; font-weight: 500; }
.k-facts { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); border-block: 1px solid var(--line); }
.k-facts > div { padding: 16px 0; padding-inline-end: 16px; }
.k-facts dt { color: var(--muted); font-size: 0.86rem; margin-bottom: 3px; }
.k-facts dd { font-weight: 700; line-height: 1.45; }

.k-sec { margin-top: 64px; }
.k-sec > h2 { font-size: clamp(1.6rem, 3.4vw, 2.3rem); line-height: 1.15; letter-spacing: -0.02em; font-weight: 800; margin-bottom: 22px; }
body[data-lang="fa"] .k-sec > h2 { letter-spacing: 0; }
.k-prose { max-width: 42em; font-size: 1.08rem; line-height: 1.95; }
body[data-lang="en"] .k-prose { line-height: 1.7; }
sup.k-ref { font-size: 0.72em; margin-inline-start: 2px; }
sup.k-ref a { color: var(--mint); padding: 0 1px; }

.k-leader { display: flex; gap: 26px; align-items: flex-start; }
.k-leader + .k-leader { margin-top: 30px; }
.k-chips { list-style: none; display: flex; flex-wrap: wrap; gap: 8px; max-width: 54em; }
.k-chips li { padding: 7px 14px; border: 1px solid var(--line-strong); border-radius: 999px; font-weight: 500; }
.k-portrait { flex: none; width: 136px; height: 136px; border-radius: 50%; overflow: hidden; background: #12505a; color: #eef6f2; display: grid; place-items: center; font: 700 2.4rem var(--fa); }
.k-portrait img { width: 100%; height: 100%; object-fit: cover; }
.k-leader h3 { font-size: 1.5rem; line-height: 1.25; font-weight: 800; }
.k-role { color: var(--mint); margin: 2px 0 10px; font-weight: 500; }

.k-ledger { list-style: none; border-top: 1px solid var(--line-strong); }
.k-ledger li { display: grid; grid-template-columns: minmax(0, 5fr) minmax(0, 6fr); gap: 6px 28px; padding: 20px 0; border-bottom: 1px solid var(--line); align-items: baseline; }
.k-num { font-size: clamp(1.7rem, 4vw, 2.7rem); font-weight: 800; line-height: 1.15; color: #eef6f2; letter-spacing: -0.02em; }
body[data-lang="fa"] .k-num { letter-spacing: 0; }
.k-where { display: block; color: var(--muted); font-size: 0.88rem; margin-top: 6px; }
.k-tag { color: var(--mint); font-weight: 700; }
.k-tag.independent { background: var(--mint); color: #04261f; padding: 1px 8px; border-radius: 6px; }
.k-tag.official { border: 1px solid var(--mint); padding: 0 7px; border-radius: 6px; }
.k-related a { font-weight: 700; }

.k-time { list-style: none; position: relative; padding-inline-start: 22px; max-width: 46em; }
.k-time::before { content: ""; position: absolute; inset-block: 8px; inset-inline-start: 4px; width: 2px; background: var(--line-strong); }
.k-time li { position: relative; padding-bottom: 20px; }
.k-time li::before { content: ""; position: absolute; top: 9px; inset-inline-start: -22px; width: 10px; height: 10px; border-radius: 50%; background: #eef6f2; }
.k-time b { display: block; font-size: 1.15rem; color: var(--mint); }

.k-markets { display: flex; flex-wrap: wrap; gap: 8px 26px; margin: 18px 0 26px; font-size: clamp(1.5rem, 3.6vw, 2.3rem); font-weight: 800; color: #eef6f2; }
.k-note { max-width: 42em; margin-top: 26px; line-height: 1.85; }
.k-note h3 { font-size: 1.15rem; font-weight: 800; margin-bottom: 4px; }
.k-europe { background: #eef6f2; color: #0d2a30; padding: 24px 26px; border-radius: 20px; margin-top: 30px; max-width: 46em; }
.k-europe h3 { font-size: 1.35rem; font-weight: 800; margin-bottom: 6px; }
.k-europe sup.k-ref a { color: #0b6c5d; }
.k-open { list-style: none; max-width: 44em; }
.k-open li { padding: 10px 0; border-bottom: 1px solid var(--line); }
.k-sources { list-style: none; direction: ltr; text-align: left; font-family: var(--en); font-size: 0.95rem; }
.k-sources li { padding: 7px 0; display: flex; gap: 10px; }
.k-sources a { color: var(--mint); text-decoration: underline; text-underline-offset: 3px; overflow-wrap: anywhere; }
.k-disclose { max-width: 44em; color: var(--muted); margin-top: 22px; font-size: 0.95rem; line-height: 1.85; }

.k-dir { padding: 0 0 80px; }
.k-dhero { padding: 54px 0 46px; }
.k-dhero h1 { font: 400 clamp(3.2rem, 10vw, 7rem)/1.15 var(--fa-display); color: #eef6f2; }
body[data-lang="en"] .k-dhero h1 { font: 800 clamp(2.9rem, 9vw, 6.4rem)/1 var(--en); letter-spacing: -0.04em; }
.k-dhero p { font-size: clamp(1.15rem, 2.4vw, 1.5rem); max-width: 32em; margin-top: 16px; line-height: 1.65; }
.k-how { color: var(--muted); max-width: 44em; margin-top: 18px; line-height: 1.85; }
.k-sector > .k-how { grid-column: 1 / -1; margin: 0 0 6px; }
.k-sector h2 { font-size: clamp(1.5rem, 3vw, 2rem); font-weight: 800; padding-bottom: 12px; border-bottom: 1px solid var(--line-strong); margin-bottom: 22px; }
.k-card { display: grid; grid-template-columns: minmax(0, 7fr) minmax(0, 5fr); gap: 0; border-radius: 24px; overflow: hidden; background: var(--surface); }
.k-card:hover .k-go { text-decoration: underline; }
.k-card .k-shot { min-height: 300px; border-radius: 0; }
.k-card-body { padding: 26px 28px; display: flex; flex-direction: column; gap: 10px; justify-content: center; }
.k-card-body h3 { font-size: 2.4rem; line-height: 1.1; font-weight: 800; }
body[data-lang="fa"] .k-card-body h3 { font: 400 2.8rem var(--fa-display); }
.k-card-body p { line-height: 1.8; }
.k-go { color: var(--mint); font-weight: 700; margin-top: 6px; }

@media (max-width: 720px) {
  .k-gallery { grid-template-columns: 1fr 1fr; grid-template-rows: 2fr 1fr; height: 420px; }
  .k-shot.main { grid-column: 1 / 3; grid-row: 1; }
  .k-id { gap: 14px; margin-top: 20px; }
  .k-logo { width: 68px; height: 68px; border-radius: 16px; }
  .k-facts { grid-template-columns: 1fr 1fr; }
  .k-sec { margin-top: 50px; }
  .k-leader { flex-direction: column; gap: 16px; }
  .k-portrait { width: 112px; height: 112px; }
  .k-ledger li { grid-template-columns: 1fr; }
  .k-europe { padding: 20px; }
  .k-card { grid-template-columns: 1fr; }
  .k-card .k-shot { min-height: 220px; }
}
"""

JS = """
<script>
(function () {
  var saved = null;
  try { saved = localStorage.getItem("ditoman-karnameh-lang"); } catch (e) {}
  function set(l) {
    document.body.setAttribute("data-lang", l);
    document.querySelectorAll(".k-toggle button").forEach(function (b) {
      b.setAttribute("aria-pressed", b.getAttribute("data-set") === l ? "true" : "false");
    });
    try { localStorage.setItem("ditoman-karnameh-lang", l); } catch (e) {}
  }
  document.querySelectorAll(".k-toggle button").forEach(function (b) {
    b.addEventListener("click", function () { set(b.getAttribute("data-set")); });
  });
  set(saved === "en" ? "en" : "fa");
})();
</script>
"""

TOGGLE = ('<div class="k-toggle" role="group" aria-label="Language">'
          '<button type="button" lang="fa" data-set="fa">فارسی</button>'
          '<button type="button" data-set="en">English</button></div>')

UI = {
    "section": {"fa": "شرکت‌های ایرانی", "en": "Iranian companies"},
    "about": {"fa": "در یک نگاه", "en": "At a glance"},
    "leader": {"fa": "بنیان‌گذار", "en": "Founder"},
    "leaders": {"fa": "مدیران", "en": "Leadership"},
    "record": {"fa": "به زبان عدد", "en": "In numbers"},
    "timeline": {"fa": "مسیر", "en": "The path so far"},
    "exports": {"fa": "بازارهای صادراتی", "en": "Export markets"},
    "sources": {"fa": "منابع", "en": "Sources"},
    "checked": {"fa": "آخرین بررسی:", "en": "Last checked:"},
    "art": {"fa": "تصویرسازی", "en": "Illustration"},
    "open_card": {"fa": "دیدن پرونده", "en": "View the record"},
    "related": {"fa": "گروه و پرونده‌های مرتبط", "en": "Group and related records"},
}


def e(s):
    return html.escape(str(s), quote=True)


def t(obj, tag="span"):
    """Both languages; CSS shows the one that is selected."""
    return (f'<{tag} class="i-fa" lang="fa">{e(obj["fa"])}</{tag}>'
            f'<{tag} class="i-en" lang="en">{e(obj["en"])}</{tag}>')


def refs(ids):
    links = "".join(f'<a href="#src{i}">[{i}]</a>' for i in ids)
    return f'<sup class="k-ref">{links}</sup>'


def chrome():
    """Header and footer from posts.html, with its active nav state removed."""
    import nav_v2
    page = nav_v2.restore((ROOT / "posts.html").read_text(encoding="utf-8"))
    header = re.search(r"<header>.*?</header>", page, re.S).group(0)
    footer = re.search(r"<footer[^>]*>.*?</footer>", page, re.S).group(0)
    header = header.replace('<a href="posts.html" class="active">', '<a href="posts.html">')
    header = header.replace('<a href="iran.html">', '<a href="iran.html" class="active">', 1)
    return header, footer


def shot(photo, slug, cls=""):
    alt = photo["alt"]
    if photo.get("file"):
        eager = ' fetchpriority="high"' if cls == "main" else ' loading="lazy"'
        inner = f'<img src="companies/{e(slug)}/{e(photo["file"])}" alt="{e(alt["en"])}"{eager} />'
        caption = t(alt)
        if photo.get("credit"):
            cr = photo["credit"]
            # a link only on the profile page: directory cards are links themselves, and links cannot nest
            link = f' <a href="{e(cr["url"])}" target="_blank" rel="noopener noreferrer">↗</a>' if cr.get("url") and cls == "main" else ""
            caption += f'<small class="k-credit">{t(cr)}{link}</small>'
    else:
        inner = ART[photo["art"]]
        caption = t(UI["art"])
    return f'<figure class="k-shot {cls}">{inner}<figcaption>{caption}</figcaption></figure>'


def page(title, desc, path, body, image=None, og="og-image.jpg"):
    header, footer = chrome()
    robots = '<meta name="robots" content="noindex" />' if image == "draft" else ""
    return f"""<!DOCTYPE html>
<html lang="fa">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{e(title)}</title>
  <meta name="description" content="{e(desc)}" />
  {robots}
  <link rel="icon" href="favicon.ico" sizes="48x48" />
  <link rel="icon" type="image/png" sizes="32x32" href="favicon-32.png" />
  <link rel="apple-touch-icon" href="apple-touch-icon.png" />
  <link rel="manifest" href="site.webmanifest" />
  <link rel="canonical" href="{BASE}{path}" />
  <meta property="og:type" content="website" />
  <meta property="og:site_name" content="Ditoman" />
  <meta property="og:title" content="{e(title)}" />
  <meta property="og:description" content="{e(desc)}" />
  <meta property="og:url" content="{BASE}{path}" />
  <meta property="og:image" content="{BASE}{og}" />
  <meta name="theme-color" content="#04090c" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet" media="print" onload="this.media='all'" />
  <link rel="stylesheet" href="fonts.css?v=1" />
  <link rel="stylesheet" href="site.css?v=20261203" />
  <style>{CSS}</style>
  <link rel="stylesheet" href="theme.css?v=20261203b" />
</head>
<body data-lang="fa">

  {header}

{body}

  {footer}
{JS}
<script src="menu.js?v=20261107"></script>
<script src="join-bar.js?v=20261116b" defer></script>
<script data-goatcounter="https://ditoman.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script>
<script src="search.js?v=20261203a" defer></script>
</body>
</html>
"""


def company_page(c):
    slug = c["slug"]
    ph = c["photos"]
    facts = "".join(
        f'<div><dt>{t(f["label"])}</dt><dd>{t(f["value"])}{refs(f["src"])}</dd></div>' for f in c["facts"])
    ledger = "".join(
        f'<li><div class="k-num">{t(r["value"])}</div><div>{t(r["label"])}'
        f'<span class="k-where"><span class="k-tag {r["evidence"]}">{t(EVIDENCE[r["evidence"]])}</span> '
        f'{t(r["when"])}{refs(r["src"])}</span></div></li>' for r in c.get("record", []))
    timeline = "".join(f'<li><b>{t(x["year"])}</b>{t(x["text"])}</li>' for x in c.get("timeline", []))
    people = c.get("leaders") or ([c["leader"]] if c.get("leader") else [])
    leaders_html = ""
    for lead in people:
        portrait = (f'<img src="companies/{e(slug)}/{e(lead["photo"])}" alt="{e(lead["name"]["en"])}" />'
                    if lead.get("photo") else t(lead["initials"]))
        leaders_html += f'''<div class="k-leader">
        <div class="k-portrait">{portrait}</div>
        <div>
          <h3>{t(lead["name"])}</h3>
          <p class="k-role">{t(lead["role"])}</p>
          <p class="k-prose">{t(lead["bio"])}{refs(lead["src"])}</p>
        </div>
      </div>'''
    leaders_title = c.get("leaders_title") or (UI["leaders"] if len(people) > 1 else UI["leader"])
    leaders_sec = f'''<section class="k-sec">
      <h2>{t(leaders_title)}</h2>
      {leaders_html}
    </section>''' if people else ""
    record_sec = f'''<section class="k-sec">
      <h2>{t(UI["record"])}</h2>
      <ul class="k-ledger">{ledger}</ul>
    </section>''' if c.get("record") else ""
    # optional (11 Dec 2026): links to other records and pages, each with the documented relation and its source
    related = "".join(
        f'<li><a href="{e(r["href"])}">{t(r["name"])}</a> <span class="k-where">{t(r["note"])}{refs(r["src"]) if r.get("src") else ""}</span></li>'
        for r in c.get("related", []))
    related_sec = f'''<section class="k-sec">
      <h2>{t(UI["related"])}</h2>
      <ul class="k-open k-related">{related}</ul>
    </section>''' if related else ""
    timeline_sec = f'''<section class="k-sec">
      <h2>{t(UI["timeline"])}{refs(c.get("timeline_src", []))}</h2>
      <ol class="k-time">{timeline}</ol>
    </section>''' if c.get("timeline") else ""
    domains_html = ""
    if c.get("domains"):
        d = c["domains"]
        chips = "".join(f'<li>{t(i)}</li>' for i in d["items"])
        domains_html = f'''<section class="k-sec">
      <h2>{t(d["title"])}{refs(d["src"])}</h2>
      <ul class="k-chips">{chips}</ul>
      <div class="k-europe">
        <h3>{t(d["note_title"])}</h3>
        <p>{t(d["note"])}{refs(d["note_src"])}</p>
      </div>
    </section>'''
    sources = "".join(
        f'<li id="src{s["id"]}"><span>[{s["id"]}]</span><a href="{e(s["url"])}" target="_blank" rel="noopener noreferrer">{(f'<span lang="fa">{e(s["title"])}</span><span lang="en">{e(s["title_en"])}</span>' if s.get("title_en") else e(s["title"]))}</a></li>'
        for s in c["sources"])
    # c["unconfirmed"] is the desk's own list of what is still to be checked; it is not printed (manager, 24 Dec 2026).
    # A caveat about something that is on the page goes beside that fact, in its value or label.
    exports_html = ""
    if c.get("exports"):
        ex = c["exports"]
        markets = "".join(f"<span>{t(m)}</span>" for m in ex["markets"])
        ctx = ex["context"]
        exports_html = f'''<section class="k-sec">
      <h2>{t(UI["exports"])}</h2>
      <p class="k-prose">{t(ex["intro"])}{refs(ex["intro_src"])}</p>
      <div class="k-markets">{markets}</div>
      <ul class="k-ledger">
        <li><div class="k-num">{t(ctx["value"])}</div><div>{t(ctx["label"])}
          <span class="k-where"><span class="k-tag {ctx["evidence"]}">{t(EVIDENCE[ctx["evidence"]])}</span>{refs(ctx["src"])}</span></div></li>
      </ul>
      <div class="k-note">
        <h3>{t(ex["offices_title"])}</h3>
        <p>{t(ex["offices"])}{refs(ex["offices_src"])}</p>
      </div>
      <div class="k-europe">
        <h3>{t(ex["europe_title"])}</h3>
        <p>{t(ex["europe"])}{refs(ex["europe_src"])}</p>
      </div>
    </section>'''
    lc = c.get("logo_credit")
    logo = (f'<div class="k-logo{" i-fa" if c.get("logo_fa_only") else ""}"><img src="companies/{e(slug)}/{e(c["logo"])}" alt="{e(c["name"]["en"])} logo" loading="lazy" /></div>'
            if c.get("logo") and real_photo(c) else "")   # without a photo the logo is already the large picture
    credit_html = ""
    if lc:
        link = f' <a href="{e(lc["url"])}" target="_blank" rel="noopener noreferrer">↗</a>' if lc.get("url") else ""
        credit_html = f'<span class="{"i-fa" if c.get("logo_fa_only") else ""}">{t(lc)}{link}</span><br />'
    body = f"""  <main class="k-main wrap">
    <div class="k-bar">
      <a href="companies.html">{t(UI["section"])}</a>
      {TOGGLE}
    </div>
    <div class="k-gallery">
      {hero_art(c)}
      {shot(ph["product"], slug) if ph.get("product") else ""}
      {shot(ph["office"], slug) if ph.get("office") else ""}
    </div>
    <div class="k-id">
      {logo}
      <h1>{t(c["name"])}</h1>
    </div>
    <p class="k-tagline">{t(c["tagline"])}</p>
    <dl class="k-facts">{facts}</dl>

    <section class="k-sec">
      <h2>{t(UI["about"])}</h2>
      <p class="k-prose">{t(c["summary"])}{refs(c.get("summary_src", [1, 6]))}</p>
    </section>

    {leaders_sec}

    {domains_html}

    {record_sec}

    {timeline_sec}

    {related_sec}

    {exports_html}

    <section class="k-sec">
      <h2>{t(UI["sources"])}</h2>
      <ul class="k-sources">{sources}</ul>
      <p class="k-disclose">{t(c["disclosure"])}<br />{credit_html}{t(UI["checked"])} {t(c["last_checked"])}</p>
    </section>
  </main>"""
    title = f'{c["name"]["en"]} ({c["name"]["fa"]}) | Iranian Companies | Ditoman'
    main_file = c["photos"]["main"].get("file")
    return page(title, c["tagline"]["en"], f"{slug}.html", body,
                "draft" if c["status"] == "draft" else None,
                f"companies/{slug}/{main_file}" if main_file else "og-image.jpg").replace("</style>", LG_CSS + "</style>", 1)


KB_NOTE = {
    "fa": "نوآوری‌های فناورانه‌ی ایرانی؛ از داروی زیستی و تراشه تا اپ و پرداخت. «دانش‌بنیان» در ایران وضعیتی رسمی است که معاونت علمی و فناوری ریاست‌جمهوری می‌دهد. جز جایی که منبع خودش می‌گوید، این وضعیت را هنوز با فهرست رسمی تطبیق نداده‌ایم و روی هیچ شرکتی نمی‌گذاریم.",
    "en": "Iranian technology innovation, from biologic drugs and chips to apps and payments. “Knowledge-based” is an official status in Iran, granted by the Vice-Presidency for Science and Technology. Except where the source itself says so, we have not yet matched it against the official register and do not put it on any company.",
}


START_CSS = """.k-start { position: relative; overflow: hidden; margin: 0 0 56px; padding: 32px 28px 28px; border: 1px solid rgba(87, 217, 199, 0.28); border-radius: 24px; background: #192B2E; }
.k-start::before { content: ""; position: absolute; inset: 0 0 auto 0; height: 5px; background: linear-gradient(90deg, #57D9C7, #FFAD00); }
.k-start h2 { font-size: clamp(1.5rem, 3vw, 2rem); font-weight: 800; color: #F2F0E9; margin-top: 12px; }
.k-start > p { color: rgba(242, 240, 233, 0.72); max-width: 46em; margin-top: 10px; line-height: 1.85; }
.k-start-kicker { display: inline-block; font-size: 0.85rem; font-weight: 800; }
.k-start > .k-start-kicker { padding: 4px 12px; border-radius: 999px; background: #FFAD00; color: #101F22; }
.k-start-grid { display: grid; grid-template-columns: minmax(0, 5fr) minmax(0, 7fr); gap: 16px; margin-top: 24px; align-items: stretch; }
.k-start-main { display: flex; flex-direction: column; gap: 10px; padding: 24px; border-radius: 18px; background: #F2F0E9; color: #101F22; border: 1px solid #F2F0E9; box-shadow: 0 10px 30px rgba(0, 0, 0, 0.25); transition: transform .15s, box-shadow .15s; }
.k-start-main:hover { transform: translateY(-3px); box-shadow: 0 14px 36px rgba(0, 0, 0, 0.35); }
.k-start-main .k-start-kicker { color: #0B6C5D; }
.k-start-main h3 { font-size: 1.4rem; font-weight: 800; line-height: 1.5; color: #101F22; }
.k-start-main p { line-height: 1.85; color: #33474A; }
.k-start-main .k-go { margin-top: auto; align-self: flex-start; padding: 10px 20px; border-radius: 999px; background: #101F22; color: #F2F0E9; font-weight: 800; text-decoration: none !important; transition: background .15s, color .15s; }
.k-start-main:hover .k-go { background: #FFAD00; color: #101F22; }
.k-steps { list-style: none; display: grid; grid-template-columns: 1fr 1fr; gap: 10px; margin: 0; padding: 0; }
.k-steps a { display: flex; align-items: center; gap: 12px; height: 100%; padding: 12px 14px; border-radius: 14px; background: #101F22; color: #F2F0E9; border: 1px solid rgba(242, 240, 233, 0.12); transition: border-color .15s, transform .15s; }
.k-steps a:hover { border-color: #57D9C7; transform: translateY(-2px); }
.k-steps b { flex: none; width: 34px; height: 34px; border-radius: 50%; display: grid; place-items: center; background: #57D9C7; color: #101F22; font-weight: 800; }
.k-steps span.k-step-t { font-weight: 700; line-height: 1.6; }
.k-steps small { display: block; font-weight: 400; font-size: 0.82rem; color: rgba(242, 240, 233, 0.62); }
.k-steps .k-opt b { background: transparent; color: #FFAD00; border: 1.5px dashed #FFAD00; }
.k-steps .k-opt small { color: #FFAD00; }
@media (max-width: 860px) { .k-start { padding: 26px 16px 18px; } .k-start-grid { grid-template-columns: 1fr; } }
@media (max-width: 520px) { .k-steps { grid-template-columns: 1fr; } }
"""

START = {
    "kicker": {"fa": "پیش از فهرست شرکت‌ها", "en": "Before the company list"},
    "title": {"fa": "شروع کسب‌وکار در ایران: ثبت شرکت و مجوزها", "en": "Starting a business in Iran: registration and licences"},
    "intro": {
        "fa": "اگر می‌خواهید خودتان شرکتی ثبت کنید یا کسب‌وکاری راه بیندازید، مسیر رسمی این است: چه نهادی چه مجوزی می‌دهد، از کجا باید شروع کرد و هر مرحله در کدام سامانه انجام می‌شود.",
        "en": "If you want to register a company or start a business yourself, this is the official route: which body grants which licence, where to begin, and which portal handles each step.",
    },
    "card_kicker": {"fa": "راهنمای کامل", "en": "The full guide"},
    "card_title": {"fa": "راهنمای مجوزها: از ثبت شرکت تا مجوز هر رشته", "en": "Licence guide: from company registration to each sector's licence"},
    "card_text": {
        "fa": "نقشه‌ی وزارتخانه‌ها، سازمان‌ها و مجوزها در سه خط: هفت ایستگاه ورود، شش شاخه‌ی تخصصی و نهادهای عرضی؛ با نشانی سامانه‌ی رسمی هر مرحله.",
        "en": "The map of ministries, organisations and permits in three lines: seven entry stations, six sector branches and the cross-cutting bodies, with the official portal for each step.",
    },
    "card_go": {"fa": "راهنما را باز کنید", "en": "Open the guide"},
    "steps": [
        ("s1", {"fa": "کد فراگیر اتباع خارجی", "en": "Foreign national code"}, {"fa": "فقط اشخاص خارجی", "en": "foreign persons only"}),
        ("s2", {"fa": "ثبت شرکت", "en": "Company registration"}, {"fa": "اداره کل ثبت شرکت‌ها", "en": "Companies Registration Office"}),
        ("s3", {"fa": "پرونده‌ی مالیاتی و کد اقتصادی", "en": "Tax file and economic code"}, {"fa": "سازمان امور مالیاتی", "en": "National Tax Administration"}),
        ("s4", {"fa": "تأمین اجتماعی و پروانه‌ی کار", "en": "Social security and work permits"}, {"fa": "سازمان تأمین اجتماعی", "en": "Social Security Organisation"}),
        ("s5", {"fa": "کارت بازرگانی", "en": "Trade card"}, {"fa": "برای واردات و صادرات", "en": "for import and export"}),
        ("s6", {"fa": "مجوز سرمایه‌گذاری خارجی (فیپا)", "en": "Foreign investment licence (FIPPA)"}, {"fa": "اختیاری", "en": "optional"}),
        ("s7", {"fa": "مجوز تخصصی رشته", "en": "Sector licence"}, {"fa": "درگاه ملی مجوزها", "en": "National Permits Portal"}),
    ],
}

_FA_DIGITS = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")



# Scoped to the directory. Do not alter profiles, the homepage or global media fallbacks.
DC_DIR = DATA.parent / "company-directory"
DC_SECTIONS = json.loads((DC_DIR / "section-images.json").read_text(encoding="utf-8"))


def directory_heading(key, title):
    meta = DC_SECTIONS.get(key)
    heading = f'<h2>{t(title)}</h2>'
    if not meta:
        return heading
    caption = t({"fa": meta["alt_fa"], "en": meta["alt_en"]})
    # the caption says "archive" itself where the picture is one; say it here only when it does not
    dated = "آرشیوی" in meta["alt_fa"] or "مفهومی" in meta["alt_fa"]
    note = t({"fa": "تغییر اندازه" if dated else "عکس آرشیوی · تغییر اندازه", "en": "Resized" if dated else "Archive photograph · resized"})
    image_path = f'img/company-sections/{key}.webp'
    # Decorative alt because the localized full caption is adjacent and visible.
    return (f'{heading}<figure class="dc-photo">'
            f'<img src="{e(image_path)}" width="{int(meta["web_width"])}" height="{int(meta["web_height"])}" alt="" loading="lazy" decoding="async">'
            f'<figcaption><span>{caption}</span><br><span>{note}</span> · <a href="{e(meta["source"])}"><bdi class="dc-lat">{e(meta["author"])}</bdi></a>'
            f' · <a href="{e(meta["license_url"])}"><bdi class="dc-lat">{e(meta["license"])}</bdi></a></figcaption>'
            '</figure>')


DC_CSS = """
.k-dir .dc-photo{grid-column:1/-1;display:flex;align-items:center;gap:20px;min-width:0;margin:0 0 16px}
.k-dir .dc-photo img{width:min(36%,360px);height:210px;object-fit:cover;border-radius:4px;display:block;flex:none}
.k-dir .dc-photo figcaption{position:static;display:block;font:inherit;font-size:.85rem;line-height:1.75;color:inherit;margin:0;overflow-wrap:anywhere}
.k-dir .dc-photo a{color:inherit;text-decoration:underline}
.k-dir .dc-photo .dc-lat{font-family:Inter,Arial,sans-serif}
.k-dir .k-start .dc-photo{margin-top:12px;color:#fff}
@media(max-width:640px){.k-dir .dc-photo{display:grid;grid-template-columns:1fr;gap:8px}.k-dir .dc-photo img{width:100%;height:190px}.k-dir .dc-photo figcaption{font-size:.77rem}}
"""


def real_photo(c):
    m = c["photos"]["main"]
    return bool(m.get("file")) and not m.get("illustration")


def logo_art(c, cls=""):
    """A company without a photo of its own: its logo on a white card (1 Jan 2027; before, one drawing stood on many cards)."""
    img = f'<img src="companies/{e(c["slug"])}/{e(c["logo"])}" alt="{e(c["name"]["en"])} logo" loading="lazy" />'
    if c.get("logo_fa_only"):   # the mark is in Persian only: English pages get the name in type
        img = (f'<span class="i-fa k-lgi" lang="fa">{img}</span>'
               f'<span class="i-en k-lgn" lang="en">{e(c["name"]["en"])}</span>')
    cap = f'<figcaption>{t({"fa": "نشان شرکت", "en": "Company logo"})}</figcaption>' if cls else ""
    return f'<figure class="k-shot k-lg{" " + cls if cls else ""}">{img}{cap}</figure>'


def card_art(c):
    if real_photo(c):
        return shot(dict(c["photos"]["main"], file=card_file(c)), c["slug"])
    if c.get("logo"):
        return logo_art(c)
    return '<figure class="k-shot">' + name_tile(c) + '</figure>'


# one building or one company fills these pictures, so they say nothing about another company of the sector
SECTOR_HERO_NOT = {"knowledge", "holding", "banking"}


def hero_art(c):
    """The large picture of a record: its own photo, then its logo, then the archive picture of its sector, named as such."""
    if real_photo(c):
        return shot(c["photos"]["main"], c["slug"], "main")
    if c.get("logo"):
        return logo_art(c, "main")
    meta = None if c["sector"]["id"] in SECTOR_HERO_NOT else DC_SECTIONS.get(c["sector"]["id"])
    if not meta:
        return shot(c["photos"]["main"], c["slug"], "main")
    cut = lambda x: re.sub(r"\s*\((?:عکس آرشیوی|archive photograph)\)", "", x)
    cap = t({"fa": f'عکس آرشیوی این صنعت، نه این شرکت: {cut(meta["alt_fa"])}', "en": f'Archive photo of the sector, not of this company: {cut(meta["alt_en"])}'})
    credit = t({"fa": f'عکس: {meta["author"]}، ویکی‌انبار، {meta["license"]}', "en": f'Photo: {meta["author"]}, Wikimedia Commons, {meta["license"]}'})
    return (f'<figure class="k-shot main"><img src="img/company-sections/{c["sector"]["id"]}.webp" width="{int(meta["web_width"])}" height="{int(meta["web_height"])}" alt="" fetchpriority="high" />'
            f'<figcaption>{cap}<small class="k-credit">{credit} <a href="{e(meta["source"])}" target="_blank" rel="noopener noreferrer">↗</a></small></figcaption></figure>')


LG_CSS = """
.k-shot.k-lg{background:#fff}
.k-shot.k-lg img,.k-sector>.k-card .k-shot.k-lg img{object-fit:contain!important;padding:17%;box-sizing:border-box;background:#fff}
.k-shot.k-lg.main img{padding:9% 20%}
.k-lgn{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;padding:12%;text-align:center;font:800 1.15rem/1.4 Inter,Arial,sans-serif;color:#101F22}
html:not([data-lang="en"]) .k-lgn[lang=en]{display:none}
"""


def start_block():
    """Starting a business: the Iran Navigator guide, as a sub-section of Companies."""
    steps = "".join(
        f'<li{' class="k-opt"' if sid in ("s1", "s6") else ""}><a href="navigator.html#{sid}"><b>{t({"fa": str(n).translate(_FA_DIGITS), "en": str(n)})}</b>'
        f'<span class="k-step-t">{t(title)}<small>{t(sub)}</small></span></a></li>'
        for n, (sid, title, sub) in enumerate(START["steps"], 1))
    return (f'<section class="k-start" id="start"><span class="k-start-kicker">{t(START["kicker"])}</span>'
            f'{directory_heading("start", START["title"])}<p>{t(START["intro"])}</p>'
            f'<div class="k-start-grid"><a class="k-start-main" href="navigator.html">'
            f'<span class="k-start-kicker">{t(START["card_kicker"])}</span><h3>{t(START["card_title"])}</h3>'
            f'<p>{t(START["card_text"])}</p><span class="k-go">{t(START["card_go"])}</span></a>'
            f'<ol class="k-steps">{steps}</ol></div></section>')


def directory(companies):
    sectors = {}
    for c in companies:
        sectors.setdefault(c["sector"]["id"], {"name": c["sector"], "items": []})["items"].append(c)
    blocks = []
    ordered = sorted(sectors.values(), key=lambda s: 0 if s["name"]["id"] == "knowledge" else 1)
    for s in ordered:
        cards = "".join(
            f'<a class="k-card" href="{e(c["slug"])}.html">{card_art(c)}'
            f'<div class="k-card-body"><h3>{t(c["name"])}</h3><p>{t(c["tagline"])}</p>'
            f'<span class="k-go">{t(UI["open_card"])}</span></div></a>' for c in s["items"])
        note = ""
        if s["name"]["id"] == "knowledge":
            note = "<p class=\"k-how\">" + t(KB_NOTE) + "</p>"
        blocks.append(f'<section class="k-sector" id="{e(s["name"]["id"])}">{directory_heading(s["name"]["id"], s["name"])}{note}{cards}</section>')
    # a plain line of links to each sector (5 Dec 2026, SEO audit: directory grouped by sector)
    fa_n = lambda n: str(n).translate(str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹"))
    jump = " · ".join(f'<a href="#{e(s["name"]["id"])}">{t({"fa": s["name"]["fa"] + " (" + fa_n(len(s["items"])) + ")", "en": s["name"]["en"] + " (" + str(len(s["items"])) + ")"})}</a>' for s in ordered)
    blocks.insert(0, f'<p class="k-how">{jump}</p>')
    heading = {"fa": "معرفی شرکت‌های ایرانی", "en": "Meet Iran's companies"}
    intro = {
        "fa": "پرونده‌ی شرکت‌های ایرانی به فارسی و انگلیسی: سابقه، محصول، مدیران، آمار و منبع هر عدد.",
        "en": "Records of Iranian companies in Persian and English: history, products, leadership, figures, and a source for each number.",
    }
    how = {
        "fa": "کنار هر عدد نوشته‌ایم از کجا آمده: گفته‌ی خود شرکت، گزارش رسانه یا آمار مستقل. پرونده‌ها با هم کامل می‌شوند و هر شرکت بعد از بررسی منابعش اضافه می‌شود.",
        "en": "Each number says where it came from: the company itself, a press report, or independent data. Records grow over time, and a company is added once its sources are checked.",
    }
    body = f"""  <main class="k-dir wrap">
    <div class="k-bar" style="margin-top:24px"><span></span>{TOGGLE}</div>
    <div class="k-dhero">
      <h1>{t(heading)}</h1>
      <p>{t(intro)}</p>
      <p class="k-how">{t(how)}</p>
    </div>
    {start_block()}
    {"".join(blocks)}
  </main>"""
    draft = all(c["status"] == "draft" for c in companies)
    out = page("Iranian Companies | شرکت‌های ایرانی | Ditoman", intro["en"], "companies.html", body,
               "draft" if draft else None)
    return out.replace("</style>", START_CSS + DC_CSS + LG_CSS + "</style>", 1)


HOME_KB = ["cinnagen-pharma", "cafebazaar", "digikala", "snapp", "parse-semiconductor", "sina-robotics"]


def homepage(companies):
    """Update the homepage block. Both languages show together, like the rest of the homepage."""
    path = ROOT / ("classic.html" if (ROOT / "classic.html").exists() else "index.html")
    page_html = path.read_text(encoding="utf-8")
    kb = [c for c in companies if c["sector"]["id"] == "knowledge"]
    other = [c for c in companies if c["sector"]["id"] != "knowledge"]
    featured = [c for c in kb if c["slug"] in HOME_KB] + other[:6]
    cards = "".join(
        f'''
          <a class="co-card" href="{e(c["slug"])}.html">
            <div class="co-art">{c_image(c)}</div>
            <div class="co-body">
              <span class="co-sector">{e(c["sector"]["en"])} <span lang="fa">{e(c["sector"]["fa"])}</span></span>
              <h3>{e(c["name"]["en"])} <span lang="fa">{e(c["name"]["fa"])}</span></h3>
              <p>{e(c["tagline"]["en"])}</p>
              <p class="co-fa" lang="fa">{e(c["tagline"]["fa"])}</p>
              <span class="co-go">View the record</span>
            </div>
          </a>''' for c in featured)
    block = f'''<!-- companies:start -->
    <section class="block" id="companies">
      <div class="wrap">
        <div class="head">
          <h2>Meet Iran's companies<span lang="fa">معرفی شرکت‌های ایرانی</span></h2>
          <p>History, products, leadership and figures, sector by sector, with a source for each number.</p>
        </div>
        <div class="co-grid">{cards}
        </div>
        <p class="co-all"><a class="btn btn-ghost" href="companies.html">See all companies</a></p>
      </div>
    </section>
    <!-- companies:end -->'''
    if "<!-- companies:start -->" in page_html:
        page_html = re.sub(r"<!-- companies:start -->.*?<!-- companies:end -->", lambda m: block, page_html, flags=re.S)
    else:
        page_html = page_html.replace('<section class="block" id="story">', block + '\n\n    <section class="block" id="story">', 1)
    path.write_text(page_html, encoding="utf-8")


def name_tile(c):
    """Square card art for a company with no photo or logo yet: its name set in type.
    Clearly a name card, not a picture of the company."""
    words = c["name"]["fa"].split()
    lines, cur = [], ""
    for w in words:
        if cur and len(cur) + 1 + len(w) > 13:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}".strip()
    lines.append(cur)
    lines = lines[:3]
    longest = max(len(x) for x in lines)
    size = 56 if longest <= 8 else 46 if longest <= 11 else 38
    lh = size * 1.35
    y0 = 200 - (len(lines) - 1) * lh / 2 + size * 0.35
    fa = "".join(f'<text x="200" y="{y0 + i * lh:.0f}">{e(x)}</text>' for i, x in enumerate(lines))
    en = e(c["name"]["en"])
    en_size = 17 if len(en) <= 30 else 14
    # English name wrapped for the English version of the tile (no Persian in it)
    ew, elines, ecur = c["name"]["en"].split(), [], ""
    for w in ew:
        if ecur and len(ecur) + 1 + len(w) > 16:
            elines.append(ecur)
            ecur = w
        else:
            ecur = f"{ecur} {w}".strip()
    elines.append(ecur)
    elines = elines[:3]
    esize = 44 if max(len(x) for x in elines) <= 10 else 34 if max(len(x) for x in elines) <= 14 else 28
    elh = esize * 1.25
    ey0 = 200 - (len(elines) - 1) * elh / 2 + esize * 0.35
    en_big = "".join(f'<text x="200" y="{ey0 + i * elh:.0f}">{e(x)}</text>' for i, x in enumerate(elines))
    return (
        '<svg viewBox="0 0 400 400" preserveAspectRatio="xMidYMid meet" role="img" '
        f'aria-label="{e(c["name"]["en"])}">'
        '<rect width="400" height="400" fill="#f3efe5"/>'
        '<rect x="14" y="14" width="372" height="372" rx="16" fill="none" stroke="#101f22" stroke-opacity=".12"/>'
        '<path d="M170 86h60" stroke="#f2a01f" stroke-width="3" stroke-linecap="round"/>'
        '<g class="i-fa" lang="fa">'
        f'<text x="200" y="64" text-anchor="middle" font-family="IRANYekanX, Tahoma, sans-serif" font-size="19" font-weight="700" fill="#0b5f54" direction="rtl">{e(c["sector"]["fa"])}</text>'
        f'<g text-anchor="middle" font-family="IRANYekanX, Tahoma, sans-serif" font-size="{size}" font-weight="800" fill="#101f22" direction="rtl">{fa}</g>'
        f'<text x="200" y="346" text-anchor="middle" font-family="Inter, -apple-system, Segoe UI, Roboto, sans-serif" font-size="{en_size}" font-weight="600" fill="#5b6b68" letter-spacing=".02em">{en}</text>'
        '</g>'
        '<g class="i-en" lang="en">'
        f'<text x="200" y="64" text-anchor="middle" font-family="Inter, -apple-system, Segoe UI, Roboto, sans-serif" font-size="17" font-weight="700" fill="#0b5f54">{e(c["sector"]["en"])}</text>'
        f'<g text-anchor="middle" font-family="Inter, -apple-system, Segoe UI, Roboto, sans-serif" font-size="{esize}" font-weight="800" fill="#101f22">{en_big}</g>'
        '</g>'
        '</svg>'
    )


def c_image(c):
    photo = c["photos"]["main"]
    if photo.get("file"):
        return f'<img src="companies/{e(c["slug"])}/{e(card_file(c))}" alt="{e(photo["alt"]["en"])}" loading="lazy" />'
    return name_tile(c)


def card_file(c):
    """Cards use the square version of the cover when there is one."""
    sq = ROOT / "companies" / c["slug"] / "card.webp"
    return "card.webp" if sq.exists() else c["photos"]["main"]["file"]


def main():
    companies = sorted((json.loads(f.read_text(encoding="utf-8")) for f in DATA.glob("*.json")),
                       key=lambda c: c["slug"])
    for c in companies:
        (ROOT / f'{c["slug"]}.html').write_text(company_page(c), encoding="utf-8")
    (ROOT / "companies.html").write_text(directory(companies), encoding="utf-8")
    homepage(companies)
    print(f"{len(companies)} companies")


if __name__ == "__main__":
    main()
    import lang_unify
    lang_unify.main()
