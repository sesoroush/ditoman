"""Price strip upkeep (prices-live.yml, 17 Dec 2026): keep a good market/latest.json, and say when it is old.

    python3 scripts/price_freshness.py keep   # after fetch_prices.py: if the new file lost prices the committed
                                             # one had, put the committed file back (never show fewer prices)
    python3 scripts/price_freshness.py stale  # exit 0 when the prices are over 2 hours old (for home.yml), else 1
    python3 scripts/price_freshness.py age    # warn in the run summary when the newest prices are over 2 hours old
                                             # (a warning, as in Search upkeep: the run itself does not fail)

The price strip on every page (ticker.js) reads market/latest.json in the browser.
"""
import datetime
import json
import os
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
FILE = ROOT / "market" / "latest.json"
MAX_AGE = datetime.timedelta(hours=2)
SUMMARY = os.environ.get("GITHUB_STEP_SUMMARY")


def say(lines):
    for line in lines:
        print(line)
    if SUMMARY:
        with open(SUMMARY, "a", encoding="utf-8") as f:
            f.write("\n".join(lines) + "\n")


def committed(ref="HEAD"):
    out = subprocess.run(["git", "show", f"{ref}:market/latest.json"], cwd=ROOT, capture_output=True, text=True)
    return json.loads(out.stdout) if out.returncode == 0 and out.stdout.strip() else {}


def prices(m):
    """The prices a file holds: (section, key) with a value."""
    out = set()
    for sec in ("iran", "global", "forex"):
        for k, v in (m.get(sec) or {}).items():
            if isinstance(v, dict) and (v.get("value") is not None or v.get("value_rial") is not None):
                out.add((sec, k))
    return out


def keep():
    old, new = committed(), json.loads(FILE.read_text(encoding="utf-8"))
    lost = sorted(prices(old) - prices(new))
    if lost:
        subprocess.run(["git", "checkout", "HEAD", "--", "market/latest.json"], cwd=ROOT, check=True)   # byte for byte
        print(f"::warning title=Prices not refreshed::this fetch lost {len(lost)} prices ({', '.join(f'{s}.{k}' for s, k in lost[:8])}); the previous file is kept")
        say([f"### ⚠️ Prices not refreshed", f"This fetch lost {len(lost)} prices; the previous file is kept."])
        return
    say([f"Prices refreshed: {len(prices(new))} prices, fetched {new.get('fetched_utc')}."])


def age(ref="HEAD"):
    m = committed(ref)
    ts = m.get("fetched_utc")
    if not ts:
        print("::warning title=Prices are old::market/latest.json has no fetch time")
        say(["### ⚠️ Prices are old", "market/latest.json has no fetch time."])
        return
    t = datetime.datetime.fromisoformat(ts.replace("Z", "+00:00"))
    now = datetime.datetime.now(datetime.timezone.utc)
    old = now - t
    hours = old.total_seconds() / 3600
    if old > MAX_AGE:
        print(f"::warning title=Prices are old::the last price update was {hours:.1f} hours ago ({ts})")
        say(["### ⚠️ Prices are old", f"The last price update was {hours:.1f} hours ago ({ts}); the limit is 2 hours."])
        return
    say([f"Last price update {ts} ({hours * 60:.0f} minutes ago)."])


def stale(ref="HEAD"):
    """Exit 0 when the prices are over 2 hours old (or have no time), 1 when they are fresh. Prints nothing else:
    the home page workflow asks this before it starts the price strip once (home.yml)."""
    ts = committed(ref).get("fetched_utc")
    if ts:
        t = datetime.datetime.fromisoformat(ts.replace("Z", "+00:00"))
        if datetime.datetime.now(datetime.timezone.utc) - t <= MAX_AGE:
            print(f"prices fresh ({ts})")
            sys.exit(1)
    print(f"prices stale ({ts})")


if __name__ == "__main__":
    {"keep": keep, "age": age, "stale": stale}[sys.argv[1]](*sys.argv[2:])
