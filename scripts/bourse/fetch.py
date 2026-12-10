"""Live TSETMC fetch for the bourse summary (runs on GitHub, where tsetmc.com is reachable).
Writes $BOURSE_MW (market watch, not committed) and market/bourse/index.json (main index, only if the API answers)."""
import json, os, pathlib, sys, urllib.request, time
ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
sys.argv = sys.argv[:1]
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36"


def get(url, timeout=90, tries=3):
    for i in range(tries):
        try:
            rq = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json", "Referer": "https://main.tsetmc.com/"})
            with urllib.request.urlopen(rq, timeout=timeout) as r:
                return json.loads(r.read())
        except Exception as e:  # noqa
            print("retry", url[:70], e); time.sleep(3 * (i + 1))
    return None


seen, rows = set(), []
for market in (0, 1, 2):
    q = "&".join(f"paperTypes[{i}]={t}" for i, t in enumerate(range(1, 10)))
    j = get(f"https://cdn.tsetmc.com/api/ClosingPrice/GetMarketWatch?market={market}&{q}&showTraded=false&withBestLimits=true")
    for r in (j or {}).get("marketwatch", []):
        if r["insCode"] not in seen:
            seen.add(r["insCode"]); rows.append(r)
print("rows", len(rows))
pathlib.Path(os.environ["BOURSE_MW"]).write_text(json.dumps({"marketwatch": rows}, ensure_ascii=False))
out = ROOT / "market" / "bourse"; out.mkdir(parents=True, exist_ok=True)
j = get("https://cdn.tsetmc.com/api/Index/GetIndexB1LastAll/All/1", 30, 2)
try:
    for x in (j or {}).get("indexB1", []):
        if "شاخص كل" in x.get("lVal30", "") and "هم" not in x.get("lVal30", "") and "فرابورس" not in x.get("lVal30", ""):
            (out / "index.json").write_text(json.dumps({"name": "شاخص کل", "value": x["xDrNivJIdx004"], "pct": x.get("xVarIdxJRfV")}, ensure_ascii=False))
            print("index", x["lVal30"], x["xDrNivJIdx004"]); break
    else:
        print("index not found; keys", list(j or {})[:5])
except Exception as e:  # noqa
    print("index parse failed", e)
