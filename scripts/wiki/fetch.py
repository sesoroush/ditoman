"""Wikipedia helper run by wiki.yml.
Phase 1: members of a few categories (en + fa).  Phase 2: intro extracts for the titles listed in scripts/wiki/titles.json.
Output goes to data/iran/wiki/.
"""
import json, pathlib, urllib.request, urllib.parse, time
ROOT = pathlib.Path(__file__).resolve().parent
OUT = ROOT.parent.parent / "data" / "iran" / "wiki"
OUT.mkdir(parents=True, exist_ok=True)
UA = "DitomanBot/1.0 (https://ditoman.com; fact checking for company profiles) python-urllib"


def api(lang, **p):
    p["format"] = "json"
    url = f"https://{lang}.wikipedia.org/w/api.php?" + urllib.parse.urlencode(p)
    for i in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=40) as r:
                return json.loads(r.read())
        except Exception as e:  # noqa
            time.sleep(3 * (i + 1))
    return {"error": "failed", "url": url}


CATS = {
    "en": ["Category:Technology companies of Iran", "Category:Pharmaceutical companies of Iran", "Category:Biotechnology companies of Iran",
           "Category:Software companies of Iran", "Category:Internet companies of Iran", "Category:Companies based in Tehran",
           "Category:Electronics companies of Iran", "Category:Aerospace companies of Iran", "Category:Medical technology companies of Iran",
           "Category:Telecommunications companies of Iran", "Category:Engineering companies of Iran", "Category:Iranian brands",
           "Category:Chemical companies of Iran", "Category:Iranian inventions", "Category:Online retailers of Iran", "Category:Financial technology companies of Iran"],
    "fa": ["رده:شرکت‌های دانش‌بنیان ایران", "رده:شرکت‌های فناوری اطلاعات ایران", "رده:شرکت‌های دارویی ایران", "رده:شرکت‌های زیست‌فناوری ایران",
           "رده:شرکت‌های نرم‌افزاری ایران", "رده:شرکت‌های اینترنتی ایران", "رده:شرکت‌های الکترونیک ایران", "رده:شرکت‌های فناوری ایران",
           "رده:شرکت‌های فناوری نانو ایران", "رده:شرکت‌های فین‌تک ایران", "رده:شرکت‌های تجهیزات پزشکی ایران"],
}
res = {}
for lang, cats in CATS.items():
    for c in cats:
        d = api(lang, action="query", list="categorymembers", cmtitle=c, cmlimit="500", cmtype="page")
        res[f"{lang}:{c}"] = [m["title"] for m in d.get("query", {}).get("categorymembers", [])] if "query" in d else d
(OUT / "categories.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")

tf = ROOT / "titles.json"
if tf.exists():
    titles = json.loads(tf.read_text(encoding="utf-8"))   # {"slug": {"en": "...", "fa": "..."}}
    out = {}
    for slug, t in titles.items():
        out[slug] = {}
        for lang in ("en", "fa"):
            if not t.get(lang):
                continue
            d = api(lang, action="query", prop="extracts|pageprops|info", exintro="1", explaintext="1", redirects="1", titles=t[lang], inprop="url")
            pages = d.get("query", {}).get("pages", {})
            for pg in pages.values():
                out[slug][lang] = {"title": pg.get("title"), "url": pg.get("fullurl"), "extract": (pg.get("extract") or "")[:2500], "missing": "missing" in pg}
    (OUT / "extracts.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")

# Phase 3: full-text searches for knowledge-based / innovative companies
SEARCH = {"fa": ["شرکت دانش‌بنیان", "شرکت دانش‌بنیان ایرانی تأسیس", "شرکت فناور ایرانی نوآوری", "استارتاپ ایرانی", "شرکت زیست‌فناوری ایرانی", "شرکت نانوفناوری ایرانی",
                 "شرکت تولیدکننده تجهیزات پزشکی ایرانی", "شرکت نرم‌افزاری ایرانی", "شرکت هوش مصنوعی ایرانی", "پارک فناوری پردیس شرکت", "شرکت رباتیک ایرانی", "شرکت پهپاد غیرنظامی ایرانی"],
          "en": ["knowledge-based company Iran", "Iranian technology startup", "Iranian biotechnology company", "Iranian nanotechnology company", "Iranian medical device manufacturer",
                 "Iranian software company", "Iranian artificial intelligence company", "Pardis Technology Park company", "Iranian electric vehicle company", "Iranian fintech company"]}
sr = {}
for lang, qs in SEARCH.items():
    for q in qs:
        d = api(lang, action="query", list="search", srsearch=q, srlimit="60", srprop="snippet")
        sr[f"{lang}:{q}"] = [{"t": x["title"], "s": x["snippet"][:200]} for x in d.get("query", {}).get("search", [])] if "query" in d else d
