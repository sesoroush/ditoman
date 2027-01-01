#!/usr/bin/env python3
"""Pictures served from a second GitHub Pages site (manager's order, 23 Dec 2026). Full description: coordination/MEDIA_SITE.md

The picture files stay in this repository; builders, Telegram uploads and hand edits use the same paths as always. Only the
address a reader's browser asks for changes, and only for a picture that already answers on the media site:

  data/media-site.json     the media address (one place), the folders that have been opened, the 14-day rule
  scripts/media-state.json one entry per picture: [site number, git blob id, date the pages went over, "" = not yet]

  plan      give every published picture of the opened folders to a media site (its workflow then copies it)
  move      a picture older than 2 days whose exact content answers on the media site: pages may point there from now on
  served()  the text of a page with the media address for every moved picture        (last step of the page builds)
  local()   the same text with the repository paths again, byte for byte            (first step of every builder)

A picture whose file changed after it moved is served from ditoman.com again until the media site has the new one.
The old address stays published for hold_days after no page names it (scripts/pages_trim.py reads left_out()).

  python3 scripts/media_site.py plan | move [--limit-mb N] | apply [pages] | restore [pages] | check | live [n] [--heal] | report
"""
import collections
import datetime
import functools
import hashlib
import json
import multiprocessing
import os
import pathlib
import re
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import light_pictures  # noqa: E402  (phones get a light copy of a heavy picture: the same last step, taken out by local() too)
from picture_size import image_size  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
CONFIG, STATE = ROOT / "data" / "media-site.json", ROOT / "scripts" / "media-state.json"
SITE = "https://ditoman.com/"
PICTURE = (".webp", ".jpg", ".jpeg", ".png", ".gif", ".avif")
SETTLE_DAYS = 2
SMALL = re.compile(r"^(social/[^/]+/)(post|1-cover|ig1)\.webp$")   # posts.html shows card.webp for these, without naming it
WIDE = re.compile(r"(/16x9)-800\.webp$")                               # and the 400 px size for these
NEVER = ("img/social/",   # join-bar.js puts these addresses together itself
         "brand/", "telegram/", "scripts/", "preview/", "coordination/", "assets/books/", "assets/brand-src/")
JSON_PAGES = ("search-index.json",)          # lists the pages' scripts read, written by builders: relative paths
FEEDS = ("feed.xml", "feed.en.xml", "news-sitemap.xml")   # full addresses
LISTS = ("press/index.json", "world/index.json", "calendar/index.json", "market/reports/index.json",
         "market/staples.json", "market/latest.json", "telegram/feed.json", "telegram/feed-new.json")   # lists page scripts fetch; never rewritten
LD = re.compile(r'(<script[^>]*type="application/ld\+json"[^>]*>)(.*?)(</script>)', re.S)


@functools.lru_cache(None)
def config():
    return json.loads(CONFIG.read_text(encoding="utf-8"))


@functools.lru_cache(None)
def state():
    return json.loads(STATE.read_text(encoding="utf-8")) if STATE.exists() else {}


def save(st):
    STATE.write_text("{\n" + ",\n".join(f"{json.dumps(k, ensure_ascii=False)}: {json.dumps(v)}" for k, v in sorted(st.items())) + "\n}\n",
                     encoding="utf-8")
    state.cache_clear()
    good.cache_clear()
    list_map.cache_clear()
    _rx.cache_clear()


def blob(path):
    data = path.read_bytes()
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()[:16]


@functools.lru_cache(None)
def off():
    """Pictures taken off the media site because nothing shows them (scripts/media-off.json, written by "unused"). The files
    stay in this repository; a picture that leaves the list is copied to the media site again by its next run."""
    p = ROOT / "scripts/media-off.json"
    return frozenset(json.loads(p.read_text(encoding="utf-8"))["files"]) if p.exists() else frozenset()


def save_off(files, day=None):
    (ROOT / "scripts/media-off.json").write_text(json.dumps({"date": day or datetime.datetime.now(datetime.timezone.utc).date().isoformat(), "files": sorted(files)}, ensure_ascii=False, indent=0) + "\n", encoding="utf-8")
    off.cache_clear(), good.cache_clear(), list_map.cache_clear()


