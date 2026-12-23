export const meta = {
  name: 'ditoman-seo-deep-audit',
  description: 'Deep read-only SEO audit of ditoman.com across 14 dimensions; every finding is re-checked by an adversarial verifier; a completeness critic looks for gaps',
  phases: [
    { title: 'Audit', detail: '14 read-only auditors, one per SEO dimension' },
    { title: 'Verify', detail: 'one adversarial verifier per dimension re-measures every finding' },
    { title: 'Gaps', detail: 'completeness critic investigates what no auditor covered' },
  ],
}

// Run with Workflow({scriptPath, args: {scratch: '<session scratchpad>/audit', repo: '/home/user/ditoman', port: 8787, commit: '<main sha>'}})
// Before running: build <scratch>/inventory.json with tools/inventory.py and start a static server of the repo on the port (see HANDOFF.md).
const A = (typeof args === 'object' && args) || {}
const ROOT_SCRATCH = A.scratch || '/tmp/ditoman-seo-audit'
const REPO = A.repo || '/home/user/ditoman'
const PORT = A.port || 8787
const COMMIT = A.commit || 'HEAD'

const CTX = (scratch) => `You are part of a deep, read-only SEO audit of https://ditoman.com (a Persian/English news, market-data and learning site about Iran's economy, industry and technology). The owner wants the best possible Google visibility and speed.

## Ground truth about the site
- Static site on GitHub Pages (classic Jekyll build from branch 'main', custom domain via CNAME). No server-side code; no control over HTTP headers or redirects (GitHub Pages: gzip, cache-control max-age=600, etag).
- Repository checkout: ${REPO} (full commit history is available; blobs of OLD commits are fetched lazily, so avoid 'git log -p' or reading old revisions in bulk). The checked-out branch equals main at commit ${COMMIT}.
- All pages are *.html files in the repository ROOT (2,670 files). Naming: 'X.html' = Persian (base language, html lang="fa" dir="rtl"), 'X.en.html' = English. Eight other editions 'X.<ar|zh|tr|ru|pt|es|fr|de>.html' (55 pages each) are intentionally 'noindex, follow' and left out of the sitemaps, except their homepages index.<lang>.html. ONLY Persian and English are in scope.
- Indexable today: 1,100 fa + 1,097 en pages (+ 8 other-language homepages). sitemap.xml lists 2,204 URLs; news-sitemap.xml lists reports of the last 48 hours.
- Page families (by base name): reports/news (NewsArticle, roughly 250 per language), book summaries 'book-*.html' (332), lessons 'lesson01..lesson50.html', price pages '*-price*.html' (17) plus prices.html, bourse.html, calendar.html, company profiles (data/companies/*.json -> '<slug>.html', about 150), "markets atlas" pages for bazaars and malls in Iran and abroad (pages containing data-markets-atlas="", about 200), an art encyclopedia ('art-*', 'artist-*', 'artwork-*', 'museum-*'), the Iran navigator 'iran*.html', guides ('guides*.html', deliberately noindex,nofollow for now), author pages 'author-*.html', and hubs (index, posts, markets, technology, lights-on, learn, books, companies, culture, health, automotive, housing, fact-check, press, world, shorts ...).
- Pages are GENERATED or maintained by Python builders in scripts/, run by the GitHub Actions workflow .github/workflows/seo.yml ("Search upkeep") on every push of pages and every 4 hours, in this order: build_markets_atlas.py, build_chrome.py (shared header/menu/footer/shell and theme.css), build_nav.py, build_authors.py, build_en_pages.py (X.html is the bilingual SOURCE of X.en.html), build_ar_pages.py, build_lang_pages.py, build_seo.py (canonical, Open Graph/Twitter, robots, JSON-LD inside the seo:start / seo:end comment markers, sitemap.xml, news-sitemap.xml, feed.xml, feed.en.xml), make_thumbs.py, build_search.py (search-index.json; it also runs build_front.py for the homepage), build_links.py (automatic in-text cross links from data/links.json), section_index.py, pages_trim.py (writes the exclude list of _config.yml so the published site stays under 1 GB), audit_editorial_images.py, seo/check.py (warnings only), publish_check.py. The hreflang block (hreflang:start / hreflang:end markers) comes from scripts/i18n/hl.py. Since 23 Dec 2026 scripts/fa_only.py strips the hidden English text from X.html and keeps it compressed inside an HTML comment in the same page (X.html stays the source for X.en.html). Other bots push prices (market/, prices-live.yml, daily-report.yml), the homepage main section (home.yml), Telegram posts and books.
- Therefore the SOURCE OF TRUTH for any site-wide defect is a script or a data file, not the generated HTML: a manual fix inside generated blocks is overwritten at the next run. Always trace a finding to the script / function / line that produces it (file:line).
- Project documentation (Persian) worth reading when relevant: coordination/ARCHITECTURE.md, coordination/PLAN-2027-Q1.md, coordination/PROJECT_STATUS.md, coordination/QA_REPORT.md and the top of coordination/CHANGELOG.md. Existing checkers: scripts/seo/check.py, scripts/seo/audit.py, scripts/preflight/audit.py.

## Hard project rules (standing decisions of the site manager) - every recommendation must respect them
1. Page URLs (the .html addresses) never change; no page or section is removed.
2. Menu and visual design (colours, fonts, logo, layout, what the reader sees) stay exactly as they are. Invisible / technical changes (head tags, structured data, attributes, loading behaviour, file weight, text of titles and descriptions) are fine as long as the rendered page looks the same.
3. Only Persian and English; the eight other editions are not touched.
4. Foreign-market pages stay indexable (never propose noindex for them).
5. No invented numbers, dates, names or links. If something cannot be measured from here, say so.
6. Automated publishing (prices, calendar, press, bourse, books, Telegram) must not be disrupted.
A recommendation that needs something outside these rules or outside the repository (Search Console, DNS, GitHub settings, Publisher Center, backlinks) is still worth reporting, but mark it fix_scope="manager-action" (or within_rules=false and say why).

## Working rules for you
- STRICTLY READ-ONLY inside ${REPO}: do not create, edit, move or delete anything there; do not run the build scripts there (they rewrite pages); no git command that changes state (no checkout, commit, stash, reset, pull, fetch, gc). To experiment with a script, copy what it needs into your scratch directory first.
- Your scratch directory (create it with mkdir -p): ${scratch} . Put your scripts, raw data and your full report there. Do not write to /tmp directly or to other auditors' directories.
- Ready-made resources:
  - ${ROOT_SCRATCH}/inventory.json : one object per root page (all 2,670) with: name, base, lang, size (chars), head (chars), html_lang, dir, title, desc, canonical, robots, noindex, hreflang [[lang, href], ...], og_image, og_type, h1 (count), h1_text, ld_types, ld_err, words (rough count of visible words), imgs, img_noalt, img_nowh (img tags without a width attribute), css [...], js [...], inline_css (chars), inline_js (chars), comments (chars of HTML comments), generator, refresh.
  - A local static server of the current repository tree: http://127.0.0.1:${PORT}/ (python http.server: no gzip and no extensionless URLs; fine for rendering tests, not for network numbers).
  - The LIVE site https://ditoman.com/ is reachable with curl through the pre-configured proxy (never disable TLS verification, never unset the proxy). Be polite: sequential requests, about 150 requests in total from you at most, no load testing.
  - Headless Chromium and Playwright are preinstalled: in Node, require('playwright') and chromium.launch() work from any directory (do NOT install Playwright or browsers). Lighthouse is not installed; if you really want it, run 'npm install lighthouse' inside your scratch directory and point it at /opt/pw-browsers/chromium with --headless --no-sandbox (optional; drop it if it does not work quickly).
  - python3 with bs4, lxml, PIL, numpy, requests and yaml. The 4 CPU cores are shared with other auditors: keep heavy jobs short and never run more than 2 browser pages at once.
- Evidence standard: every finding needs evidence someone else can re-check: exact file names or URLs, counts computed over ALL relevant pages (not a guess from three samples), the command or script used (keep it in your scratch directory), and the generating script (file:line). Separate what you measured from what you infer. Do not report generic SEO advice that you have not tied to the actual state of this site. If something is already done well, list it in already_good in one line instead of inventing a problem.
- Google facts: rely on Google Search Central documentation as you know it, applying the CURRENT state where requirements changed (for example: FAQ and HowTo rich results restricted in 2023, sitelinks search box retired in 2024, INP replaced FID in 2024). If you are unsure, say so.
- Severity scale: critical = blocks indexing or ranking for many pages, or a live breakage; high = clear, measurable loss of ranking, visibility or Core Web Vitals on many pages or on the most important pages; medium = real but limited; low = polish; info = observation only.
- Write the full report (all details, tables, lists of affected pages) to ${scratch}/report.md and keep your structured return compact: each string field at most about 500 characters ('fix' up to about 800); long lists go into files that you reference by path.
- Your final answer is the structured object, not a message to a human.`

