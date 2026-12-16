"""Research probe for PLAN-2027-Q1, manager item 3 (multi-source prices). Changes nothing on the site.

Asks every candidate source for every item, and records per answer: the value (Iran items in toman,
world items in USD), the source's own quote time when it gives one, the response time, and any error.
One JSON line per (sample, source). Run repeatedly (--minutes, --every) to see how often each source
moves and how far sources sit from each other. Results go to a GitHub Actions artifact, never to the repo.
"""
import argparse, csv, http.cookiejar, io, json, re, sys, time, datetime, urllib.parse, urllib.request
from zoneinfo import ZoneInfo

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36"
TEH = ZoneInfo("Asia/Tehran")
UTC = datetime.timezone.utc
FA = str.maketrans("۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩", "01234567890123456789")

def fetch(url, data=None, headers=None, opener=None, timeout=20):
    h = {"User-Agent": UA, "Accept": "application/json,text/html;q=0.9,*/*;q=0.8"}
    h.update(headers or {})
    if isinstance(data, dict):
        data = urllib.parse.urlencode(data).encode()
    req = urllib.request.Request(url, data=data, headers=h)
    t0 = time.monotonic()
    with (opener or urllib.request.build_opener()).open(req, timeout=timeout) as r:
        body = r.read().decode("utf-8", "replace")
        return body, round(time.monotonic() - t0, 2), r.status

def num(s):
    if s in (None, ""):
        return None
    s = str(s).translate(FA)
    s = re.sub(r"[^\d.\-]", "", s)
    try:
        return float(s)
    except ValueError:
        return None

def iso_ms(ms):
    return datetime.datetime.fromtimestamp(float(ms) / 1000, UTC).isoformat(timespec="seconds")

def iso_s(s):
    return datetime.datetime.fromtimestamp(float(s), UTC).isoformat(timespec="seconds")

def tehran(stamp):
    try:
        return datetime.datetime.fromisoformat(stamp).replace(tzinfo=TEH).astimezone(UTC).isoformat(timespec="seconds")
    except Exception:
        return None

# ------------------------------------------------------------------ sources
# each returns (items, latency, raw_sample); items = {item: {"v": value, "ts": iso or None}}

def s_tgju():
    body, lat, _ = fetch("https://call1.tgju.org/ajax.json")
    cur = json.loads(body).get("current", {})
    codes = {"usd": "price_dollar_rl", "eur": "price_eur", "cny": "price_cny", "aed": "price_aed", "try": "price_try",
             "gbp": "price_gbp", "usdt": "crypto-tether-irr", "gold18": "geram18", "coin_emami": "sekee",
             "coin_bahar": "sekeb", "coin_half": "nim", "coin_quarter": "rob", "coin_gerami": "gerami",
             "ounce": "ons", "silver": "silver", "brent": "oil_brent", "wti": "oil", "btc": "crypto-bitcoin"}
    world = {"ounce", "silver", "brent", "wti", "btc"}
    out = {}
    for item, code in codes.items():
        it = cur.get(code)
        if not it:
            continue
        v = num(it.get("p"))
        if v is None:
            continue
        out[item] = {"v": v if item in world else v / 10, "ts": tehran(it.get("ts")) if it.get("ts") else None, "code": code}
    keys = sorted(k for k in cur if re.search(r"tether|usdt|silver|oil|brent|bitcoin|ons|try|gbp|lira|pound", k))
    u = cur.get("price_dollar_rl") or {}
    return out, lat, {"usd_time_fields": {k: u.get(k) for k in ("t", "ts", "t-g", "h", "l")}}

def s_bonbast():
    jar = http.cookiejar.CookieJar()
    op = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(jar))
    page, lat1, _ = fetch("https://bonbast.com/", opener=op, headers={"Accept": "text/html"})
    m = (re.search(r"""\$\.post\(\s*['"]/json['"]\s*,\s*\{\s*data\s*:\s*['"]([^'"]+)['"]""", page)
         or re.search(r"""data\s*:\s*['"]([A-Za-z0-9+/=_\-]{20,})['"]""", page))
    if not m:
        bits = []
        for kw in ("/json", "$.post", "usd1", "id=\"usd", "US Dollar", "param"):
            i = page.find(kw)
            if i >= 0:
                bits.append(f"{kw}: {page[max(0, i - 250):i + 250]!r}")
        raise RuntimeError(f"token not found (page {len(page)} chars) " + " || ".join(bits)[:2500])
    body, lat2, _ = fetch("https://bonbast.com/json", data={"data": m.group(1), "webdriver": "false"}, opener=op,
                          headers={"Referer": "https://bonbast.com/", "X-Requested-With": "XMLHttpRequest",
                                   "Origin": "https://bonbast.com"})
    j = json.loads(body)
    # bonbast quotes toman; "1" = sell, "2" = buy
    keys = {"usd": "usd1", "eur": "eur1", "cny": "cny1", "aed": "aed1", "try": "try1", "gbp": "gbp1",
            "gold18": "gol18", "coin_emami": "emami1", "coin_bahar": "azadi1", "coin_half": "half1",
            "coin_quarter": "quarter1", "coin_gerami": "gerami1", "ounce": "ounce", "btc": "bitcoin", "usdt": "usdt1"}
    ts = None
    for k in ("last_modified", "created"):
        if j.get(k):
            ts = str(j[k]); break
    out = {}
    for item, k in keys.items():
        v = num(j.get(k))
        if v:
            out[item] = {"v": v, "ts": ts, "code": k}
    return out, round(lat1 + lat2, 2), {"keys": sorted(j)[:120], "time_fields": {k: j.get(k) for k in ("last_modified", "created", "time")}}

