"""Download the chosen files (selection.json) at full working size with their credits: photos 1600 px, logos 512 px."""
import json, os, re, time, urllib.request, urllib.parse
UA = "DitomanImageAudit/1.0 (https://ditoman.com/contact.html) python-urllib"
OUT = "data/photo-candidates/final"
os.makedirs(OUT, exist_ok=True)


def get(url, raw=False):
    for i in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=60) as r:
                d = r.read()
            time.sleep(0.7)
            return d if raw else json.loads(d)
        except Exception as e:
            print("retry", url[:120], e)
            time.sleep(4 * (i + 1))
    return None


sel = json.load(open("scripts/photo_finder/selection.json"))
credits = {}
for kind, width in (("photos", 1600), ("logos", 512)):
    for slug, name in sel[kind].items():
        d = get("https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode({
            "action": "query", "format": "json", "titles": "File:" + name, "prop": "imageinfo",
            "iiprop": "url|extmetadata|size", "iiurlwidth": width})) or {}
        for pg in d.get("query", {}).get("pages", {}).values():
            ii = (pg.get("imageinfo") or [None])[0]
            if not ii:
                print("missing", name)
                continue
            url = ii.get("thumburl") or ii["url"]
            if ii.get("width", 0) <= width and not name.lower().endswith(".svg"):
                url = ii["url"]
            data = get(url, raw=True)
            if not data:
                continue
            ext = "png" if url.lower().endswith((".png", ".svg.png")) else "jpg"
            path = f"{OUT}/{kind}-{slug}.{ext}"
            open(path, "wb").write(data)
            m = ii.get("extmetadata", {})
            credits[f"{kind}/{slug}"] = {"file": name, "path": path, "page": ii.get("descriptionurl"),
                                         "license": m.get("LicenseShortName", {}).get("value", ""),
                                         "license_url": m.get("LicenseUrl", {}).get("value", ""),
                                         "artist": re.sub("<[^>]+>", "", m.get("Artist", {}).get("value", "")).strip()}
json.dump(credits, open(f"{OUT}/credits.json", "w"), ensure_ascii=False, indent=1)
print(len(credits), "files")