const SEV = ['critical', 'high', 'medium', 'low', 'info']
const FINDING = {
  type: 'object',
  properties: {
    id: { type: 'string', description: 'short stable id with a dimension prefix, e.g. SD-03' },
    title: { type: 'string' },
    severity: { type: 'string', enum: SEV },
    evidence: { type: 'string', description: 'measured facts: counts, example files/URLs, command or script path' },
    affected: { type: 'string', description: 'how many pages and which families' },
    root_cause: { type: 'string', description: 'script/function/file:line or data file that produces it' },
    fix: { type: 'string', description: 'concrete change, respecting the project rules' },
    fix_scope: { type: 'string', enum: ['script', 'data', 'content', 'config', 'manager-action', 'none'] },
    within_rules: { type: 'boolean' },
    impact: { type: 'string', description: 'expected effect on ranking, visibility, CTR or speed' },
    risk: { type: 'string' },
    effort: { type: 'string', enum: ['S', 'M', 'L'] },
    confidence: { type: 'string', enum: ['high', 'medium', 'low'] },
  },
  required: ['id', 'title', 'severity', 'evidence', 'affected', 'root_cause', 'fix', 'fix_scope', 'within_rules', 'impact', 'effort', 'confidence'],
}
const FINDINGS = {
  type: 'object',
  properties: {
    summary: { type: 'string', description: 'the state of this dimension in 3-6 sentences' },
    already_good: { type: 'array', items: { type: 'string' } },
    findings: { type: 'array', items: FINDING },
    manager_actions: { type: 'array', items: { type: 'string' }, description: 'things only the site owner can do outside the repository' },
    report_path: { type: 'string' },
  },
  required: ['summary', 'findings', 'report_path'],
}
const VERDICTS = {
  type: 'object',
  properties: {
    summary: { type: 'string' },
    verdicts: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          id: { type: 'string' },
          verdict: { type: 'string', enum: ['confirmed', 'partially', 'refuted', 'unverifiable'] },
          severity: { type: 'string', enum: SEV, description: 'your own severity after re-measuring' },
          notes: { type: 'string', description: 'what you re-measured and what differs from the auditor' },
          corrected_fix: { type: 'string', description: 'only when the proposed fix is wrong, unsafe or incomplete' },
        },
        required: ['id', 'verdict', 'severity', 'notes'],
      },
    },
    missed: { type: 'array', items: FINDING, description: 'important problems of this dimension the auditor missed' },
  },
  required: ['summary', 'verdicts'],
}

