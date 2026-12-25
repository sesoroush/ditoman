#!/usr/bin/env python3
"""Today's rate on the price pages (build_price_pages.with_quote): which price stands at the top, and with what time.

    python3 scripts/test_price_pages.py

The days are real ones: 21 and 22 December 2026 were market days, 23 December a holiday, 24 December a market day.
"""
import datetime
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_price_pages as B  # noqa: E402

D = datetime.date
CLOSES = [(D(2026, 12, 21), 290090.0), (D(2026, 12, 22), 289500.0)]


def file(value, at):
    return {"quotes": {"usd_free": {"value": value, "quoted_at": at + "+03:30"}}}


def top(latest, today, closes=CLOSES):
    rows, at = B.with_quote(closes, B.quote("usd_free", latest), today)
    return rows[-1][0].day, rows[-1][1], at.strftime("%H:%M") if at else None


CASES = [
    ("market open: today's rate with its time", file(289710, "2026-12-24T16:59:52"), D(2026, 12, 24), (24, 289710.0, "16:59")),
    ("holiday: the last trading day's close", file(289500, "2026-12-22T00:00:00"), D(2026, 12, 23), (22, 289500.0, None)),
    ("the close is in the table already", file(289500, "2026-12-22T19:59:58"), D(2026, 12, 22), (22, 289500.0, None)),
    ("day over, table late: that day's close, no time", file(289650, "2026-12-24T00:00:00"), D(2026, 12, 25), (24, 289650.0, None)),
    ("ten times too high: a mistake in the source", file(2897100, "2026-12-24T16:59:52"), D(2026, 12, 24), (22, 289500.0, None)),
    ("a time in the future", file(289710, "2026-12-26T10:00:00"), D(2026, 12, 24), (22, 289500.0, None)),
    ("no quote in the file", {}, D(2026, 12, 24), (22, 289500.0, None)),
    ("a quote without a time", {"quotes": {"usd_free": {"value": 289710}}}, D(2026, 12, 24), (22, 289500.0, None)),
    ("an older file: the same quote under its old name", {"iran": {"usd": {"value_toman": 289710.0, "quoted_at": "2026-12-24T16:59:52+03:30"}}},
     D(2026, 12, 24), (24, 289710.0, "16:59")),
]

bad = 0
for name, latest, today, want in CASES:
    got = top(latest, today)
    bad += got != want
    print("ok  " if got == want else "FAIL", name, "" if got == want else f"got {got}, want {want}")
# a world price with yesterday's number under today's time: the strip's source does not agree, so the close stays
brent = {"quotes": {"brent": {"value": 90.75, "quoted_at": "2026-12-24T21:09:16+03:30"}}, "global": {"brent": {"value": 88.11}}}
agreed = {**brent, "global": {"brent": {"value": 90.1}}}
for name, latest, want in (("Brent: the second source disagrees", brent, False), ("Brent: the second source agrees", agreed, True)):
    got = B.quote("brent", latest) is not None
    bad += got != want
    print("ok  " if got == want else "FAIL", name)
missing = [a[1] for a in B.ASSETS if a[1] not in B.EACH]
print("FAIL no sentence name for: " + ", ".join(missing) if missing else "ok   every asset has its name for the sentence")
sys.exit(1 if bad or missing else 0)
