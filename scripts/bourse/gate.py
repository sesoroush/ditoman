"""Should this run post the bourse card to Telegram? (PLAN-2027-Q1, route D step 3)

Prints key=value lines for $GITHUB_OUTPUT: post (true/false), reason, wait (seconds until 14:00 Tehran, 0 if past).

The card goes out at most once per Tehran day, only:
  - when this run refreshed the market data itself (REFRESHED=0, the exit code of scripts/tse/refresh.py),
  - on Saturday to Wednesday, Tehran time,
  - between 13:45 and 15:59 Tehran (FORCE=true lifts only this window, for a manual run),
  - when TSETMC's session date, if it gave one, is today (a holiday or a closed market posts nothing),
  - unless SKIP=true (the manual "build only" button).
A late GitHub schedule run outside the window therefore updates the site but posts nothing.
Env: SKIP, FORCE, REFRESHED, NOW (ISO time, tests only).
"""
import datetime
import json
import os
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
TEHRAN = datetime.timezone(datetime.timedelta(hours=3, minutes=30))   # no daylight saving in Iran since 2022
TRADING = {5, 6, 0, 1, 2}   # Saturday to Wednesday (Python weekday numbers)
OPEN, POST_AT, CLOSE = (13, 45), (14, 0), (16, 0)


def decide(now, env, meta, posted):
    t = now.astimezone(TEHRAN)
    today = t.date().isoformat()
    hm = (t.hour, t.minute)
    if env.get("SKIP", "").lower() == "true":
        return False, "skip_telegram=true: card built, not posted", 0
    if env.get("REFRESHED") != "0":
        return False, "market data was not refreshed in this run (empty, partial or failed fetch)", 0
    if t.weekday() not in TRADING:
        return False, f"{t:%A} in Tehran: no trading day", 0
    if (posted or {}).get("date") == today:
        return False, f"already posted today (message {posted.get('message_id')})", 0
    if not (OPEN <= hm < CLOSE) and env.get("FORCE", "").lower() != "true":
        return False, f"{t:%H:%M} Tehran is outside 13:45-15:59", 0
    session = (meta or {}).get("session_date")
    if session and session != today:
        return False, f"TSETMC session date is {session}, not today ({today}): market closed today", 0
    wait = 0   # inside the window, a run that is ready before 14:00 waits for it; a forced run outside it never waits
    if OPEN <= hm < POST_AT:
        wait = max(0, int((t.replace(hour=POST_AT[0], minute=POST_AT[1], second=0, microsecond=0) - t).total_seconds()))
    return True, "post" + ("" if session else " (TSETMC gave no session date; the card's own no-trade check applies)"), wait


def load(path):
    try:
        return json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


if __name__ == "__main__":
    now = datetime.datetime.fromisoformat(os.environ["NOW"]) if os.environ.get("NOW") else datetime.datetime.now(datetime.timezone.utc)
    post, reason, wait = decide(now, os.environ, load(ROOT / "data/iran/tse/meta.json"), load(ROOT / "market/bourse/posted.json"))
    print(f"post={'true' if post else 'false'}")
    print(f"reason={reason}")
    print(f"wait={wait}")
