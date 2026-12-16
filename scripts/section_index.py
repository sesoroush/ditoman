#!/usr/bin/env python3
"""Section index ("فهرست بخش‌ها" / "On this page") for long reference pages, Persian and English only.

Manager, 17 Dec 2026: a small feature, not a change of structure. Above the content of a long reference page a box in
the look of the Iran Navigator sections menu (iran.html: cream box, bold title, quiet links) lists the page's main
headings (its h2 elements); a tap jumps to that heading. On a phone it is one horizontal row that scrolls sideways and
stays at the top of the screen while the page scrolls; on wider screens it is the same box, also kept at the top.

Nothing on the page moves or changes text: the box is inserted between <!-- secidx:start --> and <!-- secidx:end -->
markers (after the page's hero when it has one), and a heading without an id gets one so that it can be linked.
The box is a <nav>, which the site search does not index, so search results do not change.
Running the script again rebuilds the box from the current headings (idempotent).

  python3 scripts/section_index.py                 # every page in PAGES
  python3 scripts/section_index.py navigator.html  # one page (its English twin too)
  python3 scripts/section_index.py --remove        # take the box away again (the added ids stay harmless)

Not for news, reports or book summaries: they have their own reading layout.
"""
import html
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# page -> where the box goes: after the first element matching this regex (its closing tag), or at the top of <main>
PAGES = {
    "navigator.html": r'<section class="nv-hero">.*?</section>',
}

START, END = "<!-- secidx:start -->", "<!-- secidx:end -->"
TITLE = ("بخش‌های این صفحه", "On this page")

CSS = """
.sidx { position: sticky; top: 0; z-index: 30; margin: 18px 0 8px; border: 1px solid #c9b9a6; border-radius: 14px; background: #fffaf3; color: #192b26;
  display: flex; align-items: center; gap: 4px; padding: 6px; box-shadow: 0 6px 16px -14px rgba(9, 9, 9, 0.5); }
.sidx-t { flex: none; padding: .5rem .7rem; font-size: .96rem; font-weight: 800; color: #192b26; white-space: nowrap; }
.sidx-row { display: flex; gap: 2px; min-width: 0; overflow-x: auto; scrollbar-width: none; -webkit-overflow-scrolling: touch; scroll-behavior: smooth; }
.sidx-row::-webkit-scrollbar { display: none; }
.sidx-row a { flex: none; display: block; padding: .5rem .7rem; border-radius: 7px; color: #253e35 !important; font-size: .9rem; line-height: 1.55;
  white-space: nowrap; text-decoration: none !important; }
.sidx-row a:hover, .sidx-row a[aria-current="true"] { background: #e8eee6; }
.sidx-row a[aria-current="true"] { font-weight: 800; }
.sidx :is(a):focus-visible { outline: 2px solid #366d5b; outline-offset: -2px; }
@media (max-width: 600px) {
  .sidx { margin-inline: -4px; padding: 4px; border-radius: 12px; }
  .sidx-t { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); white-space: nowrap; padding: 0; }
  .sidx-row a { padding: .45rem .65rem; font-size: .88rem; }
}
"""

JS = """
(function () {
function init() {   /* the headings come after this script, so it starts once the page is read */
  var box = document.querySelector(".sidx"); if (!box) return;
  var row = box.querySelector(".sidx-row"), links = [].slice.call(row.querySelectorAll("a"));
  var targets = links.map(function (a) { return document.getElementById(a.getAttribute("href").slice(1)); });
  /* a jump lands just under the box (the page's own scroll margins were set for the header, which does not stay) */
  function pad() { var m = (box.offsetHeight + 16) + "px"; targets.forEach(function (el) { if (el) el.style.scrollMarginTop = m; }); }
  pad(); if (window.ResizeObserver) new ResizeObserver(pad).observe(box);
  function mark() {
    var line = box.getBoundingClientRect().bottom + 48, cur = -1;
    targets.forEach(function (el, i) { if (el && el.getBoundingClientRect().top <= line) cur = i; });
    links.forEach(function (a, i) {
      var on = i === cur;
      if (on !== (a.getAttribute("aria-current") === "true")) {
        if (on) {
          a.setAttribute("aria-current", "true");
          var r = a.getBoundingClientRect(), b = row.getBoundingClientRect();   /* keep the current link in view, sideways only */
          if (r.left < b.left || r.right > b.right) row.scrollLeft += (r.left + r.width / 2) - (b.left + b.width / 2);
        } else a.removeAttribute("aria-current");
      }
    });
  }
  var queued = false;
  addEventListener("scroll", function () { if (!queued) { queued = true; requestAnimationFrame(function () { queued = false; mark(); }); } }, { passive: true });
  mark();
}
if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init); else init();
})();
"""


