"""Download small review copies (500 px) of the candidates found by companies.py and markets.py.
Temporary helper (9 Dec 2026) for adding photos to company and market pages; run on GitHub, not published."""
import json, os, re, time, urllib.request
UA = "DitomanImageAudit/1.0 (https://ditoman.com/contact.html) python-urllib"
OUT = "data/photo-candidates/files"


def fetch(url, path):
    for i in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=60) as r:
                open(path, "wb").write(r.read())
            time.sleep(0.5)
            return True
        except Exception as e:
            print("retry", url, e)
            time.sleep(4 * (i + 1))
    return False


index = {}
for group in ("companies", "markets"):
    p = f"data/photo-candidates/{group}.json"
    if not os.path.exists(p):
        continue
    for key, rec in json.load(open(p)).items():
        files = {}
        for k in ("files", "name_files", "city_files"):
            files.update({f"{k[0]}:{n}": v for n, v in (rec.get(k) or {}).items()})
        n = 0
        for name, inf in files.items():
            if n >= 7 or not inf.get("thumb") or (inf.get("w") or 0) < 300:
                continue
            url = re.sub(r"/\d+px-", "/500px-", inf["thumb"])
            os.makedirs(f"{OUT}/{group}/{key}", exist_ok=True)
            path = f"{OUT}/{group}/{key}/{n}.{'png' if url.endswith('.png') else 'jpg'}"
            if fetch(url, path):
                index[path] = {"group": group, "key": key, "file": name.split(":", 1)[1], **inf}
                n += 1
json.dump(index, open("data/photo-candidates/index.json", "w"), ensure_ascii=False, indent=1)
print(len(index), "review copies")
