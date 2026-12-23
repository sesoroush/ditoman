"""Several sources for one price, combined (method: coordination/PRICE-SOURCES-2026-12.md on claude/q1-price-sources-probe).

fetch_prices.py reads TGJU, Yahoo and CoinGecko as before and then calls apply(). apply() asks the other sources at the
same moment and puts the MEDIAN of the sources that are left after the checks into the same fields as before:
  1. a source that does not answer (8 s, one retry) is left out; its last value stays in "sources" with its own time;
  2. a stale source is left out: with a reliable quote time, over 90 minutes behind the freshest source; for the Iran
     items (neither TGJU nor AlanChand gives a real quote time), a number that has not moved for 3 hours between
     09:00 and 20:00 Tehran while another source has;
  3. a reading over 20% away from both the last published price and another source is a misread page: left out;
  4. sources further apart than the item's limit: with three or more the farthest from the median is left out; with two
     left, no mean is made of them: the old main source (TGJU for the Iran items, Yahoo for the world items) is
     published alone, with the label "disagree" and a warning; if it is not one of the two, nothing is published;
  5. one source alone, over 20% away from the last published price, is not published (manager, 23 Dec 2026).
Nothing is guessed: with no price to publish the item is missing, and fetch_prices.py keeps its last known value and date.

Fields added to an item (old readers ignore them): sources, n, spread (percent), label ("", "single", "disagree"),
single (the value the old one-source method gives at this moment).
"""
import concurrent.futures
import datetime
import json
import os
import re
import statistics
import sys
import urllib.request
from zoneinfo import ZoneInfo

UTC = datetime.timezone.utc
TEHRAN = ZoneInfo("Asia/Tehran")
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36"
FA = str.maketrans("۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩", "01234567890123456789")
STALE = datetime.timedelta(minutes=90)
FROZEN = datetime.timedelta(hours=3)
FORGET = datetime.timedelta(days=30)
MISREAD = 20.0
NAMES = {"tgju": "TGJU", "alanchand": "AlanChand", "yahoo": "Yahoo Finance", "coingecko": "CoinGecko", "nobitex": "Nobitex",
         "wallex": "Wallex", "bitpin": "Bitpin", "swissquote": "Swissquote", "gold-api": "gold-api.com", "goldprice": "GoldPrice.org",
         "coinbase": "Coinbase", "kraken": "Kraken", "bitstamp": "Bitstamp", "binance": "Binance"}

# item: (section, key in latest.json, TGJU code, disagreement limit in percent, decimals)
ITEMS = {
    "usd": ("iran", "usd", "price_dollar_rl", 1.7, 0), "eur": ("iran", "eur", "price_eur", 1.2, 0),
    "aed": ("iran", "aed", "price_aed", 1.2, 0), "cny": ("iran", "cny", "price_cny", 1.0, 0),
    "gold18": ("iran", "gold18_gram", "geram18", 1.5, 0), "coin_emami": ("iran", "coin_emami", "sekee", 1.4, 0),
    "usdt": ("iran", "usdt", "crypto-tether-irr", 1.0, 0),
    "btc": ("global", "btc", "crypto-bitcoin", 1.4, 2), "ounce": ("global", "gold", "ons", 1.1, 2),
    "silver": ("global", "silver", "silver", 1.2, 3), "brent": ("global", "brent", "oil_brent", 3.3, 2),
}
# what the site showed before (fetch_prices.py); Tether had no server-side value
SINGLE = {"btc": "yahoo", "ounce": "yahoo", "silver": "yahoo", "brent": "yahoo"}


