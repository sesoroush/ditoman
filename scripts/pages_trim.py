"""Keep the published site under the GitHub Pages limit (1 GB) without taking a picture away from any page.

The repository keeps every picture made for Telegram, Instagram and the daily reports (social/, press/, world/).
Most of them are never shown on a web page: Telegram receives each picture as a file upload from the repository,
not from ditoman.com. This script lists, in a managed block of _config.yml, the pictures that

  * no published page, script, style sheet, feed or index mentions (checked against the built files of this run),
  * no Telegram post of the last 2 days names, and
  * no commit of the last 2 days added or changed,

so GitHub Pages leaves them out. Nothing is deleted. The list is worked out again on every upkeep run: a picture that
a page starts using again is published again by the next run. A whole folder is listed only when none of its files
is used, which keeps the list short.

Manager's decision, 17 Dec 2026 (site over the 1 GB Pages limit):
  * the design-test folder preview/ is never published (PREVIEW), and its pages do not count as users of a picture;
  * the heavy upload-only pictures (STRICT: social/*/tg.png, social/*/post.png, every .png in press/ and world/) are
    published only while a published text file names them. The two-day rules below do not keep them, because Telegram
    uploads them from the repository (photo=@file in .github/workflows/telegram.yml), never from ditoman.com.

  * social/*/tg.jpg, the JPEG copy made for the Telegram upload, follows the same decision (2 Jan 2027): published only
    while a page or list shows it. The list media_site.py writes into posts.html is a record, not a use.

  * the "image" field of telegram/feed.json does not count as a use (manager, 17 Dec 2026): posts.html never shows it;
    it only records which picture went to Telegram. The "thumb" pictures the page does show still count.
  * book jackets (manager, 23 Dec 2026): the originals in assets/books/ are read by the banner builder, not by a page.
    A jacket, or its light copy in assets/books/web/ (scripts/books/jacket_web.py), is published from the first upkeep
    run after a page, script or index names it. The lists the jacket tools keep for themselves (JACKET_LISTS) are no use.
  * pictures served from the media site (scripts/media_site.py, 23 Dec 2026): the old address of a moved picture stays
    published for hold_days (data/media-site.json; 3 since 29 Dec 2026) after the last page, script, feed or list named it, whatever the rules above say, and is then
    left out in any folder. Until it has moved, a picture outside social/, press/ and world/ is always published.
  * size guard: after writing the list, the published size is estimated from the files Jekyll will publish; above
    WARN_MB a ::warning goes to the run log and the run summary.

Run after every page builder (Search upkeep, after build_links.py). --check prints the effect and changes nothing.
"""
import json
import os
import pathlib
import re
import subprocess
import sys
import time

import media_site
import pdf_media

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCOPE = ("social", "press", "world")
JACKETS = "assets/books"
# one folder per story: only these are left out as a whole. In a shared folder (assets/art, img) a new file must not be
# hidden by an old line, so its files are listed one by one
OWN_FOLDER = ("social/", "press/", "world/", "editorial/", "photos/", "data/iran/")
JACKET_LISTS = ("data/books/", JACKETS + "/")
PICTURE = {".png", ".jpg", ".jpeg", ".webp", ".gif", ".avif", ".mp4", ".webm"}
TEXT = {".html", ".js", ".css", ".json", ".xml", ".txt", ".webmanifest", ".svg"}
DAYS = 2
WARN_MB = 950
PREVIEW = "preview"


def strict(rel):
    """Upload-only pictures that stay published only while a published file names them."""
    name = rel.rsplit("/", 1)[-1]
    return (rel.startswith("social/") and name in ("tg.png", "post.png")) or \
        (rel.startswith(("press/", "world/")) and name.lower().endswith(".png"))


def upload_copies():
    """social/*/tg.jpg that no published file shows, here or at the media site: Telegram gets them from the repository."""
    return {p.relative_to(ROOT).as_posix() for p in (ROOT / "social").glob("*/tg.jpg")} - media_site.shown()


