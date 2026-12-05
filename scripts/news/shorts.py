#!/usr/bin/env python3
"""«خبرهای کوتاه»: pick, then build one round. Run from the repo root.

    python3 scripts/news/shorts.py pick [--n 16]
        Ranked candidates from data/news/inbox.json that are fresh, not already
        used, and not a repeat of anything in telegram/, shorts/index.json or
        data/news/claims.json. Nothing is written.

    python3 scripts/news/shorts.py build draft.json [--dry]
        draft.json: {"slot": "am|noon|pm", "desk": "markets",
                     "items": [{"id": "<inbox id>", "title": "...", "meaning": "...",
                                "title_en": "...", "meaning_en": "...", "icon": "chip"}]}
        Titles and the «یعنی» line are written by an editor, not copied from the
        outlet. Renders the card, adds the round to shorts/index.json, writes the
        Telegram post, marks the items used and records them in claims.json.
        With --dry it only prints what it would do.

Nothing here pushes to Telegram: the post file is committed like any other.
"""
import argparse, datetime as dt, json, pathlib, re, sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import roundup                                   # noqa: E402
from card import DESKS, ICONS, pick_icon, render  # noqa: E402

ROOT = pathlib.Path(".")
INBOX = ROOT / "data/news/inbox.json"
CLAIMS = ROOT / "data/news/claims.json"
INDEX = ROOT / "shorts/index.json"
WD = ["دوشنبه", "سه‌شنبه", "چهارشنبه", "پنجشنبه", "جمعه", "شنبه", "یکشنبه"]
SLOTS = {"am", "noon", "pm"}
FRESH_H = 36
CAPTION_MAX = 1000


def jload(p, default):
    p = pathlib.Path(p)
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else default


