"""Fetch market prices for the Ditoman daily report and write market/latest.json.

Runs on GitHub Actions (open internet). Every value records its source and
fetch time; anything that fails is recorded under "errors" instead of guessed.
"""
import json, re, sys, time, datetime, pathlib, urllib.request
from zoneinfo import ZoneInfo

UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36",
      "Accept": "application/json,text/html;q=0.9,*/*;q=0.8"}
OUT = pathlib.Path(__file__).resolve().parent.parent / "market" / "latest.json"
now = datetime.datetime.now(datetime.timezone.utc)
result = {"fetched_utc": now.isoformat(timespec="seconds"), "global": {}, "forex": {}, "iran": {}, "errors": {}}

def get(url, timeout=25):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode("utf-8", "replace")

def yahoo(symbol):
    j = json.loads(get(f"https://query1.finance.yahoo.com/v8/finance/chart/{symbol}?range=5d&interval=1d"))
    m = j["chart"]["result"][0]["meta"]
    price = m["regularMarketPrice"]
    prev = m.get("chartPreviousClose") or m.get("previousClose")
    closes = [c for c in j["chart"]["result"][0]["indicators"]["quote"][0]["close"] if c is not None]
    # previous trading day's close: second to last daily close when the last bar is today
    if len(closes) >= 2:
        prev = closes[-2]
    chg = (price - prev) / prev * 100 if prev else None
    return {"value": price, "prev": prev, "chg": chg, "source": f"Yahoo Finance {symbol}",
            "market_time_utc": datetime.datetime.fromtimestamp(m.get("regularMarketTime", 0), datetime.timezone.utc).isoformat(timespec="minutes")}

GLOBAL = {"btc": "BTC-USD", "gold": "GC=F", "silver": "SI=F", "copper": "HG=F", "brent": "BZ=F", "natgas": "NG=F",
          "wheat": "ZW=F", "corn": "ZC=F", "soybeans": "ZS=F"}  # grains in US cents/bushel; copper (COMEX) in USD/lb
FOREX = {"EUR/USD": "EURUSD=X", "GBP/USD": "GBPUSD=X", "USD/JPY": "JPY=X", "USD/CHF": "CHF=X", "USD/CNY": "CNY=X", "USD/TRY": "TRY=X"}

for key, sym in GLOBAL.items():
    try: result["global"][key] = yahoo(sym)
    except Exception as e: result["errors"][key] = repr(e)[:300]
for key, sym in FOREX.items():
    try: result["forex"][key] = yahoo(sym)
    except Exception as e: result["errors"][key] = repr(e)[:300]

# BTC cross-check from CoinGecko (24h change)
try:
    j = json.loads(get("https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd&include_24hr_change=true"))
    result["global"]["btc_coingecko"] = {"value": j["bitcoin"]["usd"], "chg": j["bitcoin"]["usd_24h_change"], "source": "CoinGecko (24h change)"}
except Exception as e:
    result["errors"]["btc_coingecko"] = repr(e)[:300]

# Zinc has no Yahoo futures symbol. Try TGJU's base-metals feed first, then Trading Economics (USD per tonne).
def zinc_tgju(cur):
    """TGJU carries several zinc quotes; 'base_global_zinc' tracks LME best. Record them all and pick by priority."""
    cands = {}
    for k, item in cur.items():
        if "zinc" not in k.lower(): continue
        try: v = float(re.sub(r"[^\d.]", "", str(item.get("p"))))
        except Exception: continue
        dp = item.get("dp"); dt = item.get("dt")
        chg = float(dp) * (-1 if dt == "low" else 1) if dp not in (None, "") else None
        cands[k] = {"value": v, "chg": chg, "t": item.get("t") or item.get("ts")}
    for k in ("basemetal-zinc", "base_global_zinc", "zinc", "base-us-zinc"):  # basemetal-zinc updates live (LME-tracking)
        c = cands.get(k)
        if c and 1500 < c["value"] < 8000:
            return {"value": c["value"], "chg": c["chg"], "source": f"TGJU {k}", "candidates": cands}
    raise RuntimeError(f"no plausible zinc quote, candidates={cands}")
def zinc_te():
    h = get("https://tradingeconomics.com/commodity/zinc")
    m = re.search(r'id="p"[^>]*>\s*([\d,\.]+)', h) or re.search(r'Zinc[^\n]{0,300}?(\d,\d{3}\.\d+)', h)
    if not m: raise RuntimeError("TE zinc price not found")
    v = float(m.group(1).replace(",", ""))
    if not 1500 < v < 8000: raise RuntimeError(f"TE zinc value implausible: {v}")
    mc = re.search(r'id="pch"[^>]*>\s*([-+]?[\d\.]+)%', h)
    return {"value": v, "chg": float(mc.group(1)) if mc else None, "source": "Trading Economics LME zinc"}

