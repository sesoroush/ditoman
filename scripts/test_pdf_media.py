"""Rules of scripts/pdf_media.py, on a small copy, without a network.   python3 scripts/test_pdf_media.py"""
import datetime
import json
import pathlib
import sys
import tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import media_site
import pdf_media as P

root = pathlib.Path(tempfile.mkdtemp())
(root / "pdf").mkdir(); (root / "data").mkdir()
for n in ("old", "new", "late", "quiet"):
    (root / "pdf" / f"{n}.pdf").write_bytes(b"%PDF-" + n.encode() * 300)
P.ROOT, P.CURRENT, P.SENT = root, root / "data/pdf-current.json", root / "data/pdf-sent.json"
B, B2 = "https://m.example/one/", "https://m.example/two/"
conf = {"on": True, "hold_days": 3, "sites": [{"base": B, "old_bases": [], "repo": "x/one", "open": True}]}
media_site.config = lambda: conf
there = {(0, "new")}
P.opens = lambda s, i, **k: (i, s) in there
D = "https://ditoman.com/pdf/"
post = f"[📄 نسخه PDF]({D}new.pdf?utm_source=telegram&utm_medium=channel)\n[page](https://ditoman.com/new.html)\n{D}new.pdf\n**{D}late.pdf**"

# before the day it begins nothing changes
u = {}; assert P.links(post, u) == post and not u and P.leaving("") == []
P.CURRENT.write_text(json.dumps({"pdfs": ["old"]}))

# a PDF of before: never touched, whatever the media site says
there.add((0, "old")); t = f"[x]({D}old.pdf?a=1) {D}old.pdf"; assert P.links(t, u) == t and not u
# a new PDF that opens there: the media address behind the same words; page links and typed text stay
out = P.links(post, u)
assert f"[📄 نسخه PDF]({B}pdf/new.pdf)" in out and "[page](https://ditoman.com/new.html)" in out
assert f"[{D}new.pdf]({B}pdf/new.pdf)" in out and u == {"new": "media 0", "late": "main"}, (out, u)
# one that does not open: exactly as written
u = {}; t = f"[x]({D}late.pdf?utm_source=telegram) {D}late.pdf"; assert P.links(t, u) == t and u == {"late": "main"}
# a media address typed by hand is checked too
u = {}; assert P.links(f"[x]({B}pdf/late.pdf)", u) == f"[x]({D}late.pdf)" and u == {"late": "main"}
assert P.links(f"[x]({B}pdf/new.pdf)") == f"[x]({B}pdf/new.pdf)"

# the copy on ditoman.com leaves only after a post with the media address, hold_days, and while the media site lists it
P.record(["new media 0", "late main", ""]); P.held = lambda i: {"new", "late", "quiet"}
assert P.leaving("") == []
old = (datetime.datetime.now(datetime.timezone.utc).date() - datetime.timedelta(3)).isoformat()
s = P.load(P.SENT); s["new"]["media"] = s["late"]["main"] = old; P.SENT.write_text(json.dumps(s))
assert P.leaving("") == ["pdf/new.pdf"]
assert P.leaving('<a href="pdf/new.pdf">') == [] and P.leaving('<a href="pdf/brand-new.pdf">') == ["pdf/new.pdf"]
P.held = lambda i: set(); assert P.leaving("") == []
P.held = lambda i: {"new", "late", "quiet"}
# announced with the ditoman.com address once: stays for good, also after a second post with the media address
P.record(["late media 0"]); assert P.leaving("") == ["pdf/new.pdf"]
# after it has left, an edit of the post keeps the media address even when the site is silent for a moment
there.clear(); assert P.links(f"[x]({D}new.pdf)") == f"[x]({B}pdf/new.pdf)"
# the posts page asks where the post was sent to
assert P.feed(f"[x]({D}new.pdf?u=1) [y]({D}late.pdf) [z]({D}old.pdf)") == f"[x]({B}pdf/new.pdf) [y]({D}late.pdf) [z]({D}old.pdf)"
# a second media site opens: a PDF of the first keeps its address, a new one goes to the second
conf["sites"][0]["open"] = False; conf["sites"].append({"base": B2, "old_bases": [], "repo": "x/two", "open": True})
there |= {(0, "new"), (1, "quiet")}
u = {}; assert P.links(f"[x]({D}new.pdf) [y]({D}quiet.pdf)", u) == f"[x]({B}pdf/new.pdf) [y]({B2}pdf/quiet.pdf)" and u["quiet"] == "media 1"
# only the PDFs switched off: back to ditoman.com, whatever was sent
conf["pdfs"] = False; assert P.leaving("") == [] and P.links(f"[x]({D}new.pdf)") == f"[x]({D}new.pdf)" and P.links(f"[x]({B}pdf/new.pdf)") == f"[x]({D}new.pdf)"
conf["pdfs"] = True; assert P.leaving("") == ["pdf/new.pdf"]
# switched off: every new PDF is on ditoman.com again
conf["on"] = False; assert P.leaving("") == [] and P.links(f"[x]({D}quiet.pdf)") == f"[x]({D}quiet.pdf)"
print("new PDFs: all rules hold")
