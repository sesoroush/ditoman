#!/usr/bin/env python3
"""DITOMAN LIVE, phase 1 (test only): can we read the candidate feeds, and does a simple filter pick sensible news?

    python3 scripts/live/probe.py --rounds 5 --interval 900 --out live-report

What it does, with the Python standard library only (no AI model, no API key):
  1. For every source in scripts/live/sources.json, tries its feed URLs and keeps the first valid RSS/Atom feed.
     Records HTTP status, time, item count, newest/oldest dates and an estimate of items per day.
  2. Runs N rounds (default every 15 minutes). Each round reads the working feeds again and keeps only items not seen
     before: same link (tracking parameters removed) or a near-identical title (word overlap), also across sources.
  3. Sorts each new item into a Ditoman desk by keywords, drops topics outside Ditoman (politics, crime, sport...),
     scores what is left with simple rules, and picks at most ONE item per hour.
Writes <out>/report.md and <out>/report.json. Publishes nothing and commits nothing.
"""
import argparse, datetime as dt, email.utils, html, json, pathlib, re, sys, time
import urllib.error, urllib.parse, urllib.request
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parent
UA = "DitomanLiveProbe/0.1 (+https://ditoman.com; feed availability test)"
NOW = lambda: dt.datetime.now(dt.timezone.utc)

