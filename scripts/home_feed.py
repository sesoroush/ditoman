"""Which stories the home page shows, and in what order (automatic home page, 17 Dec 2026).

Rules from the owner:
  - every article has one publish time, and all ordering on the home page uses only that, newest first;
  - the lead ("گزارش منتخب") is the newest published article, the editors' picks are the next three,
    "تازه‌ها" is the rest by time, with no story shown twice;
  - an article reaches the home page by being published, with no manual step (no hand-made card).

Publish time of a page, in this order:
  1. "datePublished" with a time of day in the page (the SEO step writes it from the first commit);
  2. the time of the commit that first added the page to main, when it falls on the page's own date
     (or the page has no date yet: a page that was just published);
  3. the page's date at 00:00 UTC (older pages imported later keep their own date).

An article is a Persian page with an editorial cover in data/editorial.json (editorial/<slug>/), that is not a
lesson, a book page, a hub or a noindex draft, and that is not in data/front.json "image_quarantine".
Stories the search index already knows (cards on classic.html) stay as they are; articles it does not know yet
are read from their own page, so a new article is on the home page before Search upkeep has run.

Pins (data/front.json "pin"): {"u": page, "until": ISO time, "from": ISO time}. A pin holds the lead from "from"
until "until", and only while no article newer than "from" has been published: the next article published
takes the lead. Without "from", the pinned article's own publish time is used, so it never holds the lead
against a newer article. Without "until", or past it, the pin is ignored.
"""
import datetime
import html
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import seo_titles  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
UTC = datetime.timezone.utc
OTHER = (".en.html", ".ar.html", ".zh.html", ".tr.html", ".ru.html", ".pt.html", ".es.html", ".fr.html", ".de.html")
NOT_ARTICLE = re.compile(r"(^|-)lesson-?\d|^book[s-]")


def _read(name):
    p = ROOT / name
    return p.read_text(encoding="utf-8") if p.exists() else ""


def front_config():
    p = ROOT / "data" / "front.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}


def _parse(ts):
    if not ts:
        return None
    try:
        t = datetime.datetime.fromisoformat(str(ts).replace("Z", "+00:00"))
    except ValueError:
        return None
    return (t if t.tzinfo else t.replace(tzinfo=UTC)).astimezone(UTC)


def published_ts(name, src, git_ts):
    """(publish time, date, whether the time of day is known) of a page; git_ts is the time of the commit that
    first added it (or None)."""
    m = re.search(r'"datePublished":\s*"([^"]+)"', src)
    raw = m.group(1) if m else ""
    if "T" in raw:
        t = _parse(raw)
        if t:
            return t, t.date().isoformat(), True
    day = raw[:10] if raw else (git_ts.date().isoformat() if git_ts else datetime.date.today().isoformat())
    if git_ts and git_ts.date().isoformat() == day:
        return git_ts, day, True
    return datetime.datetime.fromisoformat(day + "T00:00:00+00:00"), day, False


def _text(s):
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", s)).split())


def _title(src):
    m = re.search(r"<h1\b[^>]*>(.*?)</h1>", src, re.S)
    if m and _text(m.group(1)):
        h = re.search(r'<span lang="fa">(.*?)</span>', m.group(1), re.S)
        return _text(h.group(1) if h else m.group(1))
    m = re.search(r"<title>(.*?)</title>", src, re.S)
    return _text(m.group(1)).split("|")[0].strip() if m else ""


def _badge(src):
    """(Persian, English) first category of the page's badge, e.g. "فناوری · ورزش" -> "فناوری"."""
    m = re.search(r'<div class="lesson-badge">(.*?)</div>', src, re.S)
    if not m:
        return "مطلب", "Story"
    fa = re.search(r'<span lang="fa">(.*?)</span>', m.group(1), re.S)
    en = re.search(r'<span lang="en">(.*?)</span>', m.group(1), re.S)

    def first(x, d):   # "News and analysis · Science and technology": the general word says nothing, the next one does
        parts = [p.strip() for p in _text(x.group(1)).split("·") if p.strip()] if x else []
        named = [p for p in parts if p.lower() not in ("خبر و تحلیل", "news and analysis", "news & analysis")]
        return (named or parts or [d])[0]
    return first(fa, "مطلب"), first(en, "Story")


