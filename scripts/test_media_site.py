#!/usr/bin/env python3
"""Rules of the media site (scripts/media_site.py), in a throw-away repository with a small local media server.
   python3 scripts/test_media_site.py"""
import datetime, functools, http.server, json, os, pathlib, re, subprocess, sys, tempfile, threading, time

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import media_site as m  # noqa: E402
import pages_trim  # noqa: E402

tmp = pathlib.Path(tempfile.mkdtemp())
root, web = tmp / "main", tmp / "web"
for d in ("data", "scripts", "social/a", "photos/b", "telegram"):
    (root / d).mkdir(parents=True)
web.mkdir()


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass


srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(web)))
threading.Thread(target=srv.serve_forever, daemon=True).start()
os.environ["no_proxy"] = "127.0.0.1"
BASE = f"http://127.0.0.1:{srv.server_port}/"
time.sleep = lambda s: None

pages_trim.ROOT = root
m.ROOT, m.CONFIG, m.STATE = root, root / "data/media-site.json", root / "scripts/media-state.json"
PICS = ["social/a/card.webp", "social/a/post.webp", "photos/b/photo-800.webp"]
for i, r in enumerate(PICS):
    (root / r).write_bytes(b"picture %d" % i * 9)
m.CONFIG.write_text(json.dumps({"on": True, "hold_days": 14, "folders": ["social", "photos"],
                                "sites": [{"base": BASE, "repo": "x", "warn_mb": 800, "open": True}]}))
(root / "_config.yml").write_text('exclude:\n  - "scripts"\n')
page = ('<html><head><meta charset="utf-8" /><meta property="og:image" content="https://ditoman.com/social/a/card.webp" />'
        '<script type="application/ld+json">{"image": "https://ditoman.com/social/a/card.webp"}</script></head><body>'
        '<img src="social/a/card.webp" srcset="photos/b/photo-800.webp 800w, social/a/card.webp 900w" />'
        '<a href="https://ditoman.com/x.html">social/a/none.webp</a><script>fetch("telegram/feed.json")</script></body></html>')
(root / "x.html").write_text(page)
feed = '<item><enclosure url="https://ditoman.com/social/a/card.webp" /></item>'
(root / "feed.xml").write_text(feed)
(root / "search-index.json").write_text('[{"i": "social/a/card.webp"}]')
(root / "telegram/feed.json").write_text('[{"thumb":"social/a/post.webp"}]')


def sh(*a, when=None):
    env = {**os.environ, **({"GIT_COMMITTER_DATE": when, "GIT_AUTHOR_DATE": when} if when else {})}
    subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", *a], cwd=root, check=True, env=env, capture_output=True)


def put(*rels):
    for r in rels:
        (web / r).parent.mkdir(parents=True, exist_ok=True)
        (web / r).write_bytes((root / r).read_bytes())
    files = {p.relative_to(web).as_posix(): m.blob(p) for p in web.rglob("*.webp")}
    (web / "manifest.json").write_text(json.dumps({"files": files, "bytes": 1, "history": {}}))


def moved():
    return {r for r in PICS if m.good(r)}


sh("init", "-q"); sh("add", "-A"); sh("commit", "-qm", "1", when="2026-01-01T00:00:00Z")
m.plan()
assert set(m.state()) == set(PICS)
m.move(); assert not moved(), "nothing moves before the media site has it"
put(PICS[0], PICS[1])
m.move(); assert moved() == set(PICS[:2]), "only what answers there moves"
cfg = (root / "_config.yml").read_text(); (root / "_config.yml").write_text(cfg + f'  - "{PICS[2]}"\n')
put(*PICS); m.move(); assert moved() == set(PICS[:2]), "a picture that is off the main site stays as it is"
(root / "_config.yml").write_text(cfg); m.move(); assert moved() == set(PICS)

m.tree()
new = (root / "x.html").read_text()
assert 'content="https://ditoman.com/social' not in new and f'src="{BASE}social/a/card.webp"' in new and f"{BASE}photos/b/photo-800.webp 800w" in new
assert "social/a/none.webp" in new and '"social/a/post.webp":"' in new, "post.webp of the feed is asked for as card.webp"
assert (root / "feed.xml").read_text() == feed.replace(m.SITE, BASE)
assert m.served(new) == new, "twice changes nothing"
# the main picture gets its shape in the tag, so the page does not jump; only when it has no size of its own
real = root / "social/a/hero.png"; real.write_bytes(b"\x89PNG\r\n\x1a\n" + b"\0" * 8 + (1254).to_bytes(4, "big") + (836).to_bytes(4, "big"))
m.save({**m.state(), "social/a/hero.png": [0, m.blob(real), "2026-01-01"]})
hero = '<meta charset="utf-8" /><div class="hero-image"><img lang="fa" src="social/a/hero.png" srcset="social/a/hero.png 9w" alt="x"></div>'
assert ' data-room style="aspect-ratio:auto 1254/836" lang="fa" src="' + BASE in m.served(hero) and m.local(m.served(hero)) == hero
sized = hero.replace("<img ", '<img width="5" height="5" '); assert "data-room" not in m.served(sized) and m.local(m.served(sized)) == sized
real.unlink(); m.save({k: v for k, v in m.state().items() if k in PICS})
assert m.local(new) == page and m.local((root / "feed.xml").read_text(), "feed.xml") == feed
assert not m.check()

