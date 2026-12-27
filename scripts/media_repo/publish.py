#!/usr/bin/env python3
"""Copy the pictures of ditoman.com that belong to this site into out/, ready for GitHub Pages.

Reads the public repository sesoroush/ditoman; no token, no secret. scripts/media-state.json there says which pictures
belong to this site (its number is SITE in site.json here). A picture once published here is never dropped: if the
new set misses one that is live, the run stops and the site stays as it is.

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


def main(src, out):
    git = lambda *a, **k: subprocess.run(["git", "-C", src, "-c", "core.quotepath=off", *a], check=True, text=True, stdout=subprocess.PIPE, **k).stdout
    try:
        state = json.loads(git("show", "HEAD:scripts/media-state.json"))
    except subprocess.CalledProcessError:
        state = {}
    mine = {rel for rel, e in state.items() if e[0] == CONF["site"]}
    blobs, ids = {}, set()
    for row in git("ls-tree", "-r", "-z", "HEAD").split("\0"):
        if row:
            meta, rel = row.split("\t", 1)
            if rel in mine:
                blobs[rel] = meta.split()[2][:16]
                ids.add(meta.split()[2])
    old = live()
    lost = sorted(set(old.get("files", {})) - set(blobs))
    if lost:
        sys.exit(f"::error::{len(lost)} pictures that are live here are missing from the new set, first {lost[:5]}. Nothing was published.")
    if not blobs and old:   # the very first run publishes the empty site, which proves that Pages works
        say("No pictures have been given to this site yet: nothing to publish.")
        return output("publish", "no")
    today = datetime.datetime.now(datetime.timezone.utc).date().isoformat()
    history = old.get("history", {})
    if blobs == old.get("files") and today in history:
        say(f"Nothing new: {len(blobs)} pictures, {old['bytes'] / 1e6:.0f} MB.")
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
    history = dict(sorted({**history, today: total}.items())[-60:])
    (out / "manifest.json").write_text(json.dumps({"source": git("rev-parse", "HEAD").strip(), "bytes": total, "history": history, "files": dict(sorted(blobs.items()))},
                                                  separators=(",", ":")), encoding="utf-8")
    (out / ".nojekyll").write_text("")
    shutil.copyfile(HERE / "index.html", out / "index.html")
    before = [b for d, b in history.items() if d < today]
    say(f"Media site {CONF['site'] + 1}: {total / 1e6:.0f} MB in {len(blobs)} pictures" + (f", {(total - before[-1]) / 1e6:+.1f} MB since the last day" if before else "") + ".")
    if total > CONF["stop_mb"] * 1e6:
        sys.exit(f"::error::{total / 1e6:.0f} MB is over {CONF['stop_mb']} MB (GitHub Pages limit 1 GB). Nothing was published; open the next media site (coordination/MEDIA_SITE.md in sesoroush/ditoman).")
    if total > CONF["warn_mb"] * 1e6:
        print(f"::warning::This media site is {total / 1e6:.0f} MB, over {CONF['warn_mb']} MB: open the next one (coordination/MEDIA_SITE.md in sesoroush/ditoman).")
    output("publish", "yes")


if __name__ == "__main__":
    main(*sys.argv[1:3])
