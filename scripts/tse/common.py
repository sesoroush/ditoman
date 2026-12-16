"""Shared by scripts/tse/fetch.py, scripts/bourse/fetch.py and scripts/tse/refresh.py (PLAN-2027-Q1, bourse route D).

guard():        a fetch that came back empty or partial never replaces the files the site is built from.
session_date(): the trading session the data belongs to, from TSETMC's market overview; None when TSETMC does not say.
"""
import json
import pathlib

MIN_SHARE = 0.5   # a fetch with fewer than half the rows of the file it would replace is treated as partial


def old_rows(path):
    """Row count of an existing market watch file, 0 if there is none or it cannot be read."""
    try:
        return len(json.loads(pathlib.Path(path).read_text(encoding="utf-8")).get("marketwatch") or [])
    except (OSError, ValueError, AttributeError):
        return 0


def guard(rows, path):
    """(ok, reason): may `rows` replace the market watch at `path`?"""
    n, before = len(rows or []), old_rows(path)
    if n == 0:
        return False, f"0 rows fetched; {path} left as it was ({before} rows)"
    if before and n < before * MIN_SHARE:
        return False, f"only {n} rows fetched against {before} in {path} (under {MIN_SHARE:.0%}); left as it was"
    return True, f"{n} rows fetched ({before} before)"


def session_date(get, rows=()):
    """(YYYY-MM-DD, source) of the trading session, or (None, None). get(url) returns parsed JSON or raises/returns None."""
    for board in ("1", "2"):
        url = f"https://cdn.tsetmc.com/api/MarketData/GetMarketOverview/{board}"
        try:
            ov = (get(url) or {}).get("marketOverview") or {}
        except Exception as e:  # noqa
            print("overview fail", board, str(e)[:80])
            continue
        for key in ("marketActivityDEven", "lastDataDEven"):
            v = str(ov.get(key) or "")
            if len(v) == 8 and v.isdigit() and v.startswith("20"):
                return f"{v[:4]}-{v[4:6]}-{v[6:]}", f"TSETMC GetMarketOverview/{board} {key}"
        print("overview keys", sorted(ov)[:30])
    days = sorted({str(r.get("dEven")) for r in rows if str(r.get("dEven") or "").isdigit() and len(str(r.get("dEven"))) == 8})
    if days:
        v = days[-1]
        return f"{v[:4]}-{v[4:6]}-{v[6:]}", "TSETMC market watch dEven"
    return None, None
