"""Commons candidates for atlas markets with no photo: the market by name (en, fa), then its city."""
import json, re, time, urllib.request, urllib.parse
UA = "DitomanImageAudit/1.0 (https://ditoman.com/contact.html) python-urllib"
OUT = "data/photo-candidates/markets.json"
R = ""


def get(url):
    for i in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=40) as r:
                time.sleep(1.2)
                return json.loads(r.read())
        except Exception:
            time.sleep(5 * (i + 1))
    return {}


def api(**p):
    p["format"] = "json"
    return get("https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(p))


def search(q, n=6):
    d = api(action="query", list="search", srsearch=q + " filetype:bitmap", srnamespace=6, srlimit=n)
    return [s["title"][5:] for s in d.get("query", {}).get("search", [])]


def info(files):
    out = {}
    for i in range(0, len(files), 20):
        d = api(action="query", titles="|".join("File:" + f for f in files[i:i + 20]), prop="imageinfo",
                iiprop="url|extmetadata|size|mime", iiurlwidth=1280)
        for pg in d.get("query", {}).get("pages", {}).values():
            ii = (pg.get("imageinfo") or [None])[0]
            if not ii:
                continue
            m = ii.get("extmetadata", {})
            out[pg["title"][5:]] = {"w": ii.get("width"), "h": ii.get("height"), "thumb": ii.get("thumburl"),
                                    "page": ii.get("descriptionurl"),
                                    "license": m.get("LicenseShortName", {}).get("value", ""),
                                    "license_url": m.get("LicenseUrl", {}).get("value", ""),
                                    "artist": re.sub("<[^>]+>", "", m.get("Artist", {}).get("value", "")).strip(),
                                    "desc": re.sub("<[^>]+>", "", m.get("ImageDescription", {}).get("value", ""))[:200]}
    return out


photos = json.load(open(R + "data/iran/markets-atlas-photos.json"))
atlas = json.load(open(R + "data/iran/ditoman-markets-atlas-v3-2.json"))
res = {}
for m in atlas["markets"]:
    if m["id"] in photos:
        continue
    by_name = list(dict.fromkeys(search(f'"{m["name_en"]}"') + search(m["name_local"] or m["name_fa"]) + search(m["name_en"])))
    city = re.sub(r"\s*\(.*", "", m["city"])
    by_city = search(f"{city} bazaar OR street OR market", 6)
    res[m["id"]] = {"name": m["name_en"], "city": m["city"], "name_files": info(by_name) if by_name else {},
                    "city_files": info(by_city) if by_city else {}}
    print(m["id"], len(by_name), len(by_city), flush=True)
    json.dump(res, open(OUT, "w"), ensure_ascii=False, indent=1)
