"""Editorial photos: one text-free photo per report, beside its designed social cover.

    python3 scripts/build_photos.py [folder with the chosen originals]

The originals are fetched by the fetch-assets workflow into assets/brand-src/photos (name.N.jpg with a
name.N.txt note holding the Commons title, page address, licence and author). PICKS below says which
original belongs to which report and how it may be described. The script writes
  photos/<slug>/photo-1600.webp and photo-800.webp   (never cropped, only resized)
  data/photos.json                                   (source, author, licence, date, captions, kind)
Kinds: "real" = the person, place or product of the report itself; "archive" = a real but older photo of
the subject; "related" = a real photo that only illustrates the topic. Covers stay where they are.
"""
import json
import pathlib
import sys

from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
import media_slim  # noqa: E402
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "assets" / "brand-src" / "photos"
RETRIEVED = "2026-12-02"

LICENCE_URL = {
    "Public domain": "https://creativecommons.org/publicdomain/mark/1.0/",
    "CC0": "https://creativecommons.org/publicdomain/zero/1.0/",
    "CC BY 2.0": "https://creativecommons.org/licenses/by/2.0/",
    "CC BY 4.0": "https://creativecommons.org/licenses/by/4.0/",
    "CC BY-SA 2.0": "https://creativecommons.org/licenses/by-sa/2.0/",
    "CC BY-SA 3.0": "https://creativecommons.org/licenses/by-sa/3.0/",
    "CC BY-SA 3.0 de": "https://creativecommons.org/licenses/by-sa/3.0/de/",
    "CC BY-SA 4.0": "https://creativecommons.org/licenses/by-sa/4.0/",
}

# slug: (original, kind, year or None, Persian caption, English caption)
PICKS = {
    "warren-buffett-value-of-patience": ("warren-buffett.0", "real", 2015, "وارن بافت در همایش سرمایه‌گذاری SelectUSA، سال ۲۰۱۵", "Warren Buffett at the SelectUSA Investment Summit, 2015"),
    "water-from-desert-air-iran": ("water-desert.0", "related", 2020, "دشت لوت در استان کرمان. تصویر مرتبط با موضوع است و دستگاه گزارش در آن نیست", "Dasht-e Lut, Kerman province. A related image; the device in the report is not shown"),
    "calculating-empires-technology-power": ("calculating-empires.1", "related", None, "دستگاه چاپ گوتنبرگ در موزه‌ی گوتنبرگ، ماینتس", "Gutenberg's printing press at the Gutenberg Museum, Mainz"),
    "china-factory-slowdown-iran-prices": ("china-factory.1", "archive", 2013, "بندر یانگشان در شانگهای، سال ۲۰۱۳", "Yangshan port, Shanghai, 2013"),
    "china-iran-rail-trade-routes": ("china-iran-rail.1", "archive", None, "قطار باری در مسیر بافق به یزد", "A freight train on the Bafq to Yazd line, Iran"),
    "cobra-effect-when-solutions-become-the-problem": ("cobra.2", "related", None, "مار کبرای هندی", "An Indian cobra (Naja naja)"),
    "digital-euro-europe-payments-iran": ("digital-euro.2", "archive", None, "ساختمان بانک مرکزی اروپا در فرانکفورت", "The European Central Bank building in Frankfurt"),
    "arash-ferdowsi-dropbox-cloud-storage": ("dropbox.0", "real", 2023, "آرش فردوسی، سال ۲۰۲۳", "Arash Ferdowsi, 2023"),
    "global-electricity-demand-2050-iran": ("electricity.2", "related", None, "خطوط انتقال برق هنگام غروب", "Transmission lines at sunset"),
    "ford-cologne-end-of-car-production": ("ford-cologne.2", "real", None, "کارخانه‌ی فورد در کلن‌نیل، آلمان", "The Ford plant at Cologne-Niehl, Germany"),
    "france-recession-2026-europe": ("france.1", "related", None, "برج‌های لا دفانس از بالای برج ایفل، پاریس", "La Défense seen from the Eiffel Tower, Paris"),
    "internet-down-digital-resilience": ("internet.3", "related", None, "راهروی یک مرکز داده", "An aisle in a data centre"),
    "south-korea-trillion-dollar-exports": ("south-korea.1", "archive", 2006, "پایانه‌ی کانتینری بندر بوسان، سال ۲۰۰۶", "Busan container terminal, 2006"),
    "spain-election-2026-economy-immigration-iran": ("spain.0", "archive", None, "ساختمان کنگره‌ی نمایندگان اسپانیا در مادرید", "The Congress of Deputies building, Madrid"),
    "tesla-emag-german-engineering-robots": ("tesla.3", "archive", 2023, "کارخانه‌ی تسلا در گرونهایده نزدیک برلین، سال ۲۰۲۳", "The Tesla plant at Grünheide near Berlin, 2023"),
    "uk-housing-affordability-25-year-low": ("uk-housing.2", "related", None, "خانه‌های ردیفی در خیابانی در انگلستان", "Terraced houses on a street in England"),
    "iran-natural-white-hydrogen-fuel-of-the-future": ("white-hydrogen.2", "related", 1999, "رشته‌کوه زاگرس، سال ۱۹۹۹", "The Zagros mountains, 1999"),
    "ai-drug-design-tencent-nature": ("ai-drug.0", "related", None, "آزمایشگاهی در دانشگاه شیمی و فناوری پراگ. تصویر مرتبط است و آزمایشگاه این پژوهش نیست", "A laboratory at the University of Chemistry and Technology, Prague. A related image, not the lab in this research"),
}


