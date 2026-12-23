"""Fetch Google Search Console and Google Analytics 4 data for ditoman.com into the folder named by GSC_OUT.

Runs in .github/workflows/gsc.yml with a read-only service account whose JSON key is the
repository secret GSC_SERVICE_ACCOUNT. The service account is added in Search Console as a
"Restricted" user of https://ditoman.com/ only; it has no access to anything else.

Audience numbers are private (PLAN-2027-Q1, task 3): GSC_OUT is a folder in a checkout of a private repository. The script
stops if GSC_OUT is missing or inside this public repository, and prints no audience number, because the run log is public.

Writes to GSC_OUT:
  latest.json     full snapshot (performance, sitemaps, URL inspection of key pages)
  analytics.json  Google Analytics 4, last 28 days
  history.json    one line of totals per day, kept for trend checks; the first run continues the old public file
"""
import datetime as dt, json, os, pathlib, re, sys, time
import requests
from google.oauth2 import service_account
from google.auth.transport.requests import Request

ROOT = pathlib.Path(__file__).resolve().parents[2]
OLD = ROOT / "data" / "seo" / "gsc"   # public, no longer written; read once so the history goes on
SITE = "https://ditoman.com/"
API = "https://searchconsole.googleapis.com"
KEY_PAGES = ["", "books.html", "learn.html", "companies.html", "iran.html", "prices.html", "posts.html",
             "learn-earn.html", "tmn.html", "lesson26.html", "index.en.html", "books.en.html", "learn.en.html"]

def session():
    info = json.loads(os.environ["GSC_SERVICE_ACCOUNT"])
    cred = service_account.Credentials.from_service_account_info(
        info, scopes=["https://www.googleapis.com/auth/webmasters.readonly",
                      "https://www.googleapis.com/auth/analytics.readonly"])
    cred.refresh(Request())
    s = requests.Session(); s.headers["Authorization"] = "Bearer " + cred.token
    return s

def query(s, start, end, dims, limit=250):
    r = s.post(f"{API}/webmasters/v3/sites/{requests.utils.quote(SITE, safe='')}/searchAnalytics/query",
               json={"startDate": start, "endDate": end, "dimensions": dims, "rowLimit": limit, "dataState": "all"})
    r.raise_for_status()
    return [{**dict(zip(dims, row.get("keys", []))), "clicks": row["clicks"], "impressions": row["impressions"],
             "ctr": round(row["ctr"], 4), "position": round(row["position"], 1)} for row in r.json().get("rows", [])]

GA_PROPERTY = "566780350"  # Google Analytics 4, property ditoman.com (tag G-WD13ZZBQL6, added 2 Dec 2026)


def ga_report(s, dims, metrics, days=28, limit=100, order=None):
    body = {"dateRanges": [{"startDate": f"{days}daysAgo", "endDate": "today"}],
            "dimensions": [{"name": d} for d in dims], "metrics": [{"name": m} for m in metrics], "limit": limit}
    if order:
        body["orderBys"] = [{"metric": {"metricName": order}, "desc": True}]
    r = s.post(f"https://analyticsdata.googleapis.com/v1beta/properties/{GA_PROPERTY}:runReport", json=body)
    if r.status_code != 200:
        return {"error": r.status_code, "message": r.text[:300]}
    rows = []
    for row in r.json().get("rows", []):
        rec = {d: v["value"] for d, v in zip(dims, row.get("dimensionValues", []))}
        for m, v in zip(metrics, row.get("metricValues", [])):
            rec[m] = float(v["value"]) if "." in v["value"] else int(v["value"])
        rows.append(rec)
    return rows


def analytics(s):
    m = ["activeUsers", "sessions", "screenPageViews", "averageSessionDuration", "engagementRate"]
    return {
        "property": GA_PROPERTY,
        "totals_28d": ga_report(s, [], m),
        "by_date_28d": ga_report(s, ["date"], ["activeUsers", "sessions", "screenPageViews"], limit=40),
        "pages_28d": ga_report(s, ["pagePath"], ["screenPageViews", "activeUsers", "averageSessionDuration"], limit=100, order="screenPageViews"),
        "sources_28d": ga_report(s, ["sessionSourceMedium"], ["sessions", "activeUsers"], limit=50, order="sessions"),
        "countries_28d": ga_report(s, ["country"], ["activeUsers", "sessions"], limit=40, order="activeUsers"),
        "devices_28d": ga_report(s, ["deviceCategory"], ["activeUsers", "sessions"], limit=10),
        "languages_28d": ga_report(s, ["language"], ["activeUsers"], limit=20, order="activeUsers"),
    }


def main():
    if not os.environ.get("GSC_SERVICE_ACCOUNT"):
        print("GSC_SERVICE_ACCOUNT secret not set; nothing to do"); return
    out = os.environ.get("GSC_OUT")
    if not out:
        sys.exit("GSC_OUT is not set: audience numbers have no private place to go, nothing fetched")
    out = pathlib.Path(out).resolve()
    if out == ROOT or ROOT in out.parents:
        sys.exit("GSC_OUT is inside this public repository: nothing fetched")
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
    out.mkdir(parents=True, exist_ok=True)
    try:
        ga = analytics(s)
    except Exception as e:  # Analytics is optional; never lose the Search Console snapshot
        ga = {"error": str(e)[:300]}
    (out / "analytics.json").write_text(json.dumps({"fetched": snap["fetched"], **ga}, ensure_ascii=False, indent=1), encoding="utf-8")
    (out / "latest.json").write_text(json.dumps(snap, ensure_ascii=False, indent=1), encoding="utf-8")
    hp = out / "history.json"
    before = hp if hp.exists() else OLD / "history.json"
    hist = json.loads(before.read_text()) if before.exists() else []
    hist = [h for h in hist if h["date"] != end] + [{"date": end, **{k: snap["totals_28d"].get(k) for k in ("clicks", "impressions", "ctr", "position")},
            "indexed_key_pages": sum(1 for i in insp if i.get("verdict") == "PASS"), "inspected": len(insp),
            **({"ga_users_28d": ga["totals_28d"][0].get("activeUsers"), "ga_views_28d": ga["totals_28d"][0].get("screenPageViews")}
               if isinstance(ga.get("totals_28d"), list) and ga["totals_28d"] else {})}]
    hp.write_text(json.dumps(hist[-400:], ensure_ascii=False, indent=0), encoding="utf-8")
    print("ok:", len(insp), "pages inspected,", len(hist), "days of history; numbers are in the private repository only")

if __name__ == "__main__":
    main()
