"""Working branch only: contact sheets of Commons photos, with author and licence, to choose from."""
import io, json, re, sys, time, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw
UA = {"User-Agent": "DitomanPhotoPicker/1.0 (https://ditoman.com; editorial)"}
Q = {
 "industry2": ["Foolad Mobarakeh", "Mobarakeh Steel Company", "Lale petrochemical", "Assaluyeh", "Pars Special Energy Economic Zone", "Mahshahr petrochemical", "Persian Gulf Star refinery", "Isfahan oil refinery", "Iran Khodro", "Saipa factory", "Iran steel mill", "Hormozal aluminium", "Tehran refinery"],
 "tech2": ["Pardis Technology Park", "Azadi Innovation Factory", "Iranian National Observatory telescope", "Royan Institute", "Iranian satellite", "Tehran startup", "Iran robot", "Milad Tower", "Milad tower from below", "Iran nanotechnology", "Pasteur Institute of Iran", "Tehran technology exhibition"],
 "energy2": ["Karun-3 dam", "Karun 4 dam", "Dez dam Iran", "Karaj dam", "Shahid Abbaspour dam", "Seymareh dam", "Masjed Soleyman dam", "Lar Dam", "Sefid Rud dam", "Iran power plant", "Damavand power plant", "Iran photovoltaic", "Shushtar water system", "Taleghan dam", "Iran oil platform"],
 "resources2": ["Sarcheshmeh", "Sungun mine", "Miduk copper", "Chadormalu", "Gol Gohar mine", "Iran copper smelter", "Garmsar salt mine", "Iran salt cave", "Neyshabur turquoise", "Hormuz island", "Rainbow mountains Iran", "Aladaglar", "Iran travertine quarry", "Badab-e Surt", "Lut desert kaluts"],
 "transport2": ["Shahid Rajaee Port", "Bandar Abbas", "Imam Khomeini port", "Chabahar", "Anzali port", "Tehran Metro", "Imam Khomeini International Airport", "Sadr Expressway", "Tehran railway station", "Trans-Iranian Railway"],
 "scale2": ["gold shop Iran", "Tehran bazaar gold", "Iranian gold coin", "Iran rial", "Tehran Grand Bazaar", "Iran jewellery", "Persian scale balance", "Ganjali Khan bazaar", "Timcheh Amin al-Dowleh", "Qom Timcheh carpet bazaar", "Isfahan bazaar copper", "Tajrish bazaar"],
}
api = "https://commons.wikimedia.org/w/api.php?"
def get(u):
    for i in range(4):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=40).read()
        except Exception as e: err = e; time.sleep(2 + 3 * i)
    print("failed", u[:120], err); return b""
clean = lambda s: re.sub(r"\s+", " ", re.sub("<[^>]+>", "", s or "")).strip()
def search(q, n):
    for turn in range(5):
      time.sleep(1.2)
      raw = get(api + urllib.parse.urlencode({"action": "query", "format": "json", "generator": "search", "gsrnamespace": 6, "gsrlimit": n, "gsrsearch": q + " filetype:bitmap",
        "prop": "imageinfo", "iiprop": "url|size|extmetadata", "iiurlwidth": 500}))
      try: d = json.loads(raw or b"{}")
      except ValueError: d = {"error": "text"}
      if "error" not in d: break
      print("again", q, str(d["error"])[:80]); time.sleep(8 * (turn + 1))
    out = []
    for p in sorted((d.get("query") or {}).get("pages", {}).values(), key=lambda p: p["index"]):
        i = p["imageinfo"][0]; m = i.get("extmetadata", {}); v = lambda k: clean(m.get(k, {}).get("value", ""))
        if i["width"] < 1300 or i["width"] < i["height"] * .62 or not re.search("CC|Public|FAL|GFDL", v("LicenseShortName")): continue
        out.append({"title": p["title"], "w": i["width"], "h": i["height"], "thumb": i["thumburl"], "url": i["url"], "author": v("Artist")[:120], "lic": v("LicenseShortName"),
                    "licurl": v("LicenseUrl"), "date": v("DateTimeOriginal")[:20], "assess": v("Assessments"), "desc": v("ImageDescription")[:160]})
    return out
import os
os.makedirs("cands", exist_ok=True); allm = {}
for key, qs in Q.items():
    seen, items = set(), []
    for q in qs:
        good = []
        for x in good + search(q, 40):
            if x["title"] not in seen and sum(y["q"] == q for y in items) < 13: seen.add(x["title"]); x["q"] = q; items.append(x)
    with ThreadPoolExecutor(3) as ex: pics = list(ex.map(lambda x: get(x["thumb"]), items))
    ok = [(x, b) for x, b in zip(items, pics) if b]; allm[key] = [x for x, _ in ok]
    W, H, C = 300, 200, 7
    for s in range(0, len(ok), 42):
        part = ok[s:s + 42]; sh = Image.new("RGB", (C * W, -(-len(part) // C) * H), "#222"); d = ImageDraw.Draw(sh)
        for n, (x, b) in enumerate(part):
            try: im = Image.open(io.BytesIO(b)).convert("RGB")
            except Exception: continue
            r = max(296 / im.width, 196 / im.height); im = im.resize((int(im.width * r) + 1, int(im.height * r) + 1)); l, t = (im.width - 296) // 2, (im.height - 196) // 2
            px, py = n % C * W, n // C * H; sh.paste(im.crop((l, t, l + 296, t + 196)), (px, py)); d.rectangle((px, py, px + 44, py + 20), fill="#000"); d.text((px + 5, py + 4), str(s + n) + ("*" if x["assess"] else ""), fill="#ff0")
        sh.save(f"cands/{key}-{s // 42}.jpg", quality=82)
json.dump(allm, open("cands/meta2.json", "w"), ensure_ascii=False, indent=0)
print({k: len(v) for k, v in allm.items()})
