#!/usr/bin/env python3
"""Work next to other sessions that push to the same repo, without conflicts and without two runs writing the same book.

  python3 scripts/books/sync.py claim [N]         take N books to prepare (priority list first, then random), record the
                                                  claim on main, print the slugs. Run it BEFORE starting any work: it makes
                                                  the tracked files equal to origin/main.
  python3 scripts/books/sync.py push <slug>...    publish built summaries: bring main in, register the books again on top of
                                                  it, commit and push; repeats until the push lands.
  python3 scripts/books/sync.py release <slug>... give up a claim (a book that could not be finished in this run).

Why not a plain rebase: books.html, data/books/state.json, data/links.json and scripts/build_seo.py are changed by every
book, so two runs always collide there. `push` never merges those files; it takes main's copy and writes this book's
entries into it again (common.register), which is always correct.
"""
import datetime, os, random, shutil, subprocess, sys, tempfile, time, pathlib

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from common import CATALOG, CLAIMS, DATA, ROOT, STATE, catalog, fresh_claims, jacket_ok, load, register, save  # noqa: E402

WHO = ["-c", "user.name=Claude", "-c", "user.email=noreply@anthropic.com"]
# the Co-Authored-By / Claude-Session lines the session asks for: export BOOKS_COMMIT_TRAILER="..." once, or pass --trailer to push
TRAILER = os.environ.get("BOOKS_COMMIT_TRAILER", "").strip()
SHARED = ["books.html", "data/books/state.json", "data/links.json", "scripts/build_seo.py", "data/books/claims.json"]


def git(*args, check=True):
    r = subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, text=True)
    if check and r.returncode:
        raise SystemExit(f"git {' '.join(args)} failed:\n{r.stdout}{r.stderr}")
    return r


def to_main():
    """Tracked files become exactly origin/main; untracked files (new book pages, data, banners) stay where they are."""
    for i in range(6):
        if git("fetch", "-q", "origin", "main", check=False).returncode == 0:
            break
        time.sleep(20)
    else:
        raise SystemExit("git fetch keeps failing")
    git("reset", "-q", "--mixed", "origin/main")
    git("checkout", "-q", "--", ".")


def push_head(what):
    """Push HEAD to main. True if it landed. False if main moved (do the round again)."""
    for i in range(8):
        r = git("-c", "push.negotiate=true", "push", "-q", "origin", "HEAD:main", check=False)
        if r.returncode == 0:
            return True
        err = r.stdout + r.stderr
        git("fetch", "-q", "origin", "main", check=False)
        if git("merge-base", "--is-ancestor", "HEAD", "origin/main", check=False).returncode == 0:
            return True                      # the push printed an error but landed
        if "503" in err or "temporarily unavailable" in err or "Could not resolve" in err or "timed out" in err:
            print(f"{what}: push attempt {i + 1} got a temporary error, waiting 45 s", file=sys.stderr)
            time.sleep(45)
            continue
        return False                         # rejected: main has new commits
    raise SystemExit(f"{what}: push failed 8 times:\n{err}")


def prepared(slug, state):
    return bool(state.get(slug, {}).get("prepared")) and (ROOT / f"{slug}.html").exists()


def write_claims(change):
    state = load(STATE, {})
    claims = {s: t for s, t in fresh_claims().items() if not prepared(s, state)}
    change(claims)
    save(CLAIMS, dict(sorted(claims.items())))


def claim(n):
    for attempt in range(8):
        to_main()
        state = load(STATE, {})
        busy = fresh_claims()
        pool = [b["slug"] for b in catalog()["books"]
                if not prepared(b["slug"], state) and b["slug"] not in busy and jacket_ok(b["slug"])]
        first = [s for s in load(ROOT / "data" / "books" / "priority.json", {}).get("first", []) if s in pool][:n]
        rest = [s for s in pool if s not in first]
        mine = first + random.sample(rest, min(n - len(first), len(rest)))
        if not mine:
            return
        now = datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0).isoformat()
        write_claims(lambda c: c.update({s: now for s in mine}))
        git("add", "--", "data/books/claims.json")
        git(*WHO, "commit", "-q", "-m", f"Books: {len(mine)} summaries being written [skip ci]" + ("\n\n" + TRAILER if TRAILER else ""))
        if push_head("claim"):
            print("\n".join(mine))
            return
        time.sleep(random.uniform(2, 9))
    raise SystemExit("could not record the claim on main")