@functools.lru_cache(None)
def good(rel):
    """The media address of a moved picture, or None: not moved, or its file here is newer than the copy there."""
    e = state().get(rel)
    if not e or not e[2] or not config()["on"] or rel in off():
        return None
    p = ROOT / rel
    if p.exists() and blob(p) != e[1]:
        return None
    return config()["sites"][e[0]]["base"] + urllib.parse.quote(rel)


def bases():
    return [b for s in config()["sites"] for b in (s["base"], *s.get("old_bases", []))]


@functools.lru_cache(None)
def _rx():
    tops = "|".join(sorted({re.escape(r.split("/", 1)[0]) for r in state()})) or "(?!)"
    path = r"((?:%s)/[^\s\"'()<>,?#\\&]+\.(?:%s))(?![\w/])" % (tops, "|".join(x[1:] for x in PICTURE))
    return re.compile(re.escape(SITE) + path), re.compile(r"(?<![\w./:%&=-])" + path)


def small(rel):
    """The picture posts.html asks for when a list names rel: the same steps as small() in that page. A new step there
    has to be written here too; scripts/test_media_site.py runs the page's own function and compares."""
    return WIDE.sub(r"\1-400.webp", SMALL.sub(r"\1card.webp", rel))


@functools.lru_cache(None)
def list_map(name):
    """{path in a fetched list: media address} for the moved pictures it names. The list itself stays as it is; a small
    script in the pages that fetch it (_head) changes the paths on arrival. posts.html shows smaller copies (small)."""
    p, out = ROOT / name, {}
    for rel in sorted(set(re.findall(r'"([^"\\\s]+/[^"\\\s]+)"', p.read_text(encoding="utf-8")))) if p.exists() else ():
        if good(rel) and (not name.startswith("telegram/feed") or good(small(rel)) and state()[small(rel)][0] == state()[rel][0]):
            # the page makes the 400 px address itself, from the address of the 800 px one
            out[rel] = good(SMALL.sub(r"\1card.webp", rel)) if name.startswith("telegram/feed") else good(rel)
    return out


def _head(text):
    """What a page with media addresses gets in its head: one early connection to the media host, and on pages that
    fetch a list (posts, press, world ...) the script that changes the moved pictures of that list."""
    add = ""
    lists = {n: list_map(n) for n in LISTS if re.search(r"""fetch\(["']%s["']""" % re.escape(n), text)}
    lists = {n: m for n, m in lists.items() if m}
    for s in config()["sites"]:
        if s["base"] in text or any(a.startswith(s["base"]) for m in lists.values() for a in m.values()):
            host = "/".join(s["base"].split("/")[:3])
            if host not in add:
                add += f'<link rel="preconnect" href="{host}" data-media />'
    if add:   # a picture the media host does not deliver to this reader is asked for once more at its old address
        used = [s["base"] for s in config()["sites"] if s["base"].split("/")[2] in add]
        add += ('<script data-media>document.addEventListener("error",function(e){var t=e.target,u,b,i,p;if(!t||t.tagName!=="IMG"||t.dataset.mf)return;'
                'u=t.currentSrc||t.src;b=' + json.dumps(used, separators=(",", ":")) + ';for(i=0;i<b.length;i++)if(u.indexOf(b[i])===0){e.stopImmediatePropagation();'
                't.dataset.mf=1;p=t.parentNode;if(p&&p.tagName==="PICTURE")p.querySelectorAll("source").forEach(function(x){x.remove()});'
                't.removeAttribute("srcset");t.src="/"+u.slice(b[i].length);try{window.goatcounter.count({path:"media-fallback",event:true})}catch(x){}return}},true)</script>')
    if lists:
        data = json.dumps(lists, separators=(",", ":"), ensure_ascii=False).replace("</", "<\\/")
        add += ('<script data-media>(function(){var L=' + data + ',f=window.fetch;if(!f||!window.Response)return;'
                'window.fetch=function(u,o){var m=L[String(u).split("?")[0]],p=f.apply(this,arguments);'
                'return m?p.then(function(r){return r.ok?r.text().then(function(t){return new Response(t.replace(/"([^"\\\\\\s]+)"/g,'
                'function(a,x){return m.hasOwnProperty(x)?\'"\'+m[x]+\'"\':a}),{status:r.status,headers:{"Content-Type":"application/json"}})}):r}):p}})()</script>')
    m = re.search(r"<meta charset=[^>]*>", text, re.I)
    return text[:m.end()] + add + text[m.end():] if m and add else text


