"""Front page v3 and topic hubs (proposal, preview only).

    python3 scripts/build_front.py

Writes front.html, markets.html, technology.html, lights-on.html and their English twins.
Nothing here touches index.html or the live menu. Every block is filled from data the site already has:
search-index.json (stories, covers), each page's own publication date, market/latest.json,
data/iran/navigator.json (the Iran Navigator areas) and data/companies (company records).
"""
import datetime
import html
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import media_site  # pictures served from the media site: repository paths in, media addresses out
from image_quality import valid as valid_image
from bourse_hall import g2j   # Gregorian -> Solar Hijri

FA_DIG = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")
SOLAR_MONTH = ["فروردین", "اردیبهشت", "خرداد", "تیر", "مرداد", "شهریور", "مهر", "آبان", "آذر", "دی", "بهمن", "اسفند"]
EN_MONTH = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

# one desk = one colour, the same six colours as the cover standard
DESKS = {
    "markets": {"fa": "اقتصاد و بازار", "en": "Economy & Markets", "color": "#2F6BFF", "href": "markets.html",
                "sub": {"fa": "بازارها، اقتصاد ایران و جهان، و ابزارهای روزانه", "en": "Markets, the economy of Iran and the world, and the daily tools"}},
    "technology": {"fa": "علم و فناوری", "en": "Science & Technology", "color": "#7B4DFF", "href": "technology.html",
                   "sub": {"fa": "هوش مصنوعی، انرژی، امنیت و فناوری‌هایی که فردا را می‌سازند", "en": "AI, energy, security and the technologies that shape tomorrow"}},
    "lights": {"fa": "چراغ روشن", "en": "Lights On", "color": "#1FA463", "href": "lights-on.html",
               "sub": {"fa": "دستاوردها و فرصت‌ها؛ کسانی که چراغ کار و تولید را روشن نگه داشته‌اند", "en": "Achievements and opportunities: the people who keep work and production going"}},
    "learn": {"fa": "آموزش", "en": "Learn", "color": "#0B8F88", "href": "learn.html"},
    "library": {"fa": "کتابخانه", "en": "Library", "color": "#0B8F88", "href": "books.html"},
    "check": {"fa": "راستی‌آزمایی", "en": "News check", "color": "#F5A100", "href": "fact-check.html",
              "sub": {"fa": "ادعاها و خبرهای پرتکرار را با منبع اصلی می‌سنجیم و می‌گوییم چه تأیید شد، چه رد شد و چه هنوز معلوم نیست.",
                      "en": "We test widely shared claims and news against their original sources, and say what holds up, what does not and what is still unknown."}},
}

# Option B (appendix A of the master document): light reading surface, lapis for Iran Navigator,
# copper for Lights On, amber for Learn. Option A keeps the approved cover standard.
LIVE = "--live" in sys.argv   # the public site: no noindex, no proposed video band, the front page is index.html
THEME = "o"   # "o" = Persian Obsidian, the direction chosen in the master document (appendix A, V5)
O_COLORS = {"lights": "#239F40"}
B_COLORS = {"lights": "#C44B27", "learn": "#E4B72C", "library": "#E4B72C"}


def desk_color(key):
    if THEME == "o":
        return O_COLORS.get(key, DESKS[key]["color"])
    return B_COLORS.get(key, DESKS[key]["color"]) if THEME == "b" else DESKS[key]["color"]


def ink(color):
    """White or dark label text, whichever reads better on the colour (WCAG contrast)."""
    h = color.lstrip("#")
    ch = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    lin = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in ch]
    lum = 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]
    return "#fff" if (1.05) / (lum + 0.05) >= 3 else "#101F22"


MENU = [("posts.html", "تازه‌ها", "Latest", "posts"), ("markets.html", "اقتصاد و بازار", "Economy & Markets", "markets"),
        ("automotive.html", "خودرو", "Cars", "auto"),
        ("housing.html", "معماری، ساختمان و مسکن", "Architecture, building & housing", "housing"),
        ("technology.html", "علم و فناوری", "Science & Technology", "technology"), ("iran.html", "ایران نویگیتر", "Iran Navigator", "iran"),
        ("lights-on.html", "چراغ روشن", "Lights On", "lights"), ("learn.html", "آموزش", "Learn", "learn"),
        ("guides.html", "راهنماها", "Guides", "guides")]
_FRONT0 = json.loads((ROOT / "data" / "front.json").read_text(encoding="utf-8")) if (ROOT / "data" / "front.json").exists() else {}
GUIDES_PUBLIC = bool(_FRONT0.get("guides_public"))
if not GUIDES_PUBLIC:   # until the guides are verified, the menu leads to the published licence guide
    MENU[-1] = ("navigator.html", "راهنماها", "Guides", "guides")
# the rest of the site, in the "all sections" menu (stage B, 3 Dec 2026): (href, fa, en, icon key); href None = not open yet
MORE = [
    (("بخش‌های دیگر", "More sections"), [("books.html", "کتابخانه", "Library", "books"),
                                        ("culture.html", "هنر و فرهنگ", "Arts & culture", "arts"),
                                        ("health.html", "سلامت و پزشکی", "Health & medicine", "health"),
                                        (None, "ورزش", "Sports", "health")]),
    (("داده و ابزار", "Data & tools"), [("prices.html", "قیمت‌ها", "Prices", "prices"), ("calendar.html", "تقویم بازار", "Market calendar", "calendar"),
                                      ("press.html", "مرور مطبوعات", "Press review", "press"), ("companies.html", "بانک شرکت‌ها", "Company bank", "companies"),
                                      ("navigator.html", "راهنمای مجوزها", "Licence guide", "whitepaper"), ("fact-check.html", "راستی‌آزمایی", "Fact check", "whitepaper")]),
    (("یادگیری", "Learning"), [("learn-earn.html", "یاد بگیر، توکن بگیر", "Learn and earn", "tmn"),
                               ("guides-emergency.html" if GUIDES_PUBLIC else None, "اتفاقی افتاده؟", "Something happened?", "calendar")]),
    (("دیتومان", "Ditoman"), [("tmn.html", "توکن TMN", "TMN token", "tmn"), ("whitepaper", "وایت‌پیپر", "Whitepaper", "whitepaper"),
                              ("about.html", "درباره‌ی دیتومان", "About", "posts"), ("editorial.html", "خط‌مشی تحریریه", "Editorial policy", "press"),
                              ("contact.html", "تماس", "Contact", "posts")]),
]


# reports whose free-text category does not say which section they belong to (reviewed 2 Dec 2026)
DESK_FIX = {
    "artex-ai-cyberattacks-2026.html": "technology", "ai-jobs-wrong-question.html": "technology",
    "ai-small-business.html": "technology", "ai-tickets.html": "technology", "iran-online-media-2026.html": "technology",
    "news-readers.html": "technology", "geothermal-energy.html": "technology", "harvard-pacific-spherules-interstellar-claim-2026.html": "technology", "starlink-mobile-future-of-wireless.html": "technology", "global-literacy-iran-2026.html": "lights", "project-faro.html": "markets",
    "kids-ai-money.html": "learn", "household-economy.html": "learn", "oldest-cities.html": "learn", "iran-economics-books-readers-inflation.html": "learn",
    "push-ups-at-98-never-too-late.html": "lights",
}
HUBS = {"learn.html", "index.html", "classic.html", "posts.html", "markets.html", "technology.html", "lights-on.html", "books.html", "iran.html"}


def desk_of(x):
    if x["u"] in DESK_FIX:
        return DESK_FIX[x["u"]]
    ce = (x.get("ce") or "").lower()
    if x["k"] == "lesson":
        return "learn"
    if "book" in ce:
        return "library"
    if "check" in ce:
        return "check"
    if any(w in ce for w in ("lights on", "opportunity", "achievement", "agritech")) or ce == "iran":
        return "lights"
    if any(w in ce for w in ("tech", "cyber", "ai &", "ai and", "media")):
        return "technology"
    if any(w in ce for w in ("literacy", "history", "learn")):
        return "learn"
    return "markets"


def esc(s):
    return html.escape(s or "", quote=True)


def t(fa, en):
    return f'<span class="i-fa" lang="fa">{fa}</span><span class="i-en" lang="en">{en}</span>'


def fa_num(s):
    return str(s).translate(FA_DIG)


def solar(y, m, d):
    """A Gregorian day as readers of the Persian pages see it: «۱ دی ۱۴۰۵» (23 Dec 2026)."""
    jy, jm, jd = g2j(y, m, d)
    return f"{fa_num(jd)} {SOLAR_MONTH[jm - 1]} {fa_num(jy)}"


def day(d):
    y, m, dd = (int(p) for p in d.split("-"))
    return t(solar(y, m, dd), f"{dd} {EN_MONTH[m - 1]}")


def when(x):
    """The story's date, with the hour and minute it was published (Tehran time) when that is known."""
    ts = x.get("ts")
    if not ts:
        return f'<time datetime="{x["date"]}">{day(x["date"])}</time>'
    loc = ts.astimezone(TEHRAN)
    hm = f"{loc.hour:02d}:{loc.minute:02d}"
    return (f'<time datetime="{ts.strftime("%Y-%m-%dT%H:%M:%SZ")}">'
            f'{t(f"{solar(loc.year, loc.month, loc.day)}، {fa_num(hm)}", f"{loc.day} {EN_MONTH[loc.month - 1]}, {hm} Tehran")}</time>')


_FIRST = {}


def first_added(name):
    """Day a page was first committed (the workflow checks out the full history)."""
    if not _FIRST:
        import subprocess
        try:
            out = subprocess.run(["git", "log", "--diff-filter=A", "--name-only", "--format=@%as", "--", "*.html"],
                                 cwd=ROOT, capture_output=True, text=True, timeout=120).stdout
        except Exception:
            out = ""
        day = None
        for line in out.splitlines():
            if line.startswith("@"):
                day = line[1:]
            elif line.strip():
                _FIRST[line.strip()] = day   # log runs newest first, so the oldest add wins
        _FIRST.setdefault("", "")
    return _FIRST.get(name)


_PUB = {}


def published_at(name):
    """When a page reached the site: the time of the commit that first added it to main (UTC, ISO 8601), from the
    full history the workflow checks out. None when unknown (4 Dec 2026: stories of the same day are ordered by it)."""
    if not _PUB:
        import subprocess
        try:
            out = subprocess.run(["git", "log", "--diff-filter=A", "--name-only", "--format=@%cI", "--", "*.html"],
                                 cwd=ROOT, capture_output=True, text=True, timeout=120).stdout
        except Exception:
            out = ""
        when = None
        for line in out.splitlines():
            if line.startswith("@"):
                when = line[1:]
            elif line.strip():
                _PUB[line.strip()] = when   # newest first, so the first add wins
        _PUB.setdefault("", "")
    ts = _PUB.get(name)
    if not ts:
        return None
    return datetime.datetime.fromisoformat(ts).astimezone(datetime.timezone.utc)


TEHRAN = datetime.timezone(datetime.timedelta(hours=3, minutes=30))   # Iran has kept standard time since 2022


def load():
    items = json.loads(media_site.read(ROOT / "search-index.json"))
    out = []
    for x in items:
        if x["k"] not in ("story", "lesson") or not x.get("i") or x["u"] in HUBS:
            continue
        if x["k"] == "story":
            if x["u"] in set(FRONT.get("image_quarantine", [])):
                print("Image quarantine:", x["u"])
                continue
            ph = photo_of(x)
            folder = x["i"].rsplit("/", 1)[0]
            wide = f"{folder}/site-16x9.webp"
            if not valid_image(x["i"]):
                if ph:
                    x["i"] = ph["file"] + "-800.webp"
                elif valid_image(wide, "wide"):
                    x["i"] = wide
                else:
                    print("Skipped report with invalid cover:", x["u"])
                    continue
            if (x["i"] == "og-site.jpg" or x["i"].startswith("editorial/_desk-")) and not ph and not valid_image(wide, "wide"):
                print("Skipped report without an editorial cover:", x["u"])
                continue
            if x.get("ie") and (not valid_image(x["ie"]) or x["ie"].startswith("editorial/_desk-")):
                x["ie"] = ""
        src = (ROOT / x["u"]).read_text(encoding="utf-8")
        m = re.search(r'"datePublished":\s*"(\d{4}-\d\d-\d\d)', src)
        x["date"] = m.group(1) if m else (first_added(x["u"]) or datetime.date.today().isoformat())
        ts = published_at(x["u"])
        # the exact time only when it belongs to the published day (older pages imported later keep their own date)
        x["ts"] = ts if ts and ts.date().isoformat() == x["date"] else None
        x["sort"] = x["ts"].isoformat() if x["ts"] else x["date"] + "T00:00:00+00:00"
        x["desk"] = desk_of(x)
        out.append(x)
    out.sort(key=lambda x: x["sort"], reverse=True)
    return out


PHOTOS = json.loads((ROOT / "data" / "photos.json").read_text(encoding="utf-8")) if (ROOT / "data" / "photos.json").exists() else {}
KIND = {"archive": ("عکس آرشیوی", "Archive photo"), "related": ("تصویر مرتبط", "Related image")}
# On the home page the kind of picture is named on the date line instead of on the photo (manager, 17 Dec 2026, part ج-4).
DATE_KIND = dict(KIND, concept=("تصویر مفهومی", "Concept image"))
HOME = False   # True while front() builds the home page


def kind_note(x):
    """' · Archive photo' after the date, on the home page only."""
    ph = photo_of(x) if HOME else None
    if not ph or ph["kind"] not in DATE_KIND:
        return ""
    return f'<span class="fp-pk">{t(*DATE_KIND[ph["kind"]])}</span>'


def photo_of(x):
    ph = PHOTOS.get(x["u"][:-5]) if THEME == "o" else None
    if ph and valid_image(ph["file"] + "-800.webp") and valid_image(ph["file"] + "-1600.webp"):
        return ph
    return None


# how wide each kind of picture is drawn on the homepage, so the browser fetches the smallest file that is sharp
# enough: (editorial photo, filling its box; square cover, drawn at the height of its box) — measured 4 Dec 2026
SIZES = {"lead": ("(max-width: 960px) 100vw, 460px", "(max-width: 960px) 56vw, 310px"),
         "pick": ("84px", "64px"), "row": ("92px", "92px"), "slide": ("258px", "172px"),
         "std": ("(max-width: 960px) 100vw, 490px", "(max-width: 960px) 60vw, 330px")}


def _small(path):
    """The 240-pixel copy next to a cover (social/<slug>/card.webp -> thumb.webp, en-card.webp -> en-thumb.webp)."""
    thumb = re.sub(r"(^|/)(en-|ar-)?card\.webp$", r"\1\2thumb.webp", path)
    return thumb if thumb != path and valid_image(thumb, "thumb") else None


def _wide(path, sizes):
    """A wide site picture (social/<slug>/site-16x9.webp) through its 800 and 1600 px copies from make_thumbs.py,
    so a phone fetches ~50 KB instead of an original that can be 1.5 MB. None when the copies are missing."""
    if not path or not path.endswith("site-16x9.webp"):
        return None
    base = path[:-len(".webp")]
    s800, s1600 = f"{base}-800.webp", f"{base}-1600.webp"
    if valid_image(s800) and valid_image(s1600):
        return f'src="{esc(s800)}" srcset="{esc(s800)} 800w, {esc(s1600)} 1600w" sizes="{sizes}"'
    return None


def editorial_variants(path, sizes):
    """Reuse existing article WebPs on the home page; never create or overwrite source images."""
    if not path or not re.fullmatch(r"editorial/.+/16x9-(?:400|800|1600)\.webp", path):
        return None
    from PIL import Image
    stem = path.rsplit("-", 1)[0]
    candidates = []
    for width in (400, 800, 1600):
        file = f"{stem}-{width}.webp"
        if not valid_image(file, "thumb" if width == 400 else "cover"):
            continue
        try:
            with Image.open(ROOT / file) as im:
                w, h = im.size
            if w > 0 and h > 0 and abs(w / h - 16 / 9) < 0.04:
                candidates.append((file, w, h))
        except (OSError, ValueError):
            continue
    if not candidates or not any(w >= 800 for _, w, _ in candidates):
        return None
    # Width descriptors must describe the actual file, even when an original was smaller.
    unique = {w: (file, w, h) for file, w, h in candidates}
    candidates = sorted(unique.values(), key=lambda c: c[1])
    fallback, w, h = next(c for c in candidates if c[1] >= 800)
    srcset = ", ".join(f"{esc(file)} {width}w" for file, width, _ in candidates)
    return f'src="{esc(fallback)}" srcset="{srcset}" sizes="{sizes}" width="{w}" height="{h}"'


def prioritize_english_lead(text):
    """The bilingual template delays its English lead; the standalone English page must not."""
    def lead_image(match):
        def promote(img):
            tag = img.group(0)
            if 'lang="en"' not in tag:
                return tag
            tag = re.sub(r'\s+(?:loading|fetchpriority)="[^"]*"', "", tag)
            return tag.replace("<img ", '<img fetchpriority="high" ', 1)
        return re.sub(r"<img\b[^>]*>", promote, match.group(0))
    return re.sub(r'<span class="ld-img[^"]*"[^>]*>.*?(?=<span class="ld-body">)',
                  lead_image, text, count=1, flags=re.S)


def cover(x, cls="", eager=False, kind="std"):
    load_attr = ' fetchpriority="high"' if eager else ' loading="lazy" decoding="async"'
    other = ' loading="lazy" decoding="async"' if eager else load_attr
    ph = photo_of(x)
    size_ph, size_cv = SIZES.get(kind, SIZES["std"])
    if ph:   # the text-free editorial photo; the designed cover stays for social media
        w, h = ph["sizes"]["800"]
        src = f'src="{ph["file"]}-800.webp" srcset="{ph["file"]}-800.webp 800w, {ph["file"]}-1600.webp {ph["sizes"]["1600"][0]}w" sizes="{size_ph}"'
        badge = f'<span class="fp-kind">{t(*KIND[ph["kind"]])}</span>' if ph["kind"] in KIND else ""
        pos = f' style="object-position:{ph["focus"]}"' if ph.get("focus") else ""
        return (f'<img class="i-fa ph {cls}" lang="fa"{pos} {src} alt="{esc(ph["caption"]["fa"])}" width="{w}" height="{h}"{load_attr} />'
                f'<img class="i-en ph {cls}" lang="en"{pos} {src} alt="{esc(ph["caption"]["en"])}" width="{w}" height="{h}"{other} />{badge}')
    if not valid_image(x["i"]):
        return '<span class="fp-no-image" aria-hidden="true"></span>'
    en = x["ie"] if valid_image(x.get("ie")) else x["i"]

    def src(path):
        editorial = editorial_variants(path, size_ph)
        if editorial:
            return editorial
        wide = _wide(path, size_ph)
        if wide:
            return wide + ' width="1600" height="900"'
        small = _small(path)
        attrs = (f'src="{esc(path)}" srcset="{esc(small)} 240w, {esc(path)} 900w" sizes="{size_cv}"' if small
                 else f'src="{esc(path)}"')
        return attrs + ' width="900" height="900"'
    if kind == "lead":
        # Lead frame (manager and ChatGPT, 4 Dec 2026, Issue #11): a report may bring its own horizontal picture for the site,
        # social/<folder>/site-16x9.webp (and en-site-16x9.webp), which fills the frame. Otherwise the square cover is shown
        # whole, and the space beside it is filled with a soft blur of the same picture, so no empty bands and no cut text.
        folder = x["i"].rsplit("/", 1)[0]
        wide_fa, wide_en = f"{folder}/site-16x9.webp", f"{folder}/en-site-16x9.webp"
        if valid_image(wide_fa, "wide"):
            wen = wide_en if valid_image(wide_en, "wide") else wide_fa

            return (f'<img class="i-fa is-wide {cls}" lang="fa" {_wide(wide_fa, size_ph) or f'src="{esc(wide_fa)}"'} alt="{esc(x["f"])}" width="1600" height="900"{load_attr} />'
                    f'<img class="i-en is-wide {cls}" lang="en" {_wide(wen, size_ph) or f'src="{esc(wen)}"'} alt="{esc(x["t"])}" width="1600" height="900"{other} />')
        fill = _small(x["i"]) or x["i"]
        fill_en = _small(en) or en
        return (f'<span class="cv-fill i-fa" lang="fa" aria-hidden="true" style="background-image:url(\'{esc(fill)}\')"></span>'
                f'<span class="cv-fill i-en" lang="en" aria-hidden="true" style="background-image:url(\'{esc(fill_en)}\')"></span>'
                f'<img class="i-fa {cls}" lang="fa" {src(x["i"])} alt="{esc(x["f"])}"{load_attr} />'
                f'<img class="i-en {cls}" lang="en" {src(en)} alt="{esc(x["t"])}"{other} />')
    return (f'<img class="i-fa {cls}" lang="fa" {src(x["i"])} alt="{esc(x["f"])}"{load_attr} />'
            f'<img class="i-en {cls}" lang="en" {src(en)} alt="{esc(x["t"])}"{other} />')


def pill(x):
    if HOME:  # These cards are already links. Never nest another link in them.
        fa, en, _ = cat_of(x)
        return f'<span class="dm-cat">{t(fa, en)}</span>'
    d = DESKS[x["desk"]]
    c = desk_color(x["desk"])
    return f'<span class="fp-pill" style="--dk:{c};color:{ink(c)}">{t(d["fa"], d["en"])}</span>'


# Homepage labels are a presentation layer. Do not rewrite the feed or the desks used by other pages.
# Each rule names a real landing page in both languages.
HOME_CATEGORIES = {
    "markets": ("بازار و اقتصاد", "Markets", "markets.html"),
    "bourse": ("بورس", "Bourse", "bourse.html"),
    "technology": ("فناوری", "Technology", "technology.html"),
    "industry": ("انرژی و صنعت", "Energy & Industry", "iran-industry.html"),
    "city": ("معماری و شهر", "Architecture & City", "housing.html"),
    "culture": ("تاریخ و فرهنگ", "History & Culture", "culture.html"),
    "learn": ("آموزش", "Learn", "learn.html"),
    "library": ("کتاب", "Books", "books.html"),
    "lights": ("درون ایران", "Inside Iran", "iran.html"),
    "check": ("راستی‌آزمایی", "Fact Check", "fact-check.html"),
}
HOME_TOPICS = (
    ("check", ("fact check", "fact-check", "راستی")),
    ("bourse", ("bourse", "بورس")),
    ("library", ("book", "کتاب")),
    ("city", ("housing", "architecture", "مسکن", "معماری", "شهرسازی")),
    ("industry", ("energy", "industry", "انرژی", "صنعت", "خودرو", "نفت")),
    ("culture", ("culture", "history", "heritage", "تاریخ", "فرهنگ", "میراث")),
    ("technology", ("technology", "science", "فناوری", "علم")),
    ("learn", ("learn", "آموزش", "سواد")),
    ("lights", ("inside iran", "lights on", "درون ایران", "چراغ روشن")),
)


def cat_of(x):
    desk, page = x["desk"], x["u"]
    if desk in ("check", "learn", "library"):
        return HOME_CATEGORIES[desk]
    if page in AUTO_STORIES:
        return HOME_CATEGORIES["industry"]
    if any(page in row[5] for row in HOUSING_CATS):
        return HOME_CATEGORIES["city"]
    words = (x.get("c") or "") + " " + (x.get("ce") or "").lower()
    for key, hints in HOME_TOPICS:
        if any(hint in words for hint in hints):
            return HOME_CATEGORIES[key]
    return HOME_CATEGORIES.get(desk, HOME_CATEGORIES["markets"])



def cat_label(x, lead=False):
    """The label as its own link (never inside the card's link: the card is a box with one stretched headline link).
    On the lead: «گزارش منتخب · <category>» on one line."""
    fa, en, page = cat_of(x)
    name = t(esc(fa), esc(en))
    cat = f'<a class="dm-cat" href="{page}">{name}</a>' if page else f'<span class="dm-cat">{name}</span>'
    if lead:
        return f'<span class="dm-catline ld-kick">{t("گزارش منتخب", "Lead report")}<span class="dm-sep" aria-hidden="true">·</span>{cat}</span>'
    return f'<span class="dm-catline">{cat}</span>'


def go(x, inner, cls="fp-t"):
    """The headline: the one link of a home card, stretched over the whole card (CSS .dm-go::after)."""
    return f'<b class="{cls}"><a class="dm-go" href="{esc(x["u"])}">{inner}</a></b>'


def card(x, kind="std"):
    if HOME and kind == "slide":   # "Latest" on the home page: the category is its own link (17 Dec 2026)
        return (f'<div class="fp-card fp-{kind} dm-box">'
                f'<span class="fp-img">{cover(x, kind="slide")}</span>'
                f'<span class="fp-body">{cat_label(x)}{go(x, t(esc(x["f"]), esc(x["t"])))}'
                f'<span class="fp-meta">{when(x)}{kind_note(x)}</span></span></div>')
    return (f'<a class="fp-card fp-{kind}" href="{esc(x["u"])}">'
            f'<span class="fp-img">{cover(x, kind="slide" if kind == "slide" else "std")}</span>'
            f'<span class="fp-body">{pill(x)}<b class="fp-t">{t(esc(x["f"]), esc(x["t"]))}</b>'
            f'<span class="fp-meta">{when(x)}{kind_note(x)}</span></span></a>')


def row(x):
    return (f'<a class="fp-row" href="{esc(x["u"])}"><span class="fp-thumb">{cover(x, kind="row")}</span>'
            f'<span class="fp-body">{pill(x)}<b class="fp-t">{t(esc(x["f"]), esc(x["t"]))}</b>'
            f'<span class="fp-meta">{when(x)}{kind_note(x)}</span></span></a>')


def head(title_fa, title_en, more=None):
    link = f'<a class="fp-more" href="{more}">{t("همه", "See all")}<i aria-hidden="true"></i></a>' if more else ""
    return f'<div class="fp-head"><h2>{t(title_fa, title_en)}</h2>{link}</div>'


FRONT = json.loads((ROOT / "data" / "front.json").read_text(encoding="utf-8")) if (ROOT / "data" / "front.json").exists() else {}


def pinned(now=None):
    """Stories held in the lead by an editor: data/front.json "pin", each {"u": page, "until": ISO time (UTC)}.
    A pin without "until", or past it, is ignored, so no report stays on top by accident."""
    now = now or datetime.datetime.now(datetime.timezone.utc)
    out = []
    for p in FRONT.get("pin", []):
        try:
            until = datetime.datetime.fromisoformat(p["until"].replace("Z", "+00:00"))
        except (KeyError, ValueError, AttributeError):
            continue
        if until.tzinfo is None:
            until = until.replace(tzinfo=datetime.timezone.utc)
        if until > now:
            out.append(p["u"])
    return out