def s_nobitex():
    out, lat = {}, 0
    for sym, item, div in (("USDTIRT", "usdt", 10), ("BTCUSDT", "btc", 1)):
        body, l, err = None, 0, None
        for host in ("api.nobitex.ir", "apiv2.nobitex.ir", "api.nobitex.net"):
            try:
                body, l, _ = fetch(f"https://{host}/v3/orderbook/{sym}"); break
            except Exception as e:
                err = e
        if body is None:
            raise RuntimeError(f"all nobitex hosts failed: {err!r}")
        lat += l
        j = json.loads(body)
        v = num(j.get("lastTradePrice"))
        if v:
            out[item] = {"v": v / div, "ts": iso_ms(j["lastUpdate"]) if j.get("lastUpdate") else None}
    return out, round(lat, 2), None

def s_wallex():
    body, lat, _ = fetch("https://api.wallex.ir/v1/markets")
    sy = json.loads(body)["result"]["symbols"]
    out = {}
    for sym, item in (("USDTTMN", "usdt"), ("BTCUSDT", "btc")):
        s = sy.get(sym)
        if s and num((s.get("stats") or {}).get("lastPrice")):
            out[item] = {"v": num(s["stats"]["lastPrice"]), "ts": None}
    return out, lat, None

def s_bitpin():
    body, lat, _ = fetch("https://api.bitpin.ir/api/v1/mkt/tickers/")
    j = json.loads(body)
    rows = j if isinstance(j, list) else j.get("results") or j.get("data") or []
    out = {}
    for r in rows:
        sym = str(r.get("symbol", "")).upper()
        if sym in ("USDT_IRT", "BTC_USDT"):
            ts = r.get("timestamp")
            out["usdt" if sym.startswith("USDT") else "btc"] = {"v": num(r.get("price")), "ts": iso_s(ts) if ts else None}
    return out, lat, None if out else {"sample": str(rows[:2])[:400]}

def s_ramzinex():
    body, lat, _ = fetch("https://publicapi.ramzinex.com/exchange/api/v1.0/exchange/pairs")
    rows = json.loads(body).get("data") or []
    out = {}
    for r in rows:
        sym = str(r.get("tv_symbol", {}).get("ramzinex") if isinstance(r.get("tv_symbol"), dict) else r.get("tv_symbol") or "").lower()
        en = (str(r.get("base_currency_symbol", {}).get("en", "")) + "/" + str(r.get("quote_currency_symbol", {}).get("en", ""))).lower() \
            if isinstance(r.get("base_currency_symbol"), dict) else ""
        price = num((r.get("financial") or {}).get("last24h", {}).get("close")) if isinstance(r.get("financial"), dict) else None
        if en == "usdt/irr" or sym == "usdtirr":
            if price: out["usdt"] = {"v": price / 10, "ts": None}
        if en == "btc/usdt" or sym == "btcusdt":
            if price: out["btc"] = {"v": price, "ts": None}
    return out, lat, None if out else {"sample": str(rows[:1])[:600]}

def s_yahoo():
    out, lat = {}, 0
    for item, sym in (("ounce", "GC=F"), ("silver", "SI=F"), ("brent", "BZ=F"), ("wti", "CL=F"), ("btc", "BTC-USD")):
        try:
            body, l, _ = fetch(f"https://query1.finance.yahoo.com/v8/finance/chart/{urllib.parse.quote(sym)}?range=1d&interval=5m")
            lat += l
            m = json.loads(body)["chart"]["result"][0]["meta"]
            out[item] = {"v": m["regularMarketPrice"], "ts": iso_s(m["regularMarketTime"]), "code": sym}
        except Exception:
            pass
    return out, round(lat, 2), None

