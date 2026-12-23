"""Live Tehran-exchange fetch for the bourse summary (runs on GitHub).

Two sources, in order:
  1. TSETMC, the official one. From abroad it often does not answer at all (16-21 Dec 2026: every request timed out),
     so one short request decides whether it is worth asking for the full market watch.
  2. Rahavard 365, public market-data JSON (the same instruments, with the time of each last trade).
Writes $BOURSE_MW (rows + source + basis + session date, not committed) and market/bourse/index.json.

basis "close": price = TSETMC closing price (weighted average). basis "last": price = last trade; Rahavard's
real_close_price is the LAST TRADE, not the closing price (value/volume differs from it), and build.py labels it so.
Only data of today's session (Tehran date) is accepted. Exit 0 = fresh data, 2 = no source answered (try again from
another runner), 4 = a source answered but there is no session today (holiday / not opened yet).

For bourse.html (PLAN-2027-Q1, route D) the same fetch also writes $BOURSE_SITE when that variable is set: the newest
COMPLETED session a source has, whatever its date, for scripts/tse/refresh.py. It never changes the exit code, the card's
file or index.json, so the Telegram card behaves the same with or without it."""
import datetime, json, os, pathlib, sys, time, urllib.request
ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
OUT = ROOT / "market" / "bourse"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36"
TODAY = (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=3, minutes=30)).date().isoformat()
TSE = "https://cdn.tsetmc.com/api/"
RHV = "https://rahavard365.com/api/v2/market-data/"
SITE = os.environ.get("BOURSE_SITE")


def get(url, timeout, tries, referer):
    for i in range(tries):
        try:
            rq = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json", "Referer": referer})
            with urllib.request.urlopen(rq, timeout=timeout) as r:
                return json.loads(r.read())
        except Exception as e:  # noqa
            print("retry", url[:70], e, flush=True)
            if i + 1 < tries:
                time.sleep(3 * (i + 1))
    return None


def fix(s):
    return (s or "").replace("ي", "ی").replace("ك", "ک").replace("‌", " ").strip()


def tsetmc():
    """(rows, index, session date) or None when it does not answer."""
    ref = "https://main.tsetmc.com/"
    ov = get(TSE + "MarketData/GetMarketOverview/1", 12, 1, ref)
    if not ov:
        return None
    ov = ov.get("marketOverview") or {}
    d = str(ov.get("marketActivityDEven") or ov.get("lastDataDEven") or "")
    if len(d) != 8 or not d.isdigit():
        print("TSETMC gives no session date; keys", sorted(ov)[:30]); return None
    day, seen, rows = f"{d[:4]}-{d[4:6]}-{d[6:]}", set(), []
    if day != TODAY and not SITE:
        return [], None, day
    q = "&".join(f"paperTypes[{i}]={t}" for i, t in enumerate(range(1, 10)))
    for market in (0, 1, 2):
        j = get(f"{TSE}ClosingPrice/GetMarketWatch?market={market}&{q}&showTraded=false&withBestLimits=true", 60, 2, ref)
        if market == 0 and not j:
            return None if day == TODAY else ([], None, day)
        for r in (j or {}).get("marketwatch", []):
            if r["insCode"] not in seen:
                seen.add(r["insCode"]); rows.append(r)
    idx = None
    for x in (get(TSE + "Index/GetIndexB1LastAll/All/1", 20, 2, ref) or {}).get("indexB1", []):
        n = fix(x.get("lVal30"))
        if "شاخص کل" in n and "هم" not in n and "فرابورس" not in n:
            idx = {"name": "شاخص کل", "value": x["xDrNivJIdx004"], "pct": x.get("xVarIdxJRfV")}; break
    return rows, idx, day