def lead_items(pool):
    """The lead is the newest story (by the time it was published), unless an editor has pinned one until a set time;
    the next three newest are the editors' picks. Stories in data/front.json "not_lead" are left out of both
    (4 Dec 2026: before, the newest story with an editorial photo led, so a two-day-old report could stay on top)."""
    ok = [x for x in pool if x["u"] not in set(FRONT.get("not_lead", []))]
    if not ok:
        return []
    pins = [x for u in pinned() for x in ok if x["u"] == u]
    main = pins[0] if pins else ok[0]
    return [main] + [x for x in ok if x is not main][:3]


def lead(items, utility):
    """Lead story and editors' picks, in the manner of Reuters / FT: one horizontal photo, the headline once,
    two or three lines of standfirst, the whole card clickable; picks as plain rows of equal height."""
    main, picks = items[0], items[1:4]
    rows = "".join(
        f'<div class="ld-row dm-box"><span class="ld-rt">{cat_label(x)}{go(x, t(esc(x["f"]), esc(x["t"])), "ld-rh")}'
        f'<span class="fp-meta">{when(x)}{kind_note(x)}</span></span><span class="ld-th{" is-ph" if photo_of(x) else ""}">{cover(x, kind="pick")}</span></div>'
        for x in picks)
    return f"""
    <section class="ld" aria-label="Lead">
      <div class="ld-main dm-box">
        <span class="ld-img{" is-ph" if photo_of(main) else ""}">{cover(main, eager=True, kind="lead")}{credit(main)}</span>
        <span class="ld-body">
          {cat_label(main, lead=True)}
          {go(main, t(esc(main['f']), esc(main['t'])), "ld-t")}
          <span class="ld-dek">{t(esc(dek(main, 'fa')), esc(dek(main, 'en')))}</span>
          <span class="fp-meta ld-when">{when(main)}{kind_note(main)}</span>
          <span class="ld-more">{t("ادامه‌ی گزارش", "Read the report")}<i aria-hidden="true"></i></span>
        </span>
      </div>
      <div class="home-briefs">
      <div class="ld-picks">
        <span class="ld-h">{t("انتخاب تحریریه", "Editors' picks")}</span>
        {rows}
      </div>
      {utility}
      </div>
    </section>"""


def keep(s):
    return f'<span translate="no"><!--i18n:keep-->{esc(s)}<!--/i18n:keep--></span>'


def credit(x):
    ph = photo_of(x)
    if not ph:   # the designed cover, not a news photograph (it may hold drawn or generated imagery): said so on the lead
        return f'<span class="fp-kind">{t("طرح جلد دیتومان", "Ditoman cover design")}</span>'

    return f'<span class="fp-credit"><span class="fp-credit-by"><span>{t("عکس:", "Photo:")}</span>{keep(ph["author"])}</span></span>'


def clip(text, n=170):
    """At most n characters, cut at a word boundary and ended with «…» (18 Dec 2026: the lead's standfirst stopped
    mid-word, «…با منب»). Text that fits is returned whole."""
    text = " ".join(text.split())
    if len(text) <= n:
        return text
    cut = text[:n]
    space = cut.rfind(" ")
    if space > n // 2:
        cut = cut[:space]
    return cut.rstrip(" ،,؛;:-–—(«") + "…"


def dek(x, lang):
    """A short standfirst. The index keeps one description per page (Persian); English pages have their own."""
    if lang == "fa":
        return clip((x.get("d") or "").split(". Ditoman")[0])
    p = ROOT / x["u"].replace(".html", ".en.html")
    if p.exists():
        m = re.search(r'<meta name="description" content="([^"]*)"', p.read_text(encoding="utf-8"))
        if m:
            return clip(html.unescape(m.group(1)))
    return ""


def tools():
    items = [("fact-check.html", "راستی‌آزمایی", "Fact check", "ادعاها، سنجیده با منبع", "Claims tested against sources", "M4 12l5 5 11-11"), ("prices.html", "قیمت‌های زنده", "Live prices", "دلار، طلا، سکه، بیت‌کوین", "Dollar, gold, coin, bitcoin", "M4 16l5-6 4 3 7-8"),
             ("tools.html", "ابزارهای مالی", "Financial tools", "طلا، ارز، وام، حقوق، تورم", "Gold, currency, loans, pay, inflation", "M6 3h12v18H6z M9 7h6 M9 11h.01 M12 11h.01 M15 11h.01 M9 15h.01 M12 15h.01 M15 15h.01"),
             ("calendar.html", "تقویم بازار", "Market calendar", "رویدادهای هفته", "The week's events", "M5 5h14v15H5zM5 10h14M9 3v4M15 3v4"),
             ("companies.html", "بانک شرکت‌ها", "Company bank", "پرونده‌ی شرکت‌های ایرانی", "Records of Iranian companies", "M4 20V6l8-3v17M12 9l8 3v8M3 20h18"),
             ("iran.html#glance", "ایران در یک نگاه", "Iran at a glance", "ده شاخص با منبع", "Ten sourced indicators", "M12 21s-6.5-5.7-6.5-11a6.5 6.5 0 0 1 13 0c0 5.3-6.5 11-6.5 11z")]
    cells = "".join(
        f'<a class="fp-tool" href="{h}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="{p}" fill="none" stroke="currentColor" '
        f'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg><span><b>{t(fa, en)}</b><small>{t(sfa, sen)}</small></span></a>'
        for h, fa, en, sfa, sen, p in items)
    return f'<nav class="fp-tools" aria-label="Tools">{cells}</nav>'


def latest(items):
    if not items:
        return ""
    cards = "".join(card(x, "slide") for x in items[:10])   # the caller leaves out what the lead already shows
    return f"""
    <section class="fp-sec dm-sec" id="latest">
      {head("تازه‌ها", "Latest", "posts.html")}
      <div class="fp-swipe" data-swipe>
        <button class="fp-arrow fp-prev" type="button" aria-label="Previous"></button>
        <div class="fp-track">{cards}</div>
        <button class="fp-arrow fp-next" type="button" aria-label="Next"></button>
      </div>
    </section>"""


# the price pages, linked in plain text under the home page's prices (23 Dec 2026): readers and search engines reach them
PRICE_LINKS = [("usd-price.html", "دلار", "Dollar"), ("eur-price.html", "یورو", "Euro"), ("cny-price.html", "یوان", "Yuan"),
               ("gbp-price.html", "پوند", "Pound"), ("aed-price.html", "درهم", "Dirham"), ("gold-18k-price.html", "طلای ۱۸ عیار", "18k gold"),
               ("silver-price.html", "نقره", "Silver"), ("bitcoin-price.html", "بیت‌کوین", "Bitcoin"), ("brent-oil-price.html", "نفت برنت", "Brent oil")]


def price_links():
    links = "".join(f'<a href="{u}">{t(fa, en)}</a>' for u, fa, en in PRICE_LINKS if (ROOT / u).exists())
    return f'<p class="fp-stamp fp-plinks"><span>{t("نمودار و تاریخچه:", "Chart and history:")}</span>{links}</p>' if links else ""


def market_numbers():
    m = json.loads((ROOT / "market" / "latest.json").read_text(encoding="utf-8"))
    ir, gl = m["iran"], m["global"]

    def cell(fa, en, value_fa, value_en, chg, unit_fa, unit_en):
        # no change (0.00% once rounded) and a missing change show nothing (23 Dec 2026)
        try:
            chg = float(chg)
        except (TypeError, ValueError):
            chg = None
        if chg is None or chg != chg or round(chg, 2) == 0:
            move = ""
        else:
            pct = t(fa_num(f"{abs(chg):.2f}") + "٪", f"{abs(chg):.2f}%")
            up = chg > 0
            move = f'<span class="fp-chg {"up" if up else "dn"}">{"▲" if up else "▼"} {pct}</span>'
        return (f'<div class="fp-num"><span class="fp-num-l">{t(fa, en)}</span><b>{t(value_fa, value_en)}</b>'
                f'<span class="fp-num-u">{t(unit_fa, unit_en)}</span>{move}</div>')

    def toman(v):
        return fa_num(f"{v:,.0f}"), f"{v:,.0f}"
    cells = []
    for key, fa, en in (("usd", "دلار", "US dollar"), ("cny", "یوان چین", "Chinese yuan")):
        f, e = toman(ir[key]["value_toman"])
        cells.append(cell(fa, en, f, e, ir[key].get("chg"), "تومان", "toman"))
    g = ir["gold18_gram"]["value_toman"] / 1e6
    cells.append(cell("طلای ۱۸ عیار", "18K gold, gram", fa_num(f"{g:.2f}"), f"{g:.2f}", ir["gold18_gram"].get("chg"), "میلیون تومان", "M toman"))
    b = gl["btc"]["value"]
    cells.append(cell("بیت‌کوین", "Bitcoin", fa_num(f"{b:,.0f}"), f"{b:,.0f}", gl["btc"].get("chg"), "دلار", "USD"))
    ts = datetime.datetime.fromisoformat(m["fetched_utc"].replace("Z", "+00:00"))
    ts = (ts if ts.tzinfo else ts.replace(tzinfo=datetime.timezone.utc)).astimezone(TEHRAN)
    stamp_fa = f"{solar(ts.year, ts.month, ts.day)}، ساعت {fa_num(ts.strftime('%H:%M'))} به وقت تهران"
    stamp_en = f"{ts.day} {EN_MONTH[ts.month - 1]}, {ts.strftime('%H:%M')} Tehran"
    return (f'<div class="fp-nums">{"".join(cells)}</div>'
            f'<p class="fp-stamp"><span>{t("آخرین به‌روزرسانی: " + stamp_fa, "Last updated: " + stamp_en)}</span>'
            f'<a href="prices.html">{t("همه‌ی قیمت‌ها", "All prices")}</a></p>{price_links()}')


def headline(x):
    return (f'<a class="fp-hl" href="{esc(x["u"])}"><b class="fp-t">{t(esc(x["f"]), esc(x["t"]))}</b>'
            f'<span class="fp-meta">{when(x)}</span></a>')


def desk_band(key, items, n=4, numbers=False, layout="split"):
    d = DESKS[key]
    mine = [x for x in items if x["desk"] == key][:n]
    if not mine:
        return ""
    first, rest = mine[0], mine[1:]
    extra = market_numbers() if numbers else ""
    accent = "" if HOME else f' style="--dk:{desk_color(key)}"'
    if layout == "grid3":      # three equal picture cards, then three plain headlines
        return f"""
    <section class="fp-sec fp-desk fp-l-grid3 dm-sec"{accent} id="{key}">
      {head(d['fa'], d['en'], d['href'])}
      <div class="fp-three">{''.join(card(x) for x in mine[:3])}</div>
      <div class="fp-hls">{''.join(headline(x) for x in mine[3:6])}</div>
    </section>"""
    if layout == "feature":    # one wide story across the page, then four small cards
        return f"""
    <section class="fp-sec fp-l-feature dm-sec"{accent} id="{key}">
      {head(d['fa'], d['en'], d['href'])}
      <a class="fp-wide" href="{esc(first['u'])}">
        <span class="fp-wide-img">{cover(first)}</span>
        <span class="fp-wide-body">{pill(first)}<b class="fp-wide-t">{t(esc(first['f']), esc(first['t']))}</b>
        <span class="fp-dek">{t(esc(dek(first, 'fa')), esc(dek(first, 'en')))}</span>{f'<span class="fp-meta">{when(first)}{kind_note(first)}</span>' if HOME else ''}
        <span class="fp-cta fp-cta-g">{t("بخوانید", "Read")}<i aria-hidden="true"></i></span></span>
      </a>
      <div class="fp-four">{''.join(card(x) for x in rest[:4])}</div>
    </section>"""
    return f"""
    <section class="fp-sec fp-desk dm-sec"{accent} id="{key}">
      {head(d['fa'], d['en'], d['href'])}
      {extra}
      <div class="fp-split">{card(first, 'big')}<div class="fp-list">{''.join(row(x) for x in rest)}</div></div>
    </section>"""


def no_zero(tagline, sep):
    """A company's one line without a part whose share rounds to 0.00% (the card of the day; 23 Dec 2026)."""
    parts = [p for p in tagline.split(sep) if not re.search(r"(?<![\d۰-۹])(?:0\.0+%|۰٫۰+٪)", p)]
    return (sep + " ").join(p.strip() for p in parts) or tagline


def company_of_day():
    comps = []
    for f in sorted((ROOT / "data" / "companies").glob("*.json")):
        c = json.loads(f.read_text(encoding="utf-8"))
        if c.get("status") == "published" and (ROOT / "companies" / c["slug"] / "cover.webp").exists():
            comps.append(c)
    return comps[datetime.date.today().toordinal() % len(comps)] if comps else None


def today_lines(items, lead=None):
    """The line of the day on each of the four cards at the top of the home page. A part that is missing
    is left out, and the card then shows its fixed line."""
    out = {}
    x = next((x for x in items if x["desk"] == "lights" and x["k"] == "story" and x["u"] != lead), None)
    if x:
        out["lights-on"] = (x["u"], re.split("[؛:]", x["f"])[0].strip(), re.split("[;:,] ", x["t"])[0].strip())
    c = company_of_day()
    if c:
        out["iran-atlas"] = (c["slug"] + ".html", "شرکت امروز: " + c["name"]["fa"], "Today: " + c["name"]["en"])
    b = book_today()
    if b:
        out["learning"] = (b["u"], "کتاب امروز: " + re.sub("^خلاصه(‌ی)? کتاب ", "", b["f"]).strip("«» "), "Today: " + re.sub("^Book summary: ", "", b["t"]))
    return out


def navigator():
    nav = json.loads((ROOT / "data" / "iran" / "navigator.json").read_text(encoding="utf-8"))
    cells = "".join(
        f'<a class="fp-pil" href="{p.get("href") or "iran.html#pillars"}">'
        f'<img src="iran/pillars/{p["n"]:02d}-s.webp" alt="" loading="lazy" width="480" height="320" />'
        f'<b>{t(esc(p["name"]["fa"]), esc(p["name"]["en"]))}</b></a>' for p in nav["pillars"])
    comps = []
    for f in sorted((ROOT / "data" / "companies").glob("*.json")):
        c = json.loads(f.read_text(encoding="utf-8"))
        if c.get("status") == "published" and (ROOT / "companies" / c["slug"] / "cover.webp").exists():
            comps.append(c)
    pick = comps[datetime.date.today().toordinal() % len(comps)]
    return f"""
    <section class="fp-sec fp-nav dm-sec" id="navigator">
      <div class="fp-nav-top">
        <div>
          <span class="fp-kicker" translate="no"><!--i18n:keep-->IRAN NAVIGATOR<!--/i18n:keep--></span>
          <h2>{t("ایران را با داده بشناسیم", "Know Iran through data")}</h2>
          <p>{t("از سرزمین و جمعیت تا صنعت و فناوری؛ هر عدد با سال و منبع.", "From land and people to industry and technology. Every number has a year and a source.")}</p>
          <form class="fp-find" action="companies.html" method="get" role="search">
            <input type="search" name="q" data-fa="نام شرکت، صنعت یا محصول" data-en="Company, industry or product" placeholder="نام شرکت، صنعت یا محصول" aria-label="جست‌وجوی شرکت‌ها" data-en-label="Search companies" />
            <button type="submit">{t("جست‌وجو", "Search")}</button>
          </form>
        </div>
        <a class="fp-comp" href="{pick['slug']}.html">
          <img src="companies/{pick['slug']}/cover.webp" alt="" loading="lazy" />
          <span class="fp-comp-b"><small>{t("شرکت امروز", "Company of the day")}</small>
          <b>{t(esc(pick['name']['fa']), esc(pick['name']['en']))}</b>
          <span>{t(esc(no_zero(pick['tagline']['fa'], '؛')[:110]), esc(no_zero(pick['tagline']['en'], ';')[:110]))}</span></span>
        </a>
      </div>
      <div class="fp-pils">{cells}</div>
      <a class="fp-more fp-more-c" href="iran.html">{t("ورود به ایران نویگیتر", "Open Iran Navigator")}<i aria-hidden="true"></i></a>
    </section>"""


def book_today():
    """«کتاب امروز»: the book with the newest posted_at in data/books/state.json, with its title and picture from
    search-index.json. None when that book cannot be found there (learn_library then picks a card as before)."""
    try:
        state = json.loads((ROOT / "data" / "books" / "state.json").read_text(encoding="utf-8"))
        posted = [(datetime.datetime.fromisoformat(v["posted_at"]), slug) for slug, v in state.items() if v.get("posted_at")]
        page = max(posted)[1] + ".html"
        x = next(x for x in json.loads(media_site.read(ROOT / "search-index.json")) if x["u"] == page)
        if x.get("t") and x.get("f") and valid_image(x.get("i")) and (ROOT / page).exists():
            return x
    except (OSError, ValueError, KeyError, TypeError, AttributeError, StopIteration):
        pass
    return None


def learn_library(items):
    lesson = next((x for x in items if x["k"] == "lesson"), None)
    book = book_today() or next((x for x in items if x["desk"] == "library"), None)
    if not (lesson or book):
        return ""

    def box(x, lab_fa, lab_en, more, more_fa, more_en):
        if not x:
            return ""
        jacket = f'assets/books/web/{x["u"].removesuffix(".html")}.webp'
        if x is book and (ROOT / jacket).is_file():
            image = f'<img class="home-jacket" src="{esc(jacket)}" alt="" width="90" height="120" loading="lazy">'
        else:
            image = cover(x)
        return (f'<div class="fp-duo"><a class="fp-duo-main" href="{esc(x["u"])}"><span class="fp-img">{image}</span>'
                f'<span class="fp-body"><span class="fp-kicker">{t(lab_fa, lab_en)}</span><b class="fp-t">{t(esc(x["f"]), esc(x["t"]))}</b></span></a>'
                f'<a class="fp-more" href="{more}">{t(more_fa, more_en)}<i aria-hidden="true"></i></a></div>')
    return f"""
    <section class="fp-sec fp-learn dm-sec" id="learn">
      {head("یادگیری امروز", "Today's learning")}
      <div class="fp-duos">
        {box(lesson, "درس امروز", "Lesson of the day", "learn.html", "مسیر یادگیری", "The learning path")}
        {box(book, "کتاب امروز", "Book of the day", "books.html", "همه‌ی کتاب‌ها", "The whole library")}
      </div>
      {recent_books(book["u"] if book else None)}
    </section>"""


def recent_books(featured):
    """Keep the original links available, but show only three non-duplicated covers at first."""
    sys.path.insert(0, str(ROOT / "scripts" / "books"))
    import common as books_common
    shelf, more = [], []
    for book in books_common.recent(12):
        slug = book["slug"]
        if slug + ".html" == featured:
            continue
        name = t(esc(book["fa"]), esc(book["en"]))
        image = f"assets/books/web/{slug}.webp"
        if len(shelf) < 3 and (ROOT / image).is_file():
            shelf.append(f'<a href="{slug}.html"><img loading="lazy" decoding="async" src="{image}" '
                         f'width="120" height="184" alt=""><b>{name}</b></a>')
        else:
            more.append(f'<li><a href="{slug}.html">{name}</a></li>')
    if not shelf and not more:
        return ""
    covers = f'<div class="home-shelf">{"".join(shelf)}</div>' if shelf else ""
    other = (f'<details><summary>{t("خلاصه‌های بیشتر", "More summaries")}</summary>'
             f'<ul>{"".join(more)}</ul></details>') if more else ""
    return (f'<nav class="home-books" aria-labelledby="book-summaries"><h3 id="book-summaries">'
            f'{t("خلاصه کتاب‌های تازه", "New book summaries")}</h3>{covers}{other}</nav>')



ICONS = {
    "markets": "M4 19h16M7 16v-5M12 16V7M17 16v-8",
    "technology": "M9 3v3M15 3v3M9 18v3M15 18v3M3 9h3M3 15h3M18 9h3M18 15h3M7 7h10v10H7z",
    "lights": "M9 18h6M10 21h4M12 3a6 6 0 0 0-3.5 10.9V16h7v-2.1A6 6 0 0 0 12 3z",
}


def icon_css():
    out = []
    for k, d in ICONS.items():
        svg = (f"%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23000' stroke-width='1.9' "
               f"stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='{d}'/%3E%3C/svg%3E")
        href = {"markets": "markets", "technology": "technology", "lights": "lights-on"}[k]
        out.append(f'.nav-links a[href^="{href}"]::before {{ -webkit-mask-image: url("data:image/svg+xml,{svg}"); mask-image: url("data:image/svg+xml,{svg}"); }}')
    return "\n".join(out)


# ---------- one menu for the whole site (header links, full-screen menu, footer) ----------
# build_chrome.py writes these into every other page; build_articles.py uses them for the rebuilt reports.
TOOLS = [("companies.html", "بانک شرکت‌ها", "Company bank", "companies"), ("prices.html", "قیمت‌ها", "Prices", "prices"),
         ("calendar.html", "تقویم بازار", "Market calendar", "calendar"), ("press.html", "مرور مطبوعات", "Press review", "press"),
         ("tmn.html", "توکن TMN", "TMN token", "tmn"), ("whitepaper", "وایت‌پیپر", "Whitepaper", "whitepaper")]
PANEL_ICONS = {
    "posts": "M5 4h14v16H5z M8 8h8M8 12h8M8 16h5", "markets": ICONS["markets"], "technology": ICONS["technology"],
    "iran": "M12 21s-6.5-5.7-6.5-11a6.5 6.5 0 0 1 13 0c0 5.3-6.5 11-6.5 11z M12 7.6a2.4 2.4 0 1 0 0 4.8a2.4 2.4 0 1 0 0-4.8",
    "lights": ICONS["lights"], "learn": "M3 6.5 12 3l9 3.5-9 3.5-9-3.5z M6 9v5c0 1.7 2.7 3 6 3s6-1.3 6-3V9",
    "books": "M5 4h11a3 3 0 0 1 3 3v13H8a3 3 0 0 1-3-3z M5 17a3 3 0 0 1 3-3h11 M9 8h6",
    "companies": "M4 20V6l8-3v17M12 9l8 3v8M3 20h18M7 9h2M7 13h2M15 15h2", "prices": "M4 17l5-5 4 4 7-8M15 8h5v5",
    "calendar": "M4 6h16v14H4z M4 10h16M8 3v5M16 3v5", "press": "M4 5h13v14H6a2 2 0 0 1-2-2z M17 9h3v8a2 2 0 0 1-2 2 M7 9h7M7 13h7",
    "tmn": "M12 3a9 9 0 1 0 0 18a9 9 0 1 0 0-18 M8 9h8M12 9v7", "whitepaper": "M7 3h7l4 4v14H7z M14 3v4h4 M10 12h5M10 16h5",
    "housing": "M3 11l9-7 9 7M5 10v10h14V10M10 20v-6h4v6",
    "auto": "M5 16h14M6.5 16l1.4-4.6A2 2 0 0 1 9.8 10h4.4a2 2 0 0 1 1.9 1.4L17.5 16 M5 16v2.5M19 16v2.5 M8 13.5h.01M16 13.5h.01",
    "guides": "M4 5h6a2 2 0 0 1 2 2v12a2 2 0 0 0-2-2H4z M20 5h-6a2 2 0 0 0-2 2v12a2 2 0 0 1 2-2h6z",
    "arts": "M12 3a9 9 0 1 0 0 18c1.1 0 1.5-.9 1.2-1.7-.4-1 .3-2.3 1.5-2.3H17a4 4 0 0 0 4-4c0-5-4-10-9-10z M7.5 11.5h.01M10 7.5h.01M15 7.5h.01",
    "health": "M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z M7 12h3l1.5-2.5 2 4 1.5-1.5H17",
}


def nav_links(active=None, pad="        "):
    return "\n".join(f'{pad}<a href="{h}"{" class=\"active\"" if k == active else ""}>{t(fa, en)}</a>' for h, fa, en, k in MENU)


def _svg(k):
    return f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="{PANEL_ICONS[k]}" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def _tile(h, fa, en, k):
    if h == "whitepaper":   # one PDF per language
        return (f'<span class="mp-wp"><a class="menu-tile i-fa" lang="fa" href="whitepaper-v5-fa.pdf" target="_blank" rel="noopener noreferrer"><span class="mt-icon">{_svg(k)}</span><span class="mt-l">{fa}</span></a>'
                f'<a class="menu-tile i-en" lang="en" href="whitepaper-v5.pdf" target="_blank" rel="noopener noreferrer"><span class="mt-icon">{_svg(k)}</span><span class="mt-l">{en}</span></a></span>')
    return f'<a class="menu-tile" href="{h}"><span class="mt-icon">{_svg(k)}</span><span class="mt-l">{t(fa, en)}</span></a>'


def menu_panel():
    """The "all sections" menu: a full-screen list on phones and tablets, a dropdown of columns on wider screens."""
    ch = [("https://t.me/Ditoman_tm", "تلگرام", "Telegram"), ("https://ble.ir/Ditoman", "بله", "Bale"),
          ("https://eitaa.com/DiToman", "ایتا", "Eitaa"), ("https://rubika.ir/DiToman", "روبیکا", "Rubika"),
          ("https://www.instagram.com/ditoman.media/", "اینستاگرام", "Instagram")]

    def tile(h, fa, en, k):
        if h is None:   # planned section (arts and culture, sports and health...): kept in MORE, not shown until it has pages
            return ""
        return _tile(h, fa, en, k)
    cols = [(("بخش‌ها", "Sections"), list(MENU))] + MORE
    html_cols = "".join(f'<section class="mp-col"><p class="mp-h">{t(*h)}</p><div class="menu-grid">{"".join(tile(*m) for m in items)}</div></section>'
                        for h, items in cols if any(m[0] for m in items))
    chans = "".join(f'<a href="{h}" target="_blank" rel="noopener noreferrer">{t(fa, en)}</a>' for h, fa, en in ch)
    return (f'<div class="menu-panel mp" id="menuPanel" hidden>\n      <div class="wrap">\n'
            f'        <div class="mp-cols">{html_cols}</div>\n'
            f'        <p class="mp-h">{t("کانال‌ها", "Channels")}</p>\n        <div class="mp-ch">{chans}</div>\n'
            f'      </div>\n    </div>')


MENU_BTN = ('<button class="menu-btn" id="menuBtn" type="button" aria-expanded="false" aria-controls="menuPanel" aria-label="Open menu">'
            '<span class="menu-bars" aria-hidden="true"><i></i><i></i></span>'
            '<span class="menu-word"><span class="i-fa" lang="fa">همه‌ی بخش‌ها</span><span class="i-en" lang="en">All sections</span></span></button>')


BRAND_SIZES = json.loads((ROOT / "brand" / "web" / "sizes.json").read_text(encoding="utf-8")) if (ROOT / "brand" / "web" / "sizes.json").exists() else {}