IMG = re.compile(r'(<img\b)([^>]*?\ssrc="([^"]*)"[^>]*>)')
RESERVED = re.compile(r' data-room style="aspect-ratio:auto \d+/\d+"')


def _room(text):
    """The main picture of 900 pages and the pictures inside some reports have no size in their tag, so the text under them
    jumps when they arrive, and from a second host they arrive a little later. Their shape is written into the tag: the
    room is kept, nothing else changes ("auto": a loaded picture keeps its own shape)."""
    def one(m):
        base = next((b for b in bases() if m.group(3).startswith(b)), None)
        if not base or re.search(r"\s(style|width|height)=", m.group(2)):
            return m.group(0)
        size = image_size(ROOT / urllib.parse.unquote(m.group(3)[len(base):]))
        return f'{m.group(1)} data-room style="aspect-ratio:auto {size[0]}/{size[1]}"{m.group(2)}' if size else m.group(0)
    return IMG.sub(one, text)


def _swap(text):
    full, short = _rx()

    def one(m):
        return good(m.group(1)) or m.group(0)
    return short.sub(one, full.sub(one, text))


def served(text, name="page.html"):
    """Media addresses for moved pictures. A text that would not come back byte for byte is left as it is."""
    if not config()["on"] or not state():
        return text
    src = local(text, name)
    if name.endswith(".html"):
        new = _room(_head(_swap(light_pictures.put(src, name))))
    else:
        new = _swap(src)
    if new == src:
        return src
    if local(new, name) != src:
        print(f"::warning::media site: {name} keeps its own picture addresses (it would not come back byte for byte)")
        return src
    return new


def local(text, name="page.html"):
    """Repository paths again: full ditoman.com addresses in meta tags, JSON-LD and feeds, relative ones elsewhere."""
    text = re.sub(r'<link rel="preconnect" href="[^"]*" data-media />|<script data-media>.*?</script>', "", text, flags=re.S)
    text = light_pictures.take(RESERVED.sub("", text))
    found = [b for b in bases() if b in text]
    for b in found:
        if name.endswith(".xml"):
            text = text.replace(b, SITE)
        elif name.endswith(".html"):
            text = LD.sub(lambda m: m.group(1) + m.group(2).replace(b, SITE) + m.group(3), text)
            text = text.replace('content="' + b, 'content="' + SITE)
        text = text.replace(b, "")
    return text


def read(path):
    """A page or list as the builders know it."""
    path = pathlib.Path(path)
    return local(path.read_text(encoding="utf-8"), path.name)


def _one(job):
    p, back, write = job
    s = p.read_text(encoding="utf-8")
    new = local(s, p.name) if back else served(s, p.name)
    if new != s and write:
        p.write_text(new, encoding="utf-8")
    return p.name if new != s else None


HELP = re.compile(r"/\* media-site:start.*?media-site:end \*/\n", re.S)


