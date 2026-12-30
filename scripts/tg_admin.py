"""Run one Telegram admin request file (telegram/admin/requests/<id>.json).

    TOKEN=... CHAT_ID=@Ditoman_tm python3 scripts/tg_admin.py telegram/admin/requests/<id>.json

The bot token stays in GitHub Secrets; request files carry no secrets. The channel is
fixed by the workflow (CHAT_ID), never by the request. Only the actions below are allowed.

Request format:
{
  "id": "CHATGPT-2026-12-04-TELEGRAM-PROFILE",   # unique; also the file name
  "issue": 5,                                      # GitHub issue to report back to
  "requested_by": "ChatGPT",                       # ChatGPT | Claude | manager
  "approved_by_manager": true,                     # must be true for anything but "check"
  "actions": [
    {"type": "check"},
    {"type": "set_title", "title": "..."},
    {"type": "set_description", "description": "..."},
    {"type": "pin_message", "message_id": 123, "silent": true},
    {"type": "unpin_message", "message_id": 123},
    {"type": "delete_messages", "message_ids": [123, 124]},
    {"type": "edit_post", "file": "telegram/<post>.md", "message_id": 123, "as_caption": false}
  ]
}

A run that was BLOCKED before any action (missing right, bad request) can be retried with the
same id: edit the request file (for example bump "attempt") and push it to main.
New posts are not sent from here: a new telegram/*.md file on main is still the one way to post.
Writes telegram/admin/results/<id>.json (before/after state for rollback) and prints a
Markdown summary to stdout for the issue comment. Exit code 1 if any action failed.
"""
import json
import os
import pathlib
import subprocess
import sys
import urllib.error
import urllib.request

ALLOWED = {"check", "set_title", "set_description", "pin_message", "unpin_message",
           "delete_messages", "edit_post"}
TITLE_MAX, DESC_MAX = 128, 255
NEEDS = {  # bot admin right each action needs
    "set_title": "can_change_info", "set_description": "can_change_info",
    "pin_message": "can_edit_messages", "unpin_message": "can_edit_messages",
    "delete_messages": "can_delete_messages", "edit_post": "can_edit_messages",
}

TOKEN = os.environ.get("TOKEN", "")
CHAT = os.environ.get("CHAT_ID", "@Ditoman_tm")


