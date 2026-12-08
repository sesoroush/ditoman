"""Fingerprint exported assets and check whether changed HTML survives regeneration."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path
from lxml import html

root, out = map(Path, sys.argv[1:3])
pages = sys.argv[3:]
files, stable = {}, {}
revision=(out/"revision").read_text().strip().encode()
theme_key=b"/assets/css/style.css?v="+revision
for path in sorted(root.rglob("*")):
    if path.is_file():
        with path.open("rb") as stream:
            name = path.relative_to(root).as_posix()
            files[name] = hashlib.file_digest(stream, "sha256").hexdigest()
        stable[name] = files[name]
        if name.endswith(".html"):
            data = path.read_bytes()
            if theme_key in data:
                stable[name] = hashlib.sha256(data.replace(theme_key,b"/assets/css/style.css?v=BUILD")).hexdigest()
        elif name in ("data/publish-log.json", "data/editorial-image-audit.json"):
            data = json.loads(path.read_bytes())
            data.pop("checked",None)
            stable[name] = hashlib.sha256(json.dumps(data,sort_keys=True).encode()).hexdigest()
(out / "files.json").write_text(json.dumps(files))
(out / "stable-files.json").write_text(json.dumps(stable))
drift = []
snapshots = {}
for page in pages:
    committed = subprocess.run(["git","show","HEAD:"+page],capture_output=True)
    if committed.returncode:
        continue
    if not (root/page).is_file():
        drift.append([page,"absent from Pages output"])
        continue
    def signals(blob):
        tree=html.fromstring(blob,parser=html.HTMLParser(encoding="utf-8"))
        return {
            "language":tree.xpath("//html/@lang|//body/@data-lang"),
            "title":tree.xpath("//title/text()"),
            "metadata":tree.xpath('//meta[@name="description" or @name="twitter:description" or @property="og:description"]/@content'),
            "canonical":tree.xpath('//link[@rel="canonical"]/@href'),
            "hreflang":[(e.get("hreflang"),e.get("href")) for e in tree.xpath("//link[@hreflang]")],
            "structured-data":[json.loads(e) for e in tree.xpath('//script[@type="application/ld+json"]/text()')],
            "visible-copy":[" ".join(" ".join(e.itertext()).split()) for e in tree.xpath("//main//p|//main//h1|//main//h2")],
            "links":tree.xpath("//a/@href"), "images":tree.xpath("//img/@src|//source/@srcset")
        }
    before, after = signals(committed.stdout), signals((root/page).read_bytes())
    def hashes(fields):
        return {key:hashlib.sha256(json.dumps(value,sort_keys=True,ensure_ascii=False).encode()).hexdigest()
                for key,value in fields.items()}
    snapshots[page] = {"committed":hashes(before),"exported":hashes(after)}
    for key in before:
        if before[key] != after[key]:
            drift.append([page,key])
(out/"signals.json").write_text(json.dumps(snapshots))
(out/"drift.json").write_text(json.dumps(drift))
print("Exported files",len(files),"changed-page build drift",drift[:30])
