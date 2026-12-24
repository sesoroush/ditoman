# Structured data (JSON-LD) and rich-result eligibility: audit of ditoman.com

Audit date: 24 Dec 2026 (UTC). Tree audited: working branch `claude/eager-carson-iajod5` at `e21c8472`, whose site files equal `main` at `846c5327`. Read-only.
Scope: the 2,200 indexable Persian and English root pages of the inventory (1,100 fa + 1,100 en, `noindex` false). The eight other editions were not examined.

Everything below was measured over all pages in scope unless a line says "sample" or "not measured".

## 0. How to reproduce

All files are in `schema/`.

| File | What it is |
|---|---|
| `extract.py` -> `ld.jsonl` | every `application/ld+json` block of the 2,200 pages, parsed, with a flag for inside / outside the `seo:start`..`seo:end` block and head / body |
| `summarize.py` -> `types.json` | node types per page and per family |
| `articles.py` -> `articles.json`, `article_images.csv` | every Article / NewsArticle node with its image file read from disk (PIL), dates, author, headline, larger copies of the same picture on disk |
| `crumbs.py` -> `crumb_flags.json` | BreadcrumbList checks (target exists, language of target, last item = canonical, names) |
| `consistency.py` -> `consistency_flags.json` | @id, url = canonical, inLanguage, wrong-language values, HTML entities, dangling references |
| `more_checks.py` | prints every number quoted in this report (FAQ vs visible text, companies, English pages that point at Persian URLs, image upgrade simulation, dates, books) |
| `company_pages.csv` | per company page: `about.name` in JSON-LD vs the name in `data/companies/<slug>.json`, breadcrumb depth |
| `breadcrumb_visible_vs_ld.csv` | pages whose visible breadcrumb trail differs from the JSON-LD trail |
| `live/` | five pages fetched from https://ditoman.com (5 requests in total): their JSON-LD is identical to the repository |

Not measurable from here: Google's Rich Results Test, Search Console enhancement reports, real Discover / Top stories impressions. Statements about what Google supports are from Search Central documentation as I know it; uncertain points are marked.

## 1. Inventory: what each family emits today

2,242 JSON-LD blocks on 2,200 pages; 0 JSON parse errors; 0 pages without JSON-LD; 42 pages carry a second, hand-built block in `<body>` (32 FAQPage, 10 ProfilePage).

| Family | Pages (fa + en) | Nodes in the seo block | Extra block in body | Generator |
|---|---|---|---|---|
| Homepages `index.html`, `index.en.html` | 1 + 1 | NewsMediaOrganization, WebSite, WebPage | - | `build_seo.py:366-371` |
| Reports and news | 248 + 248 | NewsArticle (+ author Person, publisher), BreadcrumbList | - | `build_seo.py:382-411` |
| Book summaries in the catalogue | 325 + 325 | Article with `about: Book`, BreadcrumbList | - | `build_seo.py:313-325, 398-399` |
| Lessons `lesson01..50` | 50 + 50 | Article, BreadcrumbList | - | `build_seo.py:373, 382-411` |
| Book summaries missed by the article list | 5 + 5 | WebPage, BreadcrumbList (2 levels) | - | `build_seo.py:17-66` (ARTICLES) |
| Company profiles | 168 + 168 | WebPage (+ `about: Organization` on fa only), BreadcrumbList | - | `build_seo.py:439-442` |
| Markets atlas detail pages | 200 + 200 | WebPage with `mainEntity` Place (111), ShoppingCenter (78), Store (11); BreadcrumbList | - | `build_markets_atlas.py:720-735`, `build_seo.py:414-425` |
| Atlas index, `books.html` | 2 + 2 | CollectionPage (+ ItemList of 340 URLs on books), BreadcrumbList | - | `build_seo.py:374-381, 419-420` |
| Art: artists | 10 + 10 | ProfilePage with `mainEntity` Person, BreadcrumbList | - | `build_seo.py:426-438`, `data/art-culture/index.json` |
| Art: artworks, museums | 28 + 28 | WebPage with `mainEntity` VisualArtwork (14), LandmarksOrHistoricalBuildings (6), Museum (8) | - | same |
| Art hubs `art-*` | 4 + 4 | CollectionPage, BreadcrumbList | - | same |
| Price pages `*-price.html` | 16 + 16 | WebPage, BreadcrumbList (2 levels) | FAQPage | `build_price_pages.py:309-313, 365` |
| Editor pages `author-*.html` | 5 + 5 | WebPage, BreadcrumbList (2 levels) | ProfilePage | `build_authors.py:163-165, 186` |
| Everything else (hubs, Iran navigator, static pages) | rest | WebPage, BreadcrumbList | - | `build_seo.py:412-413, 443` |

