"""Supply the public hosting metadata that a disconnected Pages container cannot fetch."""
import json
import os
import re
import sys
from pathlib import Path

source, dest = map(Path, sys.argv[1:])
host = (source/"CNAME").read_text().strip()
if host != "ditoman.com":
    raise ValueError(f"Unexpected Pages domain: {host!r}")
original = (source/"_config.yml").read_text()
defaults = {"url":"https://"+host, "baseurl":""}
if "QA_REPO_DESCRIPTION" in os.environ:
    defaults["description"] = os.environ["QA_REPO_DESCRIPTION"]
with dest.open("w") as f:
    f.write(original+"\n")
    for key,value in defaults.items():
        if not re.search(rf"""^['"]?{key}['"]?\s*:""",original,re.M):
            f.write(f"{key}: {json.dumps(value,ensure_ascii=False)}\n")
