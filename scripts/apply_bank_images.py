"""Logos and photos for the 29 bank records (manager's request, 11 Dec 2026).

Input: data/iran/wiki/bank-media/picks.json and pick/<slug>/, downloaded from Wikimedia Commons by
scripts/wiki/fetch.py (phase 5) from the hand-picked files in scripts/wiki/bank_media_pick.json.
Output, following apply_company_images.py: companies/<slug>/cover.webp (16:9, 1600 px), card.webp (square) and
logo.webp, with author and licence in the record. A bank with a logo but no photo gets its logo, centred on a plain
background, as the cover, captioned as the logo (not a photo). Then rebuild the pages with build_companies.
"""
import json
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from apply_company_images import cut, save_pair  # noqa: E402

MEDIA = ROOT / "data/iran/wiki/bank-media"
BG = (255, 255, 255)

# what each chosen photo shows (alt text and caption)
SHOWS = {
    "bank-parsian": ("تابلوی شعبه‌ی بانک پارسیان", "A Parsian Bank branch sign"),
    "bank-pasargad": ("شعبه‌ی بانک پاسارگاد", "A Bank Pasargad branch"),
    "bank-tejarat": ("ساختمان مرکزی بانک تجارت، تهران", "Bank Tejarat headquarters, Tehran"),
    "bank-tosee-saderat": ("ساختمان بانک توسعه صادرات ایران", "Export Development Bank of Iran building"),
    "bank-khavarmianeh": ("ساختمان بانک خاورمیانه", "Middle East Bank building"),
    "bank-refah": ("شعبه‌ی بانک رفاه کارگران", "A Refah Kargaran Bank branch"),
    "bank-saman": ("شعبه‌ی بانک سامان در کامرانیه، تهران", "Saman Bank branch in Kamraniyeh, Tehran"),
    "bank-sepah": ("شعبه‌ی مرکزی بانک سپه", "Bank Sepah central branch"),
    "bank-sarmayeh": ("شعبه‌ی بانک سرمایه", "A Sarmayeh Bank branch"),
    "bank-sina": ("شعبه‌ی بانک سینا در کازرون", "Sina Bank branch in Kazerun"),
    "bank-shahr": ("باجه‌ی شهرنت بانک شهر", "A Bank Shahr 'Shahr Net' kiosk"),
    "bank-saderat": ("شعبه‌ی بانک صادرات ایران", "A Bank Saderat Iran branch"),
    "bank-karafarin": ("شعبه‌ی تابان بانک کارآفرین", "Karafarin Bank's Taban branch"),
    "bank-keshavarzi": ("ساختمان مرکزی بانک کشاورزی", "Bank Keshavarzi headquarters"),
    "central-bank-of-iran": ("ساختمان بانک مرکزی در خیابان فردوسی، تهران", "Central Bank building on Ferdowsi Street, Tehran"),
    "bank-maskan": ("شعبه‌ی بانک مسکن", "A Bank Maskan branch"),
    "bank-mellat": ("برج بانک ملت، تهران", "Bank Mellat tower, Tehran"),
    "bank-melli": ("شعبه‌ی بانک ملی ایران در تبریز", "Bank Melli Iran branch in Tabriz"),
    "bank-mehr-iran": ("ساختمان بانک قرض‌الحسنه مهر ایران، تهران", "Mehr Iran Gharz-al-Hasaneh Bank building, Tehran"),
    "bank-day": ("تابلوی شعبه‌ی بانک دی", "A Bank Day branch sign"),
}
FOCUS = {"bank-mellat": (0.5, 0.06), "bank-tejarat": (0.5, 0.3), "bank-tosee-saderat": (0.5, 0.2),
         "bank-khavarmianeh": (0.5, 0.35), "bank-keshavarzi": (0.5, 0.4), "bank-mehr-iran": (0.5, 0.85),
         "bank-refah": (0.5, 0.3), "bank-sepah": (0.5, 0.3), "bank-melli": (0.5, 0.35)}
# explicit crop box (fractions of width/height) where the frame holds something the record must not show
BOX = {"bank-mehr-iran": (0.30, 0.62, 1.0, 0.92)}   # the bank's sign only; leaves out a poster at the left edge
FA_ONLY = {"bank-tosee-taavon", "bank-sepah", "bank-saderat", "bank-maskan", "bank-sina", "central-bank-of-iran", "bank-melli"}


# logos the editor supplied for banks with nothing on Commons (manager, 11 Dec 2026): data/iran/wiki/bank-media/manual/
MANUAL = {"melal-credit": "manual/melal-credit/logo.png", "bank-resalat": "manual/bank-resalat/logo.jpg"}

# symbol logos from MehrNet's IranianBanks repository (MIT licence), found via the editor's logo sheet, 11 Dec 2026:
# data/iran/wiki/bank-media/mehrnet/<name>.svg, rendered to .png; used for banks that have a Commons photo but no logo
MEHRNET_REV = "eaaa56ee8a9a777271bc375df100182aab44558d"
MEHRNET = {"bank-parsian": "parsian", "bank-pasargad": "pasargad", "bank-saman": "saman", "bank-sarmayeh": "sarmayeh",
           "bank-shahr": "shahr", "bank-keshavarzi": "keshavarzi", "bank-khavarmianeh": "khavarmianeh", "bank-mehr-iran": "mehr-iran"}


