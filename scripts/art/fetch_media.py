#!/usr/bin/env python3
"""Fetch freely licensed images for verified art records (runs on the GitHub runner: the build machine has no web access).

Reads data/art-culture/media-requests.json. For every item:
  wiki       English Wikipedia article: its lead image file is a candidate
  commons_q  Wikimedia Commons search phrase: the top files are candidates
  met_q      The Met open-access search: public-domain objects with images are candidates
  file       an exact Commons file ("File:...") chosen after review: downloaded at full width 1600
  met        an exact Met object id chosen after review: its primary image is downloaded

Candidates (licence, author, small preview) go to assets/art-src/<id>/ and data/art-culture/candidates.json so a person can
look at them. Only chosen files are saved to assets/art/<id>.jpg, with their licence in data/art-culture/media.json.
Nothing non-free is ever saved: a file is kept only when its Commons licence is public domain, CC0, CC BY or CC BY-SA,
or the Met marks the object public domain (Open Access, CC0).
"""
import json, pathlib, re, time, urllib.parse, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
REQ = ROOT / "data" / "art-culture" / "media-requests.json"
CAND = ROOT / "data" / "art-culture" / "candidates.json"
MEDIA = ROOT / "data" / "art-culture" / "media.json"
SRC = ROOT / "assets" / "art-src"
OUT = ROOT / "assets" / "art"
UA = "DitomanBot/1.0 (https://ditoman.com; art encyclopedia images) python-urllib"
FREE = re.compile(r"^(public domain|pd|cc0|fal|free art licen[cs]e|cc[ -]by(-sa)?( \d\.\d)?|cc[ -]by(-sa)? \d\.\d [a-z]+|attribution|no restrictions)", re.I)


def get(url, binary=False):
    for attempt in range(5):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=60) as r:
                data = r.read()
            time.sleep(1.0)
            return data if binary else json.loads(data)
        except urllib.error.HTTPError as ex:
            if ex.code in (429, 503) and attempt < 4:
                time.sleep(8 * (attempt + 1))
                continue
            raise


def strip(s):
    return re.sub(r"<[^>]+>", "", s or "").strip()


def commons_info(title, width=400):
    q = urllib.parse.urlencode({"action": "query", "titles": title, "prop": "imageinfo", "iiprop": "url|extmetadata|size|mime",
                                "iiurlwidth": width, "format": "json"})
    d = get("https://commons.wikimedia.org/w/api.php?" + q)
    page = next(iter(d["query"]["pages"].values()))
    if "imageinfo" not in page:
        return None
    ii = page["imageinfo"][0]
    m = ii.get("extmetadata", {})
    lic = strip(m.get("LicenseShortName", {}).get("value"))
    return {"file": page["title"], "page": ii.get("descriptionurl"), "thumb": ii.get("thumburl"), "w": ii.get("width"), "h": ii.get("height"),
            "mime": ii.get("mime"), "license": lic, "license_url": strip(m.get("LicenseUrl", {}).get("value")),
            "author": strip(m.get("Artist", {}).get("value"))[:200], "credit": strip(m.get("Credit", {}).get("value"))[:200],
            "nonfree": m.get("NonFree", {}).get("value") == "true", "free": bool(FREE.match(lic)) and m.get("NonFree", {}).get("value") != "true",
            "date": strip(m.get("DateTimeOriginal", {}).get("value"))[:60], "description": strip(m.get("ImageDescription", {}).get("value"))[:300]}


def wiki_lead(article):
    q = urllib.parse.urlencode({"action": "query", "titles": article, "prop": "pageimages", "piprop": "name", "redirects": 1, "format": "json"})
    d = get("https://en.wikipedia.org/w/api.php?" + q)
    page = next(iter(d["query"]["pages"].values()))
    name = page.get("pageimage")
    return ("File:" + name) if name else None


def commons_search(phrase, n=6):
    q = urllib.parse.urlencode({"action": "query", "list": "search", "srsearch": phrase, "srnamespace": 6, "srlimit": n, "format": "json"})
    d = get("https://commons.wikimedia.org/w/api.php?" + q)
    return [x["title"] for x in d["query"]["search"]]


