"""Put a fresh TSETMC fetch (scripts/bourse/fetch.py output) into data/iran/tse, for bourse.html (PLAN-2027-Q1, route D).

    python3 scripts/tse/refresh.py /tmp/mw.json      (reads /tmp/mw.json.meta.json for fetch time and session date)

- Guard first: 0 rows, or under half the rows already on file, changes nothing (exit 2).
- marketwatch.json: rows are merged by insCode. The daily fetch covers the share markets; instruments it does not
  ask for (bonds, funds, other boards fetched by scripts/tse/fetch.py) keep their last row.
- stocks.json: closing price and market value of each listed company are refreshed from its fresh row (same formula
  as scripts/tse/fetch.py); sector, English name and the other instrument-card fields are kept. Ranks are recounted.
- meta.json: fetch time, row count, session date (or null) and source.
Exit 0 when the files were written.
"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import guard  # noqa: E402

TSE = pathlib.Path(__file__).resolve().parent.parent.parent / "data" / "iran" / "tse"


def main(src, tse=TSE):
    fresh = json.loads(pathlib.Path(src).read_text(encoding="utf-8")).get("marketwatch") or []
    ok, why = guard(fresh, tse / "marketwatch.json")
    print("guard:", why)
    if not ok:
        return 2
    try:
        meta_in = json.loads(pathlib.Path(str(src) + ".meta.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        print("no fetch meta next to", src); return 2
    old = json.loads((tse / "marketwatch.json").read_text(encoding="utf-8")).get("marketwatch") or []
    by = {r["insCode"]: r for r in fresh}
    merged = [by.pop(r["insCode"], r) for r in old] + list(by.values())
    st = json.loads((tse / "stocks.json").read_text(encoding="utf-8"))
    rows = {r["insCode"]: r for r in fresh}
    moved = 0
    for c in st["companies"]:
        r = rows.get(c.get("insCode"))
        if r and r.get("pcl") and r.get("ztd"):
            c["price_rial"], c["shares"] = r["pcl"], r["ztd"]
            c["mcap"] = round(r["pcl"] / 10 * r["ztd"] / 1e9)
            moved += 1
    st["companies"].sort(key=lambda x: -x["mcap"])
    for i, c in enumerate(st["companies"], 1):
        c["rank"] = i
    meta = {"fetched_utc": meta_in["fetched_utc"], "rows": len(fresh), "session_date": meta_in.get("session_date"),
            "session_source": meta_in.get("session_source"), "mode": "daily refresh (scripts/tse/refresh.py)",
            "companies_refreshed": moved}
    (tse / "marketwatch.json").write_bytes(json.dumps({"marketwatch": merged}, ensure_ascii=False).encode())
    (tse / "stocks.json").write_text(json.dumps(st, ensure_ascii=False, indent=0), encoding="utf-8")
    (tse / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("written:", meta)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
