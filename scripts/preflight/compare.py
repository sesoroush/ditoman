"""Compare the candidate with main (the base).

Absolute: browser checks, sitemap and robots, and the changed pages' own links and metadata must be clean, except for the
findings listed one by one in known.json. That list is fixed: an error that reaches main is NOT accepted by being there.
Against the base: coverage, appearance, the whole site's SEO inventory, drift after a rebuild and lost edits."""
import json
import statistics
import sys
from collections import Counter
from pathlib import Path

base, candidate = map(Path, sys.argv[1:3])
def read(side,name):
    return json.loads((side/(name+".json")).read_text())

def page_key(row):
    return row["page"], row["viewport"]

def problems(report):
    return {(r["page"],r["viewport"],p) for r in report["rows"] for p in r["problems"]}

seo_a,seo_b = (read(side,"seo") for side in (base,candidate))
web_a,web_b = (read(side,"browser") for side in (base,candidate))
files_a,files_b = (read(side,"files") for side in (base,candidate))
stable_a,stable_b = (read(side,"stable-files") for side in (base,candidate))
drift_a,drift_b = (set(map(tuple,read(side,"drift"))) for side in (base,candidate))
source_a,source_b = (read(side,"signals") for side in (base,candidate))
lost_edits=[]
for page, snap in source_b.items():
    for field, authored in snap["committed"].items():
        old=source_a.get(page,{}).get("committed",{}).get(field)
        if old != authored and snap["exported"][field] != authored:
            lost_edits.append([page,field])
seo_before,seo_after = (set(map(tuple,d["issues"])) for d in (seo_a,seo_b))
a,b = ({page_key(row):row for row in rep["rows"]} for rep in (web_a,web_b))
lost=sorted(a.keys()-b.keys())
visual=[[*k,f] for k in sorted(a.keys()&b.keys()) for f in ("logo","style","renderedFonts")
        if a[k].get(f)!=b[k].get(f)]
output_diff=sorted(p for p in files_a.keys()|files_b.keys() if files_a.get(p)!=files_b.get(p))
substantive=sorted(p for p in stable_a.keys()|stable_b.keys() if stable_a.get(p)!=stable_b.get(p))
regressions=sorted(seo_after-seo_before)
core_seo=sorted(i for i in seo_after if i[0] in ("core-not-indexable","sitemap-format","sitemap-target","sitemap-empty","robots-sitemap","sitemap-robots","excluded-in-sitemap"))
critical_changed = {"canonical","description","title","hreflang-self","hreflang-target","hreflang-reciprocity",
                    "jsonld-invalid","jsonld-shape","h1-count","missing-in-sitemap"}
changed_page_errors=sorted(i for i in seo_after if i[1] in source_b and
                           (i[0].startswith("broken-") or i[0] in critical_changed))
browser_fail=sorted(problems(web_b))
report=dict(base=(base/"revision").read_text().strip(),candidate=(candidate/"revision").read_text().strip(),
    retried_candidate=[[*k,r["first_attempt"]] for k,r in b.items() if "first_attempt" in r],
    base_cases=len(a),candidate_cases=len(b),lost=lost,missing=web_b["missing"],browser_fail=browser_fail,
    introduced_browser=sorted(problems(web_b)-problems(web_a)),visual=visual,
    seo_new=regressions,seo_fixed=sorted(seo_before-seo_after),core_seo=core_seo,changed_page_errors=changed_page_errors,
    export_changes=output_diff,content_changes=substantive,drift_new=sorted(drift_b-drift_a),lost_edits=lost_edits,candidate_drift=sorted(drift_b))
for tag,rep in (("base",web_a),("candidate",web_b)):
    stats={}
    for metric in ("lcpMs","cls","eventMs","loadMs","domMs"):
        values=[r["metrics"][metric] for r in rep["rows"] if r.get("metrics",{}).get(metric) is not None]
        if values:
            stats[metric]=dict(samples=len(values),median=round(statistics.median(values),3))
    report[tag+"_lab"]=stats
print("Baseline / candidate browser cases:",len(a),len(b))
for key in ("lost","missing","browser_fail","introduced_browser","visual","seo_new","seo_fixed","core_seo","changed_page_errors","export_changes","content_changes","drift_new","lost_edits"):
    print(key,len(report[key]),json.dumps(report[key][:12],ensure_ascii=False))
print("Candidate lab medians:",report["candidate_lab"])
print("Candidate SEO inventory:",dict(Counter(i[0] for i in seo_after)))
print("Candidate Core Web Vitals are lab observations. Real-user INP and field percentiles require field data.")
known={kind:[tuple(row["finding"]) for row in rows] for kind,rows in
       json.loads(Path(__file__).with_name("known.json").read_text()).items() if kind!="note"}
def unlisted(rows,kind):
    return [r for r in rows if tuple(r) not in known[kind]]
gate=dict(lost=lost,missing=web_b["missing"],browser=unlisted(browser_fail,"browser"),visual=visual,seo_new=regressions,
    core_seo=core_seo,changed_page_errors=unlisted(changed_page_errors,"page"),
    drift_new=report["drift_new"],lost_edits=lost_edits)
on_main=problems(web_a)|seo_before
report["failed_on"]={k:v for k,v in gate.items() if v}
report["known_seen"]=[r for r in browser_fail if tuple(r) in known["browser"]]+[r for r in sorted(seo_after) if r in known["page"]]
report["known_gone"]=[k for k in known["browser"]+known["page"] if k not in problems(web_b)|seo_after]
# Site-wide SEO findings main already has do not block (as before), but they are counted here so that growth is visible.
report["seo_on_main"]=dict(Counter(i[0] for i in seo_after&seo_before if i not in known["page"]))
report["passed"]=bool(a and b and seo_b["indexable"]) and not report["failed_on"]
for key,rows in report["failed_on"].items():
    for row in rows:
        print("FAILED ON",key,json.dumps(row,ensure_ascii=False),"(main has it too)" if tuple(row) in on_main else "(new)")
print("Accepted in known.json and seen:",json.dumps(report["known_seen"],ensure_ascii=False))
print("In known.json but fixed, remove the row:",json.dumps(report["known_gone"],ensure_ascii=False))
print("Old site-wide SEO findings, not blocking:",report["seo_on_main"])
print("PASSED" if report["passed"] else "FAILED")
(candidate/"comparison.json").write_text(json.dumps(report,ensure_ascii=False,indent=2))
raise SystemExit(0 if report["passed"] else 1)
