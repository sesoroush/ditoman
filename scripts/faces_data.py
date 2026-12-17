"""Faces (چهره‌ها): records, checks and structured data. Light on purpose: build_seo.py imports it.

One JSON file per person in data/faces/<slug>.json (schema: data/faces/README.md).
  status "published"  in the gallery, indexed, in the sitemap
  status "draft"      page built with noindex, left out of the gallery
  status "sample"     only in data/faces/samples/, built only by `build_faces.py --samples` (local preview);
                      never committed as pages (.gitignore) and never published (_config.yml)
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "faces"
SAMPLES = DATA / "samples"
BASE = "https://ditoman.com/"
GALLERY = "faces.html"
LANGS = ("fa", "en")


def page_of(p):
    return f"face-{p['slug']}.html"


def load(samples=False):
    files = sorted(DATA.glob("*.json")) + (sorted(SAMPLES.glob("*.json")) if samples else [])
    people = [json.loads(f.read_text(encoding="utf-8")) for f in files]
    errors = [f"{p.get('slug', '?')}: {m}" for p in people for m in check(p)]
    if errors:
        raise SystemExit("data/faces has errors:\n  " + "\n  ".join(errors))
    return people


def company_record(slug):
    f = ROOT / "data" / "companies" / f"{slug}.json"
    return json.loads(f.read_text(encoding="utf-8")) if slug and f.exists() else None


def company_href(p):
    """The person's record in the companies bank (<slug>.html); samples have none and point to the bank itself."""
    slug = p["company"].get("slug")
    return f"{slug}.html" if slug else "companies.html"


def check(p):
    """Everything the template promises must be in the record; a number without a date and a source is refused."""
    out = []
    def both(obj, where):
        if not isinstance(obj, dict) or not all(str(obj.get(k) or "").strip() for k in LANGS):
            out.append(f"{where}: needs both fa and en")
    status = p.get("status")
    if status not in ("published", "draft", "sample"):
        out.append("status must be published, draft or sample")
    if status == "sample" and not str(p.get("slug", "")).startswith("sample-"):
        out.append("a sample's slug starts with sample-")
    if status != "sample" and str(p.get("slug", "")).startswith("sample-"):
        out.append("sample- slugs are for samples only")
    both(p.get("name"), "name")
    c = p.get("company") or {}
    both(c.get("name"), "company.name")
    both(c.get("role"), "company.role")
    if status != "sample":
        rec = company_record(c.get("slug"))
        if not rec:
            out.append(f"company.slug {c.get('slug')!r} is not in data/companies")
        elif status == "published" and rec.get("status") != "published":
            out.append(f"company {c.get('slug')} is not published yet")
    both(p.get("summary"), "summary")
    ids = {s.get("id") for s in p.get("sources", [])}
    for s in p.get("sources", []):
        if not (s.get("url", "").startswith("https://") and s.get("title") and s.get("publisher") and s.get("date")):
            out.append(f"source {s.get('id')}: needs https url, title, publisher and date")
    if not ids:
        out.append("no sources")
    def cited(block, where):
        src = (block or {}).get("src") or []
        if not src:
            out.append(f"{where}: no source")
        for i in src:
            if i not in ids:
                out.append(f"{where}: source [{i}] is not in sources")
    for key in ("start", "turning_point", "comparison"):
        both((p.get(key) or {}).get("text"), key)
        cited(p.get(key), key)
    both((p.get("turning_point") or {}).get("when"), "turning_point.when")
    if not p.get("numbers"):
        out.append("no key numbers")
    for n, x in enumerate(p.get("numbers", []), 1):
        for k in ("label", "value", "date"):
            both(x.get(k), f"numbers[{n}].{k}")
        cited(x, f"numbers[{n}]")
    both(p.get("lesson"), "lesson")
    r = p.get("reviewed") or {}
    both(r, "reviewed")
    if len(str(r.get("iso", ""))) != 10:
        out.append("reviewed.iso must be YYYY-MM-DD")
    ph = p.get("photo")
    if ph:
        if not ph.get("allowed"):
            out.append("photo.allowed is not true: leave photo null and give initials")
        if not (ROOT / ph.get("file", "")).is_file():
            out.append(f"photo file {ph.get('file')} is missing")
        if not (ph.get("author") and ph.get("licence")):
            out.append("photo needs author and licence")
    else:
        both(p.get("initials"), "initials (no photo)")
    return out


def card_image(p):
    """The square black-and-white portrait made by build_faces.py, or None for an initials card."""
    return f"faces/{p['slug']}/bw-800.webp" if p.get("photo") else None


def og_image(p):
    return f"faces/{p['slug']}/og.jpg" if p.get("photo") else "og-site.jpg"


def published():
    try:
        return [p for p in load() if p["status"] == "published"]
    except SystemExit:
        return []


def person_ld(p, lang):
    other = "en" if lang == "fa" else "fa"
    c = p["company"]
    org = {"@type": "Organization", "name": c["name"][lang]}
    if c.get("slug"):
        org["url"] = BASE + (c["slug"] + ".html" if lang == "fa" else c["slug"] + ".en.html")
    person = {"@type": "Person", "@id": BASE + page_of(p) + "#person", "name": p["name"][lang],
              "alternateName": p["name"][other], "jobTitle": c["role"][lang], "worksFor": org,
              "description": p["summary"][lang]}
    if card_image(p):
        person["image"] = BASE + card_image(p)
    return person


def page_ld(name, lang, title, desc):
    """(main node, breadcrumb trail) for build_seo.py, or None when the page is not a Faces page."""
    base = name if lang == "fa" else name.replace(f".{lang}.html", ".html")
    if base == GALLERY:
        people = sorted(published(), key=lambda p: p["name"][lang])
        items = [{"@type": "ListItem", "position": i + 1,
                  "url": BASE + (page_of(p) if lang == "fa" else page_of(p)[:-5] + ".en.html")}
                 for i, p in enumerate(people)]
        node = {"@type": "CollectionPage", "mainEntity": {"@type": "ItemList", "itemListOrder": "https://schema.org/ItemListUnordered",
                                                          "numberOfItems": len(items), "itemListElement": items}}
        return node, []
    for p in published():
        if page_of(p) == base:
            node = {"@type": "ProfilePage", "dateModified": p["reviewed"]["iso"], "mainEntity": person_ld(p, lang)}
            return node, [p["name"][lang]]
    return None
