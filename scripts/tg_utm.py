"""Label every ditoman.com link of a Telegram post, so Google Analytics can tell which series and which day brought a visit
(PLAN-2027-Q1, task 3):  utm_source=telegram  utm_medium=social  utm_campaign=<series>-<publication date>
for example  utm_campaign=movers-2026-12-22.

  python3 scripts/tg_utm.py telegram/<post>.md [--date YYYY-MM-DD | --original-date]  < text  > text with labelled links
  python3 scripts/tg_utm.py --series prices [--date YYYY-MM-DD]                       < text  > the same, series given
Date: --date, else today in Tehran. --original-date (edits of a post already in the channel): the date in the file name,
else the day the file was first committed.

Series, first match: the regular series by file name (NAMED below); the article series folder data/series/<series>/<NN>-<slug>;
"lights-on" when the article's own label says so; otherwise "report".
Labels already typed in a post are replaced, so a link never carries two. The files under telegram/ are never changed:
this runs on the text at sending time only. Persian pages also get lang=fa, as before (lang.js reads it).
"""
import datetime
import json
import pathlib
import re
import subprocess
import sys
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

ROOT = pathlib.Path(__file__).resolve().parents[1]
NAMED = [("movers", r"movers(-am|-pm)?"), ("book", r"book-.+"), ("press", r"press"), ("world", r"world"),
         ("calendar", r"calendar"), ("overnight", r"overnight"), ("shorts", r".+-shorts"), ("lesson", r"lesson\d+.*"),
         ("startup-lesson", r"startup-lesson-.+")]
STEM = re.compile(r"^(?:(\d{4}-\d\d-\d\d)-)?((?:\d\d-)*)(.+)$")
URL = r"https?://(?:www\.)?ditoman\.com(?![\w.-])(?:[/?#][^\s()\[\]<>\"'*«»،؛]*)?"
# a [text](link), a bold run, a typed address, or the bare name ditoman.com, which Telegram turns into a link by itself
TOKEN = re.compile(rf"(?P<md>\[[^\]\n]+\]\()(?P<mdurl>{URL})(?=\))|(?P<other>\[[^\]\n]+\]\([^)\s]*\))|(?P<bold>\*\*.+?\*\*)|(?P<url>{URL})"
                   r"|(?<![\w@./-])(?P<bare>ditoman\.com(?![\w.-]*\w)(?:/[^\s()\[\]<>\"'*«»،؛]*)?)", re.S)


def article_series(text):
    """The series of the first linked article that belongs to one, else None."""
    for slug in re.findall(r"ditoman\.com/([A-Za-z0-9_-]+?)(?:\.en)?\.html", text):
        for m in sorted((ROOT / "data" / "series").glob(f"*/*{slug}/meta.json")):
            if re.sub(r"^\d\d-", "", m.parent.name) != slug and m.parent.name != slug:
                try:
                    if json.loads(m.read_text(encoding="utf-8")).get("slug") != slug:
                        continue
                except ValueError:
                    continue
            if m.parent.parent.name != "standalone":
                return m.parent.parent.name
            try:
                badge = json.loads(m.read_text(encoding="utf-8")).get("badge_en") or ""
            except ValueError:
                badge = ""
            return "lights-on" if badge.lower().startswith("lights on") else None
        for plan in (ROOT / "data" / "series").glob("*/plan.json"):   # a part whose folder name differs from its page
            if any(i.get("slug") == slug for i in json.loads(plan.read_text(encoding="utf-8")).get("items", [])):
                return plan.parent.name
        return None   # only the first article decides; the links after it are "read also"
    return None


def series(post, text):
    name = STEM.match(pathlib.Path(post).stem).group(3)
    for s, rx in NAMED:
        if re.fullmatch(rx, name):
            return s
    return article_series(text) or "report"


def today():
    return (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=3, minutes=30)).date().isoformat()


def original_date(post):
    d = STEM.match(pathlib.Path(post).stem).group(1)
    if d:
        return d
    out = subprocess.run(["git", "log", "--diff-filter=A", "--format=%cs", "--", str(post)], capture_output=True, text=True, cwd=ROOT).stdout.split()
    return out[-1] if out else today()


def label(url, campaign):
    end = re.search(r"[.,;:!?…]*$", url).group(0)   # punctuation after an address is not part of it
    url = url[:len(url) - len(end)] if end else url
    p = urlsplit(url)
    q = [(k, v) for k, v in parse_qsl(p.query, keep_blank_values=True) if not k.startswith("utm_")]
    if re.fullmatch(r"/([A-Za-z0-9_-]+\.html|prices)", p.path) and not any(k == "lang" for k, _ in q):
        q.insert(0, ("lang", "fa"))
    q += [("utm_source", "telegram"), ("utm_medium", "social"), ("utm_campaign", campaign)]
    return urlunsplit((p.scheme, p.netloc, p.path or "/", urlencode(q), p.fragment)) + end


def apply(text, campaign):
    def one(m):
        if m["mdurl"]:
            return m["md"] + label(m["mdurl"], campaign)
        if m["bold"]:   # tg_bold.py does not nest a link in bold: only a full address can be labelled there
            return re.sub(URL, lambda u: label(u[0], campaign), m["bold"])
        if m["url"]:
            return label(m["url"], campaign)
        if m["bare"]:   # stays "ditoman.com" on the screen, the label is in the link behind it
            shown = re.sub(r"[.,;:!?…]*$", "", m["bare"])
            return f"[{shown}]({label('https://' + shown, campaign)})" + m["bare"][len(shown):]
        return m[0]
    return TOKEN.sub(one, text)


def main(a):
    text = sys.stdin.read()
    day = a[a.index("--date") + 1] if "--date" in a else None
    datetime.date.fromisoformat(day or today())
    if "--series" in a:
        name = a[a.index("--series") + 1]
    else:
        post = a[0]
        name = series(post, text)
        day = day or (original_date(post) if "--original-date" in a else None)
    sys.stdout.write(apply(text, f"{name}-{day or today()}"))


if __name__ == "__main__":
    main(sys.argv[1:])
