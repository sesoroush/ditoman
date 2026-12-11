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

Run after every page builder (Search upkeep, after build_links.py). --check prints the effect and changes nothing.
"""
import pathlib
import re
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCOPE = ("social", "press", "world")
PICTURE = {".png", ".jpg", ".jpeg", ".webp", ".gif", ".avif", ".mp4", ".webm"}
TEXT = {".html", ".js", ".css", ".json", ".xml", ".txt", ".webmanifest", ".svg"}
DAYS = 2
START, END = "  # pages-trim:start (written by scripts/pages_trim.py, do not edit by hand)", "  # pages-trim:end"


def corpus():
    """Every text file GitHub Pages publishes, except Telegram post sources (handled by date below)."""
    parts = []
    for p in ROOT.rglob("*"):
        if not p.is_file() or p.suffix.lower() not in TEXT:
            continue
        rel = p.relative_to(ROOT).as_posix()
        if rel.startswith((".git/", "scripts/", ".github/", "coordination/", "telegram/admin/")) or "/node_modules/" in rel:
            continue
        parts.append(p.read_text(encoding="utf-8", errors="ignore"))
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
        out = subprocess.run(["git", "log", f"--since={DAYS}.days", "--name-only", "--pretty=format:", "--", *SCOPE],
                             cwd=ROOT, capture_output=True, text=True, check=True).stdout
        return {line.strip() for line in out.splitlines() if line.strip()}
    except Exception:
        return None


def plan():
    text = set(re.findall(r"(?:%s)/[^\s\"'()<>,?#\\]+" % "|".join(SCOPE), corpus()))   # every picture path any file names
    keep = recent_telegram()
    fresh = recent_commits()
    if fresh is None:
        return [], 0, "no full git history: nothing left out"
    used, unused = set(), {}
    for top in SCOPE:
        for p in (ROOT / top).rglob("*"):
            if not p.is_file():
                continue
            rel = p.relative_to(ROOT).as_posix()
            if p.suffix.lower() not in PICTURE or rel in keep or rel in fresh or rel in text:
                used.add(rel)
            else:
                unused[rel] = p.stat().st_size
    # whole folders where nothing is used; otherwise single files
    entries, covered = [], set()
    dirs = sorted({str(pathlib.PurePosixPath(r).parent) for r in unused}, key=lambda d: d.count("/"))
    for d in dirs:
        if d in SCOPE or any(d.startswith(c + "/") for c in covered):
            continue
        if not any(u == d or u.startswith(d + "/") for u in used):
            entries.append(d)
            covered.add(d)
    for rel in sorted(unused):
        if not any(rel.startswith(c + "/") for c in covered):
            entries.append(rel)
    return sorted(entries), sum(unused.values()), f"{len(unused)} unused pictures"


def write(entries):
    cfg = (ROOT / "_config.yml").read_text(encoding="utf-8")
    cfg = re.sub(re.escape(START) + r".*?" + re.escape(END) + r"\n?", "", cfg, flags=re.S)
    block = START + "\n" + "".join(f'  - "{e}"\n' for e in entries) + END + "\n"
    m = re.search(r"^exclude:\n", cfg, re.M)
    if not m:
        sys.exit("_config.yml has no exclude: list")
    cfg = cfg[:m.end()] + block + cfg[m.end():]
    (ROOT / "_config.yml").write_text(cfg, encoding="utf-8")


if __name__ == "__main__":
    entries, size, note = plan()
    if "--check" not in sys.argv:
        write(entries)
    print(f"pages trim: {note}, {size / 2**20:.0f} MB left out of the published site in {len(entries)} entries")
