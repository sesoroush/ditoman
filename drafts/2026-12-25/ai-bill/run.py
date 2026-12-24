#!/usr/bin/env python3
"""Publish ai-bill-january-2027 on ditoman.com and then on Telegram, on Friday 25 December 2026 (approved by SMA).

    python3 run.py <repo> prepare         newest main + the article, committed locally; nothing is pushed
    python3 run.py <repo> wait 08:00      sleep until that time (UTC = Lisbon), at most 9 minutes a call; run again until it says GO
    python3 run.py <repo> push-site       newest main + the article, one push to main
    python3 run.py <repo> live            wait until GitHub Pages has published it (at most 9 minutes a call)
    python3 run.py <repo> push-telegram   only after "live": the post, one push; then reads the sending log
    python3 run.py <repo> status          where things stand (changes nothing)

Safe to repeat: a step that is already done says so and does nothing. Nothing is pushed before 07:55 UTC on the day.
"""
import datetime
import json
import pathlib
import re
import subprocess
import sys
import time

S = "ai-bill-january-2027"
REPO = "sesoroush/ditoman"
HERE = pathlib.Path(__file__).resolve().parent
OPEN = datetime.datetime(2026, 12, 25, 7, 55, tzinfo=datetime.timezone.utc)
SITE_MSG = ("Economy & markets | Christmas was calm. The AI bill arrives in January (FA/EN, chart, licensed photo, PDF; requested by SMA)\n\n"
            "Approved by the manager on 24 Dec 2026 for publication between 08:00 and 09:00 Lisbon on 25 Dec.")
TG_MSG = "Telegram: the January AI bill (page is live; requested by SMA)"


def now():
    return datetime.datetime.now(datetime.timezone.utc)


def sh(*a, check=True, cwd=None):
    r = subprocess.run(a, cwd=cwd or ROOT, capture_output=True, text=True)
    if check and r.returncode:
        raise SystemExit(f"STOP: {' '.join(a[:4])} failed\n{(r.stdout + r.stderr)[-1500:]}")
    return r


def gh(path, jq):
    r = sh("gh", "api", path, "--jq", jq, check=False)
    return r.stdout.strip() if r.returncode == 0 else ""


def fetch():
    for i in range(8):
        r = sh("git", "fetch", "origin", "main", check=False)
        if r.returncode == 0:
            return
        print("fetch failed, trying again:", r.stderr.strip()[-160:]); time.sleep(20)
    raise SystemExit("STOP: git fetch keeps failing")


def on_main(path):
    return sh("git", "cat-file", "-e", f"origin/main:{path}", check=False).returncode == 0


def commit_of(path):
    """the commit that added this file on main ('' when it is not there or the clone does not reach it)"""
    return sh("git", "log", "--diff-filter=A", "--format=%H", "-1", "origin/main", "--", path, check=False).stdout.strip()


def build(what, msg):
    """newest main plus our files, as one local commit"""
    sh("git", "checkout", "-q", "-B", f"publish-{S}", "origin/main"); sh("git", "reset", "-q", "--hard", "origin/main")
    r = sh(sys.executable, str(HERE / "apply.py"), str(ROOT), what); print(r.stdout.strip().splitlines()[-1])
    sh("git", "add", "-A")
    sh("git", "-c", "user.name=Claude", "-c", "user.email=noreply@anthropic.com", "commit", "-q", "-m", msg)
    return sh("git", "rev-parse", "HEAD").stdout.strip()


def push(what, msg, done):
    if now() < OPEN:
        raise SystemExit(f"STOP: too early ({now():%H:%M} UTC); nothing is pushed before {OPEN:%d %b %H:%M} UTC")
    for i in range(8):
        fetch()
        if on_main(done):
            print("already on main:", done, commit_of(done)[:8]); return
        c = build(what, msg)
        r = sh("git", "-c", "push.negotiate=true", "push", "origin", "HEAD:main", check=False)
        fetch()
        if on_main(done):   # also after an error: a push that printed one may still have landed
            print("pushed:", c[:8], f"at {now():%H:%M:%S} UTC"); return
        print("push did not land, trying again:", (r.stdout + r.stderr).strip()[-300:]); time.sleep(30)
    raise SystemExit("STOP: eight pushes did not land")


