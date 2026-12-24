"""Audit the local Pages output. No HTTP requests, including to external links."""
import hashlib
import json
import posixpath
import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from functools import lru_cache
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit
from protego import Protego

from lxml import html

sys.path.insert(0, str(Path(__file__).resolve().parent))
import descriptions  # noqa: E402

# The languages scripts/build_seo.py lists in the sitemaps (SITEMAP_LANGS there). Pages in other languages stay
# online but are left out on purpose, so they are not reported as missing from sitemap.xml.
# The harness runs from its own folder with the checked-out site as the working directory, so look there first.
def _sitemap_langs():
    for path in (Path.cwd() / "scripts" / "build_seo.py", Path(__file__).resolve().parents[1] / "build_seo.py"):
        try:
            m = re.search(r"^SITEMAP_LANGS\s*=\s*\{([^}]*)\}", path.read_text(encoding="utf-8"), re.M)
        except OSError:
            continue
        return set(re.findall(r'"([a-z]{2})"', m.group(1))) if m else None
    return None   # no list: every indexable page belongs in the sitemap


SITEMAP_LANGS = _sitemap_langs()


def page_lang(page):
    m = re.search(r"\.(en|ar|tr|ru|zh|pt|es|fr|de)\.html$", page)
    return m.group(1) if m else "fa"

root, out = map(Path, sys.argv[1:3])
origin = "https://ditoman.com/"
robots_text = (root / "robots.txt").read_text()
robots = Protego.parse(robots_text)
sitemaps = set(robots.sitemaps)
issues, external = set(), Counter()
docs, edges, anchors, ids, alternates = {}, defaultdict(set), [], {}, {}
groups = defaultdict(lambda: defaultdict(list))
snippets = {"fa": {}, "en": {}}   # {page: (description, its own text)} of the languages in search


def issue(kind, page, detail=""):
    issues.add((kind, page, detail))


@lru_cache(maxsize=100000)
def target(page, raw):
    url = urlsplit(urljoin(origin + page, raw))
    if url.scheme not in ("http", "https") or url.hostname not in ("ditoman.com", "www.ditoman.com"):
        return None, url.hostname or ""
    path = posixpath.normpath(unquote(url.path)).lstrip("/")
    if not path or (root / path).is_dir():
        path = posixpath.join(path, "index.html")
    return path, unquote(url.fragment)


def self_url(page):
    return origin + (page[:-10] if page.endswith("/index.html") or page == "index.html" else page)


maps = {}
for path in ("sitemap.xml", "news-sitemap.xml"):
    if origin + path not in sitemaps:
        issue("robots-sitemap", path)
    tree = ET.parse(root / path)
    if tree.getroot().tag != "{http://www.sitemaps.org/schemas/sitemap/0.9}urlset":
        issue("sitemap-format", path)
    entries = tree.findall("{*}url/{*}loc")
    if path == "sitemap.xml" and not entries:
        issue("sitemap-empty", path)
    maps[path] = set()
    for entry in entries:
        url = (entry.text or "").strip()
        dest, _ = target("", url)
        if not dest or not url.startswith(origin) or not (root / dest).is_file():
            issue("sitemap-target", path, url)
        if dest in maps[path]:
            issue("sitemap-duplicate", path, url)
        maps[path].add(dest)
        if not robots.can_fetch(url, "Googlebot"):
            issue("sitemap-robots", path, url)

def schema_nodes(value):
    nodes = value if isinstance(value, list) else [value]
    for node in nodes:
        if isinstance(node, dict):
            if "@type" in node:
                yield node
            if isinstance(node.get("@graph"),list):
                yield from schema_nodes(node["@graph"])


