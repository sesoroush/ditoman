#!/usr/bin/env python3
"""A post goes to the channel only when its pages open on ditoman.com (management's order, 31 Dec 2026).

On 31 Dec a post went out at 09:33 and its report opened at 09:58: the page was on main, but GitHub was still building the
site. telegram.yml now asks here first.

  python3 scripts/post_ready.py [--minutes 120] telegram/<file>.md ...

Every ditoman.com page (.html) the posts link is asked for until it answers 200. Pages that already open cost a second
and hold nothing back, so price, press and breaking posts go out as before. exit 0 = every page opens; exit 1 = after the
given minutes a page still does not open, and nothing must be sent. When the site itself cannot be asked (no answer at
all, not a 404) for ten minutes, that is not taken as "the page is missing": exit 0 with a warning.
"""
import pathlib
import sys
import time
import urllib.error
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://ditoman.com/"
STEP = 20


def pages(files):
    sys.path.insert(0, str(ROOT / "scripts"))
    from publish_check import post_parts
    out = []
    for f in files:
        for u in post_parts(ROOT / f)[1]:
            if u.endswith(".html") and u not in out:
                out.append(u)
    return out


def status(page):
    """HTTP status of the live page, 0 = no answer. A changing query keeps an old 404 out of the cache."""
    path = "" if page == "index.html" else page
    req = urllib.request.Request(f"{SITE}{path}?ready={int(time.time())}", headers={"User-Agent": "ditoman-post-check"})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.status
    except urllib.error.HTTPError as e:
        return e.code
    except Exception:
        return 0


def wait(todo, minutes, ask=status, sleep=time.sleep, now=time.time):
    start = now()
    silent = None
    left = list(todo)
    while True:
        got = {u: ask(u) for u in left}
        left = [u for u in left if got[u] != 200]
        if not left:
            print(f"Every page opens on the site ({len(todo)} asked, {int((now() - start) / 60)} min waited).")
            return 0
        if all(got[u] == 0 or got[u] >= 500 for u in left):
            silent = silent if silent is not None else now()
            if now() - silent >= 600:
                print("::warning::ditoman.com did not answer for ten minutes; posting without this check.")
                return 0
        else:
            silent = None
        if now() - start >= minutes * 60:
            for u in left:
                print(f"STOP: {SITE}{u} still does not open after {minutes} minutes (last answer {got[u]}).")
            print("Nothing was sent. When the page opens, run \"Post to Telegram\" by hand with this file.")
            return 1
        print(f"{time.strftime('%H:%M:%S', time.gmtime())} waiting for the site: {', '.join(f'{u} ({got[u]})' for u in left)}", flush=True)
        sleep(STEP)


if __name__ == "__main__":
    args = sys.argv[1:]
    minutes = 120
    if "--minutes" in args:
        i = args.index("--minutes")
        minutes = float(args[i + 1])
        del args[i:i + 2]
    sys.exit(wait(pages(args), minutes))
