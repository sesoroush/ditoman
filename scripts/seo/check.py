"""SEO guard, run by .github/workflows/seo.yml after the build: prints warnings (never fails the build)
for pages that miss the basics: title, description, canonical, an H1, a Persian title on Persian pages,
an English title on English pages, and <img> without alt."""
import html, pathlib, re, sys, collections, datetime, xml.etree.ElementTree as ET
from html.parser import HTMLParser
from urllib.parse import urljoin, urlsplit, unquote

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "preflight"))
import descriptions  # noqa: E402
FA = re.compile(r"[؀-ۿ]")
LANG = re.compile(r"\.(en|ar|tr|ru|zh|pt|es|fr|de)\.html$")
BASE = "https://ditoman.com/"
NS = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
NEWS = "{http://www.google.com/schemas/sitemap-news/0.9}"


class Head(HTMLParser):
    def __init__(self, src):
        super().__init__(convert_charrefs=True)
        self.noindex, self.canonicals, self.alternates = False, [], {}
        match = re.search(r"<head\b[^>]*>(.*?)</head\s*>", src, re.I | re.S)
        self.feed(match.group(1) if match else "")
        self.close()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "meta" and (a.get("name") or "").strip().lower() in {"robots", "googlebot"}:
            values = re.split(r"[\s,]+", (a.get("content") or "").lower())
            self.noindex |= bool({"noindex", "none"}.intersection(values))
        if tag == "link":
            rel = (a.get("rel") or "").lower().split()
            if "canonical" in rel and a.get("href"):
                self.canonicals.append(a["href"])
            if "alternate" in rel and a.get("hreflang") and a.get("href"):
                self.alternates[a["hreflang"].lower()] = a["href"]


def local_file(url):
    loc = urlsplit(url)
    if loc.scheme != "https" or loc.netloc != "ditoman.com" or loc.fragment or loc.query:
        return None
    target = (ROOT / (unquote(loc.path).lstrip("/") or "index.html")).resolve()
    return target if target.is_relative_to(ROOT) else None


def audit_sitemaps(heads, now):
    problems = []
    ordinary = set()
    for filename in ("sitemap.xml", "news-sitemap.xml"):
        try:
            rows = ET.parse(ROOT / filename).getroot().findall(NS + "url")
        except (OSError, ET.ParseError) as exc:
            problems.append((filename, f"cannot read sitemap: {exc}"))
            continue
        urls = [row.findtext(NS + "loc", "") for row in rows]
        for loc, count in collections.Counter(urls).items():
            if count > 1:
                problems.append((filename, f"duplicate URL ({count}): {loc}"))
        for row, loc in zip(rows, urls):
            path = local_file(loc)
            if path is None or not path.is_file():
                problems.append((filename, f"missing or invalid URL: {loc}"))
                continue
            if filename == "sitemap.xml":
                ordinary.add(loc)
            elif loc not in ordinary:
                problems.append((filename, f"news URL absent from main sitemap: {loc}"))
            if path.suffix == ".html":
                head = heads.get(path.name)
                if head is None:
                    problems.append((filename, f"HTML metadata unavailable: {loc}"))
                elif head.noindex:
                    problems.append((filename, f"noindex URL listed: {loc}"))
                elif len(head.canonicals) != 1 or urljoin(loc, head.canonicals[0]) != loc:
                    problems.append((filename, f"canonical disagrees with sitemap: {loc} -> {head.canonicals}"))
            if filename == "news-sitemap.xml":
                date = row.findtext(".//" + NEWS + "publication_date", "")
                try:
                    stamp = datetime.datetime.fromisoformat(date.replace("Z", "+00:00"))
                    if stamp.tzinfo is None:
                        stamp = stamp.replace(tzinfo=datetime.timezone.utc)
                    # Allow ten minutes for the other build steps after the news sitemap was written.
                    if stamp < now - datetime.timedelta(hours=48, minutes=10) or stamp > now:
                        problems.append((filename, f"news date outside window: {loc} ({date})"))
                except ValueError:
                    problems.append((filename, f"invalid news date: {loc} ({date})"))
        print(f"{filename}: {len(urls)} entries / {len(set(urls))} unique")
    # Only flag hreflang links between indexable, submitted HTML editions.
    for loc in sorted(ordinary):
        path = local_file(loc)
        head = heads.get(path.name) if path else None
        if not head:
            continue
        for lang, href in head.alternates.items():
            dest = urljoin(loc, href)
            if dest not in ordinary:
                problems.append((path.name, f"hreflang {lang} not in main sitemap: {dest}"))
                continue
            other_path = local_file(dest)
            other = heads.get(other_path.name) if other_path else None
            if other and loc not in {urljoin(dest, u) for u in other.alternates.values()}:
                problems.append((path.name, f"missing reciprocal hreflang from {dest}"))
    return problems


warn = []
heads = {}
snippets = {"fa": {}, "en": {}}   # {page: (description, its own text)}, for the shared or misplaced descriptions
for p in sorted(ROOT.glob("*.html")):
    if p.name == "404.html":
        continue
    s = p.read_text(encoding="utf-8")
    head = heads[p.name] = Head(s)
    if head.noindex:
        continue
    t = re.search(r"<title>(.*?)</title>", s, re.S)
    title = t.group(1).strip() if t else ""
    lang = (LANG.search(p.name) or [None, "fa"])[1]
    if not title:
        warn.append((p.name, "no <title>"))
    elif lang == "fa" and any(x.strip() and not FA.search(x) for x in title.split("|")):
        warn.append((p.name, "an English part in the Persian title: " + title))
    elif lang in ("en", "tr", "pt", "es", "fr", "de") and FA.search(title):
        warn.append((p.name, "Persian in the title: " + title))
    dm = re.search(r'<meta\s+name="description"\s+content="([^"]*)"', s)
    # Chinese characters carry about two Latin characters of meaning each, so they count double here
    if not dm or len(dm.group(1)) + len(re.findall(r"[\u4e00-\u9fff]", dm.group(1))) < 30:
        warn.append((p.name, "no description (or shorter than 30 characters)"))
    if dm and lang in snippets:
        own = re.search(r"<main\b.*</main>", s, re.S)
        own = re.sub(r"<!--.*?-->|<(script|style|svg)\b.*?</\1>|<[^>]+>", " ", own.group(0) if own else "", flags=re.S)
        snippets[lang][p.name] = (html.unescape(dm.group(1)), html.unescape(title + " " + own))
    if 'rel="canonical"' not in s:
        warn.append((p.name, "no canonical"))
    if not re.search(r"<h1\b", s):
        warn.append((p.name, "no H1"))
    body = re.sub(r"<script\b.*?</script>", "", s, flags=re.S)
    noalt = [m for m in re.findall(r"<img\b[^>]*>", body) if " alt=" not in m]
    if noalt:
        warn.append((p.name, f"{len(noalt)} image(s) without an alt attribute"))
for pages in snippets.values():   # the preflight fails on these two; here they are printed, so publishing goes on
    for group in descriptions.shared(pages):
        warn.append((group[0], "the same description on: " + ", ".join(group)))
    for name, owner in descriptions.foreign(pages):
        warn.append((name, "the description belongs to " + owner))
sitemap_warnings = audit_sitemaps(heads, datetime.datetime.now(datetime.timezone.utc))
for name, msg in sitemap_warnings[:100]:
    print(f"::warning file={name}::{msg}")
print(f"Sitemap/indexability check: {len(sitemap_warnings)} warning(s) (first 100 shown)")
for name, msg in warn:
    print(f"::warning file={name}::{msg}")
print(f"SEO check: {len(warn)} warning(s)")
sys.exit(0)
