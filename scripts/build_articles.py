"""Report pages in the Persian Obsidian look (proposal, branch and preview only).

    python3 scripts/build_articles.py [how many of the newest reports, default 30]

Each report keeps its own text, numbers, sources and address. The script only changes the frame around it:
the menu, a text-free editorial photo with its full credit (when one exists in data/photos.json; otherwise the
designed cover stays), a date line, related reports and the shared footer, plus one style block.
It always starts from the untouched page on the menu-v2 branch, so it can be run again and again.
"""
import html
import re
import subprocess
import sys

import build_front as F

ROOT = F.ROOT
t, esc, keep = F.t, F.esc, F.keep

ART = """
/* ---------- report page ---------- */
body[data-fp="o"] { --bg: #F5EBE1; --text: #090909; --muted: #5c5248; --yellow: #FFD000; }
body[data-fp="o"] main { --mint: #192B78; }
body[data-fp="o"][data-fp][data-fp][data-fp] header .container.nav { max-width: 1180px; }
@media (min-width: 961px) {
  body[data-fp="o"][data-fp][data-fp][data-fp] header .container.nav { display: grid !important; grid-template-columns: 1fr auto 1fr; grid-template-areas: "side brand tools" "links links links"; align-items: center; column-gap: 16px; row-gap: 0; padding: 0 !important; }
  body[data-fp="o"][data-fp][data-fp][data-fp] header .container.nav > .brand { grid-area: brand; justify-self: center; margin: 0 !important; }
  body[data-fp="o"][data-fp][data-fp][data-fp] header .container.nav > .search-btn { grid-area: tools; justify-self: end; margin-inline-end: 48px; }
  body[data-fp="o"][data-fp][data-fp][data-fp] header .container.nav > .lang-wrap { grid-area: tools; justify-self: end; }
  body[data-fp="o"][data-fp][data-fp][data-fp] header .container.nav > .nav-links { grid-area: links; justify-content: center; flex-wrap: nowrap !important; white-space: nowrap; min-width: 0; }
  html[data-lang="fa"] body[data-fp="o"][data-fp][data-fp][data-fp] header .container.nav { direction: rtl; }
}
@media (max-width: 960px) { body[data-fp="o"][data-fp][data-fp][data-fp] header .container.nav > .nav-links { flex-wrap: nowrap !important; } }
body[data-fp="o"][data-fp][data-fp][data-fp] header .logo-text { text-shadow: none !important; }
body[data-fp="o"][data-fp][data-fp][data-fp] header .brand-logo { box-shadow: none !important; background: none !important; padding: 0 !important; }
body[data-fp="o"] main { color: #090909; }
body[data-fp="o"] .hero { padding: 38px 0 8px; }
body[data-fp="o"] .hero .container, body[data-fp="o"] main > .section > .container { max-width: 860px; }
body[data-fp="o"] .hero .container { display: flex; flex-direction: column; }
body[data-fp="o"] .hero .lesson-badge { order: 1; align-self: flex-start; background: var(--dk, #090909) !important; color: var(--dki, #fff) !important; border: 0 !important; border-radius: 2px;
  padding: 3px 12px; font-size: 0.8rem; font-weight: 700; letter-spacing: 0; text-transform: none; margin-bottom: 16px; }
body[data-fp="o"] .hero h1 { order: 2; color: #090909 !important; font-size: clamp(2rem, 4.8vw, 3.5rem); font-weight: 900; line-height: 1.42; margin-bottom: 14px; }
body[data-fp="o"] .hero h1[lang="en"] { font-family: "Marcellus", Georgia, serif !important; font-weight: 400; line-height: 1.12; letter-spacing: 0; }
body[data-fp="o"] .hero .subtitle { order: 3; color: #3b332c !important; font-size: 1.22rem; line-height: 1.95; max-width: none; margin-bottom: 18px; }
body[data-fp="o"] .hero .subtitle[lang="en"] { line-height: 1.6; }
.ar-by { order: 4; display: flex; flex-wrap: wrap; gap: 4px 16px; align-items: center; border-block: 1px solid #e2d5c5; padding: 10px 0; color: #5c5248; font-size: 0.86rem; }
.ar-by b { color: #090909; } .ar-by i { width: 22px; height: 3px; background: #FFD000; }
body[data-fp="o"] .hero .hero-image, .ar-photo { order: 5; margin: 24px 0 0 !important; border: 0 !important; border-radius: 4px !important; box-shadow: none !important; overflow: hidden; }
.ar-photo { position: relative; } .ar-photo img { display: block; width: 100%; height: auto; border-radius: 4px; }
.ar-photo figcaption { display: flex; flex-direction: column; gap: 3px; padding: 10px 2px 0; font-size: 0.84rem; line-height: 1.8; color: #3b332c; }
.ar-credit { display: flex; flex-wrap: wrap; gap: 2px 14px; color: #6f655b; font-size: 0.78rem; }
.ar-credit a { color: #192B78 !important; text-decoration: underline; }
.ar-credit [translate="no"], .ar-by [translate="no"] { font-family: "Poppins", sans-serif; direction: ltr; unicode-bidi: isolate; display: inline-block; }
.ar-kind { position: absolute; top: 10px; inset-inline-end: 10px; background: rgba(9,9,9,0.82); color: #fff; font-size: 0.72rem; font-weight: 700; padding: 3px 10px; border-radius: 2px; }
body[data-fp="o"] .hero .stats { order: 6; gap: 0 !important; margin: 30px 0 6px !important; border-block: 1px solid #e2d5c5; }
body[data-fp="o"] .hero .stat { background: none !important; border: 0 !important; border-radius: 0 !important; border-inline-start: 1px solid #e2d5c5 !important; padding: 16px 18px !important; }
body[data-fp="o"] .hero .stat:first-child { border-inline-start: 0 !important; }
body[data-fp="o"] .hero .stat b { color: #090909 !important; font-size: 1.9rem; margin-bottom: 6px; } body[data-fp="o"] .hero .stat span { color: #5c5248 !important; font-size: 0.86rem; line-height: 1.7; }
body[data-fp="o"] main > .section { padding: 26px 0; }
body[data-fp="o"] .language-toggle { gap: 0; margin-bottom: 18px; }
body[data-fp="o"] .lang-button { background: #fff !important; color: #090909 !important; border: 1px solid #090909 !important; border-radius: 0 !important; padding: 7px 18px; font-weight: 600; box-shadow: none !important; }
body[data-fp="o"] .lang-button.active { background: #090909 !important; color: #fff !important; }
body[data-fp="o"] .lesson-content { background: #fff !important; border: 1px solid #e2d5c5 !important; border-radius: 4px !important; padding: 38px 42px; box-shadow: none !important; }
body[data-fp="o"] .lesson-content p, body[data-fp="o"] .lesson-content li, body[data-fp="o"] .lesson-content ul { color: #1d1a17 !important; }
body[data-fp="o"] .lesson-content.fa p, body[data-fp="o"] .lesson-content.fa li { font-size: 1.13rem; line-height: 2.15; }
body[data-fp="o"] .lesson-content.en p, body[data-fp="o"] .lesson-content.en li { font-size: 1.06rem; line-height: 1.8; }
body[data-fp="o"] .lesson-content h3 { color: #090909 !important; font-size: 1.55rem; margin-top: 44px; padding-top: 16px; border-top: 3px solid #090909; line-height: 1.6; }
body[data-fp="o"] .lesson-content.en h3 { font-family: "Marcellus", Georgia, serif !important; font-weight: 400; font-size: 1.8rem; line-height: 1.25; }
body[data-fp="o"] .lesson-content > h3:first-child, body[data-fp="o"] .lesson-content > blockquote:first-child + h3 { margin-top: 26px; }
body[data-fp="o"] .lesson-content blockquote { background: #F5EBE1 !important; border: 0 !important; border-inline-start: 6px solid #FFD000 !important; border-radius: 0 !important; padding: 20px 24px; margin: 0 0 26px; color: #090909; font-weight: 700; font-size: 1.16rem; line-height: 2.1; }
body[data-fp="o"] .lesson-content.en blockquote { line-height: 1.7; }
body[data-fp="o"] .check-number { background: #FFD000; color: #090909 !important; padding: 0 9px; margin-inline-end: 8px; font-weight: 900; }
body[data-fp="o"] .lesson-content a { color: #192B78 !important; text-decoration: underline; text-decoration-color: rgba(25,43,120,0.4); text-underline-offset: 4px; }
body[data-fp="o"] .lesson-content a:hover { text-decoration-color: #192B78; }
body[data-fp="o"] .note { background: #F5EBE1 !important; border: 0 !important; border-inline-start: 5px solid #192B78 !important; border-radius: 0 !important; }
body[data-fp="o"] .tw th, body[data-fp="o"] .tw td { color: #1d1a17 !important; border-bottom: 1px solid #e2d5c5 !important; }
body[data-fp="o"] .tw th { color: #090909 !important; border-bottom: 2px solid #090909 !important; } body[data-fp="o"] .tw tr.me td { background: #fff7cc !important; color: #090909 !important; }
body[data-fp="o"] .timeline { border-inline-start-color: #FFD000 !important; } body[data-fp="o"] .timeline li { color: #1d1a17 !important; } body[data-fp="o"] .timeline li strong { color: #090909 !important; }
body[data-fp="o"] .sources li { font-size: 0.92rem !important; line-height: 1.9 !important; }
body[data-fp="o"] .section-title { color: #090909 !important; }
body[data-fp="o"] .instagram-box { background: #fff !important; border: 1px solid #e2d5c5 !important; border-radius: 4px !important; }
body[data-fp="o"] .instagram-box p { color: #3b332c !important; }
body[data-fp="o"] .cta, body[data-fp="o"] .button { border-radius: 3px !important; box-shadow: none !important; }
body[data-fp="o"] .cta { background: #FFD000 !important; color: #090909 !important; } body[data-fp="o"] .button { background: #fff !important; color: #090909 !important; border: 1px solid #090909 !important; }
body[data-fp="o"] .story-nav a, body[data-fp="o"] .sn { background: #fff !important; border: 1px solid #e2d5c5 !important; border-radius: 4px !important; color: #090909 !important; }
body[data-fp="o"] .sn small { color: #5c5248 !important; } body[data-fp="o"] .sn b { color: #090909 !important; }
.ar-related { padding-top: 10px !important; } .ar-related .fp-three { align-items: start; }
@media (max-width: 700px) {
  body[data-fp="o"] .lesson-content { padding: 22px 18px; }
  body[data-fp="o"] .hero .stat:nth-child(3) { border-inline-start: 0 !important; } body[data-fp="o"] .hero .stat:nth-child(n+3) { border-top: 1px solid #e2d5c5 !important; }
  body[data-fp="o"] .hero .stat b { font-size: 1.5rem; }
}
"""