# ---------- fetching and parsing ----------
def fetch(url, timeout=25):
    t0 = time.time()
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/rss+xml, application/atom+xml, application/xml, text/xml, */*"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return {"status": r.status, "body": r.read(3_000_000), "final": r.geturl(), "ms": int((time.time() - t0) * 1000), "ctype": r.headers.get("Content-Type", "")}
    except urllib.error.HTTPError as e:
        return {"status": e.code, "error": f"HTTP {e.code}", "ms": int((time.time() - t0) * 1000)}
    except Exception as e:
        return {"status": 0, "error": type(e).__name__ + ": " + str(e)[:120], "ms": int((time.time() - t0) * 1000)}

local = lambda tag: tag.rsplit("}", 1)[-1].lower()

def text_of(el, *names):
    for c in el:
        if local(c.tag) in names:
            if local(c.tag) == "link" and not (c.text or "").strip():
                href = c.get("href")
                if href and c.get("rel", "alternate") == "alternate":
                    return href
                continue
            return (c.text or "").strip()
    return ""

def parse_date(s):
    if not s:
        return None
    s = s.strip()
    try:
        d = email.utils.parsedate_to_datetime(s)
    except Exception:
        d = None
    if d is None:
        try:
            d = dt.datetime.fromisoformat(s.replace("Z", "+00:00"))
        except Exception:
            return None
    if d.tzinfo is None:
        d = d.replace(tzinfo=dt.timezone.utc)
    return d.astimezone(dt.timezone.utc)

def strip_tags(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s or ""))).strip()

def parse_feed(body):
    try:
        root = ET.fromstring(body)
    except ET.ParseError:
        # some feeds have junk before the XML declaration
        i = body.find(b"<")
        root = ET.fromstring(body[i:])
    items = []
    for el in root.iter():
        if local(el.tag) not in ("item", "entry"):
            continue
        title = strip_tags(text_of(el, "title"))
        link = text_of(el, "link") or text_of(el, "guid", "id")
        date = parse_date(text_of(el, "pubdate", "published", "updated", "date"))
        summary = strip_tags(text_of(el, "description", "summary", "content"))[:400]
        if title and link:
            items.append({"title": title, "link": link.strip(), "date": date, "summary": summary})
    return items

# ---------- de-duplication ----------
FA_NORM = str.maketrans({"ي": "ی", "ك": "ک", "ة": "ه", "‌": " ", "ـ": ""})
STOP = set("و در به از که این با را برای است ها های یک تا بر آن the a an of to in on for and is are with as at by from".split())

def norm_link(u):
    p = urllib.parse.urlsplit(u)
    q = [(k, v) for k, v in urllib.parse.parse_qsl(p.query) if not k.lower().startswith(("utm_", "fbclid", "ref"))]
    return urllib.parse.urlunsplit((p.scheme.lower(), p.netloc.lower().removeprefix("www."), p.path.rstrip("/"), urllib.parse.urlencode(q), ""))

def words(t):
    t = t.translate(FA_NORM).lower()
    return {w for w in re.findall(r"[\w؀-ۿ]+", t) if len(w) > 1 and w not in STOP}

def similar(a, b):
    if not a or not b:
        return 0.0
    return len(a & b) / len(a | b)

# ---------- desks and filter (simple rules; the AI step comes later) ----------
DESKS = {
    "markets": ["دلار", "ارز", "طلا", "سکه", "بورس", "تورم", "بانک مرکزی", "نرخ بهره", "بازار", "قیمت", "صادرات", "واردات", "اقتصاد",
                "inflation", "interest rate", "central bank", "economy", "market", "stocks", "gdp", "tariff", "trade", "oil price"],
    "crypto": ["بیت کوین", "بیت‌کوین", "رمزارز", "ارز دیجیتال", "بلاکچین", "اتریوم", "bitcoin", "crypto", "blockchain", "ethereum", "stablecoin", "etf"],
    "technology": ["هوش مصنوعی", "فناوری", "استارتاپ", "اینترنت", "تراشه", "نرم افزار", "نرم‌افزار", "گوشی", "دانش بنیان", "دانش‌بنیان",
                   "ai ", "artificial intelligence", "startup", "chip", "semiconductor", "software", "robot", "quantum", "openai", "nvidia"],
    "science": ["پژوهش", "دانشمندان", "دانشگاه", "فضا", "ناسا", "سلامت", "پزشکی", "درمان", "research", "scientists", "university", "space",
                "nasa", "study", "medicine", "health", "climate", "satellite"],
    "energy": ["انرژی", "برق", "نفت", "گاز", "خورشیدی", "باتری", "energy", "electricity", "solar", "battery", "oil", "gas", "nuclear", "hydrogen"],
}
# Manager's standing rule (4 Dec 2026, EDITORIAL_RULES "no political content"): Ditoman does not cover politics.
# Anything about politics, the government, the state, the religious establishment, opposition or regime change, any named
# politician or official, or a country's political or legal positions is dropped, whatever its score. Also off-topic: crime,
# accidents, war and security, sport, celebrity.
POLITICS = ["سیاسی", "سیاست", "دولت", "حاکمیت", "نظام", "رهبر", "رهبری", "ولایت", "روحانی", "روحانیت", "مرجع تقلید", "امام جمعه",
            "حوزه علمیه", "مجلس", "نماینده", "انتخابات", "رئیس جمهور", "رئیس‌جمهور", "وزیر", "سخنگو", "دادگاه", "حکم", "اعدام",
            "زندان", "بازداشت", "اعتراض", "تجمع", "براندازی", "اپوزیسیون", "رژیم", "تحریم‌های", "مذاکرات", "دیپلماسی", "سفیر",
            "سپاه", "بسیج", "ارتش", "نظامی", "موشک", "پهپاد", "حمله", "جنگ", "اسرائیل", "حماس", "حزب‌الله", "حزب الله", "ترامپ",
            "نتانیاهو", "پوتین", "طالبان", "داعش", "قانون اساسی", "حقوق بشر", "حجاب",
            "politic", "government", "regime", "parliament", "election", "president", "minister", "senator", "congress", "supreme leader",
            "ayatollah", "cleric", "khamenei", "opposition", "protest", "sanction talks", "diplomat", "embassy", "ambassador", "court ruling",
            "lawsuit", "prison", "arrest", "execution", "human rights", "military", "missile", "drone strike", "war", "attack", "airstrike",
            "israel", "hamas", "hezbollah", "trump", "netanyahu", "putin", "taliban", "irgc", "hijab"]
OUT_OF_SCOPE = POLITICS + ["فوتبال", "لیگ", "قتل", "تصادف", "سریال", "بازیگر", "football", "soccer", "murder", "celebrity", "shooting"]
IRAN = ["ایران", "تهران", "iran", "iranian", "tehran"]

def desk_of(item):
    t = " " + (item["title"] + " " + item["summary"]).translate(FA_NORM).lower() + " "
    if any(k.translate(FA_NORM).lower() in t for k in POLITICS):
        item["dropped"] = "politics"
        return None, 0
    if any(k.translate(FA_NORM).lower() in t for k in OUT_OF_SCOPE):
        item["dropped"] = "off-topic"
        return None, 0
    hits = {d: sum(1 for k in ks if k.translate(FA_NORM).lower() in t) for d, ks in DESKS.items()}
    best = max(hits, key=hits.get)
    return (best, hits[best]) if hits[best] else (None, 0)

def score(item, src, coverage):
    desk, hits = item["desk"], item["hits"]
    s = min(40, 20 + 10 * hits) if desk else 0
    age_h = (NOW() - item["date"]).total_seconds() / 3600 if item["date"] else 6
    s += 20 if age_h <= 1 else 12 if age_h <= 3 else 5 if age_h <= 12 else 0
    s += 15 if src["kind"] == "primary" else 0
    s += min(15, 5 * (coverage - 1))
    t = (item["title"] + " " + item["summary"]).lower()
    s += 10 if any(k in t for k in IRAN) else 0
    return s

# ---------- main ----------
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rounds", type=int, default=1)
    ap.add_argument("--interval", type=int, default=900)
    ap.add_argument("--out", default="live-report")
    a = ap.parse_args()
    out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True)
    sources = json.loads((pathlib.Path(__import__("os").environ.get("LIVE_SOURCES", ROOT / "sources.json"))).read_text(encoding="utf-8"))["sources"]

    # 1. availability
    table = []
    for s in sources:
        row = {"id": s["id"], "name": s["name"], "lang": s["lang"], "kind": s["kind"], "topics": s["topics"], "tried": []}
        for url in s["feeds"]:
            r = fetch(url)
            attempt = {"url": url, "status": r["status"], "ms": r["ms"], "error": r.get("error", "")}
            if r.get("body"):
                try:
                    items = parse_feed(r["body"])
                except Exception as e:
                    items, attempt["error"] = [], "not a feed: " + type(e).__name__
                if items:
                    dates = sorted(i["date"] for i in items if i["date"])
                    span_h = (dates[-1] - dates[0]).total_seconds() / 3600 if len(dates) > 1 else None
                    row.update(ok=True, feed=url, items=len(items), newest=dates[-1].isoformat() if dates else None,
                               oldest=dates[0].isoformat() if dates else None,
                               newest_age_h=round((NOW() - dates[-1]).total_seconds() / 3600, 1) if dates else None,
                               per_day=round(len(dates) / max(span_h, 1) * 24, 1) if span_h else None, ms=r["ms"])
                    row["tried"].append(attempt)
                    break
                attempt["error"] = attempt["error"] or "no items"
            row["tried"].append(attempt)
        row.setdefault("ok", False)
        table.append(row)
        errs = "; ".join(str(t["status"]) + " " + t["error"] for t in row["tried"] if t.get("error"))
        print(f"{'OK ' if row['ok'] else 'NO '} {s['id']:13} {row.get('items', 0):4} items  {row.get('per_day')}/day  {errs}", flush=True)

    # 2-3. rounds
    working = [(s, r["feed"]) for s, r in zip(sources, table) if r["ok"]]
    seen_links, clusters, rounds, picks = set(), [], [], []
    hour_start, hour_pick = None, None
    for n in range(a.rounds):
        if n:
            time.sleep(a.interval)
        t = NOW()
        new = []
        for s, url in working:
            r = fetch(url)
            if not r.get("body"):
                continue
            try:
                items = parse_feed(r["body"])
            except Exception:
                continue
            for it in items:
                if it["date"] and (t - it["date"]).total_seconds() > 24 * 3600:
                    continue   # only the last 24 hours count
                key = norm_link(it["link"])
                if key in seen_links:
                    continue
                seen_links.add(key)
                w = words(it["title"])
                for c in clusters:   # near-identical title already seen (same story, another source or a re-post)
                    if similar(w, c["words"]) >= 0.6:
                        c["sources"].add(s["id"]); c["dups"] += 1
                        break
                else:
                    it["desk"], it["hits"] = desk_of(it)
                    c = {"words": w, "sources": {s["id"]}, "dups": 0, "item": it, "src": s}
                    clusters.append(c)
                    new.append(c)
        kept = [c for c in new if c["item"]["desk"]]
        for c in kept:
            c["score"] = score(c["item"], c["src"], len(c["sources"]))
        kept.sort(key=lambda c: -c["score"])
        rounds.append({"at": t.isoformat(timespec="minutes"), "new": len(new), "in_scope": len(kept),
                       "by_desk": {d: sum(1 for c in kept if c["item"]["desk"] == d) for d in DESKS},
                       "dropped_out_of_scope": len(new) - len(kept),
                       "dropped_politics": sum(1 for c in new if c["item"].get("dropped") == "politics")})
        # at most one pick per hour: the best in-scope item seen since the hour started
        if hour_start is None or (t - hour_start).total_seconds() >= 3600:
            if hour_pick:
                picks.append(hour_pick)
            hour_start, hour_pick = t, None
        for c in kept:
            if c["score"] >= 45 and (hour_pick is None or c["score"] > hour_pick["score"]):
                hour_pick = c
        print(f"round {n + 1}: {len(new)} new, {len(kept)} in scope", flush=True)
    if hour_pick:
        picks.append(hour_pick)
    dup_total = sum(c["dups"] for c in clusters)
    multi = sum(1 for c in clusters if len(c["sources"]) > 1)

    def pick_row(c):
        i = c["item"]
        return {"score": c["score"], "desk": i["desk"], "source": c["src"]["name"], "also_in": sorted(c["sources"] - {c["src"]["id"]}),
                "title": i["title"], "link": i["link"], "date": i["date"].isoformat() if i["date"] else None}
    top = sorted((c for c in clusters if c.get("score") is not None), key=lambda c: -c["score"])[:15]
    report = {"generated": NOW().isoformat(timespec="minutes"), "rounds": rounds, "sources": table,
              "dedupe": {"stories": len(clusters), "duplicates_merged": dup_total, "stories_in_several_sources": multi},
              "picks_one_per_hour": [pick_row(c) for c in picks], "top_candidates": [pick_row(c) for c in top]}
    (out / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=1, default=str), encoding="utf-8")

    # markdown
    L = ["## DITOMAN LIVE — phase 1 probe (test only, nothing published)", "",
         f"Run: {report['generated']} UTC from a GitHub-hosted runner. Rounds: {len(rounds)}, every {a.interval // 60} min.", "",
         "### Sources", "", "| # | Source | Lang | Kind | Topics | Feed | Status | Items | Per day | Newest (h ago) | ms |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    for k, r in enumerate(table, 1):
        if r["ok"]:
            L.append(f"| {k} | {r['name']} | {r['lang']} | {r['kind']} | {r['topics']} | {r['feed']} | OK | {r['items']} | {r['per_day'] or '?'} | {r['newest_age_h'] if r['newest_age_h'] is not None else '?'} | {r['ms']} |")
        else:
            why = "; ".join(f"{t['status']} {t['error']}" for t in r["tried"])
            L.append(f"| {k} | {r['name']} | {r['lang']} | {r['kind']} | {r['topics']} | {r['tried'][0]['url']} | FAIL: {why} | 0 | | | |")
    ok = sum(1 for r in table if r["ok"])
    L += ["", f"Working: {ok} of {len(table)}.", "", "### Rounds", "", "| Time (UTC) | New items | In scope | Out of scope | " + " | ".join(DESKS) + " |",
          "|---|---|---|---|" + "---|" * len(DESKS)]
    for r in rounds:
        L.append(f"| {r['at'][11:16]} | {r['new']} | {r['in_scope']} | {r['dropped_out_of_scope']} | " + " | ".join(str(r["by_desk"][d]) for d in DESKS) + " |")
    L += ["", f"Dropped as political (manager's rule, EDITORIAL_RULES): {sum(r['dropped_politics'] for r in rounds)} items.", ""]
    L += ["", f"De-duplication: {len(clusters)} distinct stories; {dup_total} duplicates merged; {multi} stories carried by more than one source.", "",
          "### One pick per hour (simple rules, no AI)", ""]
    for p in report["picks_one_per_hour"]:
        L.append(f"- **{p['score']}** · {p['desk']} · {p['source']}{' (+' + ', '.join(p['also_in']) + ')' if p['also_in'] else ''}: [{p['title']}]({p['link']})")
    L += ["", "### Top candidates (for the editorial review of the filter)", ""]
    for p in report["top_candidates"]:
        L.append(f"- {p['score']} · {p['desk']} · {p['source']}: [{p['title']}]({p['link']})")
    (out / "report.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))


if __name__ == "__main__":
    main()
