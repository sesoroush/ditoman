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

import fa_only  # noqa: E402  (the English half of a Persian page, kept packed in it)

ROOT = Path(__file__).resolve().parent.parent

# The pages and their main sections, in page order (manager, 17 Dec 2026). Each item:
#   (where, english twin target or None, short Persian label, short English label)
# where = "#id" (an element that has this id; its first h2 gives the label) or ("words of the h2", "new-id") for an h2
# or ("words", "new-id", "css selector"): the id is set in the browser, for a heading that another program rewrites
# and that the pages of other languages copy (prices.html: the price-pages block)
# that has no id yet; it gets that id. The full label is always the heading's own words; the short label (one or two
# words) is shown on phones. A page with fewer than four main sections gets no box.
# Not on news, reports or book summaries. Left out on purpose (fewer than four main sections, 17 Dec 2026):
#   markets-atlas: one filterable list of 200 markets and the 20 caravanserais (the 200 h2 are card titles)
#   learn: new book summaries, the learning path, the closing note (the six topics are parts of the learning path)
#   calendar: no sections; one list of events that the page fills in the browser
PAGES = {
    "navigator.html": {
        "at": ("after", r'<section class="nv-hero">.*?</section>'),
        "items": [("#map", None, "نقشه", "Map"),
                  (("شش شاخه، از نزدیک|The six branches, up close", "the-six-branches-up-close"), None, "شش شاخه", "Branches"),
                  ("#entry", None, "ورود", "Entry"),
                  ("#outline", None, "دوازده فصل", "Chapters"),
                  ("#sources", None, "منابع", "Sources")],
    },
    "iran-services.html": {
        "at": ("before", r'<section class="sv-sec" id="tax"'),
        "items": [("#tax", None, "مالیات", "Tax"), ("#ins", None, "بیمه و کار", "Insurance"),
                  ("#reg", None, "ثبت شرکت", "Registration"), ("#trade", None, "تجارت", "Trade"),
                  ("#bank", None, "بانک و بورس", "Banking"), ("#lic", None, "مجوزها", "Licences"),
                  ("#law", None, "حقوقی", "Legal"), ("#cit", None, "خدمات عمومی", "Public services")],
    },
    "companies.html": {
        "at": ("before", r'<section class="k-start" id="start"'),
        "items": [("#start", None, "شروع کسب‌وکار", "Start"), ("#knowledge", None, "دانش‌بنیان", "Tech"),
                  ("#paper", None, "کاغذ", "Paper"), ("#petrochem", None, "پتروشیمی", "Petrochemicals"),
                  ("#wood", None, "چوب", "Wood"), ("#auto", None, "خودروسازی", "Carmakers"),
                  ("#banking", None, "بانک‌ها", "Banks"), ("#herbal", None, "گیاهان دارویی", "Herbal"),
                  ("#mining", None, "معدن", "Mining"), ("#pharma", None, "دارو", "Pharma"),
                  ("#equipment", None, "تجهیزات", "Equipment"), ("#holding", None, "هلدینگ‌ها", "Holdings"),
                  ("#furniture", None, "مبلمان", "Furniture"), ("#food", None, "غذا", "Food")],
    },
    "books.html": {
        "at": ("before", r'<section class="bk-new-sec"'),
        # the page holds its Persian and English text in two blocks; a link goes to the one that is shown
        "items": [(("خلاصه کتاب‌های تازه|New book summaries", "books-new"), None, "تازه‌ها", "New"),
                  (("چرا خلاصه کتاب؟", "why-summaries-fa"), ("Why book summaries?", "why-summaries-en"), "چرا خلاصه", "Why"),
                  (("1. خلاصه‌ها", "summaries-fa"), ("1. Summaries", "summaries-en"), "خلاصه‌ها", "Summaries"),
                  (("بیشتر بخوانید", "read-more-fa"), ("Read more", "read-more-en"), "بیشتر بخوانید", "Read more"),
                  (("منابع", "sources-fa"), ("Sources", "sources-en"), "منابع", "Sources")],
    },
    "prices.html": {
        "at": ("before", r'<section class="block" style="padding-top:8px">\s*<div class="wrap ph-grid">\s*<!--nav2:compare-->'),
        "items": [("#compare", None, "مقایسه", "Compare"), ("#when", None, "تاریخ خرید", "Purchase date"),
                  ("#profit", None, "ترازو", "Tarazu"), ("#live", None, "لحظه‌ای", "Live"),
                  ("#food", None, "مواد غذایی", "Food"), ("#usd", None, "دلار", "Dollar"),
                  ("#gold", None, "طلا و سکه", "Gold"), ("#reports", None, "گزارش‌ها", "Reports"),
                  (("قیمت هر دارایی، جداگانه|One page for each price", "price-pages", ".pp-index h2"), None, "هر دارایی", "Each price")],
    },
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
.sidx-row .sidx-s { display: none; }
@media (max-width: 600px) {
  .sidx { padding: 4px; border-radius: 12px; }
  .sidx-t { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); white-space: nowrap; padding: 0; }
  .sidx-row a { padding: .45rem .65rem; font-size: .88rem; }
  .sidx-row .sidx-l { display: none; } .sidx-row .sidx-s { display: inline; }   /* a short label on phones (one or two words) */
}
"""

JS = """
(function () {
function init() {   /* the headings come after this script, so it starts once the page is read */
  var box = document.querySelector(".sidx"); if (!box) return;
  var row = box.querySelector(".sidx-row"), links = [].slice.call(row.querySelectorAll("a"));
  /* a heading another program rewrites, and other languages copy: its id is given here, not in the file */
  links.forEach(function (a) {
    var id = a.getAttribute("href").slice(1), sel = a.getAttribute("data-sel"), h;
    if (sel && !document.getElementById(id) && (h = document.querySelector(sel))) {
      h.id = id; if (location.hash === "#" + id) h.scrollIntoView({ block: "start" });
    }
  });
  function shown(el) { return el && el.getClientRects().length > 0; }
  /* a page that keeps its Persian and English text in two blocks: the link goes to the heading that is shown */
  function target(a) {
    var el = document.getElementById(a.getAttribute("href").slice(1)), en = a.getAttribute("data-en");
    if (en && !shown(el)) { var alt = document.getElementById(en); if (shown(alt)) return alt; }
    return el;
  }
  var all = [];
  links.forEach(function (a) { all.push(document.getElementById(a.getAttribute("href").slice(1))); if (a.getAttribute("data-en")) all.push(document.getElementById(a.getAttribute("data-en"))); });
  links.forEach(function (a) {
    if (!a.getAttribute("data-en")) return;
    a.addEventListener("click", function (ev) {
      var el = target(a); if (!el || el.id === a.getAttribute("href").slice(1)) return;
      ev.preventDefault(); el.scrollIntoView({ block: "start" }); history.replaceState(null, "", "#" + el.id);
    });
  });
  /* a jump lands just under the box (the page's own scroll margins were set for the header, which does not stay) */
  function pad() { var m = (box.offsetHeight + 16) + "px"; all.forEach(function (el) { if (el) el.style.scrollMarginTop = m; }); }
  pad(); if (window.ResizeObserver) new ResizeObserver(pad).observe(box);
  function mark() {
    var line = box.getBoundingClientRect().bottom + 48, cur = -1;
    links.forEach(function (a, i) { var el = target(a); if (shown(el) && el.getBoundingClientRect().top <= line) cur = i; });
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
    """The page as it was: the box is inserted with no whitespace of its own around the markers."""
    return re.sub(re.escape(START) + r".*?" + re.escape(END), "", s, flags=re.S)


FA_CHARS = re.compile(r"[\u0600-\u06FF]")


def text(x):
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", x)).split())


def langs(inner):
    """(Persian, English) words of a heading: its lang="fa" / lang="en" parts, and bare words by their script."""
    fa = " ".join(text(m[1]) for m in re.findall(r'<(\w+)\b[^>]*\blang="fa"[^>]*>(.*?)</\1>', inner, re.S))
    en = " ".join(text(m[1]) for m in re.findall(r'<(\w+)\b[^>]*\blang="en"[^>]*>(.*?)</\1>', inner, re.S))
    bare = text(re.sub(r'<(\w+)\b[^>]*\blang="(?:fa|en)"[^>]*>.*?</\1>', " ", inner, flags=re.S))
    if bare:
        if FA_CHARS.search(bare):
            fa = fa or bare
        else:
            en = en or bare
    return fa.strip(), en.strip()


def find(main, ref):
    """(start of the heading tag, its attributes, its inner html, the id to link to, whether the id is new)."""
    if isinstance(ref, str):
        m = re.search(r'<[a-z0-9]+\b[^>]*\bid="' + re.escape(ref[1:]) + r'"', main)
        if not m:
            raise LookupError(f"no element with id {ref}")
        h = re.compile(r"<h2\b([^>]*)>(.*?)</h2>", re.S).search(main, m.start())
        if not h:
            raise LookupError(f"no heading in {ref}")
        return h, ref[1:], False
    words, new_id = ref[0], ref[1]   # a third part (a CSS selector): the id is given in the browser, not in the file
    for h in re.finditer(r"<h2\b([^>]*)>(.*?)</h2>", main, re.S):
        plain = text(h.group(2))
        if any(w and (plain == w or plain.startswith(w) or w in plain) for w in words.split("|")):
            old = re.search(r'\bid="([^"]+)"', h.group(1))
            return h, (old.group(1) if old else new_id), not old and len(ref) == 2
    raise LookupError(f"no heading {words!r}")


def pair(fa, en, en_page, cls=""):
    c = f' class="{cls}"' if cls else ""
    if en_page or not fa:
        return f'<span{c}><span class="i-en" lang="en">{html.escape(en or fa, quote=False)}</span></span>'
    return (f'<span{c}><span class="i-fa" lang="fa">{html.escape(fa, quote=False)}</span>'
            f'<span class="i-en" lang="en">{html.escape(en or fa, quote=False)}</span></span>')


def build(src, conf, en_page):
    s = strip_block(src)
    m = re.search(r"<main\b[^>]*>", s)
    end = s.index("</main>", m.end())
    main = s[m.end():end]
    links, new_ids = [], []
    for ref, en_ref, short_fa, short_en in conf["items"]:
        h, hid, new = find(main, ref)
        fa, en = langs(re.sub(r"<small\b.*?</small>", "", h.group(2), flags=re.S))   # not the counts in <small>
        if new:
            new_ids.append((h.start(), h.group(1), hid))
        extra = f' data-sel="{ref[2]}"' if isinstance(ref, tuple) and len(ref) > 2 else ""
        if en_ref:   # the English block of a page that holds both languages in two blocks
            h2, hid2, new2 = find(main, en_ref)
            en = text(h2.group(2))
            if new2:
                new_ids.append((h2.start(), h2.group(1), hid2))
            extra = f' data-en="{hid2}"'
        links.append(f'<a href="#{hid}"{extra}>{pair(fa, en, en_page, "sidx-l")}{pair(short_fa, short_en, en_page, "sidx-s")}</a>')
    if len(links) < 4:
        raise LookupError("fewer than four main sections; no box")
    for at, attrs, hid in sorted(new_ids, reverse=True):   # give the headings that have none an id, from the end
        tag = f"<h2{attrs}>"
        assert main[at:at + len(tag)] == tag
        main = main[:at] + f'<h2 id="{hid}"{attrs}>' + main[at + len(tag):]
    mode, rx = conf["at"]
    a = re.search(rx, main, re.S)
    if not a:
        raise LookupError("the place for the box was not found")
    at = a.end() if mode == "after" else a.start()
    title = pair(*TITLE, en_page, "sidx-t")
    block = (f'{START}\n    <nav class="sidx" aria-label="{TITLE[1] if en_page else TITLE[0]}">{title}'
             f'<div class="sidx-row">{"".join(links)}</div></nav>\n    <style>{CSS}</style>\n    <script>{JS}</script>\n    {END}')
    main = main[:at] + block + main[at:]
    return s[:m.end()] + main + s[end:], len(links)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    names = args or list(PAGES)
    bad = 0
    for name in names:
        for page in (name, name.replace(".html", ".en.html")):
            p = ROOT / page
            if not p.exists():
                print(f"{page}: missing, skipped")
                continue
            src = p.read_text(encoding="utf-8")
            try:
                if "--remove" in sys.argv:
                    new, n = strip_block(fa_only.restore(src)), 0
                else:
                    new, n = build(fa_only.restore(src), PAGES[name], page.endswith(".en.html"))
                new = fa_only.apply(new, page)   # a Persian page is served in Persian only
            except (LookupError, ValueError, AssertionError) as err:
                # never stop the automation that calls this: the page simply keeps what it has
                print(f"::warning file={page}::section index not updated: {err}")
                bad += 1
                continue
            if new != src:
                p.write_text(new, encoding="utf-8")
            print(f"{page}: {n} sections")
    if bad and "--strict" in sys.argv:
        sys.exit(1)


if __name__ == "__main__":
    main()