# The price pages (scripts/build_price_pages.py): the latest TGJU quote of every series in market/series, in the
# series' own unit and with TGJU's own time. A quote without a price or a time is left out, never guessed (24 Dec 2026).
def series_quotes(cur):
    from history import SERIES   # series key -> (TGJU code, description[, "usd"]); the rest are rial, kept in toman
    out = {}
    for key, spec in SERIES.items():
        item = cur.get(spec[0])
        stamp = str(item.get("ts") or "") if isinstance(item, dict) else ""
        digits = re.sub(r"[^\d.]", "", str(item.get("p"))) if stamp else ""
        if not digits or not re.fullmatch(r"\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}", stamp):
            continue
        value = float(digits) / (1 if len(spec) > 2 and spec[2] == "usd" else 10)
        if value <= 0:
            continue
        row = {"value": round(value, 4 if value < 10 else 2),
               "quoted_at": datetime.datetime.fromisoformat(stamp).replace(tzinfo=ZoneInfo("Asia/Tehran")).isoformat()}
        try:
            row["chg"] = float(item.get("dp")) * (-1 if item.get("dt") == "low" else 1)
        except (TypeError, ValueError):
            pass
        out[key] = row
    return out

# Iran open-market rates from TGJU (values in rial)
TGJU = {"usd": "price_dollar_rl", "eur": "price_eur", "aed": "price_aed", "cny": "price_cny", "gold18_gram": "geram18", "coin_emami": "sekee"}
try:
    raw = get("https://call1.tgju.org/ajax.json")
    j = json.loads(raw)
    cur = j.get("current", {})
    try:
        result["quotes"] = series_quotes(cur)
        print("price pages, quotes: " + "; ".join(f"{k} {q['value']:,} at {q['quoted_at'][:19]}" for k, q in result["quotes"].items()), file=sys.stderr)
    except Exception as e:   # the price pages then show the last daily close, as before
        result["errors"]["quotes"] = repr(e)[:300]
    try: result["global"]["zinc"] = zinc_tgju(cur)
    except Exception as e: result["errors"]["zinc_tgju"] = repr(e)[:600]
    try:
        te = zinc_te(); result["global"]["zinc_te"] = te
        z = result["global"].get("zinc")
        # prefer Trading Economics when TGJU is missing or clearly stale (>15% apart)
        if not z or abs(z["value"] - te["value"]) / te["value"] > 0.15:
            result["global"]["zinc"] = dict(te, tgju_candidates=(z or {}).get("candidates"))
    except Exception as e2: result["errors"]["zinc_te"] = repr(e2)[:300]
    for k, code in TGJU.items():
        item = cur.get(code)
        if not item:
            result["errors"][f"iran_{k}"] = f"code {code} missing"; continue
        num = lambda s: float(re.sub(r"[^\d.]", "", str(s))) if s not in (None, "") else None
        rial = num(item.get("p"))
        dp = item.get("dp"); dt = item.get("dt")
        chg = None
        if dp not in (None, ""):
            chg = float(dp) * (-1 if dt == "low" else 1)
        result["iran"][k] = {"value_rial": rial, "value_toman": rial / 10 if rial else None, "chg": chg,
                             "updated": item.get("t") or item.get("ts"), "source": f"TGJU {code}"}
        # TGJU supplies a Tehran-local calendar date as well as a display-only clock.
        stamp = item.get("ts")
        if isinstance(stamp, str) and re.fullmatch(r"\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}", stamp):
            try:
                local = datetime.datetime.fromisoformat(stamp).replace(tzinfo=ZoneInfo("Asia/Tehran"))
                result["iran"][k]["quoted_at"] = local.isoformat()
            except ValueError:
                pass
except Exception as e:
    result["errors"]["tgju"] = repr(e)[:300]

# Iran daily change: compare the current price with the previous day's close from TGJU history.
FA2EN = str.maketrans("۰۱۲۳۴۵۶۷۸۹", "0123456789")
def cell_num(c):
    c = re.sub(r"<[^>]+>", "", str(c)).translate(FA2EN)
    c = re.sub(r"[^\d.]", "", c)
    return float(c) if c else None
for k, code in TGJU.items():
    item = result["iran"].get(k)
    if not item: continue
    try:
        h = json.loads(get(f"https://api.tgju.org/v1/market/indicator/summary-table-data/{code}?lang=fa&order_dir=desc&draw=1&start=0&length=4"))
        rows = h.get("data") or []
        item["hist_raw"] = rows[:3]
        closes = [cell_num(r[3]) for r in rows if len(r) > 3]
        closes = [c for c in closes if c]
        cur = item["value_rial"]
        prev = None
        if closes:
            prev = closes[1] if (abs(closes[0] - cur) < 1e-6 and len(closes) > 1) else closes[0]
        if prev and cur:
            item["prev_rial"] = prev
            item["chg_hist"] = (cur - prev) / prev * 100
    except Exception as e:
        result["errors"][f"tgju_hist_{k}"] = repr(e)[:300]

