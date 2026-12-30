"""Build telegram/feed.json from published Telegram posts (telegram/*.md, not drafts).

English versions of Persian-only posts live in telegram/en/<same file name> (website only).
Site-only entries (shown on posts.html, never sent to Telegram) live in telegram/site/.
Each post file is named YYYY-MM-DD-NN-slug.md. Optional first line "image: file.png".
A post named without the date (slug.md) takes the UTC day of the commit that first added it to git (18 Dec 2026:
51 sent posts were missing from posts.html because only dated names were read).
The site's posts.html renders this feed so every channel post is also on the website.

Post Picture Rule (9 Dec 2026, see coordination/DESIGN_SYSTEM.md): every post on posts.html («تازه‌ها»)
shows a picture. build_feed.py writes it as "thumb" (+ "thumb_w", "thumb_h", "thumb_src") with this order:
  1. the 16:9 editorial picture of the report the post links (editorial/<slug>/16x9-800.webp)
  2. the post's own image, as a light copy: social/<x>/card.webp, or telegram/thumbs/<image path>.webp (made here, 640 px)
  3. the image of a sibling post of the same story (e.g. "...-2", "...b-..." parts of a thread)
  4. the 16:9 desk picture of the post's subject (editorial/_desk-<desk>/16x9-800.webp)
Never the heavy originals (post.webp / tg.png are 0.5-2 MB).
"""
import datetime, json, re, pathlib, subprocess, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import pdf_media

ROOT = pathlib.Path(__file__).resolve().parent.parent
TG = ROOT / "telegram"
THUMBS = TG / "thumbs"
THUMB_W = 640
NEW_DAYS = 5   # of the short list, telegram/feed-new.json
LIGHT = 350_000  # an original this small can be shown as it is when Pillow is not installed

try:
    from PIL import Image
except ImportError:  # the Telegram workflows install Pillow; without it no new thumbnail is made
    Image = None


def size(path):
    if Image is None:
        return None
    try:
        with Image.open(ROOT / path) as im:
            return im.size
    except Exception:
        return None


def light_copy(image, post_id):
    """A small WebP of a post's own image, or None."""
    src = ROOT / image
    if not src.is_file():
        return None
    card = re.sub(r"^(social/[^/]+/)(post|1-cover|ig1|tg)\.(webp|png)$", r"\1card.webp", image)
    if card != image and (ROOT / card).is_file():
        return card
    # named after the source image, so a post whose image is replaced gets a new thumbnail
    out = THUMBS / (re.sub(r"[^A-Za-z0-9]+", "-", image.rsplit(".", 1)[0]).strip("-") + ".webp")
    if not out.exists() and Image is not None:
        try:
            with Image.open(src) as im:
                im = im.convert("RGB")
                if im.width > THUMB_W:
                    im = im.resize((THUMB_W, round(im.height * THUMB_W / im.width)), Image.LANCZOS)
                THUMBS.mkdir(exist_ok=True)
                im.save(out, "WEBP", quality=78, method=6)
        except Exception as e:
            print("thumb failed:", image, e)
    if out.exists():
        return str(out.relative_to(ROOT))
    return image if src.stat().st_size <= LIGHT else None


DESKS = [  # first match wins; text is the post's first 200 characters
    ("markets", r"🔍|🔵|💰|📈|📉|💵|🪙|بیت‌کوین|بازار|قیمت|اقتصاد|طلا|دلار|بورس|Bitcoin|market|price"),
    ("check", r"🟠|راستی‌آزمایی|fact.?check"),
    ("library", r"📚|کتاب|book"),
    ("learn", r"🎓|📘|درس|آموزش|lesson"),
    ("lights", r"🟢|🌍|🇮🇷|💧|🌊|☀️|🌱|ایران"),
]


def desk(text):
    head = text[:200]
    for name, pattern in DESKS:
        if re.search(pattern, head, re.I):
            return name
    return "technology"


def linked_slug(text):
    m = re.search(r"(?:https?://)?(?:www\.)?ditoman\.com/([A-Za-z0-9_\-/]+)\.html", text) or re.search(r"\b([a-z0-9-]+)\.html\b", text)
    return m.group(1).split("/")[-1] if m else ""


def story(post_id):
    """Key shared by the parts of one story: 2026-11-09-10-iran-trees-2 and 2026-11-09-09-iran-trees -> 2026-11-09 iran-trees"""
    m = re.match(r"(\d{4}-\d{2}-\d{2})-(?:\d+[a-z]?-)?(.+)$", post_id)
    if not m:
        return post_id
    return m.group(1) + " " + re.sub(r"-(\d|text|video|update)$", "", m.group(2))