def trim(im):
    """Cut the empty margin around a logo (transparent or near-white)."""
    im = im.convert("RGBA")
    flat = Image.new("RGBA", im.size, (255, 255, 255, 255)); flat.alpha_composite(im)
    mask = flat.convert("L").point(lambda v: 255 if v < 245 else 0)
    box = mask.getbbox()
    if not box:
        return im
    pad = int(0.04 * max(im.size))
    return im.crop((max(box[0] - pad, 0), max(box[1] - pad, 0), min(box[2] + pad, im.width), min(box[3] + pad, im.height)))


def who(m):
    a = (m.get("artist") or "").strip()
    return a if a and a.lower() not in ("myself", "unknown author") and len(a) < 80 else "Wikimedia Commons"


def logo_canvas(im, w, h, scale):
    im = im.convert("RGBA")
    bg = Image.new("RGBA", (w, h), BG + (255,))
    lim = im.copy()
    k = min(w * scale / lim.width, h * scale / lim.height)   # scale up small logos too
    lim = lim.resize((max(1, round(lim.width * k)), max(1, round(lim.height * k))), Image.LANCZOS)
    bg.alpha_composite(lim, ((w - lim.width) // 2, int(h * 0.42 - lim.height / 2)))   # above the caption
    return bg.convert("RGB")


def main():
    picks = json.loads((MEDIA / "picks.json").read_text(encoding="utf-8"))
    for slug, path in MANUAL.items():
        picks.setdefault(slug, {})["logo"] = {"file": path, "manual": True}
    for slug, n in MEHRNET.items():
        if not picks.get(slug, {}).get("logo"):
            picks.setdefault(slug, {})["logo"] = {"file": f"mehrnet/{n}.png", "mehrnet": n}
    n_ph = n_lo = n_lc = 0
    for slug, p in sorted(picks.items()):
        f = ROOT / "data/companies" / f"{slug}.json"
        rec = json.loads(f.read_text(encoding="utf-8"))
        d = ROOT / "companies" / slug
        d.mkdir(parents=True, exist_ok=True)
        name = rec["name"]
        lo = p.get("logo")
        if lo:
            im = trim(Image.open(MEDIA / lo["file"]))
            # flatten onto white so transparent logos stay legible on the dark site theme
            flat = Image.new("RGBA", im.size, (255, 255, 255, 255)); flat.alpha_composite(im)
            flat.thumbnail((320, 320), Image.LANCZOS)
            flat.convert("RGB").save(d / "logo.webp", "WEBP", quality=90, method=6)
            rec["logo"] = "logo.webp"
            rec["logo_fa_only"] = slug in FA_ONLY
            rec["logo_credit"] = ({"fa": "لوگو: نشان تجاری صاحب آن.", "en": "Logo: a trademark of its owner."} if lo.get("manual") else
                                  {"fa": "لوگو: مخزن IranianBanks از MehrNet (MIT)؛ نشان تجاری صاحب آن است.",
                                   "en": "Logo: MehrNet's IranianBanks repository (MIT); a trademark of its owner.",
                                   "url": f"https://github.com/mehrnet/IranianBanks/blob/{MEHRNET_REV}/logos/svg/{lo['mehrnet']}.svg"} if lo.get("mehrnet") else
                                  {"fa": f"لوگو: ویکی‌مدیا کامنز ({lo['license']})؛ نشان تجاری صاحب آن است.",
                                   "en": f"Logo: Wikimedia Commons ({lo['license']}); a trademark of its owner.", "url": lo["page"]})
            n_lo += 1
        ph = p.get("photo")
        if ph and slug in SHOWS:
            im = Image.open(MEDIA / ph["file"]).convert("RGB")
            if slug in BOX:
                x0, y0, x1, y1 = BOX[slug]
                im = im.crop((int(x0 * im.width), int(y0 * im.height), int(x1 * im.width), int(y1 * im.height)))
            fx, fy = FOCUS.get(slug, (0.5, 0.5))
            save_pair(slug, cut(im, 16 / 9, fx, fy))
            if im.height > im.width * 1.1:   # tall photo: square card from the full frame keeps the sign in view
                cut(im, 1, fx, fy).resize((600, 600), Image.LANCZOS).save(d / "card.webp", "WEBP", quality=80, method=6)
            fa, en = SHOWS[slug]
            rec["photos"]["main"] = {"file": "cover.webp", "art": "office", "alt": {"fa": fa, "en": en},
                                     "credit": {"fa": f"عکس: {who(ph)}، ویکی‌مدیا کامنز ({ph['license']})",
                                                "en": f"Photo: {who(ph)}, Wikimedia Commons ({ph['license']})", "url": ph["page"]}}
            n_ph += 1
        elif lo:
            im = trim(Image.open(MEDIA / lo["file"]))
            logo_canvas(im, 1600, 900, 0.46).save(d / "cover.webp", "WEBP", quality=85, method=6)
            logo_canvas(im, 600, 600, 0.7).save(d / "card.webp", "WEBP", quality=85, method=6)
            rec["photos"]["main"] = {"file": "cover.webp", "art": "office",
                                     "alt": {"fa": f"لوگوی {name['fa']}", "en": f"{name['en']} logo"},
                                     "credit": ({"fa": "لوگو: نشان تجاری صاحب آن", "en": "Logo: a trademark of its owner"} if lo.get("manual") else
                                                {"fa": f"لوگو: ویکی‌مدیا کامنز ({lo['license']})؛ نشان تجاری صاحب آن است",
                                                 "en": f"Logo: Wikimedia Commons ({lo['license']}); a trademark of its owner", "url": lo["page"]})}
            n_lc += 1
        f.write_text(json.dumps(rec, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{n_ph} photos, {n_lo} logos, {n_lc} logo covers")


if __name__ == "__main__":
    main()
