"""Split a Telegram post into messages that each fit Telegram's own limit.

Reads the JSON that tg_bold.py prints ({"text":..., "entities":[...]}) on stdin
or from a file, and prints JSON {"parts":[{"text":..., "entities":[...]}, ...]}.

Telegram counts UTF-16 code units, not characters, and entity offsets are in
UTF-16 too, so everything here is measured that way.

Rules:
  - each part stays within LIMIT (4096 by default; pass --limit for a caption)
  - a part never ends in the middle of a bold run or a link
  - breaks prefer a blank line, then a line end, then a space
  - at most MAX_PARTS parts (2 by default); beyond that it exits 2 with a
    message saying how long the text is and how long it may be, so the caller
    can stop before anything is posted

Usage:
    python3 tg_split.py post.json [--limit 4096] [--max-parts 2]
"""
import json, sys

LIMIT = 4096
MAX_PARTS = 2


def u16(s: str) -> int:
    return len(s.encode("utf-16-le")) // 2


def u16_to_py(s: str, n: int) -> int:
    """Python string index for UTF-16 offset n."""
    if n <= 0:
        return 0
    lo = 0
    for i, ch in enumerate(s):
        w = 2 if ord(ch) > 0xFFFF else 1
        if lo + w > n:
            return i
        lo += w
        if lo == n:
            return i + 1
    return len(s)


def entity_bounds(ents):
    """UTF-16 (start, end) for every entity, so we never cut one in half."""
    return [(e["offset"], e["offset"] + e["length"]) for e in ents]


def pick_break(text: str, lo16: int, hi16: int, bounds) -> int:
    """Best UTF-16 break point in (lo16, hi16], or hi16 if nothing better."""
    lo_py = u16_to_py(text, lo16)
    hi_py = u16_to_py(text, hi16)
    window = text[lo_py:hi_py]

    def ok(cut16):
        return all(not (s < cut16 < e) for s, e in bounds)

    for sep in ("\n\n", "\n", " "):
        idx = window.rfind(sep)
        while idx != -1:
            cut16 = lo16 + u16(window[: idx + len(sep)])
            if cut16 > lo16 and ok(cut16):
                return cut16
            idx = window.rfind(sep, 0, idx)
    return hi16


def split(text: str, ents, limit: int = LIMIT, max_parts: int = MAX_PARTS):
    total = u16(text)
    if total <= limit:
        return [{"text": text, "entities": ents}]

    bounds = entity_bounds(ents)
    cuts, pos = [], 0
    while pos < total:
        if total - pos <= limit:
            cuts.append((pos, total))
            break
        cut = pick_break(text, pos, pos + limit, bounds)
        cuts.append((pos, cut))
        pos = cut

    if len(cuts) > max_parts:
        allowed = limit * max_parts
        sys.stderr.write(
            "Post is too long for Telegram: %d UTF-16 units, but at most %d fit "
            "in %d message(s) of %d. Shorten it by about %d.\n"
            % (total, allowed, max_parts, limit, total - allowed)
        )
        sys.exit(2)

    parts = []
    for start, end in cuts:
        chunk = text[u16_to_py(text, start):u16_to_py(text, end)]
        shifted = [
            {**e, "offset": e["offset"] - start}
            for e in ents
            if start <= e["offset"] < end
        ]
        parts.append({"text": chunk.strip("\n"), "entities": shifted})
    return parts


def main():
    args = sys.argv[1:]
    limit, max_parts, path = LIMIT, MAX_PARTS, None
    i = 0
    while i < len(args):
        if args[i] == "--limit":
            limit = int(args[i + 1]); i += 2
        elif args[i] == "--max-parts":
            max_parts = int(args[i + 1]); i += 2
        else:
            path = args[i]; i += 1
    raw = open(path, encoding="utf-8").read() if path else sys.stdin.read()
    doc = json.loads(raw)
    parts = split(doc["text"], doc.get("entities", []), limit, max_parts)
    print(json.dumps({"parts": parts}, ensure_ascii=False))


if __name__ == "__main__":
    main()