const DIMS = [
  { key: 'crawl', title: 'Crawlability, indexability, sitemaps, canonicals, duplicate URLs', brief: `
- robots.txt: syntax (including the rule 'Disallow: /telegram/*.md$'), what is crawlable that should not waste crawl budget (JSON data, search-index.json of 4.3 MB, search-local/, market/ JSON, pdf/, drafts/, telegram/*.md, calendar/, data/), remembering that GitHub Pages cannot send X-Robots-Tag.
- What is actually published (the exclude list of _config.yml, scripts/pages_trim.py) versus what pages link to.
- sitemap.xml: is every indexable fa/en page listed; any noindex, non-canonical or missing URL; are the lastmod values truthful (read how build_seo.py computes them: human_date, _edit_map, DATA_SOURCES; look for mass same-day values and for bot-updated pages such as prices and the homepage); size limits; PDFs listed; would image or other sitemap extensions or a sitemap index help.
- news-sitemap.xml: only basic validity here (the news auditor goes deeper).
- Canonical tags on all pages. Three brand-new book pages currently have no canonical/JSON-LD/OG because the metadata run has not processed them yet: explain and quantify the window between a page push and the metadata run from the workflow triggers and schedule, and whether pages can be crawled in that incomplete state.
- Duplicate URL variants on the LIVE site: /X versus /X.html (GitHub Pages serves both), /index.html versus /, trailing slash, upper case, ?lang=en and ?utm_ parameters, http to https, www to apex. Do canonicals neutralise each variant? Count internal links across ALL pages that point at a non-canonical variant (index.html, ?lang=, extensionless, absolute http, www).
- 404 handling on the live site (status code, soft 404) and the content of 404.html.
- The noindex set: is each noindex intentional (classic.html, guides*, ...)? Count links from indexable pages to noindex pages. Effect of 'noindex, nofollow' on the guides.
- The eight other editions (55 pages x 8): are they linked from fa/en pages (count links and where), are they in hreflang clusters, how much crawl budget can they absorb.
- IndexNow key file and its use in seo.yml; feed discoverability.
- Skip orphan pages and click depth (the internal-links auditor covers them).` },

  { key: 'schema', title: 'Structured data (JSON-LD) and rich-result eligibility', brief: `
- Extract ALL JSON-LD from the 2,197 indexable fa/en pages; per page family summarise node types and properties, then validate against Google's CURRENT structured-data requirements:
  - Article / NewsArticle: image (Google recommends several high-resolution images in 16x9, 4x3 and 1x1; many reports currently expose editorial/<slug>/16x9-800.webp (800x450) although 16x9-1600.webp and og.jpg (1200x630) exist on disk: measure, by reading the image files, how many article pages point at an image narrower than 1200 px, at a missing file, or at a non-photo such as a logo), author (Person with url; organisation fallback), datePublished / dateModified (time zone, plausibility), headline (cut at 110 characters in the middle of a word?), publisher and logo.
  - BreadcrumbList (names, URLs, language of crumb names per edition, last item), NewsMediaOrganization (logo, sameAs, contactPoint), WebSite (site name; the sitelinks search box is retired), ProfilePage (author pages, artists), FAQPage (32 pages: does the visible page contain the same questions and answers? FAQ rich results are limited to well-known government and health sites since 2023), the Book entity on book summaries (be accurate about what Google really supports), CollectionPage / ItemList, lessons (Article today: would Course or LearningResource be valid and useful?), price pages (WebPage today: is Dataset or another type appropriate and supported?), company profiles (WebPage + about Organization: could a richer Organization node be built truthfully from data/companies/*.json?), markets atlas (structured_market in scripts/build_markets_atlas.py: which type, is it valid for a local business / shopping centre), videos or shorts (VideoObject?), speakable.
- Consistency: @id linking (are the WebSite / Organization nodes referenced by @id on inner pages but defined only on the homepage?), inLanguage, URL equality with the canonical, duplicate or conflicting hand-written JSON-LD outside the seo block, HTML escaping, JSON validity, values in the wrong language.
- Per family: which rich results is the site eligible for today, and what exactly is missing for eligibility.` },

  { key: 'onpage', title: 'Titles, descriptions, headings, on-page text hygiene', brief: `
- Titles: length distribution in characters and estimated pixel width per language and family (176 are longer than 65 characters and 48 shorter than 25: list them by family, show the worst); what cap_title() in build_seo.py does and does not do; brand suffix policy (which families end with the brand and which do not); title versus H1 versus og:title mismatches (build_seo.py only ADDS missing og/twitter tags and keeps hand-written ones: find pages whose og:title, og:description or twitter:* differ from the title / meta description, i.e. stale); duplicate and near-duplicate titles and descriptions inside one language (normalise digits and whitespace); titles that spend their first 30 characters on boilerplate (for example the book-summary prefix) versus leading with the searched phrase; the templates of programmatic families (companies, markets atlas, art, prices): show each template and judge it.
- Meta descriptions: length, the ellipsis cuts made by cap_description() (count descriptions ending with the ellipsis character), duplicates, descriptions that merely repeat the title or the first paragraph.
- H1: pages with 0 or 2 H1; H1 versus title; heading-level skips (count pages, name the templates).
- Persian text hygiene in titles, descriptions and H1: Arabic letters (yeh, kaf) instead of the Persian ones, missing or wrong zero-width non-joiners, mixed digit systems: relevant for matching queries; count and list.
- html lang / dir, charset, viewport (briefly), meta keywords, leftover meta such as x-title-en, hidden text blocks.
- Image alt text across pages: empty alt on non-decorative images, the same alt repeated on many images, alt text in the wrong language on English pages, generic file names.
- URL slugs: length and readability (they cannot change; only note).` },

  { key: 'perf', title: 'Lab performance and Core Web Vitals on the live site', brief: `
- Measure with Playwright on the LIVE site, mobile emulation (390x844, deviceScaleFactor 2, CPU throttling 4x through CDP Emulation.setCPUThrottlingRate, network throttling close to "Slow 4G" through CDP Network.emulateNetworkConditions: about 1.6 Mbit/s down, 750 kbit/s up, 150 ms latency), 3 runs each and take the median: TTFB, FCP, LCP (and the LCP element with its resource URL), CLS (and the shifting nodes from layout-shift entries), total blocking time / long tasks, transferred bytes by resource type, request count, render-blocking resources. Templates, in fa and en: the homepage (/ and /index.en.html), a recent report, a book summary, a lesson, prices.html, one single-price page, bourse.html, a company profile, a markets-atlas page, iran.html (781 KB of HTML with 204 KB inline JS), books.html (947 KB), posts.html. Optionally Lighthouse on 3-4 of them.
- Per template, name the concrete causes of slow LCP, CLS or blocking time: the render-blocking CSS chain (fonts.css, theme.css, site.css, inline style blocks), font loading (which woff2 files are requested, their sizes, whether the preload matches a font that is really used, font-display, flashes; the Google Fonts "Inter" request and whether Persian pages need it), the LCP image (lazy-loaded? fetchpriority? preloaded? right size for the viewport? format), images without width/height (2,355 img tags without width on 1,282 pages: which ones actually shift layout), JavaScript (what runs on load: lang.js 50 KB, search.js, menu.js, share.js, join-bar.js, markets-atlas.js; are the i18n-*.js files of 240 KB each fetched on fa/en pages; when is search-index.json of 4.3 MB fetched), third parties (googletagmanager, GoatCounter, fonts.googleapis.com), HTML and DOM size, the localStorage language scripts in the head.
- Each finding names the script that emits the tag (scripts/build_chrome.py, build_front.py, build_seo.py lazy_first(), make_editorial.py, ...) and a fix that does not change what the reader sees.
- Field data: try the public CrUX / PageSpeed Insights API without a key (it may answer 429); if no field data is available, say so plainly.
- Other auditors use the CPU at the same time, so CPU-bound numbers are noisy: report medians, say so, and base conclusions on structural causes (waterfall, bytes, blocking chains) more than on absolute milliseconds.` },

  { key: 'assets', title: 'Static weight: HTML, CSS, JS, fonts, images, published files', brief: `
- HTML: size distribution per family (raw and gzip -9); what fills it: inline style blocks (how much is identical across pages and could live in a cached CSS file: the homepage carries about 55 KB of inline CSS, reports about 6 KB), inline scripts, HTML comments (the fa_only stash, the nav stashes 'nav2d:' and 'nav1f:': zlib+base64 payloads that gzip cannot shrink: measure their gzip cost per page and site-wide, and their effect on text-to-HTML ratio and crawl bytes), inline SVG icons repeated in header, menu and footer, duplicated markup (for example both language logos on every page), whitespace.
- CSS and JS files: sizes raw and gzip; cache-busting query strings (?v=...): is the version bumped when the file changes (compare the last commit date of each file with the v values written in pages; a stale v with max-age=600 is harmless, a changed file with an unchanged v is not a problem on GitHub Pages either: explain what actually matters); unused CSS share (Playwright coverage on 3 templates); minification; defer / async; files loaded on page types that do not need them.
- Fonts: the files in fonts/, sizes, formats, unicode-range / subsetting, font-display, preloads versus fonts really used above the fold, variable fonts.
- Images: formats (PNG or JPEG still referenced where WebP twins exist), intrinsic dimensions versus rendered size (oversized), srcset / sizes correctness, lazy loading (loading=lazy on above-the-fold or LCP images; eager below the fold), decoding=async, missing width / height (2,355 tags: which templates and scripts emit them), og image sizes, image weight per template; the 50 largest PUBLISHED files honouring the exclude list of _config.yml.
- Published but unneeded: files served on the live site that no page uses (JSON, markdown, source images), by size; confirm a few on the live site with HEAD requests.
- Name the generating script for each item and a fix that keeps the rendering identical.` },

  { key: 'links', title: 'Internal linking and site architecture', brief: `
- Build the complete internal link graph over the indexable fa and en pages (resolve relative hrefs; separate header / menu / footer links from in-content links). Report: orphans (no inbound link from another indexable page of the same language), pages reachable from one hub only, click depth from the homepage (BFS) per language with the list of pages at depth 4 or more, inbound-link distribution per family (median and minimum), internal PageRank top and bottom 30 per language, hubs that are very heavy (books.html 947 KB, iran-industry-companies.html 1.1 MB, companies.html) and whether segmented alternatives exist.
- Links pointing to noindex pages, to the eight other editions, to non-canonical variants (index.html, ?lang=), to missing files and to missing #fragments (verify against the files), nofollow on internal links, and links crawlers cannot follow (onclick, data-href, buttons): especially the language switcher, the menu panel (hidden attribute), tabs or "load more" on hubs (is every item present as an a href in the static HTML?), search results.
- Cross-language linking: does each fa page link to its en twin with a crawlable anchor and the reverse? Count en-to-fa and fa-to-en links inside main content that look accidental.
- Anchor text: generic anchors, empty anchors (image links without alt), and the automatic cross links of scripts/build_links.py with data/links.json: density per page, repetition of the same target, self links, links inside headings.
- Related content: do reports, books, lessons and company profiles carry related / next / previous blocks; are there tag landing pages (data/tags.json); are breadcrumbs visible to readers or only in JSON-LD; how do archives work (posts.html and the desk hubs: how many items are in the static HTML; do older reports fall off every hub over time and end with few inbound links?).
- External links: counts, rel attributes, obviously malformed URLs. Do not fetch external sites in bulk.` },

  { key: 'content', title: 'Content quality, duplication, E-E-A-T', brief: `
- Near-duplicate and thin-content analysis over indexable pages per language: extract the main content (strip the shared header, menu, footer), compute shingle / Jaccard or simhash similarity inside each family; report clusters of near-duplicates and the share of boilerplate per family (companies, markets atlas, art records, iran-*, price pages, book summaries, lessons). Which programmatic families risk being treated as scaled or thin content, and what unique data does each page carry?
- fa/en parity: word counts per pair; pairs where one side is much shorter; English pages with Persian text left in visible content and Persian pages with long Latin passages (fa_only ran today: verify the current state on the checkout).
- E-E-A-T signals in the rendered report template: visible byline linked to the author page, visible published / updated dates with time datetime, sources and citations, substance of author pages (author-*.html, authors.html), content of about / editorial / contact pages, fact-check labelling, corrections policy, ownership and funding transparency, contact details; YMYL exposure (finance, crypto, health content; promotion of the site's own TMN token; "learn and earn") and whether risk notices exist. Report facts and the SEO risk only.
- Cannibalisation: groups of pages in one language aiming at the same head term (title / H1 overlap), for example several bitcoin-quantum pieces, the price hub versus single-price pages, the companies hub versus industry hubs.
- Freshness: date-bound claims in titles (years), visible timestamps on price pages, visibility of "last updated".
- Content that appears only through JavaScript (prices, posts feed, calendar, bourse tables): from reading the HTML, flag families whose static HTML lacks meaningful text (the rendering auditor measures the DOM; you only flag from the source).` },

  { key: 'news', title: 'Google News, Top Stories and Discover readiness', brief: `
- news-sitemap.xml against the Google News sitemap rules (publication name must equal the name in Publisher Center: report what is used; language codes; publication_date; title; only the last 2 days; at most 1,000 URLs; fa and en both listed); the latency between a report being pushed and its appearance in the sitemaps (seo.yml triggers, the 4-hourly schedule, home.yml).
- Report template signals: visible headline in h1, visible date with a time element, visible byline, a large image near the top (what is the largest image actually served on a report page), 'max-image-preview:large' on every report, og:image dimensions (Discover wants at least 1200 px wide; many reports expose 800x450): measure the distribution of og:image and JSON-LD image widths over ALL NewsArticle pages by reading the image files; presence of article:published_time, article:modified_time, article:author, article:section; NewsArticle fields; plausibility of datePublished (= first commit time on main) on a sample, including residue of the 9 Dec incident in which many pages were stamped 2026-12-07.
- News hubs (posts.html, markets.html, technology.html, ...): crawlable links to the newest reports, freshness of their static HTML, archive depth.
- Feeds feed.xml and feed.en.xml: RSS 2.0 validity, dates, enclosure, guid, self link, item count, description only versus full content, link rel=alternate on pages, WebSub hub.
- Transparency pages Google News expects (about, editorial policy, contact, authors): present and linked site-wide?
- What only the manager can do (Publisher Center, submitting the news sitemap in Search Console): list precisely.` },

  { key: 'i18n', title: 'International SEO: Persian and English editions', brief: `
- hreflang as implemented in scripts/i18n/hl.py: does every indexable fa/en page carry fa + en + x-default, self-referencing, reciprocal, absolute, pointing at canonical indexable URLs; pages existing in one language only; the x-default choice (fa); homepages list 10 languages (the 8 other homepages are indexable): consistent? hreflang on noindex pages.
- The language scripts in the head: the block between the 'fae-go' comment markers (reads localStorage 'ditoman-lang' and the ?lang= parameter and may location.replace to X.en.html) and the data-lang attribute script. Read the exact code, explain when it redirects, and assess the risk for Googlebot (no stored state; ?lang=en URLs: count internal links, feed links and Telegram post links carrying ?lang=; what canonical such URLs get), for users arriving from Google, and for social crawlers.
- Language purity after fa_only (23 Dec): on the current checkout, visible Latin-word counts on fa pages and Persian-character counts on en pages (per family, the worst 30 each), leftover lang="fa" spans in en pages, html lang correctness, og:locale, JSON-LD inLanguage, English text in the head or ARIA labels of Persian pages (for example aria-label="Open menu", meta x-title-en) and Persian text in the head, alt or ARIA of English pages.
- English edition quality: en titles and descriptions present and English; en pages nearly identical to fa (untranslated); en pages whose main content is much shorter than fa.
- The language switcher: is the link to the other language a crawlable a href on every page?
- The eight other editions: confirm they are consistently noindex,follow, absent from the hreflang clusters of fa/en inner pages and from the sitemaps; count links from fa/en pages into them. Do not propose editing those editions.` },

  { key: 'keywords', title: 'Search demand and SERP fit (Persian and English)', brief: `
- Goal: find where this site's existing pages can realistically win Google traffic, and which on-page changes (titles, H1, descriptions, intro sentences, structured data, internal anchors: all changeable through data and scripts without touching design or URLs) would raise rankings and click-through.
- Use web search: load the WebSearch tool through ToolSearch if it is not already available. If no web search or fetch tool works here, say so and base the analysis on your knowledge of the Persian search landscape, clearly labelled as such. Never invent search-volume numbers.
- For each page family, identify the query patterns people really type and compare them with the current title / H1 / description templates: price pages (dollar, gold, coin, tether, exchange-rate queries are extremely competitive in Iran: which long-tail or differentiated angles are realistic: history and charts, year-specific queries, converters), bourse, calendar, book summaries (summary of book X, introduction to book X, book X by author Y), lessons (definition queries of the "what is X" kind: compare lesson titles with that phrasing), company profiles (company name, stock symbol), markets atlas (where is market X, address, opening hours), Iran navigator and services (government portals, registration queries), the art encyclopedia, reports (news and evergreen explainers), and the English edition (queries about Iran's economy, industry and companies in English, where competition is thin and wins may be easiest).
- Deliver in your report: for each family a table of 5-15 representative pages: current title / H1 / description, the main query intent, the gap, and a proposed pattern (keep the editorial tone; no clickbait; no invented facts). And a prioritised list of the 30 single pages with the highest potential (homepage, hubs, price pages, ...) with concrete rewritten titles and descriptions in Persian and English (title within about 60 characters where possible, description within 155), following the Persian orthography used on the site (zero-width non-joiner).
- Check Persian spelling variants that affect matching (for example the several spellings of "blockchain", "digital currency" versus "cryptocurrency" terms, Arabic versus Persian letters) in titles versus common query spellings.
- In the structured return, each finding is one opportunity (a family-level pattern or a high-value page) with the current state as evidence.` },

  { key: 'mobile', title: 'Mobile usability, page experience, accessibility that matters for SEO', brief: `
- With Playwright at 360, 390 and 768 px wide (and 1440 for sanity), on the fa and en versions of: the homepage, a report, a book summary, a lesson, prices, a single-price page, the books hub, a company profile, a markets-atlas page. Check: horizontal overflow, text smaller than 12 px, tap targets smaller than 48x48 CSS px or closer than 8 px in primary navigation, content hidden behind fixed bars, intrusive interstitials or overlays on first load (join-bar.js, consent or app banners: measure the share of the viewport they cover and when they appear: Google's intrusive-interstitial guideline), sticky elements, layout shifts while scrolling, font flashes, viewport meta, disabled zoom, contrast of body text and links on the dark background (WCAG AA) on the main templates, focus visibility, lang attributes on mixed-language spans, labels and ARIA on search and menu, alt on linked images, heading order, landmarks, skip link, the menu dialog when closed (is hidden content unreachable by keyboard), prefers-reduced-motion.
- JavaScript errors and failed requests in the console on each page (live site).
- Keep to problems that matter for Google's page experience, rendering, or accessibility-driven SEO; ignore taste. Fixes must not change the look.` },

  { key: 'tech', title: 'Hosting, security, headers, third parties, hygiene', brief: `
- LIVE checks with curl: the HTTP to HTTPS redirect chain, www to apex, HSTS, HTTP/2 or 3, compression (gzip only? brotli?), cache-control for HTML / CSS / JS / images / fonts, ETag and Last-Modified, content-type and charset for .html, .json, .xml, .webmanifest, .txt; the custom 404 (status 404? size); a non-existent .html and an extensionless path; directory URLs (/data/, /market/, /telegram/); files that should not be public (check a few: /coordination/README.md, /scripts/build_seo.py, /.github/, /drafts/, /telegram/admin/, /data/authors.json, /market/latest.json, /search-index.json): what is exposed, and does any of it create indexable junk (GitHub Pages cannot send noindex headers for non-HTML; what can robots.txt do).
- robots.txt correctness, site.webmanifest validity, favicon and touch icons, security.txt.
- Mixed content or http:// references in pages (count), protocol-relative URLs, external resources loaded (domains, count per page): GA4 gtag, GoatCounter, Google Fonts. The reachability and speed of these hosts for users INSIDE IRAN is a known practical concern that cannot be measured from here (say so); judge only whether each is loaded so that a hanging host cannot block rendering (async / defer, the media=print trick, no @import or url() to external hosts inside fonts.css, theme.css, site.css).
- target=_blank without rel=noopener (count), inline event handlers; note only.
- GitHub Pages limits that matter for SEO (no 301 for moved pages, case-sensitive paths, the 1 GB site limit and pages_trim.py, the 10-minute cache, the soft bandwidth limit, the 10-minute build limit) and how close the repository is to each (estimate the published size honouring the exclude list of _config.yml).
- Jekyll hazards: any published file with YAML front matter, or Liquid tags (double curly braces, curly-percent) inside pages that Jekyll would process or break. If no HTML file starts with front matter Jekyll copies them verbatim: confirm by comparing a few live pages with the repository files byte for byte.` },

  { key: 'code', title: 'Review of the SEO build code for bugs and stale output', brief: `
- Read carefully: scripts/build_seo.py (all of it), scripts/i18n/hl.py, scripts/fa_only.py, scripts/build_chrome.py, scripts/build_links.py, scripts/section_index.py, scripts/build_search.py (news_pages, classify), the SEO-relevant parts of scripts/build_front.py (homepage head, cards, images), scripts/build_price_pages.py, scripts/build_en_pages.py, scripts/pages_trim.py, scripts/seo/check.py, .github/workflows/seo.yml and home.yml.
- Hunt for logic bugs and edge cases that produce wrong or stale SEO output, and prove each with real pages from the checkout. Leads to test (confirm or dismiss each with evidence): the want() helper adds a tag only when its marker string is absent ANYWHERE in the page (body text containing the marker suppresses the tag; hand-written og:title / og:description are never refreshed when the title changes: count mismatches); hero_image() takes the first img (logo exclusions; the 800 px variant instead of the 1600 px one or og.jpg; images from header or menu); the hand-maintained OG_OVERRIDE list versus editorial/<slug>/og.jpg files that exist on disk (count pages with an og.jpg that is not used); the hand list ARTICLES versus homepage_stories(); the headline[:110] cut; the dateModified logic (human_date, _edit_map ignoring commits that touch 80 or more files, data/content-edits.json); lastmod for bot-updated pages (DATA_SOURCES); the news window; feeds (FEED_SIZE, enclosure types); cap_title / cap_description on fa and en; lazy_first() moves loading=lazy first but nothing ever un-lazies the LCP image; the preload of IRANYekanXFaNum-Regular (fa only: is that font really the one used first?); robots meta handling for the other editions; has_noindex; sitemap eligibility; the canonical of index.html; skipped pages (404.html); idempotency ("running twice changes nothing": test on copies in your scratch directory, copying a handful of pages plus the scripts and data they need, or reason from the code where a faithful copy is impractical; never run builders inside the repository); the race between a page push and the metadata run (the three newest book pages are in that state now); concurrency of seo.yml with the other bots.
- For each bug: the minimal code change as a unified-diff-style snippet in your report, why it is safe for the eight other editions and for idempotency, and how to test it.` },

  { key: 'render', title: 'Crawler rendering, JavaScript dependence, live versus repository parity', brief: `
- For about 14 templates in fa and en on the LIVE site: fetch the raw HTML with curl (once with a Googlebot smartphone user agent, once with a normal one: identical?) and render with Playwright (JavaScript on); compare title, meta robots, canonical, hreflang, JSON-LD, h1, main text length, number of a href links, images. Identify content that exists only after JavaScript (price tables, posts feed, calendar, bourse, markets atlas, Iran map and data, search, share bar, language toggles) and content that JavaScript REMOVES or changes (the fae-go redirect, data-lang switching, anything that rewrites title, canonical or meta at run time: read lang.js, the i18n loaders, menu.js). With JavaScript disabled, is the primary content and every important internal link of each indexable page present?
- Resources that rendering needs but robots.txt blocks; requests failing during rendering (4xx / 5xx); reliance on localStorage or cookies; service worker; content injected from JSON files (market/latest.json, telegram/feed.json, search-index.json): does Google's renderer get it and is it also in the static HTML?
- Live versus repository parity: byte-compare about 40 live pages (mixed families, fa and en) with the repository files (main may be one metadata commit ahead: account for that) to confirm Jekyll publishes HTML verbatim. Then compute offline, over ALL indexable pages, every asset they reference (images, CSS, JS, fonts, including srcset) that is excluded from publishing by _config.yml (pages_trim.py and optimize_images.py write that list) or missing from the repository, i.e. broken on the live site; confirm a sample of about 100 on the live site with HEAD requests.
- Soft-404 and empty states: pages that render nearly empty when data is missing.` },
]