## 2. Findings

### SD-01 (high) Article images: 1,056 of 1,246 article pages declare a picture narrower than 1,200 px; 419 English pages declare a typeset text card

Measured by opening every declared image file with PIL (`articles.py`, list in `article_images.csv`):

| Type | Lang | Pages | image >= 1200 px | image < 1200 px |
|---|---|---|---|---|
| NewsArticle | fa | 248 | 49 | 199 |
| NewsArticle | en | 248 | 45 | 203 |
| Article (books, lessons) | fa | 375 | 48 | 327 |
| Article (books, lessons) | en | 375 | 48 | 327 |
| Total | | 1,246 | 190 | 1,056 (84.8%) |

- No declared image file is missing; none is the logo or `og-site.jpg`.
- What the small ones are: `editorial/<slug>/16x9-800.webp` 800x450 (214 pages), `social/<slug>/card.webp` 900 px wide (412), `social/<slug>/en-card.webp` 900x900 (419), `photos/<slug>/photo-800.webp` (4), four lesson covers of 1080 px and three `post.webp` of 1080-1144 px.
- `en-card.webp` is not a photograph: `scripts/en_covers.py:1-12` typesets the English headline and summary on a brand ground (checked by eye on `social/book-nudge/en-card.webp`). It is the declared image of 325 English Article pages and 94 English NewsArticle pages.
- `og:image` is the same file as the JSON-LD image on 1,236 of the 1,246 pages, so share previews have the same limit (1,052 pages with og:image < 1200 px).
- Larger copies of the same picture are already on disk: `editorial/<slug>/16x9-1600.webp` (1600x900, text-free, registered in `data/editorial.json`: 284 slugs) exists for 240 of 248 reports in each language; `social/<slug>/post.webp` is the source of `card.webp` (`scripts/make_thumbs.py:18`) and is >= 1200 px for 366 of the 412 pages that declare `card.webp`.
- Every article page already has `max-image-preview:large` (1,246 of 1,246).

Why it matters: Google's Article documentation asks for high-resolution images in 16x9, 4x3 and 1x1; Discover asks for images at least 1,200 px wide together with `max-image-preview:large`. 800x450 passes the Article minimum (50,000 pixels) but not the Discover recommendation, and a text card is a weak thumbnail for Top stories, Discover and Google News.

Root cause: `scripts/build_seo.py:225-229` `hero_image()` returns the first `<img>` of the page (the 800 px `srcset` fallback or the 900 px card), and `process()` line 582 uses it for both `og:image` and the JSON-LD `image`. Only 17 pages have a hand-made `OG_OVERRIDE` (line 222).

Simulation of a script-only fix (`more_checks.py`, no new image files): for a NewsArticle use `editorial/<slug>/16x9-1600.webp` when it exists; otherwise replace `card.webp` -> `post.webp`, `16x9-800.webp` -> `16x9-1600.webp`, `photo-800.webp` -> `photo-1600.webp` when the parent is wider. Result: pages with an image >= 1200 px go from 190 to 880 (NewsArticle 494 of 496; Persian Article 338 of 375). The remaining 366 are 327 English Article pages (325 book summaries whose typeset `en.webp` is 1080 px: `en_covers.py:74,129`; lessons 08 and 09 with a 1080 px cover), 37 Persian Article pages (35 books with a 1080x1440 cover, lessons 08 and 09) and 2 English reports.