START, END = "  # pages-trim:start (written by scripts/pages_trim.py, do not edit by hand)", "  # pages-trim:end"


def corpus(skip=(), media=False):
    """Every text file GitHub Pages publishes, except Telegram post sources (handled by date below) and skip (prefixes).
    media=True: what the pages ask for at the media site counts too."""
    parts = []
    for p in ROOT.rglob("*"):
        if not p.is_file() or p.suffix.lower() not in TEXT:
            continue
        rel = p.relative_to(ROOT).as_posix()
        if rel.startswith((".git/", "scripts/", ".github/", "coordination/", "telegram/admin/", PREVIEW + "/", *skip)) \
                or "/node_modules/" in rel:
            continue
        body = p.read_text(encoding="utf-8", errors="ignore")
        if rel == "telegram/feed.json":
            try:   # the "image" field is a record of what went to Telegram, never shown on the site
                body = json.dumps([{k: v for k, v in it.items() if k != "image"} for it in json.loads(body)])
            except Exception:
                pass
        if rel == "data/editorial.json":   # the share picture ("og") is a record too; a page that uses it names it itself
            body = re.sub(r'"og":\s*"[^"]*"', "", body)
        if media:   # the list media_site.py itself writes into a page is no use of a picture
            body = re.sub(r"<script data-media>.*?</script>", " ", body, flags=re.S)
        for b in media_site.bases():   # asked for at the media site, not here
            body = body.replace(b, "") if media else re.sub(re.escape(b) + r"[^\s\"'()<>,?#\\]+", " ", body)
        parts.append(body)
    return "\n".join(parts)


def recent_telegram():
    """Pictures named by Telegram posts of the last DAYS days (the post may still be queued or edited)."""
    keep, cutoff = set(), time.time() - DAYS * 86400
    for p in (ROOT / "telegram").glob("*.md"):
        m = re.match(r"(\d{4})-(\d{2})-(\d{2})", p.name)
        when = time.mktime(time.strptime("-".join(m.groups()), "%Y-%m-%d")) if m else time.time()
        if when < cutoff:
            continue
        first = p.read_text(encoding="utf-8", errors="ignore").split("\n", 1)[0]
        m = re.match(r"^images?:\s*(.+)$", first)
        if m:
            keep.update(x.strip() for x in m.group(1).split(",") if x.strip())
    return keep


def recent_commits():
    """Files added or changed in the last DAYS days. Needs the full history (fetch-depth: 0); without it, keep all."""
    try:
        if subprocess.run(["git", "rev-parse", "--is-shallow-repository"], cwd=ROOT, capture_output=True,
                          text=True).stdout.strip() == "true" and "--allow-shallow" not in sys.argv:
            return None
        out = subprocess.run(["git", "log", f"--since={DAYS}.days", "--name-only", "--pretty=format:", "--", *SCOPE, *sorted({r.split("/", 1)[0] for r in media_site.state()} - set(SCOPE))],
                             cwd=ROOT, capture_output=True, text=True, check=True).stdout
        return {line.strip() for line in out.splitlines() if line.strip()}
    except Exception:
        return None


def jackets():
    """[entries, bytes] of assets/books: the whole folder while no page names a jacket, otherwise the unused files."""
    files = [p for p in (ROOT / JACKETS).rglob("*") if p.is_file()] if (ROOT / JACKETS).is_dir() else []
    named = set(re.findall(r"(?<![\w-])%s/[^\s\"'()<>,?#\\]+" % JACKETS, corpus(JACKET_LISTS)))
    rels = {p.relative_to(ROOT).as_posix(): p.stat().st_size for p in files}
    used = named & set(rels)
    if not files:
        return [], 0
    if not used:
        return [JACKETS], sum(rels.values())
    out = [r for r in rels if r not in used]
    whole = [d for d in (JACKETS + "/candidates", JACKETS + "/web") if any(r.startswith(d + "/") for r in out)
             and not any(u.startswith(d + "/") for u in used)]
    return whole + [r for r in out if not r.startswith(tuple(d + "/" for d in whole))], sum(rels[r] for r in out)


