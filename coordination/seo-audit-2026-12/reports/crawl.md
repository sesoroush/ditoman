# Crawlability, indexability, sitemaps, canonicals, duplicate URLs - ditoman.com

Audit date: 24 Dec 2026 (UTC). Tree audited: /home/user/ditoman at HEAD e21c8472 (main 846c5327 "Update search metadata" + audit notes, no site change).
Root pages in this tree: 2,693 (*.html): 1,127 fa, 1,126 en, 440 other editions (55 x 8). The task text says 2,670; ten book pairs were added since.
Everything below was measured over ALL pages unless a sample is named. Scripts and raw data are in this directory
(crawl/).

Live requests used: about 70 (sequential, curl through the proxy).

## 0. Tools in this directory

| File | What it does |
|---|---|
| parse_all.py -> pages.json | lxml parse of every root page: robots, canonical, og:url, hreflang, feeds, refresh, every `<a href>` |
| analyse1.py | canonical / robots / sitemap set comparison, lastmod histogram -> sitemap_rows.json |
| analyse_links.py -> link_analysis.json | classifies every internal link of the 2,220 indexable fa/en pages |
| published.py -> published_files.json | emulates the Jekyll exclude list of _config.yml: what is published |
| refs_check.py | every src/href/srcset/og:image of fa/en pages against missing or unpublished files |
| gitlog.txt, gitadds.txt, gitdates.json | `git log --name-only` (read-only, GIT_NO_LAZY_FETCH=1), used for lastmod and timing |
| metadata_window.tsv | per new page: minutes from its first commit to the first "Update search metadata" commit touching it |
| lastmod_pair_mismatch.tsv | 167 fa/en pairs whose sitemap lastmod differ |
| rendered_markdown_urls.tsv | the 803 markdown files and the HTML URL GitHub Pages renders for each |
| redirect_test.js | Playwright test of the lang.js language redirect with four user agents |
| live.sh | curl wrapper used for the live checks |
| index_html_links_pages.txt, false_price_lastmod_pages.txt, query_urls.json | lists for findings below |

## 1. Baseline (measured)

| Item | Result |
|---|---|
| Indexable pages | 1,110 fa + 1,110 en + 8 other-language homepages = 2,228 |
| noindex pages | 432 other-edition pages (noindex, follow); 30 guides fa/en (noindex, nofollow); classic.html + classic.en.html (noindex, follow); 404.html (noindex) |
| Canonical | every page except 404.html has exactly one, in `<head>`, absolute https, self-referential, equal to og:url. One exception: classic.html -> https://ditoman.com/ |
| robots meta | exactly one per page |
| meta refresh / `<base>` | none |
| sitemap.xml | 2,230 URLs = 2,220 fa/en + 8 homepages + 2 PDFs; set-equal to the indexable pages (0 missing, 0 noindex, 0 non-canonical); 228 KB; well-formed; live copy byte-identical to the repository |
| news-sitemap.xml | 38 URLs, well-formed, correct namespaces, publication dates within 48 h |
| hreflang | 1,125 fa/en pairs reciprocal + x-default (fa); 8 other homepages + index + index.en in one 10-language cluster; 432 noindex pages carry none; no target missing |
| Feeds | feed.xml / feed.en.xml (62 items each), declared with rel=alternate on all 2,252 fa/en pages |
| IndexNow | key file /f07a9f4a237067a2126da70440e37a06.txt is 32 bytes = the key, 200 live |
| References to missing or unpublished files from fa/en pages | 0 missing, 0 excluded (refs_check.py over 2,253 pages) |

### Live URL variants (curl, 24 Dec 2026 04:42 UTC)

