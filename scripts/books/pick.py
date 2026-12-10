#!/usr/bin/env python3
"""Pick books at random.

  python3 scripts/books/pick.py post [am|pm]  one prepared book that has not gone to Telegram yet, from a different field
                                              than the last post: the field that has waited longest goes next
  python3 scripts/books/pick.py slot          "am" (08:00 Tehran post) or "pm" (22:00) for the current Tehran time, then
                                              "done" if that slot's book already went out today, else "open"
  python3 scripts/books/pick.py prepare [N]   N books (default 3) that have a reviewed jacket but no summary yet;
                                              the ones in data/books/priority.json first, then random
  python3 scripts/books/pick.py status        counts, and the books still waiting for a jacket
Prints one slug per line (nothing if none is left).
"""
import random, signal, sys

signal.signal(signal.SIGPIPE, signal.SIG_DFL)  # `pick.py status | head -1` must not raise

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from common import DATA, ROOT, STATE, catalog, fresh_claims, jacket_ok, load  # noqa: E402

state = load(STATE, {})
books = catalog()["books"]
prepared = [b for b in books if state.get(b["slug"], {}).get("prepared") and (ROOT / f"{b['slug']}.html").exists()]
mode = sys.argv[1] if len(sys.argv) > 1 else "status"
def when(slug):
    v = state.get(slug, {})
    return v.get("posted_at") or ((v.get("posted") or "") + ("T22" if v.get("slot") == "pm" else "T10"))


if mode == "post":
    pool = [b for b in prepared if not state[b["slug"]].get("posted")]
    if len(sys.argv) > 2 and sys.argv[2] == "am":   # 08:00 post: hopeful / planning / work books first (data/books/morning.json)
        am = set(load(ROOT / "data" / "books" / "morning.json", {}).get("slugs", []))
        pool = [b for b in pool if b["slug"] in am] or pool
    posted = sorted((b for b in prepared if state[b["slug"]].get("posted")), key=lambda b: when(b["slug"]))
    last_cat = posted[-1]["cat"] if posted else None
    last_seen = {}
    for b in posted:
        last_seen[b["cat"]] = when(b["slug"])
    fields = sorted({b["cat"] for b in pool if b["cat"] != last_cat} or {b["cat"] for b in pool},
                    key=lambda c: (last_seen.get(c, ""), random.random()))
    if fields:
        print(random.choice([b["slug"] for b in pool if b["cat"] == fields[0]]))
elif mode == "slot":
    from common import tehran_now
    now = tehran_now()
    slot = "am" if now.hour < 16 else "pm"
    today = now.date().isoformat()
    done = any(v.get("posted") == today and v.get("slot", "am") == slot for v in state.values())
    print(slot, "done" if done else "open")
elif mode == "prepare":
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    done = {b["slug"] for b in prepared}
    busy = fresh_claims()   # another run is writing these right now (scripts/books/sync.py claim)
    pool = [b["slug"] for b in books if b["slug"] not in done and b["slug"] not in busy and jacket_ok(b["slug"])]
    # books that pages on the site already link to (data/books/priority.json) come first, in the listed order
    first = [s for s in load(ROOT / "data" / "books" / "priority.json", {}).get("first", []) if s in pool][:n]
    rest = [s for s in pool if s not in first]
    print("\n".join(first + random.sample(rest, min(n - len(first), len(rest)))))
else:
    posted = [b for b in prepared if state[b["slug"]].get("posted")]
    print(f"{len(books)} books in the catalog; {len(prepared)} summaries prepared; {len(posted)} posted to Telegram; "
          f"{len(prepared) - len(posted)} ready and waiting")
    busy = [s for s in fresh_claims() if s not in {b["slug"] for b in prepared}]
    todo = [b for b in books if b not in prepared and jacket_ok(b["slug"])]
    print(f"{len(todo)} with a jacket still need a summary" + (f" ({len(busy)} being written now)" if busy else ""))
    missing = [b for b in books if not jacket_ok(b["slug"])]
    if missing:
        print("No usable jacket yet (put the image at assets/books/<slug>.jpg):")
        for b in missing:
            print(f"  {b['n']:>3}  {b['slug']}  |  {b['en']} ({b['authors_en']}, {b['year']})")