def plan():
    whole = corpus()
    text = set(re.findall(r"(?:%s)/[^\s\"'()<>,?#\\]+" % "|".join(SCOPE), whole))   # every picture path any file names
    text |= {media_site.small(x) for x in text}   # and the small copy posts.html shows for it
    upload = upload_copies()
    keep = recent_telegram()
    fresh = recent_commits()
    if fresh is None:
        return [], 0, "no full git history: nothing left out"
    used, unused = set(), {}
    named = media_site.names() if media_site.config()["on"] else set()
    gone = media_site.left_out(named)
    moved = {r for r, e in media_site.state().items() if e[2] or r in media_site.off()} if media_site.config()["on"] else set()
    for rel in moved:
        top = rel.split("/", 1)[0]
        if top in SCOPE:
            continue
        # folder by folder, so the list stays short: every other file of the folder counts as used
        for p in (ROOT / rel).parent.glob("*"):
            r = p.relative_to(ROOT).as_posix()
            if p.is_file() and r not in used and r not in unused:
                if r in gone and r not in keep and r not in fresh:
                    unused[r] = p.stat().st_size
                else:
                    used.add(r)
            elif p.is_dir():
                used.add(r + "/")
    for top in SCOPE:
        for p in (ROOT / top).rglob("*"):
            if not p.is_file():
                continue
            rel = p.relative_to(ROOT).as_posix()
            if rel in upload:
                unused[rel] = p.stat().st_size
                if rel in fresh or rel in keep:   # a new report: name the file, not its folder; the card may follow any minute
                    used.add(rel)
            elif rel in moved:
                if rel in gone and rel not in keep and rel not in fresh:
                    unused[rel] = p.stat().st_size
                else:
                    used.add(rel)
            elif p.suffix.lower() not in PICTURE or rel in text or (not strict(rel) and (rel in keep or rel in fresh)):
                used.add(rel)
            else:
                unused[rel] = p.stat().st_size
    # the two pictures of a new report that no page shows (share picture and PDF cover); one the media site has stays there
    for p in (ROOT / "editorial").glob("*/*.jpg"):
        rel = p.relative_to(ROOT).as_posix()
        if p.name in ("og.jpg", "pdf-cover.jpg") and rel not in media_site.state() and rel not in keep and rel not in fresh and rel not in whole:
            used.discard(rel)
            unused[rel] = p.stat().st_size
    # whole folders where nothing is used; otherwise single files
    entries, covered = [], set()
    dirs = sorted({str(pathlib.PurePosixPath(r).parent) for r in unused}, key=lambda d: d.count("/"))
    for d in dirs:
        if d in SCOPE or any(d.startswith(c + "/") for c in covered) or not d.startswith(OWN_FOLDER):
            continue
        if not any(u == d or u.startswith(d + "/") for u in used):
            entries.append(d)
            covered.add(d)
    for rel in sorted(unused):
        if not any(rel.startswith(c + "/") for c in covered):
            entries.append(rel)
    preview = sum(f.stat().st_size for f in (ROOT / PREVIEW).rglob("*") if f.is_file()) if (ROOT / PREVIEW).is_dir() else 0
    if preview:
        entries.append(PREVIEW)
    books, books_size = jackets()
    pdfs = pdf_media.leaving(whole)   # new PDFs that readers get from the media site (scripts/pdf_media.py)
    return sorted(entries + books + pdfs), sum(unused.values()) + preview + books_size + sum((ROOT / r).stat().st_size for r in pdfs), \
        f"{len(unused)} unused pictures, book jackets no page shows and the {PREVIEW}/ folder"