Fix:
1. `build_seo.py`: new `article_images(name, bare)` that returns a list; JSON-LD `image` becomes an array of ImageObject or URLs (`16x9-1600.webp`, plus `og.jpg` 1200x630 when present); `og:image` takes `editorial/<slug>/og.jpg` when it exists (it was made for that: `make_editorial.py:11,22`), otherwise the widest file. Read sizes with the existing `image_size()` (line 232), never guess.
2. `en_covers.py`: render `en.webp` at 1200 px (it is drawn by Playwright, so no upscaling) so the English book and lesson pages also reach 1,200 px. `en-card.webp` (900) and `en-thumb.webp` stay as they are, so nothing visible changes.
3. Optional: `make_editorial.py` could also cut `4x3-1600.webp` and `1x1-1200.webp` from the same source with the focal point of `data/focal.json`; that adds about 570 files, so check it against the 1 GB limit kept by `pages_trim.py` before doing it.

Risk: share previews of English reports change from the English text card to the text-free photograph (the headline still travels in `og:title`). The page itself does not change.

### SD-02 (medium) The 16 English price pages carry a Persian FAQPage that does not match the visible English questions

- `aed-price.en.html` ... `usdt-price.en.html` (16 pages): body block `{"@type":"FAQPage","inLanguage":"fa", ...}` with three Persian questions and answers; the visible `<details class="pp-q">` on the same page is English. 0 of 3 questions match the visible text on each of the 16 pages; on the 16 Persian pages 3 of 3 match (`more_checks.py`, tag `[FAQ]`). Live `https://ditoman.com/usd-price.en.html` is identical.
- Root cause: `scripts/build_price_pages.py:541` writes the English region (with English JSON-LD, lines 309-313) into `X.en.html`, but the next "Search upkeep" run rebuilds `X.en.html` from `X.html` in `scripts/build_en_pages.py`, and `static_english()` copies every `<script>` of the Persian source unchanged (lines 237-238, 307). The English page therefore flips between an English and a Persian FAQ block depending on which workflow ran last (`daily-report.yml:91` vs `seo.yml:66`).
- `scripts/preflight/audit.py:142-146` checks `inLanguage` only for WebPage / CollectionPage / AboutPage, so this is not caught.
- Google context: structured data must describe content that is visible on the page. FAQ rich results have been limited to well-known government and health sites since August 2023, so these 32 blocks produce no rich result for Ditoman either way (I cannot confirm from here whether Google has since retired the feature completely).

Fix (choose one):
- a) In `build_en_pages.make_en()`, after `static_english()`, rebuild any body `FAQPage` block from the visible `<details class="pp-q">` pairs of the English page and set `inLanguage` to `en`; or
- b) run `python3 scripts/build_price_pages.py` after `build_en_pages.py` in `seo.yml` (one line; depends on order); or
- c) stop emitting FAQPage on price pages (no rich result is lost).
Add an `inLanguage` check for FAQPage and ProfilePage to `preflight/audit.py`.

### SD-03 (medium) Company profiles: the English pages lose the Organization and one breadcrumb level; on Persian pages the Organization is named after the page title

`company_pages.csv`, `more_checks.py` tag `[COMPANY]` (168 companies, all pages indexable):

| Lang | Pages | `about` Organization | Breadcrumb levels |
|---|---|---|---|
| fa | 159 | name = page title, e.g. "آبان‌تتر: معرفی، آمار و تاریخچه" | 3 (Ditoman > شرکت‌ها > page) |
| fa | 8 | name with the bracket cut off, e.g. "فناپ" for "فناپ (فناوری اطلاعات ...)" | 3 |
| fa | 1 | equals the company name | 3 |
| en | 168 | missing | 2 (Ditoman > page): the "Companies" level is missing |

Root cause, `scripts/build_seo.py:439-442`:
```python
if name in company_slugs():          # company_slugs() holds "<slug>.html" only, so "<slug>.en.html" never matches
    firm = re.sub(r"\s*\(.*$", "", short)   # written when titles were "Name (نام)"; titles are now "Name: معرفی، آمار و تاریخچه"
    page["about"] = {"@type": "Organization", "name": firm}
```
Fix: test `base in company_slugs()`, read `data/companies/<slug>.json` and build the node from data that is already published on the page:
- `name` = `name[lang]`, `alternateName` = the name in the other language, `description` = `tagline[lang]`;
- `logo` / `image` only when `logo` is set (145 of 168) and the file `companies/<slug>/<logo>` exists;
- `url` only from the "Website" fact or `domains` (31 and 8 companies);
- `sameAs` only from an explicit new field, or from `sources[].url` on wikidata.org / wikipedia.org (29 and 98 companies have one) after a per-company check that the source is about that company; do not derive it automatically, a source can be about a parent group;
- `foundingDate` only where the "Founded" fact is a plain year (39 of 83); leave it out otherwise;
- `tickerSymbol` from the "Ticker" fact (26 companies).
Use `mainEntity` (the page is about exactly one company) and `@id` `<url>#organization`; make the "Companies" crumb point to `companies.en.html` on English pages. No rich result is tied to this (Google's logo / knowledge-panel markup is read from the organisation's own site); the gain is correct entity understanding and a correct breadcrumb on 168 English pages.

