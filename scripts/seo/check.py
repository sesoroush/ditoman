"""SEO guard, run by .github/workflows/seo.yml after the build: prints warnings (never fails the build)
for pages that miss the basics: title, description, canonical, an H1, a Persian title on Persian pages,
an English title on English pages, and <img> without alt."""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
FA = re.compile(r"[؀-ۿ]")
LANG = re.compile(r"\.(en|ar|tr|ru|zh|pt|es|fr|de)\.html$")
warn = []
for p in sorted(ROOT.glob("*.html")):
    if p.name == "404.html":
        continue
    s = p.read_text(encoding="utf-8")
    if 'name="robots" content="noindex' in s:
        continue
    t = re.search(r"<title>(.*?)</title>", s, re.S)
    title = t.group(1).strip() if t else ""
    lang = (LANG.search(p.name) or [None, "fa"])[1]
    if not title:
        warn.append((p.name, "no <title>"))
    elif lang == "fa" and any(x.strip() and not FA.search(x) for x in title.split("|")):
        warn.append((p.name, "an English part in the Persian title: " + title))
    elif lang in ("en", "tr", "pt", "es", "fr", "de") and FA.search(title):
        warn.append((p.name, "Persian in the title: " + title))
    dm = re.search(r'<meta\s+name="description"\s+content="([^"]*)"', s)
    # Chinese characters carry about two Latin characters of meaning each, so they count double here
    if not dm or len(dm.group(1)) + len(re.findall(r"[\u4e00-\u9fff]", dm.group(1))) < 30:
        warn.append((p.name, "no description (or shorter than 30 characters)"))
    if 'rel="canonical"' not in s:
        warn.append((p.name, "no canonical"))
    if not re.search(r"<h1\b", s):
        warn.append((p.name, "no H1"))
    body = re.sub(r"<script\b.*?</script>", "", s, flags=re.S)
    noalt = [m for m in re.findall(r"<img\b[^>]*>", body) if " alt=" not in m]
    if noalt:
        warn.append((p.name, f"{len(noalt)} image(s) without an alt attribute"))
for name, msg in warn:
    print(f"::warning file={name}::{msg}")
print(f"SEO check: {len(warn)} warning(s)")
sys.exit(0)
