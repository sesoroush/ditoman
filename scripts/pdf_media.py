#!/usr/bin/env python3
"""New report PDFs are served from the media site; every PDF of before stays on ditoman.com (manager's order, 30 Dec 2026).
Full description: coordination/MEDIA_SITE.md

A PDF is still made in pdf/<slug>.pdf, listed in pdf/index.json and pushed with its report, and a Telegram post still names
https://ditoman.com/pdf/<slug>.pdf. Nobody types a media address:

  data/pdf-current.json   the PDFs that were on ditoman.com on the day this began. They never move and never leave.
  share.js                the download button asks the media site which PDFs it holds and takes its address from there
  data/pdf-sent.json      which address went to Telegram for each new PDF: "media" or "main", with the day. Written by the posting run

A new PDF is on ditoman.com as well from its first minute, so a reader never waits for the media site. That copy leaves the
published site only when all of this is true: the post went out with the media address, hold_days have passed, the PDF
opens on the media site and no page names the ditoman.com address. A PDF announced with its ditoman.com address stays for good.

  python3 scripts/pdf_media.py publish [slug ...]     after the site push: ask the media site to copy now, wait until they open
  python3 scripts/pdf_media.py links <post.md> [--sent FILE] < text > text       at sending time: the address that opens now
  python3 scripts/pdf_media.py record FILE            add the lines the posting run wrote to data/pdf-sent.json
  python3 scripts/pdf_media.py freeze                 once, on the day it begins: write data/pdf-current.json
  python3 scripts/pdf_media.py report                 how many PDFs are where
"""
import datetime
import hashlib
import json
import pathlib
import re
import subprocess
import sys
import time
import urllib.request

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import media_site  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
CURRENT, SENT = ROOT / "data" / "pdf-current.json", ROOT / "data" / "pdf-sent.json"
NAME = r"[A-Za-z0-9][\w.-]*?"
MAIN = r"https?://(?:www\.)?ditoman\.com/pdf/(?P<%s>" + NAME + r")\.pdf(?:[?#][^\s()\[\]<>\"'*«»،؛]*)?"


def sites():
    """The media sites as (number, entry), the one that takes new files first. A PDF stays on the site that got it."""
    return sorted(enumerate(media_site.config()["sites"]), key=lambda x: not x[1].get("open"))


def address(slug, i=None):
    if i is None:
        i = load(SENT).get(slug, {}).get("site", sites()[0][0])
    return f"{media_site.config()['sites'][i]['base']}pdf/{slug}.pdf"


def on():
    """"pdfs": false in data/media-site.json brings every PDF back to ditoman.com and leaves the pictures alone."""
    c = media_site.config()
    return c["on"] and c.get("pdfs", True) and current() is not None


def load(path):
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


def current():
    """The PDFs that stay on ditoman.com for good; None before the day it begins (then nothing here does anything)."""
    return set(load(CURRENT)["pdfs"]) if CURRENT.exists() else None


def is_new(slug):
    old = current()
    return old is not None and slug not in old and (ROOT / "pdf" / f"{slug}.pdf").is_file()


def find(slug, **how):
    """The number of the media site where the PDF opens now, or None."""
    return next((i for i, _ in sites() if opens(slug, i, **how)), None)


def opens(slug, i, exact=True, tries=2, timeout=12):
    """The PDF opens on media site i; exact: with the very content of the file here."""
    for n in range(tries):
        try:
            req = urllib.request.Request(address(slug, i) + f"?{int(time.time())}", headers={"User-Agent": "media-check"})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                data = r.read()
                if r.status == 200 and data[:5] == b"%PDF-" and "pdf" in r.headers.get("Content-Type", ""):
                    return not exact or hashlib.sha1(data).digest() == hashlib.sha1((ROOT / "pdf" / f"{slug}.pdf").read_bytes()).digest()
                return False
        except urllib.error.HTTPError as exc:
            if exc.code == 404:
                return False
        except Exception as exc:
            print(f"pdf {slug}: {type(exc).__name__}: {exc}", file=sys.stderr)
        if n < tries - 1:
            time.sleep(2)
    return False


