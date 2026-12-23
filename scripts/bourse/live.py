"""Near-live Tehran Stock Exchange and Fara Bourse data for bourse.html (run by bourse-live.yml, in a loop
through the trading session).

Writes market/bourse/live.json, a small file the page reads in the browser:
  {"v": 1, "source": "tsetmc" | "rahavard", "basis": "close" | "last", "session_date": "YYYY-MM-DD",
   "fetched_utc": "...", "index": {"tedpix": {"v": .., "p": ..}, "equal": {...}, "ifb": {...}},
   "rows": {"<symbol>": [price in toman, day change in percent, traded value in billion toman]}}
Only symbols of data/iran/tse/stocks.json are in "rows". A symbol that did not trade in that session has
[its last known price, null, 0], so the page says "no trade" and never shows an old change as today's.

Sources, in order: TSETMC (official; from abroad it usually does not answer, so one short request decides), then
Rahavard 365 public market-data JSON. basis "close" = closing price (TSETMC); basis "last" = last trade (Rahavard's
real_close_price is the last trade). The page names the source and the basis.

Nothing is guessed: the session date comes from the source. The file is left as it is when no source answers, when
too few symbols have traded (LIVE_MIN_ROWS), when the answer is older than the file, or when nothing changed.
Exit 0 = file written, 3 = nothing new, 2 = no source answered.  --print = test only: show the result, write nothing.
"""
import datetime, json, os, pathlib, sys, time, urllib.request
ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
OUT = ROOT / "market" / "bourse" / "live.json"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36"
TSE = "https://cdn.tsetmc.com/api/"
RHV = "https://rahavard365.com/api/v2/market-data/"
MIN_ROWS = int(os.environ.get("LIVE_MIN_ROWS", "150"))
PRINT = "--print" in sys.argv


def get(url, timeout, tries, referer):
    for i in range(tries):
        try:
            rq = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json", "Referer": referer})
            with urllib.request.urlopen(rq, timeout=timeout) as r:
                return json.loads(r.read())
        except Exception as e:  # noqa
            print("retry", url[:70], str(e)[:80], flush=True)
            if i + 1 < tries:
                time.sleep(2 * (i + 1))
    return None


def fix(s):
    return " ".join((s or "").replace("ي", "ی").replace("ك", "ک").replace("\u200c", " ").split())


def key(sym):   # exactly the symbol text bourse_hall.py puts in the page
    return " ".join((sym or "").replace("ي", "ی").replace("ك", "ک").split())


def companies():
    cs = json.loads((ROOT / "data/iran/tse/stocks.json").read_text(encoding="utf-8"))["companies"]
    return {c["insCode"]: c for c in cs}, {fix(c["sym"]): c for c in cs}


def row(price_rial, prev_rial, value_rial):
    return [round(price_rial / 10, 1), round((price_rial - prev_rial) / prev_rial * 100, 2), round((value_rial or 0) / 10 / 1e9, 2)]


def pick(named):
    """Main index, equal-weight index and Fara Bourse index from a list of (name, value, percent)."""
    out = {}
    for name, v, p in named:
        n = fix(name)
        if not v or "شاخص" not in n and "کل" not in n:
            continue
        if "صکوک" in n or "قیمت" in n:
            continue
        ifb, eq = "فرابورس" in n, "هم وزن" in n or "هم‌وزن" in n
        k = None if (ifb and eq) else "ifb" if ifb else "equal" if eq else "tedpix" if "کل" in n else None
        if k and k not in out:
            out[k] = {"v": round(float(v), 1), "p": None if p is None else round(float(p), 2)}
    return out


SKIP = pathlib.Path(os.environ.get("RUNNER_TEMP", "/tmp")) / "tsetmc-skip-until"


def tsetmc():
    """None when it does not answer; it is then left alone for half an hour (each try costs up to a minute)."""
    try:
        if time.time() < float(SKIP.read_text()):
            print("TSETMC did not answer a short while ago: not asked this round"); return None
    except Exception:
        pass
    res = tsetmc_ask()
    if res is None:
        SKIP.write_text(str(time.time() + 1800))
    return res


