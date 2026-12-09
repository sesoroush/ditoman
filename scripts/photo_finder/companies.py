"""Find candidate photos (P18 / page images / Commons search) and logos (P154) for every company record."""
import json, glob, re, time, urllib.request, urllib.parse, sys
UA = "DitomanImageAudit/1.0 (https://ditoman.com/contact.html) python-urllib"
OUT = "data/photo-candidates/companies.json"


def get(url):
    for i in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=40) as r:
                time.sleep(1.2)
                return json.loads(r.read())
        except Exception as e:
            time.sleep(5 * (i + 1))
    return {}


def api(host, **p):
    p["format"] = "json"
    return get(f"https://{host}/w/api.php?" + urllib.parse.urlencode(p))


def info(files):
    """licence and size of Commons files, through the Commons API"""
    out = {}
    for i in range(0, len(files), 20):
        d = api("commons.wikimedia.org", action="query", titles="|".join("File:" + f for f in files[i:i + 20]),
                prop="imageinfo", iiprop="url|extmetadata|size|mime", iiurlwidth=1280)
        for pg in d.get("query", {}).get("pages", {}).values():
            ii = (pg.get("imageinfo") or [None])[0]
            if not ii:
                continue
            m = ii.get("extmetadata", {})
            out[pg["title"][5:]] = {"w": ii.get("width"), "h": ii.get("height"), "mime": ii.get("mime"),
                                    "thumb": ii.get("thumburl"), "page": ii.get("descriptionurl"),
                                    "license": m.get("LicenseShortName", {}).get("value", ""),
                                    "license_url": m.get("LicenseUrl", {}).get("value", ""),
                                    "artist": re.sub("<[^>]+>", "", m.get("Artist", {}).get("value", "")).strip(),
                                    "desc": re.sub("<[^>]+>", "", m.get("ImageDescription", {}).get("value", ""))[:200]}
    return out


res = {}
for f in sorted(glob.glob("data/companies/*.json")):
    c = json.load(open(f))
    slug = c["slug"]
    srcs = json.dumps(c.get("sources", ""), ensure_ascii=False)
    wikis = re.findall(r"https://(en|fa)\.wikipedia\.org/wiki/([^\"\s#]+)", srcs)
    qid, page_images = None, []
    for lang, title in wikis[:2]:
        title = urllib.parse.unquote(title)
        d = api(f"{lang}.wikipedia.org", action="query", titles=title, prop="pageprops|images", redirects=1, imlimit=40)
        for pg in d.get("query", {}).get("pages", {}).values():
            qid = qid or pg.get("pageprops", {}).get("wikibase_item")
            page_images += [i["title"].split(":", 1)[1] for i in pg.get("images", [])]
    claims = {}
    if qid:
        d = get(f"https://www.wikidata.org/w/api.php?action=wbgetentities&ids={qid}&props=claims&format=json")
        cl = d.get("entities", {}).get(qid, {}).get("claims", {})
        for prop in ("P18", "P154", "P8972", "P2716"):
            claims[prop] = [s["mainsnak"].get("datavalue", {}).get("value") for s in cl.get(prop, []) if s["mainsnak"].get("datavalue")]
    search = []
    q = c["name"]["en"]
    d = api("commons.wikimedia.org", action="query", list="search", srsearch=f'"{q}"', srnamespace=6, srlimit=8)
    search = [s["title"][5:] for s in d.get("query", {}).get("search", [])]
    page_images = [p for p in page_images if re.search(r"\.(jpe?g|png|webp)$", p, re.I)
                   and not re.search(r"flag|icon|commons-logo|wiki|symbol|edit|question|ambox|padlock|portal|map|locator", p, re.I)]
    names = list(dict.fromkeys(claims.get("P18", []) + claims.get("P154", []) + claims.get("P8972", []) + page_images + search))
    res[slug] = {"name": c["name"], "qid": qid, "claims": claims, "files": info(names) if names else {}}
    print(slug, qid, {k: len(v) for k, v in claims.items()}, len(names), flush=True)
    json.dump(res, open(OUT, "w"), ensure_ascii=False, indent=1)