def release(slugs):
    for attempt in range(8):
        to_main()
        write_claims(lambda c: [c.pop(s, None) for s in slugs])
        git("add", "--", "data/books/claims.json")
        if git("diff", "--cached", "--quiet", check=False).returncode == 0:
            return
        git(*WHO, "commit", "-q", "-m", "Books: claim released [skip ci]" + ("\n\n" + TRAILER if TRAILER else ""))
        if push_head("release"):
            return
    raise SystemExit("could not release the claim")


def own(slug):
    return [f"{slug}.html", f"scripts/books/data/{slug}", f"social/{slug}"]


def push(slugs, trailer=""):
    trailer = trailer or TRAILER
    books = {b["slug"]: b for b in catalog()["books"]}
    for s in slugs:
        assert s in books, f"{s} is not in the catalog"
        for p in own(s):
            assert (ROOT / p).exists(), f"{p} is missing: run build.py {s} first"
    # keep this run's work safe while the tracked tree is replaced by main's
    keep = pathlib.Path(tempfile.mkdtemp(prefix="books-push-"))
    for s in slugs:
        for p in own(s):
            src, dst = ROOT / p, keep / p
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copytree(src, dst) if src.is_dir() else shutil.copy2(src, dst)
    cat_patch = git("diff", "HEAD", "--", "data/books/catalog.json").stdout     # a corrected author or year
    title = ", ".join(books[s]["en"] for s in slugs)
    message = ("Book summary: " if len(slugs) == 1 else "Book summaries: ") + title + ("\n\n" + trailer if trailer else "")
    for attempt in range(10):
        to_main()
        for s in slugs:
            for p in own(s):
                src, dst = keep / p, ROOT / p
                if src.is_dir():
                    shutil.copytree(src, dst, dirs_exist_ok=True)
                else:
                    shutil.copy2(src, dst)
        paths = [p for s in slugs for p in own(s)]
        if cat_patch.strip():
            r = subprocess.run(["git", "-C", str(ROOT), "apply", "--3way", "-"], input=cat_patch, text=True, capture_output=True)
            if r.returncode:
                print("catalog.json correction could not be re-applied on top of main; redo it by hand:\n" + r.stderr, file=sys.stderr)
                git("checkout", "-q", "origin/main", "--", "data/books/catalog.json")
            else:
                paths.append("data/books/catalog.json")
        for s in slugs:
            register(s, refresh=False)
        import library
        library.refresh()
        write_claims(lambda c: [c.pop(s, None) for s in slugs])
        git("add", "-A", "--", *paths, *[p for p in SHARED if (ROOT / p).exists()])
        # pages that library.refresh() relinked to the new summaries
        for line in git("status", "--porcelain", "--", "*.html").stdout.splitlines():
            if line[:2].strip() == "M":
                git("add", "--", line[3:])
        if git("diff", "--cached", "--quiet", check=False).returncode == 0:
            print("nothing new to publish: main already has " + title)
            return
        git(*WHO, "commit", "-q", "-m", message)
        if push_head("push"):
            print("published: " + title + "  (" + git("rev-parse", "--short", "HEAD").stdout.strip() + ")")
            return
        time.sleep(random.uniform(2, 9))
    raise SystemExit("main kept moving; the summaries are built locally but not pushed")


if __name__ == "__main__":
    cmd, args = (sys.argv[1] if len(sys.argv) > 1 else ""), sys.argv[2:]
    if cmd == "claim":
        claim(int(args[0]) if args else 3)
    elif cmd == "release" and args:
        release(args)
    elif cmd == "push" and args:
        trailer = ""
        if "--trailer" in args:
            i = args.index("--trailer")
            trailer, args = args[i + 1], args[:i] + args[i + 2:]
        push(args, trailer)
    else:
        sys.exit(__doc__)