const auditPrompt = (d) => `${CTX(`${ROOT_SCRATCH}/${d.key}`)}

## Your dimension: ${d.title}
Audit this dimension exhaustively. Checklist (starting points, not limits: follow the evidence wherever it leads inside this dimension):
${d.brief}

Return the structured object: summary, already_good, findings (each tied to evidence and to the generating script), manager_actions, report_path (= ${ROOT_SCRATCH}/${d.key}/report.md). Order findings by severity. Prefer fewer, well-proven findings over many weak ones, but do not drop a real problem because it is small: mark it low.`

const verifyPrompt = (d, res) => `${CTX(`${ROOT_SCRATCH}/${d.key}-verify`)}

## Your role: adversarial verifier for the dimension "${d.title}"
Another auditor produced the findings below (full report: ${res.report_path || `${ROOT_SCRATCH}/${d.key}/report.md`}; their scripts and data are in ${ROOT_SCRATCH}/${d.key}/ and may be read, but not trusted). Try to REFUTE each finding by measuring again independently:
- reproduce the evidence with your own commands (full-site counts where the claim is site-wide; open the cited script lines and check the claimed root cause);
- check any claim about Google's behaviour against current Google documentation as you know it;
- check that the proposed fix (a) would really work given how the build pipeline regenerates pages (a fix in generated HTML is overwritten; a fix in a script must survive every later step of the chain, including fa_only.py and the builders that rebuild X.en.html from X.html), (b) respects the hard project rules, (c) has no side effect on the eight other editions, on what the reader sees, or on the bots.
Verdicts: confirmed (evidence reproduced and fix sound) / partially (real, but numbers, severity, root cause or fix need correcting: give the correction) / refuted (not reproducible or wrong) / unverifiable (cannot be checked from here: say what would be needed). When you cannot reproduce a claim, use refuted or unverifiable, never confirmed. Give your own severity after re-measuring. If you notice an important problem of this dimension that the auditor missed, add it to 'missed' with the same evidence standard. Give one verdict for EVERY finding id.

Auditor summary: ${res.summary}

Findings to verify (JSON):
${JSON.stringify(res.findings, null, 1)}`