def jsave(p, obj):
    pathlib.Path(p).parent.mkdir(parents=True, exist_ok=True)
    pathlib.Path(p).write_text(json.dumps(obj, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def toks(s):
    return {w for w in re.split(r"[\s‌.,:;؛،«»()\-–—/|؟!\"']+", s) if len(w) > 2}


# The collector already drops war, crime, sport and unrest. This pass also drops
# politics, the red line in EDITORIAL_RULES, and wants a topic word in the headline.
POLITICAL = ["واشینگتن", "ترامپ", "بسنت", "امور خارجه", "وزیر خارجه", "رهبری", "انقلاب",
             "مذاکره", "تحریم", "قلدری", "آمریکا", "امریکا", "اروپا", "شورای امنیت", "ناتو",
             "حاکم ", "قاجار", "پهلوی", "سخنران", "آیین بزرگداشت", "مراسم"]


def eligible(it):
    from collect import TOPIC
    blob = it["title"] + " " + it.get("summary", "")
    if any(w in blob for w in POLITICAL):
        return False
    return any(t in it["title"] for t in TOPIC)


def seen_docs():
    """Everything already said, one token set per telegram post or earlier item."""
    docs = []
    for f in (ROOT / "telegram").glob("*.md"):
        docs.append((f.name, f.read_text(encoding="utf-8")))
    for r in jload(INDEX, []):
        docs += [("shorts " + r["date"], it["title"] + " " + it.get("meaning", "")) for it in r["items"]]
    docs += [("claims", t) for t in jload(CLAIMS, {"titles": []})["titles"]]
    return [(n, toks(d)) for n, d in docs]


def seen_text():
    """Everything already said, from the channel posts and earlier rounds."""
    parts = []
    for f in (ROOT / "telegram").glob("*.md"):
        parts.append(f.read_text(encoding="utf-8"))
    for r in jload(INDEX, []):
        for it in r["items"]:
            parts.append(it["title"] + " " + it.get("meaning", ""))
    c = jload(CLAIMS, {"urls": [], "titles": []})
    parts += c["titles"]
    return "\n".join(parts), set(c["urls"]) | {i["url"] for r in jload(INDEX, []) for i in r["items"]}


def overlap(title, docs):
    """Largest share of the headline's words found in any single earlier post."""
    t = toks(title)
    if len(t) < 3:
        return 0.0, ""
    return max(((len(t & d) / len(t), n) for n, d in docs), default=(0.0, ""))


def jalali(d):
    """Gregorian date to Jalali y/m/d; same arithmetic the press builder uses."""
    gy, gm, gd = d.year, d.month, d.day
    g = [0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334]
    gy2 = gy + 1 if gm > 2 else gy
    days = 355666 + 365 * gy + (gy2 + 3) // 4 - (gy2 + 99) // 100 + (gy2 + 399) // 400 + gd + g[gm - 1]
    jy = -1595 + 33 * (days // 12053)
    days %= 12053
    jy += 4 * (days // 1461)
    days %= 1461
    if days > 365:
        jy += (days - 1) // 365
        days = (days - 1) % 365
    jm, jd = (1 + days // 31, 1 + days % 31) if days < 186 else (7 + (days - 186) // 30, 1 + (days - 186) % 30)
    return jy, jm, jd


def pick(n):
    inbox = jload(INBOX, {"items": []})["items"]
    text, urls = seen_text()
    corpus = seen_docs()
    now = dt.datetime.now(dt.timezone.utc)
    out, per_src = [], {}
    rows = []
    for it in inbox:
        if it.get("used") or it["url"] in urls or not eligible(it):
            continue
        age = (now - dt.datetime.fromisoformat(it["published"])).total_seconds() / 3600
        if age > FRESH_H:
            continue
        ov = overlap(it["title"], corpus)[0]
        if ov >= 0.85:
            continue
        rows.append((it["weight"] - age / 100 - ov, it, ov))
    rows.sort(key=lambda r: -r[0])
    chosen = []
    for _, it, ov in rows:
        if per_src.get(it["src"], 0) >= 2:
            continue
        if any(len(toks(it["title"]) & toks(c["title"])) / max(1, len(toks(it["title"]))) > 0.5 for c in chosen):
            continue
        per_src[it["src"]] = per_src.get(it["src"], 0) + 1
        chosen.append(it)
        if len(chosen) >= n:
            break
    for i, it in enumerate(chosen):
        print(f"{i:2}  [{it['id']}] {it['src']} · {pick_icon(it['title'], it.get('summary', ''))}\n    {it['title']}\n    {it.get('summary', '')[:160]}\n    {it['url']}")


def build(draft_path, dry):
    d = jload(draft_path, None)
    assert d and d["slot"] in SLOTS, "draft needs a slot: am, noon or pm"
    inbox = jload(INBOX, {"items": []})
    by_id = {i["id"]: i for i in inbox["items"]}
    assert 3 <= len(d["items"]) <= 6, "three to six items"
    text, urls = seen_text()
    corpus = seen_docs()
    items = []
    for x in d["items"]:
        src = by_id[x["id"]]
        assert src["url"] not in urls, f"already posted: {x['title']}"
        ov, where = overlap(x["title"], corpus)
        assert ov < 0.85, f"already said in {where}: {x['title']}"
        if ov >= 0.6:
            print(f"CHECK: {ov:.0%} word overlap with {where}: {x['title']}")
        assert "*" not in x["title"] + x["meaning"], "no asterisks in posts"
        items.append({**x, "src": src["src"], "url": src["url"],
                      "icon": x.get("icon") or pick_icon(x["title"], src.get("summary", ""))})
    now = dt.datetime.now(dt.timezone(dt.timedelta(hours=3, minutes=30)))
    day = now.date()
    jy, jm, jd = jalali(day)
    FA_M = ["فروردین", "اردیبهشت", "خرداد", "تیر", "مرداد", "شهریور", "مهر", "آبان", "آذر", "دی", "بهمن", "اسفند"]
    fd = lambda s: str(s).translate(str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹"))
    wd = WD[day.weekday()]
    date_line = f"{wd} {fd(jd)} {FA_M[jm - 1]}"
    stem = f"{day.isoformat()}-{d['slot']}"
    png = f"shorts/{stem}.png"
    desk = d.get("desk", "markets")
    emoji = {"markets": "🔵", "tech": "🟣", "opportunity": "🟢"}.get(desk, "🔵")

    lines = [f"{emoji} خبرهای کوتاه · {date_line}", ""]
    for it in items:
        lines.append(f"🔹 {it['title']}\n{it['meaning']} ({it['src']})\n")
    lines.append("📄 همه‌ی نوبت‌ها: https://ditoman.com/shorts.html\n\n@Ditoman_tm")
    caption = "\n".join(lines)
    print(caption, f"\n--- {len(caption)} chars (limit {CAPTION_MAX})")
    assert len(caption) <= CAPTION_MAX, "caption too long: it would split into two messages"
    if dry:
        return
    roundup_items = [{"title": i["title"], "src": i["src"], "icon": i["icon"]} for i in items]
    render(roundup.build(roundup_items, desk, "خبرهای کوتاه", date_line), png)
    pathlib.Path(f"telegram/{stem}-shorts.md").write_text(f"image: {png}\n\n{caption}\n", encoding="utf-8")
    idx = jload(INDEX, [])
    idx.append({"date": day.isoformat(), "slot": d["slot"], "jalali": f"{jy}/{jm:02}/{jd:02}",
                "weekday_fa": wd, "post": png, "items": [
                    {k: i.get(k, "") for k in ("title", "meaning", "title_en", "meaning_en", "src", "url", "icon")} for i in items]})
    jsave(INDEX, idx)
    claims = jload(CLAIMS, {"urls": [], "titles": []})
    claims["urls"] += [i["url"] for i in items]
    claims["titles"] += [i["title"] for i in items]
    jsave(CLAIMS, claims)
    ids = {x["id"] for x in d["items"]}
    for it in inbox["items"]:
        if it["id"] in ids:
            it["used"] = True
    jsave(INBOX, inbox)
    print("built", png, f"telegram/{stem}-shorts.md")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("pick"); p.add_argument("--n", type=int, default=16)
    b = sub.add_parser("build"); b.add_argument("draft"); b.add_argument("--dry", action="store_true")
    a = ap.parse_args()
    pick(a.n) if a.cmd == "pick" else build(a.draft, a.dry)