# the old address: published for 14 days after the last use, and as long as something names it
day = lambda n: (datetime.datetime.now(datetime.timezone.utc).date() - datetime.timedelta(days=n)).isoformat()
def age(n):
    st = m.state()
    for e in st.values(): e[2] = day(n)
    m.save(st)
age(13); assert not m.left_out()
age(14); assert m.left_out() == set(PICS)
(root / "y.html").write_text('<img src="photos/b/photo-800.webp">')
age(20); assert m.left_out() == set(PICS[:2]) and m.state()[PICS[2]][2] == day(0), "named again: the days start again"
(root / "y.html").unlink(); assert PICS[2] not in m.left_out()

# lang.js asks the media site for a picture that is gone from its old address; written from the config, once
(root / "lang.js").write_text("rest"); m.tree(); js = (root / "lang.js").read_text(); m.tree()
assert (root / "lang.js").read_text() == js and js.endswith("rest") and BASE in js and "(social|photos)" in js
(root / "lang.js").unlink()

# posts.html shows card.webp for the post.webp the feed names: the old address of the card is still asked for
(root / "telegram/feed.json").write_text('[{"thumb":"social/n/post.webp"}]'); assert "social/n/card.webp" in m.names()
(root / "telegram/feed.json").write_text('[{"thumb":"social/a/post.webp"}]')

# a changed file is served from here until the media site has it
age(20); (root / PICS[0]).write_bytes(b"new cover"); m.good.cache_clear(); m.list_map.cache_clear()
assert PICS[0] not in moved() and PICS[0] not in m.left_out() and 'src="social/a/card.webp"' in m.served(new)
sh("add", "-A"); sh("commit", "-qm", "2"); put(PICS[0]); m.move()
assert PICS[0] not in moved(), "changed today: stays on the main site for two days"
sh("commit", "-q", "--amend", "--no-edit", "--date=2026-01-02T00:00:00Z", when="2026-01-02T00:00:00Z"); m.move(); assert PICS[0] in moved()

# a refusal (too many questions) is asked again; a site that only refuses changes nothing
class Busy(Quiet):
    left = 0
    def do_HEAD(self):
        if Busy.left > 0:
            Busy.left -= 1
            self.send_response(429); self.send_header("Content-Length", "0"); self.end_headers()
        else: super().do_HEAD()
srv.RequestHandlerClass = functools.partial(Busy, directory=str(web))
Busy.left = 3; assert m.live(heal=True) == [] and moved() == set(PICS), "a short refusal moves nothing back"
Busy.left = 999; assert len(m.live(heal=True)) == 3 and moved() == set(PICS); Busy.left = 0
# the manifest names other content than the pages expect: that picture goes back
keep = (web / "manifest.json").read_text(); bad = json.loads(keep); bad["files"][PICS[1]] = "0" * 16
(web / "manifest.json").write_text(json.dumps(bad)); assert m.live(1, heal=True) == [] and moved() == {PICS[0], PICS[2]}
(web / "manifest.json").write_text(keep); m.move(); assert moved() == set(PICS)
(web / "manifest.json").rename(web / "m"); assert len(m.live(heal=True)) == 3 and moved() == set(PICS); (web / "m").rename(web / "manifest.json")

# a picture that stops answering goes back; a silent media site changes nothing
(web / PICS[2]).unlink(); assert m.live(heal=True) == [] and moved() == set(PICS[:2])
for r in PICS[:2]: (web / r).unlink()
assert len(m.live(heal=True)) == 2 and moved() == set(PICS[:2])
c = json.loads(m.CONFIG.read_text()); c["on"] = False; m.CONFIG.write_text(json.dumps(c)); m.config.cache_clear(); m.good.cache_clear()
m.tree(back=True); assert (root / "x.html").read_text() == page and m.served(page) == page