def s_swissquote():
    out, lat = {}, 0
    for item, inst in (("ounce", "XAU/USD"), ("silver", "XAG/USD")):
        body, l, _ = fetch(f"https://forex-data-feed.swissquote.com/public-quotes/bboquotes/instrument/{inst}")
        lat += l
        best = None
        for plat in json.loads(body):
            for sp in plat.get("spreadProfilePrices", []):
                mid = (sp["bid"] + sp["ask"]) / 2
                if best is None or plat.get("ts", 0) > best[1]:
                    best = (mid, plat.get("ts", 0))
                break
        if best:
            out[item] = {"v": round(best[0], 4), "ts": iso_ms(best[1]) if best[1] else None}
    return out, round(lat, 2), None

def s_goldapi():
    out, lat = {}, 0
    for item, sym in (("ounce", "XAU"), ("silver", "XAG"), ("btc", "BTC")):
        body, l, _ = fetch(f"https://api.gold-api.com/price/{sym}")
        lat += l
        j = json.loads(body)
        if num(j.get("price")):
            out[item] = {"v": num(j["price"]), "ts": j.get("updatedAt")}
    return out, round(lat, 2), None

def s_stooq():
    out, lat = {}, 0
    for item, sym in (("ounce", "xauusd"), ("silver", "xagusd"), ("brent", "cb.f"), ("wti", "cl.f")):
        try:
            body, l, _ = fetch(f"https://stooq.com/q/l/?s={sym}&f=sd2t2ohlc&h&e=csv")
        except Exception:
            body, l, _ = fetch(f"https://stooq.pl/q/l/?s={sym}&f=sd2t2ohlc&h&e=csv")
        lat += l
        rows = list(csv.DictReader(io.StringIO(body)))
        if rows and num(rows[0].get("Close")):
            r = rows[0]
            ts = None
            try:  # stooq quotes in CET/CEST
                ts = datetime.datetime.fromisoformat(f"{r['Date']}T{r['Time']}").replace(tzinfo=ZoneInfo("Europe/Warsaw")).astimezone(UTC).isoformat(timespec="seconds")
            except Exception:
                pass
            out[item] = {"v": num(r["Close"]), "ts": ts}
        elif not out:
            raise RuntimeError(f"stooq answer: {body[:160]!r}")
    return out, round(lat, 2), None

def s_goldprice():
    body, lat, _ = fetch("https://data-asg.goldprice.org/dbXRates/USD", headers={"Referer": "https://goldprice.org/"})
    j = json.loads(body)
    it = j["items"][0]
    ts = iso_ms(j["ts"]) if j.get("ts") else None
    return {"ounce": {"v": it["xauPrice"], "ts": ts}, "silver": {"v": it["xagPrice"], "ts": ts}}, lat, None

def s_coingecko():
    body, lat, _ = fetch("https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd&include_last_updated_at=true")
    b = json.loads(body)["bitcoin"]
    return {"btc": {"v": b["usd"], "ts": iso_s(b["last_updated_at"]) if b.get("last_updated_at") else None}}, lat, None

def s_coinbase():
    body, lat, _ = fetch("https://api.exchange.coinbase.com/products/BTC-USD/ticker")
    j = json.loads(body)
    return {"btc": {"v": num(j["price"]), "ts": j.get("time")}}, lat, None

def s_kraken():
    body, lat, _ = fetch("https://api.kraken.com/0/public/Ticker?pair=XBTUSD")
    r = json.loads(body)["result"]
    return {"btc": {"v": num(list(r.values())[0]["c"][0]), "ts": None}}, lat, None

def s_bitstamp():
    body, lat, _ = fetch("https://www.bitstamp.net/api/v2/ticker/btcusd/")
    j = json.loads(body)
    return {"btc": {"v": num(j["last"]), "ts": iso_s(j["timestamp"])}}, lat, None

def s_binance():
    body, lat, _ = fetch("https://data-api.binance.vision/api/v3/ticker/24hr?symbols=%5B%22BTCUSDT%22,%22PAXGUSDT%22%5D")
    out = {}
    for r in json.loads(body):
        item = "btc" if r["symbol"] == "BTCUSDT" else "ounce_paxg"
        out[item] = {"v": num(r["lastPrice"]), "ts": iso_ms(r["closeTime"])}
    return out, lat, None

