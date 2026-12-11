"""Logos for company records that had none (manager's request, 11 Dec 2026).

Input: data/company-logos/<slug>.png, cut from the logo sheet the manager sent ("Ditoman-76-Company-Logos.pdf"),
and, for kerman-motor, tajalli-mines-metals and esfordi-phosphate, from the follow-up sheet
("Ditoman-Four-Company-Marks.pdf"); data/company-logos/sources.json holds the page each logo was taken from as linked in that sheet.
Output: companies/<slug>/logo.webp and the record's logo / logo_credit fields, as apply_company_images.py writes
them. Records that already have a logo are left alone. Then rebuild the pages with build_companies.
"""
import json
from pathlib import Path
from urllib.parse import urlparse

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "data" / "company-logos"


def main():
    sources = json.loads((SRC / "sources.json").read_text(encoding="utf-8"))
    done = 0
    for slug, s in sorted(sources.items()):
        f = ROOT / "data" / "companies" / f"{slug}.json"
        rec = json.loads(f.read_text(encoding="utf-8"))
        if rec.get("logo"):
            continue
        im = Image.open(SRC / f"{slug}.png").convert("RGB")
        im.thumbnail((320, 320), Image.LANCZOS)
        d = ROOT / "companies" / slug
        d.mkdir(parents=True, exist_ok=True)
        im.save(d / "logo.webp", "WEBP", quality=90, method=6)
        host = urlparse(s["source"]).netloc.removeprefix("www.")
        rec["logo"] = "logo.webp"
        rec["logo_fa_only"] = False
        rec["logo_credit"] = {"fa": f"لوگو: {host}؛ نشان تجاری صاحب آن است.",
                              "en": f"Logo: {host}; a trademark of its owner.", "url": s["source"]}
        f.write_text(json.dumps(rec, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        done += 1
    print(done, "logos")


if __name__ == "__main__":
    main()
