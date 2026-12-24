# Google News, Top Stories and Discover readiness - ditoman.com

Audit date: 2026-12-24 (UTC), tree = main at 846c5327 (live site verified byte-identical for the two sampled report pages, news-sitemap.xml, feed.xml, feed.en.xml, robots.txt).
Scope: the 496 pages typed NewsArticle (248 fa + 248 en), the news sitemap, both RSS feeds, the news hubs, the transparency pages.
All scripts and raw data are in `news/`.

| File | What it is |
|---|---|
| `scan.py` -> `news_pages.json` | one record per NewsArticle page: og:image, JSON-LD image, real pixel size of both files (PIL), largest candidate of the first content image's srcset, og.jpg in the folder, robots, article:* tags, h1/time/byline counts, JSON-LD fields, git first-add time |
| `stats.py` | all distributions quoted below |
| `datescan.py`, `datecmp.py` -> `visible_date_vs_ld.json`, `visible_other_date_near_headline_en.txt` | visible dates near the headline vs datePublished |
| `hubs.py` | static links from every hub to the report pages, freshness |
| `render.js` -> `render.json` | Playwright render of 8 report pages, mobile 412 px DPR 2.625 and desktop 1366 px |
| `latency.json`, `ns_commits.txt`, `bot_commits.txt` | publish -> news-sitemap latency from git history |
| `og_small_fa.txt`, `og_small_en.txt` | every report whose og:image is under 1200 px, with the larger file already available |
| `reports_without_desk.txt`, `reports_no_time_element.txt`, `title_h1_differ.txt` | page lists |
| `live/` | headers and bodies fetched from the live site (about 15 requests) |

Note on method: one `git log -S` (pickaxe) command was started by mistake and stopped; it lazily fetched a few old blobs of scripts/build_seo.py into the object store. The working tree and refs are untouched (`git status` clean).

---

## 1. What is already right (measured)

- **News sitemap is formally correct.** 38 URLs (19 reports x fa + en), `news:name` = "Ditoman" on all 38, `news:language` fa/en, `news:publication_date` full ISO 8601 UTC, titles XML-escaped, rolling 48 h window (`build_seo.py:713-746`). Compared with the pages: expected set = listed set (0 missing, 0 extra), 0 date mismatches, every news URL is also in sitemap.xml. Both sitemaps are declared in robots.txt. Live copy identical to the repository.
- **Publication dates are trustworthy.** `datePublished` equals the git first-add time of the page for 496/496 NewsArticle pages and 750/750 Article pages (books, lessons). No residue of the 9 Dec incident: only 2 Persian reports are dated 2026-12-07 and both were really first committed that day (who-owns-the-news 08:10Z, savor-carbon-butter 16:16Z). `build_seo.py:115-121` now refuses a shallow clone.
- **Latency publish -> news sitemap** (git history, reports first committed since 19 Dec, n=43): median 15 min, p90 29 min, max 96 min; before the 18 Dec "light run" change it was median 24 min, p90 96 min, max 302 min (n=125 since 10 Dec). Pages deploy adds about 5 min (commit 04:24:13Z -> live Last-Modified 04:29:24Z). Good enough for this kind of publication.
- `max-image-preview:large` on 496/496; `og:type=article` on 496/496; one JSON-LD block per page, 0 parse errors.
- NewsArticle carries headline (max 110 chars), description, image, inLanguage, author (Person with @id and url of the editor page), publisher (NewsMediaOrganization with logo 512x512, publishingPrinciples, correctionsPolicy, contactPoint), datePublished, dateModified, isAccessibleForFree, keywords.
- Visible byline with `rel="author"` link to the editor page: 248/248 fa, 247/248 en.
- Hubs: posts.html / posts.en.html list 246 of 248 reports as plain `<a>` links, newest first, in static HTML (88-92 KB); the homepage links the newest 10 of 10 and is rebuilt every 30 min (home.yml); markets / technology / lights-on carry every report of their desk that has a card.
- Feeds: both are well-formed RSS 2.0 with atom:link rel=self, guid isPermaLink, RFC 822 dates sorted newest first, 62 items (50 newest reports + 12 newest book summaries), enclosure on every item; the 50 newest reports of each language are all in the feed; `<link rel="alternate" type="application/rss+xml">` on 1,100/1,100 fa and 1,100/1,100 en indexable pages.
- Transparency: about, editorial (sources, neutrality, corrections, conflicts of interest), contact (form + info@ditoman.com) are linked from the footer of 1,100/1,100 pages in each language; five editor pages (ProfilePage) + authors.html exist.

---

## 2. Findings

### NEWS-01 (high) - 4 of 5 reports declare a share / structured-data image under 1200 px although a larger file already exists

Discover's large-image eligibility needs an image at least 1200 px wide, taken from the page's schema.org markup or og:image. Measured by opening the image files:

