# Internal linking and site architecture audit - ditoman.com

Audit date: 24 Dec 2026 (UTC). Read-only. Tree audited: `/home/user/ditoman` at HEAD `e21c8472`
(main `846c5327` plus the merged work branch; it holds 2,693 root HTML files, 20 more than
`inventory.json`: ten new book summaries in fa and en that arrived with the merge. They are included).

Scope: Persian (X.html) and English (X.en.html) pages only. Indexable set used everywhere below:
1,110 fa + 1,110 en pages (no `noindex` in the robots meta).

## 0. How the numbers were produced (all files are in this directory)

| File | What it is |
|---|---|
| `extract.py` | parses all 2,253 fa/en root pages with lxml and writes every `<a href>` with its zone (header / footer / tags / storynav / breadcrumb-like nav / content), anchor text in the page language, rel, class, heading flag -> `links.jsonl` (258,667 links), `ids.jsonl`, `other.jsonl` |
| `load.py`, `fam.py` | href resolution and page-family classification |
| `analyze1.py` | missing targets, fragments, noindex targets, other editions, query URLs -> `edges.pkl` |
| `graph.py` | per-language graph, BFS depth, in-degree, PageRank (d=0.85, 60 iterations) -> `graph.pkl`, `graph_summary.txt` |
| `analyze2.py` | reproduces the headline numbers; writes `pages_fa.csv`, `pages_en.csv` (one row per page: family, depth, inbound, PageRank) |
| `render.js` | headless Chromium check of 4 pages on the local server (Googlebot smartphone UA) |
| `reports_hub_coverage.json`, `reports_not_on_any_hub.tsv` | hub coverage of every report |
| `reports_kind_report.json` | the 29 pages search-index.json marks `k="report"` |
| `xl_lesson_number_links.json`, `xl_anchor_target.csv` | automatic cross links of build_links.py |
| `self_links_wrong_target.json` | self links with a foreign anchor |
| `single_inbound_fa.txt`, `single_inbound_en.txt` | pages with exactly one in-content source page |
| `depth3plus_fa.txt`, `depth3plus_en.txt` | pages at click depth 3 or more |
| `external_links.json` | external hosts, http links, odd URLs |
| `live_*.html`, `live_books_en.gz` | 8 live fetches used as confirmation (9 requests in total) |

Zones: "chrome" = site header (including the `hidden` menu panel) + site footer. "content" = everything else
(main text, cards, tags nav, story nav, breadcrumb trails).

Measured vs inferred: every count below is measured over all pages unless the sentence says "inference".

## 1. The graph in numbers

| | fa | en |
|---|---|---|
| indexable pages | 1,110 | 1,110 |
| links per page, median / p90 / max | 111 / 135 / 1,516 (books.en.html) | same |
| chrome links per page | 40 header + 44 footer | 41 + 45 |
| orphans (no inbound link from any other indexable page of the language) | 1 | 1 |
| click depth from home, all links: 0 / 1 / 2 / 3 / unreachable | 1 / 89 / 990 / 29 / 1 | same |
| click depth, content links only: 1 / 2 / 3 / 4 / unreachable | 79 / 993 / 34 / 1 / 2 | same |
| pages at depth 4 or more | 0 (the orphan is unreachable) | 0 |
| pages with exactly one in-content source page | 280 | 275 |
| missing link targets | 1 file (2 links) | 1 file (2 links) |
| internal links with rel=nofollow | 0 | 0 |
| links to `?lang=` variants | 2 (one page) | 2 (one page) |

Depth 3 = 29 art-encyclopedia leaf pages (list in `depth3plus_*.txt`); they are well interlinked, nothing to fix.

### Inbound links by family (unique source pages, content zone only, fa; en is within +-1)

| family | pages | median | min | pages with <=1 source | pages with <=2 |
|---|---|---|---|---|---|
| hubs in the menu/footer | 30 | 22 (1,109 with chrome) | 0 | 3 | 5 |
| reports | 246 (+1 orphan) | 8 | 1 | 6 | 14 |
| books | 342 | 3 | 1 | 85 | 151 |
| lessons | 50 | 22.5 | 3 | 0 | 0 |
| company profiles | 168 | 3 | 1 | 2 | 51 |
| markets atlas | 200 | 1 | 1 | 185 | 197 |
| price pages | 16 | 13 | 3 | 0 | 0 |
| art encyclopedia | 42 | 3.5 | 2 | 0 | 10 |
| Iran navigator (iran-*) | 8 | 26.5 | 6 | 0 | 0 |
| author pages | 5 | 60 | 14 | 0 | 0 |