GEOMETRY = json.loads((ROOT / "brand" / "web" / "geometry.json").read_text(encoding="utf-8")) if (ROOT / "brand" / "web" / "geometry.json").exists() else {}


def logo_img(lang, cls="brand-wm", live=False):
    """One logo picture from the brand bank (Final Master Instruction V4.0, 4 Dec 2026): white letters, ring and lines, with a
    transparent disc. lang is "fa" (Persian V2) or "en" (every other language shows the Latin logo).
    live=True wraps it with the sky that shows through the disc (the header only; menu.js sets html[data-sky]); the footer,
    sharing pictures, the favicon and the profiles stay static."""
    prefix = "ditoman-fa-v2" if lang == "fa" else "ditoman-en"
    name = f"{prefix}-live"
    if name not in BRAND_SIZES:
        return ""
    sizes = BRAND_SIZES[name]
    hs = sorted(int(h) for h in sizes)
    base = hs[0]
    srcset = ", ".join(f"brand/web/{name}-h{h}.webp {i + 1}x" for i, h in enumerate(hs))
    alt = "دیتومان" if lang == "fa" else "Ditoman"
    img = (f'<img class="{cls} {cls}-{lang}" src="brand/web/{name}-h{hs[1] if len(hs) > 1 else base}.webp" srcset="{srcset}" '
           f'width="{sizes[str(base)][0]}" height="{base}" alt="{alt}" />')
    if not live:
        return img
    return f'<span class="lg lg-{lang}"><span class="lg-sky" aria-hidden="true"></span>{img}</span>'


# The living sky behind the disc: where the disc sits in each logo (percent of the logo, from brand/web/geometry.json), and the
# six states of the day. Colours are custom properties so a change between states fades (registered with @property).
SKY = {   # state: (top, middle, bottom, glow, glow x, glow y). The lightest stop and the glow centre keep 3:1 against the white lines.
    "night":   ("#0e2257", "#0a1a48", "#060f2c", "rgba(214,226,255,.42)", "72%", "27%"),
    "dawn":    ("#3b3a99", "#c04a86", "#b87a22", "rgba(255,214,150,.13)", "50%", "86%"),
    "morning": ("#1a7fa8", "#2693b8", "#2b94b8", "rgba(255,244,210,.08)", "28%", "30%"),
    "noon":    ("#0a3fb0", "#1a5fe0", "#0b4aa8", "rgba(255,238,180,.30)", "68%", "30%"),
    "sunset":  ("#4a2a80", "#d23c3c", "#d0651a", "rgba(255,200,120,.20)", "30%", "82%"),
    "dusk":    ("#2a2a78", "#5a3a98", "#1c1a58", "rgba(180,160,255,.30)", "74%", "24%"),
}


def live_css():
    out = ["/* living sky (Master V4.0 section 3; written by scripts/build_front.live_css) */"]
    for n in ("sk1", "sk2", "sk3"):
        out.append(f'@property --{n} {{ syntax: "<color>"; inherits: false; initial-value: #000; }}')
    out.append('@property --glow { syntax: "<color>"; inherits: false; initial-value: rgba(0,0,0,0); }')
    out.append(".lg { position: relative; display: none; line-height: 0; }")
    out.append(".lg > img { position: relative; z-index: 1; }")
    out.append(".lg-sky { position: absolute; display: block; aspect-ratio: 1; border-radius: 50%; pointer-events: none; "
               "z-index: 0; --sk1: #000; --sk2: #000; --sk3: #000; --glow: rgba(0,0,0,0); --gx: 70%; --gy: 30%; "
               "background: radial-gradient(circle at var(--gx) var(--gy), var(--glow) 0, rgba(0,0,0,0) 46%), "
               "linear-gradient(165deg, var(--sk1), var(--sk2) 52%, var(--sk3)); "
               "transition: --sk1 3s ease, --sk2 3s ease, --sk3 3s ease, --glow 3s ease; }")
    for lang, key in (("fa", "ditoman-fa-v2"), ("en", "ditoman-en")):
        g = GEOMETRY.get(key)
        if g:
            out.append(f".lg-{lang} .lg-sky {{ left: {g['left']}%; top: {g['top']}%; width: {g['width']}%; }}")
    for st, (a, b, c, glow, gx, gy) in SKY.items():
        out.append(f'html[data-sky="{st}"] .lg-sky {{ --sk1: {a}; --sk2: {b}; --sk3: {c}; --glow: {glow}; --gx: {gx}; --gy: {gy}; }}')
    out.append("@media (prefers-reduced-motion: reduce) { .lg-sky { transition: none; } }")
    return "\n".join(out)


def brand_link(href="index.html"):
    return (f'<a class="brand" href="{href}" aria-label="Ditoman | دیتومان">{logo_img("fa", live=True)}{logo_img("en", live=True)}</a>')


# tab icon, home-screen icon and manifest: the D mark (V4.0: static, the same D everywhere)
ICON_LINKS = ('<link rel="icon" href="favicon.ico" sizes="48x48" />\n<link rel="icon" type="image/png" sizes="32x32" href="favicon-32.png" />\n'
              '<link rel="icon" type="image/png" sizes="16x16" href="favicon-16.png" />\n<link rel="icon" type="image/png" sizes="192x192" href="icon-192.png" />\n<link rel="apple-touch-icon" href="apple-touch-icon.png" />\n'
              '<link rel="manifest" href="site.webmanifest" />')
BRAND_RE = re.compile(r'<a\b[^>]*\bclass="brand"[^>]*>.*?</a>', re.S)


def header_fix(header, active=None):
    """Any page header -> the one site menu, full-screen menu and menu button."""
    def brand(m):
        href = re.search(r'href="([^"]*)"', m.group(0))
        return brand_link(href.group(1) if href else "index.html")
    header = BRAND_RE.sub(brand, header, count=1)
    header = re.sub(r'<div class="nav-links">(.*?)</div>', r'<nav class="nav-links">\1</nav>', header, count=1, flags=re.S)
    header = re.sub(r'(<nav class="nav-links"[^>]*>).*?(\s*</nav>)', lambda m: m.group(1) + "\n" + nav_links(active) + m.group(2), header, count=1, flags=re.S)
    header = re.sub(r'<a class="nav-cta"[^>]*>.*?</a>\s*', "", header, flags=re.S)
    header = re.sub(r'<button class="menu-btn" id="menuBtn".*?</button>', lambda m: MENU_BTN, header, count=1, flags=re.S)
    if 'id="menuBtn"' not in header:   # older report, lesson and book pages had no menu button
        header = re.sub(r'(</nav>)(\s*</div>)', lambda m: m.group(1) + f'\n      <div class="nav-right">{MENU_BTN}</div>' + m.group(2), header, count=1)
    if 'id="menuPanel"' in header:
        header = re.sub(r'<div class="menu-panel[^"]*" id="menuPanel".*?(?=</header>)', lambda m: menu_panel() + "\n  ", header, count=1, flags=re.S)
    else:
        header = header.replace("</header>", "  " + menu_panel() + "\n  </header>", 1)
    return header


CSS = """
.fp { max-width: 1180px; margin: 0 auto; padding: 22px 20px 60px; }
.fp a { color: inherit; text-decoration: none; }
.fp img { display: block; width: 100%; height: auto; }
.fp-pill { display: inline-block; align-self: flex-start; padding: 3px 10px; border-radius: 999px; background: var(--dk); color: #fff; font-size: 0.74rem; font-weight: 700; line-height: 1.6; }
.fp-kicker { display: block; color: #57D9C7; font-size: 0.8rem; font-weight: 800; letter-spacing: 0.04em; }
.fp-meta { color: #8fa3a3; font-size: 0.78rem; }
.fp-t { font-weight: 800; line-height: 1.55; overflow-wrap: anywhere; }
html[data-lang="en"] .fp-t { line-height: 1.3; }

/* lead */
.fp-lead { display: grid; grid-template-columns: minmax(0, 1.75fr) minmax(0, 1fr); gap: 22px; align-items: stretch; }
.fp-hero { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1.05fr); background: #F2F0E9; color: #101F22 !important; border-radius: 22px; overflow: hidden; box-shadow: 0 18px 50px rgba(0,0,0,0.35); transition: transform 0.25s ease, box-shadow 0.25s ease; }
.fp-hero:hover { transform: translateY(-3px); box-shadow: 0 24px 60px rgba(0,0,0,0.45); }
.fp-hero-img { order: 2; background: #e6e2d6; }
.fp-hero-img img { height: 100%; object-fit: contain; }
.fp-hero-body { display: flex; flex-direction: column; gap: 12px; padding: 30px 28px; justify-content: center; }
.fp-hero .fp-kicker { color: #0B8F88; }
.fp-hero-t { font-size: clamp(1.5rem, 2.5vw, 2.15rem); font-weight: 900; line-height: 1.5; letter-spacing: -0.01em; }
html[data-lang="en"] .fp-hero-t { line-height: 1.18; }
.fp-dek { color: #3d4d4f; font-size: 0.98rem; line-height: 1.9; }
html[data-lang="en"] .fp-dek { line-height: 1.6; }
.fp-cta { align-self: flex-start; display: inline-flex; align-items: center; gap: 8px; margin-top: 4px; padding: 9px 18px; border-radius: 999px; background: #101F22; color: #F2F0E9; font-weight: 800; font-size: 0.9rem; }
.fp-cta i, .fp-more i { width: 7px; height: 7px; border-top: 2px solid currentColor; border-left: 2px solid currentColor; transform: rotate(-45deg); }
html[data-lang="en"] .fp-cta i, html[data-lang="en"] .fp-more i { transform: rotate(135deg); }
.fp-picks { display: flex; flex-direction: column; gap: 10px; background: linear-gradient(160deg, #1d3236, #14262a); border: 1px solid rgba(87,217,199,0.16); border-radius: 22px; padding: 18px; }
.fp-picks-h { color: #FFAD00; font-weight: 800; font-size: 0.86rem; }
.fp-row { display: grid; grid-template-columns: 92px minmax(0, 1fr); gap: 12px; align-items: center; padding: 8px; border-radius: 14px; transition: background 0.2s ease; }
.fp-row:hover { background: rgba(87,217,199,0.08); }
.fp-thumb img { border-radius: 10px; aspect-ratio: 1; object-fit: cover; }
.fp-row .fp-body { display: flex; flex-direction: column; gap: 5px; min-width: 0; }
.fp-row .fp-t { font-size: 0.95rem; display: -webkit-box; -webkit-line-clamp: 3; -webkit-box-orient: vertical; overflow: hidden; }

/* tools */
.fp-tools { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 12px; margin-top: 18px; }
.fp-tool { display: flex; align-items: center; gap: 12px; padding: 13px 16px; border-radius: 16px; background: #192B2E; border: 1px solid rgba(87,217,199,0.2); transition: border-color 0.2s ease, transform 0.2s ease; }
.fp-tool:hover { border-color: #57D9C7; transform: translateY(-2px); }
.fp-tool svg { flex: none; width: 26px; height: 26px; color: #57D9C7; }
.fp-tool b { display: block; font-size: 0.95rem; }
.fp-tool small { display: block; color: #8fa3a3; font-size: 0.76rem; margin-top: 2px; }

/* sections */
.fp-sec { margin-top: 46px; }
.fp-head { display: flex; align-items: center; justify-content: space-between; gap: 14px; margin-bottom: 16px; }
.fp-head h2 { font-size: 1.45rem; font-weight: 900; display: flex; align-items: center; gap: 10px; }
.fp-head h2::before { content: ""; width: 26px; height: 5px; border-radius: 3px; background: var(--dk, #57D9C7); }
.fp-more { display: inline-flex; align-items: center; gap: 8px; color: #57D9C7 !important; font-weight: 700; font-size: 0.9rem; white-space: nowrap; }
.fp-more:hover { color: #fff !important; }

/* cards */
.fp-card { display: flex; flex-direction: column; background: #192B2E; border: 1px solid rgba(242,240,233,0.08); border-radius: 18px; overflow: hidden; transition: transform 0.22s ease, border-color 0.22s ease; }
.fp-card:hover { transform: translateY(-3px); border-color: rgba(87,217,199,0.5); }
.fp-card .fp-body { display: flex; flex-direction: column; gap: 7px; padding: 13px 15px 15px; }
.fp-card .fp-t { font-size: 0.98rem; display: -webkit-box; -webkit-line-clamp: 3; -webkit-box-orient: vertical; overflow: hidden; }
.fp-big .fp-t { font-size: 1.2rem; -webkit-line-clamp: 4; }

/* swipe row */
.fp-swipe { position: relative; }
.fp-track { display: flex; gap: 14px; overflow-x: auto; scroll-snap-type: x mandatory; scrollbar-width: none; padding-bottom: 4px; }
.fp-track::-webkit-scrollbar { display: none; }
.fp-slide { flex: 0 0 232px; scroll-snap-align: start; }
.fp-arrow { position: absolute; top: 38%; z-index: 2; width: 42px; height: 42px; border-radius: 50%; border: 1px solid rgba(87,217,199,0.5); background: rgba(16,31,34,0.92); color: #57D9C7; cursor: pointer; display: grid; place-items: center; }
.fp-arrow::before { content: ""; width: 9px; height: 9px; border-top: 2px solid currentColor; border-left: 2px solid currentColor; }
.fp-prev { inset-inline-start: -14px; } .fp-next { inset-inline-end: -14px; }
html[data-lang="fa"] .fp-prev::before, html[data-lang="en"] .fp-next::before { transform: rotate(135deg); margin-inline-start: -3px; }
html[data-lang="fa"] .fp-next::before, html[data-lang="en"] .fp-prev::before { transform: rotate(-45deg); margin-inline-start: 3px; }
.fp-arrow:hover { background: #57D9C7; color: #101F22; }

/* desk bands */
.fp-desk { padding: 24px; border-radius: 24px; background: linear-gradient(150deg, color-mix(in srgb, var(--dk) 16%, #14262a), #14262a 62%); border: 1px solid color-mix(in srgb, var(--dk) 34%, transparent); }
.fp-split { display: grid; grid-template-columns: minmax(0, 0.8fr) minmax(0, 1.2fr); gap: 20px; align-items: start; }
.fp-list { display: flex; flex-direction: column; gap: 6px; }
.fp-nums { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 10px; }
.fp-num { background: #F2F0E9; color: #101F22; border-radius: 14px; padding: 12px 14px; display: flex; flex-direction: column; gap: 2px; }
.fp-num-l { font-size: 0.8rem; color: #4a5a5c; font-weight: 700; }
.fp-num b { font-size: 1.35rem; font-weight: 900; font-variant-numeric: tabular-nums; }
.fp-num-u { font-size: 0.72rem; color: #6a7879; }
.fp-chg { font-size: 0.8rem; font-weight: 800; } .fp-chg.up { color: #12804b; } .fp-chg.dn { color: #c52b2e; }
.fp-stamp { color: #8fa3a3; font-size: 0.78rem; margin: 10px 2px 18px; display: flex; flex-wrap: wrap; gap: 4px 14px; }
.fp-stamp a { color: #57D9C7 !important; font-weight: 700; }

/* Iran Navigator band */
.fp-nav { background: #F2F0E9; color: #101F22; border-radius: 26px; padding: 28px; }
.fp-nav-top { display: grid; grid-template-columns: minmax(0, 1.3fr) minmax(0, 1fr); gap: 24px; align-items: center; }
.fp-nav .fp-kicker { color: #0B8F88; letter-spacing: 0.16em; }
.fp-nav h2 { font-size: clamp(1.5rem, 2.6vw, 2.1rem); font-weight: 900; margin: 6px 0 8px; }
.fp-nav p { color: #3d4d4f; line-height: 1.9; }
.fp-find { display: flex; gap: 8px; margin-top: 16px; background: #fff; border: 2px solid #101F22; border-radius: 999px; padding: 5px; }
.fp-find input { flex: 1; min-width: 0; border: 0; outline: 0; background: transparent; padding: 8px 14px; font: inherit; color: #101F22; }
.fp-find button { border: 0; border-radius: 999px; background: #101F22; color: #F2F0E9; font: inherit; font-weight: 800; padding: 8px 20px; cursor: pointer; }
.fp-comp { display: grid; grid-template-columns: 120px minmax(0, 1fr); gap: 14px; align-items: center; background: #101F22; color: #F2F0E9 !important; border-radius: 18px; padding: 12px; transition: transform 0.2s ease; }
.fp-comp:hover { transform: translateY(-3px); }
.fp-comp img { border-radius: 12px; aspect-ratio: 1; object-fit: contain; background: #F2F0E9; }
.fp-comp-b { display: flex; flex-direction: column; gap: 4px; min-width: 0; }
.fp-comp small { color: #FFAD00; font-weight: 800; } .fp-comp b { font-size: 1.15rem; } .fp-comp-b > span { color: #b9c6c4; font-size: 0.84rem; line-height: 1.7; }
.fp-pils { display: grid; grid-template-columns: repeat(6, minmax(0, 1fr)); gap: 10px; margin: 22px 0 18px; }
.fp-pil { position: relative; border-radius: 14px; overflow: hidden; background: #101F22; color: #fff !important; border-bottom: 4px solid var(--gc); transition: transform 0.2s ease; }
.fp-pil:hover { transform: translateY(-3px); }
.fp-pil img { aspect-ratio: 3 / 2; object-fit: cover; opacity: 0.9; }
.fp-pil b { display: block; padding: 8px 10px 10px; font-size: 0.82rem; line-height: 1.6; }
.fp-pil-n { position: absolute; top: 8px; inset-inline-start: 8px; background: var(--gc); color: #101F22; font-weight: 900; font-size: 0.72rem; border-radius: 999px; padding: 1px 8px; }
.fp-more-c { color: #0B6F6A !important; }
.fp-more-c:hover { color: #101F22 !important; }

/* learn and library */
.fp-duos { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 18px; }
.fp-duo { background: #192B2E; border: 1px solid rgba(87,217,199,0.18); border-radius: 20px; padding: 14px; display: flex; flex-direction: column; gap: 12px; }
.fp-duo-main { display: grid; grid-template-columns: 150px minmax(0, 1fr); gap: 16px; align-items: center; }
.fp-duo-main .fp-img img { border-radius: 12px; }
.fp-duo-main .fp-body { display: flex; flex-direction: column; gap: 8px; }
.fp-duo-main .fp-t { font-size: 1.1rem; }
.fp-duo .fp-more { align-self: flex-end; }

/* hub pages */
.hub-hero { border-radius: 24px; padding: 30px 28px; background: linear-gradient(140deg, color-mix(in srgb, var(--dk) 38%, #101F22), #14262a 70%); border: 1px solid color-mix(in srgb, var(--dk) 45%, transparent); }
.hub-hero h1 { font-size: clamp(1.9rem, 4vw, 2.8rem); font-weight: 900; }
.hub-hero p { color: #c9d4d2; margin-top: 8px; line-height: 1.9; }
.hub-grid { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 16px; margin-top: 24px; }

/* preview switch */
.fp-ab { display: flex; flex-wrap: wrap; align-items: center; gap: 8px 10px; margin-bottom: 16px; font-size: 0.82rem; color: #8fa3a3; }
.fp-ab a { padding: 5px 14px; border-radius: 999px; border: 1px solid rgba(87,217,199,0.4); color: #57D9C7 !important; font-weight: 700; }
.fp-ab a.on { background: #FFAD00; border-color: #FFAD00; color: #101F22 !important; }

/* ---------- Option B: light reading surface with dark modules ---------- */
body[data-fp="b"] { background: #F2F0E9 !important; color: #151819; }
body[data-fp="b"] header { background: #101F22 !important; }
body[data-fp="b"] footer { background: #101F22; color: #c9d4d2; }
body[data-fp="b"] .fp { color: #151819; }
body[data-fp="b"] .fp-ab { color: #5d6b6c; }
body[data-fp="b"] .fp-ab a { border-color: #101F22; color: #101F22 !important; }
body[data-fp="b"] .fp-kicker { color: #0B6F6A; }
body[data-fp="b"] .fp-meta { color: #6a7879; }
body[data-fp="b"] .fp-hero { background: #151819; color: #F2F0E9 !important; }
body[data-fp="b"] .fp-hero .fp-kicker { color: #57D9C7; }
body[data-fp="b"] .fp-hero-img { background: #0e1011; }
body[data-fp="b"] .fp-dek { color: #c4cccb; }
body[data-fp="b"] .fp-cta { background: #57D9C7; color: #101F22; }
body[data-fp="b"] .fp-picks { background: #fff; border-color: #dedacd; }
body[data-fp="b"] .fp-picks-h { color: #C44B27; }
body[data-fp="b"] .fp-row:hover { background: rgba(16,31,34,0.05); }
body[data-fp="b"] .fp-tool { background: #fff; border-color: #dedacd; }
body[data-fp="b"] .fp-tool:hover { border-color: #101F22; }
body[data-fp="b"] .fp-tool svg { color: #0B8F88; }
body[data-fp="b"] .fp-tool small { color: #6a7879; }
body[data-fp="b"] .fp-more { color: #0B6F6A !important; }
body[data-fp="b"] .fp-more:hover { color: #101F22 !important; }
body[data-fp="b"] .fp-card { background: #fff; border-color: #dedacd; }
body[data-fp="b"] .fp-card:hover { border-color: #101F22; }
body[data-fp="b"] .fp-arrow { background: #fff; border-color: #101F22; color: #101F22; }
body[data-fp="b"] .fp-arrow:hover { background: #101F22; color: #F2F0E9; }
body[data-fp="b"] .fp-desk { background: color-mix(in srgb, var(--dk) 7%, #fff); border-color: color-mix(in srgb, var(--dk) 30%, #fff); }
body[data-fp="b"] .fp-num { background: #101F22; color: #F2F0E9; }
body[data-fp="b"] .fp-num-l, body[data-fp="b"] .fp-num-u { color: #a9b8b6; }
body[data-fp="b"] .fp-chg.up { color: #4fd08a; } body[data-fp="b"] .fp-chg.dn { color: #ff7b7d; }
body[data-fp="b"] .fp-stamp { color: #6a7879; }
body[data-fp="b"] .fp-stamp a { color: #0B6F6A !important; }
body[data-fp="b"] .fp-nav { background: #fff; border: 1px solid #dedacd; border-top: 6px solid #263B91; }
body[data-fp="b"] .fp-nav .fp-kicker, body[data-fp="b"] .fp-nav h2 { color: #263B91; }
body[data-fp="b"] .fp-find { border-color: #263B91; }
body[data-fp="b"] .fp-find button, body[data-fp="b"] .fp-comp { background: #263B91; }
body[data-fp="b"] .fp-comp small { color: #FFD27A; }
body[data-fp="b"] .fp-more-c { color: #263B91 !important; }
body[data-fp="b"] .fp-duo { background: #fff; border-color: #dedacd; }

@media (max-width: 960px) {
  .fp { padding: 16px 16px 50px; }
  .fp-lead { grid-template-columns: minmax(0, 1fr); }
  .fp-hero { grid-template-columns: minmax(0, 1fr); }
  .fp-hero-img { order: 0; }
  .fp-hero-body { padding: 20px 18px 22px; }
  .fp-tools { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .fp-split, .fp-nav-top, .fp-duos { grid-template-columns: minmax(0, 1fr); }
  .fp-find input { width: 0; }
  .fp-find button { padding: 8px 14px; }
  .fp-nums { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .fp-pils { grid-template-columns: repeat(3, minmax(0, 1fr)); }
  .fp-desk, .fp-nav { padding: 18px 16px; border-radius: 20px; }
  .fp-arrow { display: none; }
  .fp-slide { flex-basis: 70vw; max-width: 260px; }
  .hub-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 12px; }
  .fp-duo-main { grid-template-columns: 110px minmax(0, 1fr); }
  .fp-list .fp-row:nth-child(n+4) { display: none; }
}
@media (max-width: 420px) { .fp-nav { padding: 16px 12px; } .fp-pil b { font-size: 0.76rem; padding: 6px 7px 8px; overflow-wrap: anywhere; } .fp-num b { font-size: 1.15rem; } .fp-tool small { display: none; } .fp-tool { padding: 11px 12px; } .fp-comp { grid-template-columns: 92px minmax(0, 1fr); } }
"""

JS = """
<script>
(function () {
  document.querySelectorAll("[data-swipe]").forEach(function (box) {
    var track = box.querySelector(".fp-track");
    function go(dir) {
      var rtl = getComputedStyle(track).direction === "rtl";
      track.scrollBy({ left: (rtl ? -1 : 1) * dir * track.clientWidth * 0.8, behavior: "smooth" });
    }
    box.querySelector(".fp-prev").addEventListener("click", function () { go(-1); });
    box.querySelector(".fp-next").addEventListener("click", function () { go(1); });
  });
  var i = document.querySelector(".fp-find input");
  if (i) {
    var set = function () { i.placeholder = i.getAttribute((document.documentElement.getAttribute("data-lang") || document.body.getAttribute("data-lang")) === "en" ? "data-en" : "data-fa"); };
    set(); new MutationObserver(set).observe(document.documentElement, { attributes: true, attributeFilter: ["data-lang"] });
  }
})();
</script>"""


def ab_strip():
    """Preview only: jump between the two visual options (same content)."""
    a, b = ("front.html", "front-b.html")
    cur = THEME
    return (f'<div class="fp-ab" translate="no"><span>{t("پیش‌نمایش: دو گزینه با محتوای یکسان", "Preview: two options, same content")}</span>'
            f'<a href="{a}"{" class=\"on\"" if cur == "a" else ""}>{t("گزینه‌ی الف · تیره", "Option A · dark")}</a>'
            f'<a href="{b}"{" class=\"on\"" if cur == "b" else ""}>{t("گزینه‌ی ب · روشن", "Option B · light")}</a></div>')



def video_band(items):
    """Preview only: where video would sit. No video exists yet, so the tiles are marked as a proposed placement."""
    picks = [x for x in items if x["k"] == "story"][4:7]
    tiles = "".join(
        f'<a class="fv-tile" href="{esc(x["u"])}"><span class="fv-img">{cover(x)}<i class="fv-play" aria-hidden="true"></i></span>'
        f'<b class="fp-t">{t(esc(x["f"]), esc(x["t"]))}</b></a>' for x in picks)
    return f"""
    <section class="fp-sec fv" id="video">
      <div class="fv-head"><h2>{t("ویدئو", "Video")}</h2>
      <span class="fv-tag">{t("پیشنهادی · در حال توسعه", "Proposed · in development")}</span></div>
      <p class="fv-note">{t("این بخش جایگاه ویدئوهای دیتومان را نشان می‌دهد. هنوز ویدئویی منتشر نشده و کاشی‌های زیر به گزارش مکتوب می‌روند.", "This band shows where Ditoman video would sit. No video has been published yet; the tiles below open the written reports.")}</p>
      <div class="fv-grid">{tiles}</div>
    </section>"""