| Request | Result |
|---|---|
| https://ditoman.com/ , /index.html , /index | 200, same 58,206-byte body; canonical https://ditoman.com/ |
| /usd-price , /usd-price.html , ?lang=en , ?utm_source=telegram | 200, same body; canonical /usd-price.html |
| /usd-price/ (trailing slash), /USD-PRICE.html (upper case) | 404 |
| http://ditoman.com/... , https://www.ditoman.com/... , http://www.ditoman.com/ | one 301 to https://ditoman.com/... |
| /this-page-does-not-exist-xyz(.html) | HTTP 404, body = 404.html (noindex) : no soft 404 |
| /404.html , /404 | 200 with noindex |
| /scripts/build_seo.py , /coordination/CHANGELOG.md , /preview/ , /_config.yml | 404 (not published) |
| /data/links.json , /search-index.json (1.07 MB gzip, 4.37 MB raw) , /pdf/*.pdf | 200 |
| /telegram/2026-10-26-01-welcome.md | 200 text/markdown (disallowed in robots.txt) |
| /telegram/2026-10-26-01-welcome.html and the same without extension | 200 text/html (see CR-01) |

Internal links pointing at a non-canonical variant (2,220 indexable fa/en pages): extensionless 0; absolute http 0; www 0;
`index.html` 807 (CR-07); `?lang=` 5 links on 3 pages; `?q=`/`?style=`/`?field=`/`?group=` 2,985 links to 97 distinct URLs (CR-10).

## 2. Findings

### CR-01 (high) GitHub Pages renders 803 markdown source files as indexable HTML pages

Measured:
- published.py: 803 `.md` files are inside the published tree: telegram/ 511, telegram/en/ 71, telegram/drafts/ 5, telegram/site/ 1,
  data/series/ 209, drafts/ 5, brand/README.md 1 (5.8 MB). List with URLs: rendered_markdown_urls.tsv.
- Live: each is served twice, raw (`.md`, text/markdown) and rendered (`.html` and extensionless, text/html, Jekyll v3.10.0 with the
  default theme and jekyll-seo-tag). Checked live, all 200: /telegram/2026-10-26-01-welcome.html, /telegram/en/2026-10-27-01-lesson08.html,
  /telegram/2026-12-17-10-world.html, /data/series/tarif/02-who-pays-the-tariff/article-fa.html and article-en.html,
  /data/series/standalone/iran-medtech-opportunity/article-en.html, /drafts/2026-12-18/telegram-iran-digital-economy-summit-1405.html,
  /brand/ and /data/series/ (README.md becomes the folder index).
- The rendered pages carry `<link rel="canonical">` to themselves, no robots meta, `<html lang="en-US">` (also for Persian text),
  and for the Telegram posts the same title "ditoman | Official Ditoman website" and description "Official Ditoman website".
- data/series/**/article-fa.md and article-en.md are the full texts of published reports, so these are full duplicates of real
  article pages (example title live: "Beyond the dental chair: Iran's medical-device opportunity | ditoman").
- drafts/ and telegram/drafts/ are unpublished drafts, publicly readable.
- Relative links inside the rendered pages resolve under their folder (for example `health.en.html` under
  /data/series/standalone/iran-medtech-opportunity/), which gives 404 addresses.
- robots.txt only has `Disallow: /telegram/*.md$`: it blocks the raw `.md` files of telegram/ and nothing else. The rendered `.html`
  twins, data/series and drafts are open.
