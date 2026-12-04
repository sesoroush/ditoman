#!/usr/bin/env python3
"""Collect headlines from Iranian business outlets into a rolling inbox.

This only gathers. Nothing here decides what gets published or writes a post:
an editorial pass reads the inbox, checks the numbers against the source page
and writes the item in Ditoman's own words. Keeping the two apart means a feed
going down, or filling with noise, can never put anything in the channel.

Run from the repo root. Writes data/news/inbox.json.
"""
import hashlib, html, json, pathlib, re, sys, time
import urllib.request
from email.utils import parsedate_to_datetime
from datetime import datetime, timezone, timedelta

FEEDS = [
    # name,            url,                                           weight
    # economy and business
    ("عصر ایران",      "https://www.asriran.com/fa/rss/allnews",        1.0),
    ("تجارت نیوز",     "https://tejaratnews.com/feed",                  1.0),
    ("اقتصاد آنلاین",  "https://www.eghtesadonline.com/rss",            1.0),
    ("خبرآنلاین",      "https://www.khabaronline.ir/rss/tp/27",         1.0),
    ("دنیای اقتصاد",   "https://donya-e-eqtesad.com/fa/rss",            1.0),
    ("اکوایران",       "https://ecoiran.com/fa/feeds/?p=y",             1.0),
    ("اقتصادنیوز",     "https://www.eghtesadnews.com/fa/rss/allnews",   1.0),
    ("فرارو",          "https://fararu.com/fa/rss/allnews",             0.8),
    ("تین نیوز",       "https://www.tinn.ir/fa/rss/allnews",            0.8),
    ("بورس نیوز",      "https://www.boursenews.ir/fa/rss/allnews",      0.8),
    # technology
    ("زومیت",          "https://www.zoomit.ir/feed/",                   1.0),
    ("دیجیاتو",        "https://digiato.com/feed",                      1.0),
    ("پیوست",          "https://peivast.com/feed",                      0.9),
    ("شنبه",           "https://shanbemag.com/feed/",                   0.9),
    ("ایتنا",          "https://www.itna.ir/fa/rss/allnews",            0.8),
    ("دیجی‌کالا مگ",   "https://www.digikala.com/mag/feed/",            0.6),
    # news agencies, as backup
    ("ایسنا",          "https://www.isna.ir/rss",                       0.6),
    ("مهر",            "https://www.mehrnews.com/rss",                  0.6),
    ("ایرنا",          "https://www.irna.ir/rss",                       0.6),
]


KEEP_HOURS = 48
MAX_ITEMS = 1200
UA = "Mozilla/5.0 (compatible; DitomanNewsCollector/1.0; +https://ditoman.com)"

# Ditoman does not carry war, military, partisan politics or crime. Filtering
# here keeps the editorial pass from even seeing them, so nothing leaks through
# on a busy day.
BLOCK = [
    "جنگ", "نظامی", "موشک", "پهپاد", "حمله", "شهادت", "شهید", "اعدام", "قتل",
    "تجاوز", "دستگیر", "بازداشت", "زندان", "قوه قضاییه", "دادگاه", "متهم",
    "انتخابات", "مجلس شورای اسلامی", "نماینده مجلس", "اصولگرا", "اصلاح‌طلب",
    "رژیم صهیونیستی", "اسرائیل", "غزه", "لبنان", "حزب‌الله", "سوریه", "یمن",
    "ترور", "انفجار", "آتش‌سوزی", "زلزله", "تصادف", "کشته", "مصدوم", "جان باخت",
    "پرتابه", "اصابت", "موشکی", "پدافند", "رزمایش", "سپاه", "ارتش",
    # sport: «کشتی» also means a ship, so the club and tournament words do the work
    "فوتبال", "والیبال", "بسکتبال", "لیگ برتر", "پرسپولیس", "استقلال", "تراکتور",
    "سپاهان", "قهرمانی", "قهرمان", "مسابقات", "بازیکن", "سرمربی", "داور", "گلزنی",
    "کشتی آزاد", "کشتی فرنگی", "وزنه‌برداری", "تیم ملی", "جام جهانی", "المپیک",
    # street gatherings and anything that reads as unrest
    "تجمع", "اجتماع مردم", "اعتراض", "تحصن", "اعتصاب",
]