def rahavard():
    ref = "https://rahavard365.com/stock"
    j = get(RHV + "stocks?last_trade=any", 40, 3, ref)
    data = (j or {}).get("data") or []
    if len(data) < 300:
        print("Rahavard rows", len(data)); return None
    day = max(str(r.get("trade_date_time"))[:10] for r in data)
    if day != TODAY and not SITE:
        return [], None, day
    st = {fix(c["sym"]): c for c in json.loads((ROOT / "data/iran/tse/stocks.json").read_text(encoding="utf-8"))["companies"]}
    rows = []
    for r in data:
        c, last, chg = st.get(fix(r["name"])), r.get("real_close_price"), r.get("real_close_price_change")
        # a symbol that did not trade today keeps an old price: leave it out
        if not c or not last or chg is None or str(r.get("trade_date_time"))[:10] != day:
            continue
        rows.append(dict(insCode=c["insCode"], lva=r["name"], py=last - chg, pcl=last, pdv=last, qtc=r.get("value") or 0,
                         qtj=r.get("volume") or 0, ztt=0, pmx=r.get("high_price"), pmn=r.get("low_price"), flow=c["flow"]))
    idx = None
    for x in (get(RHV + "indexes", 30, 3, ref) or {}).get("data") or []:
        names = {fix(x.get("title")), fix(x.get("short_title"))}
        if any("کل" in n for n in names):
            print("INDEX", json.dumps(x, ensure_ascii=False))
        if names & {"شاخص کل", "شاخص کل بورس"} and str(x.get("value_data_time"))[:10] == day and x.get("close_value"):
            p = x.get("close_value_change_percent")
            idx = {"name": "شاخص کل", "value": x["close_value"], "pct": None if p is None else p * 100}
    return rows, idx, day


def save_site(name, basis, rows, idx, day):
    """The newest completed session, for bourse.html. The first source wins unless the second has a newer session."""
    now = datetime.datetime.now(datetime.timezone.utc)
    t = now + datetime.timedelta(hours=3, minutes=30)
    if len(rows) < 300 or not sum(r.get("qtc") or 0 for r in rows):
        print("site: no completed session with trades from", name); return
    if day == TODAY and (t.hour, t.minute) < (12, 45):
        print("site: today's session is still open; not used"); return
    p = pathlib.Path(SITE)
    if p.exists() and json.loads(p.read_text(encoding="utf-8"))["session_date"] >= day:
        return
    p.write_text(json.dumps({"source": name, "basis": basis, "session_date": day, "fetched_utc": now.isoformat(timespec="seconds"),
                             "index": idx, "marketwatch": rows}, ensure_ascii=False), encoding="utf-8")
    print("site:", name, "session", day, "rows", len(rows))


if SITE:
    pathlib.Path(SITE).unlink(missing_ok=True)
answered = False
for name, label, basis, fn in (("tsetmc", "TSETMC", "close", tsetmc), ("rahavard", "Rahavard 365", "last", rahavard)):
    t = time.monotonic(); res = fn()
    print(f"{label}: {'no answer' if res is None else (len(res[0]), res[1], res[2])} in {time.monotonic() - t:.0f}s", flush=True)
    if res is None:
        continue
    answered = True
    rows, idx, day = res
    if SITE:
        try:
            save_site(name, basis, rows, idx, day)
        except Exception as e:  # noqa  (the page must never stop the card)
            print("site: not written:", e)
        if day != TODAY:   # the card takes only today's session
            rows, idx = [], None
    if len(rows) < 300:
        continue
    OUT.mkdir(parents=True, exist_ok=True)
    p = OUT / "index.json"
    p.unlink(missing_ok=True)  # never show yesterday's index next to today's prices
    if idx:
        p.write_text(json.dumps(idx, ensure_ascii=False), encoding="utf-8")
    pathlib.Path(os.environ["BOURSE_MW"]).write_text(json.dumps(
        {"source": name, "basis": basis, "session_date": day, "marketwatch": rows}, ensure_ascii=False), encoding="utf-8")
    print("USING", label, "rows", len(rows)); sys.exit(0)
print("NO SESSION TODAY" if answered else "NO SOURCE ANSWERED"); sys.exit(4 if answered else 2)