def links(text, used=None):
    """The same text; behind a link to a new PDF stands the media address when the PDF opens there now, else the address
    on ditoman.com. What the reader sees never changes. used, a dict, receives {slug: "media <site>" | "main"}."""
    sent, chosen = load(SENT), {}
    base = "|".join(re.escape(b) for b in media_site.bases())

    def choose(slug):
        if slug not in chosen:
            before = sent.get(slug, {})
            # announced earlier with the media address only: the copy on ditoman.com may have left, so there is no way back
            i = None if not on() else before["site"] if "media" in before and "main" not in before else find(slug)
            chosen[slug] = "main" if i is None else f"media {i}"
        return f"https://ditoman.com/pdf/{slug}.pdf" if chosen[slug] == "main" else address(slug, int(chosen[slug][6:]))

    def one(m):
        slug = m["a"] or m["b"] or m["c"]
        if not on() and not m["b"]:
            return m[0]
        if not slug or not is_new(slug):
            return m[0]
        go = choose(slug)
        if m["md"]:
            return m[0] if go.startswith("https://ditoman.com/") and m["a"] else m["md"] + go
        if m["c"] and go.startswith("https://ditoman.com/"):
            return m[0]
        return f"[{m[0]}]({go})"   # an address typed in the text stays as typed, the right one stands behind it
    typed = MAIN % "c"
    rx = re.compile(rf"(?P<md>\[[^\]\n]+\]\()(?:{MAIN % 'a'}|(?:{base})pdf/(?P<b>{NAME})\.pdf[^\s()]*)(?=\))"
                    rf"|(?P<skip>\[[^\]\n]+\]\([^)\s]*\)|\*\*.+?\*\*)|{typed}", re.S)
    out = rx.sub(one, text)
    if used is not None and current() is not None:
        used.update(chosen)
        for m in re.finditer(MAIN % "s", re.sub(r"\[[^\]\n]+\]\(", "(", out)):   # inside bold, for example: went out as typed
            if is_new(m["s"]):
                used[m["s"]] = "main"
    return out