phase('Audit')
log(`Starting ${DIMS.length} auditors; each is followed by its own verifier`)

const results = await pipeline(
  DIMS,
  (d) => agent(auditPrompt(d), { label: `audit:${d.key}`, phase: 'Audit', schema: FINDINGS }),
  (res, d) => {
    if (!res) return { dim: d.key, title: d.title, audit: null, verify: null }
    if (!res.findings || !res.findings.length) return { dim: d.key, title: d.title, audit: res, verify: null }
    return agent(verifyPrompt(d, res), { label: `verify:${d.key}`, phase: 'Verify', schema: VERDICTS })
      .then((v) => ({ dim: d.key, title: d.title, audit: res, verify: v }),
            (e) => ({ dim: d.key, title: d.title, audit: res, verify: null, error: String(e && e.message || e) }))
  },
)

const done = results.filter(Boolean)
const merged = done.map((r) => {
  const verdicts = {}
  for (const v of (r.verify && r.verify.verdicts) || []) verdicts[v.id] = v
  const findings = ((r.audit && r.audit.findings) || []).map((f) => {
    const v = verdicts[f.id]
    return { ...f, verdict: v ? v.verdict : 'unverified', verified_severity: v ? v.severity : f.severity, verifier_notes: v ? v.notes : '', corrected_fix: v && v.corrected_fix ? v.corrected_fix : '' }
  })
  const missed = ((r.verify && r.verify.missed) || []).map((f) => ({ ...f, verdict: 'added-by-verifier', verified_severity: f.severity, verifier_notes: '', corrected_fix: '' }))
  return {
    dim: r.dim, title: r.title,
    summary: r.audit ? r.audit.summary : 'AUDITOR FAILED',
    verify_summary: r.verify ? r.verify.summary : (r.error ? `VERIFIER FAILED: ${r.error}` : 'not verified'),
    already_good: (r.audit && r.audit.already_good) || [],
    manager_actions: (r.audit && r.audit.manager_actions) || [],
    report_path: r.audit ? r.audit.report_path : '',
    findings: findings.concat(missed),
  }
})
const failed = DIMS.filter((d) => !done.find((r) => r.dim === d.key && r.audit)).map((d) => d.key)
if (failed.length) log(`Auditors without a result: ${failed.join(', ')}`)
log(`Audit done: ${merged.reduce((n, r) => n + r.findings.length, 0)} findings across ${merged.length} dimensions`)