### Internal PageRank (all links, average page = 1.0)

- Top 30 in both languages are exactly the 30 pages linked from the menu and footer, all at 22.0-22.6:
  books, posts, markets-atlas, companies, markets, learn, index, photo-credits, iran, technology, lights-on,
  housing, prices, health, automotive, culture, about, editorial, bourse, tmn, account, learn-earn,
  iran-services, fact-check, shorts, world, navigator, contact, calendar, press.
  Together these 30 pages hold 60% of the internal PageRank; reports 14%, books 7.5%, companies 5%,
  atlas 4.4%, lessons 4.4%, price pages 1.2%.
- Bottom 30: the orphan report (0.15), then 28 art pages (0.17-0.20), then books (0.20).
  Bottom 200: 169 books, 30 art pages, 1 orphan.
- Content links only, top: companies (57), posts (40), iran-tourism (35, every atlas trail links it),
  markets-atlas (33), author-ma (26), learn (26), index (25), iran (23), then lesson01-lesson10 (5.6-12.2,
  inflated by finding L-01) and, in English, book-range.en.html at 8.3 (finding L-03).
- Full per-page table: `pages_fa.csv`, `pages_en.csv`.

### Hubs: are all items real links in the static HTML?

Yes. books.html links 342/342 book pages, companies.html 168/168, markets-atlas.html 200/200,
learn.html 50/50 lessons, prices.html 16/16 price pages, posts.html 246/246 reports
(12 visible + the rest inside `<details>`; all are `<a href>` in the HTML). No "load more", no data-href,
no onclick navigation: the only onclick elements are 2 legacy language buttons per page on 1,264 pages
(`showLanguage(...)`), which are not navigation.

### Heavy hubs

| page | raw bytes | gzip (level 6) | `<a>` | note |
|---|---|---|---|---|
| iran-industry-companies.html | 1,172,047 | 92,733 | 142 | 6,454 empty `data-fae` placeholders = 419,510 chars (fa_only.py) |
| books.en.html | 1,086,230 | 213,432 (live: 220,828) | 1,516 | carries the whole Persian shelf, see L-05 |
| iran.html | 843,752 | 148,810 | 630 | 2,912 placeholders = 189,280 chars; 206 KB inline script |
| books.html | 776,087 | 216,631 | 808 | 46 KB JSON-LD ItemList |
| iran-technology.html | 703,324 | 80,766 | 246 | 3,306 placeholders = 214,890 chars |
| iran-industry-companies.en.html | 668,846 | 41,220 | 145 | |
| iran.en.html | 623,358 | 100,383 | 632 | |
| markets-atlas.html | 384,034 | 57,151 | 630 | |
| companies.html | 273,551 | 54,594 | 289 | 820 placeholders |

Segmented alternatives: none for books (one page for all 342 books, grouped by topic with in-page anchors),
none for the atlas (one page), none for companies.html (iran-technology / iran-industry-companies are
sector lists but not a split of the directory). All items are reachable, so this is a weight problem,
not a reachability problem, except for the risk described in L-05.

## 2. Findings

### L-01 (high) build_links.py links the "Lesson 1 ... Lesson 10" takeaways of 335 book summaries to the crypto lessons

- Measured: of 4,396 automatic `class="xl"` links on fa pages, 3,327 have the anchor "درس N";
  3,281 of them sit on 335 book pages. English: 3,321 of 4,598, 3,278 on 335 book pages.
  That is 75% of all automatic cross links and 6,559 links in total.
- Example (live, `live_book_grit.html`): in the summary of "Grit",
  `<strong><a class="xl" href="lesson01.html">درس ۱</a>. علاقه و پشتکار</strong>` - lesson01 is "What is blockchain?".
  "Lesson 3. A larger purpose" links to "Why Bitcoin was created", and so on for 9-10 takeaways per book.
- Effect on the graph: lesson01.html has 373 content source pages, 335 of them books; lesson11.html has 36.
  Lessons 1-10 are the top content-PageRank pages after the hubs only because of these links.
- Root cause: `scripts/build_links.py:147-150` (LESSON patterns) and `:192-199` (the loop in `find()`).
  The comment says `"Lesson 13" in the text of another lesson links to that lesson`, but the code never
  checks that the source page is a lesson (`self_stem` is available in `find()`).
