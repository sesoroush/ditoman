#!/usr/bin/env python3
"""Copy the pictures of ditoman.com that belong to this site into out/, ready for GitHub Pages.

Reads the public repository sesoroush/ditoman; no token, no secret. scripts/media-state.json there says which pictures
belong to this site (its number is SITE in site.json here). Every report PDF that is not in data/pdf-current.json there is
published too, while this site is the open one (scripts/pdf_media.py there); pdf/index.json lists them. A picture once published here is never dropped: if the
new set misses one that is live, the run stops and the site stays as it is. A PDF that is gone from the main repository
(renamed, for example) is carried over from the live site: its address may stand in a Telegram post.

  python3 publish.py <checkout of sesoroush/ditoman, git history of one commit, blobs on demand> out
"""
import datetime
import json
import os
import pathlib
import shutil
import subprocess
import sys
import urllib.error
import urllib.request

HERE = pathlib.Path(__file__).resolve().parent
CONF = json.loads((HERE / "site.json").read_text(encoding="utf-8"))


def say(line):
    print(line)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as f:
            f.write(f"- {line}\n")


def output(key, value):
    if os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as f:
            f.write(f"{key}={value}\n")


def live():
    """The manifest of the site as it is now; {} only when the site has never been published (404)."""
    try:
        with urllib.request.urlopen(CONF["base"] + "manifest.json?" + str(int(datetime.datetime.now().timestamp())), timeout=60) as r:
            return json.load(r)
    except urllib.error.HTTPError as exc:
        if exc.code == 404:
            return {}
        raise


def other_pdfs(conf):
    """PDFs that a media site before this one got: they stay there."""
    out = set()
    for i, s in enumerate(conf["sites"]):
        if i != CONF["site"]:
            try:
                with urllib.request.urlopen(s["base"] + "pdf/index.json?" + str(int(datetime.datetime.now().timestamp())), timeout=60) as r:
                    out |= set(json.load(r))
            except urllib.error.HTTPError as exc:
                if exc.code != 404:
                    raise
    return out


def new_pdfs(git, tree, live_files):
    """{pdf/<slug>.pdf: blob} of the PDFs this site publishes. None before the day it begins."""
    try:
        old = set(json.loads(git("show", "HEAD:data/pdf-current.json"))["pdfs"])
        conf = json.loads(git("show", "HEAD:data/media-site.json"))
    except subprocess.CalledProcessError:
        return {}
    files = {rel: b for rel, b in tree.items() if rel.startswith("pdf/") and rel.count("/") == 1 and rel.endswith(".pdf") and rel[4:-4] not in old}
    fresh = [r for r in files if r not in live_files]
    if fresh:
        here = CONF["site"] < len(conf["sites"]) and conf["sites"][CONF["site"]].get("open")
        elsewhere = other_pdfs(conf) if here else set()
        for r in fresh:
            if not here or r[4:-4] in elsewhere:
                del files[r]
    return files


