"""Run after build_article.py for this page only: tables that fit a phone (the template minimum is 480 px).
Usage, from the repo root:
  python3 data/series/standalone/calm-in-wartime-stress-decisions-rebuilding/after_build.py"""
import pathlib
import re
SLUG = "calm-in-wartime-stress-decisions-rebuilding"
p = pathlib.Path(__file__).resolve().parents[4] / f"{SLUG}.html"
s = p.read_text(encoding="utf-8")


def fit(m):
    t = m.group(0)
    cols = len(re.findall(r"<th\b", t))
    t = t.replace("<table>", '<table style="min-width:0!important;font-size:clamp(12.5px,3.5vw,1rem)">', 1)
    return re.sub(r"<(t[hd])>", r'<\1 style="padding:9px clamp(5px,1.4vw,10px)">', t) if cols >= 3 else t


s = re.sub(r'<div class="tw"><table>.*?</table>', fit, s, flags=re.S)
p.write_text(s, encoding="utf-8")