phase('Gaps')
const overview = merged.map((r) => `### ${r.dim}: ${r.title}\n${r.summary}\n` + r.findings.map((f) => `- [${f.verified_severity}/${f.verdict}] ${f.id} ${f.title}`).join('\n')).join('\n\n')
const gaps = await agent(`${CTX(`${ROOT_SCRATCH}/gaps`)}

## Your role: completeness critic
Fourteen auditors (crawl/index, structured data, on-page, lab performance, static assets, internal links, content quality, news/Discover, fa/en international, keyword demand, mobile/accessibility, hosting/tech, SEO build code, rendering/parity) have finished and each finding was re-checked by a verifier. Their summaries and finding titles are below; full reports are in ${ROOT_SCRATCH}/<dimension>/report.md.
Your job: find what is MISSING. Think about what a top technical SEO consultant would still ask about this particular site that nobody answered: a check that was not run, a page family nobody looked at, an interaction between two dimensions (for example a fix proposed by one auditor that would undo another's), a risk in the publishing pipeline for search, a quick win that falls between dimensions, image search and video search, PDF indexing (whitepaper PDFs and pdf/*.pdf versions of reports: duplicate content against the HTML pages? canonical for PDFs is impossible on GitHub Pages), the telegram/*.md files and other non-HTML documents, the site search page, pagination, the homepage title and positioning, the authorship model, how fast a new report becomes fully indexable, anything else you can think of.
Then INVESTIGATE the most important gaps yourself with the same evidence standard and return them as findings (at most 12, each proven on this site). Do not repeat findings that already exist; if you believe an existing finding is wrong or two findings conflict, say so in the summary with the ids.

Existing findings:
${overview}`, { label: 'completeness-critic', phase: 'Gaps', schema: FINDINGS })

return { dimensions: merged, gaps, failed }