# What Ditoman actually covers.
TOPIC = [
    "اقتصاد", "بازار", "قیمت", "دلار", "ارز", "طلا", "سکه", "بورس", "سهام",
    "تورم", "بانک", "وام", "مالیات", "بودجه", "صادرات", "واردات", "تجارت",
    "گمرک", "تعرفه", "خودرو", "مسکن", "اجاره", "نفت", "گاز", "برق", "انرژی",
    "رمزارز", "بیت‌کوین", "تتر", "فناوری", "هوش مصنوعی", "استارتاپ",
    "دانش‌بنیان", "صنعت", "تولید", "کارخانه", "اشتغال", "سرمایه‌گذاری",
    "ریال", "نرخ", "رشد", "آب", "کشاورزی", "حمل‌ونقل", "ترانزیت", "بندر",
]

TAG = re.compile(r"<[^>]+>")
CDATA = re.compile(r"<!\[CDATA\[(.*?)\]\]>", re.S)


def text(raw):
    if raw is None:
        return ""
    m = CDATA.search(raw)
    if m:
        raw = m.group(1)
    return html.unescape(TAG.sub(" ", raw)).strip()


def field(block, tag):
    m = re.search(r"<%s[^>]*>(.*?)</%s>" % (tag, tag), block, re.S)
    return text(m.group(1)) if m else ""


def when(block):
    for tag in ("pubDate", "dc:date", "published", "updated"):
        v = field(block, tag)
        if not v:
            continue
        try:
            d = parsedate_to_datetime(v)
        except Exception:
            try:
                d = datetime.fromisoformat(v.replace("Z", "+00:00"))
            except Exception:
                continue
        if d.tzinfo is None:
            d = d.replace(tzinfo=timezone.utc)
        return d.astimezone(timezone.utc)
    return None


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8", "replace")


def interesting(title, summary):
    blob = title + " " + summary
    if any(b in blob for b in BLOCK):
        return False
    return any(t in blob for t in TOPIC)


def main():
    out = pathlib.Path("data/news/inbox.json")
    old = json.loads(out.read_text(encoding="utf-8")) if out.exists() else {"items": []}
    seen = {i["id"]: i for i in old.get("items", [])}

    now = datetime.now(timezone.utc)
    cutoff = now - timedelta(hours=KEEP_HOURS)
    added, errors = 0, []

    for name, url, weight in FEEDS:
        try:
            body = fetch(url)
        except Exception as e:
            errors.append(f"{name}: {type(e).__name__} {e}")
            continue
        blocks = re.findall(r"<item[^>]*>(.*?)</item>", body, re.S) or \
                 re.findall(r"<entry[^>]*>(.*?)</entry>", body, re.S)
        for b in blocks:
            title = field(b, "title")
            link = field(b, "link") or (re.search(r'href="([^"]+)"', b).group(1)
                                        if re.search(r'href="([^"]+)"', b) else "")
            if not title or not link:
                continue
            summary = field(b, "description") or field(b, "summary")
            summary = re.sub(r"\s+", " ", summary)[:400]
            d = when(b) or now
            if d < cutoff:
                continue
            if not interesting(title, summary):
                continue
            key = hashlib.sha1(link.encode("utf-8")).hexdigest()[:16]
            if key in seen:
                continue
            seen[key] = {
                "id": key, "src": name, "weight": weight, "title": title,
                "summary": summary, "url": link,
                "published": d.isoformat(), "collected": now.isoformat(),
                "used": False,
            }
            added += 1

    items = [i for i in seen.values()
             if datetime.fromisoformat(i["published"]) >= cutoff or i.get("used")]
    items.sort(key=lambda i: i["published"], reverse=True)
    items = items[:MAX_ITEMS]

    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(
        {"updated": now.isoformat(), "feeds": len(FEEDS), "errors": errors,
         "items": items}, ensure_ascii=False, indent=1), encoding="utf-8")

    by = {}
    for i in items:
        by[i["src"]] = by.get(i["src"], 0) + 1
    print(f"inbox: {len(items)} items (+{added} new)")
    for k, v in sorted(by.items(), key=lambda x: -x[1]):
        print(f"  {k}: {v}")
    for e in errors:
        print("  error:", e)


if __name__ == "__main__":
    main()