def tmn_band():
    """A separate community section. Reward terms and the timeline live on their source pages."""
    return f"""
    <section class="fp-sec home-tmn" id="tmn" aria-labelledby="tmn-title">
      <img src="img/home/tmn.webp" width="82" height="82" loading="lazy" alt="">
      <h2 id="tmn-title">{t("توکن دیتومان", "Ditoman token")} <bdi>TMN</bdi></h2>
      <p>{t("با داستان توکن دیتومان و نقش آن در طرح پاداش آموزش آشنا شوید.", "Explore the history of the Ditoman token and its role in learning rewards.")}</p>
      <div class="home-tmn-links">
        <a href="tmn.html">{t("داستان و مشخصات توکن", "Token history and details")}</a>
        <a href="learn-earn.html">{t("طرح پاداش آموزش", "Learning rewards")}</a>
        <a class="i-fa" lang="fa" href="whitepaper-v5-fa.pdf">وایت‌پیپر</a><a class="i-en" lang="en" href="whitepaper-v5.pdf">Whitepaper</a>
      </div>
      <small>{t("توکن دیتومان از تحریریه مستقل است. این معرفی توصیه به خرید نیست.", "TMN is separate from editorial coverage. This is not a recommendation to buy.")}</small>
    </section>"""



def edition_links():
    """Link the supplementary homepages in the document even before the language switch loads."""
    labels = {"ar": "العربية", "zh": "中文", "tr": "Türkçe", "ru": "Русский",
              "pt": "Português", "es": "Español", "fr": "Français", "de": "Deutsch"}
    links = [f'<a href="index.{lang}.html" hreflang="{lang}" lang="{lang}">{label}</a>'
             for lang, label in labels.items() if (ROOT / f"index.{lang}.html").is_file()]
    if not links:
        return ""
    return (f'<details class="fo-editions"><summary>{t("نسخه‌های دیگر دیتومان", "Other Ditoman editions")}</summary>'
            + ' · '.join(links) + '</details>')


def footer_o(show_editions=False):
    """Six-column footer of section 35. Only pages that exist are linked; pages still waiting are marked."""
    soon = lambda fa, en: f'<span class="fo-soon">{t(fa, en)}<em>{t("به‌زودی", "soon")}</em></span>'
    link = lambda h, fa, en: f'<a href="{h}">{t(fa, en)}</a>'
    ext = lambda h, fa, en: f'<a href="{h}" target="_blank" rel="noopener noreferrer">{t(fa, en)}</a>'
    cols = [
        (("رسانه", "Media"), [link("posts.html", "تازه‌ها", "Latest"), link("markets.html", "اقتصاد و بازار", "Economy & Markets"),
                              link("automotive.html", "خودرو", "Cars"), link("housing.html", "معماری، ساختمان و مسکن", "Architecture, building & housing"),
                              link("technology.html", "علم و فناوری", "Science & Technology"), link("lights-on.html", "چراغ روشن", "Lights On"),
                              link("culture.html", "هنر و فرهنگ", "Arts & culture"), link("health.html", "سلامت و پزشکی", "Health & medicine")]),
        (("دانش", "Knowledge"), [link("learn.html", "آموزش", "Learn")] + ([link("guides.html", "راهنماها", "Guides")] if GUIDES_PUBLIC else []) + [link("books.html", "کتابخانه", "Library"),
                                link("iran.html", "ایران نویگیتر", "Iran Navigator"), link("prices.html", "قیمت‌ها", "Prices"),
                                link("calendar.html", "تقویم بازار", "Market calendar")]),
        (("کسب‌وکار", "Business"), [link("companies.html", "بانک شرکت‌ها", "Company bank"), link("navigator.html", "راهنمای مجوزها", "Licence guide")]),
        (("مشارکت", "Participation"), [link("tmn.html", "توکن TMN", "TMN token"),
                                      '<span class="fo-wp"><a href="whitepaper-v5-fa.pdf" class="i-fa" lang="fa">وایت‌پیپر</a><a href="whitepaper-v5.pdf" class="i-en" lang="en">Whitepaper</a></span>']),
        (("اعتماد", "Trust"), [link("photo-credits.html", "منابع تصاویر", "Photo credits"),
                               link("about.html", "درباره‌ی دیتومان", "About Ditoman"), link("editorial.html", "خط‌مشی تحریریه", "Editorial policy"), link("contact.html", "تماس", "Contact")]),
        (("کانال‌ها", "Channels"), [ext("https://t.me/Ditoman_tm", "تلگرام", "Telegram"), ext("https://ble.ir/Ditoman", "بله", "Bale"),
                                   ext("https://eitaa.com/DiToman", "ایتا", "Eitaa"), ext("https://rubika.ir/DiToman", "روبیکا", "Rubika"),
                                   ext("https://www.instagram.com/ditoman.media/", "اینستاگرام", "Instagram")]),
    ]
    html_cols = "".join(f'<div class="fo-col"><h3>{t(*h)}</h3>{"".join(items)}</div>' for h, items in cols)
    return f"""<footer class="fo">
    <div class="fo-in">
      <div class="fo-top"><a class="fo-logo" href="index.html" aria-label="Ditoman | دیتومان">{logo_img("fa", cls="fo-wm")}{logo_img("en", cls="fo-wm")}</a>
      <span class="fo-tag" translate="no"><!--i18n:keep-->Learn · Connect · Evolve<!--/i18n:keep--></span></div>
      <div class="fo-cols">{html_cols}</div>
      <div class="fo-base">{edition_links() if show_editions else ""}<span translate="no"><!--i18n:keep-->Ditoman · Est. 2022<!--/i18n:keep--></span></div>
    </div>
  </footer>"""


