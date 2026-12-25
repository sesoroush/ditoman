# ممیزی و بهینه‌سازی عمیق SEO — سند تحویل کار (HANDOFF)

> **برای مدیر (SMA):** این پوشه وضعیت کارِ «ممیزی و بهینه‌سازی عمیق SEO» را نگه می‌دارد تا هر نشست تازه‌ی Claude بتواند از همان‌جا ادامه دهد. تا این لحظه **هیچ صفحه، اسکریپت یا workflowی تغییر نکرده**؛ فقط همین پوشه به شاخه‌ی `claude/festive-edison-9rkulw` اضافه شده است. این پوشه روی سایت منتشر نمی‌شود (`coordination/` در `_config.yml` مستثناست).
>
> The rest is written in English for the next assistant session. Keep the status table below up to date at every milestone.

## 1. Mission and authority

Manager's order in chat, 23 Dec 2026 (SMA): *"Examine the site for SEO in the deepest possible way and optimise it in the best possible way, so that it is seen fastest and best and its Google ranking improves. Start."*

This is an explicit manager order, i.e. a FREEZE exception for SEO work (same basis as CL-2026-12-23-06, "SEO phase 1"). It is done on a separate branch and reaches `main` only after the manager approves. Do not open a pull request and do not push to `main` unless the manager asks.

## 2. Status (update this table)

| Phase | State | Notes |
|---|---|---|
| A. Scouting (repo, rules, build chain, inventory) | done | sections 3-6 below |
| B. Deep audit, 14 dimensions + adversarial verification + completeness critic | **partial (24 Dec)** | `reports/`: crawl, schema, links, news finished, findings **not verified**. Not run: onpage, perf, assets, content, i18n, keywords, mobile, tech, code, render, critic (usage limit). Verify before fixing anything from this list |
| **Priority job (manager, 24 Dec): SEO phases 2-4 to main** | in progress | separate branch `claude/seo-phases-2-4-main` (the approved diff of `claude/seo-fix-2026-12-23` on fresh main). Push to main only 24 Dec 22:00 to 25 Dec 06:00 UTC, fast-forward, seo_new = 0 and changed_page_errors = 0, no report or Telegram post in the last 15 minutes, no site-size or books job running. The feedback row (E) is not part of it: the Q1 session publishes it |
| C. Synthesis: prioritised fix plan (in-rules fixes vs. proposals that need the manager) | not started | |
| D. Implementation in the build scripts (source of truth), on the branch | not started | |
| E. Verification: full build of base and candidate, output diff, browser layout comparison (320/390/768/1440, fa + en), lab LCP/CLS, adversarial code review | not started | harness in `tools/` |
| F. Record (CHANGELOG.md entry `CL-…`, QA_REPORT.md entry `QA-C-…`), commit, push branch, Persian report to the manager | not started | |

Branches: session 1 `claude/festive-edison-9rkulw` (based on `main@9cbb8f7e`); session 2 (24 Dec) continues on `claude/eager-carson-iajod5`, which contains session 1's branch and `main@846c5327`. The newest of the two is the one to fetch. A new session has its own designated branch: fetch this branch, merge it into yours, continue there, and say so in the final report.

## 3. Rules that bind this work

From `coordination/README.md`, `PLAN-2027-Q1.md` (section 1) and the FREEZE note at the top of `CHANGELOG.md`:

1. Page URLs (`.html` addresses) never change. No page or section is removed.
2. Menu, design (Persian Obsidian), colours, fonts, logo, layout: locked. What the reader sees must stay the same. Invisible/technical changes (head tags, structured data, attributes, loading behaviour, file weight) are acceptable under this order. Anything visible (related-article blocks, visible breadcrumbs, new sections) is a *proposal for the manager*, not something to implement.
3. Only Persian and English. The eight other editions (ar, zh, tr, ru, pt, es, fr, de) are not touched.
4. Foreign-market pages stay indexable.
5. No invented numbers, dates or links.
6. Automated programmes (prices, calendar, press, bourse, books, Telegram) must not be disrupted. A push of `telegram/*.md` to main sends a Telegram post: never touch that folder.
7. Every task on its own branch; merge to main only with explicit manager approval; one push per task; no force-push; never rewrite another agent's work.
8. Generated files are produced only by the build tools. The source of truth for a site-wide defect is a script or data file: commit **scripts and data only** and let "Search upkeep" (`.github/workflows/seo.yml`) regenerate the pages after the merge (the pattern of CL-2026-12-23-06). Run builders only in a disposable worktree, never in the working checkout.
9. Every important change gets a `CHANGELOG.md` entry in the same commit (type, why, what changed, tests, rollback, review status) and test results in `QA_REPORT.md`.
10. The repository is public: no secrets, no audience numbers (Search Console / GA data live in a private repository that this session cannot read).
11. Editorial ownership: report headlines and article text are editorial content. Template-level titles/descriptions of programmatic families (books, companies, prices, hubs) are engineering output. Do not rewrite individual report headlines; list recommendations instead.