KIND_LONG = {"real": None, "archive": ("عکس آرشیوی", "Archive photo"), "related": ("تصویر مرتبط", "Related image")}


PRISTINE = "fb7c99b1"   # the last commit before the new look went live; reports published later are read from the working tree


def pristine(name):
    """The report before the new frame was put around it."""
    cur = (ROOT / name).read_text(encoding="utf-8")
    if 'data-fp="o"' not in cur:
        return cur
    # the newest committed version without the frame (reports published after PRISTINE are found the same way)
    shas = subprocess.run(["git", "log", "--format=%H", "--", name], cwd=ROOT, capture_output=True, text=True).stdout.split()
    for sha in shas + [PRISTINE]:
        old = subprocess.run(["git", "show", f"{sha}:{name}"], cwd=ROOT, capture_output=True, text=True).stdout
        if old and 'data-fp="o"' not in old:
            return old
    raise SystemExit(f"no unframed version of {name} in the history")


def figure(ph):
    w, h = ph["sizes"]["1600"]
    kind = KIND_LONG[ph["kind"]]
    badge = f'<span class="ar-kind">{t(*kind)}</span>' if kind else ""
    lic = f'<a href="{ph["licence_url"]}" target="_blank" rel="noopener noreferrer">{keep(ph["licence"])}</a>' if ph["licence_url"] else keep(ph["licence"])
    src = f'src="{ph["file"]}-1600.webp" srcset="{ph["file"]}-800.webp 800w, {ph["file"]}-1600.webp {w}w" sizes="(max-width: 900px) 94vw, 860px" width="{w}" height="{h}"'
    return (f'<figure class="ar-photo"><img lang="fa" {src} alt="{esc(ph["caption"]["fa"])}"><img lang="en" {src} alt="{esc(ph["caption"]["en"])}">{badge}'
            f'<figcaption><span>{t(esc(ph["caption"]["fa"]), esc(ph["caption"]["en"]))}</span>'
            f'<span class="ar-credit"><span>{t("عکس:", "Photo:")} {keep(ph["author"])}</span><span>{t("مجوز:", "Licence:")} {lic}</span>'
            f'<span>{t("منبع:", "Source:")} {(f'<a href="{esc(ph["source"])}" target="_blank" rel="noopener noreferrer">' + keep("Wikimedia Commons") + "</a>") if ph["source"].startswith("http") else keep("Wikimedia Commons")}</span></span>'
            f'</figcaption></figure>')


