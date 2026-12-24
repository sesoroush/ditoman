#!/usr/bin/env python3
"""Build search-index.json for the site search (search.js).

One entry per public page: url, Persian and English titles, category,
description, cover image and a plain-text excerpt of the page body.
Story categories come from the homepage cards (index.html is the source
of truth for stories); other pages are grouped by type.

Run from the repo root: python3 scripts/build_search.py
"""
import datetime
import html
import sys
import json
import re
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import fa_only  # noqa: E402  (the English half of a Persian page)
import seo_titles  # noqa: E402  (a page's own title, not its search title)
SKIP = {"404.html"}
TEXT_LIMIT = 2400  # characters of body text kept per page
FA = re.compile(r"[؀-ۿ]")


class Text(HTMLParser):
    """Collects visible body text, skipping scripts, styles, header, nav and footer."""

    SKIP_TAGS = {"script", "style", "noscript", "svg", "header", "nav", "footer", "template", "aside"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.depth = 0
        self.in_body = False
        self.parts = []
        self.h1 = []
        self._h1 = None

    def handle_starttag(self, tag, attrs):
        if tag == "body":
            self.in_body = True
        if tag in self.SKIP_TAGS:
            self.depth += 1
        if tag == "h1" and not self.depth:
            self._h1 = []
        if tag in ("p", "li", "h1", "h2", "h3", "h4", "br", "div", "td"):
            self.parts.append(" ")

    def handle_endtag(self, tag):
        if tag in self.SKIP_TAGS and self.depth:
            self.depth -= 1
        if tag == "h1" and self._h1 is not None:
            self.h1.append(" ".join("".join(self._h1).split()))
            self._h1 = None

    def handle_data(self, data):
        if not self.in_body or self.depth:
            return
        self.parts.append(data)
        if self._h1 is not None:
            self._h1.append(data)


try:
    META = json.loads((Path(__file__).resolve().parent / "meta.json").read_text(encoding="utf-8"))
except FileNotFoundError:
    META = {}

def meta(src, name):
    m = re.search(r'<meta (?:name|property)="%s" content="([^"]*)"' % re.escape(name), src)
    return html.unescape(m.group(1)).strip() if m else ""


def clean(s):
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", s)).split())


def story_cards(index_src):
    """slug -> (en title, fa title, fa category, en category) from homepage cards."""
    out = {}
    for m in re.finditer(r'<a class="co-card[^"]*"[^>]*href="([^"]+)"(.*?)</a>', index_src, re.S):
        href, body = m.group(1), m.group(2)
        cat = re.search(r'class="co-cat[^"]*"><span lang="fa">(.*?)</span><span lang="en">(.*?)</span>', body)
        h3 = re.search(r"<h3>(.*?)<span lang=\"fa\">(.*?)</span></h3>", body, re.S)
        if not h3:
            continue
        out[href] = (
            clean(h3.group(1)),
            clean(h3.group(2)),
            clean(cat.group(1)) if cat else "مطلب",
            clean(cat.group(2)) if cat else "Story",
        )
    return out


def badge_category(src):
    """(fa, en) desk of a report that has no card on the classic homepage, from its own category badge
    (<div class="lesson-badge"><span lang="en">Health · ...</span><span lang="fa">سلامت · ...</span>): the first part
    that is a desk."""
    m = re.search(r'class="lesson-badge"><span lang="en">(.*?)</span><span lang="fa">(.*?)</span>', src, re.S)
    if not m:
        return None
    en, fa = ([p.strip() for p in clean(x).split("·") if p.strip()] for x in (m.group(1), m.group(2)))
    pairs = [(f, e) for f, e in zip(fa, en) if e.lower() != "special report"]   # "Special report · Water": the desk is Water
    return pairs[0] if pairs else None


def is_report(name, src):
    """A report page: a NewsArticle, or a standalone report (data/series/standalone/<slug>). Book summaries are not."""
    if re.fullmatch(r"book(?:s|-.*)\.html", name):
        return False
    return bool(re.search(r'"@type"\s*:\s*"NewsArticle"', src)) or (ROOT / "data" / "series" / "standalone" / name[:-5]).is_dir()


def classify(name, src, stories, iran_pages):
    """(fa category, en category, kind) of a Persian page. One rule for search, the report archive and the news list:
    build_seo.py makes every "story" and "report" page a NewsArticle in news-sitemap.xml and the RSS feeds (18 Dec 2026)."""
    if name in stories:
        return stories[name][2], stories[name][3], "story"
    if re.match(r"lesson\d+\.html$", name) or name == "learn.html":
        return "آموزش", "Learn", "lesson"
    if "| Iranian Companies |" in src[:src.find("</title>")] or (ROOT / "data" / "companies" / (name[:-5] + ".json")).exists():
        return "شرکت‌ها", "Companies", "company"
    if 'data-markets-atlas=""' in src:
        return "اطلس بازارها", "Markets Atlas", "page"
    # reports with no card on the classic homepage (18 Dec 2026) were listed as "Section": they take the desk
    # of their own category badge and the kind "report". Reports with a card keep the card's desk and "story"
    # (the branch above). search.js labels "report" News; the front page, hubs, credits, authors and checks read
    # "story" alone, so these pages stay out of them exactly as before. Checked before the Iran pages: a report
    # whose address starts with iran- (iran-digital-economy-summit-1405) is a report, not a "What Iran has" page.
    badge = badge_category(src) if is_report(name, src) else None
    if badge:
        return badge[0], badge[1], "report"
    if name in iran_pages or name == "iran.html":
        return "ایران چه دارد", "What Iran has", "iran"
    return "بخش سایت", "Section", "page"


def homepage_story_cards():
    """Cards of the stories section of the classic homepage (classic.html, else index.html)."""
    index_src = (ROOT / ("classic.html" if (ROOT / "classic.html").exists() else "index.html")).read_text(encoding="utf-8")
    index_src = fa_only.restore(index_src)
    sec = index_src[index_src.index('id="stories"'):]
    return story_cards(sec[:sec.index("</section>")])


def news_pages():
    """Persian pages that search lists as "story" or "report": the reports and news of the site. Lessons, books,
    companies, market and Iran pages are other kinds, and book summaries are left out. Read by build_seo.py (18 Dec 2026)."""
    stories = homepage_story_cards()
    iran_pages = {p.name for p in ROOT.glob("iran-*.html")}
    out = set()
    for path in sorted(ROOT.glob("*.html")):
        name = path.name
        if name in SKIP or name.count(".") > 1 or re.fullmatch(r"book(?:s|-.*)\.html", name):
            continue   # book summaries are not news, even those with a card on the classic homepage
        src = seo_titles.plain(fa_only.restore(path.read_text(encoding="utf-8")))
        if 'name="robots" content="noindex' in src:
            continue
        if classify(name, src, stories, iran_pages)[2] in ("story", "report"):
            out.add(name)
    return out


def linked_from(page):
    p = ROOT / page
    if not p.exists():
        return set()
    return set(re.findall(r'href="([a-z0-9-]+\.html)"', p.read_text(encoding="utf-8")))


def build_local_indexes(entries):
    """Build the reader-facing search text for each additional published edition."""
    folder = ROOT / "search-local"
    folder.mkdir(exist_ok=True)
    for lang in ("ar", "de", "es", "fr", "pt", "ru", "tr", "zh"):
        pages = {}
        for entry in entries:
            base = entry["u"]
            filename = "index.html" if base == "./" else base
            path = ROOT / (filename[:-5] + "." + lang + ".html")
            if not path.is_file():
                continue
            src = seo_titles.plain(fa_only.restore(path.read_text(encoding="utf-8")))
            if "noindex" in meta(src, "robots").lower():
                continue
            title = re.search(r"<title>(.*?)</title>", src, re.S)
            main = re.search(r"<main\b[^>]*>.*?</main>", src, re.S)
            body = Text()
            body.feed("<body>" + main.group() + "</body>" if main else src)
            pages[base] = {
                "u": path.name,
                "t": clean(title.group(1)) if title else " ".join(body.h1),
                "d": meta(src, "description"),
                "x": " ".join("".join(body.parts).split())[:650],
            }
        (folder / (lang + ".json")).write_text(
            json.dumps(pages, ensure_ascii=False, separators=(",", ":")), encoding="utf-8"
        )


ARCHIVE_START = "<!-- report-archive:start -->"
ARCHIVE_END = "<!-- report-archive:end -->"


def update_report_archive(entries):
    """Keep the news hub usable without the channel feed or JavaScript."""
    reports = [
        entry for entry in entries
        if entry["k"] == "story" and not re.fullmatch(r"book(?:s|-.*)\.html", entry["u"])
    ]
    # standalone reports (data/series/standalone/<slug>) that are not story cards on the classic homepage were missing
    # from this list (16 Dec 2026): they go in by the time they reached main, among the stories
    listed = {entry["u"] for entry in reports}
    standalone = {p.name + ".html" for p in (ROOT / "data" / "series" / "standalone").glob("*") if p.is_dir()}
    extra = [entry for entry in entries if entry["u"] not in listed and not re.fullmatch(r"book(?:s|-.*)\.html", entry["u"])
             and ((entry["u"] in standalone and entry["k"] == "page") or entry["k"] == "report")]
    if extra:
        import build_front
        when = lambda entry: (build_front.published_at(entry["u"]) or datetime.datetime.min.replace(tzinfo=datetime.timezone.utc)).isoformat()
        for entry in sorted(extra, key=when, reverse=True):
            at = when(entry)
            i = next((k for k, r in enumerate(reports) if when(r) < at), len(reports))
            reports.insert(i, entry)
    editorial_sizes = (400, 800, 1600)
    covered_reports = [
        path.parent.name for path in sorted((ROOT / "editorial").glob("*/16x9-800.webp"))
        if all((path.parent / f"16x9-{width}.webp").is_file() for width in editorial_sizes)
    ]
    cover_catalog = json.dumps(covered_reports, separators=(",", ":")).replace("<", "\\u003c")
    for lang in ("fa", "en"):
        english = lang == "en"
        path = ROOT / ("posts.en.html" if english else "posts.html")
        if not path.is_file():
            continue
        def name(fa, en):
            return en if english else fa
        def href(slug):
            twin = f"{slug}.en.html"
            return twin if english and (ROOT / twin).is_file() else f"{slug}.html"
        def report_link(entry):
            target = href(entry["u"][:-5])
            title = entry["t"] if english and target.endswith(".en.html") else entry["f"]
            return f'<li><a href="{html.escape(target)}" dir="auto">{html.escape(title or entry["t"])}</a></li>'
        tools = [
            ("press", "خلاصه اخبار ایران", "Iran press review"),
            ("world", "خلاصه اخبار جهان", "World news digest"),
            ("shorts", "خبرهای کوتاه روز", "News in brief"),
            ("prices", "قیمت‌ها و گزارش بازار", "Prices and market reports"),
            ("learn", "آموزش", "Lessons"),
            ("books", "کتابخانه", "Library"),
            ("iran", "ایران نویگیتر", "Iran Navigator"),
        ]
        shortcuts = "\n          ".join(
            f'<a href="{href(slug)}">{name(fa, en)}</a>'
            for slug, fa, en in tools if (ROOT / (slug + ".html")).is_file()
        )
        links = [report_link(entry) for entry in reports if (ROOT / entry["u"]).is_file()]
        visible_links = "\n          ".join(links[:12])
        more_links = "\n            ".join(links[12:])
        older = ""
        if more_links:
            older = (
                f'<details><summary>{name("گزارش‌های بیشتر", "More reports")}</summary>'
                f'<ul>\n            {more_links}\n          </ul></details>'
            )
        sys.path.insert(0, str(ROOT / "scripts" / "books"))
        import common as books_common   # the twelve newest book summaries (scripts/books/common.recent_html)
        library = "\n".join(
            f'          <li><a href="{href(b["slug"])}" dir="auto">{html.escape(b["en"] if english else b["fa"], quote=False)}</a></li>'
            for b in books_common.recent(12) if (ROOT / f'{b["slug"]}.html').is_file())
        library_section = ""
        if library:
            library_section = f"""
        <h2 id="report-library-title">{name("کتابخانه", "Library")}</h2>
        <p>{name("خلاصه کتاب‌های تازه‌ی دیتومان", "New Ditoman book summaries")}</p>
        <ul aria-labelledby="report-library-title">
{library}
        </ul>
        <p><a href="{href("books")}">{name("همه‌ی کتاب‌ها", "The whole library")}</a></p>"""
        section = f"""    {ARCHIVE_START}
    <section class="block" id="reports" aria-labelledby="report-archive-title">
      <div class="wrap">
        <h2 id="report-archive-title">{name("گزارش‌ها و آرشیو دیتومان", "Ditoman reports and archives")}</h2>
        <nav aria-label="{name("بخش‌های آرشیو", "Archive sections")}">
          {shortcuts}
        </nav>
        <ul>
          {visible_links}
        </ul>
        {older}{library_section}
      </div>
    </section>
    <script type="application/json" id="post-editorial-images">{cover_catalog}</script>
    {ARCHIVE_END}
"""
        source = path.read_text(encoding="utf-8")
        pattern = rf"    {re.escape(ARCHIVE_START)}.*?{re.escape(ARCHIVE_END)}\n"
        if ARCHIVE_START in source:
            updated = re.sub(pattern, lambda _: section, source, count=1, flags=re.S)
        else:
            anchor = '    <section class="block" style="padding-top:8px">'
            if anchor not in source:
                raise ValueError(f"{path.name}: feed section missing")
            updated = source.replace(anchor, section + anchor, 1)
        if updated != source:
            path.write_text(updated, encoding="utf-8")


def update_digest_archives():
    """Render a few archived digests into the HTML before the full feed loads."""
    start = "<!-- digest-preview:start -->"
    end = "<!-- digest-preview:end -->"
    for slug in ("press", "world"):
        index = ROOT / slug / "index.json"
        if not index.is_file():
            continue
        days = sorted(json.loads(index.read_text(encoding="utf-8")), key=lambda day: day["date"], reverse=True)
        for lang in ("fa", "en"):
            english = lang == "en"
            path = ROOT / f"{slug}{'.en' if english else ''}.html"
            if not path.is_file():
                continue
            rows = []
            for day in days[:7]:
                date = html.escape(day["date"])
                label = html.escape(day["date"] if english else day["jalali"])
                headline = html.escape(day.get(f"lead_{lang}", ""))
                image = day.get("post_en" if english else "post")
                link = ""
                if image and image.startswith(slug + "/") and (ROOT / image).is_file():
                    caption = "Open digest image" if english else "تصویر خلاصه"
                    link = f'<p><a href="{html.escape(image)}">{caption}</a></p>'
                rows.append(f'<article class="day" id="d{date}"><div class="day-body"><h2><time datetime="{date}">{label}</time></h2>'
                            f'<p class="lead">{headline}</p>{link}</div></article>')
            source = path.read_text(encoding="utf-8")
            anchor = re.search(r'(<div class="pr-list" id="press">)(.*?)(</div></div>\s*</section>)', source, re.S)
            if not anchor:
                raise ValueError(f"{path.name}: digest feed section missing")
            inner = anchor.group(2)
            preview = start + "".join(rows) + end
            if start in inner:
                inner = re.sub(re.escape(start) + r".*?" + re.escape(end), lambda _: preview, inner, count=1, flags=re.S)
                updated = source[:anchor.start(2)] + inner + source[anchor.end(2):]
            else:
                updated = source[:anchor.start(2)] + preview + source[anchor.end(2):]
            if updated != source:
                path.write_text(updated, encoding="utf-8")


def main():
    stories = homepage_story_cards()
    iran_pages = {p.name for p in ROOT.glob("iran-*.html")}

    entries = []
    for path in sorted(ROOT.glob("*.html")):
        name = path.name
        if name in SKIP or name.endswith((".en.html", ".ar.html", ".zh.html", ".tr.html", ".ru.html", ".pt.html", ".es.html", ".fr.html", ".de.html")):
            continue
        src = seo_titles.plain(fa_only.restore(path.read_text(encoding="utf-8")))
        if 'name="robots" content="noindex' in src:
            continue
        parser = Text()
        parser.feed(src)
        body = " ".join("".join(parser.parts).split())

        title_tag = clean(re.search(r"<title>(.*?)</title>", src, re.S).group(1)) if "<title>" in src else name
        segs = [s.strip() for s in title_tag.split("|") if s.strip()]
        brand = {"ditoman", "ditoman learn", "iranian companies", "what iran has"}
        core = [x for x in segs if x.lower() not in brand] or segs or [name]
        fa_title = ""
        m = re.match(r"^(.*?)\s*\(([^)]*[\u0600-\u06FF][^)]*)\)\s*$", core[0])
        if m:  # company pages: "Kalleh (کاله)"
            core[0], fa_title = m.group(1).strip(), m.group(2).strip()
        en_parts = [x for x in core if not FA.search(x)]
        en_title = ": ".join(en_parts[:2]) if en_parts else core[0]
        fa_title = fa_title or next((x for x in core if FA.search(x)), "")
        if not fa_title:
            fa_title = next((h for h in parser.h1 if FA.search(h)), "")
        hand = META.get(name, {})   # hand-written titles (scripts/meta.json): the Persian <title> no longer carries the English one
        if hand.get("en", {}).get("title"):
            en_title = re.sub(r"\s*\|\s*Ditoman( Learn)?$", "", hand["en"]["title"])
        if hand.get("fa", {}).get("title"):
            fa_title = re.sub(r"\s*\|\s*(آموزش )?دیتومان$", "", hand["fa"]["title"])
        twin = ROOT / (name[:-5] + ".en.html")
        if FA.search(en_title) and twin.exists():
            # Persian-only <title> (2 Dec 2026): the English title comes from the English twin
            tt = re.search(r"<title>(.*?)</title>", seo_titles.plain(twin.read_text(encoding="utf-8")), re.S)
            if tt:
                parts = [x.strip() for x in clean(tt.group(1)).split("|") if x.strip() and x.strip().lower() not in brand]
                if parts and not FA.search(parts[0]):
                    en_title = parts[0]
        desc = meta(src, "description") or meta(src, "og:description")
        image = meta(src, "og:image").replace("https://ditoman.com/", "")
        if image.startswith("editorial/"):   # share picture is 16:9; the search list keeps the square cover shown on the page
            body_imgs = [u for u in re.findall(r'<img\b[^>]*\bsrc="([^"]+)"', src) if "logo" not in u and not u.startswith(("http", "data:", "brand/"))]
            image = body_imgs[0] if body_imgs else "og-site.jpg"

        if name in stories:
            en_title, fa_title = stories[name][:2]
        cat_fa, cat_en, kind = classify(name, src, stories, iran_pages)

        # Old reports may still have the site's general OG image even though their own cover is present.
        # Prefer the validated in-article image for search and homepage cards.
        if kind == "story" and (not image or image == "og-site.jpg" or image.startswith("editorial/_desk-")):
            from image_quality import valid
            main_match = re.search(r"<main\b[^>]*>(.*?)</main>", src, re.S)
            main_src = main_match.group(1) if main_match else ""
            for candidate in re.findall(r'<img\b[^>]*\bsrc="([^"]+)"', main_src):
                if candidate.startswith(("social/", "editorial/", "photos/")) and not candidate.startswith("editorial/_desk-") and valid(candidate):
                    image = candidate
                    break
        m_img = re.search(r'<img lang="en" src="([^"]+)"', src)
        image_en = m_img.group(1) if m_img else ""
        entries.append({
            "u": name if name != "index.html" else "./",
            "t": en_title,
            "f": fa_title,
            "c": cat_fa,
            "ce": cat_en,
            "k": kind,
            "d": desc[:400],
            "i": image,
            "ie": image_en,
            "x": body[:TEXT_LIMIT],
        })

    # topic tags (build_tags.py): their labels are searchable, so a tag link finds every article that carries it
    tagged = {}
    try:
        vocab = {t["slug"]: t for t in json.loads((ROOT / "data" / "tags.json").read_text(encoding="utf-8"))["tags"]}
        tagged = {k: [vocab[s] for s in v if s in vocab] for k, v in json.loads((ROOT / "data" / "tags-assigned.json").read_text(encoding="utf-8")).items()}
    except (FileNotFoundError, ValueError, KeyError):
        pass
    for e in entries:
        tg = tagged.get(e["u"] if e["u"] != "./" else "index.html")
        if tg:
            e["x"] = " ".join(f'{t["fa"]} {t["en"]}' for t in tg) + " " + e["x"]
    order = {"story": 0, "report": 0, "lesson": 1, "iran": 2, "company": 3, "page": 4}
    story_order = list(stories)
    # reports (no classic card) come after the classic stories, so search's "New on Ditoman" picks stay the same
    entries.sort(key=lambda e: (order[e["k"]], story_order.index(e["u"]) if e["u"] in stories else (len(story_order) if e["k"] == "report" else 0), e["u"]))
    out = ROOT / "search-index.json"
    out.write_text(json.dumps(entries, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    build_local_indexes(entries)
    update_report_archive(entries)
    update_digest_archives()
    print(f"{len(entries)} pages, {out.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
    # the front page and the topic pages are drawn from this index, so they are refreshed right after it
    import subprocess, sys
    front = ROOT / "scripts" / "build_front.py"
    if front.exists() and (ROOT / "classic.html").exists():
        subprocess.run([sys.executable, str(front), "--live"], check=True)
