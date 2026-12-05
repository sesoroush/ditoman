#!/usr/bin/env python3
"""One-time import of the editorial list (Excel, 200 artists and 500 works) into the art database.

    python3 scripts/art/import_xlsx.py <path to Ditoman_Art_Culture_200_Artists_500_Works.xlsx>

Writes data/artists/A001.json ... and data/artworks/W001.json ... Every record starts as "status": "proposed":
it lives in the database only, gets no page and is not in the sitemap. A record becomes "verified" by hand, with
sources, once its facts are checked (scripts/art/README.md). Records that already exist are never overwritten, so the
import can be run again safely after the list grows.

Text fields are language maps ({"fa": ..., "en": ...}); the other eight site languages are added as keys later.
"""
import json, pathlib, re, sys, unicodedata

ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
TAX = json.loads((ROOT / "data" / "art-culture" / "taxonomy.json").read_text(encoding="utf-8"))
FIELD_BY_FA = {v["fa"]: k for k, v in TAX["fields"].items()}
for k, v in TAX["fields"].items():
    for alias in v.get("aliases_fa", []):
        FIELD_BY_FA[alias] = k
COUNTRY_BY_FA = {v["fa"]: k for k, v in TAX["countries"].items()}


def slugify(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    s = re.sub(r"\([^)]*\)", "", s)
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:60]


def countries(text):
    out = []
    for part in [p.strip() for p in (text or "").split("/")]:
        if part in COUNTRY_BY_FA:
            out.append(COUNTRY_BY_FA[part])
        elif part:
            raise SystemExit(f"unknown country in taxonomy: {part}")
    return out


def main(path):
    import openpyxl
    wb = openpyxl.load_workbook(path, read_only=True)
    A = list(wb.worksheets[1].iter_rows(values_only=True))[1:]
    W = list(wb.worksheets[2].iter_rows(values_only=True))[1:]
    adir, wdir = ROOT / "data" / "artists", ROOT / "data" / "artworks"
    adir.mkdir(parents=True, exist_ok=True)
    wdir.mkdir(parents=True, exist_ok=True)
    by_name = {}
    new_a = new_w = 0
    for r in A:
        rid, fa, en, field, group, country, life, src, research, stage = r
        by_name[en.strip()] = rid
        p = adir / f"{rid}.json"
        if p.exists():
            continue
        rec = {
            "id": rid, "slug": slugify(en), "status": "proposed",
            "name": {"fa": fa.strip(), "en": en.strip()},
            "field": FIELD_BY_FA[field.strip()],
            "group": "iran" if group == "ایران" else "world",
            "countries": countries(country),
            "life": {"status": "deceased" if life.startswith("درگذشت") else "living_unconfirmed"},
            "born": None, "died": None,
            "periods": [], "styles": [],
            "summary": None,
            "works": [],
            "image": None,
            "sources": [{"url": src, "kind": "editorial-list"}] if src else [],
            "research_url": research,
            "rank": {"field": FIELD_BY_FA[field.strip()], "position": None, "note": "no final ranking until sources are complete"},
            "import": {"from": "Ditoman_Art_Culture_200_Artists_500_Works.xlsx", "stage": stage},
        }
        p.write_text(json.dumps(rec, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        new_a += 1
    for r in W:
        rid, title_en, title_fa, creator, field, group, stage, src, research = r
        p = wdir / f"{rid}.json"
        if p.exists():
            continue
        m = re.search(r"\((\d{3,4})\)\s*$", title_en or "")
        names = [x.strip() for x in re.split(r"\s*/\s*", creator or "")]
        artist_ids = [by_name[n] for n in names if n in by_name]
        rec = {
            "id": rid, "slug": slugify(re.sub(r"\(\d{3,4}\)\s*$", "", title_en)), "status": "proposed",
            "title": {"fa": title_fa, "en": re.sub(r"\s*\(\d{3,4}\)\s*$", "", title_en).strip()},
            "creator": {"text": creator, "artists": artist_ids},
            "field": FIELD_BY_FA[field.strip()],
            "group": "iran" if group == "ایران" else "world",
            "year": m.group(1) if m else None,
            "date": None, "period": None, "style": None, "medium": None, "location": None, "museum": None,
            "countries": [],
            "summary": None, "image": None,
            "sources": [{"url": src, "kind": "editorial-list"}] if src else [],
            "research_url": research,
            "import": {"from": "Ditoman_Art_Culture_200_Artists_500_Works.xlsx", "stage": stage},
        }
        p.write_text(json.dumps(rec, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        new_w += 1
    # link each artist to the works the list attributes to them
    works = {}
    for f in sorted(wdir.glob("W*.json")):
        w = json.loads(f.read_text(encoding="utf-8"))
        for a in w["creator"]["artists"]:
            works.setdefault(a, []).append(w["id"])
    for f in sorted(adir.glob("A*.json")):
        a = json.loads(f.read_text(encoding="utf-8"))
        if sorted(set(a["works"]) | set(works.get(a["id"], []))) != a["works"]:
            a["works"] = sorted(set(a["works"]) | set(works.get(a["id"], [])))
            f.write_text(json.dumps(a, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"artists: {new_a} new, works: {new_w} new")


if __name__ == "__main__":
    main(sys.argv[1])