# where the subject sits, for frames that cannot show the whole photo (cards); the photo file itself is never cut
FOCUS = {"warren-buffett-value-of-patience": "50% 22%", "arash-ferdowsi-dropbox-cloud-storage": "50% 22%",
         "calculating-empires-technology-power": "50% 45%", "ai-drug-design-tencent-nature": "50% 62%",
         "cobra-effect-when-solutions-become-the-problem": "50% 40%"}


def main():
    out = {}
    for slug, (base, kind, year, fa, en) in PICKS.items():
        src = next(iter(list(SRC.glob(base + ".jpg")) + list(SRC.glob(base + ".png"))), None)
        note = SRC / (base + ".txt")
        if not src or not note.exists():
            print("missing original:", base)
            continue
        title, page, licence, author = (note.read_text(encoding="utf-8").split("\n") + ["", "", "", ""])[:4]
        im = Image.open(src).convert("RGB")
        folder = ROOT / "photos" / slug
        folder.mkdir(parents=True, exist_ok=True)
        sizes = {}
        for w in (1600, 800):
            x = im if im.width <= w else im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
            x.save(folder / f"photo-{w}.webp", "WEBP", quality=80, method=6); media_slim.fit(folder / f"photo-{w}.webp", x)
            sizes[str(w)] = [x.width, x.height]
        out[slug] = {
            "file": f"photos/{slug}/photo", "sizes": sizes, "kind": kind, "year": year, "retrieved": RETRIEVED,
            "title": title.replace("File:", "").strip(), "source": page.strip(), "author": author.strip() or "unknown",
            "licence": licence.strip(), "licence_url": LICENCE_URL.get(licence.strip(), ""),
            "caption": {"fa": fa, "en": en}, "original": f"assets/brand-src/photos/{src.name}",
            "focus": FOCUS.get(slug),
        }
    (ROOT / "data" / "photos.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    kb = sum(p.stat().st_size for p in (ROOT / "photos").rglob("*.webp")) // 1024
    print(f"{len(out)} photos, {kb} KB of webp; kinds:", {k: sum(1 for v in out.values() if v['kind'] == k) for k in ('real', 'archive', 'related')})
    unknown = [s for s, v in out.items() if not v["licence_url"]]
    if unknown:
        print("licence without a known address:", unknown)


if __name__ == "__main__":
    main()