| | fa (248) | en (248) |
|---|---|---|
| og:image >= 1200 px wide | 51 | 47 |
| og:image 800 px (16x9-800.webp, 800x450) | 106 | 106 |
| og:image 900 px (square card.webp / en-card.webp) | 88 | 95 |
| other < 1200 | 3 | 0 |
| JSON-LD image >= 1200 | 49 | 45 |
| a >= 1200 px file is already in the first image's own srcset | 183 of the 197 small | 116 of the 201 small |
| editorial/<slug>/og.jpg (1200x630) exists but is not used | 106 | 106 |

Root cause: `scripts/build_seo.py:225-229` `hero_image()` returns the `src` of the first content `<img>` (the 800 px or 900 px fallback) and never looks at its srcset; `OG_OVERRIDE` (`build_seo.py:222`) is a hand-kept list of 17 pages, while `scripts/make_editorial.py:277` writes og.jpg for every editorial folder (284 of 284) and records it in `data/editorial.json` ("og" key). coordination/ARCHITECTURE.md:67 documents that build_seo puts og:image on editorial/<slug>/og.jpg - that is true for 18 of 127 reports.

Projection (same data): choosing the largest srcset candidate of the hero image, or og.jpg from data/editorial.json, gives fa 234/248 and en 163/248 at >= 1200 px. The remaining 14 fa + 85 en pages are old square covers; the English covers are typeset by `scripts/en_covers.py:74` at 1080x1080 and can be re-rendered larger by that script (no new content).

Fix:
1. `build_seo.py`: replace OG_OVERRIDE by a lookup in data/editorial.json (og.jpg -> og:image, twitter:image); write the JSON-LD `image` as a list: largest srcset candidate (16x9-1600.webp, 1600x900) + og.jpg (1200x630). For pages with no editorial entry use the largest candidate of the first image's srcset.
2. `en_covers.py`: render the English square cover at 1254 px (the size of the Persian post.webp) so en.webp passes 1200.
3. Nothing changes in the rendered page; `pages_trim.py` already publishes any picture a page names. Median weight of the larger file: 163 KB (og.jpg 159 KB).

Lists: `og_small_fa.txt`, `og_small_en.txt`.

### NEWS-02 (high) - the report template shows no publication date; only 8 of 496 reports have a `<time>` element

- `<time datetime>` in the body: 4 fa + 4 en pages (crypto-market-fear, pylon-sports-assessment, savor-carbon-butter, who-owns-the-news).
- The generated byline is "Economy & Markets desk · Edited by SMA" with no date (`scripts/build_authors.py:104-110`).
- English reports: 141 of 248 have no date at all within the hero and the first 600 characters after the headline; only 65 show a date within one day of datePublished (hand-written in the subtitle or badge).
- 42 English reports show a different date next to the headline, 31 of them more than a week away from datePublished: usually the date of an archive photograph in the hero caption (iran-cooling-tower-fog-recovery.en.html: "30 March 2009" directly above the headline, datePublished 2026-12-23). List: `visible_other_date_near_headline_en.txt`.
- Rendered check (Playwright, 8 pages, mobile + desktop): no script adds a date.

Google's guidance for news and for article dates asks for a clearly visible, labelled date and time between headline and text, consistent with the structured data, and advises against other dates near it. Structured data alone is present and correct, so this is not a blocker, but it is a stated Google News transparency expectation and the stray photo dates are a real risk of a wrong date in results.

