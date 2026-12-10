"""Split the tall price card into Telegram-friendly pages (each at most 1.2 x its width, so Telegram does not
crop the preview) at section boundaries written by layout.render to market/.cuts.json.
Usage: python3 scripts/report/split.py market/reports/DATE.png  -> market/pages/p1.png, p2.png ..."""
import json, pathlib, sys
from PIL import Image
ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
src = pathlib.Path(sys.argv[1])
im = Image.open(src).convert("RGB")
W, H = im.size
info = json.loads((ROOT / "market" / ".cuts.json").read_text())
limit = int(W * 1.2)
cuts = [c for c in info["cuts"] if 200 < c < H - 150]
pages, start = [], 0
while H - start > limit:
    ok = [c for c in cuts if start + 400 < c <= start + limit]
    end = max(ok) if ok else start + limit
    pages.append((start, end)); start = end
pages.append((start, H))
out = ROOT / "market" / "pages"
out.mkdir(parents=True, exist_ok=True)
for f in out.glob("p*.png"):
    f.unlink()
for i, (a, b) in enumerate(pages, 1):
    im.crop((0, a, W, b)).save(out / f"p{i}.png")
    print(f"p{i}.png", W, b - a)