def write(entries):
    cfg = (ROOT / "_config.yml").read_text(encoding="utf-8")
    cfg = re.sub(re.escape(START) + r".*?" + re.escape(END) + r"\n?", "", cfg, flags=re.S)
    # Jekyll leaves out every path that starts with the text of an entry: without the "/" at its end, "social/x" would
    # also take social/x-2 off the site (assets/books took assets/books-template with it, 24 Dec 2026)
    entries = [e + "/" if (ROOT / e).is_dir() else e for e in entries]
    block = START + "\n" + "".join(f'  - "{e}"\n' for e in entries) + END + "\n"
    m = re.search(r"^exclude:\n", cfg, re.M)
    if not m:
        sys.exit("_config.yml has no exclude: list")
    cfg = cfg[:m.end()] + block + cfg[m.end():]
    (ROOT / "_config.yml").write_text(cfg, encoding="utf-8")


def config_lists(cfg):
    """The include: and exclude: lists of _config.yml (plain '  - "x"' items)."""
    out, key = {"include": [], "exclude": []}, None
    for line in cfg.splitlines():
        m = re.match(r"^([a-z_]+):", line)
        if m:
            key = m.group(1)
            continue
        m = re.match(r'^\s+-\s+"?([^"#]+?)"?\s*$', line)
        if m and key in out:
            out[key].append(m.group(1).rstrip("/"))
    return out["include"], out["exclude"]


def published_size():
    """Bytes and files GitHub Pages (Jekyll) will publish: no dot or underscore paths unless included, no excluded ones.
    Within about 0.5% of the real artifact (checked against GitHub's own build on 17 Dec 2026)."""
    inc, exc = config_lists((ROOT / "_config.yml").read_text(encoding="utf-8"))
    exc += ["Gemfile", "Gemfile.lock", "node_modules", "vendor/bundle", "vendor/cache", "vendor/gems", "vendor/ruby"]
    exact = set(exc)
    total = files = 0
    for dirpath, dirnames, filenames in os.walk(ROOT):
        rel_dir = pathlib.Path(dirpath).relative_to(ROOT).as_posix()
        rel_dir = "" if rel_dir == "." else rel_dir + "/"
        keep = []
        for d in dirnames:
            r = rel_dir + d
            hidden = d.startswith((".", "_")) and not any(r == i or r.startswith(i + "/") or i.startswith(r + "/") or
                                                          ("/" + i + "/") in ("/" + r + "/") for i in inc)
            if not hidden and r not in exact:
                keep.append(d)
        dirnames[:] = keep
        for f in filenames:
            r = rel_dir + f
            if any(seg.startswith((".", "_")) for seg in r.split("/")) and \
                    not any(r == i or r.startswith(i + "/") or ("/" + i + "/") in ("/" + r) for i in inc):
                continue
            if r in exact or any(r.startswith(e + "/") for e in exc):
                continue
            total += os.path.getsize(os.path.join(dirpath, f))
            files += 1
    return total, files


if __name__ == "__main__":
    entries, size, note = plan()
    if "--check" not in sys.argv:
        write(entries)
    print(f"pages trim: {note}, {size / 2**20:.0f} MB left out of the published site in {len(entries)} entries")
    if "--check" not in sys.argv:
        total, files = published_size()
        line = f"published site (estimate): {total / 1e6:.0f} MB unpacked in {files} files; warning above {WARN_MB} MB"
        print(line)
        if total > WARN_MB * 1e6:
            msg = (f"The published site is {total / 1e6:.0f} MB unpacked, over the {WARN_MB} MB guard "
                   f"(GitHub Pages limit 1 GB). Leave more files out (scripts/pages_trim.py) before it is refused.")
            print(f"::warning::{msg}")
            if os.environ.get("GITHUB_STEP_SUMMARY"):
                with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as fh:
                    fh.write(f"### Published size\n- WARNING: {msg}\n")
        elif os.environ.get("GITHUB_STEP_SUMMARY"):
            with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as fh:
                fh.write(f"### Published size\n- {line}\n")