def article_entry(name, valid_image=None):
    """A home page entry read from the article's own page, or None when the page is not a published article."""
    slug = name[:-5]
    src = _read(name)
    if not src or name.endswith(OTHER) or NOT_ARTICLE.search(slug) or 'name="robots" content="noindex' in src:
        return None
    img = f"editorial/{slug}/16x9-800.webp"
    if not (ROOT / img).exists() or (valid_image and not valid_image(img)):
        return None
    en = seo_titles.plain(_read(slug + ".en.html"))
    t = re.search(r"<title>(.*?)</title>", en, re.S) if en else None
    d = re.search(r'<meta name="description" content="([^"]*)"', src)
    c, ce = _badge(src)
    f = _title(src)
    return {"u": name, "k": "story", "f": f, "t": (_text(t.group(1)).split("|")[0].strip() if t else f),
            "c": c, "ce": ce, "d": html.unescape(d.group(1)) if d else "", "i": img, "ie": img, "x": "", "auto": True}


def articles(known, valid_image=None):
    """Published articles that the search index does not list as stories yet (known = pages it lists as stories)."""
    cfg = front_config()
    ed = json.loads(_read("data/editorial.json") or "{}")
    skip = set(cfg.get("image_quarantine", [])) | set(known)
    out = []
    for slug in sorted(ed):
        name = slug + ".html"
        if slug.startswith("_") or name in skip:
            continue
        e = article_entry(name, valid_image)
        if e:
            out.append(e)
    return out


def active_pins(pool, now=None):
    """The pins that hold the lead now, in the order data/front.json lists them (see the module notes)."""
    now = now or datetime.datetime.now(UTC)
    by_u = {x["u"]: x for x in pool}
    out = []
    for p in front_config().get("pin", []):
        until = _parse(p.get("until")) if isinstance(p, dict) else None
        x = by_u.get(p.get("u")) if isinstance(p, dict) else None
        if not until or until <= now or not x:
            continue
        start = _parse(p.get("from")) or x["pub"]
        if start > now:
            continue
        if any(y["pub"] > start for y in pool if y is not x):
            continue   # an article was published after the pin began: it takes the lead
        out.append(x)
    return out


def can_lead(x):
    """Only reports can be the lead or an editors' pick: never a lesson, a book summary (the library), a company
    record or a market of the atlas (pages in a folder, or not in the story list)."""
    u = x.get("u", "")
    return (x.get("k") == "story" and x.get("desk") != "library" and "/" not in u
            and not NOT_ARTICLE.search(u[:-5]) and "book summary" not in (x.get("ce") or "").lower())


def lead(pool, now=None):
    """(lead, three picks, why) from a pool sorted newest first (each entry has "pub", its publish time);
    stories in "not_lead" are left out of both."""
    not_lead = set(front_config().get("not_lead", []))
    ok = [x for x in pool if x["u"] not in not_lead and can_lead(x)]
    if not ok:
        return None, [], "no story"
    pins = active_pins(ok, now)
    main = pins[0] if pins else ok[0]
    why = f'pinned until {next(p["until"] for p in front_config()["pin"] if p.get("u") == main["u"])}' if pins else "newest"
    return main, [x for x in ok if x is not main][:3], why


def pool(items, git_ts, valid_image=None, desk_of=None):
    """The home page's stories and lessons: the search index's entries plus articles it does not list yet, each
    with its publish time ("pub"), newest first. git_ts(name) gives the time of the commit that first added a page.
    Entries are copies, so the other pages built from the same items are not changed."""
    known = {x["u"] for x in items if x.get("k") == "story"}
    out = []
    for x in list(items) + articles(known, valid_image):
        y = dict(x)
        ts, day, exact = published_ts(y["u"], _read(y["u"]), git_ts(y["u"]))
        y["pub"], y["date"], y["ts"], y["sort"] = ts, day, (ts if exact else None), ts.isoformat()
        if "desk" not in y and desk_of:
            y["desk"] = desk_of(y)
        out.append(y)
    out.sort(key=lambda y: y["pub"], reverse=True)
    return out
