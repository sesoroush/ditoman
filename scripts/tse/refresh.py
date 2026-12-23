"""Put the newest completed session (scripts/bourse/fetch.py, $BOURSE_SITE) into data/iran/tse, for bourse.html.
PLAN-2027-Q1, route D.

    python3 scripts/tse/refresh.py /tmp/site.json

Writes data/iran/tse/session.json (one small row per listed company) and meta.json (session date, fetch time, source).
stocks.json and marketwatch.json are NOT touched: the Telegram card ranks companies from stocks.json, and the company
atlas is built from both, so neither moves because of the page.
- Refused (exit 2): fewer than half of the listed companies in the fetch, or a session older than the one on file.
- Nothing to do (exit 3): the same session with the same rows is already on file.
- A company that did not trade in this session keeps its last known price with that price's own date ("day").
Exit 0 when the files were written.
"""
import json
import pathlib
import sys

TSE = pathlib.Path(__file__).resolve().parent.parent.parent / "data" / "iran" / "tse"
MIN_SHARE = 0.5
RANK = {"last": 0, "close": 1}   # for the same session, closing prices replace last trades, never the other way round


def read(p):
    try:
        return json.loads(pathlib.Path(p).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def main(src, tse=TSE):
    new, old = read(src), read(tse / "session.json")
    companies = [c["insCode"] for c in read(tse / "stocks.json")["companies"]]
    day, basis = new.get("session_date"), new.get("basis")
    fresh = {r["insCode"]: r for r in new.get("marketwatch") or [] if r.get("py") and r.get("pcl")}
    have = [c for c in companies if c in fresh]
    print(f"session {day} from {new.get('source')}: {len(have)} of {len(companies)} listed companies")
    if not day or len(have) < len(companies) * MIN_SHARE:
        print("empty or partial; the page data stays as it was"); return 2
    was = old.get("session_date") or ""
    if day < was or (day == was and RANK.get(basis, 0) < RANK.get(old.get("basis"), 0)):
        print(f"on file: {was} ({old.get('basis')}); nothing newer"); return 2
    rows, kept = {}, 0
    for c in companies:
        r = fresh.get(c)
        if r:
            rows[c] = {"day": day, "py": r["py"], "pcl": r["pcl"], "qtc": r.get("qtc") or 0}
            if r.get("ztd"):
                rows[c]["ztd"] = r["ztd"]
        elif c in (old.get("rows") or {}):
            rows[c] = old["rows"][c]; kept += 1
    if day == was and basis == old.get("basis") and rows == old.get("rows") and new.get("index") == old.get("index"):
        print("same session, same numbers: nothing to write"); return 3
    out = {"session_date": day, "source": new["source"], "basis": basis, "index": new.get("index"), "rows": rows}
    meta = {"fetched_utc": new["fetched_utc"], "rows": len(have), "session_date": day, "source": new["source"],
            "basis": basis, "mode": "session"}
    (tse / "session.json").write_text(json.dumps(out, ensure_ascii=False, indent=0) + "\n", encoding="utf-8")
    (tse / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("written:", meta, "| kept from an earlier session:", kept)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