### SD-04 (medium) English pages point at Persian URLs inside their structured data

`more_checks.py` tag `[EN->FA URL]`; an English twin exists for every target counted here:

| Property on an English page | Pages | Points at | Source line |
|---|---|---|---|
| BreadcrumbList position 1 ("Ditoman") | 1,099 | `https://ditoman.com/` (Persian homepage) instead of `index.en.html` | `build_seo.py:364` |
| BreadcrumbList position 2 | 417 | `books.html` 325, `learn.html` 50, `culture.html` 42 | `build_seo.py:408-409, 429` |
| BreadcrumbList position 3 | 38 | `art-works.html` 20, `art-artists.html` 10, `art-museums.html` 8 | `build_seo.py:428` |
| `author.url` | 623 | `author-<id>.html` | `build_authors.py:99-102` |
| publisher `publishingPrinciples`, `correctionsPolicy`, `contactPoint.url` | 1,099 | `editorial.html`, `contact.html` | `build_seo.py:86-88` |
| artwork `isPartOf.url`, `creator.url` | 12 | Persian museum / artist page | `data/art-culture/index.json` |

Only report desks (line 403) and the atlas (line 417) already choose the English hub. Breadcrumb URLs are what Google shows and follows for the trail; an English result whose trail leads into Persian hubs is inconsistent with the hreflang pairs.

Fix: one helper in `build_seo.py`, `loc(page, lang)` = `page[:-5] + ".en.html"` when `lang == "en"` and that file exists (home -> `index.en.html`), applied in `crumbs()` and to the three ORG URLs; keep `@id` values unchanged (`#organization`, `author-<id>.html#person`) because they are identifiers, and change only `url`. `person_ld()` already takes `lang`.

### SD-05 (medium) Publication date: structured data has it, the page does not show it; `dateModified` has two formats

- Every Article / NewsArticle has `datePublished` in UTC with seconds (first commit of the page on main, `build_seo.py:127-144`); none is in the future, none has `dateModified` earlier than `datePublished`; fa and en twins share `datePublished`. Good.
- `dateModified` is a full timestamp on 884 pages and a bare date (`2026-12-03`) on 362 pages (`build_seo.py:391-394`, `human_date()` returns a day). Valid ISO 8601, but Google then assumes a time zone; write `T00:00:00Z`, or better the commit time, for one format everywhere.
- Only 8 of 1,246 article pages contain a `<time datetime>` element, and the byline written by `build_authors.py:105-110` ("Economy & Markets desk · Edited by SMA") has no date. 95 of 248 Persian reports have a hand-written "آخرین بازبینی: ..." line in the footer. Google's guidance on dates is to show a visible publication date and to give the same date in structured data; with only the structured date, Google may show no date or pick a date from the body text (many reports mention other dates in the first paragraphs).
- Whether `dateModified` reflects real edits could not be verified without reading old commits (`_edit_map()` counts any commit by a person that touches fewer than 80 files).

Fix: (1) script: one format for `dateModified`. (2) Needs the manager's approval because it is visible: add the date to the existing byline line as `<time datetime="...">` (e.g. "... · ۲۲ آذر ۱۴۰۵"), from the same `first_time()` value. Without approval, nothing visible should change; the structured date stays as it is.

### SD-06 (low) 29 reports per language have no `articleSection` and a flat breadcrumb