Fix (needs the manager's approval because one short line of visible text changes): append the date to the existing byline line in `build_authors.byline()`, in the form the homepage already uses (`build_front.py:134-143`, "23 Dec, 17:58 Tehran"): `... · Edited by SMA · <time datetime="2026-12-23T07:15:53Z">23 Dec 2026, 10:45 Tehran</time>`, plus "Updated <time>" when dateModified is a later day. The time comes from `build_seo.first_time()` (already the source of datePublished).

### NEWS-03 (medium) - no article:* Open Graph tags on any report

0 of 496 reports carry article:published_time, article:modified_time, article:author, article:section or article:tag (og:type=article is present on all). `build_seo.py:585-618` writes no such tag. These are read by aggregators, feed readers, social platforms and messaging previews, and are one more consistent, machine-readable date signal while the page has no visible date.

Fix: in `process()`, for NewsArticle pages add article:published_time (= datePublished), article:modified_time, article:section (= articleSection), article:author (editor page URL) and one article:tag per keyword. Invisible, inside the seo block.

### NEWS-04 (medium) - 29 recent reports (58 URLs) are outside every desk hub and have no articleSection or section breadcrumb

Reports without a hand-made card on classic.html are classified "report" instead of "story" (`build_search.py:115-137`). The hubs (`build_front.py:202`), the desk map of the structured data (`build_seo.py:339`) and of the byline (`build_authors.py:64`) read "story" only. Measured:
- 29 fa + 29 en NewsArticle pages, all published 15-22 Dec, have no `articleSection` and a two-level breadcrumb;
- their only hub inlink is the plain list on posts.html (27 of 29; 2 are also on the homepage); 6 of them have exactly one internal inlink in the whole Persian site;
- 27 of the 29 bylines say "Economy & Markets desk" by default (`build_authors.py:85`), including science pieces (harvard-pacific-spherules-interstellar-claim-2026, ai-riemann-hypothesis-science-2026).

List: `reports_without_desk.txt`.

Fix: let the three readers accept kind "report" with the desk from its own badge (`build_search.badge_category`), so these reports get a card in their desk hub, articleSection and the three-level breadcrumb. Same design, more entries in an automatic list.

### NEWS-05 (medium) - one report in the current news sitemap has no H1

platform-crowds-eindhoven-tehran.en.html (published 2026-12-22, listed in news-sitemap.xml) has 0 `<h1>`: its headline is `<div lang="en" data-h1>`, and it shows two bylines. The Persian source was written with the attribute order `<div lang="en" data-h1>`; `scripts/h1fix.py:67` `promote()` only matches `<div data-h1 ...>`, and `build_authors.py:118` has the same assumption. It is the only indexable fa/en page without an H1.

Fix: make both patterns accept `data-h1` anywhere in the tag; let `seo/check.py` warn when a page in the news sitemap has no H1.

### NEWS-06 (low) - headline, title and H1 disagree on 146 reports

`<title>` (which feeds the JSON-LD headline and news:title) differs from the visible H1 on 77 fa + 69 en reports, mostly older ones. Google News uses the H1/title pair to pick the headline. List: `title_h1_differ.txt`. Fix: take `headline` and `news:title` from the visible H1 of the page's language when it is <= 110 characters (`build_seo.py:385`, `:737`); titles stay as written.

### NEWS-07 (low) - feeds: English channel description in the Persian feed, stale enclosure lengths, no WebSub hub

- feed.xml (`<language>fa`) has an English `<description>`: `build_seo.py:806` uses ORG["description"] for both feeds; the Persian text is already in LD_FA (`:504`).
- 5 enclosures in feed.xml carry a wrong `length` (e.g. book-uncommon-grounds card.webp: 59,770 declared, 35,522 on disk): feeds are written by build_seo.py before make_thumbs.py rewrites card.webp in the same run (seo.yml order). Self-heals at the next run.
- Persian item descriptions of book summaries end in English ("... Ditoman book…"): the Persian meta description of those pages is bilingual (belongs to the titles/descriptions dimension).
- No `<atom:link rel="hub">`; a WebSub ping from seo.yml after the push would tell subscribers (and Google's feed fetcher, as far as it still uses WebSub - not verifiable from here) within seconds.
- Items carry description only (no content:encoded, no dc:creator); fine for discovery, optional for readers.

### NEWS-08 (low) - dateModified is a bare date and comes from a heuristic

192 of 496 reports have dateModified as `YYYY-MM-DD` (no time, no zone) next to a full-timestamp datePublished (`build_seo.py:391-394`, `human_date()` uses `%cs`). The value is the last commit by a person touching fewer than 80 files; clusters (fa: 15 pages on 12-03, 22 on 12-04, 17 on 12-09) suggest some are template batches rather than content edits. Not verifiable without reading old diffs. Fix: use the commit timestamp (`%cI`, UTC) and keep data/content-edits.json as the override.

### NEWS-09 (low) - two book summaries are typed NewsArticle

book-absent-superpower and book-stop-letting-everything-affect-you (fa + en) are NewsArticle because they are not in data/books/catalog.json (`build_seo.py:384`). They are correctly kept out of the news sitemap (`:732`). Fix: `kind = "Article"` when the base name starts with "book-".

### NEWS-10 (info) - points for the manager

- **Publisher Center**: as far as known here, Google stopped accepting manually added publications in 2024 and builds publication pages automatically; there is nothing to submit for inclusion. If a Publisher Center entry already exists, its publication name must read exactly "Ditoman" (the value of news:name). The repository cannot check this.
- **Search Console**: coordination/PROJECT_STATUS.md says news-sitemap.xml is not registered. `.github/workflows/gsc-sitemap-admin.yml` (operation "submit-news-sitemap") can do it if the service account has Full permission; otherwise add it by hand under Sitemaps.
- **Named people**: all five editors are published as codes (SMA, SA, Sh.Kh, MA, AZ; data/authors.json). Google News transparency expects information about authors and about the company behind the publication; real names, a legal entity and a postal address on about/contact are the manager's decision.
- NewsMediaOrganization could also name `masthead` (authors.html) and `ethicsPolicy` (editorial.html); not a documented Google requirement.

---

## 3. Other observations (not findings)

- An empty news sitemap (`<urlset>` with no URL) is written when nothing was published for 48 h; Search Console may show a warning, Google documents it as harmless.
- The hero `sizes` attribute says 760 px while the picture is drawn at 860 px on desktop, so a 1x desktop screen gets the 800 px file slightly upscaled (render.json). Belongs to the performance / image dimension.
- GitHub Pages serves feeds as application/xml (not application/rss+xml) and stamps every page with the deploy time as Last-Modified; neither can be changed from the repository.
- sitemap.xml: 418 URLs share lastmod 2026-12-08 (belongs to the sitemap dimension).
