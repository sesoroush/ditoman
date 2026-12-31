#!/usr/bin/env python3
"""Publishing check: the site and the Telegram channel tell the same story (4 Dec 2026).

A report is published once, as its Persian page (slug.html); the Telegram post (telegram/<file>.md) links that page
and uses its cover (social/<slug>/tg.png). This script checks the two halves against each other.

  python3 scripts/publish_check.py              report on the last 7 days; writes data/publish-log.json
                                                (run by the Search upkeep workflow after every build)
  python3 scripts/publish_check.py --gate F...  before Telegram sends the post files F: stop (exit 1) when a post links
                                                a ditoman.com page or image that is not on the site, or repeats a report
                                                that an earlier post already announced, or shows a photo an earlier report post
                                already showed (scripts/photo_repeat.py) (--allow-repeat to send anyway)

Instagram account (CL-2026-12-18-15): the media's account is instagram.com/ditoman.media. ditoman.tmn is the token's
account and belongs only on the ten token pages (tmn.html, tmn.<lang>.html). Both modes warn, without stopping, when a
page or a post outside those pages has ditoman.tmn (usually a "Follow along" row copied from an old page).

Report checks, for every Persian report first published in the last 7 days:
  in the search index, with a cover file; in sitemap.xml; in news-sitemap.xml when under two days old;
  on the homepage (lead, editors' picks or latest) when under two days old; how many Telegram posts link it.
Nothing is posted, edited or deleted by this script.
"""
import datetime
import json
import pathlib
import re
import subprocess
import sys
import media_site
from image_quality import valid as valid_image

ROOT = pathlib.Path(__file__).resolve().parent.parent
LINK = re.compile(r"https://ditoman\.com/([A-Za-z0-9_./-]*)")
LOG = ROOT / "data" / "publish-log.json"
TOKEN_IG = re.compile(r"ditoman\.tmn", re.I)
TOKEN_PAGE = re.compile(r"^tmn(\.[a-z]{2})?\.html$")   # the ten token pages: tmn.html, tmn.en.html ... tmn.zh.html


def token_instagram(paths=None):
    """Warnings for ditoman.tmn outside the ten token pages: every page at the site root, or only the given files.
    preview/ (old design previews) is not published as an article and is skipped."""
    if paths is None:
        paths = [p.relative_to(ROOT).as_posix() for p in sorted(ROOT.glob("*.html"))]
    out = []
    for rel in paths:
        name = rel.rsplit("/", 1)[-1]
        if TOKEN_PAGE.match(name) or rel.startswith("preview/"):
            continue
        f = ROOT / rel
        if not f.is_file():
            continue
        n = len(TOKEN_IG.findall(f.read_text(encoding="utf-8", errors="ignore")))
        if n:
            out.append(f"{rel}: {n} link(s) to instagram ditoman.tmn (the token's account); the media's is ditoman.media")
    return out


def git(*args):
    try:
        return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, check=True).stdout
    except (subprocess.CalledProcessError, FileNotFoundError):
        return ""


def page_of(path):
    """ditoman.com/<path> -> the file that serves it, or None for the home page."""
    path = path.split("?")[0].split("#")[0].rstrip("/.,;:")
    if path in ("", "index.html"):
        return "index.html"
    if not path.endswith((".html", ".png", ".webp", ".jpg", ".pdf", ".xml", ".json")) and "." not in path.rsplit("/", 1)[-1]:
        path += ".html"   # ditoman.com/prices -> prices.html
    return path


def post_parts(md):
    text = md.read_text(encoding="utf-8")
    first = text.splitlines()[0] if text else ""
    images = []
    m = re.match(r"^(image|images):\s*(.+)$", first)
    if m:
        images = [x.strip() for x in m.group(2).split(",") if x.strip()]
    links = [page_of(u) for u in LINK.findall(text)]
    return images, links