OBS = """
@font-face { font-family: "Marcellus"; font-weight: 400; font-display: swap; src: url("fonts/marcellus/Marcellus-Regular.woff") format("woff"); }
@font-face { font-family: "Poppins"; font-weight: 400; font-display: swap; src: url("fonts/poppins/Poppins-Regular.woff") format("woff"); }
@font-face { font-family: "Poppins"; font-weight: 500; font-display: swap; src: url("fonts/poppins/Poppins-Medium.woff") format("woff"); }
@font-face { font-family: "Poppins"; font-weight: 600; font-display: swap; src: url("fonts/poppins/Poppins-SemiBold.woff") format("woff"); }
@font-face { font-family: "Poppins"; font-weight: 700 900; font-display: swap; src: url("fonts/poppins/Poppins-Bold.woff") format("woff"); }

/* ---------- Persian Obsidian ---------- */
body[data-fp="o"] {
  --ob: #090909; --paper: #F5EBE1; --line: #e2d5c5; --ink2: #5c5248; --saf: #FFD000; --grn: #239F40; --red: #C8102E;
  --tq: #57D9C7; --lap: #192B78; --cop: #C44B27;
  --en: "Poppins", "IRANYekanX Fa", -apple-system, "Segoe UI", Roboto, system-ui, sans-serif;
  background: var(--paper) !important; color: var(--ob);
}
/* header: black, flat menu, thin saffron line */
body[data-fp="o"][data-fp][data-fp][data-fp] header { background: var(--ob) !important; border-bottom: 2px solid var(--saf) !important; -webkit-backdrop-filter: none !important; backdrop-filter: none !important; }
body[data-fp="o"][data-fp][data-fp][data-fp] header::before { display: none !important; }
body[data-fp="o"][data-fp][data-fp][data-fp] header .brand .brand-en { font-family: "Marcellus", Georgia, serif !important; font-weight: 400 !important; font-size: 1.8rem; letter-spacing: 0.24em; color: #fff !important; }
body[data-fp="o"][data-fp][data-fp][data-fp] header .brand .brand-fa { color: #fff !important; font-weight: 800; font-size: 1.5rem; }
body[data-fp="o"][data-fp][data-fp][data-fp] header .brand img { width: 48px !important; height: 48px !important; }
body[data-fp="o"][data-fp][data-fp][data-fp] header .nav .brand { height: 78px; gap: 14px; }
body[data-fp="o"][data-fp][data-fp][data-fp] header .nav-links { border-top: 1px solid rgba(255,255,255,0.14) !important; gap: clamp(16px, 2.6vw, 36px) !important; height: 46px !important; }
body[data-fp="o"][data-fp][data-fp][data-fp] header .nav-links a { background: none !important; border: 0 !important; border-radius: 0 !important; padding: 0 !important; height: 46px !important; display: inline-flex !important; align-items: center;
  color: #f1ece6 !important; -webkit-text-fill-color: currentColor !important; font-weight: 600 !important; font-size: 0.94rem !important; box-shadow: none !important; }
body[data-fp="o"][data-fp][data-fp][data-fp] header .nav-links a::before, body[data-fp="o"][data-fp][data-fp][data-fp] header .nav-links a::after { display: none !important; content: none !important; }
body[data-fp="o"][data-fp][data-fp][data-fp] header .nav-links a:hover { color: var(--saf) !important; }
body[data-fp="o"][data-fp][data-fp][data-fp] header .nav-links a.active { color: var(--saf) !important; box-shadow: inset 0 -3px 0 var(--saf) !important; }
body[data-fp="o"][data-fp][data-fp][data-fp] header .search-btn, body[data-fp="o"][data-fp][data-fp][data-fp] header .lang-btn, body[data-fp="o"][data-fp][data-fp][data-fp] header .menu-btn { background: transparent !important; border-color: rgba(255,255,255,0.4) !important; color: #fff !important; }
body[data-fp="o"][data-fp][data-fp][data-fp] header .search-btn:hover, body[data-fp="o"][data-fp][data-fp][data-fp] header .lang-btn:hover { border-color: var(--saf) !important; color: var(--saf) !important; }
body[data-fp="o"][data-fp][data-fp][data-fp] header .menu-bars i { background: #fff !important; }
/* market strip: white, growth and fall keep their own colours */
body[data-fp="o"] .tk { background: #fff; border-bottom: 1px solid var(--line); color: var(--ob); }
body[data-fp="o"] .tk::before { background: linear-gradient(to right, #fff, rgba(255,255,255,0)); }
body[data-fp="o"] .tk::after { background: linear-gradient(to left, #fff, rgba(255,255,255,0)); }
body[data-fp="o"] .tk-item { color: var(--ob) !important; }
body[data-fp="o"] .tk-item:hover { background: var(--paper); }
body[data-fp="o"] .tk-item .tk-l, body[data-fp="o"] .tk-item small { color: var(--ink2); }
body[data-fp="o"] .tk-item i.up { color: #0f7a3d; } body[data-fp="o"] .tk-item i.dn { color: var(--red); }
body[data-fp="o"] .tk-head { color: var(--ob) !important; } body[data-fp="o"] .tk-all { color: var(--lap) !important; }
/* page */
body[data-fp="o"] .fp { color: var(--ob); padding-top: 28px; }
body[data-fp="o"] .fp-meta { color: var(--ink2); }
body[data-fp="o"] .fp-pill { border-radius: 2px; font-size: 0.72rem; padding: 2px 9px; }
/* one label style for every desk, plain text (17 Dec 2026); see desk-labels in theme.css */
body[data-fp="o"] .fp-pill { background: none; color: #5C5248; border: 0; border-radius: 0; padding: 0; font-size: 0.84rem; font-weight: 600; }
body[data-fp="o"] .fp-kicker { display: inline-block; align-self: flex-start; background: var(--saf); color: var(--ob); padding: 3px 12px; font-weight: 800; font-size: 0.8rem; letter-spacing: 0; }
/* lead */
body[data-fp="o"] .fp-lead { gap: 34px; grid-template-columns: minmax(0, 2fr) minmax(0, 1fr); }
body[data-fp="o"] .fp-hero { background: #fff; color: var(--ob) !important; border: 1px solid var(--line); border-radius: 4px; box-shadow: none; grid-template-columns: minmax(0, 1.05fr) minmax(0, 1fr); }
body[data-fp="o"] .fp-hero:hover { transform: none; box-shadow: none; border-color: var(--ob); }
body[data-fp="o"] .fp-hero-img { background: #fff; order: 0; }
body[data-fp="o"] .fp-hero-body { padding: 34px 32px; gap: 14px; }
body[data-fp="o"] .fp-hero-t { font-size: clamp(1.8rem, 3.1vw, 2.75rem); font-weight: 900; line-height: 1.42; }
body[data-fp="o"] .fp-dek { color: #3b332c; font-size: 1.02rem; }
body[data-fp="o"] .fp-cta { background: var(--saf); color: var(--ob); border-radius: 3px; padding: 10px 20px; }
body[data-fp="o"] .fp-picks { background: none; border: 0; border-top: 3px solid var(--ob); border-radius: 0; padding: 14px 0 0; gap: 0; }
body[data-fp="o"] .fp-picks-h { color: var(--ob); font-size: 1.05rem; font-weight: 900; margin-bottom: 6px; }
body[data-fp="o"] .fp-row { border-radius: 0; padding: 14px 0; border-top: 1px solid var(--line); }
body[data-fp="o"] .fp-picks .fp-row:first-of-type { border-top: 0; }
body[data-fp="o"] .fp-row:hover { background: none; } body[data-fp="o"] .fp-row:hover .fp-t { text-decoration: underline; text-decoration-color: var(--saf); text-decoration-thickness: 3px; text-underline-offset: 5px; }
body[data-fp="o"] .fp-thumb img { border-radius: 3px; }
/* tools */
body[data-fp="o"] .fp-tools { gap: 0; margin-top: 26px; border: 1px solid var(--line); background: #fff; border-radius: 4px; }
body[data-fp="o"] .fp-tool { background: none; border: 0; border-radius: 0; border-inline-start: 1px solid var(--line); padding: 16px 18px; }
body[data-fp="o"] .fp-tool:first-child { border-inline-start: 0; }
body[data-fp="o"] .fp-tool:hover { transform: none; box-shadow: inset 0 -3px 0 var(--saf); }
body[data-fp="o"] .fp-tool svg { color: var(--ob); } body[data-fp="o"] .fp-tool small { color: var(--ink2); }
/* section heads */
body[data-fp="o"] .fp-sec { margin-top: 54px; }
body[data-fp="o"] .fp-head { border-top: 3px solid var(--ob); padding-top: 12px; margin-bottom: 18px; }
body[data-fp="o"] .fp-head h2 { font-size: 1.7rem; }
body[data-fp="o"] .fp-head h2::before { width: 12px; height: 12px; border-radius: 0; background: var(--dk, var(--saf)); }
body[data-fp="o"] .fp-more { color: var(--ob) !important; border-bottom: 2px solid var(--saf); padding-bottom: 2px; }
body[data-fp="o"] .fp-more:hover { color: var(--lap) !important; }
/* cards */
body[data-fp="o"] .fp-card { background: #fff; border: 1px solid var(--line); border-radius: 4px; }
body[data-fp="o"] .fp-card:hover { transform: none; border-color: var(--ob); }
body[data-fp="o"] .fp-arrow { background: var(--ob); border-color: var(--ob); color: #fff; }
body[data-fp="o"] .fp-arrow:hover { background: var(--saf); border-color: var(--saf); color: var(--ob); }
body[data-fp="o"] .fp-desk { background: #fff; border: 1px solid var(--line); border-top: 4px solid var(--dk); border-radius: 4px; padding: 22px 26px 26px; }
body[data-fp="o"] .fp-desk .fp-head { border-top: 0; padding-top: 0; }
body[data-fp="o"] .fp-desk .fp-row:first-child { border-top: 0; padding-top: 0; }
body[data-fp="o"] .fp-nums { gap: 0; border-block: 1px solid var(--line); }
body[data-fp="o"] .fp-num { background: none; color: var(--ob); border-radius: 0; border-inline-start: 1px solid var(--line); padding: 14px 18px; }
body[data-fp="o"] .fp-num:first-child { border-inline-start: 0; }
body[data-fp="o"] .fp-num b { font-size: 1.6rem; } body[data-fp="o"] .fp-num-l, body[data-fp="o"] .fp-num-u { color: var(--ink2); }
body[data-fp="o"] .fp-chg.up { color: #0f7a3d; } body[data-fp="o"] .fp-chg.dn { color: var(--red); }
body[data-fp="o"] .fp-stamp { color: var(--ink2); } body[data-fp="o"] .fp-stamp a { color: var(--lap) !important; }
/* Iran Navigator: light with lapis; the company block carries copper (industry) */
body[data-fp="o"] .fp-nav { background: #fff; color: var(--ob); border: 1px solid var(--line); border-top: 4px solid var(--lap); border-radius: 4px; padding: 30px; }
body[data-fp="o"] .fp-nav .fp-kicker { background: var(--lap); color: #fff; letter-spacing: 0.18em; font-size: 0.72rem; }
body[data-fp="o"] .fp-nav h2 { color: var(--lap); font-size: clamp(1.7rem, 3vw, 2.4rem); }
body[data-fp="o"] .fp-nav p { color: #3b332c; }
body[data-fp="o"] .fp-find { border: 1px solid var(--lap); border-radius: 4px; padding: 4px; }
body[data-fp="o"] .fp-find button { background: var(--lap); border-radius: 3px; }
body[data-fp="o"] .fp-comp { background: var(--paper); color: var(--ob) !important; border-radius: 4px; border-inline-start: 5px solid var(--cop); }
body[data-fp="o"] .fp-comp:hover { transform: none; background: #efe2d5; }
body[data-fp="o"] .fp-comp small { color: var(--cop); } body[data-fp="o"] .fp-comp-b > span { color: var(--ink2); }
body[data-fp="o"] .fp-comp img { border-radius: 3px; background: #fff; }
body[data-fp="o"] .fp-pil { border-radius: 4px; background: var(--ob); }
body[data-fp="o"] .fp-pil:hover { transform: none; } body[data-fp="o"] .fp-pil:hover img { opacity: 1; }
body[data-fp="o"] .fp-more-c { color: var(--lap) !important; border-bottom-color: var(--lap); }
body[data-fp="o"] .fp-duo { background: #fff; border: 1px solid var(--line); border-radius: 4px; }
body[data-fp="o"] .fp-duo-main .fp-img img { border-radius: 3px; }
body[data-fp="o"] .hub-hero { background: #fff; border: 1px solid var(--line); border-top: 5px solid var(--dk); border-radius: 4px; }
body[data-fp="o"] .hub-hero p { color: #3b332c; }
/* follow block above the footer */
body[data-fp="o"] .jb-inline { background: #fff !important; border: 1px solid var(--line) !important; border-radius: 4px !important; box-shadow: none !important; max-width: 1140px; }
body[data-fp="o"] .jb-inline p { color: var(--ob) !important; } body[data-fp="o"] .jb-inline p small { color: var(--ink2) !important; }
body[data-fp="o"] .jb-inline .ch { background: var(--paper) !important; border-color: var(--line) !important; color: var(--ob) !important; border-radius: 4px !important; }

/* more saffron and green in lines, numbers and buttons */
body[data-fp="o"] .fp-hero-body { border-inline-start: 6px solid var(--saf); }
body[data-fp="o"] .fp-picks { counter-reset: pick; }
body[data-fp="o"] .fp-picks .fp-row { position: relative; counter-increment: pick; }
body[data-fp="o"] .fp-picks .fp-thumb { position: relative; display: block; }
body[data-fp="o"] .fp-picks .fp-thumb::after { content: counter(pick, persian); position: absolute; top: 0; inset-inline-start: 0; min-width: 26px; height: 26px; display: grid; place-items: center; background: var(--saf); color: var(--ob); font-weight: 900; font-size: 0.9rem; }
html[data-lang="en"] body[data-fp="o"] .fp-picks .fp-thumb::after { content: counter(pick); }
body[data-fp="o"] .fp-tool svg { color: var(--grn); }
body[data-fp="o"] .fp-cta-g { background: var(--grn); color: #fff; }
body[data-fp="o"] .fp-arrow:hover { background: var(--saf); }
/* layout: three columns (technology) */
.fp-three { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 20px; }
.fp-hls { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 0 20px; margin-top: 20px; border-top: 1px solid var(--line, #e2d5c5); }
.fp-hl { display: flex; flex-direction: column; gap: 6px; padding: 16px 0 2px; border-top: 3px solid var(--dk); margin-top: -1px; }
.fp-hl .fp-t { font-size: 1rem; } .fp-hl:hover .fp-t { text-decoration: underline; text-decoration-color: var(--dk); text-underline-offset: 5px; }
/* layout: one wide story (Lights On) */
.fp-wide { display: grid; grid-template-columns: minmax(0, 0.9fr) minmax(0, 1.1fr); background: #fff; border: 1px solid var(--line, #e2d5c5); border-radius: 4px; overflow: hidden; }
.fp-wide:hover { border-color: #090909; }
.fp-wide-body { display: flex; flex-direction: column; justify-content: center; gap: 14px; padding: 34px 36px; border-inline-start: 6px solid var(--dk); background: linear-gradient(180deg, #fff, color-mix(in srgb, var(--dk) 7%, #fff)); }
.fp-wide-t { font-size: clamp(1.6rem, 2.9vw, 2.5rem); font-weight: 900; line-height: 1.45; }
html[data-lang="en"] .fp-wide-t { line-height: 1.16; }
html[data-lang="en"] body[data-fp="o"] .fp-wide-t .i-en, html[data-lang="en"] body[data-fp="o"] .fv h2 .i-en { font-family: "Marcellus", Georgia, serif; font-weight: 400; }
.fp-four { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 18px; margin-top: 20px; }
/* video: black, cinematic, marked as proposed */
.fv { background: #090909; color: #fff; border-radius: 4px; padding: 30px 30px 34px; border-top: 4px solid #FFD000; }
.fv-head { display: flex; flex-wrap: wrap; align-items: center; gap: 10px 16px; }
.fv h2 { font-size: 1.9rem; font-weight: 900; }
.fv-tag { border: 1px solid #FFD000; color: #FFD000; font-size: 0.74rem; font-weight: 700; padding: 2px 10px; border-radius: 2px; }
.fv-note { color: #b9b1a8; font-size: 0.9rem; margin: 8px 0 22px; max-width: 70ch; line-height: 1.9; }
.fv-grid { display: grid; grid-template-columns: 1.5fr 1fr 1fr; gap: 18px; align-items: start; }
.fv-tile { display: flex; flex-direction: column; gap: 10px; color: #fff !important; }
.fv-img { position: relative; display: block; border-radius: 3px; overflow: hidden; }
.fv-img img { opacity: 0.82; transition: opacity 0.2s ease; } .fv-tile:hover .fv-img img { opacity: 1; }
.fv-play { position: absolute; inset: 0; margin: auto; width: 64px; height: 64px; border-radius: 50%; background: #FFD000; display: grid; place-items: center; }
.fv-play::before { content: ""; border-style: solid; border-width: 11px 0 11px 18px; border-color: transparent transparent transparent #090909; margin-left: 5px; }
.fv-tile .fp-t { font-size: 1.02rem; }
@media (max-width: 960px) {
  .fp-three, .fp-hls { grid-template-columns: minmax(0, 1fr); } .fp-three { gap: 14px; }
  .fp-wide { grid-template-columns: minmax(0, 1fr); } .fp-wide-body { padding: 20px 18px 24px; border-inline-start-width: 5px; }
  .fp-four { grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 12px; }
  .fv { padding: 22px 16px 24px; } .fv-grid { grid-template-columns: minmax(0, 1fr); } .fv-tile:nth-child(n+2) { display: grid; grid-template-columns: 110px minmax(0, 1fr); align-items: center; gap: 12px; }
  .fv-tile:nth-child(n+2) .fv-play { width: 38px; height: 38px; } .fv-tile:nth-child(n+2) .fv-play::before { border-width: 7px 0 7px 11px; margin-left: 3px; }
  body[data-fp="o"] .fp-three .fp-card { display: grid; grid-template-columns: 120px minmax(0, 1fr); align-items: center; }
}

/* one frame for every news card (3:2). A photo fills the frame around its focus point; a designed cover is shown whole.
   The lead photo and the photo on the article page are never cropped. */
.fp-card .fp-img, .fv-img, .fp-wide-img { aspect-ratio: 3 / 2; overflow: hidden; background: #efe4d6; }
.fp-card .fp-img img, .fv-img img, .fp-wide-img img { width: 100%; height: 100% !important; object-fit: contain; }
.fp-card .fp-img img.ph, .fv-img img.ph, .fp-wide-img img.ph { object-fit: cover; object-position: 50% 35%; }
.fp-thumb img.ph { aspect-ratio: 1; object-fit: cover; object-position: 50% 30%; }
.fp-hero-img img.ph { height: auto !important; object-fit: contain; }
body[data-fp="o"] .fp-three .fp-card .fp-img { aspect-ratio: auto; } body[data-fp="o"] .fp-wide-img { aspect-ratio: auto; min-height: 100%; }
.fp-img, .fp-hero-img, .fp-wide-img, .fv-img, .fp-thumb { position: relative; display: block; }
.fp-kind { position: absolute; top: 8px; inset-inline-end: 8px; background: rgba(9,9,9,0.82); color: #fff; font-size: 0.68rem; font-weight: 700; padding: 2px 8px; border-radius: 2px; }
.fp-thumb .fp-kind, .fp-duo .fp-kind { display: none; }
body[data-fp="o"] .fp-hero-img { display: flex; flex-direction: column; justify-content: center; }
.fp-credit { display: block; padding: 6px 14px 8px; font-size: 0.72rem; line-height: 1.6; color: #5c5248; }
.fp-credit-by { color: #7d7268; display: flex; flex-wrap: wrap; gap: 2px 6px; } .fp-credit-by [translate="no"] { margin-inline-end: 8px; } .fp-credit [translate="no"] { font-family: "Poppins", sans-serif; direction: ltr; unicode-bidi: isolate; }
body[data-fp="o"] .fp-three, body[data-fp="o"] .fp-four, body[data-fp="o"] .hub-grid { align-items: start; }
/* photo credits page */
.pc { display: grid; gap: 14px; margin-top: 24px; }
.pc-row { display: grid; grid-template-columns: 240px minmax(0, 1fr); gap: 20px; background: #fff; border: 1px solid #e2d5c5; border-radius: 4px; padding: 14px; align-items: start; }
.pc-img img { border-radius: 3px; }
.pc-title { font-weight: 800; font-size: 1.08rem; color: #090909 !important; } .pc-body p { color: #3b332c; margin: 6px 0 10px; line-height: 1.9; }
.pc dl { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 8px 16px; margin: 0; }
.pc dt { font-size: 0.72rem; color: #7d7268; } .pc dd { margin: 0; font-size: 0.88rem; font-weight: 600; color: #090909; overflow-wrap: anywhere; }
.pc dd a { color: #192B78 !important; text-decoration: underline; } .pc [translate="no"] { font-family: "Poppins", sans-serif; direction: ltr; unicode-bidi: isolate; display: inline-block; }
@media (max-width: 700px) { .pc-row { grid-template-columns: minmax(0, 1fr); } .pc dl { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
/* TMN: black and turquoise */
#tmn.fo-tmn { display: block; background: #fff; color: #090909; border: 1px solid #e2d5c5; border-top: 4px solid #57D9C7; border-radius: 4px; padding: 24px 26px; }
#tmn .tm-top { display: flex; align-items: center; gap: 12px; }
#tmn .fp-kicker { display: inline-block; background: #FFD000; color: #090909; padding: 3px 12px; font-size: 0.8rem; font-weight: 800; letter-spacing: 0; }
#tmn .fo-tmn-k { color: #0B8F88; font-weight: 800; letter-spacing: 0.3em; font-size: 0.8rem; }
#tmn h2 { font-size: 1.6rem; font-weight: 900; margin: 12px 0 8px; color: #090909; }
#tmn .tm-lead { color: #3b332c; line-height: 2; max-width: 80ch; margin: 0 0 18px; font-size: 1rem; }
#tmn .tm-tl { list-style: none; padding: 0; margin: 0 0 20px; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 0; border-top: 2px solid #57D9C7; }
#tmn .tm-tl li { position: relative; padding: 14px 0 0; padding-inline-end: 18px; }
#tmn .tm-tl li::before { content: ""; position: absolute; top: -7px; inset-inline-start: 0; width: 12px; height: 12px; border-radius: 50%; background: #fff; border: 2px solid #0B8F88; }
#tmn .tm-tl b { display: block; color: #0B8F88; font-weight: 800; font-size: 0.95rem; }
#tmn .tm-tl li > span { display: block; color: #5b5047; font-size: 0.86rem; line-height: 1.8; margin-top: 2px; }
#tmn .tm-acts { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 12px; } #tmn .tm-wp { display: contents; }
#tmn .tm-act { display: flex; flex-direction: column; gap: 4px; padding: 14px 16px; background: #fff; border: 1px solid #e2d5c5; border-radius: 4px; text-decoration: none !important; transition: background 0.15s, border-color 0.15s; }
#tmn .tm-act b { color: #090909; font-size: 1.02rem; font-weight: 800; } #tmn .tm-act > span { color: #5b5047; font-size: 0.84rem; line-height: 1.8; }
#tmn .tm-act:hover { border-color: #57D9C7; background: #f4fbfa; }
#tmn .tm-main { background: #090909; border-color: #090909; } #tmn .tm-main b { color: #57D9C7; } #tmn .tm-main > span { color: #d9d2ca; } #tmn .tm-main:hover { background: #1c1c1c; border-color: #1c1c1c; }
#tmn .tm-note { color: #8b7f73; font-size: 0.78rem; margin: 14px 0 0; }
#tmn .tm-lead { margin-bottom: 10px; }
#tmn .tm-more { margin: 0 0 20px; }
#tmn .tm-more > summary { display: inline-flex; align-items: center; gap: 10px; cursor: pointer; list-style: none; color: #192B78; font-weight: 700; font-size: 0.92rem; padding: 2px 0; border-bottom: 1px solid currentColor; }
#tmn .tm-more > summary::-webkit-details-marker { display: none; }
#tmn .tm-more > summary::after { content: ""; width: 7px; height: 7px; border-right: 2px solid currentColor; border-bottom: 2px solid currentColor; transform: translateY(-2px) rotate(45deg); transition: transform 0.2s; }
#tmn .tm-more[open] > summary::after { transform: translateY(2px) rotate(-135deg); }
#tmn .tm-more > summary:hover { color: #0B8F88; } #tmn .tm-more .tm-close { display: none; } #tmn .tm-more[open] .tm-open { display: none; } #tmn .tm-more[open] .tm-close { display: inline; }
#tmn .tm-story { padding-top: 16px; animation: tm-in 0.3s ease; } #tmn .tm-story p { color: #3b332c; line-height: 2; margin: 0 0 20px; max-width: 80ch; } #tmn .tm-story .tm-tl { margin-bottom: 4px; }
@keyframes tm-in { from { opacity: 0; transform: translateY(-6px); } to { opacity: 1; transform: none; } }
/* footer */
footer.fo { background: #090909; color: #cfc8c0; border-top: 2px solid #FFD000; padding: 0; margin-top: 30px; }
footer.fo::before { display: none; }
.fo-in { max-width: 1180px; margin: 0 auto; padding: 38px 20px 30px; }
.fo-top { display: flex; flex-wrap: wrap; align-items: baseline; justify-content: space-between; gap: 8px 20px; padding-bottom: 22px; border-bottom: 1px solid rgba(255,255,255,0.14); }
.fo-brand { font-family: "Marcellus", Georgia, serif !important; font-size: 1.7rem; letter-spacing: 0.26em; color: #fff; direction: ltr; }
.fo-tag { color: #57D9C7; font-size: 0.86rem; letter-spacing: 0.08em; direction: ltr; }
.fo-cols { display: grid; grid-template-columns: repeat(6, minmax(0, 1fr)); gap: 26px 20px; padding: 26px 0; }
.fo-col h3 { color: #fff; font-size: 0.95rem; font-weight: 800; margin-bottom: 12px; padding-bottom: 8px; border-bottom: 2px solid #FFD000; display: inline-block; }
.fo-col a, .fo-soon { display: block; color: #cfc8c0 !important; font-size: 0.9rem; padding: 4px 0; }
.fo-col a:hover { color: #FFD000 !important; }
.fo-soon { color: #8b837a !important; display: flex; align-items: center; gap: 8px; } .fo-wp { display: block; } .fo-tmn-a .fo-wp { display: inline-block; }
.fo-base, .fo-tag, .fo-brand { font-family: "Poppins", sans-serif; unicode-bidi: isolate; } .fo-brand { font-family: "Marcellus", Georgia, serif; }
.fo-soon em { font-style: normal; font-size: 0.68rem; border: 1px solid #5d564e; border-radius: 2px; padding: 0 5px; color: #a39a90; }
.fp-sr { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); white-space: nowrap; }
.fo-base { border-top: 1px solid rgba(255,255,255,0.14); padding-top: 16px; font-size: 0.8rem; color: #8b837a; direction: ltr; text-align: center; }
/* English headlines in Marcellus, interface in Poppins */
html[data-lang="en"] body[data-fp="o"] .fp-hero-t .i-en, html[data-lang="en"] body[data-fp="o"] .fp-head h2 .i-en,
html[data-lang="en"] body[data-fp="o"] .fp-nav h2 .i-en, html[data-lang="en"] body[data-fp="o"] .hub-hero h1 .i-en,
html[data-lang="en"] body[data-fp="o"] .fp-picks-h .i-en, html[data-lang="en"] body[data-fp="o"] .fo-tmn h2 .i-en,
html[data-lang="en"] body[data-fp="o"] .fp-big .fp-t .i-en { font-family: "Marcellus", Georgia, serif; font-weight: 400; letter-spacing: 0; }
html[data-lang="en"] body[data-fp="o"] .fp-hero-t { line-height: 1.14; font-size: clamp(2rem, 3.4vw, 3rem); }
html[data-lang="en"] body[data-fp="o"] .fp-head h2 { font-size: 1.9rem; }
html[data-lang="en"] body[data-fp="o"] .fp-big .fp-t { font-size: 1.45rem; line-height: 1.22; }
@media (max-width: 960px) {
  /* phones: the logo with the two names stacked beside it, so the larger name still fits on one line with the buttons */
  body[data-fp="o"][data-fp][data-fp][data-fp] header .nav .brand { display: grid; grid-template-columns: auto auto; grid-template-areas: "logo en" "logo fa"; column-gap: 10px; row-gap: 0; align-items: center; height: auto; direction: ltr; margin: 0 !important; }
  body[data-fp="o"][data-fp][data-fp][data-fp] header .brand img { grid-area: logo; width: 40px !important; height: 40px !important; }
  body[data-fp="o"][data-fp][data-fp][data-fp] header .brand .brand-en { grid-area: en; font-size: 1.38rem; letter-spacing: 0.18em; line-height: 1.15; align-self: end; }
  body[data-fp="o"][data-fp][data-fp][data-fp] header .brand .brand-fa { grid-area: fa; font-size: 0.86rem; line-height: 1.3; text-align: left; align-self: start; opacity: 0.9; }
  body[data-fp="o"][data-fp][data-fp][data-fp] header .brand .brand-en { display: block !important; }
  html[data-lang-lock="en"] body[data-fp="o"][data-fp][data-fp][data-fp] header .nav .brand { grid-template-areas: "logo en"; }
  html[data-lang-lock="en"] body[data-fp="o"][data-fp][data-fp][data-fp] header .brand .brand-en { align-self: center; }
  body[data-fp="o"][data-fp][data-fp][data-fp] header .nav, body[data-fp="o"][data-fp][data-fp][data-fp] header .container.nav { padding-top: 6px !important; row-gap: 4px !important; }
  body[data-fp="o"][data-fp][data-fp][data-fp] header .nav > .nav-links { padding: 0 2px !important; gap: 22px !important; height: 40px !important; }
  body[data-fp="o"][data-fp][data-fp][data-fp] header .nav-links a { height: 40px !important; font-size: 0.9rem !important; }
  body[data-fp="o"] .fp { padding-top: 16px; }
  body[data-fp="o"] .fp-lead { grid-template-columns: minmax(0, 1fr); gap: 24px; }
  body[data-fp="o"] .fp-hero { grid-template-columns: minmax(0, 1fr); }
  body[data-fp="o"] .fp-hero-body { padding: 20px 18px 24px; }
  body[data-fp="o"] .fp-tools { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  body[data-fp="o"] .fp-tool:nth-child(3) { border-inline-start: 0; }
  body[data-fp="o"] .fp-tool:nth-child(n+3) { border-top: 1px solid var(--line); }
  body[data-fp="o"] .fp-num:nth-child(3) { border-inline-start: 0; } body[data-fp="o"] .fp-num:nth-child(n+3) { border-top: 1px solid var(--line); }
  body[data-fp="o"] .fp-desk, body[data-fp="o"] .fp-nav { padding: 18px 16px; }
  .fo-cols { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  #tmn.fo-tmn { padding: 20px 16px; } #tmn .tm-acts, #tmn .tm-tl { grid-template-columns: minmax(0, 1fr); } #tmn h2 { font-size: 1.35rem; } #tmn .tm-tl { border-top: 0; border-inline-start: 2px solid #57D9C7; margin-inline-start: 6px; } #tmn .tm-tl li { padding: 0 0 12px; padding-inline-start: 16px; } #tmn .tm-tl li::before { top: 4px; inset-inline-start: -7px; } #tmn .tm-tl li:last-child { padding-bottom: 0; }
}
@media (max-width: 380px) {
  body[data-fp="o"][data-fp][data-fp][data-fp] header .brand .brand-en { font-size: 1.1rem; letter-spacing: 0.12em; }
  body[data-fp="o"][data-fp][data-fp][data-fp] header .brand .brand-fa { font-size: 0.76rem; }
  body[data-fp="o"][data-fp][data-fp][data-fp] header .brand img { width: 34px !important; height: 34px !important; }
  body[data-fp="o"][data-fp][data-fp][data-fp] header .nav .brand { column-gap: 8px; }
}
@media (max-width: 420px) { body[data-fp="o"] .fp-num { padding: 12px 10px; } body[data-fp="o"] .fp-num b { font-size: 1.22rem; } }

/* ---------- stage B (3 Dec 2026): banner, quick paths, cost of living, guides, cars; quieter section heads ---------- */
.fp-banner { position: relative; height: clamp(150px, 19vw, 230px); border-radius: 4px; overflow: hidden; background: #0b1416; margin-bottom: 16px; }
.fp-banner img { position: absolute; inset: 0; width: 100%; height: 100% !important; object-fit: cover; object-position: 50% 45%; }
.fp-banner::after { content: ""; position: absolute; inset: 0; background: linear-gradient(90deg, rgba(9,9,9,0.1) 0%, rgba(9,9,9,0.3) 40%, rgba(9,9,9,0.8) 100%); }
html[data-lang="en"] .fp-banner::after { background: linear-gradient(270deg, rgba(9,9,9,0.1) 0%, rgba(9,9,9,0.3) 40%, rgba(9,9,9,0.8) 100%); }
.fp-banner-in { position: absolute; inset: 0; z-index: 1; display: flex; flex-direction: column; justify-content: center; gap: 8px; padding: 0 clamp(18px, 4vw, 44px); max-width: 640px; color: #fff; }
.fp-banner h1 { margin: 0; font-size: clamp(1.3rem, 2.6vw, 2.15rem); font-weight: 800; line-height: 1.5; color: #fff; text-shadow: 0 1px 12px rgba(0,0,0,0.35); }
html[data-lang="en"] .fp-banner h1 { line-height: 1.2; }
.fp-banner h1 em { font-style: normal; color: #FFD000; }
.fp-banner .fp-motto { margin: 0; align-self: flex-start; font: 600 0.95rem "Poppins", sans-serif; letter-spacing: 0.06em; color: #fff; direction: ltr;
  background: rgba(9,9,9,0.62); border-inline-start: 3px solid #FFD000; padding: 4px 12px; }
.fp-banner-cr { position: absolute; z-index: 2; bottom: 6px; inset-inline-end: 10px; font-size: 0.68rem; color: rgba(255,255,255,0.85) !important; background: rgba(9,9,9,0.45); padding: 1px 8px; border-radius: 2px; text-decoration: none; }
.fp-banner-cr:hover { color: #FFD000 !important; }
.fp-quick { display: grid; grid-template-columns: repeat(6, minmax(0, 1fr)); gap: 0; background: #fff; border: 1px solid var(--line); border-radius: 4px; margin-bottom: 26px; }
.fp-q { display: flex; align-items: center; gap: 10px; padding: 14px 14px; color: var(--ob) !important; text-decoration: none; border-inline-start: 1px solid var(--line); min-width: 0; }
.fp-q:first-child { border-inline-start: 0; }
.fp-q:hover b { color: #8a6d00; }
.fp-q-i { flex: none; width: 40px; height: 40px; display: grid; place-items: center; border-radius: 50%; background: #090909; color: #FFD000; }
.fp-q-i svg { width: 22px; height: 22px; stroke-width: 2; }
.fp-q:hover .fp-q-i { background: #FFD000; color: #090909; }
.fp-q b { display: block; font-size: 0.95rem; font-weight: 800; line-height: 1.4; }
.fp-q small { display: block; font-size: 0.76rem; color: var(--ink2); line-height: 1.5; }
body[data-fp="o"] .fp-head { border-top: 1px solid var(--line) !important; padding-top: 14px; }
body[data-fp="o"] .fp-hero-body { border-inline-start: 0 !important; }
body[data-fp="o"] .fp-picks { border-top: 1px solid var(--line) !important; }
.fp-pair { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: 24px; margin-top: 54px; }
.fp-pair > .fp-sec { margin-top: 0 !important; }
.fp-guides .gb-in { display: grid; gap: 12px; }
.gb-urgent, .gb-main { display: block; padding: 16px 18px; border-radius: 4px; text-decoration: none; }
.gb-urgent { background: #090909; color: #fff !important; border-inline-start: 4px solid #C8102E; }
.gb-main { background: #fff; color: var(--ob) !important; border: 1px solid var(--line); }
.gb-urgent b, .gb-main b { display: block; font-size: 1.02rem; font-weight: 800; }
.gb-urgent span { color: #cfc8c0; font-size: 0.86rem; } .gb-main span { color: var(--ink2); font-size: 0.86rem; }
.gb-cats { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); background: #fff; border: 1px solid var(--line); border-radius: 4px; }
.gb-cat { display: flex; align-items: center; gap: 10px; padding: 12px 14px; color: var(--ob) !important; text-decoration: none; border-top: 1px solid var(--line); min-width: 0; }
.gb-cat:nth-child(-n+2) { border-top: 0; } .gb-cat:nth-child(even) { border-inline-start: 1px solid var(--line); }
.gb-cat b { font-size: 0.92rem; font-weight: 700; } .gb-cat:hover b { color: #8a6d00; }
.gb-ic { flex: none; width: 34px; height: 34px; display: grid; place-items: center; border-radius: 50%; background: #F5EBE1; color: #090909; }
.gb-ic svg { width: 20px; height: 20px; }
.gb-all, .gb-note { font-size: 0.86rem; } .gb-all { color: #192B78 !important; font-weight: 600; }
.gb-note { margin: 0; color: var(--ink2); line-height: 1.8; }
.fp-living { background: #fff; border: 1px solid var(--line); border-radius: 4px; padding: 18px 20px 16px; }
.fp-living .fp-head { border-top: 0 !important; padding-top: 0; }
.lv-sub { margin: 4px 0 8px; font-size: 0.8rem; font-weight: 800; color: var(--ob); letter-spacing: 0.02em; }
.lv-real { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); background: #F5EBE1; border-radius: 4px; padding: 10px 12px; }
.lv-c { display: flex; flex-direction: column; gap: 2px; padding-inline-end: 10px; }
.lv-l { font-size: 0.8rem; color: var(--ink2); } .lv-c b { font-size: 1.25rem; font-weight: 900; color: var(--ob); } .lv-u { font-size: 0.74rem; color: var(--ink2); }
.lv-goods { display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); gap: 8px; }
.lv-g { display: flex; flex-direction: column; align-items: center; text-align: center; gap: 4px; padding: 10px 4px; border: 1px solid var(--line); border-radius: 4px; color: var(--ob); min-width: 0; }
.lv-g svg { width: 34px; height: 34px; color: #090909; }
.lv-g b { font-size: 0.86rem; } .lv-g span { font-size: 0.68rem; line-height: 1.5; color: #8b837a; }
.lv-note { margin: 8px 0 14px; font-size: 0.74rem; color: var(--ink2); line-height: 1.8; }
.au-links { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 12px; }
.au-links a { display: block; padding: 16px 18px; background: #fff; border: 1px solid var(--line); border-radius: 4px; color: var(--ob) !important; text-decoration: none; }
.au-links a:hover { border-color: var(--ob); }
.au-links b { display: block; font-weight: 800; } .au-links span { font-size: 0.86rem; color: var(--ink2); }
.au-plan ul { list-style: none; margin: 0; padding: 0; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 0 24px; }
.au-plan li { display: grid; grid-template-columns: minmax(0, 1fr) auto; gap: 2px 12px; padding: 14px 0; border-bottom: 1px solid var(--line); }
.au-plan li b { font-weight: 800; } .au-plan li span { grid-column: 1; font-size: 0.86rem; color: var(--ink2); }
.au-plan li em { grid-row: 1 / span 2; grid-column: 2; align-self: center; font-style: normal; font-size: 0.72rem; color: #8b837a; border: 1px solid var(--line); border-radius: 999px; padding: 2px 10px; }
.au-note { font-size: 0.86rem; color: var(--ink2); margin: 0 0 6px; }
.au-cat .fp-head { margin-bottom: 2px; }
.au-cat .au-note { margin: 0 0 14px; }
.au-more { margin-top: 12px; grid-template-columns: repeat(2, minmax(0, 1fr)); }
.au-more a { padding: 12px 16px; font-size: 0.92rem; }
@media (max-width: 960px) {
  .fp-quick { grid-template-columns: repeat(3, minmax(0, 1fr)); }
  .fp-q:nth-child(4) { border-inline-start: 0; } .fp-q:nth-child(n+4) { border-top: 1px solid var(--line); }
  .fp-pair { grid-template-columns: minmax(0, 1fr); }
  .au-links, .au-plan ul { grid-template-columns: minmax(0, 1fr); }
}
@media (max-width: 600px) {
  .fp-quick { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .fp-q { padding: 12px 10px; gap: 8px; } .fp-q small { display: none; }
  .fp-q:nth-child(odd) { border-inline-start: 0; } .fp-q:nth-child(4) { border-inline-start: 1px solid var(--line); } .fp-q:nth-child(n+3) { border-top: 1px solid var(--line); }
  .lv-goods { grid-template-columns: repeat(5, minmax(56px, 1fr)); overflow-x: auto; }
  .lv-g span { font-size: 0.62rem; }
  .fp-banner-in { max-width: 100%; }
  /* the photo credit sits below the text, never on the motto (long English headline, 4 Dec 2026) */
  .fp-banner { height: auto; min-height: 150px; }
  .fp-banner-in { position: relative; padding-top: 16px; padding-bottom: 30px; }
}

/* ---------- lead and editors' picks (final, 3 Dec 2026): one horizontal photo, the headline once, Reuters/FT proportions ---------- */
.ld { display: grid; grid-template-columns: minmax(0, 2.1fr) minmax(0, 1fr); gap: 28px; margin-bottom: 8px; }
.ld-main { display: grid; grid-template-columns: minmax(0, 1.15fr) minmax(0, 1fr); background: #fff; border: 1px solid var(--line); border-radius: 4px; overflow: hidden; color: var(--ob) !important; text-decoration: none; }
.ld-main:hover { border-color: var(--ob); } .ld-main:hover .ld-t { text-decoration: underline; text-decoration-thickness: 1px; text-underline-offset: 6px; }
.ld-img { position: relative; display: block; aspect-ratio: 3 / 2; background: #F5EBE1; overflow: hidden; }
.ld-img img { width: 100%; height: 100% !important; object-fit: contain; }
.ld-img.is-ph img { object-fit: cover; }
.ld-img img { position: relative; z-index: 1; } .ld-img .fp-kind { z-index: 2; }
.ld-img img.is-wide { object-fit: cover; }
.ld-img .cv-fill { position: absolute; inset: -24px; z-index: 0; background-size: cover; background-position: center; filter: blur(22px) saturate(1.05); transform: scale(1.1); }
.ld-body { display: flex; flex-direction: column; justify-content: center; gap: 8px; padding: 18px 22px; min-width: 0; }
.ld-kick { font-size: 0.74rem; font-weight: 800; color: #8a6d00; letter-spacing: 0.04em; }
.ld-t { font-size: clamp(1.3rem, 1.9vw, 1.7rem); font-weight: 900; line-height: 1.5; }
html[data-lang="en"] .ld-t { line-height: 1.22; }
.ld-dek { font-size: 0.92rem; line-height: 1.85; color: var(--ink2); display: -webkit-box; -webkit-line-clamp: 3; -webkit-box-orient: vertical; overflow: hidden; }
.ld-more { display: inline-flex; align-items: center; gap: 6px; font-size: 0.86rem; font-weight: 600; color: #192B78; }
.ld-more i { width: 6px; height: 6px; border-top: 1.5px solid currentColor; border-left: 1.5px solid currentColor; transform: rotate(-45deg); }
html[data-lang="en"] .ld-more i { transform: rotate(135deg); }
.ld-picks { display: flex; flex-direction: column; border-top: 1px solid var(--line); }
.ld-h { font-size: 0.8rem; font-weight: 800; color: var(--ob); padding: 10px 0 4px; }
.ld-row { flex: 1; display: grid; grid-template-columns: minmax(0, 1fr) 84px; gap: 12px; align-items: center; padding: 10px 0; border-top: 1px solid var(--line); color: var(--ob) !important; text-decoration: none; }
.ld-h + .ld-row { border-top: 0; }
.ld-rt { display: flex; flex-direction: column; gap: 4px; min-width: 0; align-items: flex-start; }
.ld-rt b { font-size: 0.95rem; font-weight: 800; line-height: 1.6; display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden; }
.ld-row:hover b { color: #8a6d00; }
.ld-th { display: block; width: 84px; height: 64px; background: #F5EBE1; border-radius: 2px; overflow: hidden; }
.ld-th img { width: 100%; height: 100% !important; object-fit: contain; }
.ld-th.is-ph img { object-fit: cover; }
.ld .fp-credit { position: absolute; bottom: 0; inset-inline-start: 0; }
@media (max-width: 960px) {
  .ld { grid-template-columns: minmax(0, 1fr); gap: 14px; }
  .ld-main { grid-template-columns: minmax(0, 1fr); }
  .ld-img { aspect-ratio: 16 / 9; }
  .ld-body { padding: 14px 16px 16px; gap: 6px; }
  .ld-t { font-size: 1.25rem; }
  .ld-dek { -webkit-line-clamp: 2; font-size: 0.9rem; }
  .ld-row { grid-template-columns: minmax(0, 1fr) 72px; padding: 8px 0; } .ld-th { width: 72px; height: 54px; }
}
/* wide screens: less empty space at the sides (homepage and section pages) */
@media (min-width: 1440px) {
  body[data-fp="o"] .fp { max-width: 1340px; }
  body[data-fp="o"] header .container, body[data-fp="o"] header .wrap, body[data-fp="o"] footer.fo .fo-in { max-width: 1300px !important; }
}

.fp-topics { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: 24px; }
.tb-list { display: flex; flex-direction: column; }
.tb-list .fp-hl { border-top: 1px solid var(--line); margin-top: 0; padding: 12px 0; }
.tb-list .fp-hl:first-child { border-top: 2px solid var(--dk); }
@media (max-width: 760px) { .fp-topics { grid-template-columns: minmax(0, 1fr); } }
.fp-topics.tb-3 { grid-template-columns: repeat(3, minmax(0, 1fr)); }
@media (max-width: 960px) { .fp-topics.tb-3 { grid-template-columns: minmax(0, 1fr); } .fp-topics.tb-3 > .dm-sec + .dm-sec { margin-top: 30px; } }

/* phones (4 Dec 2026): the lead report comes straight after the banner, the quick paths right under it, so the main
   story is on the first screen; the gaps are set here because a flex column does not merge margins */
@media (max-width: 600px) {
  body[data-fp="o"] .fp { display: flex; flex-direction: column; }
  body[data-fp="o"] .fp > * { order: 3; }
  body[data-fp="o"] .fp > .fp-banner { order: 0; margin-bottom: 14px; }
  body[data-fp="o"] .fp > .ld { order: 1; margin-bottom: 18px; }
  body[data-fp="o"] .fp > .fp-quick { order: 2; margin-bottom: 0; }
}
/* the time a story was published, next to its date */
.fp-meta time { font-variant-numeric: tabular-nums; }
.ld-when { color: var(--ink2); font-size: 0.8rem; }
"""