- Fix: run the LESSON rule only when `self_stem` matches `lesson\d+` (or the page is learn.html).
  The next full run of build_links.py removes the 6,559 links. Only 45 (fa) / 43 (en) such links are
  on lesson pages and stay.
- List of affected pages: `xl_lesson_number_links.json`.

### L-02 (high) 53 of 247 reports per language are on no hub at all, among them 27 of the 29 newest-style reports (kind "report")

- Measured (`reports_not_on_any_hub.tsv`): 53 fa / 54 en reports have no link from the homepage or from any
  desk or topic hub (markets, technology, lights-on, health, housing, automotive, culture, learn, fact-check).
  Their only hub link is the plain title inside the collapsed `<details>` list of posts.html.
  34 of the 94 reports published since 15 Dec 2026 are in this group.
  6 have posts.html as their only source page
  (uk-house-of-lords-reform-institutions-economy, harvard-pacific-spherules-interstellar-claim-2026,
  buffett-legacy-of-gratitude-2026, surf-lakes-wave-pool-technology-2026, ai-riemann-hypothesis-science-2026,
  tether-iran-474m-2026); the 53rd page is the orphan of L-04, which is not even in posts.html.
  47 reports are linked from no author page; 22 have no newer/older block; 27 are never the target of one.
- Cause A (27 pages): `search-index.json` gives 29 pages the kind `report` (reports without a card on the
  legacy homepage classic.html, `scripts/build_search.py:118-137`). `scripts/build_front.py:202`
  (`if x["k"] not in ("story", "lesson") ... continue`) drops them, so they never reach the homepage lists,
  the desk hubs (`hub()`, build_front.py:2267-2280), the author pages (`scripts/build_authors.py:64`) or
  the newer/older chain. Only 2 of the 29 are on a hub (china-us-iran-electricity-2026 and cybertruck-future-of-cars-2026, on the homepage only).
  All 29 were published 15-22 Dec 2026 (`reports_kind_report.json`).
- Cause B (25 pages): reports whose desk is `learn` (14) or `check` (9) (`desk_of()`, build_front.py:100-116)
  have no listing page: learn.html lists lessons only, fact-check.html links one report, and DESKS["check"]
  points to posts.html (build_front.py:36).
- Cause C: the newer/older chain is read from the story cards of classic.html, a noindex legacy page
  (`scripts/build_nav.py:60-79`), so every report without a card there is outside the chain.
- Fix (scripts, no design change: hubs keep their card grid): accept kind `report` in build_front.load()
  and build_authors.py; build the newer/older order from search-index.json (story + report, by publish time)
  instead of classic.html; list `learn` and `check` desk reports in a report grid on an existing hub
  (the manager decides which: learn.html and fact-check.html are the natural ones).

### L-03 (medium) Generic words are linked to book and company pages in English

- Measured (`xl_anchor_target.csv`): "range"/"ranges" -> book-range.en.html 118 links
  ("52-week range $71-330", "a rough range of $55,000 to $63,000"); "generations" -> book-generations.en.html
  45 links ("two generations of the skill of Iranian architects"); "Circle" -> turkey-digital-dollar-circle-paribu.en.html
  7 links ("National Book Critics Circle Award", "Golden Circle", "FINTECH Circle");
  "originals" -> book-originals.en.html 3. book-range.en.html has the highest content PageRank of all books
  because of this.
- Root cause: `data/links.json` topics: `"book-range": {"en": ["Range"]}` (line 2895),
  `"book-generations": {"en": ["Generations"]}` (line 2891) are case-insensitive single common words;
  `"=Circle"` (lines 1466, 1470) is case-sensitive but still a common proper noun.
- Fix (data): remove these terms or replace them with unambiguous ones (for example the quoted title or
  "Range by David Epstein", "Circle Internet"); review the other single-word titles in the same file
  (Mindset, Originals, Rework, Traction, Hooked, Inspired, Exercised, Outlive).
- Persian side, weaker and not proven wrong: "فدرال رزرو" -> bitcoin-50k-trust-or-new-era.html (27),
  "تصمیم‌گیری" -> information-overload-uncertainty-tolerance.html (57). Worth a look by an editor.

### L-04 (medium) One report is a full orphan: wall-street-6900-line-2027-outlook

- Measured: `wall-street-6900-line-2027-outlook.html` and `.en.html` (2,665 / 1,689 words, first commit
  d9b7d172 on 17 Dec 2026) have zero inbound `<a href>` in the repository and on the live posts.html
  (`live_posts.html`: the slug appears once, inside the JSON image catalogue, not as a link).
  The page is in sitemap.xml, is typed WebPage instead of NewsArticle, and is missing from feed.xml.