def main(src, out):
    git = lambda *a, **k: subprocess.run(["git", "-C", src, "-c", "core.quotepath=off", *a], check=True, text=True, stdout=subprocess.PIPE, **k).stdout
    try:
        state = json.loads(git("show", "HEAD:scripts/media-state.json"))
    except subprocess.CalledProcessError:
        state = {}
    try:   # pictures nothing shows (scripts/media_site.py unused); the files stay in the main repository
        off = set(json.loads(git("show", "HEAD:scripts/media-off.json", stderr=subprocess.DEVNULL))["files"])
    except subprocess.CalledProcessError:
        off = set()
    mine = {rel for rel, e in state.items() if e[0] == CONF["site"] and rel not in off}
    blobs, ids, tree = {}, set(), {}
    for row in git("ls-tree", "-r", "-z", "HEAD").split("\0"):
        if row:
            meta, rel = row.split("\t", 1)
            tree[rel] = meta.split()[2]
            if rel in mine:
                blobs[rel] = meta.split()[2][:16]
                ids.add(meta.split()[2])
    old, gone = live(), set(CONF.get("withdrawn", [])) | off   # "pdf/<slug>.pdf" taken offline on purpose (the manager's decision only)
    for rel, b in new_pdfs(git, tree, old.get("files", {})).items():
        blobs[rel] = b[:16]
        ids.add(b)
    carried = {r: b for r, b in old.get("files", {}).items() if r.startswith("pdf/") and r not in blobs and r not in gone}
    # Never over the limit and never stopped by it: what is live stays and is renewed, new files wait. They are on
    # ditoman.com meanwhile, and scripts/media_site.py there opens the next site long before this happens.
    known = old.get("files", {})
    waiting = sorted(r for r in blobs if r not in known)
    if waiting and old.get("bytes", 0) > (CONF["stop_mb"] - 150) * 1e6:   # only near the limit: asking for sizes is slow
        full = {row.split("\t", 1)[1]: int(row.split()[3]) for row in git("ls-tree", "-r", "-l", "-z", "HEAD", "--", *waiting).split("\0") if row}
        room = CONF["stop_mb"] * 1e6 - old["bytes"] - 5e6   # 5 MB for files that grew
        for r in waiting:
            room -= full[r]
            if room < 0:
                del blobs[r]
        if room < 0:
            print(f"::warning::This media site is full ({old['bytes'] / 1e6:.0f} MB): {sum(r not in blobs for r in waiting)} new files wait on ditoman.com. Open the next media site (coordination/MEDIA_SITE.md in sesoroush/ditoman).")
    lost = sorted(set(old.get("files", {})) - set(blobs) - set(carried) - gone)
    if lost:
        sys.exit(f"::error::{len(lost)} pictures that are live here are missing from the new set, first {lost[:5]}. Nothing was published.")
    if not blobs and old:   # the very first run publishes the empty site, which proves that Pages works
        say("No pictures have been given to this site yet: nothing to publish.")
        return output("publish", "no")
    today = datetime.datetime.now(datetime.timezone.utc).date().isoformat()
    history = old.get("history", {})
    if {**blobs, **carried} == old.get("files") and today in history:
        say(f"Nothing new: {len(blobs)} files, {old['bytes'] / 1e6:.0f} MB.")
        return output("publish", "no")
    if blobs:
        # all pictures in one request; the checkout below would ask for them one by one (about 5 a second), and still does if this fails
        subprocess.run(["git", "-C", src, "-c", "fetch.negotiationAlgorithm=noop", "fetch", "-q", "origin", "--no-tags", "--no-write-fetch-head",
                        "--recurse-submodules=no", "--filter=blob:none", "--stdin"], text=True, input="\n".join(sorted(ids)) + "\n")
        subprocess.run(["git", "-C", src, "checkout", "-q", "HEAD", "--pathspec-from-file=-", "--pathspec-file-nul"], check=True,
                       text=True, input="\0".join(f":(literal){r}" for r in sorted(blobs)))
    out = pathlib.Path(out)
    out.mkdir(parents=True, exist_ok=True)
    total = 0
    for rel in blobs:
        dest = out / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(pathlib.Path(src) / rel, dest)
        total += dest.stat().st_size
    for rel in carried:
        with urllib.request.urlopen(CONF["base"] + rel, timeout=120) as r:
            data = r.read()
        if data[:5] != b"%PDF-":
            sys.exit(f"::error::{rel} is live here but could not be carried over. Nothing was published.")
        (out / "pdf").mkdir(exist_ok=True)
        (out / rel).write_bytes(data)
        total += len(data)
    blobs.update(carried)
    pdfs = sorted(r[4:-4] for r in blobs if r.startswith("pdf/"))
    (out / "pdf").mkdir(exist_ok=True)
    (out / "pdf" / "index.json").write_text(json.dumps(pdfs, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    history = dict(sorted({**history, today: total}.items())[-60:])
    (out / "manifest.json").write_text(json.dumps({"source": git("rev-parse", "HEAD").strip(), "bytes": total, "history": history, "files": dict(sorted(blobs.items()))},
                                                  separators=(",", ":")), encoding="utf-8")
    (out / ".nojekyll").write_text("")
    shutil.copyfile(HERE / "index.html", out / "index.html")
    if (HERE / "check").is_dir():   # small files of this repository itself, to try the address of a new site
        shutil.copytree(HERE / "check", out / "check", dirs_exist_ok=True)
    before = [b for d, b in history.items() if d < today]
    say(f"Media site {CONF['site'] + 1}: {total / 1e6:.0f} MB in {len(blobs) - len(pdfs)} pictures and {len(pdfs)} PDFs" + (f", {(total - before[-1]) / 1e6:+.1f} MB since the last day" if before else "") + ".")
    if total > CONF["stop_mb"] * 1e6:
        sys.exit(f"::error::{total / 1e6:.0f} MB is over {CONF['stop_mb']} MB (GitHub Pages limit 1 GB). Nothing was published; open the next media site (coordination/MEDIA_SITE.md in sesoroush/ditoman).")
    if total > CONF["warn_mb"] * 1e6:
        print(f"::warning::This media site is {total / 1e6:.0f} MB, over {CONF['warn_mb']} MB: open the next one (coordination/MEDIA_SITE.md in sesoroush/ditoman).")
    output("publish", "yes")


if __name__ == "__main__":
    main(*sys.argv[1:3])
