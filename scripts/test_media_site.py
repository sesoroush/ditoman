#!/usr/bin/env python3
"""Rules of the media site (scripts/media_site.py), in a throw-away repository with a small local media server.
   python3 scripts/test_media_site.py"""
import datetime, functools, http.server, json, os, pathlib, subprocess, sys, tempfile, threading, time

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import media_site as m  # noqa: E402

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

import pages_trim  # noqa: E402  (its corpus() says whether any published text names a picture)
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
put(*PICS); m.move(); assert moved() == set(PICS)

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

# a picture no page ever named gets no 14 days; one that a page named while it waited does, also when the page dropped it
extra = ["photos/c/never.webp", "photos/c/once.webp", "photos/c/list.webp", "photos/c/post.webp"]
for x in extra: (root / x).parent.mkdir(parents=True, exist_ok=True); (root / x).write_bytes(x.encode() * 9)
(root / "y.html").write_text('<img src="photos/c/once.webp">'); (root / "data/more.json").write_text('["photos/c/list.webp"]'); (root / "telegram/x.md").write_text("image: photos/c/post.webp\n\nx")
sh("add", "-A"); sh("commit", "-qm", "c", when="2026-01-01T00:00:00Z"); m.plan(); m.left_out()
assert m.state()[extra[1]][1:] == [m.NAMED, ""] and m.state()[extra[0]][1:] == ["", ""]
(root / "y.html").unlink(); put(*PICS, *extra); m.move()
assert [m.state()[x][2] for x in extra] == [day(14), day(0), day(0), day(0)] and extra[0] in m.left_out() and not set(extra[1:]) & m.left_out()
(root / "y.html").write_text('<img src="photos/c/never.webp">'); assert extra[0] not in m.left_out() and m.state()[extra[0]][2] == day(0)
(root / "y.html").unlink(); (root / "data/more.json").unlink(); (root / "telegram/x.md").unlink()
for x in extra: (root / x).unlink(); (web / x).unlink()
sh("add", "-A"); sh("commit", "-qm", "d", when="2026-01-01T00:00:00Z"); put(*PICS); m.save({k: v for k, v in m.state().items() if k in PICS})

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
print("media site: all rules hold")