def get(url, headers=None):
    err = None
    for _ in range(2):
        try:
            rq = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json,text/html;q=0.9,*/*;q=0.8", **(headers or {})})
            with urllib.request.urlopen(rq, timeout=8) as r:
                return r.read().decode("utf-8", "replace")
        except Exception as e:  # noqa
            err = e
    raise err


def num(s):
    s = re.sub(r"[^\d.\-]", "", str("" if s is None else s).translate(FA))
    try:
        return float(s)
    except ValueError:
        return None


def at(seconds):
    return datetime.datetime.fromtimestamp(float(seconds), UTC)


def when(s):
    try:
        d = datetime.datetime.fromisoformat(str(s).replace("Z", "+00:00"))
        return d if d.tzinfo else d.replace(tzinfo=UTC)
    except ValueError:
        return None


# --- readers: {item: (value, the source's own quote time or None)}; Iran items in toman, world items in USD

def alanchand():
    """The number that recurs next to the page's links to each item's own page."""
    body = get("https://alanchand.com/")
    paths = {"usd": "currencies-price/usd", "eur": "currencies-price/eur", "cny": "currencies-price/cny", "aed": "currencies-price/aed",
             "usdt": "crypto-price/usdt", "gold18": "gold-price/18ayar", "coin_emami": "gold-price/sekkeh", "silver": "gold-price/xag",
             "brent": "energy/brent-oil", "btc": "crypto-price/btc"}
    m = re.search(r'data-live-ts="(\d+)"', body)
    ts, out = at(m.group(1)) if m else None, {}
    for item, path in paths.items():
        votes, order = {}, []
        for occ in re.finditer(re.escape(f'alanchand.com/{path}"'), body):
            text = re.sub(r"<[^>]+>", " | ", body[occ.end():occ.end() + 900])[:300]
            seen = set()
            for nm in re.finditer(r"[۰-۹][۰-۹,٫.]*(?!\s*[٪%])", text):
                tok = nm.group(0).rstrip(",.")
                if len(tok) < 4 or tok in seen or text[nm.end():nm.end() + 1] in tuple("٪%"):
                    continue
                seen.add(tok)
                votes[tok] = votes.get(tok, 0) + 1
                if tok not in order:
                    order.append(tok)
        if votes:
            out[item] = (num(max(order, key=lambda k: (votes[k], -order.index(k))).replace("٫", ".")), ts)
    return out


def nobitex():
    out = {}
    for sym, item, div in (("USDTIRT", "usdt", 10), ("BTCUSDT", "btc", 1)):
        body = None
        for host in ("api.nobitex.ir", "apiv2.nobitex.ir"):
            try:
                body = get(f"https://{host}/v3/orderbook/{sym}")
                break
            except Exception as e:  # noqa
                err = e
        if body is None:
            raise err
        j = json.loads(body)
        if num(j.get("lastTradePrice")):
            out[item] = (num(j["lastTradePrice"]) / div, at(j["lastUpdate"] / 1000) if j.get("lastUpdate") else None)
    return out


def wallex():
    sy = json.loads(get("https://api.wallex.ir/v1/markets"))["result"]["symbols"]
    return {item: (num(sy[s]["stats"]["lastPrice"]), None) for s, item in (("USDTTMN", "usdt"), ("BTCUSDT", "btc")) if s in sy}


def bitpin():
    j = json.loads(get("https://api.bitpin.ir/api/v1/mkt/tickers/"))
    rows = j if isinstance(j, list) else j.get("results") or j.get("data") or []
    sym = {"USDT_IRT": "usdt", "BTC_USDT": "btc"}
    return {sym[r["symbol"]]: (num(r.get("price")), at(r["timestamp"]) if r.get("timestamp") else None) for r in rows if r.get("symbol") in sym}


def swissquote():
    out = {}
    for item, inst in (("ounce", "XAU/USD"), ("silver", "XAG/USD")):
        rows = [p for p in json.loads(get(f"https://forex-data-feed.swissquote.com/public-quotes/bboquotes/instrument/{inst}")) if p.get("spreadProfilePrices")]
        p = max(rows, key=lambda p: p.get("ts", 0))
        q = p["spreadProfilePrices"][0]
        out[item] = ((q["bid"] + q["ask"]) / 2, at(p["ts"] / 1000) if p.get("ts") else None)
    return out


def goldapi():
    out = {}
    for item, sym in (("ounce", "XAU"), ("silver", "XAG"), ("btc", "BTC")):
        j = json.loads(get(f"https://api.gold-api.com/price/{sym}"))
        out[item] = (num(j.get("price")), when(j.get("updatedAt")))
    return out


def goldprice():
    j = json.loads(get("https://data-asg.goldprice.org/dbXRates/USD", {"Referer": "https://goldprice.org/"}))
    ts = at(j["ts"] / 1000) if j.get("ts") else None
    return {"ounce": (j["items"][0]["xauPrice"], ts), "silver": (j["items"][0]["xagPrice"], ts)}


def coinbase():
    j = json.loads(get("https://api.exchange.coinbase.com/products/BTC-USD/ticker"))
    return {"btc": (num(j["price"]), when(j.get("time")))}


def kraken():
    return {"btc": (num(list(json.loads(get("https://api.kraken.com/0/public/Ticker?pair=XBTUSD"))["result"].values())[0]["c"][0]), None)}


def bitstamp():
    j = json.loads(get("https://www.bitstamp.net/api/v2/ticker/btcusd/"))
    return {"btc": (num(j["last"]), at(j["timestamp"]))}


def binance():
    j = json.loads(get("https://data-api.binance.vision/api/v3/ticker/24hr?symbol=BTCUSDT"))
    return {"btc": (num(j["lastPrice"]), at(j["closeTime"] / 1000))}


READERS = {"alanchand": alanchand, "nobitex": nobitex, "wallex": wallex, "bitpin": bitpin, "swissquote": swissquote, "gold-api": goldapi,
           "goldprice": goldprice, "coinbase": coinbase, "kraken": kraken, "bitstamp": bitstamp, "binance": binance}


def read_all(result, tgju):
    """{source: {item: (value, time)}} and {source: error}: the new readers in parallel, plus what fetch_prices.py already read."""
    got, errors = {}, {}
    with concurrent.futures.ThreadPoolExecutor(len(READERS)) as pool:
        jobs = {pool.submit(fn): name for name, fn in READERS.items()}
        for job in concurrent.futures.as_completed(jobs):
            try:
                got[jobs[job]] = {k: v for k, v in job.result().items() if v[0] and v[0] > 0}
            except Exception as e:  # noqa
                errors[jobs[job]] = repr(e)[:200]
    got["tgju"] = {}
    for item, (sec, _, code, _, _) in ITEMS.items():
        q = tgju.get(code) or {}
        v = num(q.get("p"))
        if v:
            ts = None
            if sec == "global" and re.fullmatch(r"\d{4}-\d\d-\d\d \d\d:\d\d:\d\d", str(q.get("ts"))):
                ts = datetime.datetime.fromisoformat(q["ts"]).replace(tzinfo=TEHRAN)
            got["tgju"][item] = (v / 10 if sec == "iran" else v, ts)
    g = result["global"]
    got["yahoo"] = {i: (g[ITEMS[i][1]]["value"], when(g[ITEMS[i][1]].get("market_time_utc"))) for i in SINGLE if g.get(ITEMS[i][1])}
    if g.get("btc_coingecko"):
        got["coingecko"] = {"btc": (g["btc_coingecko"]["value"], None)}
    return got, errors


def spread(vals):
    return (max(vals) - min(vals)) / statistics.median(vals) * 100 if len(vals) > 1 else 0.0


def choose(readings, before, limit, sec, now):
    """Split {name: {value, at, since}} into the names to use and {name: why it is left out}. `before`: the last published price."""
    left, out = dict(readings), {}
    # stale by the source's own time, against the freshest source (so a closed world market does not empty the list)
    timed = {n: r["at"] for n, r in left.items() if r["at"]} if sec == "global" or len(left) > 2 else {}
    if timed:
        newest = max(timed.values())
        for n, t in timed.items():
            if newest - t > STALE:
                out[n] = "stale"
    if sec == "iran":
        start = now.astimezone(TEHRAN).replace(hour=9, minute=0, second=0, microsecond=0)
        if start + FROZEN < now <= start + datetime.timedelta(hours=11):
            for n, r in left.items():
                still = max(r["since"], start)
                if now - still > FROZEN and any(o["since"] > still for m, o in left.items() if m != n):
                    out[n] = "stale"
    left = {n: r for n, r in left.items() if n not in out}
    if before:
        far = [n for n, r in left.items() if abs(r["value"] / before - 1) * 100 > MISREAD]
        if far and len(far) < len(left):
            for n in far:
                out[n] = "misread"
            left = {n: r for n, r in left.items() if n not in out}
    while len(left) > 2 and spread([r["value"] for r in left.values()]) > limit:
        mid = statistics.median(r["value"] for r in left.values())
        n = max(left, key=lambda k: abs(left[k]["value"] - mid))
        out[n] = "far from the others"
        del left[n]
    return left, out


def combine(got, previous, now):
    """{item: fields} for every item with at least one usable source. `previous` is the last market/latest.json."""
    res = {}
    for item, (sec, key, _, limit, dec) in ITEMS.items():
        old = (previous.get(sec) or {}).get(key) or ((previous.get("last_known") or {}).get(sec) or {}).get(key) or {}
        seen = {s["name"]: s for s in old.get("sources") or []}
        readings = {}
        for name, vals in got.items():
            if item in vals:
                v, t = vals[item]
                was = seen.get(NAMES[name]) or {}
                since = when(was.get("since")) if was.get("value") == v else None
                readings[name] = {"value": v, "at": t, "since": since or now}
        before = old.get("value_toman") if sec == "iran" else old.get("value")
        left, out = choose(readings, before, limit, sec, now)
        if not left:
            continue
        vals = [r["value"] for r in left.values()]
        sp = spread(vals)
        disagree = sp > limit   # only two can still be this far apart: choose() leaves one out while there are more
        if disagree:
            main = "tgju" if sec == "iran" else "yahoo"
            if main not in left:
                continue
            out.update({n: "disagrees with the main source" for n in left if n != main})
            left, vals = {main: left[main]}, [left[main]["value"]]
        if len(left) == 1 and before and abs(vals[0] / before - 1) * 100 > MISREAD:
            continue
        rows = []
        for name, r in readings.items():
            row = {"name": NAMES[name], "value": r["value"], "read": now.isoformat(timespec="seconds"), "since": r["since"].isoformat(timespec="seconds"), "used": name in left}
            if r["at"]:
                row["at"] = r["at"].astimezone(UTC).isoformat(timespec="seconds")
            if name in out:
                row["why"] = out[name]
            rows.append(row)
        for name, s in seen.items():   # a source that is down now: its last value, with that value's own time
            t = when(s.get("read"))
            if name not in {r["name"] for r in rows} and t and now - t < FORGET:
                rows.append({**s, "used": False, "why": "no answer"})
        times = [r["at"] for r in left.values() if r["at"]]
        res[item] = {"value": round(statistics.median(vals), dec) if dec else float(round(statistics.median(vals))), "n": len(left), "spread": round(sp, 2),
                     "label": "disagree" if disagree else "single" if len(left) == 1 else "", "names": [NAMES[n] for n in left],
                     "answered": set(readings) - {n for n, w in out.items() if w in ("stale", "misread")}, "time": max(times) if times else None, "sources": rows}
    return res


def apply(result, tgju, previous, now):
    got, errors = read_all(result, tgju)
    for name, e in errors.items():
        result["errors"][f"source_{name}"] = e
    lines = ["| item | one source (old) | combined (new) | difference | sources used | spread | note |", "|---|---|---|---|---|---|---|"]
    combined = combine(got, previous, now)
    for item, (sec, key, *_) in ITEMS.items():   # answered, but no price that may be published: the item stays missing
        if item not in combined and any(item in vals for vals in got.values()):
            seen = ", ".join(f"{NAMES[n]} {vals[item][0]:g}" for n, vals in got.items() if item in vals)
            result[sec].pop(key, None)
            result["errors"][f"withheld_{key}"] = seen
            lines.append(f"| {sec}.{key} | {seen} | — | — | — | — | not published, last known price kept |")
            print(f"::warning title=Price not published::{sec}.{key}: {seen}", file=sys.stderr)
    for item, c in combined.items():
        sec, key, code, limit, _ = ITEMS[item]
        e = result[sec].get(key) or {}
        field = "value_toman" if sec == "iran" else "value"
        one = e.get(field)
        single = {"value": one, "source": e.get("source")} if one else None
        main = "tgju" if sec == "iran" else "yahoo"
        e = {**e, field: c["value"], "n": c["n"], "spread": c["spread"], "label": c["label"], "sources": c["sources"]}
        if single:
            e["single"] = single
        if sec == "iran":
            e["value_rial"] = c["value"] * 10
        if c["names"] != [NAMES[main]]:   # not simply the old source: say whose price this is and when it was read
            e["source"] = c["names"][0] if c["n"] == 1 else f"Median of {c['n']}: " + ", ".join(c["names"])
            e.pop("quoted_at", None)
            if sec == "global":
                e.pop("market_time_utc", None)
                if c["time"]:
                    e["market_time_utc"] = c["time"].astimezone(UTC).isoformat(timespec="minutes")
        if main not in c["answered"]:   # the day's change comes from the old main source; without it, no change is shown
            e["chg"] = None
            e.pop("chg_hist", None)
        e.setdefault("chg", None)
        if sec == "global" and e.get("prev") and e["chg"] is not None:
            e["prev"] = c["value"] / (1 + e["chg"] / 100)   # the same percentage, on the combined price
        result[sec][key] = e
        diff = f"{(c['value'] / one - 1) * 100:+.2f}%" if one else "—"
        left_out = ", ".join(f"{s['name']} {s['why']}" for s in c["sources"] if not s["used"])
        lines.append(f"| {sec}.{key} | {one if one else '—'} | {c['value']} | {diff} | {', '.join(c['names'])} | {c['spread']}% | {' '.join(x for x in (c['label'], left_out) if x)} |")
        if c["label"] == "disagree":
            print(f"::warning title=Sources disagree::{sec}.{key}: {c['spread']}% apart (limit {limit}%)", file=sys.stderr)
    print("\n".join(lines), file=sys.stderr)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as f:
            f.write("\n".join(["### Prices from several sources", ""] + lines + [""]))