# ---------- TMN: read the PancakeSwap V2 pool straight from BNB Smart Chain ----------
TMN = "0x86a56e59f22Eaf3867EEeB41fB9BfA81BacE790d"
WBNB = "0xbb4CdB9CBd36B01bD1cBaEBF2De08d9173bc095c"
FACTORY = "0xcA143Ce32Fe78f1f7019d7d551a6402fC5350c73"  # PancakeSwap V2
RPCS = ["https://bsc-dataseed.bnbchain.org", "https://bsc-rpc.publicnode.com", "https://bsc-dataseed1.defibit.io"]
def eth_call(to, data):
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": "eth_call", "params": [{"to": to, "data": data}, "latest"]}).encode()
    last = None
    for rpc in RPCS:
        try:
            req = urllib.request.Request(rpc, data=body, headers={"Content-Type": "application/json", "User-Agent": UA["User-Agent"]})
            with urllib.request.urlopen(req, timeout=20) as r:
                j = json.loads(r.read())
            if "result" in j: return j["result"]
            last = j
        except Exception as e:
            last = e
    raise RuntimeError(f"rpc failed: {last!r}")
pad = lambda a: a.lower().replace("0x", "").rjust(64, "0")
tmn = {"contract": TMN}
try:
    pair = "0x" + eth_call(FACTORY, "0xe6a43905" + pad(TMN) + pad(WBNB))[-40:]
    tmn["pair"] = pair
    if int(pair, 16) == 0:
        tmn["note"] = "no PancakeSwap V2 TMN/WBNB pair"
    else:
        token0 = "0x" + eth_call(pair, "0x0dfe1681")[-40:]
        res = eth_call(pair, "0x0902f1ac")[2:]
        r0, r1 = int(res[0:64], 16), int(res[64:128], 16)
        tmn_raw, bnb_raw = (r0, r1) if token0.lower() == TMN.lower() else (r1, r0)
        tmn_amt, bnb_amt = tmn_raw / 1e9, bnb_raw / 1e18          # TMN has 9 decimals, WBNB 18
        bnb_usd = yahoo("BNB-USD")["value"]
        tmn.update({"reserve_tmn": tmn_amt, "reserve_bnb": bnb_amt, "bnb_usd": bnb_usd,
                    "price_bnb": bnb_amt / tmn_amt if tmn_amt else None,
                    "price_usd": (bnb_amt / tmn_amt) * bnb_usd if tmn_amt else None,
                    "liquidity_usd": 2 * bnb_amt * bnb_usd, "source": "PancakeSwap V2 pool reserves (on-chain)"})
except Exception as e:
    result["errors"]["tmn_onchain"] = repr(e)[:300]
for name, url in [("dexscreener", f"https://api.dexscreener.com/latest/dex/tokens/{TMN}"),
                  ("geckoterminal", f"https://api.geckoterminal.com/api/v2/networks/bsc/tokens/{TMN}/pools")]:
    try:
        j = json.loads(get(url))
        tmn[name] = len(j.get("pairs") or []) if name == "dexscreener" else len(j.get("data") or [])
        if name == "geckoterminal" and j.get("data"):
            at = j["data"][0].get("attributes", {})
            tmn["gt_pool"] = at.get("address")
            tmn["volume_24h_usd"] = float((at.get("volume_usd") or {}).get("h24") or 0)
            pc = (at.get("price_change_percentage") or {}).get("h24")
            tmn["change_24h_pct"] = float(pc) if pc not in (None, "") else None
    except Exception as e:
        tmn[name] = f"error {repr(e)[:120]}"
result["tmn"] = tmn

# A source that failed this time: keep its last good value, with that value's own time, under "last_known"
# (PLAN-2027-Q1, task 1). The main sections stay exactly as fetched, so the daily report and Telegram never
# take an old number for a new one; only prices.html reads last_known, and shows its date. Kept for 30 days.
def carried(previous):
    keep = {}
    if not isinstance(previous, dict):
        return keep
    limit = now - datetime.timedelta(days=30)
    old_known = previous.get("last_known") or {}
    for sec in ("global", "forex", "iran"):
        for k, entry in list((old_known.get(sec) or {}).items()) + list((previous.get(sec) or {}).items()):
            if k in result[sec] or not isinstance(entry, dict):
                continue
            entry = dict(entry)
            as_of = entry.get("as_of") or entry.get("quoted_at") or entry.get("market_time_utc") or previous.get("fetched_utc")
            try:
                when = datetime.datetime.fromisoformat(str(as_of).replace("Z", "+00:00"))
            except ValueError:
                continue
            if when.tzinfo is None or when < limit:
                continue
            entry["as_of"] = when.isoformat()
            keep.setdefault(sec, {})[k] = entry   # the main section wins over an older last_known copy
    return keep

try:
    _known = carried(json.loads(OUT.read_text(encoding="utf-8")))
except (OSError, ValueError):
    _known = {}
if _known:
    result["last_known"] = _known

OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(result, ensure_ascii=False, indent=2))
