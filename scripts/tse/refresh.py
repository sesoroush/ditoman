"""After-close snapshot. Fail closed on holidays, partial responses or mixed sessions."""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
import json
import logging
import os
import pathlib
import sys
import time
from urllib.parse import urlencode, urljoin, urlsplit
from urllib.request import Request, urlopen
from zoneinfo import ZoneInfo

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from tse.model import (INDEX, TSE, HISTORY, archive, clean, equities, issuers,
                       number, snapshot, stats)

API = "https://cdn.tsetmc.com/api/"
TEHRAN = ZoneInfo("Asia/Tehran")
FIELDS = ("lva", "lvc", "insID", "insCode", "yVal", "flow", "pcl", "ztd", "ztt",
          "qtc", "qtj", "py", "pe", "eps", "dEven")


def get(url):
    for attempt in range(2):
        try:
            request = Request(url, headers={"Accept": "application/json",
                                            "User-Agent": "Ditoman/1.0 (+https://ditoman.com)"})
            with urlopen(request, timeout=24) as response:
                return json.load(response)
        except (OSError, ValueError):
            if attempt:
                raise
            time.sleep(2)


def iso(value):
    return datetime.strptime(str(value), "%Y%m%d").date().isoformat()


def history(data, code, day, index=False):
    key, field = ("indexB2", "xNivInuClMresIbs") if index else ("closingPriceDaily", "pClosing")
    values = {}
    for item in data[key]:
        if str(item["insCode"]) != code:
            raise ValueError("security identity mismatch")
        d = iso(item["dEven"])
        if d > day:
            raise ValueError("future observation")
        if not index and not (number(item.get("zTotTran")) or 0) > 0:
            continue
        level = number(item[field])
        if not level or level < 0:
            raise ValueError("invalid level")
        level /= 1 if index else 10
        if d in values and values[d] != level:
            raise ValueError("inconsistent duplicate")
        values[d] = level
    return dict(sorted(values.items())[-760:])


def validate(rows, old, day):
    if day < old["date"]:
        raise ValueError("refusing to move back in time")
    for board in (1, 2, 4):
        prev = {k for k, r in old["rows"].items() if r["flow"] == board}
        current = {k for k, r in rows.items() if r["flow"] == board}
        if not current or len(prev & current) < .97 * len(prev):
            raise ValueError(f"incomplete board {board}")
    weights = {k: v["pcl"] * v["ztd"] for k, v in old["rows"].items()}
    if sum(weights[k] for k in rows.keys() & weights.keys()) < .98 * sum(weights.values()):
        raise ValueError("incomplete coverage by prior market value")
    leaders = sorted(old["rows"], key=lambda k: old["rows"][k]["pcl"] * old["rows"][k]["ztd"], reverse=True)[:20]
    if set(leaders) - rows.keys():
        raise ValueError("missing a market leader")
    for k, r in rows.items():
        if r.get("dEven") and iso(r["dEven"]) != day:
            raise ValueError("mixed market dates")
        if any(number(r.get(f)) is None or float(r[f]) < 0 for f in ("ztt", "qtc", "qtj", "py")):
            raise ValueError("incomplete trading data")
        if bool(r["qtc"]) != bool(r["ztt"]) or bool(r["qtj"]) != bool(r["ztt"]):
            raise ValueError("inconsistent volume")
        if k in old["rows"] and str(old["rows"][k]["insCode"]) != str(r["insCode"]):
            raise ValueError("instrument change requires verification")


def market():
    seen = {}
    # Same union as the legacy importer. Validate the union, even if a redundant endpoint fails.
    for board, count in ((0,9), (0,16), (1,16), (2,16), (3,16), (4,16)):
        query = [(f"paperTypes[{i}]", i + 1) for i in range(count)]
        url = API + f"ClosingPrice/GetMarketWatch?market={board}&" + urlencode(query) + "&showTraded=false&withBestLimits=true"
        try:
            records = get(url)["marketwatch"] or []
        except (OSError, ValueError, KeyError, TypeError):
            logging.warning("watch missing for board %s, types %s", board, count)
            continue
        for row in records:
            if row.get("insCode"):
                seen.setdefault(str(row["insCode"]), {f: row.get(f) for f in FIELDS})
    return equities(seen.values())


def inactive_row(row, day):
    """Preserve the last traded close only after confirming a zero-trade session."""
    code = str(row["insCode"])
    data = get(API + f"ClosingPrice/GetClosingPriceDailyList/{code}/10")["closingPriceDaily"]
    # A missing instrument, a new board or an out-of-date response is not proof of suspension.
    if not data or not row.get("last") or row["last"] >= day:
        raise ValueError(f"unverified last trade for {code}")
    current = data[0]
    if (str(current["insCode"]) != code or iso(current["dEven"]) != day
            or any(number(current.get(k)) != 0 for k in ("zTotTran", "qTotTran5J", "qTotCap"))):
        raise ValueError(f"unconfirmed zero trades for {code}")
    # Today's reference price can have changed even without trading.
    # Retain the dated last traded close and share count, never today's synthetic return.
    return dict(row, dEven=current["dEven"], qtc=0, ztt=0, qtj=0, py=0, eps=None, pe=None)