- Root cause: `scripts/build_search.py:112-116` `is_report()` needs a NewsArticle block already in the page
  or a folder `data/series/standalone/<slug>/`; this page has neither and no card in classic.html, so
  `classify()` (lines 118-137) returns kind `page` ("Section"). NewsArticle is only written for pages that
  are already story/report, so the page can never get out of this state by itself.
- Fix: data: create `data/series/standalone/wall-street-6900-line-2027-outlook/` (the documented marker);
  script: let `is_report()` also accept the report template (a `lesson-badge` plus a byline block), and make
  `scripts/seo/check.py` warn about any indexable page with zero inbound links.
  Only this one page is affected today (checked: it is the only indexable fa page with a `lesson-badge`
  and no NewsArticle that is not a book or lesson).

### L-05 (medium) books.en.html ships the whole Persian library and puts the English links in the last 38% of a 1.09 MB file

- Measured: books.en.html is 1,086,230 bytes (live content-length identical). `#fa-content` starts at byte
  91,038, `#en-content` at byte 668,074 and still carries inline `style="display:none"`.
  Rendered (render.js): 696 hidden links with Persian anchor text in the main area; the English shelf becomes
  visible only after lang.js runs. Every book is linked 4 times (2 Persian-anchor, 2 English-anchor).
  11 automatic cross links inside the hidden Persian shelf point to Persian pages (lesson01.html,
  book-mindset.html ...) from this English page.
- Root cause: `scripts/static_en_skip.json` lists books.html, so `scripts/build_en_pages.py:180-185`
  skips the "English only" step for this page ("their own scripts still read the Persian markup").
- Inference (not measured): Google's documentation was changed in early 2026 to say Googlebot reads the
  first 2 MB of an HTML file (earlier text: 15 MB); I am not fully certain of the current wording.
  At about 3.2 KB per book the file passes 2 MB at roughly 630 books, and the English links are the part
  that would be cut first. By git history 109 book pages were added in November and 233 in December 2026;
  at the December pace the remaining 288 books are five to six weeks away.
- Fix: make the page script of books.html work on the English-only markup and remove books.html from
  static_en_skip.json (then the twin drops the Persian shelf, about 0.58 MB, and the inline display:none).
  Independent of that, a segmented alternative (one static page per shelf/topic, new URLs, same card
  design) would cap the size for good; that adds pages and needs the manager's decision.

### L-06 (medium) The 200 markets-atlas pages have one inbound link each and no links to each other

- Measured: 185 of 200 atlas pages per language have exactly one in-content source page
  (markets-atlas.html); 197 have at most two. On the page itself the only internal links are the trail
  (iran-tourism, markets-atlas, language twin); 3 fa pages have any other internal link.
- Root cause: `scripts/build_markets_atlas.py` `page()` (lines 324-363) writes no related block; the data
  has what is needed (`city`, `country`, `region`, `category` in `data/iran/ditoman-markets-atlas-v3-2.json`:
  30 markets in Tehran, 8 in Dubai, 7 in Mashhad, 7 in Istanbul ...).
- Fix: a "more markets in the same city / country / of the same kind" list of 4-6 links per page, generated
  from those fields. This adds a visible block to the pages, so it is outside rule 2 until the manager agrees.
  Within the rules today: add atlas names to `data/links.json` so reports that mention a bazaar link to it
  (the mechanism already exists; 2 fa atlas pages receive such links now).

### L-07 (medium) Topic tags are links to a search URL, not to pages

- Measured: 1,476 fa and 1,479 en tag links (on 608 pages per language) go to `posts.html?q=<word>`
  (30 distinct fa URLs, 33 en). posts.html has a static canonical to itself, so for a crawler these are
  2,955 links to one page. 684 tag links per language go to a real hub (books, learn, health, culture ...).
  The biggest search-only tags: World economy 164 pages, Technology 159, Europe 95, Science 94, AI 87,
  United States 83, Energy 73, Global trade 65, China 64, Crypto 63, Investing 60.
- Root cause: `scripts/build_tags.py:114-115`; the choice is deliberate ("so no thin tag pages are created",
  module docstring) and `data/tags.json` has a `hub` for only 10 of 40 tags.
