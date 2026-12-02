"""Fetch Google Search Console data for ditoman.com into data/seo/gsc/.

Runs in .github/workflows/gsc.yml with a read-only service account whose JSON key is the
repository secret GSC_SERVICE_ACCOUNT. The service account is added in Search Console as a
"Restricted" user of https://ditoman.com/ only; it has no access to anything else.

Writes:
  data/seo/gsc/latest.json   full snapshot (performance, sitemaps, URL inspection of key pages)
  data/seo/gsc/history.json  one line of totals per day, kept for trend checks
"""
import datetime as dt, json, os, pathlib, re, sys, time
import requests
from google.oauth2 import service_account
from google.auth.transport.requests import Request

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "data" / "seo" / "gsc"
SITE = "https://ditoman.com/"
API = "https://searchconsole.googleapis.com"
KEY_PAGES = ["", "books.html", "learn.html", "companies.html", "iran.html", "prices.html", "posts.html",
             "learn-earn.html", "tmn.html", "lesson26.html", "index.en.html", "books.en.html", "learn.en.html"]

def session():
    info = json.loads(os.environ["GSC_SERVICE_ACCOUNT"])
    cred = service_account.Credentials.from_service_account_info(
        info, scopes=["https://www.googleapis.com/auth/webmasters.readonly"])
    cred.refresh(Request())
    s = requests.Session(); s.headers["Authorization"] = "Bearer " + cred.token
    return s

def query(s, start, end, dims, limit=250):
    r = s.post(f"{API}/webmasters/v3/sites/{requests.utils.quote(SITE, safe='')}/searchAnalytics/query",
               json={"startDate": start, "endDate": end, "dimensions": dims, "rowLimit": limit, "dataState": "all"})
    r.raise_for_status()
    return [{**dict(zip(dims, row.get("keys", []))), "clicks": row["clicks"], "impressions": row["impressions"],
             "ctr": round(row["ctr"], 4), "position": round(row["position"], 1)} for row in r.json().get("rows", [])]

def main():
    if not os.environ.get("GSC_SERVICE_ACCOUNT"):
        print("GSC_SERVICE_ACCOUNT secret not set; nothing to do"); return
    s = session()
    today = dt.date.today()
    d90, d28, end = (today - dt.timedelta(days=90)).isoformat(), (today - dt.timedelta(days=28)).isoformat(), today.isoformat()
    snap = {"fetched": dt.datetime.utcnow().isoformat(timespec="minutes") + "Z", "site": SITE}
    snap["totals_90d"] = (query(s, d90, end, []) or [{}])[0]
    snap["totals_28d"] = (query(s, d28, end, []) or [{}])[0]
    snap["by_date"] = query(s, d90, end, ["date"], 500)
    snap["queries_28d"] = query(s, d28, end, ["query"], 250)
    snap["pages_28d"] = query(s, d28, end, ["page"], 500)
    snap["countries_28d"] = query(s, d28, end, ["country"], 50)
    snap["devices_28d"] = query(s, d28, end, ["device"], 10)
    r = s.get(f"{API}/webmasters/v3/sites/{requests.utils.quote(SITE, safe='')}/sitemaps"); r.raise_for_status()
    snap["sitemaps"] = r.json().get("sitemap", [])
    # URL inspection: key pages plus pages changed in the last 3 days (API limit is 2,000 a day; we use < 60)
    since = (today - dt.timedelta(days=3)).isoformat()
    recent = [u.replace(SITE, "") for u, d in re.findall(r"<loc>(.*?)</loc><lastmod>(.*?)</lastmod>",
              (ROOT / "sitemap.xml").read_text(encoding="utf-8")) if d >= since and re.search(r"(^|/)[^./]+\.html$", u)]
    urls = list(dict.fromkeys(KEY_PAGES + recent))[:60]
    insp = []
    for p in urls:
        r = s.post(f"{API}/v1/urlInspection/index:inspect", json={"inspectionUrl": SITE + p, "siteUrl": SITE})
        if r.status_code != 200:
            insp.append({"url": SITE + p, "error": r.status_code}); continue
        ix = r.json().get("inspectionResult", {}).get("indexStatusResult", {})
        insp.append({"url": SITE + p, "verdict": ix.get("verdict"), "coverage": ix.get("coverageState"),
                     "lastCrawl": ix.get("lastCrawlTime"), "googleCanonical": ix.get("googleCanonical"),
                     "robots": ix.get("robotsTxtState"), "fetch": ix.get("pageFetchState")})
        time.sleep(0.3)
    snap["inspection"] = insp
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "latest.json").write_text(json.dumps(snap, ensure_ascii=False, indent=1), encoding="utf-8")
    hp = OUT / "history.json"
    hist = json.loads(hp.read_text()) if hp.exists() else []
    hist = [h for h in hist if h["date"] != end] + [{"date": end, **{k: snap["totals_28d"].get(k) for k in ("clicks", "impressions", "ctr", "position")},
            "indexed_key_pages": sum(1 for i in insp if i.get("verdict") == "PASS"), "inspected": len(insp)}]
    hp.write_text(json.dumps(hist[-400:], ensure_ascii=False, indent=0), encoding="utf-8")
    print("ok", snap["totals_28d"], len(snap["queries_28d"]), "queries", len(insp), "inspected")

if __name__ == "__main__":
    main()