## 4. Environment facts (cloud session)

- The clone is shallow. `scripts/build_seo.py` needs full history for publication dates. Run first: `git fetch --unshallow --filter=blob:none origin main` (about 4 seconds; commits and trees only).
- The live site answers from here: `curl -sSI https://ditoman.com/` gives 200; `www` redirects 301 to the apex; gzip only (no brotli); `cache-control: max-age=600`.
- The session proxy refuses `www.googletagmanager.com`, `gc.zgo.at`, `schema.org`, `api.coingecko.com`, `api.nobitex.ir`: block third-party requests in browser tests (the harness does).
- Docker has a client but no usable daemon, so `scripts/preflight/run.sh` cannot run here. Use `tools/run_build.sh` in a disposable worktree instead (it follows the order of `seo.yml`).
- Headless Chromium and Playwright are preinstalled (`require('playwright')` in Node). Lighthouse is not installed.
- Timings measured on the baseline build (4 cores, other jobs running): build_markets_atlas 14 s, build_chrome 28 s, build_en_pages 12 s, build_lang_pages 20 s, **build_seo 468 s** (one `git log` per page in `first_date`), make_thumbs 144 s, build_search 29 s, build_links --light 132 s; whole chain about 15 minutes.

Setup for a new session:

```bash
cd /home/user/ditoman
git fetch --unshallow --filter=blob:none origin main
git fetch origin claude/festive-edison-9rkulw && git merge --no-edit FETCH_HEAD     # into your own branch
SCR=<your session scratchpad>; T=coordination/seo-audit-2026-12/tools
mkdir -p $SCR/audit && python3 $T/inventory.py . $SCR/audit/inventory.json           # metadata of every root page
nohup python3 -m http.server 8787 --bind 127.0.0.1 --directory /home/user/ditoman >/dev/null 2>&1 &   # tree for the auditors
git -c core.hooksPath=/dev/null worktree add --detach $SCR/wt-base origin/main        # disposable build tree (3.1 GB)
bash $T/run_build.sh $SCR/wt-base $SCR/build-base light                               # baseline build, ~15 min
```

## 5. Tools in `tools/`

| File | Use |
|---|---|
| `inventory.py ROOT OUT.json` | one record per root page: language, title, description, canonical, robots, hreflang, og image, H1, JSON-LD types, word count, images without alt/width, CSS/JS, inline CSS/JS/comment sizes |
| `run_build.sh WORKTREE OUTDIR [light\|full]` | the "Search upkeep" chain in `seo.yml` order inside a disposable worktree, with per-step logs and the list of regenerated files |
| `serve.py ROOT PORT` | static server that behaves like GitHub Pages (gzip, `max-age=600`, extensionless URLs, 404 with `404.html`) for network-realistic lab tests |
| `snap.js BASEURL PAGES.txt OUT.json [widths] [workers] [shotsDir]` | Playwright layout snapshot: fixed clock, third parties blocked, lazy images loaded, boxes of every image/heading/landmark, optional full-page screenshots |
| `snapdiff.py A.json B.json [--shots A B]` | compares two snapshots (and screenshots pixel by pixel): proof that a change does not alter what the reader sees |
| `audit-workflow.js` | the multi-agent audit script for the Workflow tool: 14 read-only auditors (crawl, schema, onpage, perf, assets, links, content, news, i18n, keywords, mobile, tech, code, render), one adversarial verifier each, then a completeness critic. Run: `Workflow({scriptPath: '<abs path>', args: {scratch: '<scratchpad>/audit', repo: '/home/user/ditoman', port: 8787, commit: '<sha>'}})`. The inventory and the local server must exist first |

## 6. Baseline measured on `main@9cbb8f7e` (23 Dec 2026)