def shell(name, title_fa, title_en, desc_fa, body, active=None, desc_en=None, show_editions=False, extra_css=""):
    """Head, header, footer and scripts from posts.html; the menu is replaced by the proposed one."""
    import nav_v2
    d = nav_v2.restore((ROOT / "posts.html").read_text(encoding="utf-8"))
    hd = d[:d.index("</head>")]
    hd = re.sub(r"<title>.*?</title>", f"<title>{title_fa}</title>", hd, flags=re.S)
    hd = re.sub(r'<meta name="description" content="[^"]*"', f'<meta name="description" content="{esc(desc_fa)}"', hd)
    hd = re.sub(r"<!-- hreflang:start -->.*?<!-- hreflang:end -->", "", hd, flags=re.S)
    hd = re.sub(r"<!-- seo:start -->.*?<!-- seo:end -->", "", hd, flags=re.S)
    hd = re.sub(r'\s*<link rel="canonical"[^>]*>', "", hd)
    hd = re.sub(r'<meta property="og:(title|description|url)"[^>]*>\s*', "", hd)
    hd = hd.replace('<link rel="stylesheet" href="theme.css', f"<style>{CSS}{OBS}</style>\n  <link rel=\"stylesheet\" href=\"theme.css")
    hd += ("" if LIVE else '<meta name="robots" content="noindex, nofollow" />\n') + f'<style>{icon_css()}</style>\n<meta name="x-title-en" content="{esc(title_en)}" />\n' + (f'<meta name="x-desc-en" content="{esc(desc_en)}" />\n' if desc_en else "") + (f'<style id="home-polish">{extra_css}</style>\n' if extra_css else "")
    header = header_fix(re.search(r"<header>.*?</header>", d, re.S).group(0), active)
    footer = footer_o(show_editions) if THEME == "o" else re.search(r"<footer[^>]*>.*?</footer>", d, re.S).group(0)
    tail = "\n".join(re.findall(r'<script[^>]*src="[^"]+"[^>]*></script>', d[d.index("</footer>"):]))
    body_open = re.sub(r'\s*data-sk="\w"', "", re.search(r"<body[^>]*>", d).group(0)).replace(">", f' data-fp="{THEME}">', 1)
    note = ("<!-- This page is generated by scripts/build_front.py --live (run automatically after scripts/build_search.py). "
            "Do not edit it by hand. New reports are added to the stories section of classic.html, which the tools read. -->\n")
    hd = hd.replace("<head>", "<head>\n" + note, 1) if LIVE else hd
    return f"{hd}</head>\n{body_open}\n\n  {header}\n  <div class=\"tk\" data-ph aria-hidden=\"true\"></div>\n\n  <main class=\"fp\">{body}\n  </main>\n\n  {footer}\n{JS}\n{tail}\n</body>\n</html>\n"


def credits_page(items):
    by_slug = {x["u"][:-5]: x for x in items}
    kinds = {"real": ("واقعی", "Real"), "archive": ("آرشیوی", "Archive"), "related": ("مرتبط", "Related"), "subject": ("موضوعی", "Subject")}
    rows = []
    for slug, ph in PHOTOS.items():
        x = by_slug.get(slug)
        if not x:
            continue
        lic = f'<a href="{ph["licence_url"]}" target="_blank" rel="noopener noreferrer">{keep(ph["licence"])}</a>' if ph.get("licence_url") else keep(ph["licence"])
        rows.append(
            f'<div class="pc-row"><a class="pc-img" href="{esc(x["u"])}" tabindex="-1" aria-hidden="true"><img src="{ph["file"]}-800.webp" alt="" loading="lazy" width="{ph["sizes"]["800"][0]}" height="{ph["sizes"]["800"][1]}" /></a>'
            f'<div class="pc-body"><a class="pc-title" href="{esc(x["u"])}">{t(esc(x["f"]), esc(x["t"]))}</a>'
            f'<p>{t(esc(ph["caption"]["fa"]), esc(ph["caption"]["en"]))}</p>'
            f'<dl><div><dt>{t("عکاس یا صاحب اثر", "Author")}</dt><dd>{keep(ph["author"])}</dd></div>'
            f'<div><dt>{t("مجوز", "Licence")}</dt><dd>{lic}</dd></div>'
            f'<div><dt>{t("نوع تصویر", "Kind")}</dt><dd>{t(*kinds[ph["kind"]])}</dd></div>'
            f'<div><dt>{t("سال عکس", "Year taken")}</dt><dd>{t(fa_num(ph["year"]), str(ph["year"])) if ph.get("year") else t("ثبت نشده", "not recorded")}</dd></div>'
            f'<div><dt>{t("منبع", "Source")}</dt><dd>{(f'<a href="{esc(ph["source"])}" target="_blank" rel="noopener noreferrer">' + keep("Wikimedia Commons") + "</a>") if (ph.get("source") or "").startswith("http") else keep("Wikimedia Commons")}</dd></div>'
            f'<div><dt>{t("تاریخ دریافت", "Retrieved")}</dt><dd>{keep(ph.get("retrieved") or "2026-12-02")}</dd></div></dl></div></div>')
    body = f"""
    <section class="hub-hero" style="--dk:#090909">
      <h1>{t("منابع تصاویر", "Photo credits")}</h1>
      <p>{t("هر گزارش دو تصویر دارد: کاور طراحی‌شده برای شبکه‌های اجتماعی و یک عکس بدون نوشته برای سایت. این صفحه منبع، صاحب اثر و مجوز هر عکس را نشان می‌دهد. «واقعی» یعنی عکس خودِ موضوع گزارش، «آرشیوی» یعنی عکس واقعی ولی قدیمی‌تر از همان موضوع، و «مرتبط» یعنی عکسی واقعی که فقط موضوع را نشان می‌دهد.",
              "Every report has two images: a designed cover for social media and a text-free photo for the site. This page lists the source, author and licence of each photo. Real means the subject of the report itself, Archive means a real but older photo of that subject, and Related means a real photo that only illustrates the topic.")}</p>
    </section>
    <section class="pc">{''.join(rows)}</section>"""
    return shell("photo-credits.html", "منابع تصاویر | دیتومان", "Photo credits | Ditoman", "منبع، صاحب اثر و مجوز عکس‌های دیتومان.", body,
                 desc_en="Source, author and licence of every photo used on Ditoman.")


# ---------- stage B homepage (3 Dec 2026): banner, quick paths, cost of living, guides, cars ----------
AUTO_STORIES = ["iran-free-zone-car-imports-1405.html", "zangan-motor-dongfeng-huge-iran.html", "cybertruck-future-of-cars-2026.html", "tariff-hybrid-customs-iran-2026.html", "iran-car-imports-decade.html", "rolls-royce-zeekr-ultra-luxury-redefined.html", "iran-car-import-rules-and-prices.html", "iran-vehicles.html", "ford-cologne-end-of-car-production.html",
                "tesla-emag-german-engineering-robots.html", "china-iran-rail-trade-routes.html"]

# The cars hub is organised the way a reader thinks about a car, not the way the industry files it:
# the car is Iranian-built, imported, or old enough to be collected. Rules and market sit across all three.
AUTO_CATS = [
    ("ir", "خودروی ایرانی", "Iranian-built",
     "تولید داخل، خودروسازان بورسی و تاریخ صنعتی که از پیکان شروع شد",
     "Domestic production, the listed carmakers, and an industry that began with the Paykan",
     ["zangan-motor-dongfeng-huge-iran.html", "iran-vehicles.html"],
     [("iran-industry.html", "خودروسازان و قطعه‌سازان بورسی", "Listed carmakers and parts makers")]),
    ("im", "خودروی وارداتی", "Imported",
     "واردات رسمی و مناطق آزاد، قاعده‌های گمرک، و بازار جهانی که خودرو از آن می‌آید",
     "Official and free-zone imports, customs rules, and the world market the cars come from",
     ["iran-free-zone-car-imports-1405.html", "zangan-motor-dongfeng-huge-iran.html", "tariff-hybrid-customs-iran-2026.html", "iran-car-imports-decade.html", "rolls-royce-zeekr-ultra-luxury-redefined.html", "iran-car-import-rules-and-prices.html", "ford-cologne-end-of-car-production.html",
      "tesla-emag-german-engineering-robots.html"],
     [("china-iran-rail-trade-routes.html", "مسیرهای تجاری و ترانزیت", "Trade routes and transit")]),
    ("cl", "خودروی کلاسیک", "Classic",
     "خودروی قدیمی به‌عنوان دارایی: ارزش‌گذاری، اصالت و نگهداری",
     "The old car as an asset: valuation, provenance and upkeep",
     [],
     []),
]


def banner():
    """A low identity banner: a licensed photo of Tehran and the Alborz (Amir Pashaei, CC BY-SA 4.0, Wikimedia Commons),
    the headline the founder chose, the motto, and the photo credit the licence asks for."""
    return f"""
    <section class="fp-banner" aria-label="Ditoman">
      <img src="img/hero/tehran-1600.webp" srcset="img/hero/tehran-960.webp 960w, img/hero/tehran-1600.webp 1600w, img/hero/tehran-2400.webp 2400w" sizes="100vw"
           width="1600" height="405" alt="" loading="lazy" fetchpriority="low" decoding="async" />
      <div class="fp-banner-in">
        <h1>{t("دیتومان؛ اقتصاد، فناوری و فرصت‌های ایران و جهان <em>به زبان ساده</em>", "Ditoman: economy, technology and opportunity in Iran and the world, <em>made simple</em>")}</h1>
        <p class="fp-motto" translate="no"><!--i18n:keep-->Learn · Connect · Evolve<!--/i18n:keep--></p>
      </div>
      <a class="fp-banner-cr" href="https://commons.wikimedia.org/wiki/File:Tehran_in_a_clean_day.jpg" target="_blank" rel="noopener noreferrer">{t("عکس:", "Photo:")} <span translate="no"><!--i18n:keep-->Amir Pashaei, CC BY-SA 4.0<!--/i18n:keep--></span></a>
    </section>"""


QUICK = [("posts.html", "جهان امروز", "The world today", "تازه‌های اقتصاد و فناوری", "Economy and technology news", "posts"),
         ("learn.html", "یادگیری", "Learning", "درس‌های پنج‌دقیقه‌ای و کتاب", "Five-minute lessons and books", "learn"),
         ("iran.html", "شناخت ایران", "Know Iran", "حوزه‌ها، شرکت‌ها و داده", "Areas, companies and data", "iran"),
         ("guides.html" if GUIDES_PUBLIC else "navigator.html", "راهنماهای کاربردی", "Practical guides",
          "کارهای زندگی و کسب‌وکار" if GUIDES_PUBLIC else "ثبت شرکت و مجوزها", "Everyday life and business" if GUIDES_PUBLIC else "Starting a business, licences", "guides"),
         ("automotive.html", "خودرو", "Cars", "صنعت، بازار و حمل‌ونقل", "Industry, market and transport", "auto"),
         ("#living", "هزینه‌ی زندگی", "Cost of living", "ارز، طلا و کالاهای اساسی", "Currency, gold and staples", "prices")]


def quick():
    cells = "".join(f'<a class="fp-q" href="{h}"><span class="fp-q-i">{_svg(k)}</span><span><b>{t(fa, en)}</b><small>{t(sfa, sen)}</small></span></a>'
                    for h, fa, en, sfa, sen, k in QUICK)
    return f'<nav class="fp-quick" aria-label="دسترسی سریع" data-en-label="Quick access">{cells}</nav>'


GOODS = [("گوشت قرمز", "Red meat", "M3.5 13.5c0-4.6 4.2-8.5 9.5-8.5 4.3 0 7.5 2.7 7.5 6.3 0 4.7-4.7 8.2-10.5 8.2-3.9 0-6.5-2.4-6.5-6z M7.6 13.2a2 2 0 1 0 4 0a2 2 0 1 0-4 0 M14.2 8.4c1.8.5 3 1.8 3.3 3.4"),
         ("مرغ", "Chicken", "M15.5 3.5a5 5 0 0 1 2 8.2l-4.3 4.3-1.4-1.4-3.6 3.6a1.8 1.8 0 1 1-2.6-2.6l-1-1a1.8 1.8 0 1 1 2.6-2.6l3.6-3.6-1.4-1.4 4.3-4.3a5 5 0 0 1 1.8-.2z"),
         ("برنج", "Rice", "M3.5 11h17a8.5 8.5 0 0 1-17 0z M7 8.5l.8-1.6M10 7.5l.4-1.8M14 7.5l-.4-1.8M17 8.5l-.8-1.6 M6 20h12"),
         ("چای", "Tea", "M6.5 8h9l-1.2 11a1.5 1.5 0 0 1-1.5 1.3H9.2a1.5 1.5 0 0 1-1.5-1.3z M15.5 10.5h1.5a2 2 0 0 1 0 4h-1.9 M7 12h8 M9 3.5c0 1 1 1.2 1 2.2M12.5 3.5c0 1 1 1.2 1 2.2"),
         ("روغن خوراکی", "Cooking oil", "M10 2.5h4v2.5l2.2 3.2V20a1.5 1.5 0 0 1-1.5 1.5H9.3A1.5 1.5 0 0 1 7.8 20V8.2L10 5z M7.8 12.5h8.4 M12 15.2c-1.1 1.5-1.1 2.8 0 3.3 1.1-.5 1.1-1.8 0-3.3z")]


def living():
    """Cost of living: household staples on their own (they wait for an official or licensed source), and,
    apart from them, the currency and gold figures the site already has."""
    m = json.loads((ROOT / "market" / "latest.json").read_text(encoding="utf-8"))["iran"]

    def real(key, fa, en, div=1, unit_fa="تومان", unit_en="toman", fmt="{:,.0f}"):
        v = m[key]["value_toman"] / div
        return (f'<div class="lv-c"><span class="lv-l">{t(fa, en)}</span><b>{t(fa_num(fmt.format(v)), fmt.format(v))}</b>'
                f'<span class="lv-u">{t(unit_fa, unit_en)}</span></div>')
    reals = (real("usd", "دلار", "US dollar") + real("gold18_gram", "طلای ۱۸ عیار، گرم", "18k gold, gram", 1e6, "میلیون تومان", "M toman", "{:.2f}")
             + real("coin_emami", "سکه‌ی امامی", "Emami coin", 1e6, "میلیون تومان", "M toman", "{:.1f}"))
    # staple tiles stay off the homepage until a licensed source exists (manager, 4 Dec 2026, Issue #11): no empty cards
    goods = "".join(f'<div class="lv-g"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="{d}" fill="none" stroke="currentColor" stroke-width="1.6" '
                    f'stroke-linecap="round" stroke-linejoin="round"/></svg><b>{t(fa, en)}</b>'
                    f'<span>{t("داده‌ی معتبر هنوز ثبت نشده", "No verified data yet")}</span></div>' for fa, en, d in GOODS)
    return f"""
    <section class="fp-sec fp-living dm-sec" id="living">
      {head("هزینه‌ی زندگی", "Cost of living", "prices.html")}
      <p class="lv-sub">{t("ارز و طلا", "Currency and gold")}</p>
      <div class="lv-real">{reals}</div>
    </section>"""


GUIDE_ICONS = {"property": "M4 11 12 4l8 7M6 10v10h12V10 M10 20v-5h4v5", "vehicles": PANEL_ICONS["auto"],
               "legal": "M12 3v18M5 7h14M7 7l-3 7a3 3 0 0 0 6 0zM17 7l-3 7a3 3 0 0 0 6 0z M8 21h8",
               "banking": "M3 9 12 4l9 5M5 10v8M9 10v8M15 10v8M19 10v8M3 20h18",
               "business": PANEL_ICONS["companies"], "emergency": "M12 4 2.8 20h18.4z M12 10v4M12 17h.01"}


def guides_band():
    if not GUIDES_PUBLIC:
        # until the guides are verified (claude/guides-status.md): only what is already published
        return f"""
    <section class="fp-sec fp-guides dm-sec" id="guides">
      {head("راهنماهای کاربردی", "Practical guides", "navigator.html")}
      <div class="gb-in">
        <a class="gb-main" href="navigator.html"><b>{t("ثبت شرکت و مجوزها", "Starting a business and licences")}</b>
          <span>{t("کدام نهاد، کدام مجوز، از کجا شروع کنم", "Which body, which licence, where to start")}</span></a>
        <a class="gb-main" href="companies.html"><b>{t("بانک شرکت‌ها", "Company bank")}</b>
          <span>{t("پرونده‌ی شرکت‌های ایرانی با منبع", "Records of Iranian companies, with sources")}</span></a>
      </div>
    </section>"""
    cats = json.loads((ROOT / "data" / "guides" / "categories.json").read_text(encoding="utf-8"))
    main = [c for c in cats if c["slug"] in GUIDE_ICONS and (ROOT / f'guides-{c["slug"]}.html').exists()][:6]
    rows = "".join(f'<a class="gb-cat" href="guides-{c["slug"]}.html"><span class="gb-ic">{_svg_d(GUIDE_ICONS[c["slug"]])}</span><b>{t(c["fa"], c["en"])}</b></a>' for c in main)
    return f"""
    <section class="fp-sec fp-guides dm-sec" id="guides">
      {head("راهنماهای کاربردی", "Practical guides", "guides.html")}
      <div class="gb-in">
        <a class="gb-urgent" href="guides-emergency.html"><b>{t("اتفاقی افتاده؛ چه کار کنم؟", "Something happened: what do I do?")}</b>
          <span>{t("تصادف، سرقت، کلاهبرداری و حادثه؛ قدم‌به‌قدم", "Accidents, theft, fraud and emergencies, step by step")}</span></a>
        <div class="gb-cats">{rows}</div>
        <a class="gb-all" href="guides.html">{t("همه‌ی بخش‌های راهنما", "All guide sections")}<i aria-hidden="true"></i></a>
      </div>
    </section>"""


def _svg_d(d):
    return f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="{d}" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def auto_band(items):
    by = {x["u"]: x for x in items}
    mine = [by[u] for u in AUTO_STORIES if u in by]
    if len(mine) < 3:
        return ""
    return f"""
    <section class="fp-sec fp-desk fp-auto dm-sec" id="auto">
      {head("خودرو و حمل‌ونقل", "Cars and transport", "automotive.html")}
      <div class="fp-three">{''.join(card(x) for x in mine)}</div>
    </section>"""


def automotive(items):
    """The cars hub, in the categories a reader recognises (Iranian-built, imported, and classic once it has a report),
    with rules and market running across them. Only published reports: no "coming soon" (manager, 24 Dec 2026)."""
    by = {x["u"]: x for x in items}

    cats = ""
    for key, fa, en, dfa, den, slugs, links in AUTO_CATS:
        mine = [by[u] for u in slugs if u in by]
        if not mine:   # a category opens with its first report (manager, 24 Dec 2026: nothing without content on the site)
            continue
        inner = f'<div class="fp-three">{"".join(card(x) for x in mine)}</div>'
        extra = "".join(f'<a href="{h}"><b>{t(a, b)}</b></a>' for h, a, b in links)
        extra = f'<div class="au-links au-more">{extra}</div>' if extra else ""
        cats += f"""
    <section class="fp-sec au-cat dm-sec" id="{key}">
      <div class="fp-head"><h2>{t(fa, en)}</h2></div>
      <p class="au-note">{t(dfa, den)}</p>
      {inner}{extra}
    </section>"""

    body = f"""
    <section class="hub-hero" style="--dk:#C44B27">
      <h1>{t("خودرو", "Cars")}</h1>
      <p>{t("در دیتومان خودرو را از دریچهٔ اقتصاد می‌بینیم. ظرفیت کارخانه‌ها را در کنار تولید واقعی می‌سنجیم، جایگاه صنعت ایران را در بازار جهانی دنبال می‌کنیم و می‌پرسیم فناوری‌های تازه، از خودروهای برقی تا سامانه‌های ایمنی، چه تغییری در صنعت و زندگی ما ایجاد می‌کنند.",
            "Ditoman looks at cars through the lens of economics. We compare factory capacity with actual output, follow Iran’s place in the global auto industry and examine how new technology, from electric cars to safety systems, is changing the industry and everyday life.")}</p>
      <p>{t("در زندگی روزمره، خودرو هم وسیلهٔ رفت‌وآمد است، هم بخشی از دارایی خانواده و گاهی ابزار کار. هزینهٔ تعمیر یک تاکسی می‌تواند درآمد راننده و دسترسی مسافر به حمل‌ونقل را تغییر دهد. از همین زاویه به فرهنگ خرید و فروش و اثر تصمیم‌های خانوادگی بر بازار می‌پردازیم. قیمت‌های به‌روز را هرجا دادهٔ معتبر داشته باشیم، با منبع و تاریخ منتشر می‌کنیم.",
            "A car can get a family around, hold part of its savings or help someone earn a living. The cost of repairing a taxi can affect both a driver’s income and passengers’ access to transport. We look at how people buy and sell cars and how household decisions shape the market. When reliable current prices are available, we publish them with the source and date.")}</p>
    </section>{cats}
    <section class="fp-sec au-rules dm-sec" id="rules"><div class="fp-head"><h2>{t("قوانین و تعرفه", "Rules and tariffs")}</h2></div>
      <p class="au-note">{t("هر مورد با تاریخ می‌آید، و روشن می‌کنیم که نقل‌قول مقام است یا متن مصوبه. متن رسمی فارسی ملاک است.",
                           "Each item carries its date, and we say whether it is an official's statement or the text of a resolution. The official Persian text governs.")}</p>
      <div class="au-links">
        <a href="tariff-hybrid-customs-iran-2026.html"><b>{t("طبقه‌بندی هیبریدها و ترخیص", "Hybrid classification and clearance")}</b>
          <span>{t("بخشنامه‌ی گمرک، ۲۲ آذر ۱۴۰۵؛ هفت گام از خرید خارجی تا ترخیص", "The customs circular of 13 December 2026; seven steps from purchase abroad to release")}</span></a>
        <a href="iran-free-zone-car-imports-1405.html"><b>{t("واردات خودرو به مناطق آزاد", "Car imports to the free zones")}</b>
          <span>{t("توقف، بازگشایی و توقف دوباره؛ اثر آن بر قیمت و چهار سؤال پیش از پرداخت", "Pause, reopening and pause again; the effect on prices, and four questions before you pay")}</span></a>
      </div></section>
    <section class="fp-sec au-rules dm-sec" id="market"><div class="fp-head"><h2>{t("بازار", "The market")}</h2></div>
      <p class="au-note">{t("دیتومان جدول قیمت روزانه منتشر نمی‌کند، چون منبع داده‌ی رسمی یا دارای مجوز برای قیمت لحظه‌ای ندارد. به‌جایش توضیح می‌دهد بازار چرا حرکت می‌کند.",
                           "Ditoman does not publish a daily price table, because it has no official or licensed source for live prices. It explains why the market moves instead.")}</p>
      <div class="au-links">
        <a href="prices.html"><b>{t("قیمت ارز و طلا", "Currency and gold prices")}</b>
          <span>{t("برای سنجیدن قیمت خودرو در برابر تورم و ارز", "To weigh car prices against inflation and the currency")}</span></a>
        <a href="iran-transport.html"><b>{t("حمل‌ونقل، راه و بندر", "Transport, roads and ports")}</b>
          <span>{t("حوزه‌ی حمل‌ونقل در ایران نویگیتر", "The transport area of Iran Navigator")}</span></a>
      </div></section>"""
    return shell("automotive.html", "خودرو | دیتومان", "Cars | Ditoman",
                 "خودرو در دیتومان: ایرانی و وارداتی، قوانین واردات و تحلیل بازار، با منبع و تاریخ.", body, active="auto",
                 desc_en="Cars on Ditoman: Iranian-built and imported, import rules and market analysis, with sources and dates.")


# ---------- housing, building and architecture (12 Dec 2026, manager's request) ----------
# The home is most Iranian families' main asset and their hedge against inflation; building pulls in dozens of
# industries; architecture shapes the cities people live in. Only pages the site already has; it grows with reports.
HOUSING_CATS = [   # in the order a building lives: designed, built as a landmark or a project, built by an industry, lived in
    ("architecture", "معماری و طراحی", "Architecture and design",
     "بُعد هنری ساختمان: معماران، سبک‌ها و معماری ایرانی؛ از تخت جمشید تا بناهای امروز. طرحی که بعد ساخته می‌شود و شهر را شکل می‌دهد",
     "The art of building: architects, styles and Iranian architecture, from Persepolis to today. The design that is then built and shapes the city",
     ["oldest-cities.html"],
     [("iran-unesco.html", "آثار جهانی ایران", "Iran's World Heritage sites"),
      ("artwork-w305-persepolis-apadana-reliefs.html", "پلکان آپادانا، تخت جمشید", "The Apadana staircase, Persepolis"),
      ("artist-a127-zaha-hadid.html", "زاها حدید", "Zaha Hadid"), ("artist-a130-tadao-ando.html", "تادائو آندو", "Tadao Ando"),
      ("artist-a128-norman-foster.html", "نورمن فاستر", "Norman Foster"), ("artist-a142-alvaro-siza.html", "آلوارو سیزا", "Álvaro Siza")]),
    ("projects", "بناها و پروژه‌ها", "Buildings and projects",
     "ساختمان‌های شاخص و یونیک، و پروژه‌های مسکونی و تجاری، از برج و مرکز خرید تا بنایی که نماد یک شهر شد: چه کسی طراحی کرد، چه کسی ساخت و چه اثری گذاشت",
     "Landmark and one-of-a-kind buildings, and residential and commercial projects, from towers and shopping centres to buildings that became a city's symbol: who designed them, who built them and what they changed",
     ["azadi-milad-towers-tehran.html"],
     [("iran-mall-tehran.html", "ایران‌مال، تهران", "Iran Mall, Tehran"), ("bolour-tower-tabriz.html", "برج بلور تبریز", "Bolour Tower, Tabriz"),
      ("armitaj-golshan-mashhad.html", "برج آرمیتاژ گلشن، مشهد", "Armitaj Golshan Tower, Mashhad"),
      ("arg-e-tajrish-mall-tehran.html", "مرکز خرید ارگ تجریش", "Arg-e Tajrish shopping centre"),
      ("artwork-w289-church-of-the-light.html", "کلیسای نور، اوساکا", "Church of the Light, Osaka"),
      ("artwork-w287-reichstag-dome.html", "گنبد رایشستاگ، برلین", "Reichstag dome, Berlin"),
      ("artwork-w282-london-aquatics-centre.html", "مرکز ورزش‌های آبی لندن", "London Aquatics Centre"),
      ("markets-atlas.html", "اطلس بازارها و مراکز خرید", "Atlas of markets and shopping centres")]),
    ("build", "ساخت‌وساز و صنعت ساختمان", "Construction and the building industry",
     "از پی تا نما: سازندگان، مصالح، فولاد و سیمان، و صنعتی که ده‌ها صنعت دیگر را با خود می‌کشد",
     "From foundations to facades: builders, materials, steel and cement, and an industry that pulls dozens of others with it",
     ["iran-built.html"],
     [("iran-industry.html", "صنعت ایران و شرکت‌های بورسی", "Iran's industry and listed companies"),
      ("mobarakeh-steel.html", "فولاد مبارکه", "Mobarakeh Steel"), ("companies.html", "بانک شرکت‌ها", "Company bank")]),
    ("market", "بازار مسکن و اقتصاد خانه", "The housing market and the household",
     "جایی که ساختمان خانه می‌شود: سرپناه و بزرگ‌ترین دارایی بیشتر خانواده‌ها؛ قیمت، اجاره، وام و سنجیدن ملک در برابر تورم",
     "Where a building becomes a home: shelter and most families' largest asset; prices, rent, mortgages and property measured against inflation",
     ["berlin-housing-rents-150000.html", "rent-or-buy-home-iran.html", "iran-housing-paradox-stagflation-1405.html", "uk-housing-affordability-25-year-low.html", "real-profit-toman-dollar-gold.html", "household-economy.html",
      "dubai-abu-dhabi-capital-security-mirage.html", "lesson43.html"],
     [("bank-maskan.html", "بانک مسکن", "Bank Maskan")]
     + ([("guides-property.html", "راهنمای املاک و مسکن", "Property and housing guide")] if GUIDES_PUBLIC else [])
     + [("prices.html", "قیمت ارز و طلا", "Currency and gold prices")]),
]