def help_script():
    """In lang.js, which every page loads: a picture of an opened folder that is no longer at its old address (a page built
    without apply, an old copy of a page, the search box) is asked for once at the media site. Written from the config.
    Before that: one of several sizes of a picture (srcset, a light copy) that does not answer gives way to the one in src."""
    p = ROOT / "lang.js"
    if not p.exists():
        return
    import pdf_media
    sites = config()["sites"]
    used = {open_site()} | {e[0] for e in state().values()} | {e.get("site", 0) for e in pdf_media.load(pdf_media.SENT).values()}
    order = sorted((i for i in used if i < len(sites)), key=lambda i: not sites[i].get("open"))
    every = [sites[i]["base"] for i in order]
    tops = "|".join(re.escape(f.strip("/")).replace("/", r"\/") for f in config()["folders"])
    code = "/* media-site:start (written by scripts/media_site.py, do not edit by hand) */\n" + (
        "(function () {\n"
        f"  var B = {json.dumps(every)}, F = /^\\/({tops})\\/[^?#]+\\.({'|'.join(x[1:] for x in PICTURE)})$/i;\n"
        f"  window.ditomanMedia = {'B' if pdf_media.on() else '[]'};   // share.js and 404.html look for new PDFs there\n"
        "  function fix(t) {\n"
        "    if (!t || t.tagName !== \"IMG\") return false;\n"
        "    var n = +t.dataset.mn;\n"
        "    if (n && B[n] && t.src.indexOf(B[n - 1]) === 0) { t.dataset.mn = n + 1; t.src = B[n] + t.src.slice(B[n - 1].length); return true; }   // not on this media site: the next one\n"
        "    if (t.dataset.mf) return false;\n"
        "    var u = document.createElement(\"a\"), p = t.parentNode;\n"
        "    u.href = t.currentSrc || t.src;\n"
        "    if (t.src && u.href !== t.src) { one(t, p); return true; }\n"
        "    if (u.host !== location.host || !F.test(u.pathname)) return false;\n"
        "    t.dataset.mf = 1;\n"
        "    one(t, p);\n"
        "    t.dataset.mn = 1;\n"
        "    t.src = B[0] + u.pathname.slice(1);\n"
        "    return true;\n"
        "  }\n"
        "  function one(t, p) {\n"
        "    if (p && p.tagName === \"PICTURE\") p.querySelectorAll(\"source\").forEach(function (x) { x.remove(); });\n"
        "    t.removeAttribute(\"srcset\");\n"
        "  }\n"
        "  function all() { [].forEach.call(document.images, function (t) { if (t.complete && !t.naturalWidth && (t.currentSrc || t.src)) fix(t); }); }\n"
        "  document.addEventListener(\"error\", function (e) { if (fix(e.target)) e.stopImmediatePropagation(); }, true);\n"
        "  all();\n"
        "  document.addEventListener(\"DOMContentLoaded\", all);\n"
        "})();\n" if config()["on"] else "") + "/* media-site:end */\n"
    s = p.read_text(encoding="utf-8")
    new = code + HELP.sub("", s)
    if new != s:
        p.write_text(new, encoding="utf-8")


def tree(pages=None, back=False, write=True):
    """Every page, feed and list of the site root (or those given). -> names of the files that change"""
    if not back and not (config()["on"] and state()):
        return []
    if write and not back:
        help_script()
    files = [ROOT / n for n in pages] if pages else [*sorted(ROOT.glob("*.html")), *(ROOT / n for n in JSON_PAGES + FEEDS)]
    jobs = [(p, back, write) for p in files if p.exists()]
    if len(jobs) > 40 and (os.cpu_count() or 1) > 1:
        if not back:
            for r in state():
                good(r)      # hash the pictures once, before the pool forks
        with multiprocessing.get_context("fork").Pool(min(os.cpu_count(), 8)) as pool:
            done = pool.map(_one, jobs, chunksize=16)
    else:
        done = [_one(j) for j in jobs]
    return [n for n in done if n]


# ---------------------------------------------------------------- who still names a picture

def names():
    """Picture paths of this site that a page, script, style sheet, feed or a list fetched by a script asks for.
    Pictures of a fetched list count only while the page's script (_head) does not send them to the media site."""
    parts = []
    for p in [*ROOT.glob("*"), *ROOT.glob("guide/**/*"), *ROOT.glob("search-local/*"), *(ROOT / x for x in LISTS)]:
        if p.is_file() and p.suffix in (".html", ".js", ".css", ".xml", ".json", ".webmanifest", ".txt"):
            t = re.sub(r"<script data-media>.*?</script>", " ", p.read_text(encoding="utf-8", errors="ignore"), flags=re.S)
            for b in bases():
                t = re.sub(re.escape(b) + r"[^\s\"'()<>,?#\\]+", " ", t)
            if p.relative_to(ROOT).as_posix() in LISTS:
                here = list_map(p.relative_to(ROOT).as_posix())
                t = re.sub(r'"([^"\\\s]+)"', lambda m: " " if m.group(1) in here else m.group(0), t)
            parts.append(t)
    text = "\n".join(parts)
    tops = {r.split("/", 1)[0] for r in state()}
    found = set(re.findall(r"(?<![\w.:-])((?:%s)/[^\s\"'()<>,?#\\&]+)" % ("|".join(map(re.escape, tops)) or "(?!)"),
                           re.sub(r"https?://(?:www\.)?ditoman\.com/", " ", text)))
    return found | {small(x) for x in found}


