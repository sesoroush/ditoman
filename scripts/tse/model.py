"""Read the shared TSETMC archive without altering the separate midday card."""
import hashlib
import json
import math
import pathlib
import re
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parents[2]
TSE = ROOT / "data/iran/tse"
HERE = pathlib.Path(__file__).parent
HISTORY = ROOT / "market/exchange"
INDEX = {"TEDPIX": "32097828799138957", "EW": "67130298613737946", "IFB": "43685683301327984"}

# Exact securities, not words extracted from a description of a listing venue.
PROFILES = {
    "IRO1MSMI0001": "nicico", "IRO1FOLD0001": "mobarakeh-steel", "IRO1GOLG0001": "golgohar",
    "IRO1CHML0001": "chadormalu", "IRO3APOZ0001": "aryasasol", "IRO1MAPN0001": "mapna",
    "IRO1BMLT0001": "bank-mellat", "IRO1BPAS0001": "bank-pasargad", "IRO7BSHP0001": "bank-shahr",
    "IRO3BSAP0001": "bank-saman", "IRO1BTEJ0001": "bank-tejarat", "IRO1NOVN0001": "bank-eghtesad-novin",
    "IRO1BKHZ0001": "bank-khavarmianeh", "IRO1BPAR0001": "bank-parsian", "IRO1BSDR0001": "bank-saderat",
    "IRO1KRAF0001": "bank-karafarin", "IRO1BPST0001": "post-bank-iran", "IRO1VSIN0001": "bank-sina",
    "IRO7BDYZ0001": "bank-day", "IRO7SALP0001": "bank-resalat", "IRO7IBKZ0001": "bank-sarmayeh",
    "IRO1HMRZ0001": "hamrah-aval", "IRO1DPAK0001": "darou-pakhsh", "IRO1IKCO0001": "iran-khodro",
    "IRO1SIPA0001": "saipa", "IRO1BHMN0001": "bahman-group", "IRO3TMMZ0001": "tajalli-mines-metals",
    "IRO1SEPK0001": "saman-kish-payment", "IRO1PRKT0001": "behpardakht-mellat", "IRO1RKSH0001": "iran-kish-credit-card",
    "IRO1APPE0001": "asan-pardakht", "IRO1PYPD0001": "pasargad-payment", "IRO1ASTC0001": "asiatech",
    "IRO3TASZ0001": "tapsi", "IRO1BRKT0001": "barekat", "IRO1DJBR0001": "jaber", "IRO1DLGM0001": "loghman",
    "IRO1DZAH0001": "zahravi", "IRO7ASKZ0001": "melal-credit", "IRO1KAPA0011": "pars-paper",
    "IRO3LPCZ0001": "latif-paper", "IRO1DSOB0001": "sobhan", "IRO1DADE0001": "dpi",
    "IRO1SYSM0001": "hamkaran-system", "IRO1EXIR0001": "exir", "IRO1EPRS0001": "parsian-ecommerce",
    "IRO1FIBR0001": "towlide-fibre-iran",
}


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def clean(s):
    return " ".join((s or "").replace("ي", "ی").replace("ك", "ک").replace("\u200c", " ").split())


def number(x):
    try:
        f = float(x)
        return f if math.isfinite(f) and not isinstance(x, bool) else None
    except (ValueError, TypeError):
        return None


def equities(rows):
    """Use only the primary board line of a share. Do not merge unrelated four-letter codes."""
    out = {}
    for r in rows:
        sym = clean(r.get("lva"))
        code = str(r.get("insID", ""))
        if (int(r.get("yVal") or 0) not in (300, 303, 309, 313) or not sym
                or sym.endswith("ح") or sym[-1].isdigit() or not re.fullmatch(r"IR[A-Z0-9]{10}", code)
                or not re.fullmatch(r"\d{10,20}", str(r.get("insCode", "")))
                or r.get("flow") not in (1, 2, 4) or (number(r.get("ztd")) or 0) <= 0
                or (number(r.get("pcl")) or 0) <= 0):
            continue
        if code in out:
            raise ValueError(f"duplicate instrument {code}")
        out[code] = r
    return out