def add_thumbs(items):
    by_story = {}
    for it in items:
        it["_own"] = light_copy(it["image"], it["id"]) if it.get("image") else None
        if it["_own"]:
            by_story.setdefault(story(it["id"]), it["_own"])
    for it in items:
        slug = linked_slug(it["text"])
        ed = "editorial/%s/16x9-800.webp" % slug
        if slug and (ROOT / ed).is_file():
            thumb, kind = ed, "editorial"
        elif it["_own"]:
            thumb, kind = it["_own"], "post"
        elif story(it["id"]) in by_story:
            thumb, kind = by_story[story(it["id"])], "story"
        else:
            thumb, kind = "editorial/_desk-%s/16x9-800.webp" % desk(it["text"]), "desk"
        it["thumb"], it["thumb_src"] = thumb, kind
        wh = (1600, 900) if thumb.startswith("editorial/") else size(thumb)
        if wh:
            it["thumb_w"], it["thumb_h"] = wh
        del it["_own"]


def _git(*args):
    try:
        return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, check=True).stdout
    except (subprocess.CalledProcessError, FileNotFoundError):
        return None


def first_added():
    """{path: first-commit time (UTC datetime)} for every telegram post file. A shallow clone would date every file by
    its newest commit, so the history is deepened first; if that is impossible, {} (undated posts are left out, as before)."""
    if (_git("rev-parse", "--is-shallow-repository") or "").strip() == "true":
        _git("fetch", "--unshallow", "--quiet")
        if (_git("rev-parse", "--is-shallow-repository") or "").strip() != "false":
            print("build_feed: shallow clone, posts without a date in the name are left out")
            return {}
    out = _git("log", "--diff-filter=A", "--no-renames", "--name-only", "--format=@%cI", "--", "telegram")
    if out is None:
        return {}
    added, when = {}, None
    for line in out.splitlines():
        if line.startswith("@"):
            when = datetime.datetime.fromisoformat(line[1:]).astimezone(datetime.timezone.utc)
        elif line.strip() and when:
            added[line.strip()] = when   # newest first, so the oldest add wins
    return added


def main():
    items = []
    added = first_added()
    for f in sorted(list(TG.glob("*.md")) + list((TG / "site").glob("*.md"))):
        m = re.match(r"(\d{4}-\d{2}-\d{2})-(\d+)-(.+)\.md$", f.name) or re.match(r"(\d{4}-\d{2}-\d{2})-()(.+)\.md$", f.name)
        when = added.get(str(f.relative_to(ROOT)))
        if m:
            date, order = m.group(1), int(m.group(2) or 0)
        elif when:
            date, order = when.date().isoformat(), None   # placed among the day's dated posts by time, below
        else:
            continue
        lines = f.read_text(encoding="utf-8").splitlines()
        image = None
        if lines and (lines[0].startswith("image:") or lines[0].startswith("images:")):
            image = lines[0].split(":", 1)[1].split(",")[0].strip()
            # the site serves a lossless WebP twin when one exists (see optimize_images.py)
            if image.endswith(".png") and (ROOT / (image[:-4] + ".webp")).exists():
                image = image[:-4] + ".webp"
            lines = lines[1:]
        if lines and lines[0].startswith("video-first:"):
            lines = lines[1:]
        text = pdf_media.feed("\n".join(lines).strip())   # a new PDF at the address its post was sent with
        item = {"id": f.stem, "date": date, "order": order, "image": image, "text": text, "_t": when}
        en = TG / "en" / f.name  # English version for the website (Persian-only channel posts)
        if en.exists():
            item["text_en"] = en.read_text(encoding="utf-8").strip()
        items.append(item)
    # a post without a date in its name follows the dated posts of its day that were added before it (by commit time)
    for it in items:
        if it["order"] is None:
            before = [d["order"] for d in items if d["order"] is not None and d["date"] == it["date"] and d["_t"] and d["_t"] <= it["_t"]]
            it["order"], it["_after"] = max(before, default=0), 1
    items.sort(key=lambda x: (x["date"], x["order"], x.get("_after", 0), x["_t"] or datetime.datetime.min.replace(tzinfo=datetime.timezone.utc) if x.get("_after") else 0), reverse=True)
    for it in items:
        it.pop("_t", None); it.pop("_after", None)
    add_thumbs(items)
    (TG / "feed.json").write_text(json.dumps(items, ensure_ascii=False, indent=1), encoding="utf-8")
    # posts.html opens with the newest days alone and fetches the whole list when a reader goes further back. Both files
    # are always written, and committed, together
    first = datetime.date.fromisoformat(items[0]["date"]) - datetime.timedelta(days=NEW_DAYS) if items else None
    new = [{k: v for k, v in x.items() if k != "image"} for x in items if datetime.date.fromisoformat(x["date"]) >= first]
    (TG / "feed-new.json").write_text(json.dumps(new, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{len(items)} posts, {len(new)} of them in the short list")

if __name__ == "__main__":
    main()