for file in sorted(root.rglob("*.html")):
    page = file.relative_to(root).as_posix()
    doc = html.fromstring(file.read_bytes(), parser=html.HTMLParser(encoding="utf-8"))
    directives = " ".join(doc.xpath('//meta[translate(@name,"ABCDEFGHIJKLMNOPQRSTUVWXYZ","abcdefghijklmnopqrstuvwxyz")="robots" or @name="googlebot"]/@content')).lower()
    redirect = bool(doc.xpath('//meta[translate(@http-equiv,"REFSH","refsh")="refresh"]'))
    indexable = (robots.can_fetch(self_url(page), "Googlebot") and not re.search(r'\b(noindex|none)\b', directives)
                 and not redirect and page != "404.html")
    docs[page] = indexable
    if not indexable:
        if page in maps["sitemap.xml"] or page in maps["news-sitemap.xml"]:
            issue("excluded-in-sitemap", page)
        continue
    if page not in maps["sitemap.xml"] and (SITEMAP_LANGS is None or page_lang(page) in SITEMAP_LANGS):
        issue("missing-in-sitemap", page)
    for field, query in (("title", "//head/title/text()"), ("description", '//head/meta[@name="description"]/@content')):
        vals = doc.xpath(query)
        if len(vals) != 1 or not vals[0].strip():
            issue(field, page)
        else:
            groups[field][" ".join(vals[0].split()).casefold()].append(page)
    if page_lang(page) in snippets and "/" not in page:
        desc = doc.xpath('//head/meta[@name="description"]/@content')
        own = doc.xpath('//head/title/text()|//main//text()[not(ancestor::style or ancestor::script)]')
        snippets[page_lang(page)][page] = (desc[0] if desc else "", " ".join(own))
    canonical = doc.xpath('//link[@rel="canonical"]/@href')
    if canonical != [self_url(page)]:
        issue("canonical", page, " ".join(canonical))
    ids[page] = set(doc.xpath('//*[@id]/@id|//a[@name]/@name'))
    alts = {}
    for link in doc.xpath('//link[@hreflang]'):
        lang = link.get("hreflang")
        dest, _ = target(page, link.get("href", ""))
        if lang in alts or not dest or link.get("rel") != "alternate" or not link.get("href","").startswith(origin):
            issue("hreflang-invalid", page, lang)
        alts[lang] = dest
    alternates[page] = alts, doc.get("lang", "").lower()
    scripts = doc.xpath('//script[@type="application/ld+json"]')
    if not scripts:
        issue("jsonld-missing", page)
    for script in scripts:
        try:
            value = json.loads(script.text or "")
            nodes = value if isinstance(value, list) else [value]
            if not nodes or not all(isinstance(n, dict) and ("@type" in n or n.get("@graph")) for n in nodes):
                issue("jsonld-shape", page)
            for node in schema_nodes(value):
                types = node.get("@type", [])
                types = types if isinstance(types,list) else [types]
                if "BreadcrumbList" in types:
                    items=node.get("itemListElement",[])
                    if not isinstance(items,list) or not items or not all(isinstance(item,dict) and
                        item.get("position")==i and item.get("name") for i,item in enumerate(items,1)):
                        issue("jsonld-breadcrumb",page)
                if any(t in ("WebPage","CollectionPage","AboutPage") for t in types):
                    if node.get("url") and node["url"] != self_url(page):
                        issue("jsonld-page-url",page)
                    if node.get("inLanguage") and node["inLanguage"] != doc.get("lang"):
                        issue("jsonld-page-language",page)
                if any(t in ("Article","NewsArticle","BlogPosting") for t in types):
                    for key in ("headline","datePublished","image","author"):
                        if not node.get(key):
                            issue("jsonld-article-field",page,key)
        except ValueError:
            issue("jsonld-invalid", page)
    if len(doc.xpath("//h1")) != 1:
        issue("h1-count", page)
    mains = doc.xpath("//main")
    if mains:
        words = " ".join(" ".join(mains[0].xpath('.//text()[not(ancestor::style or ancestor::script)]')).split()).casefold()
        if len(words) >= 100:
            groups["content"][hashlib.sha256(words.encode()).hexdigest()].append(page)
    for el in doc.xpath('//a[@href]|//img[@src]|//script[@src]|//iframe[@src]|//source[@src]|//link[@href and (@rel="stylesheet" or @rel="icon")]'):
        raw = el.get("href", el.get("src","")).strip()
        if raw.startswith(("data:", "javascript:", "tel:", "mailto:", "blob:")):
            continue
        dest, fragment = target(page, raw)
        if dest is None:
            if fragment:
                external[fragment] += 1
            continue
        if not (root / dest).is_file():
            issue("broken-" + el.tag, page, dest)
        elif el.tag == "a":
            if dest != page:
                edges[page].add(dest)
            if fragment and dest.endswith(".html") and not fragment.startswith(":~:"):
                anchors.append((page, dest, fragment))
for page, (alts, lang) in alternates.items():
    if alts and alts.get(lang) != page:
        issue("hreflang-self", page, lang)
    if not alts and re.search(r'\.(en|de|es|fr|pt|tr|zh|ar|ru)\.html$', page):
        issue("hreflang-missing", page)
    for code, dest in alts.items():
        if dest not in alternates:
            issue("hreflang-target", page, str(dest))
        elif code != "x-default":
            other, other_lang = alternates[dest]
            if other_lang != code or other.get(lang) != page:
                issue("hreflang-reciprocity", page, code)
for page, dest, fragment in anchors:
    if dest in ids and fragment not in ids[dest]:
        issue("broken-fragment", page, dest + "#" + fragment)
for field, by_text in groups.items():
    for pages in by_text.values():
        if len(pages) > 1:
            for page in pages:
                issue("duplicate-" + field, page)
for pages in snippets.values():
    for group in descriptions.shared(pages):
        for page in group:
            issue("description-shared", page, " ".join(p for p in group if p != page))
    for page, owner in descriptions.foreign(pages):
        issue("description-of-another-page", page, owner)
reachable, queue = set(), ["index.html"]
while queue:
    page = queue.pop()
    if page not in reachable:
        reachable.add(page)
        queue.extend(edges[page] - reachable)
linked = {dest for targets in edges.values() for dest in targets}
for page, indexable in docs.items():
    if indexable and page != "index.html" and page not in linked:
        issue("no-incoming-page-link", page)
    if indexable and page not in reachable:
        issue("unreachable-from-home", page)
for page in ("index.html", "prices.html", "learn.html", "iran.html", "books.html"):
    if not docs.get(page):
        issue("core-not-indexable", page)
result = dict(html=len(docs), indexable=sum(docs.values()), sitemap=len(maps["sitemap.xml"]),
              news=len(maps["news-sitemap.xml"]), external_hosts=dict(external), issues=sorted(issues))
(out / "seo.json").write_text(json.dumps(result, ensure_ascii=False))
print("HTML", result["html"], "eligible", result["indexable"], "sitemap", result["sitemap"], "news", result["news"])
print(dict(Counter(i[0] for i in issues)))