- Inferred, not measured: that Google knows these addresses. The robots.txt comment and commit 7b5602fe (10 Dec 2026, "keep raw
  Telegram .md sources out of the crawl") show that Google had already found the telegram `.md` files. No root page links to them
  (0 links found), so how they were found cannot be seen from here. Search Console is needed to count them.

Root cause: _config.yml has no rule for markdown. GitHub Pages always loads jekyll-optional-front-matter, jekyll-readme-index,
jekyll-relative-links and jekyll-seo-tag, so every `.md` without front matter becomes a page. The exclude list (written by
scripts/pages_trim.py between the pages-trim markers, and the fixed lines after `# pages-trim:end` at _config.yml:2459) covers
pictures and scripts only.

Fix (config, outside the pages-trim markers so pages_trim.py keeps it): add to the fixed part of `exclude:`
`"drafts/"`, `"data/series/"`, `"telegram/drafts/"`, `"telegram/en/"`, `"telegram/site/"`, `"telegram/*.md"`, `"brand/README.md"`.
The builders and the Telegram workflow read the repository checkout, not the published site (no page, script or style sheet
references these paths: checked with grep over *.html, *.js, *.css). Alternative with the same effect on the rendered pages:
`markdown_ext: "markdown,mkdown,mkdn,mkd"` in _config.yml, which makes `.md` plain static files; then also widen robots.txt to
`Disallow: /*.md$`. Verify with the test mode of .github/workflows/pages.yml (a branch named claude/*pages* builds and compares
the file list) that the 803 `.html` outputs disappear and nothing else changes. After the fix the URLs return 404 and drop out.

### CR-02 (medium) New pages are live for a median of about half an hour without canonical, robots, Open Graph and JSON-LD, and are not in the sitemaps

How the window arises:
- A push of `*.html` to main by a person or a Claude session starts seo.yml at once; pushes made with the workflow token
  (prices, home page, Telegram) start nothing and wait for the schedule (`40 3,7,11,15,19,23 * * *` and `23 1 * * *`).
- seo.yml runs every builder before the single commit step (.github/workflows/seo.yml:60-106): a light run takes about 10 minutes
  (comment at line 54). Runs are serialised (concurrency group, cancel-in-progress false). If main moved under the run it does not
  push and starts itself again, at most twice.
- GitHub Pages then publishes: the metadata commit of 04:24:13 UTC was live at 04:29:24 (Last-Modified header), about 5 minutes.
- Book summaries are the clearest case. scripts/books/build.py:106 removes the whole `seo:start..seo:end` block from the template
  head, so `<slug>.html` is pushed with no canonical, no robots meta, no og/twitter tags and no JSON-LD. The head is copied from
  book-stop-letting-everything-affect-you.html (build.py:18, 75) with the slug replaced, so its hreflang block already names
  `<slug>.en.html`, which does not exist until build_en_pages.py runs in the upkeep (the bot added 163 `.en.html` files since 10 Dec).
  The same commit adds the link on books.html, so the page is reachable at once.

Measured (gitlog.txt, gitadds.txt; committer times, pages first added since 10 Dec 2026 by non-bot commits):

| Pages | n | median | p75 | p90 | max | share over 60 min |
|---|---|---|---|---|---|---|
| book-*.html: first commit -> next commit that rewrites sitemap.xml | 168 | 33 min | 59 min | 212 min | 550 min | 23% |
| other fa pages (reports, companies): same | 222 | 27 min | 69 min | 209 min | 864 min | 31% |
| any fa page: first commit -> first metadata commit touching that page (metadata_window.tsv) | 389 | 35 min | 64 min | 145 min | 1,597 min | - |

Add about 5 minutes of Pages publishing on both ends. Limits of the measurement: committer time is not push time, and a page pushed
with its metadata already built locally shows a long "window" in the third row without being incomplete; the first two rows
(sitemap, news sitemap, IndexNow listing) do not have that problem.

Can a page be crawled in the incomplete state: yes. It is published by the Pages build of its own push, linked from books.html or
the home page (home.yml runs on the same push), has no noindex, and nothing asks crawlers to wait. In that state Google would see no
canonical (it then chooses itself, normally the same URL), no Article/Book markup, and an hreflang alternate that returns 404. The
exposure per page is short; the sitemap/news-sitemap delay matters more for news (a report enters news-sitemap.xml only after the run).

Fix: (a) scripts/books/build.py: keep three static tags in the head it writes, `<link rel="canonical" href="https://ditoman.com/<slug>.html" />`,
`<meta name="robots" content="max-image-preview:large" />` and og:url/og:type; build_seo.process() leaves existing ones alone
(`want()` at build_seo.py:586-589 adds a tag only when its marker is absent), and drop the hreflang block until the twin exists
(hl.put adds it in the run). (b) seo.yml: commit and push page metadata, sitemap.xml and news-sitemap.xml right after the
"Build metadata and sitemap" step, and let thumbnails, search index, cross-links, trim and checks follow in a second commit; the
sitemaps then lag by the build_seo time instead of the whole chain.

### CR-03 (medium) sitemap lastmod is wrong for the pages robots update, for English twins and for 14 pages caught by a file pattern

The rule itself is good (build_seo.py:150-184 `_edit_map` / `human_date`: only commits by people touching fewer than 80 files count)
and for 1,252 pages with JSON-LD the sitemap lastmod equals dateModified. Measured exceptions:

1. Home pages. `/` and /index.en.html have lastmod 2026-12-22, but home.yml (ditoman-bot, "Home page: newest articles first")
   rewrote index.html 35 times and index.en.html 37 times after that date (bot commits are ignored by `_edit_map`).
2. English twins of data pages. `DATA_SOURCES` (build_seo.py:69) is keyed by Persian names only: prices.html 2026-12-24 but
   prices.en.html 2026-12-21; calendar.html 2026-12-23 but calendar.en.html 2026-12-18.
3. Hubs fed by daily data with no data source listed: press.html and world.html 2026-12-08, shorts.html 2026-12-05, while press/,
   world/ and shorts/ last changed on 2026-12-23.
4. False freshness. build_seo.py:71 uses `ROOT.glob("*-price*.html")` to find the price pages; it also matches 7 reports and
   book summaries (14 files, false_price_lastmod_pages.txt): battery-price-storage-rise-2026, book-the-price-is-wrong,
   book-the-price-of-inequality, book-the-price-of-motherhood, book-the-price-of-time, china-factory-slowdown-iran-prices,
   negative-electricity-prices. Their lastmod is the day of the last market/series commit (2026-12-23) while their dateModified is
   2026-12-11..16. These 14 are also re-sent to IndexNow on every run (CR-06).
5. English twins in general. `add()` (build_seo.py:694-699) dates X.en.html by its own history, but X.en.html is written by the
   bot from X.html. 167 of 1,110 pairs have different lastmod; in 108 the English one is older (29 by more than 7 days, for example
   hangang 2026-12-23 / 2026-11-12). Whether the English text changed in each of those edits was not measured (old blobs are not
   available here); the structural point is that an edit of the English text can never move the English lastmod or dateModified.

Not a problem: the 418 atlas pages share 2026-12-08 (the day of their data file, build_seo.py:691), book batches share their
publication days. These are real dates.

Fix (script): build_seo.py: take the price pages from build_price_pages.py's asset list instead of the glob; key DATA_SOURCES by
base name (`base_of(rel)`) and add press/index.json, world/index.json, shorts/index.json, calendar/index.json; for index.html and
index.en.html use the newest `first_time()` of the listed stories or the date in data/front.json; for X.en.html record the day in
data/content-edits.json (already read at build_seo.py:170) when build_en_pages.py writes a changed visible text.

### CR-04 (medium) 132 article PDFs (138 MB) are crawlable, text-based duplicates of Persian reports

Measured: pdf/ holds 132 PDFs, 138.4 MB (median 0.87 MB, largest 9.4 MB); all root HTML of the site is 178 MB. pdftotext extracts the
full article text (2,755 words from pdf/ai-chips-cloud-access.pdf) and each PDF has its own title metadata. 18 static links on 18 pages to 9 of them
(`<a href="pdf/...pdf" download>`) and a download link that share.js:122-135 inserts on every Persian report listed in pdf/index.json (132 slugs).
robots.txt has no rule for /pdf/. GitHub Pages cannot send `X-Robots-Tag` or a `Link: rel=canonical` header, so a PDF cannot be
noindexed or canonicalised to its report. Not measured: whether Google has indexed any (Search Console).

Root cause: robots.txt (hand-maintained); scripts/make_pdf.py writes the files.
Fix: add `Disallow: /pdf/*.pdf$` to robots.txt (pdf/index.json stays fetchable for the button). The two whitepapers at the root stay
crawlable and in the sitemap. If the manager wants PDFs in search, leave it and accept the duplication.

### CR-05 (medium) The language redirect in lang.js sends Google's test tools from every Persian page to the English page

Measured (redirect_test.js, Chromium, locale en-US, local server): with the user agents of Google-InspectionTool and GoogleOther,
/usd-price.html and /index.html end on usd-price.en.html and index.en.html (location.replace). With the Googlebot smartphone
user agent they stay. Root cause: lang.js:233-259 redirects a first visit by browser language and exempts user agents matching
`/bot|crawl|spider|slurp|preview|lighthouse|headless|.../` (line 239); "Google-InspectionTool", "GoogleOther",
"Mediapartners-Google" and "FeedFetcher-Google" contain none of those words.

Effect: Googlebot indexing is not affected. Search Console "Test live URL", the Rich Results Test and GoogleOther fetches of a
Persian URL show the English page, its canonical and its structured data, so a check of a Persian page reports on the wrong
document. Fix (script, invisible): add `google-inspectiontool|googleother|mediapartners-google|feedfetcher|google-read-aloud` to
the pattern at lang.js:239.

### CR-06 (low) IndexNow: the same URLs are re-sent on every run, and 2 minutes after the push

.github/workflows/seo.yml:156-170: after the commit step the job sleeps 120 s and posts every sitemap URL whose lastmod is within
2 days. Today that is 205 URLs (24 + 137 + 44). The step runs on each of the 7 scheduled runs a day and on every push run
(8 to 24 metadata commits a day between 14 and 23 Dec), also when the push failed (`not_pushed` exits 0) and on a
workflow_dispatch from another branch. Pages publishing took about 5 minutes for the last commit, so the ping arrives before the
new version is live. IndexNow asks for changed URLs only; repeated submissions of unchanged URLs can be throttled (HTTP 429) or
ignored. The response code is printed but not checked.

Fix: send only the URLs whose file changed in this run's commit (`git diff --name-only HEAD~1 -- '*.html'` mapped through the
sitemap), skip the step when nothing was pushed or the ref is not main, and wait for the Pages deployment (poll the URL's
Last-Modified, or move the ping to the end of pages.yml).

### CR-07 (low) 807 internal links point to /index.html instead of /; 201 English atlas pages send their footer logo to the Persian home

analyse_links.py: 807 pages have one link each to `index.html` (list: index_html_links_pages.txt).
- 581 Persian reports: `<a class="button" href="index.html">خانه</a>` in the article template (hand-written pages).
- 25 Persian pages: `<a href="index.html">` (authors.html and similar).
- 201 English markets-atlas pages: `<a class="fo-logo" href="index.html">`: scripts/nav_v2.py:333-334 rewrites the logo link to `/`
  on Persian pages only, and atlas English pages are written by build_markets_atlas.py, not by build_en_pages.py, so the link stays
  and leads English readers and crawlers to the Persian home page. Other English pages use index.en.html.
/index.html is a 200 duplicate of / (canonical handles it), so this is a consistency fix: nav_v2.py: `/` for fa, `index.en.html`
for en; build_chrome.py or build_seo.process(): replace `href="index.html"` by `href="/"` on Persian pages.

### CR-08 (low) classic.html: noindex together with a canonical to the home page

classic.html has `noindex, follow` and `<link rel="canonical" href="https://ditoman.com/" />` (also og:url); classic.en.html is
self-canonical. scripts/build_front.py:2283-2292 (`keep_classic`) copies the old home page with its canonical; build_seo.process()
keeps an existing canonical. Google advises against mixing noindex with a canonical to another URL; here the other URL is the home
page. No indexable page links to classic.html. Fix: self-referential canonical and og:url on classic.html.

### CR-09 (low) Two standalone tool pages in editorial/ have no canonical, robots or description

editorial/ai-riemann-hypothesis-science-2026/prime-lab.html and editorial/yalda-night-economy-1405/calculator.html are published
(200 live), linked with plain `<a href>` from 4 pages, indexable, with a title and no canonical, description or robots tag.
build_seo.py only processes root pages (`ROOT.glob("*.html")`, line 813). Fix: add `<meta name="robots" content="noindex, follow">`
to both (they are parts of their report), or a canonical to the parent report.

### CR-10 (low) Topic tags are 63 parameter URLs of posts.html

2,955 links on 1,216 pages go to `posts.html?q=<tag>` / `posts.en.html?q=<tag>` (30 + 33 distinct URLs, query_urls.json), 28 more
to art-works/art-artists `?style=`/`?field=`/`?group=`. Each is the full posts page with canonical posts.html; search.js:356-357
opens the search overlay for `?q=` and loads search-index.json (4.37 MB). Canonicals neutralise the duplicates, so the cost is 97
extra crawled URLs and no indexable landing page per topic (the internal-links audit owns that question). No change needed for
indexing; do not block them in robots.txt (the canonical would stop being read).

### CR-11 (low) Housekeeping in robots.txt, the published tree and 404.html

- `Disallow: /preview/` and `Disallow: /scripts/` protect folders that are not published at all (live 404); harmless.
- data/ is published whole: 2,466 files, 67.5 MB (1,132 JSON, 749 jpg, 224 txt, 209 md, 102 png, 40 csv). The only file a page uses
  is data/iran/markets-atlas-world.svg (markets-atlas.html, markets-atlas.en.html). No page links to the rest, so it costs
  published size (limit 1 GB, now 861 MB by published.py) more than crawl budget.
- JSON that pages fetch while rendering must stay crawlable: market/*.json, press/index.json, world/index.json, shorts/index.json,
  calendar/index.json, telegram/feed.json, pdf/index.json, search-index.json, search-local/*.json. Do not disallow them.
- 404.html loads `fonts.css`, `theme.css`, `lang.js`, `search.js` by relative path; on a 404 below the root (for example under
  /telegram/ or /data/) these four requests are 404 as well. Use root-relative paths (`/theme.css`).

### CR-12 (info) The eight other editions

440 pages, 24.8 MB (14% of all HTML bytes). 432 are `noindex, follow` without hreflang; the 8 homepages are indexable, in the
sitemap and in the homepage hreflang cluster. Every fa/en page links to the 8 homepages in the footer (17,760 links) and to no
inner page of those editions (0 links); the inner pages are reached from their own homepage. They link back to en (19,341 links)
and fa (2,768). This matches the manager's decision; Google re-crawls noindex pages less and less. Nothing to change.

### CR-13 (info) Sitemap structure

2,230 URLs and 228 KB against limits of 50,000 URLs and 50 MB: no sitemap index is needed. hreflang is in the pages, so
`xhtml:link` entries would be redundant. Image sitemap entries are optional here because report pictures are plain `<img>` in the
HTML. The two PDFs listed (whitepaper-v5.pdf, whitepaper-v5-fa.pdf) exist and return 200.

### Noindex set (reviewed)

| Pages | Directive | Source | Inbound links from indexable fa/en pages |
|---|---|---|---|
| 432 other-edition pages | noindex, follow | build_seo.py:606-611 | 0 (only from their homepages) |
| guides*.html, guide-sayad-cheque.html (15 fa + 15 en) | noindex, nofollow | build_guides.py:21 / build_front.py:1615 (draft mode) | 4 (housing.html, housing.en.html, iran-housing-paradox-stagflation-1405.html and .en -> guides-property) |
| classic.html, classic.en.html | noindex, follow | build_front.py:2291 | 0 |
| 404.html | noindex | hand-written | - |

All intentional. `nofollow` on the guides means their own links pass nothing; when the guides go live both words must go
(build_guides.py --live does that). The guides still carry hreflang and canonical, which is harmless.

## 3. Not measurable from here

- Which of the URLs in CR-01 and CR-04 Google has crawled or indexed (Search Console, Pages report, filter by /telegram/, /data/, /drafts/, /pdf/).
- Whether both sitemaps are submitted and read without errors in Search Console.
- IndexNow acceptance (Bing Webmaster Tools); the workflow only prints the HTTP code.
- Exact push times and failed or retried runs of Search upkeep (GitHub Actions run history).