(OUT / "search.json").write_text(json.dumps(sr, ensure_ascii=False, indent=1), encoding="utf-8")

print({k: (len(v) if isinstance(v, list) else v) for k, v in res.items()})

# Phase 4 (11 Dec 2026): banks and credit institutions in Shaparak report 137, chapter 5.
# Intros (en + fa) and the Wikidata statements used in data/companies bank records:
# inception, headquarters, website, employees, total assets, revenue, net profit, parent, owners,
# subsidiaries, stock exchange, ISIN; each with its "point in time" where Wikidata gives one.
bf = ROOT / "banks.json"
if bf.exists():
    banks = json.loads(bf.read_text(encoding="utf-8"))   # {"slug": {"en": [titles...], "fa": [titles...]}}
    PROPS = ["P571", "P159", "P856", "P1128", "P2403", "P2139", "P2295", "P3362", "P749", "P127", "P355", "P414", "P946", "P1454", "P31", "P1448", "P112", "P488", "P169"]

    def wd(**p):
        p["format"] = "json"
        url = "https://www.wikidata.org/w/api.php?" + urllib.parse.urlencode(p)
        for i in range(4):
            try:
                with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=40) as r:
                    return json.loads(r.read())
            except Exception:  # noqa
                time.sleep(3 * (i + 1))
        return {"error": "failed", "url": url}

    def val(dv):
        v = dv.get("value")
        if dv.get("type") == "wikibase-entityid":
            return {"id": v["id"]}
        if dv.get("type") == "time":
            return {"time": v["time"], "precision": v["precision"]}
        if dv.get("type") == "quantity":
            return {"amount": v["amount"], "unit": v["unit"].rsplit("/", 1)[-1]}
        if dv.get("type") == "monolingualtext":
            return {"text": v["text"], "lang": v["language"]}
        return v

    out, qids = {}, set()
    for slug, t in banks.items():
        rec = {}
        for lang in ("en", "fa"):
            for title in t.get(lang, []):
                d = api(lang, action="query", prop="extracts|pageprops|info", exintro="1", explaintext="1", redirects="1", titles=title, inprop="url")
                pg = next(iter(d.get("query", {}).get("pages", {}).values()), {})
                if pg and "missing" not in pg:
                    rec[lang] = {"title": pg.get("title"), "url": pg.get("fullurl"), "extract": (pg.get("extract") or "")[:3000],
                                 "qid": pg.get("pageprops", {}).get("wikibase_item")}
                    break
            time.sleep(0.5)
        qid = (rec.get("en") or {}).get("qid") or (rec.get("fa") or {}).get("qid")
        if qid:
            e = wd(action="wbgetentities", ids=qid, props="claims|labels|sitelinks", languages="en|fa").get("entities", {}).get(qid, {})
            claims = {}
            for p in PROPS:
                for c in e.get("claims", {}).get(p, []):
                    dv = c.get("mainsnak", {}).get("datavalue")
                    if not dv:
                        continue
                    q = {k: [val(x["datavalue"]) for x in vs if x.get("datavalue")] for k, vs in c.get("qualifiers", {}).items() if k in ("P585", "P580", "P582", "P1107")}
                    refs = [{k: [val(x["datavalue"]) for x in vs if x.get("datavalue")] for k, vs in r.get("snaks", {}).items() if k in ("P854", "P248", "P813")} for r in c.get("references", [])]
                    claims.setdefault(p, []).append({"v": val(dv), "q": q, "refs": refs, "rank": c.get("rank")})
                    v = val(dv)
                    if isinstance(v, dict) and "id" in v:
                        qids.add(v["id"])
                    for vs in q.values():
                        for x in vs:
                            if isinstance(x, dict) and "id" in x:
                                qids.add(x["id"])
            rec["wikidata"] = {"id": qid, "labels": {k: v["value"] for k, v in e.get("labels", {}).items()}, "claims": claims}
            time.sleep(0.5)
        out[slug] = rec
    labels = {}
    ids = sorted(qids)
    for i in range(0, len(ids), 40):
        es = wd(action="wbgetentities", ids="|".join(ids[i:i + 40]), props="labels", languages="en|fa").get("entities", {})
        for k, e in es.items():
            labels[k] = {l: v["value"] for l, v in e.get("labels", {}).items()}
        time.sleep(0.5)
    (OUT / "banks.json").write_text(json.dumps({"banks": out, "labels": labels}, ensure_ascii=False, indent=1), encoding="utf-8")
    print("banks", sum(1 for v in out.values() if v.get("wikidata")), "of", len(out), "with Wikidata")