- 2,670 root pages: fa 1,117, en 1,113, 55 each in eight other languages. Indexable: fa 1,100, en 1,097, plus the eight other homepages. `sitemap.xml`: 2,204 URLs.
- Persian page families: 332 book summaries, 50 lessons, 17 price pages, 42 art pages, 52 `iran-*`, 5 authors, about 620 others (reports, companies, markets atlas, hubs).
- JSON-LD on indexable fa/en pages: WebPage+BreadcrumbList 878, Article+BreadcrumbList 744, NewsArticle+BreadcrumbList 496, FAQPage 32, ProfilePage 30, CollectionPage 12. No JSON parse errors.
- No missing title or description; no duplicate titles; 3 duplicate descriptions (1 fa, 2 en). Titles longer than 65 characters: 176; shorter than 25: 48. One description longer than 160.
- H1: three new book pages have two H1 and no canonical/OG/JSON-LD until the next upkeep run (`book-dead-aid`, `book-ends-of-the-earth`, `book-science-and-islam`); `platform-crowds-eindhoven-tehran.en.html` has no H1.
- hreflang: 3 links (fa, en, x-default→fa) on every indexable page; homepages list 10 languages.
- `<img>` without a `width` attribute: 2,355 tags on 1,282 pages. No `<img>` without `alt`.
- 276 indexable pages use the site-wide `og-site.jpg`. Report pages point `og:image` and the JSON-LD `image` at `editorial/<slug>/16x9-800.webp` (800×450) although `16x9-1600.webp` and `og.jpg` (1200×630) exist (`hero_image()` in `scripts/build_seo.py` takes the first `<img>`).
- Average indexable page: 63 KB of HTML, of which 8.5 KB inline CSS and 7.6 KB HTML comments (the `fa_only` and navigation stashes, zlib+base64, which gzip cannot shrink). Homepage: 232 KB raw, 58 KB gzip, 55 KB inline CSS. Largest pages: `iran-industry-companies.html` 1.1 MB, `books.html` 947 KB, `iran.html` 781 KB (204 KB inline JS).
- Scripts on almost every page: gtag (async), GoatCounter (async), `join-bar.js`, `lang.js` (50 KB), `search.js`, `menu.js`, `share.js` (defer). CSS: `fonts.css` + `theme.css` (+ `site.css`, + Google Fonts "Inter" through the media=print trick on 532 pages).
- Baseline build drift (what the next upkeep run changes anyway): 43 files (the three new books and their English twins, hubs, feeds, sitemap, search index).
- `pages_trim.py` warned during the baseline build: published site 1,148 MB unpacked, over its own 950 MB guard (GitHub Pages limit 1 GB). To be checked against a clean tree: the worktree build writes thumbnails that may already be counted.

## 7. If the audit has to be run again

Follow the setup in section 4, then run `tools/audit-workflow.js` through the Workflow tool with the `args` shown in section 5. It takes roughly an hour (29 agents, 8 at a time). Auditors write `<scratch>/audit/<dimension>/report.md`; the workflow returns the merged, verified findings. Save both into `reports/` here (`findings.json` plus one `<dimension>.md` each) and commit before doing anything else, so the work is not lost with the session.

## 8. Leads noted before the audit results (to be confirmed or dismissed by them)

- `build_seo.py`: `hero_image()` exposes the 800 px image for Discover / Top Stories; `OG_OVERRIDE` is a hand-kept list; `want()` adds a tag only when its marker string is absent anywhere in the page (hand-written og tags never refreshed); `headline[:110]` cuts mid-word; `isPartOf` points at a `#website` node defined only on the homepage; no `article:published_time` family of tags; `lazy_first()` never un-lazies the LCP image; one `git log` per page makes the step take 8 minutes.
- New pages pushed by bots wait up to four hours for canonical, JSON-LD and Open Graph (the three book pages above).
- Speed: render-blocking `fonts.css` → inline style → `theme.css`; hero image priority; images without dimensions; `lang.js` on every page; the comment stashes; the Google Fonts request on Persian pages.
- Internal linking: are older reports still linked from a hub; orphan and deep pages; visible related blocks would need the manager's approval.
- Titles and descriptions of programmatic families against Persian query patterns ("خلاصه کتاب …", "قیمت … امروز", "… چیست").

## 9. Working method agreed for phases D-F

1. Change scripts/data only; keep each change small and idempotent ("running twice changes nothing"); never touch the eight other editions.
2. Build base and candidate in two disposable worktrees with `run_build.sh`, diff the generated trees, and explain every class of difference.
3. For every page whose `<body>` differs, compare layout with `snap.js`/`snapdiff.py` at 320, 390, 768 and 1440 px in fa and en; screenshots must be pixel-identical on a sample of every template.
4. Measure LCP/CLS before and after on the same local server (`serve.py`), medians of several runs.
5. Have the diff reviewed adversarially (correctness, idempotency, side effects on other editions and on the bots) before committing.
6. One commit for scripts + CHANGELOG/QA_REPORT, pushed to the branch. Then report to the manager in Persian: what changed, measured effect, what needs approval, and the list of actions only the manager can take (Search Console, Publisher Center, Bing, DNS/HTTPS).

## Update 25 Dec 2026: SEO phases 2 to 4 are live
- Pushed to main once, fast-forward, at 00:55 UTC: c1d38781 (branch `claude/seo-phases-2-4-main`; CHANGELOG CL-2026-12-24-03 to -05).
- Official preflight on 61f111fc (run 51676348105) and an offline build of c1d38781: seo_new 0, changed_page_errors 0; only the exceptions accepted by the manager were red.
- The first Search upkeep run could not push (other sessions pushed two minutes later); the next one did (5032bda9, 01:57 UTC). All 157 search titles checked on the live site; 24 live pages at 390 and 1440 px without overflow, broken images or JS errors.
- Open: `scripts/preflight/descriptions.py` gives a false warning for `index.en.html` in Search upkeep (warning only). The rest of the audit (10 dimensions, verification, synthesis) has not started.