def build(x, items):
    name = x["u"]
    import nav_v2
    s = re.sub(r'\s*data-sk="\w"', "", nav_v2.restore(pristine(name)), count=1)
    color = F.desk_color(x["desk"])
    s = re.sub(r"<body([^>]*)>", lambda m: f'<body{m.group(1)} data-fp="o" style="--dk:{color};--dki:{F.ink(color)}">', s, count=1)
    s = s.replace("</head>", ("" if F.LIVE else '<meta name="robots" content="noindex, nofollow" />\n') + f'<style>{F.CSS}{F.OBS}{ART}</style>\n</head>', 1)
    active = {"markets": "markets", "technology": "technology", "lights": "lights", "learn": "learn", "library": "books", "check": "posts"}[x["desk"]]
    s = re.sub(r"<header>.*?</header>", lambda m: F.header_fix(m.group(0), active), s, count=1, flags=re.S)
    if "menu.js" not in s:
        s = s.replace("</body>", '<script src="menu.js?v=20261107" defer></script>\n</body>', 1)
    ph = F.PHOTOS.get(name[:-5])
    if ph:   # the photo replaces the cover at the top of the page; the cover file stays for social media and link previews
        s = re.sub(r'<div class="hero-image">.*?</div>', lambda m: figure(ph), s, count=1, flags=re.S)
    d = F.DESKS[x["desk"]]
    by = (f'<div class="ar-by"><i aria-hidden="true"></i><b>{t("دیتومان", "Ditoman")}</b><span>{F.day(x["date"])} {t("۲۰۲۶", "2026")}</span>'
          f'<a href="{d["href"]}">{t(d["fa"], d["en"])}</a></div>')
    s = re.sub(r'(<p class="subtitle" lang="en">.*?</p>)', lambda m: m.group(1) + "\n" + by, s, count=1, flags=re.S)
    rel = [y for y in items if y["desk"] == x["desk"] and y["u"] != name and y["k"] == "story"][:3]
    related = (f'<section class="fp ar-related"><div class="fp-head"><h2>{t("گزارش‌های مرتبط", "Related reports")}</h2>'
               f'<a class="fp-more" href="{d["href"]}">{t("همه", "See all")}<i aria-hidden="true"></i></a></div>'
               f'<div class="fp-three">{"".join(F.card(y) for y in rel)}</div></section>') if rel else ""
    s = re.sub(r"<footer(?: class=\"fo\")?>.*?</footer>", lambda m: related + "\n" + F.footer_o(), s, count=1, flags=re.S)
    return s


def main():
    nums = [a for a in sys.argv[1:] if a.isdigit()]
    n = int(nums[0]) if nums else 30
    import build_en_pages as E
    items = F.load()
    newest = [x for x in items if x["k"] == "story" and x["desk"] != "library"][:n]
    names = {p.name for p in ROOT.glob("*.html")}
    done = 0
    for x in newest:
        src = build(x, items)
        (ROOT / x["u"]).write_text(src, encoding="utf-8")
        (ROOT / x["u"].replace(".html", ".en.html")).write_text(E.make_en(src, x["u"], names), encoding="utf-8")
        done += 1
    print(f"{done} report pages rebuilt in the new look; {sum(1 for x in newest if x['u'][:-5] in F.PHOTOS)} of them with an editorial photo")
    print(" ".join(x["u"] for x in newest))


if __name__ == "__main__":
    main()