`more_checks.py` tag `[SECTION]`: 29 fa + 29 en NewsArticle pages (list: `ai-cyberattacks-bitcoin-decentralization-2026`, `nasdaq-2026-gains-erased`, `davos-2027-hormuz-iran`, `tether-iran-474m-2026`, ... full list from `articles.json` where `section` is null) have no `articleSection` and the trail "Ditoman > title", although their byline names a desk.
Root cause: `build_seo.py:338-339` `_desks()` keeps only `search-index.json` entries with `k == "story"`; these 29 are `k == "report"` (reports without a card on the classic homepage; `search-index.json` has exactly 29). `build_authors.desk_for()` (`build_authors.py:79-86`) already gives them a desk (default "markets", plus three overrides).
Fix: in `_desks()` accept `k in ("story", "report")`, or fall back to `build_authors.desk_for(base)` so byline, `articleSection` and breadcrumb always agree.

### SD-07 (low) Ten book-summary pages are plain WebPage; two are NewsArticle

- `book-atomic-habits`, `book-deep-work`, `book-grit`, `book-make-it-stick`, `book-the-self-driven-child` (fa + en = 10 pages) are in `data/books/catalog.json` but not in the hand-kept `ARTICLES` set (`build_seo.py:17`), so they get WebPage, a 2-level breadcrumb, no Book entity, no author, no dates, and `og-site.jpg`.
- `book-absent-superpower` and `book-stop-letting-everything-affect-you` (4 pages) are in `ARTICLES` but not in the catalogue, so they are NewsArticle with section "Library" and no Book entity.
Fix: `ARTICLES |= {slug for slug in BOOKS if (ROOT / slug).exists()}` after line 305; treat any `book-*.html` as `Article`; add the two books to the catalogue (data).

### SD-08 (low) Editor pages: two conflicting page nodes; the English one describes the Persian URL

- `author-<id>.html` (5 pages): the seo block has `WebPage` with `@id` `...author-<id>.html#page`, the body block has `ProfilePage` with the same `@id` (two definitions of one node).
- `author-<id>.en.html` (5 pages): the body block is copied from the Persian page by `build_en_pages.py`: `ProfilePage` `@id` and `url` = the Persian URL (not the canonical), `jobTitle` in Persian, `description` in English, no `inLanguage`.
- Root cause: `build_authors.py:163-165` builds the block once with `person_ld(pid)` (Persian default) and the Persian URL; `build_seo.persian_bio()` (line 555) then swaps only the description on Persian pages.
- The editor is named by code only ("SMA", "SA", "MA", "AZ", "Sh.Kh": `data/authors.json`, a decision of the manager). `author.name` on all 1,246 articles is therefore a set of initials. Valid, but it gives Google nothing to connect to a known person; see manager actions.
Fix: move the ProfilePage into the seo block: in `graph_for()` for `author-*.html` set `page["@type"] = "ProfilePage"` and `page["mainEntity"] = {**person_ld(pid, lang), "description": bio[lang]}` with the page's own URL, and delete the body `<script>` in `build_authors.author_region()` (then `persian_bio()` is no longer needed). Optional: `dateCreated` / `dateModified` on the ProfilePage.

### SD-09 (low) JSON-LD breadcrumb differs from the breadcrumb the reader sees on 60 pages

`breadcrumb_visible_vs_ld.csv`:
- price pages (16 fa + 16 en): visible "Ditoman > Market prices > US dollar", JSON-LD "Ditoman > page" (`build_price_pages.py:317` vs `build_seo.py:443`);
- editor pages (5 + 5): visible "Ditoman > Editors > SA", JSON-LD "Ditoman > page";
- Iran navigator section pages (9 + 9): visible trail starts at `iran.html`, JSON-LD has only the homepage;
- atlas detail pages (200 + 200): visible "Tourism > Atlas > market", JSON-LD "Ditoman > Atlas > market" (acceptable, noted for completeness).
Fix: in `graph_for()` add the hub level: `("Market prices"/"قیمت‌های بازار", "prices.html")` for `*-price.html`, `("Editors"/"تیم تحریریه", "authors.html")` for `author-*.html`, `("Iran"/..., "iran.html")` for `iran-*.html` navigator pages that show it. Names must be added to `CRUMB_FA` (line 507).

### SD-10 (low) Book entity: several authors inside one Person; organisations typed as Person