def complete_watch(rows, old, day):
    missing = old["rows"].keys() - rows.keys()
    if not missing:
        return
    if len(missing) > len(old["rows"]) * .15:
        raise ValueError("abnormally sparse watch")
    symbols = {clean(v["lva"]) for v in rows.values()}
    if any(clean(old["rows"][k]["lva"]) in symbols for k in missing):
        raise ValueError("possible board transfer requires verification")
    with ThreadPoolExecutor(max_workers=3) as pool:
        keys = sorted(missing)
        confirmed = list(pool.map(lambda k: inactive_row(old["rows"][k], day), keys))
    rows.update(zip(keys, confirmed))


def disclosures(symbol):
    args = {"Symbol": symbol, "PageNumber": 1, "LetterType": -1, "CompanyType": -1,
            "CompanyState": -1, "Category": -1, "AuditorRef": -1, "Length": -1}
    letters = get("https://search.codal.ir/api/search/v2/q?" + urlencode(args))["Letters"]
    out = []
    for item in letters:
        if clean(item.get("Symbol")) != symbol or not item.get("Url"):
            continue
        url = urljoin("https://codal.ir/", item["Url"])
        p = urlsplit(url)
        if p.scheme != "https" or p.netloc not in ("codal.ir", "www.codal.ir") or not p.path.startswith("/Reports/"):
            continue
        out.append([str(item["PublishDateTime"])[:16], clean(item["Title"])[:180], url])
    return sorted(out, reverse=True)[:3]


def prepare(day, old, prior):
    rows = market()
    complete_watch(rows, old, day)
    validate(rows, old, day)
    previous = old.get("filings", {})
    snap = dict(date=day, archive=False, rows=rows,
                filings={k: v for k, v in previous.items() if k in rows})
    for key, row in rows.items():
        past = prior.get(key, {})
        if row["ztt"]:
            row["last"] = day
        elif past and past[max(past)] == row["pcl"] / 10:
            row["last"] = max(past)
        elif (previous_row := old["rows"].get(key)) and previous_row["pcl"] == row["pcl"]:
            row["last"] = previous_row.get("last")
    cs = issuers(snap)
    info = stats(cs)
    if info["traded"] < .5 * info["covered"] or info["missing"] > info["traded"] * .05:
        raise ValueError("low coverage or missing reference prices")
    series = {k: dict(v) for k, v in prior.items()}
    for key, code in INDEX.items():
        levels = history(get(API + "Index/GetIndexB2History/" + code), code, day, True)
        if day not in levels or len(levels) < 2:
            raise ValueError(f"unconfirmed session for {key}")
        series[key] = levels

    def download(c):
        code = c["ins"]
        try:
            return history(get(API + f"ClosingPrice/GetClosingPriceDailyList/{code}/760"), code, day)
        except (OSError, ValueError, KeyError, TypeError):
            logging.warning("history unavailable for %s", c["id"])
            return {}

    active = [c for c in cs if c["traded"]]
    # Check independent dated closes. The watch can carry dEven=0 even after close.
    sentinels = [c for b in (1, 2, 4) for c in [x for x in active if x["market"] == b][:2]]
    if len(sentinels) != 6:
        raise ValueError("insufficient active securities")
    for c in sentinels:
        points = download(c)
        if points.get(day) != c["close"]:
            raise ValueError(f"unconfirmed close for {c['id']}")
        series.setdefault(c["id"], {}).update(points)

    def filings(c):
        try:
            return disclosures(c["sym"])
        except (OSError, ValueError, KeyError, TypeError):
            logging.warning("Codal unavailable for %s", c["id"])
            return []

    with ThreadPoolExecutor(max_workers=3) as pool:
        # Backfill 100 leaders, then gradually fill remaining histories.
        todo = [c for c in active if len(series.get(c["id"], {})) < 60][:100]
        for c, points in zip(todo, pool.map(download, todo)):
            if day in points and points[day] != c["close"]:
                raise ValueError(f"daily close differs for {c['id']}")
            if points.get(day) == c["close"]:
                series.setdefault(c["id"], {}).update(points)
        for c, reports in zip(cs[:20], pool.map(filings, cs[:20])):
            if reports:
                key = c["id"]
                # Incoming Codal dates may be Jalali, archive dates Gregorian.
                # Preserve API order across calendars and deduplicate on the URL.
                merged = {}
                for report in reports + previous.get(key, []):
                    merged.setdefault(report[2], report)
                snap["filings"][key] = list(merged.values())[:3]
    for c in active:
        series.setdefault(c["id"], {})[day] = c["close"]
    snap["fetched"] = datetime.now(TEHRAN).isoformat(timespec="minutes")
    return snap, {k: dict(sorted(v.items())[-760:]) for k, v in series.items()}


def save(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, ensure_ascii=False, allow_nan=False, sort_keys=True, separators=(",", ":")) + "\n")
    os.replace(tmp, path)


def save_history(data):
    parts = {str(i): {} for i in range(16)}
    parts["index"] = {}
    for key, series in data.items():
        bucket = "index" if key in INDEX else str(ord(key[5]) % 16)
        parts[bucket][key] = series
    for part, values in parts.items():
        save(HISTORY / f"raw-{part}.json", values)


def main():
    now = datetime.now(TEHRAN)
    if now.weekday() in (3, 4) or now.hour < 13:
        raise SystemExit("Outside the Tehran after-close window")
    snap, data = prepare(now.date().isoformat(), snapshot(), archive())
    save_history(data)
    save(TSE / "hall.json", snap)
    print("verified", snap["date"], stats(issuers(snap)))


if __name__ == "__main__":
    main()
