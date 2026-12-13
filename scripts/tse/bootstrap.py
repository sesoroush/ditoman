"""Reproduce the initial, dated import from the public TSETMC archive.

Run once, on a separate checkout with history_raw/ and data/, at the pinned revision.
Only observations used by the tools are retained. The daily job uses TSETMC directly.
"""
from datetime import date
import csv
import json
import lzma
from pathlib import Path
import subprocess
import sys
from urllib.parse import urlsplit

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tse.model import HERE, ROOT, TSE, INDEX, clean, equities, number, read, issuers, stats
from tse.refresh import save, save_history

REV = "a79f98f09938a576e762e164baa5522cf64f1657"
SOURCE = "https://github.com/alitamizi/tse-data/tree/" + REV
DAY = "2026-12-13"
# Dated issuer registry additions matched on TSETMC symbol, name, venue and instrument.
EXTRA = {
    "IRO1PRDZ0001": ("شپدیس", "20562694899904339", 1),
    "IRO1IKCO0001": ("خودرو", "65883838195688438", 1),
    "IRO7BSHP0001": ("وشهر", "41379697187196382", 4),
}


def import_archive(archive):
    rev = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=archive, text=True).strip()
    if rev != REV or subprocess.check_output(["git", "status", "--porcelain", "--untracked-files=no"], cwd=archive):
        raise ValueError("use the unmodified reference archive")
    data = archive / "data"
    meta = read(data / "meta.json")
    # The corrected close was captured just after midnight in Tehran.
    if meta["fetched_at_utc"][:10] != DAY or meta["last_error"]:
        raise ValueError("unexpected archive date or error")
    with (data / "latest.csv").open() as f:
        watch = {r["insCode"]: r for r in csv.DictReader(f) if r["نوع"] == "سهم"}
    base = equities(read(TSE / "marketwatch.json")["marketwatch"])
    ids = {k: (clean(v["lva"]), v["insCode"], v["flow"]) for k, v in base.items()}
    ids.update({k: (v["sym"], v["ins"], v["flow"]) for k,v in read(HERE / "additional.json").items()})
    ids.pop("IRO7GKHP0001")  # Retired Baharan listing, replaced by IRO3GKHP0001.
    rows, history = {}, {}
    for isin, (sym, code, flow) in (ids | EXTRA).items():
        item = watch[code]
        if (sym, item["نماد"]) == ("گنگین", "ونگین") and code == "59470107928175959":
            sym = item["نماد"]
        if clean(item["نماد"]) != sym:
            raise ValueError(f"unmatched symbol {sym}")
        last = item["زمان آخرین معامله"][:10]
        if not last or last > DAY:
            raise ValueError(f"invalid date {sym}")
        row = dict(insCode=code, insID=isin, lva=sym, lvc=item["نام"], flow=flow, last=last)
        for key, col in {"pcl": "قیمت پایانی", "ztd": "تعداد سهام", "ztt": "تعداد معاملات",
                         "qtj": "حجم معاملات", "qtc": "ارزش معاملات", "py": "قیمت دیروز",
                         "pe": "P/E", "eps": "EPS"}.items():
            row[key] = number(item[col])
        if last != DAY:
            row.update(qtc=0, ztt=0, qtj=0, py=None, pe=None, eps=None)
        if not row["pcl"] or not row["ztd"]:
            raise ValueError(f"incomplete {sym}")
        rows[isin] = row
        values = {}
        history_file = archive / "history_raw" / f"{code}.csv.xz"
        # This listing has a dated close but no history shard at the pinned revision.
        if history_file.exists() or code != "57428559299738486":
            with lzma.open(history_file, "rt") as f:
                for d in csv.DictReader(f):
                    if "2025-12-01" <= d["date"] < DAY and float(d["trades"]) > 0 and float(d["close"]) > 0:
                        values[d["date"]] = float(d["close"]) / 10
        if row["ztt"]:
            values[DAY] = row["pcl"] / 10
        if values:
            history[isin] = values
    levels = read(data / "indices.json")
    if (len(levels["بازارها"]) < 2 or any(m["زمان"][:10] != DAY for m in levels["بازارها"])
            or sum(bool(r["ztt"]) for r in rows.values()) != 752):
        raise ValueError("unexpected trading session")
    for name, code in INDEX.items():
        x, = [v for v in levels["شاخص‌ها"] if v["insCode"] == code]
        # Prior session's level from same-provider point change, not rounded percentage.
        history[name] = {"2026-12-12": round(x["مقدار"] - x["تغییر"], 2), DAY: x["مقدار"]}
    filings = {}
    by_symbol = {r["lva"]: k for k, r in rows.items()}
    for doc in read(data / "codal.json")["items"]:
        isin = by_symbol.get(clean(doc.get("نماد")))
        url = doc.get("url") or ""
        p = urlsplit(url)
        if (not isin or p.scheme != "https" or p.netloc not in ("codal.ir", "www.codal.ir")
                or not p.path.startswith("/Reports/") or doc["published_at"][:10] > DAY):
            continue
        filings.setdefault(isin, []).append([doc["published_at"][:10], clean(doc["title"])[:180], url])
    snap = dict(date=DAY, archive=True, source=SOURCE, fetched=meta["fetched_at_tehran"],
                rows=rows, filings={k: sorted(v, reverse=True)[:3] for k, v in filings.items()})
    print(stats(issuers(snap)), len(filings), "issuers with Codal links")
    save_history(history)
    save(TSE / "hall.json", snap)


if __name__ == "__main__":
    import_archive(Path(sys.argv[1]))