def record(lines):
    """lines: "slug media 0" or "slug main", one per post sent. "main" once is "main" for good."""
    sent, today = load(SENT), datetime.datetime.now(datetime.timezone.utc).date().isoformat()
    for line in lines:
        slug, where, *i = [*line.split(), "", "", ""][:3]
        if where in ("media", "main"):
            e = sent.setdefault(slug, {})
            e.setdefault(where, today)
            if where == "media":
                e.setdefault("site", int(i[0] or 0))
    if sent:
        SENT.write_text(json.dumps(dict(sorted(sent.items())), ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def feed(text):
    """The text of a post for the posts page: a PDF announced with its media address is asked for there."""
    sent = load(SENT)
    return re.sub(MAIN % "s", lambda m: address(m["s"]) if "media" in sent.get(m["s"], {}) and "main" not in sent[m["s"]] else m[0], text)


def leaving(corpus):
    """New PDFs whose copy on ditoman.com may leave the published site (pages_trim.py). corpus: the text of every published
    file. When the media site does not answer, none may: they are published here again until it does."""
    today, out = datetime.datetime.now(datetime.timezone.utc).date(), []
    ready = [s for s, e in load(SENT).items() if is_new(s) and "main" not in e and "media" in e
             and (today - datetime.date.fromisoformat(e["media"])).days >= media_site.config()["hold_days"]]
    if not ready or not on():
        return []
    there = {i: held(i) for i in {load(SENT)[s]["site"] for s in ready}}
    for slug in ready:   # listed there: the site publishes list and files together, so it opens there
        if slug in there[load(SENT)[slug]["site"]] and not re.search(rf"(?<![\w-])pdf/{re.escape(slug)}\.pdf", corpus):
            out.append(f"pdf/{slug}.pdf")
    return out


def held(i):
    try:
        return set(json.loads(media_site.get(f"{media_site.config()['sites'][i]['base']}pdf/index.json?{int(time.time())}")[2]))
    except Exception as exc:
        print(f"new PDFs: media site {i + 1} does not say which it holds ({type(exc).__name__}); its PDFs stay on ditoman.com as well")
        return set()


def publish(slugs, wait=360):
    """Never stops a publication: without an answer the Telegram post uses the ditoman.com address by itself."""
    if not on():
        return print("new PDFs: not begun, or switched off; they are on ditoman.com")
    slugs = [s for s in slugs if is_new(s)] or ([] if slugs else [s for s in sorted(p.stem for p in (ROOT / "pdf").glob("*.pdf")) if is_new(s) and s not in load(SENT)])
    todo = [s for s in slugs if find(s) is None]
    if not todo:
        return print("new PDFs: nothing to wait for; " + (", ".join(address(s) for s in slugs) or "no new PDF"))
    r = subprocess.run(["gh", "api", "-X", "POST", f"repos/{sites()[0][1]['repo']}/actions/workflows/publish.yml/dispatches", "-f", "ref=main"], capture_output=True, text=True)
    if r.returncode:
        return print(f"new PDFs: the media site could not be asked; attach {sites()[0][1]['repo']} with add_repo (access push) and run this again ({(r.stderr or r.stdout).strip()[:200]}). Or go on: the Telegram post will use the ditoman.com address.")
    end = time.time() + wait
    while todo and time.time() < end:
        time.sleep(15)
        todo = [s for s in todo if find(s, tries=1) is None]
    print("new PDFs: " + ("open on the media site: " + ", ".join(address(s) for s in slugs) if not todo else
                          f"not there after {wait} s: {', '.join(todo)}. Go on: the Telegram post will use the ditoman.com address."))


def report():
    old, sent = current(), load(SENT)
    if old is None:
        return ["- New PDFs on the media site: not begun."]
    new = [p.stem for p in (ROOT / "pdf").glob("*.pdf") if p.stem not in old]
    main = [s for s in new if "main" in sent.get(s, {})]
    mb = sum((ROOT / "pdf" / f"{s}.pdf").stat().st_size for s in new) / 1e6
    return [f"- PDFs: {len(old)} stay on ditoman.com; {len(new)} new ({mb:.0f} MB), {sum('media' in sent.get(s, {}) and s not in main for s in new)} announced with the media address, "
            f"{len(main)} with the ditoman.com address (they stay there), {sum(s not in sent for s in new)} not announced yet."]


def main(a):
    if a[:1] == ["links"]:
        text = sys.stdin.read()
        used = {}
        sys.stdout.write(links(text, used))
        if "--sent" in a:
            with open(a[a.index("--sent") + 1], "a", encoding="utf-8") as f:
                f.writelines(f"{s} {w}\n" for s, w in used.items())
        for s, w in used.items():
            print(f"PDF {s}: " + (address(s, int(w[6:])) if w != "main" else "not open on the media site, the ditoman.com address is used"), file=sys.stderr)
    elif a[:1] == ["record"]:
        p = pathlib.Path(a[1])
        record(p.read_text(encoding="utf-8").splitlines() if p.exists() else [])
    elif a[:1] == ["publish"]:
        publish(a[1:])
    elif a[:1] == ["freeze"]:
        if CURRENT.exists():
            sys.exit("data/pdf-current.json exists already: the PDFs of before are fixed")
        names = sorted(p.stem for p in (ROOT / "pdf").glob("*.pdf"))
        CURRENT.write_text(json.dumps({"about": "PDFs that were on ditoman.com before new ones went to the media site. They stay there for good; never shorten this list (scripts/pdf_media.py)",
                                       "pdfs": names}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(f"{len(names)} PDFs stay on ditoman.com")
    elif a[:1] == ["report"]:
        print("\n".join(report()))
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
