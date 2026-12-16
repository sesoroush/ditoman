"""Live TSETMC fetch, once a day, for both the Telegram card and bourse.html (runs on GitHub, where tsetmc.com is reachable).

Writes $BOURSE_MW (market watch, not committed), $BOURSE_MW.meta.json (fetch time and trading session date, not
committed) and market/bourse/index.json (main index, only if the API answers). scripts/tse/refresh.py then puts the
rows into data/iran/tse, but only if they pass the empty/partial guard.

Exit 0: rows fetched. Exit 2: nothing usable (0 rows); the caller must not post or overwrite anything.
TSETMC from abroad can hang (16 Dec 2026, 00:15 Tehran: every request timed out for 45 minutes), so the whole fetch
has a time budget: once it is spent, no request is retried and the run ends with what it has.
"""
import datetime, json, os, pathlib, sys, urllib.request, time
ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT / "scripts" / "tse"))
from common import session_date  # noqa: E402
sys.argv = sys.argv[:1]
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36"
BUDGET = float(os.environ.get("BOURSE_BUDGET_S", "600"))   # seconds for the whole fetch
START = time.monotonic()


def left():
    return BUDGET - (time.monotonic() - START)


def get(url, timeout=90, tries=3):
    for i in range(tries):
        if left() <= 5:
            print("time budget spent, not requesting", url[:70]); return None
        try:
            rq = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json", "Referer": "https://main.tsetmc.com/"})
            with urllib.request.urlopen(rq, timeout=min(timeout, max(5, left()))) as r:
                return json.loads(r.read())
        except Exception as e:  # noqa
            print("retry", url[:70], e)
            if i + 1 < tries and left() > 3 * (i + 1):
                time.sleep(3 * (i + 1))
    return None


fetched = datetime.datetime.now(datetime.timezone.utc)
seen, rows = set(), []
for market in (0, 1, 2):
    q = "&".join(f"paperTypes[{i}]={t}" for i, t in enumerate(range(1, 10)))
    j = get(f"https://cdn.tsetmc.com/api/ClosingPrice/GetMarketWatch?market={market}&{q}&showTraded=false&withBestLimits=true")
    for r in (j or {}).get("marketwatch", []):
        if r["insCode"] not in seen:
            seen.add(r["insCode"]); rows.append(r)
print("rows", len(rows))
if not rows:
    print("NO DATA: TSETMC gave no rows; nothing is written"); sys.exit(2)
mw = pathlib.Path(os.environ["BOURSE_MW"])
mw.write_text(json.dumps({"marketwatch": rows}, ensure_ascii=False))
day, src = session_date(lambda url: get(url, 30, 2), rows)
meta = {"fetched_utc": fetched.isoformat(timespec="seconds"), "rows": len(rows), "session_date": day, "session_source": src}
pathlib.Path(str(mw) + ".meta.json").write_text(json.dumps(meta, ensure_ascii=False), encoding="utf-8")
print("meta", meta)
out = ROOT / "market" / "bourse"; out.mkdir(parents=True, exist_ok=True)
j = get("https://cdn.tsetmc.com/api/Index/GetIndexB1LastAll/All/1", 30, 2)
try:
    for x in (j or {}).get("indexB1", []):
        if "شاخص كل" in x.get("lVal30", "") and "هم" not in x.get("lVal30", "") and "فرابورس" not in x.get("lVal30", ""):
            (out / "index.json").write_text(json.dumps({"name": "شاخص کل", "value": x["xDrNivJIdx004"], "pct": x.get("xVarIdxJRfV"),
                                                         "fetched_utc": fetched.isoformat(timespec="seconds")}, ensure_ascii=False))
            print("index", x["lVal30"], x["xDrNivJIdx004"]); break
    else:
        print("index not found; keys", list(j or {})[:5])
except Exception as e:  # noqa
    print("index parse failed", e)