def s_alanchand():
    """AlanChand home page (HTML). For each item: the number that recurs across the page's links to its own page."""
    body, lat, _ = fetch("https://alanchand.com/", headers={"Accept": "text/html"})
    paths = {"usd": "currencies-price/usd", "eur": "currencies-price/eur", "cny": "currencies-price/cny",
             "aed": "currencies-price/aed", "try": "currencies-price/try", "gbp": "currencies-price/gbp",
             "usdt": "crypto-price/usdt", "gold18": "gold-price/18ayar", "coin_emami": "gold-price/sekkeh",
             "coin_half": "gold-price/nim", "coin_quarter": "gold-price/rob", "silver": "gold-price/xag",
             "brent": "energy/brent-oil", "wti": "energy/wti-oil", "btc": "crypto-price/btc"}
    m = re.search(r'data-live-ts="(\d+)"', body)
    ts = iso_s(m.group(1)) if m else None
    out = {}
    for item, path in paths.items():
        votes, order = {}, []
        for occ in re.finditer(re.escape(f"alanchand.com/{path}\""), body):
            text = re.sub(r"<[^>]+>", " | ", body[occ.end():occ.end() + 900])[:300]
            seen = set()
            for nm in re.finditer(r"[۰-۹][۰-۹,٫.]*(?!\s*[٪%])", text):
                tok = nm.group(0).rstrip(",.")
                if len(tok) < 4 or tok in seen or text[nm.end():nm.end() + 1] in "٪%":
                    continue
                seen.add(tok); votes[tok] = votes.get(tok, 0) + 1
                if tok not in order: order.append(tok)
        if votes:
            best = max(order, key=lambda t: (votes[t], -order.index(t)))
            out[item] = {"v": num(best.replace("٫", ".")), "ts": ts, "votes": votes[best]}
    return out, lat, None

def s_tetherland():
    body, lat, _ = fetch("https://api.tetherland.com/currencies")
    j = json.loads(body)
    c = ((j.get("data") or {}).get("currencies") or {}).get("USDT") or {}
    v = num(c.get("price"))
    return ({"usdt": {"v": v, "ts": None}} if v else {}), lat, None if v else {"sample": body[:400]}

def html_probe(url):
    def f():
        body, lat, st = fetch(url, headers={"Accept": "text/html"})
        return {}, lat, {"status": st, "chars": len(body), "persian_digits": len(re.findall(r"[۰-۹]", body)),
                         "title": (re.search(r"<title>(.*?)</title>", body, re.S) or [None, ""])[1].strip()[:80]}
    return f

SOURCES = {
    "tgju": s_tgju, "alanchand": s_alanchand, "html:bonbast": html_probe("https://bonbast.com/"),  # its JSON is token-protected: not read without an agreement
    "tetherland": s_tetherland, "nobitex": s_nobitex, "wallex": s_wallex, "bitpin": s_bitpin,
    "ramzinex": s_ramzinex, "yahoo": s_yahoo, "swissquote": s_swissquote, "gold-api": s_goldapi, "stooq": s_stooq,
    "goldprice": s_goldprice, "coingecko": s_coingecko, "coinbase": s_coinbase, "kraken": s_kraken,
    "bitstamp": s_bitstamp, "binance-vision": s_binance,
    # reachability only (HTML pages, not parsed): would need a scraper and an agreement or key
    "html:tala.ir": html_probe("https://www.tala.ir/"), "html:estjt.ir": html_probe("https://www.estjt.ir/"),
    "html:navasan": html_probe("https://www.navasan.net/"),
    "html:arz.ir": html_probe("https://www.arz.ir/"),
}

def sample(n, debug):
    rows = []
    at = datetime.datetime.now(UTC).isoformat(timespec="seconds")
    for name, fn in SOURCES.items():
        row = {"n": n, "at": at, "source": name}
        try:
            items, lat, raw = fn()
            row.update(ok=bool(items) or name.startswith("html:"), latency_s=lat, items=items)
            if raw and (debug or not items):
                row["raw"] = raw
        except Exception as e:
            row.update(ok=False, error=repr(e)[:3000] if debug else repr(e)[:300])
        rows.append(row)
    return rows

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--minutes", type=float, default=0)
    ap.add_argument("--every", type=int, default=300)
    ap.add_argument("--out", default="probe.jsonl")
    ap.add_argument("--debug", action="store_true")
    a = ap.parse_args()
    end = time.monotonic() + a.minutes * 60
    n = 0
    with open(a.out, "a", encoding="utf-8") as f:
        while True:
            t0 = time.monotonic()
            rows = sample(n, a.debug)
            for r in rows:
                line = json.dumps(r, ensure_ascii=False)
                f.write(line + "\n")
                print("ROW " + line)  # also in the job log: artifacts are not reachable from the Claude session
            f.flush()
            print(rows[0]["at"], " ".join(f"{r['source']}:{'ok' if r['ok'] else 'X'}" for r in rows), flush=True)
            n += 1
            if time.monotonic() + a.every > end:
                break
            time.sleep(max(0, a.every - (time.monotonic() - t0)))

if __name__ == "__main__":
    main()
