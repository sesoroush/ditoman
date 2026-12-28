import json, os, re, time, urllib.request, io
from PIL import Image
os.makedirs("cands/big", exist_ok=True)
for k, x in json.load(open("tools/pick.json")).items():
    for u in [re.sub(r"/500px-", f"/{w}px-", x["thumb"]) for w in (1920, 1280)] + [x["url"]]:
        try:
            b = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "DitomanPhotoPicker/1.0 (https://ditoman.com; editorial)"}), timeout=60).read()
            im = Image.open(io.BytesIO(b)).convert("RGB"); im.thumbnail((2000, 2000)); im.save(f"cands/big/{k}.jpg", quality=93); print(k, im.size); break
        except Exception as e: print(k, u[-60:], e); time.sleep(3)
    time.sleep(1)
