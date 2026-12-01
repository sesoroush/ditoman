"""Shared helpers for the Ditoman book-summary scripts."""
import datetime, json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT / "scripts" / "report"))
from jalali import g2j  # noqa: E402

DATA = ROOT / "scripts" / "books" / "data"
CATALOG = ROOT / "data" / "books" / "catalog.json"
STATE = ROOT / "data" / "books" / "state.json"
COVERS = ROOT / "data" / "books" / "covers.json"
CLAIMS = ROOT / "data" / "books" / "claims.json"
CLAIM_HOURS = 3
FA_MONTHS = ["فروردین", "اردیبهشت", "خرداد", "تیر", "مرداد", "شهریور", "مهر", "آبان", "آذر", "دی", "بهمن", "اسفند"]
EN_MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]


def fa_num(x):
    return str(x).translate(str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹"))


def tehran_today():
    return (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=3, minutes=30)).date()


def dates(d):
    """Date strings for a datetime.date: long/short, Persian (Jalali) and English."""
    jy, jm, jd = g2j(d.year, d.month, d.day)
    return {"iso": d.isoformat(), "fa_long": f"{fa_num(jd)} {FA_MONTHS[jm - 1]} {fa_num(jy)}", "fa_short": f"{fa_num(jd)} {FA_MONTHS[jm - 1]}",
            "en_long": f"{d.day} {EN_MONTHS[d.month - 1]} {d.year}", "en_short": f"{d.day} {EN_MONTHS[d.month - 1][:3]}"}


def load(path, default=None):
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else default


def save(path, obj):
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def catalog():
    return load(CATALOG)


def book(slug):
    return next((b for b in catalog()["books"] if b["slug"] == slug), None)


def jacket_ok(slug):
    """A jacket exists and was checked by eye (covers.json: "reviewed": true) or was sent by Soroush."""
    entry = load(COVERS, {}).get(slug) or {}
    seen = entry.get("reviewed") or str(entry.get("source") or "").startswith("supplied")
    return (ROOT / "assets" / "books" / f"{slug}.jpg").exists() and bool(seen)


def telegram_text(slug, meta):
    """Full Telegram post: the book's own text plus the fixed footer (no image line)."""
    body = (DATA / slug / "telegram.md").read_text(encoding="utf-8").strip()
    return (f"{body}\n\n📖 نسخه‌ی کامل فارسی و انگلیسی:\n👈 https://ditoman.com/{slug}.html\n\n"
            "📚 کتابخانه‌ی کتاب‌های دیتومان:\n👈 https://ditoman.com/books.html\n\n"
            "ℹ️ این خلاصه نوشته‌ی دیتومان است و جایگزین کتاب نیست.\n\n"
            "📊 قیمت لحظه‌ای تتر، بیت‌کوین و طلا، هر وقت بخواهی:\n👈 https://ditoman.com/prices.html\n\n"
            f"Ditoman | Learn · Connect · Evolve\n{meta['hashtags']}\n")


def telegram_len(text):
    import re
    plain = re.sub(r"\*\*(.+?)\*\*", r"\1", text, flags=re.S)
    return len(plain.encode("utf-16-le")) // 2


def fresh_claims():
    """Books another run is working on right now: {slug: UTC time of the claim}, younger than CLAIM_HOURS."""
    import datetime
    now = datetime.datetime.now(datetime.timezone.utc)
    out = {}
    for slug, t in (load(CLAIMS, {}) or {}).items():
        try:
            age = now - datetime.datetime.fromisoformat(t)
        except ValueError:
            continue
        if age < datetime.timedelta(hours=CLAIM_HOURS):
            out[slug] = t
    return out


def register(slug, refresh=True):
    """Record a built summary in the shared files: state.json, build_seo.py ARTICLES, links.json, the library page.

    Safe to run again on a fresh copy of main (sync.py does that before every push)."""
    meta = load(DATA / slug / "meta.json")
    state = load(STATE, {})
    state.setdefault(slug, {}).setdefault("prepared", tehran_today().isoformat())
    save(STATE, state)
    p = ROOT / "scripts" / "build_seo.py"
    s = p.read_text(encoding="utf-8")
    if f'"{slug}.html"' not in s:
        p.write_text(s.replace('ARTICLES = {"', f'ARTICLES = {{"{slug}.html", "', 1), encoding="utf-8")
    p = ROOT / "data" / "links.json"
    s = p.read_text(encoding="utf-8")
    if f'"{slug}"' not in s and meta.get("link_words"):
        key = '  "book-absent-superpower": {'
        assert s.count(key) == 1
        s = s.replace(key, f'  "{slug}": {json.dumps(meta["link_words"], ensure_ascii=False)},\n{key}', 1)
        json.loads(s)
        p.write_text(s, encoding="utf-8")
    if refresh:
        import library
        library.refresh()


def tehran_now():
    import datetime
    return datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=3, minutes=30)))