def quote(r):
    amount, count = number(r.get("qtc")), number(r.get("ztt"))
    traded = bool(count and count > 0 and amount and amount > 0)
    previous = number(r.get("py"))
    price = r["pcl"] / 10
    change = (r["pcl"] / previous - 1) * 100 if traded and previous and previous > 0 else None
    return dict(close=price, cap=price * r["ztd"] / 1e9, traded=traded,
                value=amount / 1e10 if traded else 0, count=count, volume=number(r.get("qtj")),
                change=round(change, 2) if change is not None else None,
                eps=number(r.get("eps")), pe=number(r.get("pe")), market=r["flow"],
                ins=str(r["insCode"]), shares=r["ztd"])


def snapshot():
    daily = TSE / "hall.json"
    if daily.exists():
        return read(daily)
    # This original file contains dEven=0. The dated sample and original 17 November
    # TSETMC archive commit aa89a84fbf1b establish the baseline, never use build time.
    raw = (TSE / "marketwatch.json").read_bytes()
    if hashlib.sha256(raw).hexdigest() != "ca163a2bdff14f3dcf2a368d9f43448dfbd806b469a7c7928cd14dba75898288":
        raise ValueError("unverified baseline: supply a dated hall.json")
    data = json.loads(raw)["marketwatch"]
    return dict(date="2026-11-17", archive=True, rows=equities(data), filings={})


def issuers(snap):
    catalog = {c["isin"]: c for c in read(ROOT / "data/iran/listed.json")["companies"]}
    catalog.update(read(HERE / 'additional.json'))
    # Baharan moved from the base market. Do not count the retired line again.
    if 'IRO3GKHP0001' in snap["rows"] and clean(snap["rows"]['IRO3GKHP0001']["lva"]) == 'غبهار':
        catalog.pop('IRO7GKHP0001', None)
    # Amirkabir moved markets. Only one line for the same issuer, verified by ticker.
    old, new = "IRO7PKBP0001", "IRO3PKBP0001"
    if new in snap["rows"] and old not in snap["rows"] and clean(snap["rows"][new]["lva"]) == "شکبیر":
        catalog[new] = catalog.pop(old)
    sectors = {(b["slug"], s["id"]): [s["fa"], s["en"]]
               for b in read(ROOT / "data/iran/branches.json")["branches"] for s in b["subs"]}
    result = []
    for key in sorted(set(catalog) | set(snap["rows"])):
        meta = catalog.get(key, {})
        r = snap["rows"].get(key)
        sym = clean(r["lva"] if r else meta["sym"])
        name = meta.get("fa") or clean(r["lvc"])
        c = dict(id=key, sym=sym, fa=name, en=meta.get("en") or key,
                 branch=meta.get("branch"), sector=meta.get("sub"), page=None,
                 sales=meta.get("sales") if meta.get("figures_year") == 1403 and key not in {"IRO1DARO0001", "IRO3SUGZ0001"} else None)
        c["group"] = sectors.get((c["branch"], c["sector"]), ["طبقه‌بندی نشده", "Unclassified"])
        slug = PROFILES.get(key)
        if slug and all((ROOT / (slug + ext)).exists() for ext in (".html", ".en.html")):
            c["page"] = slug
        if r:
            c.update(quote(r), last=r.get("last") or (snap["date"] if r.get("ztt") else None))
        else:
            c.update(close=None, cap=None, change=None, traded=False, value=None, market=None)
        result.append(c)
    return sorted(result, key=lambda x: -(x["cap"] or 0))


def stats(companies):
    covered = [c for c in companies if c["cap"] is not None]
    traded = [c for c in covered if c["traded"]]
    if not traded:
        raise ValueError("no traded shares")
    signs = Counter((c["change"] > 0) - (c["change"] < 0) for c in traded if c["change"] is not None)
    return dict(covered=len(covered), traded=len(traded), up=signs[1], down=signs[-1], flat=signs[0],
                missing=len(traded) - sum(signs.values()), value=sum(c["value"] for c in traded),
                cap=sum(c["cap"] for c in covered), top10=sum(c["cap"] for c in covered[:10]))


def archive():
    result = {}
    for part in sorted(HISTORY.glob("raw-*.json")):
        result.update(read(part))
    return result


def benchmark(key):
    data = read(ROOT / f"market/series/{key}.json")
    if data["unit"] != "toman" or data["key"] != key:
        raise ValueError("incompatible price unit or series")
    return {d: x for d, x in data["data"] if (number(x) or 0) > 0}
