"""Temporary (branch claude/lesson-covers-20270102): small previews of free Wikimedia Commons photographs to choose lesson covers from."""
import json, re, time, pathlib, urllib.request, urllib.parse
ROOT = pathlib.Path(__file__).resolve().parent.parent; OUT = ROOT / "assets/brand-src/lc"; OUT.mkdir(parents=True, exist_ok=True)
UA = "DitomanBot/1.0 (https://ditoman.com; lesson cover photos) python-urllib"
def get(u):
    for k in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": UA}), timeout=60) as r: d = r.read()
            time.sleep(.5); return d
        except urllib.error.HTTPError as e:
            if e.code in (429, 503) and k < 4: time.sleep(12 * (k + 1)); continue
            raise
api = "https://commons.wikimedia.org/w/api.php?format=json&action=query&prop=imageinfo&iiprop=url|size|extmetadata&iiurlwidth="
idx = json.loads((OUT / "index.json").read_text()) if (OUT / "index.json").exists() else {}
strip = lambda s: re.sub(r"\s+", " ", re.sub("<[^>]+>", "", s or "")).strip()
for line in (ROOT / "assets/fetch.txt").read_text(encoding="utf-8").splitlines():
    if not line.startswith("@"): continue
    key, mode, q = [x.strip() for x in line[1:].split("|", 2)]
    try:
        if mode == "full":
            r = json.loads(get(api + "1920&titles=" + urllib.parse.quote(q)))
            p = next(iter(r["query"]["pages"].values())); ii = p["imageinfo"][0]
            (OUT / f"full-{key}.jpg").write_bytes(get(ii.get("thumburl") or ii["url"]))
            idx["full-" + key] = dict(title=p["title"], page=ii["descriptionurl"], meta={k: strip(v.get("value") if isinstance(v.get("value"), str) else str(v.get("value"))) for k, v in ii["extmetadata"].items()})
            continue
        if any(k.startswith(key + "-") for k in idx): continue
        for k in range(4):
          r = json.loads(get(api + "500&generator=search&gsrnamespace=6&gsrlimit=24&gsrsearch=" + urllib.parse.quote(q + " filetype:bitmap")))
          if (r.get("query") or {}).get("pages"): break
          print("EMPTY", key, str(r)[:200]); time.sleep(15)
        time.sleep(2); n = 0
        for p in sorted((r.get("query") or {}).get("pages", {}).values(), key=lambda x: x.get("index", 99)):
            ii = p["imageinfo"][0]; m = ii.get("extmetadata", {}); lic = strip((m.get("LicenseShortName") or {}).get("value"))
            if ii["width"] < 1600 or ii["height"] > ii["width"] * .95 or not re.match(r"(CC BY|CC0|Public domain|PDM|No restrictions)", lic) or re.search("NC|ND", lic): continue
            if not re.search(r"\.jpe?g$", p["title"], re.I): continue
            f = f"{key}-{n}"; (OUT / f"{f}.jpg").write_bytes(get(ii["thumburl"]))
            idx[f] = dict(title=p["title"], page=ii["descriptionurl"], lic=lic, author=strip((m.get("Artist") or {}).get("value"))[:120], size=[ii["width"], ii["height"]], desc=strip((m.get("ImageDescription") or {}).get("value"))[:200], date=strip((m.get("DateTimeOriginal") or {}).get("value"))[:30])
            n += 1
            if n == 5: break
        print(key, q, n)
    except Exception as e: print("ERR", key, q, e)
(OUT / "index.json").write_text(json.dumps(idx, ensure_ascii=False, indent=0))