def api(method, payload=None):
    req = urllib.request.Request(
        f"https://api.telegram.org/bot{TOKEN}/{method}",
        data=json.dumps(payload or {}).encode(),
        headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        try:
            return json.load(e)
        except Exception:
            return {"ok": False, "description": f"HTTP {e.code}"}


def chat_state():
    r = api("getChat", {"chat_id": CHAT})
    if not r.get("ok"):
        return None, r.get("description")
    c = r["result"]
    return {"id": c.get("id"), "username": c.get("username"), "title": c.get("title"),
            "description": c.get("description", ""),
            "pinned_message_id": (c.get("pinned_message") or {}).get("message_id")}, None


def bot_rights():
    me = api("getMe")
    if not me.get("ok"):
        return None, None
    m = api("getChatMember", {"chat_id": CHAT, "user_id": me["result"]["id"]})
    if not m.get("ok"):
        return me["result"].get("username"), {}
    res = m["result"]
    rights = {k: bool(v) for k, v in res.items() if k.startswith("can_")}
    rights["status"] = res.get("status")
    return me["result"].get("username"), rights


def post_text(path):
    lines = pathlib.Path(path).read_text(encoding="utf-8").splitlines()
    if lines and lines[0].startswith("image:"):
        lines = lines[1:]
    text = "\n".join(lines).strip("\n")
    text = text.replace("https://ditoman.com/prices.html", "https://ditoman.com/prices")
    try:   # a new PDF at the address it was sent with (scripts/pdf_media.py)
        import pdf_media
        text = pdf_media.links(text)
    except Exception as e:  # noqa
        print("PDF links left as they are:", repr(e)[:200], file=sys.stderr)
    try:   # the same link labels as when it was sent, with the post's own date
        import tg_utm
        text = tg_utm.apply(text, f"{tg_utm.series(path, text)}-{tg_utm.original_date(path)}")
    except Exception as e:  # noqa
        print("links not labelled:", repr(e)[:200], file=sys.stderr)
    tmp = pathlib.Path("/tmp/tg_admin_post.txt")
    tmp.write_text(text, encoding="utf-8")
    out = subprocess.run([sys.executable, "scripts/tg_bold.py", str(tmp)],
                         capture_output=True, text=True, check=True).stdout
    conv = json.loads(out)
    return conv["text"], conv["entities"]


def validate(req, path):
    errs = []
    rid = req.get("id", "")
    if not rid or pathlib.Path(path).stem != rid:
        errs.append("id must match the file name")
    acts = req.get("actions") or []
    if not acts:
        errs.append("no actions")
    for a in acts:
        t = a.get("type")
        if t not in ALLOWED:
            errs.append(f"action not allowed: {t}")
        if t == "set_title" and not (1 <= len(a.get("title", "")) <= TITLE_MAX):
            errs.append(f"title must be 1-{TITLE_MAX} characters")
        if t == "set_description" and len(a.get("description", "")) > DESC_MAX:
            errs.append(f"description over {DESC_MAX} characters")
        if t == "edit_post":
            f = a.get("file", "")
            if not (f.startswith("telegram/") and f.endswith(".md") and pathlib.Path(f).is_file()):
                errs.append(f"edit_post file missing: {f}")
    if any(a.get("type") != "check" for a in acts) and req.get("approved_by_manager") is not True:
        errs.append("approved_by_manager must be true")
    return errs


def main(path):
    req = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    rid = req.get("id", pathlib.Path(path).stem)
    out = pathlib.Path("telegram/admin/results") / f"{rid}.json"
    result = {"id": rid, "issue": req.get("issue"), "requested_by": req.get("requested_by"),
              "chat": CHAT, "actions": [], "ok": False}
    lines = [f"**Telegram admin request `{rid}`**", ""]

    if out.exists():
        prev = json.loads(out.read_text(encoding="utf-8"))
        if prev.get("actions"):  # something was attempted: never run the same id twice
            print("\n".join(lines + ["Skipped: this request id already ran (see "
                                     f"`{out}`). Use a new id to run it again."]))
            return 0
        # a blocked run changed nothing, so the same id may be retried after the fix
    errs = validate(req, path)
    if not TOKEN:
        errs.append("TELEGRAM_BOT_TOKEN missing in GitHub Secrets")
    if errs:
        result["errors"] = errs
        _write(out, result)
        print("\n".join(lines + ["BLOCKED, nothing was changed:"] + [f"- {e}" for e in errs]))
        return 1

    before, err = chat_state()
    bot, rights = bot_rights()
    result.update(bot=bot, bot_rights=rights, before=before)
    if before is None:
        result["errors"] = [f"getChat failed: {err}"]
        _write(out, result)
        print("\n".join(lines + [f"BLOCKED: cannot read the channel ({err}). Nothing was changed."]))
        return 1
    lines += [f"- Channel: {before['title']} (@{before['username']}, id {before['id']})",
              f"- Bot: @{bot}, status `{(rights or {}).get('status')}`"]
    missing = sorted({NEEDS[a["type"]] for a in req["actions"] if a["type"] in NEEDS
                      and not (rights or {}).get(NEEDS[a["type"]])})
    if missing:
        result["errors"] = [f"bot lacks admin right: {m}" for m in missing]
        _write(out, result)
        print("\n".join(lines + ["", "BLOCKED, nothing was changed. The bot needs these admin "
                                 "rights in the channel: " + ", ".join(missing)]))
        return 1

    ok_all = True
    lines.append("")
    for a in req["actions"]:
        t = a["type"]
        if t == "check":
            r = {"ok": True}
        elif t == "set_title":
            r = api("setChatTitle", {"chat_id": CHAT, "title": a["title"]})
            if not r.get("ok") and "not modified" in (r.get("description") or ""):
                r = {"ok": True, "description": "already set"}
        elif t == "set_description":
            r = api("setChatDescription", {"chat_id": CHAT, "description": a["description"]})
            if not r.get("ok") and "not modified" in (r.get("description") or ""):
                r = {"ok": True, "description": "already set"}
        elif t == "pin_message":
            r = api("pinChatMessage", {"chat_id": CHAT, "message_id": int(a["message_id"]),
                                       "disable_notification": bool(a.get("silent", True))})
        elif t == "unpin_message":
            r = api("unpinChatMessage", {"chat_id": CHAT, "message_id": int(a["message_id"])})
        elif t == "delete_messages":
            r = api("deleteMessages", {"chat_id": CHAT,
                                       "message_ids": [int(i) for i in a["message_ids"]]})
        elif t == "edit_post":
            text, ents = post_text(a["file"])
            if a.get("as_caption"):
                r = api("editMessageCaption", {"chat_id": CHAT, "message_id": int(a["message_id"]),
                                               "caption": text, "caption_entities": ents})
            else:
                r = api("editMessageText", {"chat_id": CHAT, "message_id": int(a["message_id"]),
                                            "text": text, "entities": ents})
        ok = bool(r.get("ok"))
        ok_all &= ok
        result["actions"].append({"type": t, "ok": ok, "description": r.get("description")})
        lines.append(f"- {'DONE' if ok else 'FAILED'} `{t}`"
                     + (f": {r.get('description')}" if r.get("description") else ""))
        if not ok:
            break  # stop at the first failure; later actions are not attempted

    after, _ = chat_state()
    result.update(after=after, ok=ok_all)
    _write(out, result)
    if after:
        lines += ["", "Verified after the run:", f"- Title: {after['title']}",
                  "- Description:", "```", after["description"] or "", "```"]
    lines += ["", f"Rollback values (title/description before the run) are in `{out}`."]
    print("\n".join(lines))
    return 0 if ok_all else 1


def _write(out, result):
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
