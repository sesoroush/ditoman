"""Give every company profile a picture (manager's request, 9 Dec 2026).

1. A real, licensed Wikimedia Commons photo where one exists (data/photo-candidates/final, chosen by hand: the
   company's building, plant, product or site, never an unrelated search hit) -> companies/<slug>/cover.webp
   (16:9, 1600 px) and card.webp (square), with the author and licence in the record's "credit".
2. Otherwise a Ditoman illustration made by make_editorial.py for this company (unique per slug, no text, no logo),
   labelled "Ditoman illustration; not a documentary image".
Records that already have their own photo are left alone. Logos chosen the same way go to companies/<slug>/logo.webp.
Run once, then python3 scripts/build_companies.py.
"""
import json
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import make_editorial as M  # noqa: E402

FINAL = ROOT / "data/photo-candidates/final"
CREDITS = json.loads((FINAL / "credits.json").read_text(encoding="utf-8")) if (FINAL / "credits.json").exists() else {}

# what each chosen photo shows (alt text and caption)
SHOWS = {
    "barekat": ("تولید واکسن کوو ایران برکت", "COVIran Barekat vaccine production"),
    "digikala": ("دفتر مرکزی دیجی‌کالا در تهران", "Digikala headquarters in Tehran"),
    "dotin": ("ساختمان داتین در پارک فناوری پردیس", "Dotin building, Pardis Technology Park"),
    "fanap-infra": ("ساختمان فناپ زیرساخت در پارک فناوری پردیس", "Fanap Infrastructure building, Pardis Technology Park"),
    "fidibo": ("فیدیباکس در ایستگاه مترو تهران", "A Fidibox in a Tehran metro station"),
    "golgohar": ("معدن سنگ آهن گل‌گهر، سیرجان", "Gol Gohar iron ore mine, Sirjan"),
    "iran-khodro": ("خط تولید ایران‌خودرو", "Iran Khodro production line"),
    "irancell": ("مودم ایرانسل", "An Irancell modem"),
    "kerman-motor": ("جک اس۳ ساخت کرمان موتور", "JAC S3 assembled by Kerman Motor"),
    "mapna": ("ساختمان گروه مپنا در فردیس، البرز", "MAPNA Group building, Fardis, Alborz"),
    "mobarakeh-steel": ("کارخانه‌ی فولاد مبارکه، اصفهان", "Mobarakeh Steel mill, Isfahan"),
    "neka-chub": ("تصویر هوایی کارخانه‌ی نکاچوب", "Aerial view of the Neka Chub plant"),
    "royan": ("ساختمان پژوهشگاه رویان در تهران", "Royan Institute building, Tehran"),
    "saipa": ("تیبا، خودروی سایپا", "SAIPA Tiba"),
    "shatel": ("بخش خدمات مشتریان شاتل", "Shatel customer service"),
    "snowa": ("خط تولید اسنوا", "Snowa production line"),
}
FOCUS = {"mapna": (0.5, 0.6), "royan": (0.5, 0.55), "fidibo": (0.5, 0.4)}
FA_ONLY_LOGOS = {"fanap-infra", "tapsi", "darou-pakhsh", "hamrah-aval"}   # logos written in Persian script
DESK = {"technology": "technology", "industry": "markets", "resources": "lights", "energy": "lights"}
ILL_ALT = {"fa": "طرح دیتومان؛ تصویر مستند نیست", "en": "Ditoman illustration; not a documentary image"}


def cut(im, ratio, fx=0.5, fy=0.5):
    w, h = im.size
    if w / h > ratio:
        nw = round(h * ratio)
        x = min(max(round(fx * w - nw / 2), 0), w - nw)
        return im.crop((x, 0, x + nw, h))
    nh = round(w / ratio)
    y = min(max(round(fy * h - nh / 2), 0), h - nh)
    return im.crop((0, y, w, y + nh))


def save_pair(slug, wide):
    d = ROOT / "companies" / slug
    d.mkdir(parents=True, exist_ok=True)
    cover = cut(wide, 16 / 9).resize((1600, 900), Image.LANCZOS)
    cover.save(d / "cover.webp", "WEBP", quality=80, method=6)
    cut(wide, 1).resize((600, 600), Image.LANCZOS).save(d / "card.webp", "WEBP", quality=80, method=6)


def credit_of(c):
    artist = c["artist"] if c["artist"] and c["artist"].lower() != "myself" else "Wikimedia Commons"
    return {"fa": f"عکس: {artist}، ویکی‌مدیا کامنز ({c['license']})", "en": f"Photo: {artist}, Wikimedia Commons ({c['license']})",
            "url": c["page"]}


def main():
    photos = logos = ill = 0
    for p in sorted((ROOT / "data/companies").glob("*.json")):
        rec = json.loads(p.read_text(encoding="utf-8"))
        slug = rec["slug"]
        main_ph = rec["photos"]["main"]
        cr = CREDITS.get(f"photos/{slug}")
        if cr and slug in SHOWS:
            im = Image.open(ROOT / cr["path"]).convert("RGB")
            fx, fy = FOCUS.get(slug, (0.5, 0.5))
            wide = cut(im, 16 / 9, fx, fy)
            save_pair(slug, wide)
            fa, en = SHOWS[slug]
            rec["photos"]["main"] = {"file": "cover.webp", "art": main_ph.get("art", "office"),
                                     "alt": {"fa": fa, "en": en}, "credit": credit_of(cr)}
            photos += 1
        elif not main_ph.get("file"):
            text = rec["tagline"]["fa"] + " " + rec["name"]["fa"]
            save_pair(slug, M.illustration(slug, text, DESK.get(rec.get("branch"), "technology")).convert("RGB"))
            rec["photos"]["main"] = {"file": "cover.webp", "art": main_ph.get("art", "office"), "alt": ILL_ALT,
                                     "illustration": True}
            ill += 1
        lc = CREDITS.get(f"logos/{slug}")
        if lc and not rec.get("logo"):
            im = Image.open(ROOT / lc["path"]).convert("RGBA")
            im.thumbnail((320, 320))
            im.save(ROOT / "companies" / slug / "logo.webp", "WEBP", quality=88, method=6)
            rec["logo"] = "logo.webp"
            rec["logo_fa_only"] = slug in FA_ONLY_LOGOS
            rec["logo_credit"] = {"fa": f"لوگو: ویکی‌مدیا کامنز ({lc['license']})؛ نشان تجاری صاحب آن است.",
                                  "en": f"Logo: Wikimedia Commons ({lc['license']}); a trademark of its owner.",
                                  "url": lc["page"]}
            logos += 1
        p.write_text(json.dumps(rec, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{photos} photos, {ill} illustrations, {logos} logos")


if __name__ == "__main__":
    main()
