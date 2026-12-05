#!/usr/bin/env python3
"""Build the Art & Culture encyclopedia pages from data/artists, data/artworks, data/museums and data/art-culture.

    python3 scripts/art/build.py

Only records with "status": "verified" get a page; everything else stays in the database (not built, so never in the
sitemap). Pages are bilingual (Persian and English in one file, like the company records) and use the company-record
look, header and footer, so the section matches the site. build_en_pages.py then makes the .en.html twins, and the
usual chain (build_seo, build_search, build_links) adds metadata, hreflang, the sitemap and internal links.

Writes:
  art-artists.html, art-works.html, art-museums.html, art-styles.html      index pages with search and filters
  artist-<id>-<slug>.html, artwork-<id>-<slug>.html, museum-<slug>.html     one page per verified record
  data/art-culture/index.json                                              the verified records, for search and SEO
Every page name carries the record's permanent id, so the address never changes when a name is corrected.
"""
import html, json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import build_companies as K  # noqa: E402  (shared look: CSS, header and footer, language toggle)

DATA = ROOT / "data"
TAX = json.loads((DATA / "art-culture" / "taxonomy.json").read_text(encoding="utf-8"))
MEDIA = json.loads((DATA / "art-culture" / "media.json").read_text(encoding="utf-8")) if (DATA / "art-culture" / "media.json").exists() else {}
LANGS = ("fa", "en")
e = K.e

UI = {
    "section": {"fa": "هنر، فرهنگ و میراث", "en": "Arts, culture and heritage"},
    "artists": {"fa": "هنرمندان", "en": "Artists"},
    "works": {"fa": "آثار", "en": "Artworks"},
    "museums": {"fa": "موزه‌ها و گالری‌ها", "en": "Museums and galleries"},
    "styles": {"fa": "تاریخ و سبک‌های هنری", "en": "Art history and styles"},
    "field": {"fa": "رشته", "en": "Field"},
    "country": {"fa": "کشور", "en": "Country"},
    "period": {"fa": "دوره", "en": "Period"},
    "style": {"fa": "سبک", "en": "Style"},
    "all": {"fa": "همه", "en": "All"},
    "search": {"fa": "جست‌وجوی نام", "en": "Search by name"},
    "born": {"fa": "تولد", "en": "Born"},
    "died": {"fa": "درگذشت", "en": "Died"},
    "life": {"fa": "وضعیت", "en": "Status"},
    "living": {"fa": "زنده (بررسی‌شده)", "en": "Living (checked)"},
    "deceased": {"fa": "درگذشته", "en": "Deceased"},
    "about": {"fa": "درباره", "en": "About"},
    "creator": {"fa": "خالق", "en": "Creator"},
    "date": {"fa": "تاریخ", "en": "Date"},
    "medium": {"fa": "جنس و روش", "en": "Medium"},
    "size": {"fa": "اندازه", "en": "Dimensions"},
    "where": {"fa": "محل نگهداری", "en": "Where it is"},
    "city": {"fa": "شهر", "en": "City"},
    "founded": {"fa": "گشایش", "en": "Opened"},
    "id": {"fa": "شناسه‌ی دائمی", "en": "Permanent ID"},
    "ranking": {"fa": "رتبه در رشته", "en": "Rank in field"},
    "rank_note": {"fa": "رتبه‌بندی فقط درون هر رشته انجام می‌شود و تا کامل شدن منابع، رتبه‌ی قطعی منتشر نمی‌شود.",
                  "en": "Rankings are made only within each field, and no final rank is published until the sources are complete."},
    "more_works": {"fa": "اثر دیگر این هنرمند در بانک ما در حال بررسی است.", "en": "more works by this artist are in our database, being checked."},
    "works_here": {"fa": "آثار این دانشنامه در این موزه", "en": "Works in this encyclopedia held here"},
    "related": {"fa": "در همین دانشنامه", "en": "Also in this encyclopedia"},
    "sources": {"fa": "منابع", "en": "Sources"},
    "image": {"fa": "تصویر", "en": "Image"},
    "checked": {"fa": "آخرین بررسی:", "en": "Last checked:"},
    "no_image": {"fa": "تصویر آزاد برای این اثر هنوز پیدا نشده است.", "en": "No freely licensed image of this work has been found yet."},
    "open": {"fa": "دیدن", "en": "Open"},
    "none": {"fa": "موردی با این فیلترها نیست.", "en": "Nothing matches these filters."},
    "count_note": {"fa": "رکوردهای تأییدشده؛ بقیه پس از بررسی منابع اضافه می‌شوند.",
                   "en": "verified records; the rest are added once their sources are checked."},
}


