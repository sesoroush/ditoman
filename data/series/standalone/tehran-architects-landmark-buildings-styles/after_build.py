"""Run after build_article.py for this page only: tables that fit a phone (the template minimum is 480 px)
and figure alt texts without link addresses. Usage, from the repo root:
  python3 data/series/standalone/tehran-architects-landmark-buildings-styles/after_build.py"""
import pathlib
import re
SLUG = "tehran-architects-landmark-buildings-styles"
p = pathlib.Path(__file__).resolve().parents[4] / f"{SLUG}.html"
s = p.read_text(encoding="utf-8")


def fit(m):
    t = m.group(0)
    cols = len(re.findall(r"<th\b", t))
    t = t.replace("<table>", '<table style="min-width:0!important;font-size:clamp(12.5px,3.4vw,1rem)">', 1)
    return re.sub(r"<(t[hd])>", r'<\1 style="padding:9px clamp(5px,1.4vw,10px)">', t) if cols >= 3 else t


def alt(m):
    a = re.sub(r"https?://\S+", "", m.group(1))
    a = re.split(r"عکس آرشیوی:|Archive photo:|داده:|Data:|نمودار:|Chart:", a)[0]
    return 'alt="' + re.sub(r"\s+", " ", a).strip(" ،,.") + '"'


s = re.sub(r'<div class="tw"><table>.*?</table>', fit, s, flags=re.S)
s = re.sub(r'(?<=loading="lazy" )alt="([^"]*)"', alt, s)
# tall pictures keep a readable size on a wide screen and stay on one page of the PDF (the two charts are drawn for a phone)
for name, width in ((r"chart-[a-z-]+", 480), ("half-built", 560)):
    s = re.sub(r'(<img [^>]*src="photos/[^"]*/' + name + r'\.webp"[^>]*style=")width:100%',
               lambda m: f"{m.group(1)}display:block;margin:0 auto;max-width:{width}px;width:100%", s)
p.write_text(s, encoding="utf-8")