def left_out(named=None):
    """Moved pictures whose old address may go: no page has named it for hold_days. A name that came back starts the
    days again (the state is saved by the caller's run)."""
    if not config()["on"] or not state():
        return set()
    named = names() if named is None else named
    today = datetime.datetime.now(datetime.timezone.utc).date()
    out, st, dirty = set(), state(), False
    for rel, e in st.items():
        if rel in off():
            if rel not in named:
                out.add(rel)
            continue
        if not e[2]:
            continue
        if rel in named or not good(rel):
            if e[2] != today.isoformat():
                e[2], dirty = today.isoformat(), True
        elif (today - datetime.date.fromisoformat(e[2])).days >= config()["hold_days"]:
            out.add(rel)
    if dirty:
        save(st)
    return out


# ---------------------------------------------------------------- giving pictures to the media site

def git(*a):
    return subprocess.run(["git", "-c", "core.quotepath=off", *a], cwd=ROOT, capture_output=True, text=True, check=True).stdout


def open_site():
    return next(i for i, s in enumerate(config()["sites"]) if s.get("open"))


def switch():
    """Open the next media site while the present one still has room (manager, 30 Dec 2026): from switch_mb on, new files go
    to the next site that answers. What is on a site stays there with its address. Files given but not yet copied count."""
    i, sites = open_site(), config()["sites"]
    held, limit = manifest(i), sites[i].get("switch_mb", 750)
    if not held:
        return
    waiting = sum((ROOT / r).stat().st_size for r, e in state().items() if e[0] == i and r not in held["files"] and (ROOT / r).is_file())
    if held["bytes"] + waiting < limit * 1e6:
        return
    for n in range(i + 1, len(sites)):
        if manifest(n) is not None:
            text = CONFIG.read_text(encoding="utf-8")
            new = json.loads(text)
            for k, s in enumerate(new["sites"]):
                s["open"] = k == n
            CONFIG.write_text(json.dumps(new, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
            config.cache_clear()
            help_script()
            print(f"::notice::media site {i + 1} holds {held['bytes'] / 1e6:.0f} MB: new files go to media site {n + 1} ({sites[n]['repo']}) from now on")
            return
    print(f"::warning::media site {i + 1} holds {held['bytes'] / 1e6:.0f} MB (switch at {limit}) and no next media site answers. "
          "New files stay on ditoman.com when it is full. Open the next one (coordination/MEDIA_SITE.md).")


def shown():
    """Pictures of social/ and editorial/ that a published file names, here or at the media site. The others (upload
    copies for Telegram and Instagram, share pictures no page uses) are not given to the media site: half of a report."""
    import pages_trim
    found = set(re.findall(r"(?:social|editorial)/[^\s\"'()<>,?#\\&]+", pages_trim.corpus(media=True)))
    return found | {small(x) for x in found}


def used():
    """Every picture any published file asks for, by whatever part of its path, here or at a media site, with the copies
    the posts pages make themselves (small)."""
    import pages_trim
    text = re.sub(r'https?://[^/\s"]+/(ditoman-media[^/]*/)?', " ", pages_trim.corpus(media=True))
    found = {x[2:] if x.startswith("./") else x.lstrip("/") for x in re.split(r'[\s"\'()<>,?#\\&=]+', text) if len(x) < 300 and x.lower().endswith(PICTURE)}
    found |= {small(x) for x in found}
    return found, lambda rel: any(rel[k:] in found for k in [0, *(i + 1 for i, c in enumerate(rel) if c == "/")])


def thumbs():
    """What posts.html and posts.en.html ask for: the thumbs of both lists after small()."""
    return {small(x["thumb"]) for f in ("telegram/feed.json", "telegram/feed-new.json") for x in json.loads((ROOT / f).read_text(encoding="utf-8")) if x.get("thumb")}


def unused(write=False):
    """A fresh list of the pictures on the media sites that nothing shows. Kept: whatever a page, script, feed or list of
    today asks for, or a page of the last days asked for at the media site, a Telegram post of the last 2 days, and files of the last 2 days."""
    import pages_trim
    _, asked = used()
    keep = pages_trim.recent_telegram() | set(git("log", f"--since={SETTLE_DAYS}.days", "--name-only", "--pretty=format:").splitlines())
    for back in range(1, 8):   # addresses that may be in a shared link or a search engine since the pictures moved
        c = git("rev-list", "-1", f"--before={back}.days", "HEAD").strip()
        if c:
            hits = subprocess.run(["git", "grep", "-ohE", r"ditoman-media(-[0-9]+)?/[^\"' ,)<>?&]+", c, "--", "*.html", "*.xml", "*.json", ":!scripts", ":!coordination"], cwd=ROOT, capture_output=True, text=True).stdout
            hits = re.sub(r"(?m)^ditoman-media[^/]*/", "", hits).splitlines()
            lists = {r for r in hits if r.startswith("social/") and r.endswith(("/tg.jpg", "/tg.png"))}   # only in the lists _head writes
            keep |= set(hits) - lists
    held = [(manifest(i) or {}).get("files", {}) for i in range(len(config()["sites"]))]
    files = [r for r, e in state().items() if r not in off() and r in held[e[0]] and r not in keep and not asked(r)]
    both = thumbs() & (set(files) | off())
    size = sum((ROOT / r).stat().st_size for r in files)
    print(f"media site: {len(files)} pictures nothing shows, {size / 1e6:.1f} MB; asked for by the posts pages: {len(thumbs())}, in both: {len(both)}")
    if both:
        sys.exit(f"::error::the posts pages ask for {sorted(both)[:5]}: no list written")
    if any(not (ROOT / r).is_file() for r in files):
        sys.exit("::error::a picture is not in this repository, so it could not come back: no list written")
    if write:
        save_off(off() | set(files))
    return files


def plan():
    switch()
    if off():   # shown again somewhere: back to the media site
        asked = used()[1]
        back = {r for r in off() if asked(r)}
        if back:
            save_off(off() - back)
            print(f"media site: {len(back)} pictures are shown again and come back: {sorted(back)[:5]}")
    from media_slim import published_filter
    asked = shown()
    test, st, n = published_filter((ROOT / "_config.yml").read_text(encoding="utf-8")), dict(state()), 0
    folders = tuple(f.rstrip("/") + "/" for f in config()["folders"])
    for rel in git("ls-files", "-z").split("\0"):
        if rel and folders and rel.startswith(folders) and rel.lower().endswith(PICTURE) and not rel.startswith(NEVER) \
                and rel not in st and (rel in asked or not rel.startswith(("social/", "editorial/"))) and test(rel) and re.fullmatch(r"[\w./@+~-]+", rel) and (ROOT / rel).is_file():
            # the sizes of one cover stay together: posts.html makes the address of the 400 px one from that of the 800 px one
            mate = next((st[x] for x in (re.sub(r"/16x9-\d+\.", f"/16x9-{w}.", rel) for w in (800, 400)) if x != rel and x in st), None)
            st[rel] = [mate[0] if mate else open_site(), "", ""]
            n += 1
    if n:
        save(st)
    print(f"media site: {n} pictures given to the media site, {len(st)} in all, {sum(1 for e in st.values() if e[2])} moved")


def get(url, method="GET"):
    req = urllib.request.Request(url, method=method, headers={"User-Agent": "media-check"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.status, r.headers, r.read() if method == "GET" else b""


def manifest(i):
    """What the media site says it holds, or None while it does not answer."""
    try:
        return json.loads(get(config()["sites"][i]["base"] + "manifest.json?" + datetime.datetime.now().strftime("%H%M%S"))[2])
    except Exception as exc:
        print(f"media site {i + 1}: no answer ({type(exc).__name__}: {exc})")
        return None


WHY = collections.Counter()   # why pictures did not answer, for the log: a limit (429), a time-out, a wrong size ...
THREADS = 8                   # at a time; the media host is asked politely
SILENT = []                   # pictures that did not answer after every pause; past 60 the rest are not asked at all


def answers(rel, tries=4):
    """The picture answers at its media address with the size of the file here. A refusal because of too many questions
    (429, 403, 5xx) or a lost connection says nothing about the picture: it is asked again after a pause."""
    if len(SILENT) > 60:
        return False
    e = state()[rel]
    url = config()["sites"][e[0]]["base"] + urllib.parse.quote(rel)
    for n in range(tries):
        wait = 3 * 3 ** n
        try:
            s, h, _ = get(url, "HEAD")
            if s == 200 and int(h.get("Content-Length", -1)) == (ROOT / rel).stat().st_size and h.get("Content-Type", "").startswith("image/"):
                return True
            why = f"answer {s}, {h.get('Content-Length')} bytes, {h.get('Content-Type')}"
            wait = 3
        except urllib.error.HTTPError as exc:
            why = f"HTTP {exc.code}"
            if exc.code == 404:
                WHY[why] += 1
                return False
            if (exc.headers.get("Retry-After") or "").isdigit():
                wait = min(60, int(exc.headers["Retry-After"]))
        except Exception as exc:
            why = f"{type(exc).__name__}: {exc}"[:90]
        WHY[why] += 1
        if n < tries - 1:
            time.sleep(wait)
    SILENT.append(rel)
    return False


def why():
    if WHY:
        print("media site: answers other than the picture: " + "; ".join(f"{k} ({v})" for k, v in WHY.most_common(6)))
        WHY.clear()
    SILENT.clear()


def move(limit_mb=None):
    from concurrent.futures import ThreadPoolExecutor
    if not config()["on"]:
        print("media site: off (data/media-site.json)")
        return
    if git("rev-parse", "--is-shallow-repository").strip() == "true":
        sys.exit("media site: needs the git history (fetch-depth: 0) to keep new pictures on the main site")
    fresh = set(git("log", f"--since={SETTLE_DAYS}.days", "--name-only", "--pretty=format:").splitlines())
    held = [(manifest(i) or {}).get("files", {}) for i in range(len(config()["sites"]))]
    st, todo, size = dict(state()), [], 0
    from media_slim import published_filter   # a picture that is off the main site already does not come back for 14 days
    on_site = published_filter((ROOT / "_config.yml").read_text(encoding="utf-8"))
    for rel, e in sorted(st.items(), key=lambda x: x[0]):
        p = ROOT / rel
        if rel in fresh or rel in off() or not p.exists() or (not e[2] and not on_site(rel)):
            continue
        now = blob(p)
        if e[2] and e[1] == now or held[e[0]].get(rel) != now:
            continue
        size += p.stat().st_size
        if limit_mb and size > limit_mb * 1e6:
            break
        todo.append((rel, now))
    with ThreadPoolExecutor(THREADS) as ex:
        ok = list(ex.map(lambda x: answers(x[0]), todo))
    why()
    bad = [r for (r, _), k in zip(todo, ok) if not k]
    if todo and len(bad) > max(5, len(todo) // 50):
        sys.exit(f"media site: {len(bad)} of {len(todo)} pictures do not answer; nothing moved. First: {bad[:5]}")
    today, moved = datetime.datetime.now(datetime.timezone.utc).date().isoformat(), 0
    for (rel, now), k in zip(todo, ok):
        if k:
            st[rel], moved = [st[rel][0], now, today], moved + (ROOT / rel).stat().st_size
    if moved:
        save(st)
    print(f"media site: {len(todo) - len(bad)} pictures ({moved / 1e6:.1f} MB) answer there and move now; {len(bad)} did not answer {bad[:5]}")


def check():
    """After apply: no page names the old address of a moved picture; every address comes back."""
    named = names()
    left = [r for r in state() if good(r) and r in named]
    print(f"media site: {sum(1 for r in state() if good(r))} pictures served from the media site; {len(left)} still named here: {left[:10]}")
    return left


def live(sample=None, heal=False):
    """Every moved picture is in its media site's manifest with the content the pages expect (one question for all), and
    answers at its address: all of them, or n a day in turn (GitHub limits how many questions one machine may ask).
    heal: one that does not goes back to its address on ditoman.com. When a whole media site is silent nothing is
    changed: that is an outage, and the pages ask the old address themselves (_head)."""
    from concurrent.futures import ThreadPoolExecutor
    rels = sorted(r for r in state() if good(r))
    held = {i: (manifest(i) or {}).get("files") for i in {state()[r][0] for r in rels}}
    if any(h is None for h in held.values()):
        print("::error::A media site does not give its manifest. Nothing was changed.")
        return rels
    gone = [r for r in rels if held[state()[r][0]].get(r) != state()[r][1]]
    ask = [r for r in rels if r not in set(gone)]
    if sample and len(ask) > sample:
        step = -(-len(ask) // sample)
        ask = ask[datetime.datetime.now(datetime.timezone.utc).date().toordinal() % step::step]
    with ThreadPoolExecutor(THREADS) as ex:
        silent = [r for r, k in zip(ask, ex.map(answers, ask)) if not k]
    why()
    bad = gone + silent
    print(f"media site: {len(rels)} moved, {len(gone)} not in the manifest as expected; {len(ask)} asked, {len(silent)} do not answer {bad[:10]}")
    if heal and bad:
        if len(gone) > len(rels) // 2 or len(silent) > len(ask) // 2:
            print(f"::error::The media site is silent ({len(gone)} of {len(rels)} not in the manifest, {len(silent)} of {len(ask)} no answer). Nothing was changed.")
            return bad
        st = dict(state())
        for r in bad:
            st[r] = [st[r][0], "", ""]
        save(st)
        print(f"::warning::{len(bad)} pictures did not answer on the media site and are served from ditoman.com again: {bad[:5]}")
        return []
    return bad


def report():
    """Lines for the nightly run summary: size and growth of each media site, with its own warning."""
    lines = []
    for i, s in enumerate(config()["sites"]):
        m = manifest(i) if config()["on"] else None
        if not m:
            lines.append(f"- Media site {i + 1} ({s['repo']}): no data yet.")
            continue
        h = sorted(m.get("history", {}).items())
        grow = f", {(m['bytes'] - h[-2][1]) / 1e6:+.1f} MB since {h[-2][0]}" if len(h) > 1 else ""
        lines.append(f"- Media site {i + 1} ({s['repo']}): {m['bytes'] / 1e6:.0f} MB in {len(m['files'])} files, {sum(r.startswith('pdf/') for r in m['files'])} of them PDFs{grow}.")
        if m["bytes"] > s["warn_mb"] * 1e6 and s.get("open"):
            msg = f"Media site {i + 1} is {m['bytes'] / 1e6:.0f} MB, over {s['warn_mb']} MB: open the next one (coordination/MEDIA_SITE.md)."
            print(f"::warning::{msg}")
            lines.append(f"- WARNING: {msg}")
    return lines


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    cmd, pages = (args[0] if args else ""), args[1:]
    if cmd == "plan":
        plan()
    elif cmd == "move":
        move(float(pages[0]) if pages and "--limit-mb" in sys.argv else None)
    elif cmd in ("apply", "restore"):
        done = tree(pages or None, back=cmd == "restore")
        print(f"media site: {len(done)} files {'point to the media site' if cmd == 'apply' else 'name the repository paths again'}")
    elif cmd == "check":
        sys.exit(1 if check() else 0)
    elif cmd == "live":
        sys.exit(1 if live(int(pages[0]) if pages else None, "--heal" in sys.argv) else 0)
    elif cmd == "unused":   # --write: take them off the media site; --undo: all of them back
        save_off([]) if "--undo" in sys.argv else unused("--write" in sys.argv)
    elif cmd == "report":
        print("\n".join(report()))
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    sys.path.insert(0, str(ROOT / "scripts"))
    main()
