"""Working branch only: contact sheets of Commons photos, with author and licence, to choose from."""
import io, json, re, sys, time, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw
UA = {"User-Agent": "DitomanPhotoPicker/1.0 (https://ditoman.com; editorial)"}
Q = {
 "industry": ["Foolad Mobarakeh", "Asaluyeh petrochemical", "South Pars gas", "Isfahan refinery", "Iran Khodro factory", "Iran factory worker welding", "Abadan refinery", "Esfahan steel"],
 "tech": ["Milad Tower night", "Pardis Technology Park", "Royan institute laboratory", "Iranian National Observatory", "Iran laboratory scientist", "Iran satellite launch", "Sharif University of Technology", "Azadi Tower night", "Inotex Tehran"],
 "energy": ["Karun-3 Dam", "Karun-4 Dam", "Dez Dam", "Amir Kabir Dam Iran", "Manjil wind farm", "Latian Dam", "Iran solar power plant", "Lar dam", "Gotvand dam", "Shahid Abbaspour dam"],
 "resources": ["Sarcheshmeh copper mine", "Sungun copper mine", "Iran mine", "Iran salt mine Garmsar", "Nishapur turquoise mine", "Hormuz island colorful", "Iran stone quarry", "Aladaglar mountains Iran", "Iran salt lake aerial"],
 "transport": ["Veresk Bridge", "Bandar Abbas port", "Tehran Metro station", "Tabiat Bridge", "Iran railway train", "Tehran highway night", "Chabahar port", "Iran container ship port", "Bushehr port", "Urmia lake bridge"],
 "culture": ["Nasir-ol-molk Mosque", "Naqsh-e Jahan Square", "Shah Mosque Isfahan", "Sheikh Lotfollah Mosque dome", "Persepolis", "Si-o-se-pol night", "Khaju Bridge night", "Yazd skyline", "Tabatabaei House", "Borujerdi House", "Eram Garden"],
 "atlas": ["Tehran skyline", "Tehran night aerial", "Tehran Stock Exchange", "Tehran skyscraper", "Tehran towers Alborz", "Iran Mall", "Tehran modern architecture"],
 "scale": ["gold bazaar Iran", "Tehran Grand Bazaar", "Iranian rial banknotes", "Bahar Azadi coin", "jewellery shop Iran", "Tabriz bazaar", "Vakil Bazaar", "Iran bazaar spices scale", "Kashan bazaar Timcheh"],
 "learning": ["National Library of Iran", "Tehran Book Garden", "Iran Mall library", "Astan Quds Razavi library", "Iran school students", "Iran bookshop", "University of Tehran gate", "Tomb of Hafez night", "Isfahan calligraphy", "Tehran bookstore Enghelab"],
}
api = "https://commons.wikimedia.org/w/api.php?"
def get(u):
    for i in range(4):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=40).read()
        except Exception as e: err = e; time.sleep(2 + 3 * i)
    print("fail", u[:120], err); return b""
clean = lambda s: re.sub(r"\s+", " ", re.sub("<[^>]+>", "", s or "")).strip()
def search(q, n):
    d = json.loads(get(api + urllib.parse.urlencode({"action": "query", "format": "json", "generator": "search", "gsrnamespace": 6, "gsrlimit": n, "gsrsearch": q + " filetype:bitmap",
        "prop": "imageinfo", "iiprop": "url|size|extmetadata", "iiurlwidth": 500})) or b"{}")
    out = []
    for p in sorted((d.get("query") or {}).get("pages", {}).values(), key=lambda p: p["index"]):
        i = p["imageinfo"][0]; m = i.get("extmetadata", {}); v = lambda k: clean(m.get(k, {}).get("value", ""))
        if i["width"] < 1700 or i["width"] < i["height"] * .62 or not re.search("CC|Public|FAL|GFDL", v("LicenseShortName")): continue
        out.append({"title": p["title"], "w": i["width"], "h": i["height"], "thumb": i["thumburl"], "url": i["url"], "author": v("Artist")[:120], "lic": v("LicenseShortName"),
                    "licurl": v("LicenseUrl"), "date": v("DateTimeOriginal")[:20], "assess": v("Assessments"), "desc": v("ImageDescription")[:160]})
    return out
import os
os.makedirs("cands", exist_ok=True); allm = {}
for key, qs in Q.items():
    seen, items = set(), []
    for q in qs:
        good = search(q + ' hastemplate:"Quality image"', 8) + search(q + ' hastemplate:"Assessments"', 6)
        for x in good + search(q, 20):
            if x["title"] not in seen and sum(y["q"] == q for y in items) < 14: seen.add(x["title"]); x["q"] = q; items.append(x)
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
json.dump(allm, open("cands/meta.json", "w"), ensure_ascii=False, indent=0)
print({k: len(v) for k, v in allm.items()})