def met_object(oid):
    o = get(f"https://collectionapi.metmuseum.org/public/collection/v1/objects/{oid}")
    return {"met": oid, "title": o.get("title"), "date": o.get("objectDate"), "culture": o.get("culture"), "period": o.get("period"),
            "medium": o.get("medium"), "dimensions": o.get("dimensions"), "credit": o.get("creditLine"), "accession": o.get("accessionNumber"),
            "url": o.get("objectURL"), "public_domain": o.get("isPublicDomain"), "image": o.get("primaryImage"),
            "thumb": o.get("primaryImageSmall"), "artist": o.get("artistDisplayName"), "department": o.get("department")}


def met_search(phrase, n=5):
    q = urllib.parse.urlencode({"q": phrase, "hasImages": "true"})
    d = get("https://collectionapi.metmuseum.org/public/collection/v1/search?" + q)
    out = []
    for oid in (d.get("objectIDs") or [])[:n * 2]:
        try:
            o = met_object(oid)
        except Exception:
            continue
        if o["public_domain"] and o["thumb"]:
            out.append(o)
        if len(out) >= n:
            break
    return out


def save_jpeg(url, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(get(url, binary=True))


def main():
    req = json.loads(REQ.read_text(encoding="utf-8"))
    cands = json.loads(CAND.read_text(encoding="utf-8")) if CAND.exists() else {}
    media = json.loads(MEDIA.read_text(encoding="utf-8")) if MEDIA.exists() else {}
    for it in req["items"]:
        rid = it["id"]
        try:
            if it.get("file") or it.get("met"):
                if it.get("met"):
                    o = met_object(it["met"])
                    if not (o["public_domain"] and o["image"]):
                        print(rid, "Met object not public domain or no image"); continue
                    save_jpeg(o["image"], OUT / f"{rid}.jpg")
                    media[rid] = {"source": "met", "url": o["url"], "license": "Public domain (The Met Open Access, CC0)",
                                  "license_url": "https://creativecommons.org/publicdomain/zero/1.0/", "author": o["artist"] or "",
                                  "credit": o["credit"], "accession": o["accession"], "title": o["title"], "date": o["date"],
                                  "medium": o["medium"], "dimensions": o["dimensions"]}
                else:
                    info = commons_info(it["file"], 1600)
                    if not info or not info["free"]:
                        print(rid, "not free:", info and info["license"]); continue
                    save_jpeg(info["thumb"], OUT / f"{rid}.jpg")
                    media[rid] = {"source": "commons", **{k: info[k] for k in ("file", "page", "license", "license_url", "author", "credit", "date", "w", "h")}}
                print(rid, "saved")
                continue
            found = []
            if it.get("wiki") and it["wiki"]:
                f = wiki_lead(it["wiki"])
                if f:
                    found.append(f)
            if it.get("commons_q"):
                found += [x for x in commons_search(it["commons_q"]) if x not in found]
            rows = []
            for n, f in enumerate(found[:7]):
                info = commons_info(f)
                if not info or not info["thumb"]:
                    continue
                if info["free"]:
                    save_jpeg(info["thumb"], SRC / rid / f"c{n}.jpg")
                info["preview"] = f"assets/art-src/{rid}/c{n}.jpg" if info["free"] else None
                rows.append(info)
            met = []
            if it.get("met_q"):
                try:
                    met = met_search(it["met_q"])
                except Exception as ex:   # the Met search API may refuse a runner; Commons candidates still count
                    print(rid, "met search failed:", ex)
            if met:
                for n, o in enumerate(met):
                    save_jpeg(o["thumb"], SRC / rid / f"m{n}.jpg")
                    o["preview"] = f"assets/art-src/{rid}/m{n}.jpg"
                    rows.append(o)
            cands[rid] = rows
            print(rid, len(rows), "candidates")
        except Exception as ex:
            print(rid, "error:", ex)
    CAND.write_text(json.dumps(cands, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    MEDIA.write_text(json.dumps(media, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