- Fix (new pages, existing pages keep their look): generate a static topic page per tag with enough
  members (for example 15 or more), fa and en, listing its reports, books and lessons with the same list
  markup as the posts.html archive, and set it as the tag's `hub`. No tag today has fewer than 7 pages,
  so the "thin page" worry does not apply to the large ones. This reverses a decision recorded on
  3 Dec 2026, so it needs the manager's approval.

### L-08 (low) build_article.py turns links to the template page into self links

- Measured (`self_links_wrong_target.json`): 20 links on 7 reports (14 pages with the en twins) point to the page itself
  with another page's title as anchor, for example in iran-blood-donation-voluntary-100-percent.html
  `<a href="iran-blood-donation-voluntary-100-percent.html">گزارش زنان ایران</a>`.
  The source markdown is right: `data/series/standalone/great-powers-trade-iran-2027/article-fa.md:116`
  links to hope-cost-of-living-history-lessons.html.
  Pages: great-powers-trade-iran-2027, tarif-taarof-tarefe-one-root, iran-ten-ancient-discoveries,
  iran-blood-donation-voluntary-100-percent, iran-strontium-celestine-semnan,
  iran-turkey-gulf-education-konkur-ai-2026, nasdaq-2026-gains-erased (+ en twins).
- Root cause: `scripts/series/build_article.py:111` `html = html.replace(OLD, S)` replaces the template
  slug everywhere, including links in the new article body that point to the template page
  (default template: hope-cost-of-living-history-lessons).
- Fix: do the slug replacement before the article bodies are inserted (or protect the bodies), then rebuild
  these 7 pages. The lost targets get their links back (hope-cost-of-living-history-lessons 4 links,
  iran-women-generation-education-2026, iran-rare-earths-world-demand, study-near-home-neighbours-hope-2026 ...).

### L-09 (low) The English atlas pages send their footer logo to the Persian homepage

- Measured: 201 en pages (all `data-markets-atlas` pages) have `<a class="fo-logo" href="index.html">`;
  every other en page has `index.en.html`. Confirmed live (`live_atlas_en.html`).
- Root cause: `scripts/nav_v2.py:330-335` `foot_apply()` rewrites the logo href only for Persian pages
  (`if not en_page: ... 'href="/"'`); atlas twins are written directly by build_markets_atlas.py with the
  Persian chrome (`scripts/build_iran.py:299-306` `chrome()`), so nothing converts the href.
- Fix: in `foot_apply()` add the English branch (`index.html` -> `index.en.html`).

### L-10 (low) Home links that are not the canonical address

- Measured: 581 fa pages have a "خانه" button `<a class="button" href="index.html">` in `.cta-row`, and 25 fa
  pages a text crumb to `index.html`; canonical of the homepage is `https://ditoman.com/` and the header
  and footer already use `/`. Live: `/index.html` answers 200 with the same 232,878 bytes (no redirect is
  possible on GitHub Pages).
- Root cause: the older report/lesson/book template in the pages themselves; `scripts/build_chrome.py` `fix()`
  (lines 167-222) normalises header and footer but not this button.
- Fix: one substitution in `fix()` for Persian pages: `href="index.html"` -> `href="/"` in the body.

### L-11 (low) Other small link defects

- Dead link: `book-how-the-world-ran-out-of-everything.html` (2 links in book-dead-in-the-water.html, 2 in
  its en twin; live answer 404). The book is in `data/books/catalog.json` but has no page yet.
  Fix: remove the link until the summary exists (content), or let `scripts/books/build.py` skip links to
  book pages that do not exist.
- English pages linking to Persian pages by accident: iran.en.html -> iran-population-map.html and
  shaparak-iran-card-payments-aban-1405.html (`scripts/iran_provinces.py:363-364`), prices.en.html ->
  real-profit-toman-dollar-gold.html (`class="rp-more"`, prices.html:516 / `scripts/nav_v2.py:481`).
  The en twins exist. Three old reports (crypto-market-fear, pylon-sports-assessment, savor-carbon-butter)
  have a "فارسی" link on the English page that points to the English page itself.
- Links from indexable pages to pages marked `noindex, nofollow`: housing.html and
  iran-housing-paradox-stagflation-1405.html (fa and en) -> guides-property.html
  (`scripts/build_front.py:1897` does not test GUIDES_PUBLIC).
- Price pages: the visible trail is "دیتومان > قیمت‌های بازار > page" but the BreadcrumbList has 2 levels
  (home, page) on all 16 price pages; 28 reports and the 8 iran-* pages also have 2-level lists.
  116 of 246 fa reports name a desk in BreadcrumbList that is not linked anywhere in the page body.