# the next media site opens by itself before the present one is full, and only when it answers; nothing moves house
c["on"] = True; web2 = pathlib.Path(tempfile.mkdtemp()); two = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(web2)))
threading.Thread(target=two.serve_forever, daemon=True).start(); BASE2 = f"http://127.0.0.1:{two.server_port}/"
c["sites"].append({"base": BASE2, "old_bases": [], "repo": "x/two", "warn_mb": 800, "open": False}); c["sites"][0]["switch_mb"] = 700
def conf():
    m.CONFIG.write_text(json.dumps(c)); m.config.cache_clear(); m.good.cache_clear()
def size(mb):
    k = json.loads((web / "manifest.json").read_text()); k["bytes"] = mb * 1e6; (web / "manifest.json").write_text(json.dumps(k))
(root / "lang.js").write_text("rest"); before = m.STATE.read_text()
conf(); size(690); m.switch(); assert m.open_site() == 0, "there is room"
size(705); m.switch(); assert m.open_site() == 0, "the next one does not answer yet"
(web2 / "manifest.json").write_text('{"files":{},"bytes":0}'); m.switch(); assert m.open_site() == 1
js = (root / "lang.js").read_text(); assert js.index(BASE2) < js.index(BASE), "both are asked, the open one first"
assert m.STATE.read_text() == before
(root / "social/new").mkdir(); (root / "social/new/card.webp").write_bytes(b"new"); (root / "social/new/tg.jpg").write_bytes(b"upload"); (root / "z.html").write_text('<img src="social/new/card.webp">'); sh("add", "-A"); m.plan()
assert "social/new/tg.jpg" not in m.state(), "a picture no page shows takes no room"
(root / "z2.html").write_text(f'<img src="{BASE2}social/new/tg.jpg">'); m.plan(); assert "social/new/tg.jpg" in m.state(), "a page already asks for it there"
assert m.state()["social/new/card.webp"][0] == 1 and m.state()[PICS[0]][0] == 0
m.switch(); assert m.open_site() == 1

# the JPEG made for the Telegram upload is published only while a page shows it, however new it is (2 Jan 2027)
assert "social/new/tg.jpg" not in pages_trim.upload_copies(), "a page shows it from the media site"
(root / "z2.html").write_text('<script data-media>L={"social/new/tg.jpg":"x"}</script>')
feed_was = (root / "telegram/feed.json").read_text() if (root / "telegram/feed.json").exists() else None
(root / "telegram").mkdir(exist_ok=True); (root / "telegram/feed.json").write_text('[{"image":"social/new/tg.jpg"}]')
assert pages_trim.upload_copies() == {"social/new/tg.jpg"}, "the two records are no use"
(root / "z2.html").write_text('<img src="social/new/tg.jpg">'); assert not pages_trim.upload_copies(), "a page shows it"
(root / "z2.html").write_text(f'<img src="{BASE2}social/new/tg.jpg">')
(root / "telegram/feed.json").unlink() if feed_was is None else (root / "telegram/feed.json").write_text(feed_was)

# a list names the 800 px picture, the posts page asks for the 400 px one: both are needed (manager, 30 Dec 2026)
(root / "editorial/_desk-x").mkdir(parents=True); c["folders"].append("editorial"); conf()
(root / "_config.yml").write_text('include:\n  - "editorial/_desk-x"\n' + (root / "_config.yml").read_text())
for w in (400, 800, 1600): (root / f"editorial/_desk-x/16x9-{w}.webp").write_bytes(b"%d" % w)
(root / "telegram/feed.json").write_text('[{"thumb":"editorial/_desk-x/16x9-800.webp","image":"social/new/post.webp"}]'); sh("add", "-A")
WANT = {f"editorial/_desk-x/16x9-{w}.webp" for w in (400, 800)}
assert WANT <= m.shown() and "editorial/_desk-x/16x9-1600.webp" not in m.shown() and "social/new/card.webp" in m.shown()
m.plan(); assert WANT <= m.names() and WANT <= set(m.state()) and "editorial/_desk-x/16x9-1600.webp" not in m.state()
st = m.state()
for r in WANT: st[r][1:] = [m.blob(root / r), day(0)]
st["editorial/_desk-x/16x9-400.webp"][1:] = ["", ""]; m.save(st); m.good.cache_clear(); m.list_map.cache_clear()
assert m.list_map("telegram/feed.json") == {}, "not sent to the media site while the size the page asks for is not there"