def pages_ok():
    """True when a finished Pages publish contains our page"""
    fetch(); c = commit_of(f"{S}.html")
    if not c:
        return False
    rows = gh(f"repos/{REPO}/actions/runs?event=dynamic&per_page=15", '.workflow_runs[] | select(.name=="pages build and deployment" and .conclusion=="success") | .head_sha')
    for sha in rows.split():
        if sh("git", "merge-base", "--is-ancestor", c, sha, check=False).returncode == 0:
            print("published by Pages at commit", sha[:8]); return True
    return False


def telegram_log():
    c = commit_of(f"telegram/{S}.md")
    if not c:
        print("Telegram: the post is not on main"); return False
    end = time.time() + 480
    while time.time() < end:
        row = gh(f"repos/{REPO}/actions/workflows/telegram.yml/runs?per_page=20", f'.workflow_runs[] | select(.head_sha=="{c}") | [.id, .status, (.conclusion // "-")] | @tsv')
        if row and row.split("\t")[1] == "completed":
            rid, _, concl = row.splitlines()[0].split("\t")
            job = gh(f"repos/{REPO}/actions/runs/{rid}/jobs", ".jobs[0].id")
            log = sh("gh", "api", f"repos/{REPO}/actions/jobs/{job}/logs", check=False).stdout
            for line in log.splitlines():
                if re.search(r'"ok"|message_id|error|STOP|Posts to send', line):
                    print("  ", line[29:300])
            print(f"Telegram run {rid}: {concl}"); return concl == "success"
        time.sleep(15)
    print("Telegram run is still going; run status again"); return False


if __name__ == "__main__":
    ROOT = pathlib.Path(sys.argv[1]).resolve(); step = sys.argv[2]
    if step == "prepare":
        fetch(); print("already published" if on_main(f"{S}.html") else "ready, not pushed: " + build("site", SITE_MSG)[:8])
    elif step == "wait":
        h, m = map(int, sys.argv[3].split(":")); goal = now().replace(hour=h, minute=m, second=0, microsecond=0)
        left = (goal - now()).total_seconds()
        if left > 0:
            time.sleep(min(left, 540)); left = (goal - now()).total_seconds()
        print("GO" if left <= 0 else f"not yet, {int(left)} seconds left: run this again", f"({now():%H:%M:%S} UTC)")
    elif step == "push-site":
        push("site", SITE_MSG, f"{S}.html")
    elif step == "live":
        end = time.time() + 540
        while time.time() < end:
            if pages_ok():
                print("LIVE", f"{now():%H:%M:%S} UTC", f"https://ditoman.com/{S}.html"); break
            time.sleep(20)
        else:
            print("not live yet: run this again")
    elif step == "push-telegram":
        if not pages_ok():
            raise SystemExit("STOP: the page is not live yet; Telegram goes only after the site")
        fetch()
        if not on_main(f"telegram/{S}.md"):
            build("telegram", TG_MSG)
            g = sh(sys.executable, "scripts/publish_check.py", "--gate", f"telegram/{S}.md", check=False)
            print(g.stdout.strip()[-400:])
            if g.returncode:
                raise SystemExit("STOP: the check before sending found a problem; nothing was sent")
        push("telegram", TG_MSG, f"telegram/{S}.md"); telegram_log()
    elif step == "status":
        fetch(); print("main:", sh("git", "log", "-1", "--format=%h %cI %s", "origin/main").stdout.strip())
        print("page on main:", on_main(f"{S}.html"), "| live:", pages_ok() if on_main(f"{S}.html") else False)
        if on_main(f"telegram/{S}.md"):
            telegram_log()
        else:
            print("Telegram: not sent")
    else:
        raise SystemExit(__doc__)