def tsetmc_ask():
    ref = "https://main.tsetmc.com/"
    ov = get(TSE + "MarketData/GetMarketOverview/1", 10, 1, ref)
    if not ov:
        return None
    ov = ov.get("marketOverview") or {}
    d = str(ov.get("marketActivityDEven") or ov.get("lastDataDEven") or "")
    if len(d) != 8 or not d.isdigit():
        print("TSETMC gives no session date"); return None
    day = f"{d[:4]}-{d[4:6]}-{d[6:]}"
    by_code, _ = companies()
    q = "&".join(f"paperTypes[{i}]={t}" for i, t in enumerate(range(1, 10)))
    rows = {}
    for market in (0, 1, 2):
        j = get(f"{TSE}ClosingPrice/GetMarketWatch?market={market}&{q}&showTraded=false&withBestLimits=true", 45, 2, ref)
        if market == 0 and not j:
            return None
        for r in (j or {}).get("marketwatch", []):
            c = by_code.get(r.get("insCode"))
            if c and r.get("py") and r.get("pcl") and r.get("qtc") and r.get("ztt"):
                rows[key(c["sym"])] = row(r["pcl"], r["py"], r["qtc"])
            elif c and r.get("pcl"):
                rows.setdefault(key(c["sym"]), [round(r["pcl"] / 10, 1), None, 0])
    j = get(TSE + "Index/GetIndexB1LastAll/All/1", 20, 2, ref) or {}
    idx = pick((x.get("lVal30"), x.get("xDrNivJIdx004"), x.get("xVarIdxJRfV")) for x in j.get("indexB1", []))
    return {"source": "tsetmc", "basis": "close", "session_date": day, "index": idx, "rows": rows}


def rahavard():
    ref = "https://rahavard365.com/stock"
    data = (get(RHV + "stocks?last_trade=any", 30, 3, ref) or {}).get("data") or []
    if len(data) < 300:
        print("Rahavard rows", len(data)); return None
    if PRINT:
        print("ROW", json.dumps(data[0], ensure_ascii=False)[:1500])
    day = max(str(r.get("trade_date_time"))[:10] for r in data)
    _, by_sym = companies()
    rows = {}
    for r in data:
        c, last, chg = by_sym.get(fix(r.get("name"))), r.get("real_close_price"), r.get("real_close_price_change")
        if not c or not last:
            continue
        if chg is None or last - chg <= 0 or str(r.get("trade_date_time"))[:10] != day:
            rows.setdefault(key(c["sym"]), [round(last / 10, 1), None, 0])   # no trade in this session
        else:
            rows[key(c["sym"])] = row(last, last - chg, r.get("value"))
    xs = (get(RHV + "indexes", 20, 2, ref) or {}).get("data") or []
    if PRINT and xs:
        print("INDEX", json.dumps(xs[0], ensure_ascii=False)[:800])
    named = []
    for x in xs:
        d = str(x.get("value_data_time"))[:10]
        if d < day or not x.get("close_value"):
            continue
        # stamped after the session (a day without trading): the value is still that session's, the change is not
        p = x.get("close_value_change_percent") if d == day else None
        named.append((x.get("title") or x.get("short_title"), x["close_value"], None if p is None else p * 100))
    named.sort(key=lambda n: len(n[0] or ""))   # "شاخص کل بورس" before its longer relatives
    return {"source": "rahavard", "basis": "last", "session_date": day, "index": pick(named), "rows": rows}


def traded(rows):
    return sum(1 for r in (rows or {}).values() if r[1] is not None)


def main():
    new = None
    for fn in (tsetmc, rahavard):
        t = time.monotonic()
        try:
            res = fn()
        except Exception as e:  # noqa
            print(fn.__name__, "failed:", repr(e)[:200]); res = None
        print(f"{fn.__name__}: {'no answer' if res is None else (res['session_date'], traded(res['rows']), len(res['rows']), res['index'])} in {time.monotonic() - t:.0f}s", flush=True)
        if res is not None:
            new = res; break
    if new is None:
        print("NO SOURCE ANSWERED"); return 2
    if PRINT:
        print("SAMPLE", json.dumps(dict(list(new["rows"].items())[:5]), ensure_ascii=False)); return 0
    try:
        old = json.loads(OUT.read_text(encoding="utf-8"))
    except Exception:
        old = {}
    n = traded(new["rows"])
    if n < MIN_ROWS:
        print(f"only {n} symbols traded in {new['session_date']}: file left as it is"); return 3
    if old.get("session_date", "") > new["session_date"]:
        print("answer is older than the file: left as it is"); return 3
    if all(old.get(k) == new[k] for k in ("source", "session_date", "index", "rows")):
        print("no change"); return 3
    if old.get("session_date") == new["session_date"] and n < 0.8 * traded(old.get("rows")):
        print(f"partial answer ({n} traded, file has {traded(old['rows'])}): left as it is"); return 3
    out = {"v": 1, "source": new["source"], "basis": new["basis"], "session_date": new["session_date"],
           "fetched_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
           "index": new["index"], "rows": new["rows"]}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    tmp = OUT.with_suffix(".tmp")
    tmp.write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    tmp.replace(OUT)
    print("WROTE", new["source"], new["session_date"], n, "traded of", len(new["rows"])); return 0


if __name__ == "__main__":
    sys.exit(main())