def dm_lead(x):
    """A lead item: its picture beside the title and the first line of the report (section-divider brief, 12 Dec 2026)."""
    desc = f'<span class="dm-d">{t(esc(x["d"]), "")}</span>' if x.get("d") else ""
    return (f'<a class="dm-lead" href="{esc(x["u"])}"><span class="dm-ph">{cover(x)}</span>'
            f'<span class="dm-tx"><span class="dm-k">{t(esc(x.get("c", "")), esc(x.get("ce", "")))}</span>'
            f'<b>{t(esc(x["f"]), esc(x["t"]))}</b>{desc}</span></a>')


def dm_list(links):
    return '<ul class="dm-list">' + "".join(f'<li><a href="{h}">{t(a, b)}</a></li>' for h, a, b in links) + "</ul>"


def dm_group(key, title, intro, stories, links, side=("مرتبط", "Related")):
    """One group of a hub under the section divider: a lone report with its related list beside it, several reports as
    cards with the links under them, or the links alone in two columns. An empty group is not drawn."""
    links = [l for l in links if (ROOT / l[0].split("#")[0]).exists()]
    if not stories and not links:
        return ""
    if len(stories) == 1:
        aside = (f'<div class="dm-side"><p class="dm-sh">{t(*side)}</p>{dm_list(links)}</div>' if links else "")
        inner = f'<div class="dm-feat{"" if links else " dm-solo"}">{dm_lead(stories[0])}{aside}</div>'
    else:
        inner = (f'<div class="fp-three">{"".join(card(x) for x in stories)}</div>' if stories else "")
        inner += f'<div class="dm-links">{dm_list(links)}</div>' if links else ""
    note = f'<p class="au-note">{t(*intro)}</p>' if intro else ""
    return f"""
    <section class="fp-sec au-cat dm-sec" id="{key}">
      <div class="fp-head"><h2>{t(*title)}</h2></div>
      {note}
      {inner}
    </section>"""


def dm_jump(groups):
    """The page's own groups as a jump list: a row on wide screens, a list that opens without JavaScript on mobile."""
    if len(groups) < 4:
        return ""
    items = "".join(f'<li><a href="#{k}">{t(fa, en)}</a></li>' for k, fa, en in groups)
    return (f'<nav class="dm-jump" aria-label="بخش‌های این صفحه" data-en-label="On this page"><ul class="dm-jump-row">{items}</ul>'
            f'<details class="dm-jump-m"><summary>{t("بخش‌های این صفحه", "On this page")}</summary><ul>{items}</ul></details></nav>')


HOUSING_SIDE = {"architecture": ("معماران و بناها", "Architects and buildings"), "build": ("صنعت و شرکت‌ها", "Industry and companies")}


def housing(items):
    """The architecture, building and housing hub, in the order a building lives. Only what the site already has."""
    by = {x["u"]: x for x in items}
    cats, jump = "", []
    for key, fa, en, dfa, den, slugs, links in HOUSING_CATS:
        g = dm_group(key, (fa, en), (dfa, den), [by[u] for u in slugs if u in by], links, HOUSING_SIDE.get(key, ("مرتبط", "Related")))
        if g:
            cats += g
            jump.append((key, fa, en))
    body = f"""
    <section class="hub-hero" style="--dk:#3E7CB1">
      <h1>{t("معماری، ساختمان و مسکن", "Architecture, building and housing")}</h1>
      <p>{t("هر ساختمان یک مسیر را طی می‌کند: طراحی می‌شود، ساخته می‌شود و در آن زندگی یا کار می‌کنیم. این بخش همین مسیر را دنبال می‌کند؛ از هنر معماری و بناهای شاخص، تا صنعت ساختمان و پروژه‌های مسکونی و تجاری، تا خانه‌ای که بخش بزرگی از زندگی و دارایی ما در آن است.",
            "Every building follows one path: it is designed, it is built, and we live or work in it. This section follows that path, from the art of architecture and landmark buildings, through the building industry and residential and commercial projects, to the home that holds much of our lives and savings.")}</p>
      <p>{t("برای بیشتر خانواده‌های ایرانی خانه فقط سرپناه نیست؛ بزرگ‌ترین دارایی و پناهگاه پس‌انداز در برابر تورم است. اجاره، وام، خرید و فروش و حتی محله‌ای که در آن زندگی می‌کنیم، بخش بزرگی از تصمیم‌های اقتصادی هر خانواده را می‌سازد.",
            "For most Iranian families a home is more than shelter: it is their largest asset and the place savings go to escape inflation. Rent, mortgages, buying and selling, even the neighbourhood we live in, shape much of every household's economic life.")}</p>
      <p>{t("ساخت‌وساز هم یکی از بزرگ‌ترین بخش‌های اقتصاد است و ده‌ها صنعت، از فولاد و سیمان تا کاشی و لوازم خانگی، را با خود حرکت می‌دهد. هر عدد با منبع و تاریخ می‌آید.",
            "Construction is also one of the largest parts of the economy, and it moves dozens of industries with it, from steel and cement to tiles and home appliances. Every figure comes with its source and date.")}</p>
      {dm_jump(jump)}
    </section>{cats}"""
    return shell("housing.html", "معماری، ساختمان و مسکن | دیتومان", "Architecture, building and housing | Ditoman",
                 "معماری، ساختمان و مسکن در دیتومان: هنر معماری، بناها و پروژه‌های مسکونی و تجاری، صنعت ساختمان و بازار مسکن، با منبع و تاریخ.", body, active="housing",
                 desc_en="Architecture, building and housing on Ditoman: the art of architecture, landmark, residential and commercial buildings, the building industry and the housing market, with sources and dates.")


# ---------- small topic hubs (3 Dec 2026): only reports and pages the site already has; they grow as reports are added ----------
TOPICS = {
    "culture": {"href": "culture.html", "fa": "هنر، فرهنگ و میراث", "en": "Arts, culture and heritage", "color": "#7B4DFF",
                "sub": ("شهرها، میراث جهانی، هنر و اقتصاد فرهنگ؛ با داده و منبع.", "Cities, world heritage, art and the economy of culture, with data and sources."),
                "stories": ["tehran-auction-art-market-2026.html", "oldest-cities.html", "toys-kidults.html"],
                "links": [("iran-unesco.html", "آثار جهانی ایران", "Iran's World Heritage sites", "میراث ثبت‌شده در یونسکو", "Sites inscribed by UNESCO"),
                          ("iran-tourism.html", "گردشگری و فرهنگ", "Tourism and culture", "حوزه‌ی فرهنگ در ایران نویگیتر", "The culture area of Iran Navigator"),
                          ("book-the-story-of-art.html", "خلاصه کتاب «داستان هنر»", "Book summary: The Story of Art", "گامبریچ، در کتابخانه‌ی دیتومان", "Gombrich, in the Ditoman library")]},
    "health": {"href": "health.html", "fa": "سلامت و پزشکی", "en": "Health and medicine", "color": "#0B8F88",
               "sub": ("دارو، تجهیزات پزشکی و دانش سلامت؛ دستاوردهای مستند، نه توصیه‌ی درمانی.", "Medicines, medical technology and health science: documented achievements, not medical advice."),
               "stories": ["mers-china-early-detection-2026.html", "iran-medicine-currency-1405.html", "walking-economy-iran-inactivity-cost.html", "push-ups-at-98-never-too-late.html", "healthy-years-eighty.html", "iran-everyday-habits-public-health.html", "pylon-sports-assessment.html", "savor-carbon-butter.html", "cinnagen.html", "sina-surgical-robot.html", "arak-biodegradable-bone-implant.html", "ai-drug-design-tencent-nature.html",
                           "weight-loss-drugs-economy-glp1.html", "brain-computer-interface-mental-privacy.html"],
               "links": []},
}


# ---------- fact check (24 Dec 2026, manager: a page with content or no page): the desk's published checks, then the
# seven questions a reader can use. It grows by itself: every report filed under the fact-check desk is listed here.
CHECK_STEPS = [
    ("منبع اولیه", "Original source", "خبر از کجا آمده و آیا سند آن را می‌توان دید؟", "Where did the news come from, and can its document be seen?"),
    ("مالک رسانه", "Who owns the outlet", "مالک، منابع مالی و حق رأی رسانه چگونه تعریف شده است؟", "How are its owner, funding and voting rights defined?"),
    ("دو منبع مستقل", "Two independent sources", "آیا دو منبع مستقل واقعاً آن را تأیید کرده‌اند، یا همه از یک خبرگزاری نقل می‌کنند؟", "Have two independent sources really confirmed it, or do they all repeat one wire report?"),
    ("تاریخ، مکان و زمینه", "Date, place and context", "آیا تاریخ و مکان درست است و خبر در زمینه‌ی خودش آمده است؟", "Are the date and place right, and is the news told in its own context?"),
    ("تصویر و ویدئو", "Picture and video", "آیا قدیمی، دستکاری‌شده یا خارج از زمینه است؟", "Is it old, altered or out of context?"),
    ("واقعیت یا نظر", "Fact or opinion", "آیا درباره‌ی واقعیتی قابل‌بررسی است، یا نظر، پیش‌بینی و تبلیغ؟", "Is it about a fact that can be checked, or an opinion, a forecast or advertising?"),
    ("شاهد خلاف", "Evidence against", "چه شواهدی می‌تواند ادعا را نقض کند؟", "What evidence could prove the claim wrong?"),
]


def factcheck(items):
    d = DESKS["check"]
    cards = "".join(card(x) for x in items if x["desk"] == "check")
    steps = "".join(f"<li><b>{t(a, b)}</b><span>{t(q, qe)}</span></li>" for a, b, q, qe in CHECK_STEPS)
    body = f"""
    <section class="hub-hero" style="--dk:{d['color']}">
      <h1>{t(d['fa'], "Fact check")}</h1>
      <p>{t(d['sub']['fa'], d['sub']['en'])}</p>
    </section>
    <section class="fp-sec dm-sec" id="reports"><div class="fp-head"><h2>{t("گزارش‌ها", "Reports")}</h2></div><section class="hub-grid">{cards}</section></section>
    <section class="fp-sec au-plan dm-sec" id="how"><div class="fp-head"><h2>{t("چگونه یک ادعا را بررسی کنیم؟", "How to check a claim")}</h2></div>
      <ul>{steps}</ul></section>
    <section class="fp-sec dm-sec" id="more"><div class="fp-head"><h2>{t("بیشتر", "More")}</h2></div>
      <div class="au-links">
        <a href="editorial.html"><b>{t("خط‌مشی تحریریه", "Editorial policy")}</b>
          <span>{t("هر عدد منبع دارد و اشتباه اصلاح می‌شود", "Every number has a source, and mistakes are corrected")}</span></a>
        <a href="https://toolbox.google.com/factcheck/explorer" target="_blank" rel="noopener noreferrer"><b translate="no">Google Fact Check Explorer</b>
          <span>{t("جست‌وجو در راستی‌آزمایی‌های جهان؛ نبودن نتیجه به معنی درست یا نادرست بودن خبر نیست", "Search checks published around the world; no result does not mean a claim is true or false")}</span></a>
      </div></section>"""
    return shell(d["href"], "راستی‌آزمایی خبرها و ادعاها با منبع | دیتومان", "Fact checks: claims and news tested against sources | Ditoman",
                 d["sub"]["fa"], body, active="check", desc_en=d["sub"]["en"])


def topic_hub(key, items):
    d = TOPICS[key]
    by = {x["u"]: x for x in items}
    stories = [by[u] for u in d["stories"] if u in by]
    links = "".join(f'<a href="{h}"><b>{t(fa, en)}</b><span>{t(sfa, sen)}</span></a>' for h, fa, en, sfa, sen in d["links"] if (ROOT / h).exists())
    note = (f'<p class="au-note">{t("این مطلب جای مشاوره‌ی پزشکی را نمی‌گیرد.", "This is not medical advice.")}</p>' if key == "health" else "")
    entries = ""
    if key == "culture":   # the encyclopedia's eight doors (Art & Culture Encyclopedia, phase 1, 5 Dec 2026)
        try:
            secs = json.loads((ROOT / "data" / "art-culture" / "taxonomy.json").read_text(encoding="utf-8"))["sections"]
        except (FileNotFoundError, ValueError, KeyError):
            secs = []
        live = [x for x in secs if (ROOT / x["href"].split("?")[0].split("#")[0]).exists()]
        if live:
            tiles = "".join(f'<a href="{x["href"]}"><b>{t(x["title"]["fa"], x["title"]["en"])}</b><span>{t(x["text"]["fa"], x["text"]["en"])}</span></a>' for x in live)
            entries = (f'<section class="fp-sec dm-sec" id="encyclopedia"><div class="fp-head"><h2>{t("دانشنامه‌ی هنر و فرهنگ", "Art and culture encyclopedia")}</h2></div>'
                       f'<section class="au-links">{tiles}</section></section>')
    body = f"""
    <section class="hub-hero" style="--dk:{d['color']}">
      <h1>{t(d['fa'], d['en'])}</h1>
      <p>{t(*d['sub'])}</p>
    </section>{entries}
    <section class="fp-sec dm-sec" id="reports"><div class="fp-head"><h2>{t("گزارش‌ها", "Reports")}</h2></div>{note}<section class="hub-grid">{''.join(card(x) for x in stories)}</section></section>
    {f'<section class="fp-sec au-links">{links}</section>' if links else ''}"""
    return shell(d["href"], f"{d['fa']} | دیتومان", f"{d['en']} | Ditoman", d["sub"][0], body, active=key, desc_en=d["sub"][1])


def housing_col(items):
    """Architecture, building and housing: one more column of headlines beside health and culture (same column design)."""
    want = {u for c in HOUSING_CATS for u in c[5]}
    rows = "".join(headline(x) for x in [x for x in items if x["u"] in want][:3])
    if not rows:
        return ""
    return (f'<div class="tb-col dm-sec">{head("معماری، ساختمان و مسکن", "Architecture, building and housing", "housing.html")}'
            f'<div class="tb-list">{rows}</div></div>')


def topics_band(items):
    """Life and culture (home page part 8): architecture and housing, health and medicine, arts and culture,
    short columns of headlines in the order the manager set (17 Dec 2026)."""
    by = {x["u"]: x for x in items}
    cols = [housing_col(items)]
    for key in ("health", "culture"):
        d = TOPICS[key]
        rows = "".join(headline(by[u]) for u in d["stories"][:3] if u in by)
        if rows:
            cols.append(f'<div class="tb-col dm-sec">{head(d["fa"], d["en"], d["href"])}<div class="tb-list">{rows}</div></div>')
    cols = [c for c in cols if c]
    if not cols:
        return ""
    return f'<section class="fp-sec fp-topics{" tb-3" if len(cols) == 3 else ""}">{"".join(cols)}</section>'


HOME_CSS = """
/* ---------- home page polish (manager, 17 Dec 2026, part ج; after Ditoman-Home-Full-Preview.pdf) ----------
   Only on the home page (shell(extra_css=...)), after theme.css. Colours, fonts, logo and the ten parts are unchanged. */
/* 2. news cards without a white box: picture, title, date and a line under it. The boxes of cost of living,
   bourse and calendar, guides, the market of the day, today's learning and TMN stay. */
body:not(#_) main.fp :is(#latest, #markets, #lights, #technology, #auto) .fp-card {
  background: none; border: 0; border-radius: 0; box-shadow: none; transform: none;
  border-bottom: 1px solid var(--line, #e2d5c5); overflow: visible; }
body:not(#_) main.fp :is(#latest, #markets, #lights, #technology, #auto) .fp-card .fp-body { padding: 12px 0 14px; gap: 6px; }
body:not(#_) main.fp :is(#latest, #markets, #lights, #technology, #auto) .fp-card .fp-img { border-radius: 2px; }
body:not(#_) main.fp :is(#latest, #markets, #lights, #technology, #auto) .fp-card:hover .fp-t {
  text-decoration: underline; text-decoration-color: #FFD000; text-decoration-thickness: 2px; text-underline-offset: 5px; }
/* 3. the category label only in Latest and in the lead with the editors' picks */
body:not(#_) main.fp .fp-sec:not(#latest) .fp-pill { display: none; }
/* 4. the kind of picture moves from the photo to the date line */
body:not(#_) main.fp .fp-kind { display: none; }
body:not(#_) main.fp .fp-pk { white-space: nowrap; }
body:not(#_) main.fp .fp-pk::before { content: "·"; margin-inline: 6px; }
body:not(#_) main.fp .fp-wide-body .fp-meta { margin-top: -4px; }
/* 6. one frame for the pictures of a row (3:2): a photo fills it around its focus point, a designed cover is shown whole */
body:not(#_) main.fp :is(.fp-three, .fp-four, .fp-track, .fp-split) .fp-card .fp-img { aspect-ratio: 3 / 2; }
body:not(#_) main.fp :is(.fp-three, .fp-four, .fp-track, .fp-split) .fp-card .fp-img img { width: 100%; height: 100% !important; object-fit: contain; }
body:not(#_) main.fp :is(.fp-three, .fp-four, .fp-track, .fp-split) .fp-card .fp-img img.ph { object-fit: cover; }
body:not(#_) main.fp :is(.fp-three, .fp-four) { align-items: start; }
/* 5. the same space between all sections; title, saffron line and "See all" on one line */
body:not(#_) main.fp > :is(.dm-sec, .fp-pair, .fp-banner, .fp-topics, .fp-sec) { margin-top: 56px; }
body:not(#_) main.fp > .ld:first-child { margin-top: 28px; margin-bottom: 0; }
body:not(#_) main.fp > .fp-banner { margin-bottom: 0; }
body:not(#_) main.fp > .fp-quick { margin-top: 14px; margin-bottom: 0; }
body:not(#_) main.fp > .fp-sec + .fp-sec:not(.dm-sec) { margin-top: 56px; }
body:not(#_) main.fp .dm-sec > .fp-head { align-items: center; min-height: 42px; margin-bottom: 18px; }
body:not(#_) main.fp .dm-sec > .fp-head h2 { margin: 0; }
body:not(#_) main.fp .dm-sec > .fp-head .fp-more { align-self: center; white-space: nowrap; }
@media (max-width: 960px) {
  body:not(#_) main.fp :is(#technology, #auto) .fp-three .fp-card,
  body:not(#_) main.fp #lights .fp-four .fp-card { display: grid; grid-template-columns: 112px minmax(0, 1fr); gap: 14px; align-items: start; padding: 14px 0; }
  body:not(#_) main.fp #lights .fp-four { grid-template-columns: minmax(0, 1fr); gap: 0; }
  body:not(#_) main.fp :is(#technology, #auto) .fp-three { gap: 0; }
  body:not(#_) main.fp :is(#technology, #auto, #lights) :is(.fp-three, .fp-four) .fp-card .fp-img { aspect-ratio: 1 / 1; }
  body:not(#_) main.fp :is(#technology, #auto, #lights) :is(.fp-three, .fp-four) .fp-card .fp-body { padding: 0; }
  body:not(#_) main.fp > :is(.dm-sec, .fp-pair, .fp-banner, .fp-topics, .fp-sec) { margin-top: 40px; }
  body:not(#_) main.fp > .fp-sec + .fp-sec:not(.dm-sec) { margin-top: 40px; }
}
"""


# ---------- the home page order (manager, 17 Dec 2026; locked until 31 Mar 2027): ten parts, top to bottom ----------
# 1 lead and editors' picks, 2 latest, 3 markets, 4 inside Iran, 5 the Tehran banner and quick paths, 6 Lights On,
# 7 science and technology, 8 life and culture, 9 learning and TMN, 10 the footer (nav_v2.py writes it). The first
# element of each part carries data-fs="N"; HOME_JS reports to analytics how far down each visitor came.
HOME_PARTS = ["lead", "latest", "markets", "inside-iran", "tehran", "lights-on", "science-tech", "life-culture", "learning", "footer"]


def part(n, block):
    """Mark the first tag of a block as the start of home page part n."""
    return re.sub(r"<(section|div|nav)\b", lambda m: f'<{m.group(1)} data-fs="{n}"', block, count=1) if block else ""


def market_tools():
    """Part 3: the stock exchange and the market calendar, in the same box as the practical guides."""
    return f"""
    <section class="fp-sec fp-guides dm-sec" id="market-tools">
      {head("بورس و تقویم بازار", "Bourse and calendar", "tools.html")}
      <div class="gb-in">
        <a class="gb-main" href="prices.html#profit"><b>{t("ترازوی دیتومان", "Ditoman Scale")}</b>
          <span>{t("سود معامله را با تغییر ارزش پول مقایسه کنید.", "Compare a trade’s gain with the change in the value of money.")}</span></a>
        <a class="gb-main" href="bourse.html"><b>{t("تالار بورس", "Stock exchange")}</b>
          <span>{t("بورس و فرابورس تهران؛ نمای بازار و جست‌وجوی شرکت‌های بورسی", "Tehran Stock Exchange and Fara Bourse: market view and a search of listed companies")}</span></a>
        <a class="gb-main" href="calendar.html"><b>{t("تقویم بازار", "Market calendar")}</b>
          <span>{t("رویدادهایی که بازار را تکان می‌دهند، با ساعت تهران", "The events that move markets, in Tehran time")}</span></a>
      </div>
    </section>"""


TEHRAN_TZ = datetime.timezone(datetime.timedelta(hours=3, minutes=30))   # no daylight saving


def atlas_pool():
    """Iranian markets of the atlas with a page, an English twin and a sourced photo, in a fixed order:
    [slug, image, name fa, name en, line fa, line en, photo credit]."""
    try:
        data = json.loads((ROOT / "data/iran/ditoman-markets-atlas-v3-2.json").read_text(encoding="utf-8"))["markets"]
        photos = json.loads((ROOT / "data/iran/markets-atlas-photos.json").read_text(encoding="utf-8"))
    except (FileNotFoundError, ValueError, KeyError):
        return []
    pool = []
    for m in sorted(data, key=lambda m: m["id"]):
        if m.get("scope") != "IR":   # Iranian markets only (manager, 17 Dec 2026)
            continue
        ph = photos.get(m["id"])
        img = f"img/markets-atlas/{m['id'].lower()}.webp"
        if not ph or not (ROOT / img).exists() or not all((ROOT / f"{m['slug_en']}{x}").exists() for x in (".html", ".en.html")):
            continue
        line_fa = "، ".join(x for x in (m.get("city"), m.get("country")) if x)
        if m.get("special_status"):
            line_fa += " · " + m["special_status"]
        line_en = ((m.get("seo") or {}).get("description_en") or "")[:110]
        pool.append([m["slug_en"], img, m["name_fa"], m["name_en"], line_fa[:110], line_en, f'{ph["author"]}, {ph["license"]}'])
    return pool