Of the 325 catalogue books with a page, 74 put all authors into one `Person.name` ("Richard H. Thaler, Cass R. Sunstein"), and about 16 are not a person at all ("World Bank", "The CORE Team", "Susanne Chishti et al.", "... (eds.)"). 60 have no ISBN (fine, optional). Root: `build_seo.py:313-325` `book_entity()` and the single string `authors_en` in `data/books/catalog.json`.
Fix: split on ", " / " and " / " & " into a list of Person; drop " et al." and "(ed.)/(eds.)" from the name; type known organisations as Organization (small explicit list). On Persian pages `Book.name` is the English title with the Persian one in `alternateName`; swapping them for `lang == "fa"` would match the page language.
Note on eligibility: Google's Book structured data ("Book actions") was only for sellers and libraries with a feed, and Google announced its removal in June 2025. The `about: Book` node here is plain entity description, which is the right, honest use; there is no book rich result to win, and review stars must not be added (the summaries carry no rating).

### SD-11 (low) Art encyclopedia: ProfilePage used for encyclopedia entries; English names on Persian pages

- 10 artists x 2 languages use `ProfilePage` (`build_seo.py:435`). Google's ProfilePage feature is for pages where a creator has their own profile on the site (authors, forum members); an encyclopedia entry about Zaha Hadid is not that. Use `WebPage` (or `Article`) with `mainEntity` Person, as the artwork and museum pages already do.
- 38 Persian art pages (10 artists, 20 artworks, 8 museums) have a Latin-only `mainEntity.name` ("Parviz Tanavoli") with the Persian name in `alternateName`; `persian_ld()` (line 536) translates description, medium, place and job but not the name. Swap `name` and `alternateName` for Persian pages.
- The entity `@id` is shared by both language pages (`...artist-a081-parviz-tanavoli.html#entity`): good.

### SD-12 (low) `isPartOf` points at a WebSite node that only the homepage defines

952 pages (every non-article page) carry `"isPartOf": {"@id": "https://ditoman.com/#website"}`, but the WebSite node is defined only on `index.html` and `index.en.html`. Google evaluates each page's JSON-LD on its own, so the reference resolves to an empty node. Harmless, but it carries no information. `#organization` is always defined (the full publisher node is on every page).
Fix: add a three-property stub to the graph of inner pages (`{"@type":"WebSite","@id":".../#website","url":BASE,"name":"Ditoman"}`), or inline it in `isPartOf`. The site name is read from the homepage only, where the node is complete (`name` "Ditoman", `alternateName` "دیتومان").

### SD-13 (low) Small text defects inside JSON-LD values

- `headline` is `short[:110]` (`build_seo.py:385`): 2 pages are cut in the middle of a word: `book-hands-on-large-language-models.en.html` ("...building with language A") and `iran-five-listed-companies-1405-scorecard.en.html` ("...Paxan and Kha"). Cut at the last space, or do not cut (Google no longer enforces 110 characters; it only advises a concise title).
- 93 Persian pages have an English tail inside `description` ("... Ditoman book…", "... United…") and `iran-bottled-water-industry.en.html` has a Persian description: this comes from the meta description (`build_en_pages.py`, `fa_description`), not from the JSON-LD code; list in `consistency_flags.json`. Reported here only because the JSON-LD copies it.
- 6 English pages have a last breadcrumb name longer than 100 characters (it is the full title); harmless.

### SD-14 (low) Price pages: no date in the WebPage node; Dataset is possible but belongs to Dataset Search, not to web results

- The 16 + 16 price pages and `prices.html` are `WebPage` with no `dateModified`, although the page shows `<time datetime>` for the latest close and `build_seo.py:69-71` already knows the data source (`DATA_SOURCES`). Adding `dateModified` (date of the last row of `market/series/<key>`) is truthful and gives Google a machine-readable freshness date.
- `Dataset` markup (name, description, temporalCoverage, variableMeasured, creator, distribution) would be valid for the series, but it feeds Google Dataset Search, not normal results (to my knowledge Google announced in late 2025 that Dataset markup is no longer used in general Search; not verifiable from here). The numbers come from TGJU and other sources, so `license` and redistribution are a rights question for the manager. Not recommended now.
- No Google rich result exists for exchange-rate or commodity pages (`ExchangeRateSpecification` and `FinancialProduct` trigger nothing).

### SD-15 (info) Types that were considered and are not worth adding