def L(obj, lang):
    """A label in one language, falling back to English (the other eight site languages come later as keys)."""
    if obj is None:
        return ""
    if isinstance(obj, str):
        return obj
    return obj.get(lang) or obj.get("en") or obj.get("fa") or ""


def t(obj):
    return "".join(f'<span class="i-{l}" lang="{l}">{e(L(obj, l))}</span>' for l in LANGS)


def fa_digits(s):
    return str(s).translate(str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹"))


def load(kind):
    out = {}
    for f in sorted((DATA / kind).glob("*.json")):
        r = json.loads(f.read_text(encoding="utf-8"))
        out[r["id"]] = r
    return out


ARTISTS, WORKS, MUSEUMS = load("artists"), load("artworks"), load("museums")
V_A = {k: v for k, v in ARTISTS.items() if v["status"] == "verified"}
V_W = {k: v for k, v in WORKS.items() if v["status"] == "verified"}
V_M = {k: v for k, v in MUSEUMS.items() if v["status"] == "verified"}


def href(r):
    if r["id"].startswith("A"):
        return f'artist-{r["id"].lower()}-{r["slug"]}.html'
    if r["id"].startswith("W"):
        return f'artwork-{r["id"].lower()}-{r["slug"]}.html'
    return f'museum-{r["slug"]}.html'


def name_of(r):
    return r.get("name") or r.get("title")


def tax(kind, key):
    return TAX[kind].get(key, {"fa": key, "en": key})


def figure(rid, alt, cls="main", contain=False):
    m = MEDIA.get(rid)
    if not m:
        return f'<figure class="k-shot {cls} art-empty"><p>{t(UI["no_image"])}</p></figure>'
    credit = m.get("author") or m.get("credit") or ""
    lic = m.get("license", "")
    link = m.get("page") or m.get("url") or ""
    cap = (f'{t(alt)}<small class="k-credit">{e(credit)} · {e(lic)}'
           + (f' · <a href="{e(link)}" target="_blank" rel="noopener noreferrer">{"Commons" if m["source"] == "commons" else "The Met"}</a>' if link else "")
           + "</small>")
    return (f'<figure class="k-shot {cls}{" art-contain" if contain else ""}"><img src="assets/art/{e(rid)}.webp" '
            f'alt="{e(L(alt, "en"))}" loading="lazy" /><figcaption>{cap}</figcaption></figure>')


def sources_html(r, extra=()):
    rows = list(r.get("sources", [])) + list(extra)
    items = "".join(
        f'<li id="src{i}"><span>[{i}]</span><a href="{e(s["url"])}" target="_blank" rel="noopener noreferrer">{e(s.get("title") or s["url"])}</a></li>'
        for i, s in enumerate(rows, 1))
    return f'<ul class="k-sources">{items}</ul>'


def refs(ids):
    return K.refs(ids) if ids else ""


def fact(label, value, src=None):
    return f'<div><dt>{t(label)}</dt><dd>{value}{refs(src or [])}</dd></div>'


def card(r, sub):
    img = (f'<figure class="k-shot"><img src="assets/art/{e(r["id"])}.webp" alt="{e(L(name_of(r), "en"))}" loading="lazy" /></figure>'
           if r["id"] in MEDIA else '<figure class="k-shot art-empty"></figure>')
    return (f'<a class="k-card" href="{href(r)}">{img}<div class="k-card-body"><h3>{t(name_of(r))}</h3>'
            f'<p>{t(sub)}</p><span class="k-go">{t(UI["open"])}</span></div></a>')


def years(r):
    b, d = r.get("born"), r.get("died")
    if not b:
        return None
    return {"fa": fa_digits(b) + (f"–{fa_digits(d)}" if d else ""), "en": str(b) + (f"–{d}" if d else "")}


def artist_sub(a):
    parts = [tax("fields", a["field"])] + [tax("countries", c) for c in a["countries"]]
    y = years(a)
    out = {l: " · ".join(L(p, l) for p in parts) for l in LANGS}
    if y:
        out = {l: out[l] + " · " + y[l] for l in LANGS}
    return out


def work_sub(w):
    who = (w.get("creator_label") or {"fa": w["creator"]["text"], "en": w["creator"]["text"]})
    return {l: " · ".join(x for x in (L(who, l), L(w.get("date"), l)) if x) for l in LANGS}


META = {}
SCHEMA = {}


def schema_for(r):
    """schema.org entity for a record page; build_seo.py puts it in the page's JSON-LD graph."""
    sid = "https://ditoman.com/" + href(r) + "#entity"
    srcs = [x["url"] for x in r.get("sources", []) if x.get("url", "").startswith("http")]
    img = ("https://ditoman.com/assets/art/" + r["id"] + ".webp") if r["id"] in MEDIA else None
    if r["id"].startswith("A"):
        d = {"@type": "Person", "@id": sid, "name": r["name"]["en"], "alternateName": r["name"]["fa"], "identifier": r["id"],
             "jobTitle": tax("fields", r["field"])["en"], "nationality": [tax("countries", c)["en"] for c in r["countries"]], "sameAs": srcs[:2]}
        if r.get("born"):
            d["birthDate"] = str(r["born"])
        if r.get("died"):
            d["deathDate"] = str(r["died"])
    elif r["id"].startswith("W"):
        d = {"@type": "VisualArtwork" if r["field"] not in ("architecture",) else "LandmarksOrHistoricalBuildings", "@id": sid,
             "name": r["title"]["en"], "alternateName": r["title"]["fa"], "identifier": r["id"], "sameAs": srcs[:2]}
        creators = [V_A[x] for x in r["creator"]["artists"] if x in V_A]
        if d["@type"] == "VisualArtwork":
            if creators:
                d["creator"] = [{"@type": "Person", "name": c["name"]["en"], "url": "https://ditoman.com/" + href(c)} for c in creators]
            elif r.get("creator_person"):
                d["creator"] = {"@type": "Person", "name": r["creator_person"]}
            if r.get("date"):
                d["dateCreated"] = r["date"]["en"]
            if r.get("medium"):
                d["artMedium"] = r["medium"]["en"]
            if r.get("museum") in V_M:
                m = V_M[r["museum"]]
                d["isPartOf"] = {"@type": "Museum", "name": m["name"]["en"], "url": "https://ditoman.com/" + href(m)}
        else:
            d["description"] = r["tagline"]["en"]
            if r.get("location"):
                d["address"] = r["location"]["en"]
    else:
        d = {"@type": "Museum", "@id": sid, "name": r["name"]["en"], "alternateName": r["name"]["fa"], "identifier": r["id"],
             "address": {"@type": "PostalAddress", "addressLocality": r["city"]["en"], "addressCountry": r["country"].upper()}, "sameAs": srcs[:1]}
    if img:
        d["image"] = img
    return d


def chrome_page(title_fa, title_en, desc, path, body, extra_css="", desc_en=None):
    META[path] = {"fa": {"title": title_fa, "desc": desc}, "en": {"title": title_en, "desc": desc_en or desc}}
    out = K.page(title_fa, desc, path, body)
    out = out.replace("</style>", ART_CSS + extra_css + "</style>", 1)
    # the section belongs under culture in the main menu, not under Iran Navigator
    out = out.replace('<a href="iran.html" class="active">', '<a href="iran.html">', 1)
    return out


ART_CSS = """
.art-contain img { object-fit: contain !important; background: #FBF6EF; }
.art-empty { display: grid; place-items: center; background: #FBF6EF; border: 1px solid var(--line); }
.art-empty p { max-width: 22em; text-align: center; color: var(--muted); padding: 16px; font-size: 0.95rem; }
.art-filters { display: flex; flex-wrap: wrap; gap: 10px; align-items: center; margin: 8px 0 26px; }
.art-filters select, .art-filters input { font: inherit; padding: 9px 12px; border: 1px solid var(--line-strong, #E2D5C5); border-radius: 4px; background: #fff; color: #090909; min-width: 0; max-width: 100%; }
.art-filters input { flex: 1 1 100%; }
.art-filters select { flex: 1 1 170px; }
.art-count { color: var(--muted); font-size: 0.95rem; margin: 0 0 16px; }
.art-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(240px, 1fr)); gap: 16px; }
.art-grid .k-card { grid-template-columns: 1fr; }
.art-grid .k-card .k-shot { position: relative; height: 240px; min-height: 0; background: #FBF6EF; }
.art-grid .k-card .k-shot img { position: absolute !important; inset: 0 !important; width: 100% !important; height: 100% !important; max-height: none !important; object-fit: contain !important; padding: 10px; box-sizing: border-box; aspect-ratio: auto !important; }
.art-grid .k-card-body h3 { font-size: 1.35rem !important; }
.art-id { color: var(--muted); font-size: 0.9rem; margin-top: 4px; direction: ltr; display: inline-block; }
.art-list { list-style: none; max-width: 46em; }
.art-list li { padding: 12px 0; border-bottom: 1px solid var(--line); }
.art-list b { display: block; }
@media (max-width: 720px) { .art-grid { grid-template-columns: minmax(0, 1fr); } }
"""


def base_body(crumb, inner):
    return f"""  <main class="k-main wrap">
    <div class="k-bar">
      <span><a href="culture.html">{t(UI["section"])}</a>{(' › ' + crumb) if crumb else ''}</span>
      {K.TOGGLE}
    </div>
{inner}
  </main>"""


def disclosure(r):
    return (f'<p class="k-disclose">{t(r["disclosure"]) if r.get("disclosure") else ""}<br />'
            f'{t(UI["id"])}: <span class="art-id">{e(r["id"])}</span> · {t(UI["checked"])} {t(r["last_checked"])}</p>')


def artist_page(a):
    works = [V_W[w] for w in a["works"] if w in V_W]
    pending = len([w for w in a["works"] if w not in V_W])
    life = UI["living"] if a["life"]["status"] == "living" else UI["deceased"]
    facts = [fact(UI["field"], t(tax("fields", a["field"]))),
             fact(UI["country"], " · ".join(t(tax("countries", c)) for c in a["countries"]))]
    if a.get("born"):
        facts.append(fact(UI["born"], t({"fa": fa_digits(a["born"]) + (("، " + a["born_place"]["fa"]) if a.get("born_place") else ""),
                                          "en": str(a["born"]) + ((", " + a["born_place"]["en"]) if a.get("born_place") else "")}), a.get("born_src")))
    if a.get("died"):
        facts.append(fact(UI["died"], t({"fa": fa_digits(a["died"]), "en": str(a["died"])}), a.get("died_src")))
    facts.append(fact(UI["life"], t(life)))
    if a.get("styles"):
        facts.append(fact(UI["style"], " · ".join(t(tax("styles", s)) for s in a["styles"])))
    cards = "".join(card(w, work_sub(w)) for w in works)
    more = (f'<p class="k-how">{fa_digits(pending) if False else ""}<span class="i-fa" lang="fa">{fa_digits(pending)} {e(UI["more_works"]["fa"])}</span>'
            f'<span class="i-en" lang="en">{pending} {e(UI["more_works"]["en"])}</span></p>') if pending else ""
    highlights = "".join(f'<li><b>{t(h["title"])}</b>{t(h["text"])}{refs(h.get("src"))}</li>' for h in a.get("highlights", []))
    inner = f"""    <div class="k-gallery">{figure(a["id"], a["name"])}</div>
    <div class="k-id"><h1>{t(a["name"])}</h1></div>
    <p class="k-tagline">{t(a["tagline"])}</p>
    <dl class="k-facts">{''.join(facts)}</dl>
    <section class="k-sec"><h2>{t(UI["about"])}</h2><p class="k-prose">{t(a["summary"])}{refs(a.get("summary_src"))}</p></section>
    {f'<section class="k-sec"><h2>{t(a["highlights_title"])}</h2><ul class="art-list">{highlights}</ul></section>' if highlights else ''}
    {f'<section class="k-sec"><h2>{t(UI["works"])}</h2><div class="art-grid">{cards}</div>{more}</section>' if cards or more else ''}
    <section class="k-sec"><h2>{t(UI["ranking"])}</h2><p class="k-prose">{t(UI["rank_note"])}</p></section>
    <section class="k-sec"><h2>{t(UI["sources"])}</h2>{sources_html(a)}{disclosure(a)}</section>"""
    crumb = f'<a href="art-artists.html">{t(UI["artists"])}</a>'
    return chrome_page(f'{a["name"]["fa"]}: زندگی و آثار | دیتومان', f'{a["name"]["en"]}: Life and Work | Ditoman',
                       L(a["meta"], "fa"), href(a), base_body(crumb, inner), desc_en=L(a["meta"], "en"))


def work_page(w):
    facts = []
    creators = [V_A[x] for x in w["creator"]["artists"] if x in V_A]
    who = " · ".join(f'<a href="{href(c)}">{t(c["name"])}</a>' for c in creators) or t(w.get("creator_label") or {"fa": w["creator"]["text"], "en": w["creator"]["text"]})
    facts.append(fact(UI["creator"], who))
    if w.get("date"):
        facts.append(fact(UI["date"], t(w["date"]), w.get("date_src")))
    if w.get("medium"):
        facts.append(fact(UI["medium"], t(w["medium"]), w.get("medium_src")))
    if w.get("dimensions"):
        facts.append(fact(UI["size"], t(w["dimensions"]), w.get("dimensions_src")))
    if w.get("museum") and w["museum"] in V_M:
        m = V_M[w["museum"]]
        facts.append(fact(UI["where"], f'<a href="{href(m)}">{t(m["name"])}</a>'))
    elif w.get("location"):
        facts.append(fact(UI["where"], t(w["location"])))
    if w.get("period"):
        facts.append(fact(UI["period"], t(tax("periods", w["period"]))))
    if w.get("style"):
        facts.append(fact(UI["style"], t(tax("styles", w["style"]))))
    related = [x for x in V_W.values() if x["id"] != w["id"] and (
        set(x["creator"]["artists"]) & set(w["creator"]["artists"]) or (w.get("museum") and x.get("museum") == w["museum"])
        or (w.get("style") and x.get("style") == w["style"]))][:6]
    rel = "".join(card(x, work_sub(x)) for x in related)
    contain = w["field"] not in ("architecture",)
    inner = f"""    <div class="k-gallery">{figure(w["id"], w["title"], contain=contain)}</div>
    <div class="k-id"><h1>{t(w["title"])}</h1></div>
    <p class="k-tagline">{t(w["tagline"])}</p>
    <dl class="k-facts">{''.join(facts)}</dl>
    <section class="k-sec"><h2>{t(UI["about"])}</h2><p class="k-prose">{t(w["summary"])}{refs(w.get("summary_src"))}</p></section>
    {f'<section class="k-sec"><h2>{t(UI["related"])}</h2><div class="art-grid">{rel}</div></section>' if rel else ''}
    <section class="k-sec"><h2>{t(UI["sources"])}</h2>{sources_html(w)}{disclosure(w)}</section>"""
    crumb = f'<a href="art-works.html">{t(UI["works"])}</a>'
    return chrome_page(f'{w["title"]["fa"]}: معرفی اثر | دیتومان', f'{w["title"]["en"]}: About the Work | Ditoman',
                       L(w["meta"], "fa"), href(w), base_body(crumb, inner), desc_en=L(w["meta"], "en"))


def museum_page(m):
    works = [w for w in V_W.values() if w.get("museum") == m["id"]]
    facts = [fact(UI["city"], t(m["city"])), fact(UI["country"], t(tax("countries", m["country"])))]
    if m.get("founded"):
        facts.append(fact(UI["founded"], t({"fa": fa_digits(m["founded"]), "en": str(m["founded"])}), m.get("founded_src")))
    cards = "".join(card(w, work_sub(w)) for w in works)
    inner = f"""    <div class="k-gallery">{figure(m["id"], m["name"])}</div>
    <div class="k-id"><h1>{t(m["name"])}</h1></div>
    <p class="k-tagline">{t(m["tagline"])}</p>
    <dl class="k-facts">{''.join(facts)}</dl>
    <section class="k-sec"><h2>{t(UI["about"])}</h2><p class="k-prose">{t(m["summary"])}{refs(m.get("summary_src"))}</p></section>
    {f'<section class="k-sec"><h2>{t(UI["works_here"])}</h2><div class="art-grid">{cards}</div></section>' if cards else ''}
    <section class="k-sec"><h2>{t(UI["sources"])}</h2>{sources_html(m)}{disclosure(m)}</section>"""
    crumb = f'<a href="art-museums.html">{t(UI["museums"])}</a>'
    return chrome_page(f'{m["name"]["fa"]}: معرفی موزه | دیتومان', f'{m["name"]["en"]}: Museum Guide | Ditoman',
                       L(m["meta"], "fa"), href(m), base_body(crumb, inner), desc_en=L(m["meta"], "en"))


def periods_of(r):
    return [r["period"]] if r.get("period") else r.get("periods", [])


def styles_of(r):
    return [r["style"]] if r.get("style") else r.get("styles", [])


def entry(r):
    """What the filter script needs about one record."""
    countries = r.get("countries") or ([V_M[r["museum"]]["country"]] if r.get("museum") in V_M else [])
    return {"id": r["id"], "u": href(r), "fa": L(name_of(r), "fa"), "en": L(name_of(r), "en"), "field": r.get("field", ""),
            "group": r.get("group", ""), "countries": countries, "periods": periods_of(r), "styles": styles_of(r)}


FILTER_JS = """
<script>
(function () {
  var box = document.getElementById("art-filter"); if (!box) return;
  var data = JSON.parse(document.getElementById("art-data").textContent);
  var cards = {}; document.querySelectorAll("[data-art]").forEach(function (c) { cards[c.getAttribute("data-art")] = c; });
  var q = new URLSearchParams(location.search);
  ["field", "country", "period", "style", "group"].forEach(function (k) {
    var s = box.querySelector('[name="' + k + '"]'); if (s && q.get(k)) s.value = q.get(k).split(",").length > 1 ? "" : q.get(k);
  });
  var multi = (q.get("field") || "").split(",").filter(Boolean);
  function run() {
    var f = {}; box.querySelectorAll("select").forEach(function (s) { f[s.name] = s.value; });
    var text = (box.querySelector("input").value || "").trim().toLowerCase(); var n = 0;
    data.forEach(function (r) {
      var ok = (!f.field || r.field === f.field) && (f.field || !multi.length || multi.indexOf(r.field) >= 0)
        && (!f.country || r.countries.indexOf(f.country) >= 0) && (!f.period || r.periods.indexOf(f.period) >= 0)
        && (!f.style || r.styles.indexOf(f.style) >= 0) && (!f.group || r.group === f.group)
        && (!text || (r.fa + " " + r.en).toLowerCase().indexOf(text) >= 0);
      cards[r.id].hidden = !ok; if (ok) n++;
    });
    document.getElementById("art-n").textContent = n;
    document.getElementById("art-none").hidden = n > 0;
  }
  function lang() {
    if ((document.documentElement.lang || "").slice(0, 2) === "en") return "en";
    return document.body.getAttribute("data-lang") === "en" ? "en" : "fa";
  }
  function labels() {
    var l = lang();
    box.querySelectorAll("option").forEach(function (o) { o.textContent = o.getAttribute("data-" + l); });
    var i = box.querySelector("input"); i.placeholder = i.getAttribute("data-" + l);
  }
  new MutationObserver(labels).observe(document.body, { attributes: true, attributeFilter: ["data-lang"] });
  box.addEventListener("input", function (ev) { if (ev.target.name === "field") multi = []; run(); });
  labels(); run();
})();
</script>
"""


def opt(value, label):
    return f'<option value="{e(value)}" data-fa="{e(L(label, "fa"))}" data-en="{e(L(label, "en"))}">{e(L(label, "fa"))}</option>'


def select(name, label, options):
    head = {l: f'{L(label, l)}: {L(UI["all"], l)}' for l in LANGS}
    return f'<select name="{name}" aria-label="{e(label["en"])}">{opt("", head)}{"".join(opt(k, v) for k, v in options)}</select>'


def index_page(path, title, intro, records, sub, kinds):
    entries = [entry(r) for r in records]
    used = {k: sorted({v for x in entries for v in (x["countries"] if k == "country" else x["periods"] if k == "period" else x["styles"] if k == "style" else [x["field"]])}) for k in kinds}
    names = {"field": "fields", "country": "countries", "period": "periods", "style": "styles"}
    labels = {"field": UI["field"], "country": UI["country"], "period": UI["period"], "style": UI["style"]}
    selects = "".join(select(k, labels[k], [(v, tax(names[k], v)) for v in used[k]]) for k in kinds)
    group_sel = (f'<select name="group" aria-label="Region">{opt("", {"fa": "ایران و جهان", "en": "Iran and the world"})}'
                 f'{opt("iran", {"fa": "ایران", "en": "Iran"})}{opt("world", {"fa": "جهان", "en": "World"})}</select>')
    cards = "".join(card(r, sub(r)).replace('<a class="k-card"', f'<a class="k-card" data-art="{e(r["id"])}"', 1) for r in records)
    data = json.dumps(entries, ensure_ascii=False).replace("</", "<\\/")
    inner = f"""    <div class="k-dhero"><h1>{t(title)}</h1><p>{t(intro)}</p></div>
    <div class="art-filters" id="art-filter"><input type="search" aria-label="Search" placeholder="{e(UI["search"]["fa"])}" data-fa="{e(UI["search"]["fa"])}" data-en="{e(UI["search"]["en"])}" />{selects}{group_sel}</div>
    <p class="art-count"><span id="art-n">{len(records)}</span> <span class="i-fa" lang="fa">{e(UI["count_note"]["fa"])}</span><span class="i-en" lang="en">{e(UI["count_note"]["en"])}</span></p>
    <p class="k-how" id="art-none" hidden>{t(UI["none"])}</p>
    <div class="art-grid">{cards}</div>
    <script type="application/json" id="art-data">{data}</script>"""
    body = base_body("", inner).replace('class="k-main wrap"', 'class="k-main k-dir wrap"', 1)
    out = chrome_page(f'{title["fa"]} | دیتومان', f'{title["en"]} | Ditoman', intro["fa"], path, body, desc_en=intro["en"])
    return out.replace("</body>", FILTER_JS + "</body>", 1)


def styles_page():
    rows = []
    for key, p in TAX["periods"].items():
        ws = [w for w in V_W.values() if w.get("period") == key]
        as_ = [a for a in V_A.values() if key in a.get("periods", [])]
        if not ws and not as_:
            continue
        links = " · ".join(f'<a href="{href(r)}">{t(name_of(r))}</a>' for r in as_ + ws)
        rows.append(f'<li><b>{t(p)} <span class="art-id">{e(p["range"])}</span></b>{links}</li>')
    style_rows = []
    for key, s in TAX["styles"].items():
        ws = [r for r in list(V_A.values()) + list(V_W.values()) if key in styles_of(r)]
        if ws:
            style_rows.append(f'<li><b><a href="art-works.html?style={e(key)}">{t(s)}</a></b>'
                              + " · ".join(f'<a href="{href(r)}">{t(name_of(r))}</a>' for r in ws) + "</li>")
    intro = {"fa": "دوره‌ها و سبک‌های هنری، از هنر باستانی ایران تا معماری امروز؛ هر دوره با هنرمندان و آثار تأییدشده‌ی همین دانشنامه.",
             "en": "Art periods and styles, from ancient Iranian art to today's architecture; each with the verified artists and works in this encyclopedia."}
    title = UI["styles"]
    inner = f"""    <div class="k-dhero"><h1>{t(title)}</h1><p>{t(intro)}</p></div>
    <section class="k-sec"><h2>{t(UI["period"])}</h2><ul class="art-list">{''.join(rows)}</ul></section>
    <section class="k-sec"><h2>{t(UI["style"])}</h2><ul class="art-list">{''.join(style_rows)}</ul></section>"""
    body = base_body("", inner).replace('class="k-main wrap"', 'class="k-main k-dir wrap"', 1)
    return chrome_page(f'{title["fa"]} | دیتومان', f'{title["en"]} | Ditoman', intro["fa"], "art-styles.html", body, desc_en=intro["en"])


def main():
    written = []
    for r in list(V_A.values()) + list(V_W.values()) + list(V_M.values()):
        SCHEMA[href(r)] = schema_for(r)
    for a in V_A.values():
        (ROOT / href(a)).write_text(artist_page(a), encoding="utf-8"); written.append(href(a))
    for w in V_W.values():
        (ROOT / href(w)).write_text(work_page(w), encoding="utf-8"); written.append(href(w))
    for m in V_M.values():
        (ROOT / href(m)).write_text(museum_page(m), encoding="utf-8"); written.append(href(m))
    pages = {
        "art-artists.html": index_page("art-artists.html", {"fa": "هنرمندان جهان", "en": "World artists"},
                                       {"fa": "هنرمندان ایرانی و جهانی در رشته‌های نقاشی، مجسمه، معماری، موسیقی و سینما؛ با منبع برای هر نکته. جست‌وجو کنید یا بر اساس رشته، کشور، دوره و سبک فیلتر کنید.",
                                        "en": "Iranian and world artists in painting, sculpture, architecture, music and cinema, with a source for every fact. Search, or filter by field, country, period and style."},
                                       sorted(V_A.values(), key=lambda r: r["id"]), artist_sub, ["field", "country", "period", "style"]),
        "art-works.html": index_page("art-works.html", {"fa": "آثار هنری جهان", "en": "World artworks"},
                                     {"fa": "از میراث هخامنشی و صفوی تا نقاشی اروپایی و معماری امروز؛ هر اثر با تاریخ، محل نگهداری و تصویر با مجوز.",
                                      "en": "From Achaemenid and Safavid heritage to European painting and today's architecture; each work with its date, where it is kept and a licensed image."},
                                     sorted(V_W.values(), key=lambda r: r["id"]), work_sub, ["field", "country", "period", "style"]),
        "art-museums.html": index_page("art-museums.html", {"fa": "موزه‌ها و گالری‌ها", "en": "Museums and galleries"},
                                       {"fa": "موزه‌هایی که آثار این دانشنامه را نگه می‌دارند، از کاخ گلستان تهران تا لوور و موزه‌ی متروپولیتن.",
                                        "en": "The museums that hold the works in this encyclopedia, from Golestan Palace in Tehran to the Louvre and the Met."},
                                       sorted(V_M.values(), key=lambda r: r["id"]),
                                       lambda m: {l: L(m["city"], l) + " · " + L(tax("countries", m["country"]), l) for l in LANGS}, ["country"]),
        "art-styles.html": styles_page(),
    }
    for p, s in pages.items():
        (ROOT / p).write_text(s, encoding="utf-8"); written.append(p)
    index = {"artists": [entry(a) for a in V_A.values()], "works": [entry(w) for w in V_W.values()],
             "museums": [entry(m) for m in V_M.values()], "meta": META, "schema": SCHEMA,
             "database": {"artists": len(ARTISTS), "works": len(WORKS), "verified_artists": len(V_A), "verified_works": len(V_W)}}
    (DATA / "art-culture" / "index.json").write_text(json.dumps(index, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{len(V_A)} artists, {len(V_W)} works, {len(V_M)} museums verified; {len(written)} pages")
    import lang_unify   # the site-wide language switch and header, as every page generator does
    lang_unify.main()


if __name__ == "__main__":
    main()