def posts():
    """Channel posts (not drafts, not the English folder), oldest first by the time they were added."""
    added = {}
    out = git("log", "--diff-filter=A", "--name-only", "--format=@%cI", "--", "telegram/*.md")
    when = ""
    for line in out.splitlines():
        if line.startswith("@"):
            when = line[1:]
        elif line.strip():
            added.setdefault(line.strip(), when)
    files = [p for p in (ROOT / "telegram").glob("*.md")]
    return sorted(files, key=lambda p: added.get(f"telegram/{p.name}", "9999"))


def reports_announced(files):
    """Report page -> the posts that announce it: the post links the page and shows that report's own cover
    (social/<slug>/...). A news post that only links an older report as background is not an announcement of it."""
    stories = {e["u"] for e in json.loads(media_site.read(ROOT / "search-index.json")) if e.get("k") == "story"}
    seen = {}
    for p in files:
        images, links = post_parts(p)
        for u in dict.fromkeys(links):
            if u in stories and any(img.startswith(f"social/{u[:-5]}/") for img in images):
                seen.setdefault(u, []).append(p.name)
    return seen


def photo_repeats(p, earlier):
    """scripts/photo_repeat.py; a fault there never holds back a post."""
    try:
        import photo_repeat
        return photo_repeat.repeats(p, earlier)[:3]
    except Exception as exc:
        print(f"::warning::The picture of {p.name} could not be compared with earlier posts ({type(exc).__name__}).")
        return []


def gate(files, allow_repeat=False):
    problems = []
    earlier = [p for p in posts() if f"telegram/{p.name}" not in files]
    announced = reports_announced(earlier)
    for f in files:
        p = ROOT / f
        if not p.exists():
            problems.append(f"{f}: the post file is missing")
            continue
        images, links = post_parts(p)
        for img in images:
            if not (ROOT / img).exists():
                problems.append(f"{f}: image {img} is not in the repository")
        for u in links:
            if not (ROOT / u).exists():
                problems.append(f"{f}: links ditoman.com/{u}, which is not on the site yet")
        story = reports_announced([p])
        for u in story:
            if u in announced and not allow_repeat:
                problems.append(f"{f}: {u} was already announced by {', '.join(announced[u])}")
        if not allow_repeat:
            for name, why in photo_repeats(p, earlier):
                problems.append(f"{f}: its picture was already used by {name} ({why}); find another photo for the report and the post")
    for x in token_instagram(files):
        print("WARNING:", x)
    for x in problems:
        print("STOP:", x)
    if problems:
        print("Nothing was sent. Fix the post or the page, or run the workflow by hand to send a repeat on purpose.")
        return 1
    try:   # only a reminder, never a reason to stop: a post sent before its PDF is on the media site carries the ditoman.com address for good
        import pdf_media
        new = {x for f in files for x in re.findall(r"ditoman\.com/pdf/([\w-]+)\.pdf", pathlib.Path(f).read_text(encoding="utf-8"))}
        for x in sorted(new):
            if pdf_media.on() and pdf_media.is_new(x) and pdf_media.find(x) is None:
                print(f"NOTE: the new PDF {x} is not on the media site yet. Run this before you push the post: python3 scripts/pdf_media.py publish {x}")
    except Exception as exc:
        print(f"note: media site not asked ({type(exc).__name__})")
    print(f"{len(files)} post(s) checked: every linked page and image is on the site, no repeated report.")
    return 0