def market_day():
    """Part 4: «بازار روز», one Iranian market of the atlas a day (Tehran date), in the company-of-the-day card.
    The page is not rebuilt every day, so HOME_JS turns the card to the day's market when the date has moved on."""
    pool = atlas_pool()
    if not pool:
        return ""
    slug, img, fa, en, lfa, len_, cr = pool[datetime.datetime.now(TEHRAN_TZ).date().toordinal() % len(pool)]
    data = json.dumps(pool, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    return f"""
    <section class="fp-sec fp-guides dm-sec" id="market-day">
      {head("اطلس بازارها", "Markets atlas", "markets-atlas.html")}
      <a class="fp-comp" href="{slug}.html" data-md>
        <img src="{img}" alt="" loading="lazy" width="720" height="480" style="object-fit:cover" />
        <span class="fp-comp-b"><small>{t("بازار روز", "Market of the day")}</small>
        <b>{t(esc(fa), esc(en))}</b>
        <span>{t(esc(lfa), esc(len_))}</span></span>
      </a>
      <p class="gb-note" data-md-cr>{t("عکس:", "Photo:")} <span translate="no"><!--i18n:keep-->{esc(cr)}<!--/i18n:keep--></span></p>
      <script type="application/json" id="md-data">{data}</script>
    </section>"""


HOME_JS = """
<script>
(function () {
  var L = document.documentElement.lang === "en" ? "en" : "fa";
  /* «بازار روز»: the market of today's Tehran date, even when the page was built on an earlier day */
  try {
    var box = document.getElementById("md-data"), card = document.querySelector("[data-md]");
    if (box && card) {
      var pool = JSON.parse(box.textContent), d = new Date(Date.now() + 3.5 * 3600e3);
      var day = Math.floor(Date.UTC(d.getUTCFullYear(), d.getUTCMonth(), d.getUTCDate()) / 864e5) + 719163;
      var m = pool[day % pool.length];
      if (m && card.getAttribute("href").replace(/(\\.en)?\\.html$/, "") !== m[0]) {
        card.setAttribute("href", m[0] + (L === "en" ? ".en.html" : ".html"));
        card.querySelector("img").setAttribute("src", m[1]);
        var two = function (el, fa, en) { if (!el) return; var s = el.querySelectorAll(".i-fa, .i-en"); if (s.length === 2) { s[0].textContent = fa; s[1].textContent = en; } else { el.textContent = L === "en" ? en : fa; } };
        two(card.querySelector(".fp-comp-b > b"), m[2], m[3]);
        two(card.querySelector(".fp-comp-b > span"), m[4], m[5]);
        var cr = document.querySelector("[data-md-cr] [translate]"); if (cr) cr.textContent = m[6];
      }
    }
  } catch (e) {}
  /* scroll depth: each of the ten parts is reported once per visit when it comes into view (GA4 and GoatCounter) */
  var NAMES = __PARTS__;
  function depth() {
  var parts = [].slice.call(document.querySelectorAll("[data-fs]"));
  var foot = document.querySelector("footer.fo2") || document.querySelector("footer");
  if (foot) { foot.setAttribute("data-fs", "10"); parts.push(foot); }
  if (!("IntersectionObserver" in window) || !parts.length) return;
  var queue = [], done = {};
  function flush() {
    if (!window.goatcounter || !window.goatcounter.count) return false;
    while (queue.length) { var q = queue.shift(); try { window.goatcounter.count({ path: q, title: q, event: true }); } catch (e) {} }
    return true;
  }
  function report(n) {
    if (!n || done[n]) return; done[n] = 1;
    var name = ("0" + n).slice(-2) + "-" + NAMES[n - 1];
    try { if (window.gtag) window.gtag("event", "home_section", { section: name, section_index: n, page_lang: L }); } catch (e) {}
    queue.push("home-depth-" + L + "-" + name);
    if (!flush()) { var tries = 0, iv = setInterval(function () { if (flush() || ++tries > 30) clearInterval(iv); }, 1000); }
  }
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting) { report(+e.target.getAttribute("data-fs")); io.unobserve(e.target); } });
  }, { rootMargin: "0px 0px -15% 0px" });
  parts.forEach(function (el) { io.observe(el); });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", depth); else depth();   /* the footer comes after this script */
})();
</script>""".replace("__PARTS__", json.dumps(HOME_PARTS))


def front(items):
    global HOME
    HOME = True
    try:
        return _front(items)
    finally:
        HOME = False


# Keep the destination and the licence together. The images are resized WebP versions, cropped in CSS.
HOME_ACCESS = (
    ("lights-on", "lights-on.html", "laleh", 700, 453,
     ("چراغ روشن", "Lights On"), ("علم و صنعت ایران", "Science and industry"), ("ببینید", "Explore"),
     ("پتروشیمی لاله", "Laleh Petrochemical"), "Exirsanat", "https://commons.wikimedia.org/wiki/File:Lale2.jpg",
     "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0/"),
    ("iran-atlas", "companies.html", "tse", 390, 520,
     ("اطلس ایران", "Iran Atlas"), ("شرکت‌ها و صنایع ایران", "Firms and industries"), ("پیدا کنید", "Find companies"),
     ("ساختمان بورس تهران", "Tehran Stock Exchange"), "GTVM92",
     "https://commons.wikimedia.org/wiki/File:Tehran_Stock_Exchange_new_building_8261.jpg",
     "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0/"),
    ("ditoman-scale", "prices.html#profit", "calculator", 434, 520,
     ("ترازوی دیتومان", "Ditoman Scale"), ("محاسبهٔ سود واقعی", "Real trading gains"), ("حساب کنید", "Calculate"),
     ("ماشین‌حساب", "Calculator"), "striegel",
     "https://commons.wikimedia.org/wiki/File:Macro_of_keyboard_on_HP_50g_calculator_(21203862700).jpg",
     "CC BY 2.0", "https://creativecommons.org/licenses/by/2.0/"),
    ("learning", "learn.html", "iranmall", 700, 325,
     ("یادگیری", "Learning"), ("درس، کتاب و راهنما", "Books and lessons"), ("شروع کنید", "Start learning"),
     ("کتابخانهٔ ایران‌مال", "Iran Mall library"), "Akbar Nemati",
     "https://www.pexels.com/photo/interior-of-iran-mall-book-cafe-9212537/",
     "Pexels", "https://www.pexels.com/license/"),
)


def home_access(items, lead=None):
    """The four entries at the top. The line under a name is the day's own: newest report, company and book of the day (29 Dec 2026)."""
    cards, today = [], today_lines(items, lead)
    for key, href, image, width, height, title, caption, verb, *_ in HOME_ACCESS:
        if key in today:
            caption = tuple(esc(x) for x in today[key][1:3])
        cards.append(f'<a id="{key}" class="home-tile" href="{href}">'
                     f'<img src="img/home/{image}.webp" width="{width}" height="{height}" decoding="async" alt="">'
                     f'<strong>{t(*title)}</strong><small>{t(*caption)}</small><span class="home-verb">{t(*verb)}</span></a>')
    return f"""
    <nav id="explore" aria-labelledby="home-intro">
      <p id="home-intro">{t("اقتصاد و صنعت ایران، به زبان ساده و با منبع", "Iran’s economy and industry explained")}</p>
      <div class="home-grid">{"".join(cards)}</div>
    </nav>"""


def home_photo_notes():
    rows = "".join(f'<li><a href="{source}">{t(*subject)}</a> · <bdi>{author}</bdi> · '
                   f'<a href="{terms}" rel="license"><bdi>{licence}</bdi></a></li>'
                   for *_, subject, author, source, licence, terms in HOME_ACCESS)
    return (f'<details class="home-credits"><summary>{t("منابع عکس‌های دسترسی سریع", "Shortcut photo credits")}</summary>'
            f'<p>{t("عکس‌های آرشیوی با تغییر اندازه، برش و لایهٔ تیره نمایش داده می‌شوند.", "Archive photographs resized, cropped and displayed with a dark overlay.")}</p>'
            f'<ul>{rows}</ul></details>')


def feed_picks(items):
    return ([x for x in items if x["k"] == "story" and x["desk"] != "markets"][:5], [x for x in items if x["desk"] == "markets"][:5])


def home_feeds(items):
    """Two open tabs, as readers of Iranian news sites know them: the newest reports, and economy and markets. Big headlines with a
    photograph; without JavaScript both lists are simply there, one after the other (29 Dec 2026)."""
    fresh, market = feed_picks(items)
    tabs = [("new", 2, "تازه‌ها", "Latest", fresh, "posts.html"), ("market", 3, "اقتصاد و بازار", "Economy and markets", market, "markets.html")]
    tabs = [x for x in tabs if x[4]]
    if not tabs:
        return ""
    bar = "".join(f'<button type="button" role="tab" id="hf-t-{k}" aria-controls="hf-{k}" aria-selected="{"true" if not i else "false"}">{t(fa, en)}</button>'
                  for i, (k, _n, fa, en, _x, _u) in enumerate(tabs))
    panes = "".join(f'<section class="hf-p" role="tabpanel" id="hf-{k}" aria-labelledby="hf-t-{k}" data-fs="{n}">{"".join(row(x) for x in xs)}'
                    f'<a class="hf-all" href="{u}">{t("همه‌ی " + fa, "All: " + en)}</a></section>' for k, n, fa, en, xs, u in tabs)
    js = ("(function(){var b=document.querySelector('.hf-bar');if(!b)return;b.hidden=false;var t=[].slice.call(b.children);function s(x){t.forEach(function(y){var on=y===x;"
          "y.setAttribute('aria-selected',on);y.tabIndex=on?0:-1;document.getElementById(y.getAttribute('aria-controls')).hidden=!on})}t.forEach(function(x,i){x.onclick=function(){s(x)};"
          "x.onkeydown=function(e){if(e.key==='ArrowLeft'||e.key==='ArrowRight'){var n=t[(i+1)%t.length];s(n);n.focus()}}});s(t[0])})();")
    return f'<div class="home-feeds"><div class="hf-bar" role="tablist" hidden>{bar}</div>{panes}<script>{js}</script></div>'


def _front(items):
    # automatic home page (17 Dec 2026): every published article by its publish time, newest first, with no
    # hand-made card; the lead is the newest, the picks the next three (scripts/home_feed.py)
    # rollback: "home_auto": false in data/front.json gives back the home page as it was before (cards on
    # classic.html, pins without "from", built by Search upkeep)
    if FRONT.get("home_auto"):
        import home_feed
        items = home_feed.pool(items, published_at, valid_image, desk_of)
        feed = [x for x in items if x["desk"] not in ("library",)]
        main, picks, why = home_feed.lead([x for x in feed if x["k"] == "story"])
        lead_pool = [main] + picks if main else []
        print(f"Home page lead: {main['u'] if main else None} ({why}); picks: {[x['u'] for x in picks]}")
    else:
        feed = [x for x in items if x["desk"] not in ("library",)]
        lead_pool = lead_items([x for x in feed if x["k"] == "story"])
    shown = {x["u"] for x in lead_pool[:4]}
    rest = [x for x in feed if x["u"] not in shown]   # a story in the lead is not repeated in the section bands below
    auto = auto_band(items)
    fresh, market = feed_picks(rest)
    tabbed = {x["u"] for x in fresh + market}
    deeper = [x for x in rest if x["u"] not in tabbed]   # a report in the tabs is not repeated in the desks
    utility = f'<div class="home-utility">{living()}{market_tools()}</div>'
    body = (home_access(items, lead_pool[0]["u"] if lead_pool else None) + (part(1, lead(lead_pool, utility)) if lead_pool else utility)
            + home_feeds(rest)
            + part(4, navigator()) + f'<div class="fp-pair">{guides_band()}{market_day()}</div>'
            + part(5, banner()) + quick()
            + '<div class="home-desks">'
            + part(6, desk_band("lights", deeper, 5, layout="feature"))
            + part(7, desk_band("technology", deeper, 6, layout="grid3"))
            + (video_band(feed) if not LIVE else "")
            + (part(8, auto) + topics_band(items) if auto else part(8, topics_band(items)))
            + '</div>' + part(9, learn_library(items)) + tmn_band()
            + home_photo_notes() + HOME_JS)
    page = shell("index.html" if LIVE else "front.html", "دیتومان؛ اقتصاد، فناوری و فرصت‌های ایران و جهان به زبان ساده",
                 "Ditoman: economy, technology and opportunity in Iran and the world, made simple",
                 "دیتومان؛ رسانه‌ی اقتصاد، فناوری، آموزش و شناخت ایران با داده.", body, show_editions=LIVE, extra_css=HOME_CSS)
    if not LIVE:
        import nav_v2
        return nav_v2.home_order(page)
    return page


def hub(key, items):
    d = DESKS[key]
    mine = [x for x in items if x["desk"] == key]
    extra = ""
    if key == "markets":
        extra = tools() + f'<section class="fp-sec fp-desk" style="--dk:{d["color"]}">{market_numbers()}<p class="fp-stamp"><a href="prices.html#usd">{t("نمودار دلار آزاد و نرخ رسمی", "Free-market and official dollar chart")}</a> · <a href="prices.html#gold">{t("نمودار طلای ۱۸ عیار و سکه", "18k gold and coin chart")}</a></p></section>'
    grid = "".join(card(x) for x in mine)
    body = f"""
    <section class="hub-hero" style="--dk:{d['color']}">
      <h1>{t(d['fa'], d['en'])}</h1>
      <p>{t(d['sub']['fa'], d['sub']['en'])}</p>
    </section>{extra}
    <section class="hub-grid">{grid}</section>"""
    return shell(d["href"], f"{d['fa']} | دیتومان", f"{d['en']} | Ditoman", d["sub"]["fa"], body, active=key, desc_en=d["sub"]["en"])


def keep_classic():
    """Before the front page replaces it, the earlier homepage is kept whole at classic.html (not indexed),
    so its sections (about, story, token, roadmap, questions, whitepaper) stay reachable."""
    target = ROOT / "classic.html"
    old = (ROOT / "index.html").read_text(encoding="utf-8")
    if target.exists() or 'data-fp="o"' in old:
        return
    old = re.sub(r'\s*<meta name="robots"[^>]*>', "", old)
    old = old.replace("<head>", '<head>\n  <meta name="robots" content="noindex, follow" />', 1)
    target.write_text(old, encoding="utf-8")


# ---------- language editions (ar, zh, tr, ru, pt, es, fr, de): a home page built from what exists in that language ----------
# The Persian/English front page lists ~40 reports, most of them only in Persian and English, so each other language gets
# its own honest home page: the reports, lessons and tools that exist in it, and a clear way into the full English edition.
# build_lang_pages.py and build_ar_pages.py call edition() for "index" and translate it like any other page.
EDITION_REPORTS = ["fusion-l-h-transition-solved", "universities-in-the-age-of-ai", "water-from-desert-air-iran",
                   "saxo-outrageous-predictions-2027", "south-korea-trillion-dollar-exports", "ford-cologne-end-of-car-production"]


def _title_in(page):
    import seo_titles
    s = seo_titles.plain((ROOT / page).read_text(encoding="utf-8"))
    m = re.search(r"<title>(.*?)</title>", s, re.S)   # the page's own language (its h1 may be bilingual)
    words = re.sub(r"<[^>]+>", "", m.group(1)).split(" | ")[0]
    return re.sub(r"\s+", " ", html.unescape(words)).strip()


# language home pages: Iran Navigator cards, page and the number of the area whose photo it shows (data/iran/navigator.json)
NAV_EDITION = [("iran", 1), ("iran-resources", 3), ("iran-energy", 4), ("iran-transport", 5), ("iran-industry", 9), ("iran-tourism", 12)]


def edition(lang):
    """Persian-shell source of index.<lang>.html; the language builders translate it."""
    global LIVE
    live, LIVE = LIVE, True
    stories = load()
    items = {x["u"]: x for x in stories}
    # the newest reports already translated into this language come first (4 Dec 2026: the list was fixed), then the
    # earlier fixed list; a report with no page in this language is never shown
    newest = [x["u"][:-5] for x in stories if x["k"] == "story" and x["desk"] not in ("library", "learn")
              and x["u"] not in set(FRONT.get("not_lead", [])) and (ROOT / f'{x["u"][:-5]}.{lang}.html').exists()]
    order = list(dict.fromkeys(newest + EDITION_REPORTS))[:6]
    cards = []
    for n in order:
        page = f"{n}.{lang}.html"
        if not (ROOT / page).exists() or f"{n}.html" not in items:
            continue
        x = items[f"{n}.html"]
        ph = photo_of(x)
        img = (f'<img src="{ph["file"]}-800.webp" alt="" width="{ph["sizes"]["800"][0]}" height="{ph["sizes"]["800"][1]}" loading="lazy" />' if ph
               else f'<img src="{esc(x.get("ie") or x["i"])}" alt="" width="900" height="900" loading="lazy" />')
        ttl = esc(_title_in(page))
        cards.append(f'<a class="fp-card fp-std" href="{n}.html"><span class="fp-img">{img}</span><span class="fp-body">{pill(x)}'
                     f'<b class="fp-t" translate="no"><!--i18n:keep-->{ttl}<!--/i18n:keep--></b></span></a>')
    # Iran Navigator comes first on the eight language home pages (manager, 26 Dec 2026): its main page and every branch
    # page that exists in this language, with the navigator's own photos and their credits
    import iran_gateway as NG
    pillar = {x["n"]: x for x in NG.NAV["pillars"]}
    nav = []
    for n, no in NAV_EDITION:
        page = ROOT / f"{n}.{lang}.html"
        if not page.exists():
            continue
        x = pillar[no]
        src = re.search(r'src="([^"]+)"', NG.img(x)).group(1)
        nm = t("ایران نویگیتر", "Iran Navigator") if n == "iran" else t(x["name"]["fa"], x["name"]["en"])
        nav.append(f'<a class="fp-card fp-std" href="{n}.html"><span class="fp-img"><img src="{src}" alt="" width="800" height="600" loading="lazy" /></span>'
                   f'<span class="fp-body"><b class="fp-t">{nm}</b>'
                   f'<span class="ed-cr" translate="no"><!--i18n:keep-->{esc(x["photo"]["author"])}, {esc(x["photo"]["licence"])}<!--/i18n:keep--></span></span></a>')
    nav_sec = (f'<section class="wrap ed-sec"><h2>{t("ایران نویگیتر", "Iran Navigator")}</h2><div class="ed-grid ed-nav">{"".join(nav)}</div></section>' if nav else "")
    full = "https://ditoman.com/index.en.html"
    guide = (("guides.en.html", "راهنمای زندگی و کسب‌وکار", "Life & business guides") if GUIDES_PUBLIC else
             ("navigator.en.html", "راهنمای مجوزها", "Licence guide"))
    more = "".join(f'<a class="ed-link" href="https://ditoman.com/{h}">{t(fa, en)}</a>' for h, fa, en in [
        ("markets.en.html", "اقتصاد و بازار", "Economy & Markets"), ("technology.en.html", "علم و فناوری", "Science & Technology"),
        ("lights-on.en.html", "چراغ روشن", "Lights On"), ("books.en.html", "کتابخانه", "Library"), guide])
    tools = "".join(f'<a class="ed-tile" href="{h}"><b>{t(fa, en)}</b><span>{t(dfa, den)}</span></a>' for h, fa, en, dfa, den in [
        ("iran.html", "ایران نویگیتر", "Iran Navigator", "ایران با داده", "Iran in data"),
        ("learn.html", "آموزش", "Learn", "۵۰ درس پول و کریپتو", "50 lessons on money and crypto"),
        ("prices.html", "قیمت‌ها", "Prices", "دلار، طلا، سکه، بیت‌کوین", "Dollar, gold, coins, bitcoin"),
        ("tmn.html", "توکن TMN", "TMN token", "قرارداد، عرضه و افشای شفاف", "Contract, supply and open disclosure")])
    body = f"""
<main class="fp ed">
  <section class="ed-hero">
    <div class="wrap">
      <h1>{t("اقتصاد، فناوری و ایران، به زبان ساده", "Economy, technology and Iran, explained")}</h1>
      <p>{t("دیتومان رسانه و پلتفرم دانش است: اقتصاد جهان چطور کار می‌کند و ایران کجای آن ایستاده است.", "Ditoman is a media and knowledge platform: how the world economy works, and where Iran stands in it.")}</p>
      <p class="ed-note">{t("نسخه‌ی کامل دیتومان به زبان شما پیش از پایان ۲۰۲۷ فعال می‌شود. تا آن زمان، کل سایت به فارسی و انگلیسی در دسترس است.", "The full Ditoman edition in your language will launch before the end of 2027. Until then, the whole site is available in Persian and English.")}</p>
      <div class="ed-act"><a class="fp-cta" href="iran.html">{t("ایران نویگیتر", "Iran Navigator")}</a><a class="btn-ghost" href="{full}">{t("نسخه‌ی کامل انگلیسی", "Full English edition")}</a></div>
    </div>
  </section>
  {nav_sec}
  <section class="wrap ed-sec"><h2>{t("گزارش‌ها به زبان شما", "Reports in your language")}</h2><div class="ed-grid">{"".join(cards)}</div></section>
  <section class="wrap ed-sec"><h2>{t("ابزارها", "Tools")}</h2><div class="ed-tiles">{tools}</div></section>
  <section class="wrap ed-sec"><h2>{t("بیشتر به انگلیسی", "More in English")}</h2><div class="ed-more">{more}</div></section>
</main>
<style>
.ed .wrap {{ width: min(1180px, 100% - 32px); margin-inline: auto; }}
.ed-hero {{ padding: 44px 0 10px; }}
.ed-hero h1 {{ font-family: "Marcellus", Georgia, serif; font-weight: 400; font-size: clamp(2rem, 4.6vw, 3.4rem); line-height: 1.15; color: #090909; max-width: 22ch; }}
html[lang="ar"] .ed-hero h1, html[lang="zh"] .ed-hero h1 {{ font-family: inherit; font-weight: 800; line-height: 1.4; }}
.ed-hero p {{ font-size: 1.12rem; line-height: 1.8; color: #3b332c; margin-top: 12px; max-width: 62ch; }}
.ed-hero .ed-note {{ font-size: 1.05rem; font-weight: 800; color: #101F22; }}
.ed-act {{ display: flex; flex-wrap: wrap; gap: 10px; margin-top: 20px; }}
.ed-sec {{ margin-top: 40px; }}
.ed-sec h2 {{ font-size: 1.4rem; font-weight: 600; color: #090909; border-top: 2px solid #090909; padding-top: 12px; margin-bottom: 16px; }}
.ed-grid {{ display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 18px; }}
.ed .fp-card {{ background: #fff; border: 1px solid #e2d5c5; border-radius: 4px; }}
.ed .fp-card .fp-img {{ aspect-ratio: 3 / 2; overflow: hidden; display: block; background: #efe4d6; }}
.ed .fp-card .fp-img img {{ width: 100%; height: 100%; object-fit: cover; display: block; }}
.ed .fp-card .fp-t {{ color: #090909; font-weight: 600; line-height: 1.5; }}
.ed-cr {{ display: block; margin-top: 6px; color: #5c5248; font-size: 0.78rem; font-weight: 400; direction: ltr; text-align: start; }}
.ed-tiles {{ display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 0 28px; }}
.ed-tile {{ display: block; padding: 14px 2px; border-bottom: 1px solid #e2d5c5; color: #090909 !important; text-decoration: none; }}
.ed-tile b {{ display: block; font-weight: 600; }} .ed-tile span {{ display: block; color: #5c5248; font-size: 0.9rem; }}
.ed-tile:hover b {{ color: #192B78; }}
.ed-more {{ display: flex; flex-wrap: wrap; gap: 8px 22px; }}
.ed-link {{ color: #192B78 !important; text-decoration: underline; text-decoration-color: rgba(25, 43, 120, 0.35); text-underline-offset: 4px; padding: 6px 0; }}
@media (max-width: 900px) {{ .ed-grid {{ grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); }} .ed-tiles {{ grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); }} }}
@media (max-width: 560px) {{ .ed-grid, .ed-tiles {{ grid-template-columns: minmax(0, 1fr); }} }}
</style>"""
    out = shell("index.html", "دیتومان: اقتصاد، فناوری و ایران، به زبان ساده", "Ditoman: economy, technology and Iran, explained",
                "دیتومان رسانه و پلتفرم دانش ده‌زبانه است: اقتصاد جهان چطور کار می‌کند و ایران کجای آن ایستاده است.", body,
                desc_en="Ditoman is a ten-language media and knowledge platform: how the world economy works, and where Iran stands in it.")
    out = out.replace("</head>", '<link rel="canonical" href="https://ditoman.com/" />\n<meta property="og:url" content="https://ditoman.com/" />\n</head>', 1)
    LIVE = live
    return out


HOME_ONLY = "--home-only" in sys.argv   # only index.html and index.en.html (the home page workflow, home.yml)


def main():
    items = load()
    home = "index.html" if LIVE else "front.html"
    if LIVE:
        keep_classic()
    # with "home_auto" in data/front.json, the home page belongs to the home page workflow (home.yml), which
    # rebuilds it after every publish and every half hour; the full build (Search upkeep) then leaves it alone,
    # so the two never write the same file
    skip_home = LIVE and FRONT.get("home_auto") and not HOME_ONLY
    pages = {} if skip_home else {home: front(items)}
    en_titles = {home: "Ditoman: Economy, Technology and Opportunity, Made Simple"}
    for k in ("markets", "technology", "lights"):
        pages[DESKS[k]["href"]] = hub(k, items)
        en_titles[DESKS[k]["href"]] = f"{DESKS[k]['en']} | Ditoman"
    pages["photo-credits.html"] = credits_page(items)
    en_titles["photo-credits.html"] = "Photo credits | Ditoman"
    pages["automotive.html"] = automotive(items)
    en_titles["automotive.html"] = "Cars and motorcycles | Ditoman"
    pages["housing.html"] = housing(items)
    en_titles["housing.html"] = "Architecture, building and housing | Ditoman"
    import bourse_hall   # the stock exchange hall, from the TSETMC files (navigation v2, 11 Dec 2026)
    pages["bourse.html"] = shell("bourse.html", "تالار بورس؛ بورس و فرابورس تهران، شرکت‌ها و تاریخچه | دیتومان", "Tehran Stock Exchange and Iran stock market | Ditoman",
                                 "نمای بازار بورس و فرابورس تهران، جست‌وجوی همه‌ی شرکت‌های بورسی، بزرگ‌ترین شرکت‌ها، آموزش و تاریخچه‌ی بورس ایران.",
                                 bourse_hall.body(t, esc), desc_en="Tehran Stock Exchange and Fara Bourse: market view, a search of every listed company, the largest companies, learning and history.")
    en_titles["bourse.html"] = "Tehran Stock Exchange and Iran stock market: listed companies and market view | Ditoman"
    pages["fact-check.html"] = factcheck(items)
    en_titles["fact-check.html"] = "Fact checks: claims and news tested against sources | Ditoman"
    for k, d in TOPICS.items():
        pages[d["href"]] = topic_hub(k, items)
        en_titles[d["href"]] = f"{d['en']} | Ditoman"
    kept = {}
    if HOME_ONLY:   # the other pages stay as Search upkeep last wrote them
        pages = {home: pages[home]}
        if "--full-home" not in sys.argv:
            # Search upkeep goes on to rewrite the head and footer of index.html (meta, hreflang, the menu); if
            # this build wrote its own head and footer, the two would undo each other on every run. So only the
            # page content (<main>) is replaced and the rest stays as it is on main.
            for f in (ROOT / home, ROOT / home.replace(".html", ".en.html")):
                if f.exists():
                    kept[f] = f.read_text(encoding="utf-8")
    import build_en_pages as E
    names = {p.name for p in ROOT.glob("*.html")} | set(pages)
    for name, src in pages.items():
        if LIVE:
            src = E.put_hreflang(src, name)
        (ROOT / name).write_text(src, encoding="utf-8")
        en = prioritize_english_lead(E.make_en(src, name, names))
        en = re.sub(r"<title>.*?</title>", f"<title>{html.escape(en_titles[name], quote=False)}</title>", en, count=1, flags=re.S)
        (ROOT / name.replace(".html", ".en.html")).write_text(en, encoding="utf-8")
    if LIVE:   # canonical, social tags and structured data, exactly as the SEO tool writes them for every page
        import build_seo
        sys.path.insert(0, str(ROOT / "scripts" / "i18n"))
        import hl
        for name in pages:
            for f in (ROOT / name, ROOT / name.replace(".html", ".en.html")):
                f.write_text(hl.put(f.read_text(encoding="utf-8"), f.name), encoding="utf-8")   # every language this page exists in
                build_seo.process(f)
    import nav_v2
    if LIVE:   # navigation v2 on the Persian and English pages written here (scripts/nav_v2.py)
        nav_v2.run([ROOT / n for name in pages for n in (name, name.replace(".html", ".en.html"))])
    for f, old in kept.items():
        new = f.read_text(encoding="utf-8")
        a, b = re.search(r"<main\b.*?</main>", old, re.S), re.search(r"<main\b.*?</main>", new, re.S)
        if a and b:
            merged = old[:a.start()] + b.group(0) + old[a.end():]
            # Migrate the old home shell once. Subsequent refreshes leave the header and footer alone.
            if nav_v2.HOME_STYLE not in merged:
                merged = nav_v2.apply(merged, f.name, names) if LIVE else nav_v2.home_order(merged)
            f.write_text(merged, encoding="utf-8")
    if HOME_ONLY:   # served in Persian only (Search upkeep does this for the other pages at its end)
        import fa_only
        for p in (ROOT / home, ROOT / home.replace(".html", ".en.html")):   # apply() leaves an English page's text alone
            p.write_text(fa_only.apply(p.read_text(encoding="utf-8"), p.name), encoding="utf-8")
    counts = {k: sum(1 for x in items if x["desk"] == k) for k in DESKS}
    print(f"{len(pages)} pages + English twins; stories by desk: {counts}")


if __name__ == "__main__":
    main()