- Lessons as `Course`: Google's Course info rich result was withdrawn in 2025 and the remaining course list needs at least three separate courses with a provider; Ditoman has one 50-lesson curriculum. `Article` is correct. `learn.html` could honestly become a `CollectionPage` with an `ItemList` of the 50 lessons (no rich result).
- `VideoObject`: only `tmn-guide.html` and `tmn-guide.en.html` contain a `<video>` (`guide/tmn-guide-fa.mp4` with a poster). A VideoObject (name, description, thumbnailUrl, uploadDate, contentUrl) is possible for these 2 pages; low value. `shorts.html` has no video.
- `ClaimReview` for fact checks: removed from Google Search in 2025 (still read by Fact Check Explorer). Not recommended.
- `speakable`: beta, English (US) only. Not recommended.
- Sitelinks search box (`SearchAction`): retired in 2024; correctly absent.
- Atlas `Place` / `ShoppingCenter` / `Store` with `geo` and `address`: valid schema.org. Local-business rich results are driven by the business's own site and Google Business Profile, so nothing is missing for eligibility; the pages stay indexable and no change is needed. Optional: add `image` where `img/markets-atlas/<id>.webp` exists.
- `books.html` ItemList of 340 URLs: valid; carousels are only shown for specific item types (recipes, courses, movies, restaurants), so no rich result.

## 3. Rich-result eligibility today, per family

| Family | Eligible now | Missing or blocking |
|---|---|---|
| Reports (NewsArticle) | Article appearance (headline, date, image in Top stories / Discover / News) | image >= 1200 px on 402 of 496 pages (SD-01); visible date (SD-05); named authors are initials |
| Books and lessons (Article) | Article appearance | image >= 1200 px on 654 of 750 pages; English ones use a text card (SD-01) |
| All inner pages | Breadcrumb (desktop results) | English trails lead to Persian hubs (SD-04); 168 English company pages and 58 reports have a shortened trail (SD-03, SD-06) |
| Homepage | Site name, organisation logo | nothing missing (logo 512x512, `sameAs` equals the five footer profiles) |
| Editor pages | ProfilePage | conflicting nodes, English page describes the Persian URL (SD-08) |
| Price pages | none (FAQ is limited to government and health sites) | English FAQ block is Persian (SD-02) |
| Companies, atlas, art | none specific; entity understanding only | company Organization wrong or absent (SD-03) |

## 4. Already good

- 0 JSON parse errors in 2,242 blocks; every indexable fa/en page has JSON-LD; `</` is escaped; no HTML entities or markup inside values.
- Top-level `url` / `mainEntityOfPage` equals the canonical and `inLanguage` equals `<html lang>` on every seo-block node (the only exceptions are the 16 FAQPage and 5 ProfilePage body blocks above).
- Every internal URL inside JSON-LD resolves to an existing file; every declared article image exists.
- Article / NewsArticle: headline, image, datePublished (UTC, to the second), dateModified, author (Person with `url`), publisher with `@id`, `isAccessibleForFree`, `keywords` on all 1,246 pages; no future dates; twins share `datePublished`.
- Breadcrumb names are in the page's language on all pages (no Latin-only crumb on Persian pages, no Persian crumb on English pages); positions are sequential; the last item equals the canonical.
- NewsMediaOrganization: logo 512x512 exists, `publishingPrinciples`, `correctionsPolicy`, contact page exist, `sameAs` matches the footer; WebSite has no retired SearchAction.
- `max-image-preview:large` on all article pages.
- No client-side script writes or changes JSON-LD (`share.js` only reads it).
- Live pages sampled (5) are identical to the repository.

## 5. Things only the site manager can do

1. Decide whether editors may appear with real names (and a `sameAs` profile) instead of codes: it is the single biggest authorship signal that the code cannot invent.
2. Approve (or not) a visible publication date in the byline line (SD-05).
3. After the fixes ship: Search Console > Enhancements (Breadcrumbs, Profile page, unparsable structured data) and the Rich Results Test on one URL per family; neither can be run from this environment.
4. For company `sameAs` / official `url`: confirm per company which Wikidata / Wikipedia / official site is the right one (data, not code).
5. Decide whether TGJU-sourced series may be described as a `Dataset` with a licence (SD-14).