def report(days=7):
    now = datetime.datetime.now(datetime.timezone.utc)
    since = now - datetime.timedelta(days=days)
    index = {e["u"]: e for e in json.loads(media_site.read(ROOT / "search-index.json"))}
    sitemap = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
    news = (ROOT / "news-sitemap.xml").read_text(encoding="utf-8")
    home = (ROOT / "index.html").read_text(encoding="utf-8")
    announced = reports_announced(posts())
    rows, problems = [], []
    out = git("log", "--diff-filter=A", "--name-only", "--format=@%cI", "--", "*.html")
    first = {}
    when = ""
    for line in out.splitlines():
        if line.startswith("@"):
            when = line[1:]
        elif line.strip():
            first[line.strip()] = when
    for name, ts in first.items():
        e = index.get(name)
        if not e or e.get("k") != "story" or name.startswith("book-") or not ts:
            continue
        t = datetime.datetime.fromisoformat(ts).astimezone(datetime.timezone.utc)
        if t < since:
            continue
        age_h = (now - t).total_seconds() / 3600
        r = {"page": name, "published": t.strftime("%Y-%m-%dT%H:%M:%SZ"),
             "cover": bool(e.get("i")) and valid_image(e["i"]) and not e["i"].startswith("editorial/_desk-") and e["i"] != "og-site.jpg",
             "sitemap": f"https://ditoman.com/{name}<" in sitemap,
             "news_sitemap": f"https://ditoman.com/{name}<" in news,
             "homepage": f'href="{name}"' in home,
             "telegram": announced.get(name, [])}
        if not r["cover"]:
            problems.append(f"{name}: no cover image")
        if not r["sitemap"]:
            problems.append(f"{name}: not in sitemap.xml")
        if age_h < 48 and not r["news_sitemap"]:
            problems.append(f"{name}: under two days old but not in news-sitemap.xml")
        if age_h < 48 and not r["homepage"]:
            problems.append(f"{name}: under two days old but not on the homepage")
        if len(r["telegram"]) > 1:
            problems.append(f"{name}: announced {len(r['telegram'])} times on Telegram ({', '.join(r['telegram'])})")
        rows.append(r)
    rows.sort(key=lambda r: r["published"], reverse=True)
    for p in posts()[-20:]:   # the newest posts: every link and image must be on the site
        images, links = post_parts(p)
        for img in images:
            if not (ROOT / img).exists():
                problems.append(f"telegram/{p.name}: image {img} is not in the repository")
        for u in links:
            if not (ROOT / u).exists():
                problems.append(f"telegram/{p.name}: links ditoman.com/{u}, which is not on the site")
    # every picture the homepages ask for must be on the published site (Issue #11, 4 Dec 2026): the file exists, and no
    # folder on its path starts with "_" unless _config.yml includes it (GitHub Pages skips such folders)
    cfg = (ROOT / "_config.yml").read_text(encoding="utf-8")
    included = set(re.findall(r'^\s*-\s*"([^"]+)"', cfg.split("exclude:")[0], re.M)) if "include:" in cfg else set()
    for home in sorted(ROOT.glob("index*.html")):
        src = home.read_text(encoding="utf-8")
        refs = set(re.findall(r'<img\b[^>]*\bsrc="([^"]+)"', src))
        for ss in re.findall(r'\bsrcset="([^"]+)"', src):
            refs.update(part.strip().split(" ")[0] for part in ss.split(","))
        for u in sorted(refs):
            if u.startswith(("http", "data:", "//")) or not u:
                continue
            u = u.split("?")[0]
            if not (ROOT / u).exists():
                problems.append(f"{home.name}: picture {u} is not in the repository")
            elif any(seg.startswith("_") and seg not in included and "/".join(u.split("/")[:i + 1]) not in included
                     for i, seg in enumerate(u.split("/")[:-1])):
                problems.append(f"{home.name}: picture {u} is in a folder GitHub Pages does not publish")
    warnings = token_instagram()
    LOG.write_text(json.dumps({"checked": now.strftime("%Y-%m-%dT%H:%M:%SZ"), "days": days, "problems": problems,
                               "warnings": warnings, "reports": rows}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{len(rows)} reports from the last {days} days checked; {len(problems)} problem(s).")
    for x in problems:
        print("  -", x)
    if warnings:
        print(f"{len(warnings)} warning(s):")
        for x in warnings:
            print("  - WARNING:", x)
        gh = __import__("os").environ.get("GITHUB_ACTIONS")
        for x in warnings if gh else []:
            print(f"::warning title=Instagram account::{x}")
    return 0


if __name__ == "__main__":
    args = sys.argv[1:]
    if args and args[0] == "--gate":
        allow = "--allow-repeat" in args
        sys.exit(gate([a for a in args[1:] if a != "--allow-repeat"], allow))
    sys.exit(report())