# pictures nothing shows leave the media site, never one the posts pages ask for; and each of them can come back
st = m.state()
(root / "social/new/en.webp").write_bytes(b"en"); (root / "editorial/_desk-x/16x9-1600.webp").write_bytes(b"1600")
for r in ("social/new/en.webp", "editorial/_desk-x/16x9-1600.webp", *WANT): st[r] = [0, m.blob(root / r), day(0)]
m.save(st); m.good.cache_clear(); m.list_map.cache_clear()
(root / "telegram/feed-new.json").write_text("[]"); (root / "z2.html").unlink(); sh("add", "-A"); sh("commit", "-qm", "3", when="2026-01-03T00:00:00Z")
k = json.loads((web / "manifest.json").read_text()); k["files"].update({r: "x" for r in st}); (web / "manifest.json").write_text(json.dumps(k))
m.unused(True); OFF = {"social/new/en.webp", "editorial/_desk-x/16x9-1600.webp"}
assert OFF <= m.off() and not (m.off() & (WANT | m.thumbs() | {PICS[0], PICS[2]})), sorted(m.off())
assert all(m.good(r) is None for r in OFF) and OFF <= m.left_out(), "not back on ditoman.com either"
real_thumbs, m.thumbs = m.thumbs, lambda: {"social/new/en.webp"}
try: m.unused(True); raise AssertionError("a picture of the posts pages in the list has to stop it")
except SystemExit as e: assert "posts pages" in str(e)
m.thumbs = real_thumbs
(root / "z3.html").write_text('<img src="social/new/en.webp">'); m.plan(); assert "social/new/en.webp" not in m.off() and "editorial/_desk-x/16x9-1600.webp" in m.off()
m.save_off([]); assert not m.off() and m.good("editorial/_desk-x/16x9-1600.webp"), "all back"

# the two sizes never come from two media sites
st = m.state(); (root / "editorial/new").mkdir()
for w in (400, 800): (root / f"editorial/new/16x9-{w}.webp").write_bytes(b"%d" % w)
E8, E4 = "editorial/new/16x9-800.webp", "editorial/new/16x9-400.webp"
(root / "telegram/feed.json").write_text(json.dumps([{"thumb": E8}])); sh("add", "-A"); assert m.open_site() == 1
m.save({**st, E8: [0, m.blob(root / E8), day(0)]}); m.good.cache_clear(); m.plan(); assert m.state()[E4][0] == 0, "goes where its other size is"
m.save({**st, E8: [0, m.blob(root / E8), day(0)], E4: [1, m.blob(root / E4), day(0)]}); m.good.cache_clear(); m.list_map.cache_clear()
assert m.list_map("telegram/feed.json") == {}, "on two sites: the page asks here"
m.save({**st, E8: [1, m.blob(root / E8), day(0)], E4: [1, m.blob(root / E4), day(0)]}); m.good.cache_clear(); m.list_map.cache_clear()
assert m.list_map("telegram/feed.json") == {E8: BASE2 + E8}

# the real pages: small() of the posts pages, run as it is over every picture the feeds name, gives what small() here says;
# and no other page script changes a picture's name. A new one makes this test fail: teach media_site.small() the same step
REAL = pathlib.Path(__file__).resolve().parent.parent
CHANGES = re.compile(r"\.replace\([^\n]{0,160}?(?:webp|jpe?g|png|avif)|\+\s*[\"'`][^\"'`\n]{0,60}\.(?:webp|jpe?g|png|avif)|`[^`\n]*\$\{[^`\n]*\.(?:webp|jpe?g|png|avif)")
makers = set()
for p in [*REAL.glob("*.html"), *REAL.glob("*.js"), *REAL.glob("guide/**/*.html")]:
    t = p.read_text(encoding="utf-8", errors="ignore")
    if p.suffix == ".html":
        t = "\n".join(re.findall(r"<script(?![^>]*json)[^>]*>(.*?)</script>", t, re.S))
    if CHANGES.search(t): makers.add(p.name)
assert makers == {"posts.html", "posts.en.html", "join-bar.js"}, f"these scripts make picture addresses: {sorted(makers)}"
thumbs = sorted({x["thumb"] for f in ("feed.json", "feed-new.json") for x in json.loads((REAL / "telegram" / f).read_text(encoding="utf-8")) if x.get("thumb")}
                | {"social/x/post.webp", "social/x/1-cover.webp", "social/x/ig1.webp", "editorial/x/16x9-800.webp", "editorial/_desk-x/16x9-800.webp"})
for page_name in ("posts.html", "posts.en.html"):
    code = re.search(r"function small\(u\) \{.*?\n", (REAL / page_name).read_text(encoding="utf-8")).group(0)
    out = json.loads(subprocess.run(["node", "-e", code + ";console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(small)))"],
                                    input=json.dumps(thumbs), capture_output=True, text=True, check=True).stdout)
    assert [re.sub(r"^https://[^/]+/ditoman-media(-\d+)?/", "", x) for x in out] == [m.small(x) for x in thumbs], page_name
print(f"posts pages: {len(thumbs)} pictures of the feeds, each asked for as media_site.small() says")
print("media site: all rules hold")