def strip_block(s):
    return re.sub(r"\s*" + re.escape(START) + r".*?" + re.escape(END), "", s, flags=re.S)


def slug(text, used):
    base = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")[:40].strip("-") or "section"
    s, n = base, 2
    while s in used:
        s, n = f"{base}-{n}", n + 1
    used.add(s)
    return s


def label(inner, en_page):
    """The heading's own words: its Persian and English spans as they are (one language on an English-only page)."""
    spans = re.findall(r'<span class="i-(fa|en)" lang="\1"[^>]*>(.*?)</span>', inner, re.S)
    clean = lambda x: " ".join(re.sub(r"<[^>]+>", "", x).split())
    if spans:
        return "".join(f'<span class="i-{k}" lang="{k}">{clean(v)}</span>' for k, v in spans if not (en_page and k == "fa"))
    return html.escape(clean(html.unescape(inner)), quote=False)


def build(src, anchor, en_page):
    s = strip_block(src)
    m = re.search(r"<main\b[^>]*>", s)
    end = s.index("</main>", m.end())
    main = s[m.end():end]
    used = set(re.findall(r'\bid="([^"]+)"', s))
    items, out, pos = [], [], 0
    for h in re.finditer(r"<h2\b([^>]*)>(.*?)</h2>", main, re.S):
        attrs, inner = h.group(1), h.group(2)
        hid = re.search(r'\bid="([^"]+)"', attrs)
        if hid:
            target = hid.group(1)
        else:
            # the section that opens with this heading already has an id: link to that, so the chapter number shows too
            before = main[:h.start()]
            sec = list(re.finditer(r'<section\b[^>]*\bid="([^"]+)"[^>]*>', before))
            if sec and not re.search(r"<h2\b", before[sec[-1].end():]) and not re.search(r"</section>", before[sec[-1].end():]):
                target = sec[-1].group(1)
            else:
                en = re.search(r'<span class="i-en" lang="en"[^>]*>(.*?)</span>', inner, re.S)
                target = slug(re.sub(r"<[^>]+>", "", en.group(1) if en else inner), used)
                out.append(main[pos:h.start()] + f'<h2 id="{target}"{attrs}>')
                pos = h.start() + len(f"<h2{attrs}>")
        items.append((target, label(inner, en_page)))
    out.append(main[pos:])
    main = "".join(out)
    if len(items) < 3:
        raise SystemExit(f"fewer than three main headings; no index needed")
    links = "".join(f'<a href="#{t}">{lab}</a>' for t, lab in items)
    title = (f'<span class="i-en" lang="en">{TITLE[1]}</span>' if en_page
             else f'<span class="i-fa" lang="fa">{TITLE[0]}</span><span class="i-en" lang="en">{TITLE[1]}</span>')
    block = (f'{START}\n    <nav class="sidx" aria-label="{TITLE[1] if en_page else TITLE[0]}"><span class="sidx-t">{title}</span>'
             f'<div class="sidx-row">{links}</div></nav>\n    <style>{CSS}</style>\n    <script>{JS}</script>\n    {END}')
    a = re.search(anchor, main, re.S) if anchor else None
    at = a.end() if a else 0
    main = main[:at] + "\n    " + block + main[at:]
    return s[:m.end()] + main + s[end:], len(items)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    names = args or list(PAGES)
    for name in names:
        for page in (name, name.replace(".html", ".en.html")):
            p = ROOT / page
            if not p.exists():
                print(f"{page}: missing, skipped")
                continue
            src = p.read_text(encoding="utf-8")
            if "--remove" in sys.argv:
                new, n = strip_block(src), 0
            else:
                new, n = build(src, PAGES.get(name), page.endswith(".en.html"))
            if new != src:
                p.write_text(new, encoding="utf-8")
            print(f"{page}: {n} sections")


if __name__ == "__main__":
    main()