### L-12 (low) Language twins are connected only by hreflang and by a script-made link

- Measured: 209 fa / 205 en pages have a static `<a href>` to their twin (the 201 atlas pages through the
  trail, plus a handful). The other 900 pages per language have none in the HTML; lang.js inserts
  `<a class="lang-opt" href hreflang>` with a flag and an aria-label after load (render.js confirms it
  appears in the rendered DOM). hreflang link elements are present on all pages, so discovery is not at risk.
- This is an observation; a static link would have to be visible to be worth anything, which touches rule 2.

### L-13 (low) All 400 atlas pages name two Gemini share links as their data source

- Measured: 800 external links to `share.gemini.google` (2 distinct URLs) with the anchors
  "Market data source" and "Visit guidance source", no rel attribute, on every atlas page in both languages.
- Root cause: `scripts/build_markets_atlas.py:613-614` reads `meta.source_url` and
  `meta.visit_details_source` from `data/iran/ditoman-markets-atlas-v3-2.json:16`.
- Why it matters: a shared AI conversation is not a primary source; on 400 pages it is the only citation
  besides the photo credit and the map. Fix is editorial: cite the underlying sources per market, or at
  least stop presenting the share link as the source.

### L-14 (info) Sitewide links to the eight other editions

- Every fa and en page has 8 footer links to `index.<lang>.html` (17,856 links). Those homepages are
  indexable, their inner pages are noindex. About 8 of the 85 chrome links of every page go there.
  Rules 2 and 3 say this stays; reported only so the cost is known.

## 3. External links

- 48,198 external links on indexable pages; 22,200 are the 5 channel links in the header and footer.
  In content: 25,998 links to 2,746 hosts; median 6 per page, 22-23 on reports, 7 on books.
- rel: `noopener` 17,976, `noopener noreferrer` 4,812, none 3,102, `nofollow noopener noreferrer` 108
  (guide pages only). No sponsored/ugc needed: these are citations.
- Top hosts: commons.wikimedia.org 1,445, t.me 1,240 and instagram.com 1,214 (own channel buttons),
  creativecommons.org 1,060, share.gemini.google 800 (L-13), en.wikipedia.org 603, openstreetmap.org 404,
  doi.org 276, then news agencies, journals, IMF, OECD, WHO, IEA.
- Plain http: 12 links (geology.saminatech.ir, www.akhbaremadan.ir, www.royan.org, tsc.sharif.ir).
- Malformed: none found. The 58 URLs flagged by the heuristic are valid forms (Wikipedia titles with
  brackets, RePEc handles ending in a dot, archive URLs). No bulk fetching of external sites was done.

## 4. Already good

- Flat architecture: 1,080 of 1,110 pages within 2 clicks of the homepage, nothing deeper than 3.
- Every hub lists all its items as static `<a href>`; no JS-only navigation, no data-href, no "load more".
- The menu panel is `hidden` but its 29 links are in the static HTML on every page.
- posts.html carries a complete static archive of all 246 reports; desk hubs have no cap, so old reports do
  not fall off them.
- 0 internal nofollow; 1 missing target file in 206,823 internal links; no missing #fragments
  (the 2 flagged ones get their id at run time through `data-sel`).
- Chrome links use the right language everywhere except L-09; Persian chrome uses the canonical `/`.
- sitemap.xml and the indexable set agree exactly (2,220 fa/en URLs, none missing, none extra).
- Automatic cross links: never in headings, never to the page itself, one per target per page
  (0 violations measured).
- Lessons (previous / next / back to Learn), price pages (10 sibling links each) and the art encyclopedia
  (work <-> artist <-> museum) are well interlinked.
- Absolute internal links (1,219) all use `https://ditoman.com/`, no www, no http.
- Breadcrumb JSON-LD on every page type except the homepage; visible trails on atlas, price and art pages.

## 5. Things only the site owner can do

- Decide whether static topic pages for the large tags may be created (L-07) and whether a related-links
  block may be added to atlas, book and company pages (L-06), since both add visible content.
- Decide where reports of the Learn and Fact-check desks should be listed (L-02 cause B).
- Replace the Gemini share links by real sources for the atlas (L-13).
- After L-01 and L-02 are deployed, use Search Console (Links report, internal links) to confirm that the
  lesson pages drop and the December reports rise; URL-inspect wall-street-6900-line-2027-outlook.html.
