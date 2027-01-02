# تاریخچه‌ی تغییرات — CHANGELOG

این فایل سیستم ثبت تغییرات Claude برای بازبینی ChatGPT است. کارهای روزمره‌ی خودکار (قیمت‌ها، `Update search metadata`، `Update posts feed`، داده‌ی Search Console) اینجا ثبت نمی‌شوند. هر تغییر مهم در کد، طراحی، ساختار، SEO یا سیستم انتشار ثبت می‌شود.

## 2027-01-02 · CL-2027-01-02-13 · A bridge in 13 hours, power in 55 minutes: fast repair (Claude, project chat)

- New FA/EN page, PDF and images: fast-repair-railway-13-hours-power-55-minutes-iran (news desk items); chosen as the nearest topic inside the editorial framework for desk items that did not fit it (manager's standing rule of 1 Jan 2027). Credit line per the manager's decision of 31 Dec 2026: «تولید محتوا: تحریریه دیتومان» / Produced by the Ditoman newsroom; older pages unchanged.
- Own topic under the manager's order of 2 January 2027, 08:29 (economic and hopeful coverage in days of war): how the railway and the grid came back after the spring and July 2026 damage, from official statements; no place of today's damage, no military detail.

## 2027-01-02 · CL-2027-01-02-12 · Iran's dates in India: bigger market, smaller share (Claude, project chat)

- New FA/EN page, PDF and images: iran-dates-india-market-share-2025 (news desk items); chosen as the nearest topic inside the editorial framework for desk items that did not fit it (manager's standing rule of 1 Jan 2027). Credit line per the manager's decision of 31 Dec 2026: «تولید محتوا: تحریریه دیتومان» / Produced by the Ditoman newsroom; older pages unchanged.
- Desk item of 2 January 2027 (the manager's own text and photo): figures checked against World Bank WITS and CEPII BACI; added the tariff gap, the base value, freight and the container sums.

## 2027-01-02 · CL-2027-01-02-11 · A calmer picture for the flare-gas report (Claude, project chat)

- iran-flare-gas-capture-7-to-18-million-cubic-metres-value: the refinery flare with black smoke is replaced by a blue kitchen flame (Ivan Radic, Wikimedia Commons, CC BY 2.0) on the page, in the PDF and in the social images, so that the report cannot be misread on a day of war. Text and figures unchanged. Marker: calmer picture for the flare-gas report.
- Its Telegram post was stopped before sending (`telegram/iran-flare-gas-capture-7-to-18-million-cubic-metres-value.md` removed in 35966fc68) and goes out with the new picture.
- When a published page is re-built with ship3.sh, its images are put back by the revert step: run mk.py and make_pdf.py once more afterwards.

## 2027-01-02 · CL-2027-01-02-DRONES · The economics of drone war: a $500 drone, a $4m missile (Claude, project chat)

- New FA/EN page, PDF, chart and images: drone-war-economics-million-drones-iran. Explicit order of the manager, 2 Jan 2027, from a Middle East Eye post: war seen from the economic side only, facts with sources, Iran's part in low-cost drones, and the wording «رژیم صهیونیستی» / "the Zionist regime" in the text (source titles keep their own names). An exception to the coverage rules for this page, not a new rule.
- Chart: `data/series/standalone/drone-war-economics-million-drones-iran/charts.py`; after `build_article.py` run `after_build.py` of the same folder. Credit line: «تولید محتوا: تحریریه دیتومان».
- Rollback: revert this commit.

## 2027-01-02 · CL-2027-01-02-10 · The family 72-hour bag: two lists, not a warehouse (Claude, project chat)

- New FA/EN page, PDF and images: family-72-hour-bag-two-lists-iran (news desk items); chosen as the nearest topic inside the editorial framework for desk items that did not fit it (manager's standing rule of 1 Jan 2027). Credit line per the manager's decision of 31 Dec 2026: «تولید محتوا: تحریریه دیتومان» / Produced by the Ditoman newsroom; older pages unchanged.
- Own topic under the manager's order of 2 January 2027, 08:29 (useful, hopeful coverage in days of war); list and amounts follow Iran's Red Crescent notice 22.

## 2027-01-02 · CL-2027-01-02-09 · Inflation calculator: Azar 1405 (Claude, project chat)

- data/cpi-iran.json: Azar 1405 = 848.1 (1400 = 100), Statistical Centre of Iran, reported 9 Dey 1405 (IMNA, Javan, Khabarfoori). The file reproduces the published rates: 6.3% on the month, 94.9% on the year, 83.4% over twelve months.
- inflation-calculator.html and .en.html: latest month, index sentence and the last column of the yearly table. scripts/tools/test_tools.js: two checks added, the twelve-month check moved to Azar; 172 checks pass.
- No change to layout or formulas; the routine upkeep named in the entry of 25 Dec 2026.

## 2027-01-02 · CL-2027-01-02-LEARN2 · Learning section: second check, and the way back from the calculators to the lessons (Claude, on the manager's order of 2 Jan, 10:01 Lisbon; FREEZE exception)

- Order: the same nine points as Issues #98 and #100. Most of them went live with CL-2027-01-01-LEARN; this entry is the independent check of that work and what was still missing.
- 19 calculators (FA/EN): one line of text at the end of the explanation leads to one or two lessons on the same idea (loan: lessons 19 and 24; gold: 18 and 49; payroll: 22 and 74 ...). 13 of them had no link to a lesson. Source: `LEARN` and `learn_line()` in `scripts/build_tools.py`. No new box, menu, colour or file.
- Search of the Learn page: everyday words that found nothing (password, supply chain, mining, rumour, management, farming, transport, robot) now find their lesson: `scripts/lessons/keys.json`, `learn-keys.json`.
- Checked again, no change needed: 204 pages (100 lessons, Learn, Learning Lab, FA/EN): titles and descriptions unique, one H1, canonical, hreflang, share picture, structured data, every picture and inside link present, no two lessons with one cover; at 390 px no page wider than the screen, no text under 11.5 px, every answer closed, no script error; right answers the same in Persian and English; reading progress and "Continue" work. `finish.py --check`: 0.
- Not touched, waiting for the manager: the "learning points" label of lessons 1-50, the drawn covers of lessons 1-50, the outside sources of the lessons.
- Rollback: revert this commit.

## 2027-01-02 · CL-2027-01-02-08 · Medicine at home in war days, a ship's war insurance and pay when a workplace closes (Claude, project chat)

- New FA/EN page, PDF and images: medicine-at-home-war-days-how-much-iran ship-war-risk-insurance-hormuz-how-it-reaches-shelves war-closed-workplace-wages-unemployment-insurance-iran (news desk items); chosen as the nearest topic inside the editorial framework for desk items that did not fit it (manager's standing rule of 1 Jan 2027). Credit line per the manager's decision of 31 Dec 2026: «تولید محتوا: تحریریه دیتومان» / Produced by the Ditoman newsroom; older pages unchanged.
- Manager's order of 2 January 2027, 08:29: war-related items from an economic, hopeful angle. The tanker picture in the desk item is AI-made and is not used; the claim is given with both sides' accounts.

## 2027-01-02 · CL-2027-01-02-07 · How the US Congress can stop a war, Iran's flare gas, a caretaker at the UN and Shazand Petrochemical (Claude, project chat)

- New FA/EN page, PDF and images: how-us-congress-can-stop-a-war-three-tools-calendar un-caretaker-secretary-general-succession-lessons-family-business iran-flare-gas-capture-7-to-18-million-cubic-metres-value shazand-petrochemical-what-it-makes-how-plants-return (news desk items); chosen as the nearest topic inside the editorial framework for desk items that did not fit it (manager's standing rule of 1 Jan 2027). Credit line per the manager's decision of 31 Dec 2026: «تولید محتوا: تحریریه دیتومان» / Produced by the Ditoman newsroom; older pages unchanged.
- Manager's order of 2 January 2027, 08:29: war-related items from an economic, hopeful angle; nothing on hits, places or military details. Shazand Petrochemical gets its own company record with two-way links; the English compensation guide says by November (source: Aban).

## 2027-01-02 · CL-2027-01-02-06 · Gold in 2027: three paths, eight crises, twenty years of the dollar (Claude, project chat)

- New FA/EN page, PDF and images: gold-2027-war-dollar-crypto-outlook. Explicit order of the manager, 2 Jan 2027, 07:55 Lisbon, with a picture of The Economic Times: a complete report on gold, the new round of conflict, the 2027 outlook, twenty years of the dollar, tomorrow's needs, and gold beside crypto and other markets.
- War only through its effect on prices: no judgement, the parties are not named, no advice to buy or sell. The World Gold Council's ranges are called scenarios (it gives no probabilities); the dollar figures are our multiplication of its percentages by $3,653.
- Own calculations from `market/series` (TGJU closing prices): eight-crisis test, returns over 1, 5, 10 and 20 years, gold/Bitcoin correlation, the dollar by three rulers. Charts: `charts.py` in the source folder. If the page is rebuilt with build_article.py, run `after_build.py` of the same folder (alt texts, table and chart sizes).
- The Iranian prices in section 8 are a snapshot of 2 January and carry their hour. To revisit: 27 January (Fed decision), 17 March (Fed decision), and when the council publishes its full-year 2026 demand figures.
- Photos: "Pouring gold", Allen Drebert, La Luz mine, Nicaragua, 1957 to 1961, and West Point gold bars, US Mint, 2011; both public domain, archive.
- One link to the report added to the reading lists of gold-vs-bitcoin-full-comparison, gold-2026-one-metal-two-economies-iran and central-bank-rate-decision-dates-2027-calendar. Nothing else changed on them.
- Telegram: one post after the page is live. Instagram: nothing.

## 2027-01-02 · CL-2027-01-02-05 · Panic buying, oil in three wars, and the way to compensation (Claude, project chat)

- New FA/EN page, PDF and images: how-fear-empties-shelves-panic-buying-osaka-tehran day-war-began-oil-fell-lessons-three-wars war-damage-compensation-home-car-steps-iran (news desk items); chosen as the nearest topic inside the editorial framework for desk items that did not fit it (manager's standing rule of 1 Jan 2027). Credit line per the manager's decision of 31 Dec 2026: «تولید محتوا: تحریریه دیتومان» / Produced by the Ditoman newsroom; older pages unchanged.
- Manager's order of 2 January 2027, 08:29 Lisbon: war-related news is allowed when it is not against Iran and raises no legal problem, told from the economic side and with hope. Practical guides for the home economy in war days. No picture or place of any strike, no price forecast.

## 2027-01-02 · CL-2027-01-02-04 · Backup heating, news or editorial, and a 25% recession risk (Claude, project chat)

- New FA/EN page, PDF and images: backup-heating-home-iran-kerosene-electric-gas-safety news-analysis-or-editorial-five-signs-ten-seconds recession-probability-25-percent-2027-how-to-read (news desk items); chosen as the nearest topic inside the editorial framework for desk items that did not fit it (manager's standing rule of 1 Jan 2027). Credit line per the manager's decision of 31 Dec 2026: «تولید محتوا: تحریریه دیتومان» / Produced by the Ditoman newsroom; older pages unchanged.
- Manager's order of 2 January 2027, 08:29 Lisbon: war-related news is allowed when it is not against Iran and raises no legal problem, told from the economic side and with hope. Inputs of the morning: kerosene heaters, a newspaper editorial (made into a news-literacy guide), The Economist on 2027. No picture or place of any strike.

## 2027-01-02 · CL-2027-01-02-03 · Calm in wartime: stress, decisions, rebuilding (Claude, project chat)

- New FA/EN page, PDF and images: calm-in-wartime-stress-decisions-rebuilding. Explicit order of the manager, 2 Jan 2027, 07:49 Lisbon, on the morning of the new attacks: a guide on staying calm, not deciding in haste, household and small-business steps, companies that came out of hard times, six recent books. No politics, no blame, no investment advice.
- Linked with the sister report of the same morning (what-is-war-economy-history-cost-lessons-iran, CL-2027-01-02-02); the two use the same figure for the cost of war (AER 2026).
- The manager's line "war also creates opportunity" is carried as "people create the opportunity": on a day with casualties the headline does not say that war is an opportunity.
- Photo: Damavand before sunrise, Safa.daneshvar, CC BY-SA 4.0, archive (2017). Tags set by hand in data/tags.json. If the page is rebuilt with build_article.py, run after_build.py of the same folder.
- Telegram: one post after the page is live. Instagram: nothing.

## 2027-01-02 · CL-2027-01-02-02 · What is a war economy: a bill left open for 61 years (Claude, project chat)

- New FA/EN page, PDF and images: what-is-war-economy-history-cost-lessons-iran (news desk items); chosen as the nearest topic inside the editorial framework for desk items that did not fit it (manager's standing rule of 1 Jan 2027). Credit line per the manager's decision of 31 Dec 2026: «تولید محتوا: تحریریه دیتومان» / Produced by the Ditoman newsroom; older pages unchanged.
- Explicit order of the manager, 2 Jan 2027, for his own PDF on war economy: history, money, recovery; no judgement on any war, country or asset of today.

## 2027-01-02 · CL-2027-01-02-01 · Seven reports: driverless tractors, laser weeding, orchard drones, closing crypto funds, quantum-safe wallets, car awards, payment safety pause (Claude, project chat)

- New FA/EN page, PDF and images: driverless-tractors-120000-hours-what-iran-can-use laser-weeding-robots-instead-of-herbicide-iran heavy-lift-drones-carry-fruit-mountain-orchards-iran when-a-crypto-fund-closes-what-happens-to-your-money quantum-safe-crypto-wallet-what-to-do-now-2027 carbuzz-awards-2027-how-to-read-car-of-the-year why-banks-slow-down-payments-safety-pause  (news desk items); chosen as the nearest topic inside the editorial framework for desk items that did not fit it (manager's standing rule of 1 Jan 2027). Credit line per the manager's decision of 31 Dec 2026: «تولید محتوا: تحریریه دیتومان» / Produced by the Ditoman newsroom; older pages unchanged.
- Iran Tractor Manufacturing (ITMCO, itmco.html) added to the company atlas with a public-domain photograph; the record and the driverless tractor report link to each other.

## 2027-01-01 · CL-2027-01-01-LEARN · Learning section: Learning Lab, 100 lessons checked, links into the site, reading progress (Claude, on the manager's order of 1 Jan; FREEZE exception for lesson pages and learn.html)

- Order: Issues #98 and #100, PR #99 (ChatGPT's draft of ten exercises). The draft was rewritten for the site and every answer worked out again; PR #99 itself is not merged.
- New page FA/EN with PDF: `ditoman-learning-lab-ten-practice-cases` (ten exercises, one from each learning path; answers open on a tap, in the PDF they stand at the end). Source: `data/series/standalone/ditoman-learning-lab-ten-practice-cases/`; after `build_article.py` run `after_build.py` of the same folder (`--pdf` for the PDF). Linked from `learn.html` and from 29 lessons; kept out of the home page lead (`data/front.json`).
- Lessons 1-100: `scripts/lessons/finish.py` is the last step of every lesson (`build.py` calls it; `--check` tells what would change; a second run changes nothing). It puts every quiz answer behind a button, gives lessons 3 and 4 a real quiz, moves the right option of lessons 24-50 off "A" (134 of 135 stood there), sets previous/next by the learning path, and adds the box "Where to go from here": report, book, company, Iran page, free tool, exercise, chosen by hand in `scripts/lessons/links.json` and `lab_cases.json`.
- Lessons 7, 8 and 11: sentences overtaken by events are up to date in all ten languages (Fed decision and midterms in the past tense; the digital euro agreement of 10 December 2026; the GENIUS Act in force from 18 January 2027), with the OCC bulletin and the Eunews report added to the sources.
- One style and one script for all lessons: `lesson.css` (tables, step boxes and answers readable on a phone; before: 116 of 200 pages with unreadable text and 62 with tables wider than the screen) and `lesson.js`.
- Reading progress: the button "I have read this lesson" and a "Continue" line on the Learn page. Kept in the reader's own browser (`localStorage`, key `ditoman-learn`); no account, no server, no analytics event. Persian and English only. A first-time visitor sees nothing of it.
- `learn.html`: heading levels, search that accepts any spacing or spelling of a word and knows the key ideas of each lesson (`learn-keys.json`, loaded on first use), box for the Learning Lab.
- Metadata: own title and description in both languages for lessons 51-100 (21 Persian descriptions were photo credits); picture sizes and alt texts; old counts of 30, 50 and 80 lessons corrected to 100 (`classic.html`, two reports).
- `data/links.json`: terms of lessons 51-100 for the links inside texts; the nightly full run puts them on the older pages. Translations of the changed strings of lessons 1-30: `data/i18n/src/*-20270101-lessons.json`.
- Topic tags of the lessons are set by hand (`data/tags.json`, override): the automatic choice had put "cars" on stocks and funds, "health" on budgeting and "blockchain" on factory quality. `build_tags.py` now knows lesson 100 (three digits).
- Addresses, menu, home page, colours and covers are unchanged; no lesson text was removed.
- Tests: official run 53197458693: pages lost, look changed by accident, new SEO findings, core SEO and errors on changed pages all zero. Its "failure" is the 84 picture cases that the live version has too (pictures of the media site do not load in the offline test) and the edit date of two reports. All 200 lesson pages measured at 390 and 1440 px: no unreadable text; one table (lesson 20, English) slides inside its own box. Reading progress: 54 checks in a browser, Persian and English. Internal links of 452 pages: none broken. Not checked: whether the 190 outside sources of the lessons still open.
- Rollback: revert this commit.

## 2027-01-01 · CL-2027-01-01-08 · Two reports: why people keep working, risk and return in ten minutes (Claude, project chat)

- New FA/EN page, PDF and images: why-people-keep-working-when-they-do-not-need-to risk-and-return-explained-read-market-week-ten-minutes (news desk items); chosen as the nearest topic inside the editorial framework for desk items that did not fit it (manager's standing rule of 1 Jan 2027). Credit line per the manager's decision of 31 Dec 2026: «تولید محتوا: تحریریه دیتومان» / Produced by the Ditoman newsroom; older pages unchanged.
- Zamzam Iran record: own archive photo (Wikimedia Commons, CC BY-SA 4.0); companies list: Zamzam Iran and Ofogh Koorosh cards

## 2027-01-01 · CL-2027-01-01-07 · Six reports: solar race, sugar-free drinks, local shop, gas storage, connected cars, desk work (Claude, project chat)

- New FA/EN page, PDF and images: iran-renewables-7000-mw-solar-race-2026 sugar-free-drinks-iran-zamzam-zero-industry neighbourhood-shop-when-a-shelf-shrinks-five-steps gas-storage-winter-europe-turkey-iran-explained connected-car-data-what-it-knows-settings-guide will-ai-automate-desk-work-august-2027-prediction-check (news desk items); chosen as the nearest topic inside the editorial framework for desk items that did not fit it (manager's standing rule of 1 Jan 2027). Credit line per the manager's decision of 31 Dec 2026: «تولید محتوا: تحریریه دیتومان» / Produced by the Ditoman newsroom; older pages unchanged.
- company records added: Zamzam Iran, Ofogh Koorosh; two-way links from MAPNA and Golrang

## 2027-01-01 · CL-2027-01-01-PAGEPHOTOS · A photo at the top of the 55 pages that had none (Claude, on the manager's order of 1 Jan, 21:35; FREEZE exception)

- `scripts/page_photos.py` and `data/page-photos.json`: one licensed picture, caption, author and licence as the first thing inside `<main>`: price pages, calculators, stock hall, calendar, licence guide, services, about, contact and others. The pictures were already on the site (report photos and tool photos). `scripts/build_chrome.py` calls it on every page build, so the English twins get it too.
- Style in `scripts/skin.css` (written to theme.css). Left out in print. Home page untouched.
- Second step, 21:55: 37 of the 55 pictures replaced from the manager's reviewed package (Ditoman-A), cropped for the frame, in `img/page-photos/`; author and licence of each matched with Wikimedia Commons the same evening.
- To change a picture, edit the JSON file. Rollback: revert this commit.

## 2027-01-01 · CL-2027-01-01-COMPANIES · Company bank: real photos, logos in place of the repeated drawings (Claude, on the manager's order of 1 Jan, 21:35; FREEZE exception)

- companies.html: an archive photo with author and licence after each of the 20 sector headings and the start guide (`data/company-directory/section-images.json`, `img/company-sections/`). Order, anchors and card texts unchanged. All 30 pictures were matched with Wikimedia Commons (same file by SHA-1, same licence) on 1 Jan.
- New own photo for nine records: chadormalu, fluid-motion-architects, hamrah-aval, iran-khodro-diesel, oghab-afshan, persepolis-club, post-bank-iran, sadra, wagon-pars (number plates blurred on two buses).
- `scripts/build_companies.py`: a company without a photo shows its own logo on a white card (94); without a logo, its name card (57). On the record itself: photo, then logo, then the archive photo of the sector with the words "not this company". Run `directory()` and `company_page()` as before.
- Not published: addresses, legal names and branches from the same package; their sources are still being checked.
- Rollback: revert this commit.

## 2027-01-01 · CL-2027-01-01-06 · Five reports: terms of trade, raffle ticket, years to build a product, smart chamber, Hsinchu (Claude, project chat)

- New FA/EN page, PDF and images: terms-of-trade-iran-one-tonne-exports-buys-2026 what-is-a-ticket-really-worth-expected-value how-many-years-to-build-complex-product-train-plane-engine chamber-of-commerce-ai-tools-for-members-2026 hsinchu-science-park-breakfast-chip-industry-lessons (news desk items); chosen as the nearest topic inside the editorial framework for desk items that did not fit it (manager's standing rule of 1 Jan 2027). Credit line per the manager's decision of 31 Dec 2026: «تولید محتوا: تحریریه دیتومان» / Produced by the Ditoman newsroom; older pages unchanged.
- companies list: Pakan Atieh Nano Danesh added

## 2027-01-01 · CL-2027-01-01-05 · Three reports: MAP30 locomotive, aerogel, the four hard parts of a pump (Claude, project chat)

- New FA/EN page, PDF and images: map30-iran-freight-locomotive-mapna-4000-horsepower aerogel-frozen-smoke-insulation-iran-energy pump-four-hard-parts-seal-impeller-bearing-iran  (news desk items); chosen as the nearest topic inside the editorial framework for desk items that did not fit it (manager's standing rule of 1 Jan 2027). Credit line per the manager's decision of 31 Dec 2026: «تولید محتوا: تحریریه دیتومان» / Produced by the Ditoman newsroom; older pages unchanged.
- Date line on new pages now comes from build_authors.py during the build (it was copied from the template page until Search upkeep corrected it). New company record: Pakan Atieh Nano Danesh; links added in MAPNA, Pumpiran and Iran Glass Wool.

## 2027-01-01 · CL-2027-01-01-04 · Six reports: human skills, household budget, weather and the economy, Korean shipyards, data leaks, five lessons from exporters (Claude, project chat)

- New FA/EN page, PDF and images: seven-human-skills-ai-makes-more-valuable-2027 household-budget-high-inflation-ten-rules-iran how-weather-moves-world-economy-el-nino-2026 south-korea-shipbuilding-smaller-share-bigger-profit my-data-leaked-what-to-do-three-checks-iran iranian-firms-exported-more-hard-year-five-lessons (news desk items); chosen as the nearest topic inside the editorial framework for desk items that did not fit it (manager's standing rule of 1 Jan 2027). Credit line per the manager's decision of 31 Dec 2026: «تولید محتوا: تحریریه دیتومان» / Produced by the Ditoman newsroom; older pages unchanged.
- Also: new company record iran-glass-wool (FA/EN) for the exporters report, with two-way links; the Korean shipyards report is linked from the records of sadra and isoico, and the exporters report from alvand-tile.

## 2027-01-01 · CL-2027-01-01-03 · Ten guides: scams, Iraq market, PMI, crypto rules, stadium finance, remote work, order book, seasons, central-bank calendar, transformers (Claude, project chat)

- New FA/EN page, PDF and images: bitcoin-price-forecasts-2026-scorecard seven-signs-online-scam-first-hour iraq-market-guide-iranian-producers-2026 what-is-pmi-shamekh-how-to-read-iran-2026 crypto-rules-dubai-singapore-hong-kong-2026 manchester-united-100000-stadium-financing-lessons cities-compete-remote-workers-2026-lessons order-book-explained-bid-ask-depth-walls how-seasons-move-economy-power-gas-saffron central-bank-rate-decision-dates-2027-calendar india-electrical-equipment-exports-2035-iran-lessons niroutrans (news desk items); chosen as the nearest topic inside the editorial framework for desk items that did not fit it (manager's standing rule of 1 Jan 2027). Credit line per the manager's decision of 31 Dec 2026: «تولید محتوا: تحریریه دیتومان» / Produced by the Ditoman newsroom; older pages unchanged.
- Bitcoin forecasts page: the photo was replaced (the first one repeated a post of 29 December). New company record: niroutrans; iran-transfo links to the transformer report. The seasons article answers an input of the fourth news desk.

## 2027-01-01 · CL-2027-01-01-02 · Five evening reports (clean air, Greek fleet, farm drones, big projects, Bitcoin forecasts) (Claude, project chat)

- New FA/EN page, PDF and images: clean-air-london-beijing-mexico-city-tehran greek-merchant-fleet-worlds-largest-lessons farm-rescue-drones-iran-what-they-can-do why-big-projects-go-over-budget bitcoin-price-forecasts-2026-scorecard (news desk items); chosen as the nearest topic inside the editorial framework for desk items that did not fit it (manager's standing rule of 1 Jan 2027). Credit line per the manager's decision of 31 Dec 2026: «تولید محتوا: تحریریه دیتومان» / Produced by the Ditoman newsroom; older pages unchanged.

## 2027-01-01 · CL-2027-01-01-PATH · First fixes on the reader's path, before the advertisements (Claude, on the manager's order of 1 Jan; FREEZE exception)

- `_config.yml`: markdown sources (`*.md`) are no longer published. Jekyll had made a bare page without menu or design of each of about 1,300 files (Telegram posts, drafts, article sources), open to search engines under the same title. The files stay in the repository; nothing on the site links to them.
- Reports show their publication day (Tehran time) before the desk name, the same time as in the NewsArticle data, and carry `article:published_time` (`build_authors.py`, `build_seo.py`). Lessons and book summaries stay without a date.
- Share picture of reports: the 1200x630 `og.jpg` or the 1600 px cover instead of the 800 px one (`share_picture` in `build_seo.py`); Google's large card asks for 1200 px.
- Lesson pages: the headline comes first again; level, time, step and quiz stand under the picture. Reports: the PDF button stands under the introduction, not above the headline (`scripts/skin.css`, `theme.css`).
- Learn: 100 lessons in title and description (was 80).
- `join-bar.js`: a click on one of our channels is counted as `join_click` in Analytics (channel and page) and `join-<channel>` in GoatCounter.
- The pages themselves are rebuilt by "Search upkeep" after this push. Rollback: revert this commit.

## 2027-01-01 · CL-2027-01-01-ARCHITECTS · تکمیل و اصلاح گزارش معماران تهران (Claude, project chat) — دستور مدیر، ۱ ژانویه

- نوع: محتوا. ورودی، PDF «پشت نمای تهران» (پیوست تحریریه، ساخته ChatGPT) که مدیر فرستاد و خواست در همان صفحه بیاید. صفحه `tehran-architects-landmark-buildings-styles` (فارسی و انگلیسی) و PDF آن دوباره ساخته شد؛ نشانی، عنوان، جلد، شناسه بخش‌ها و تاریخ نخستین انتشار همان است.
- افزوده شد: سه تعریف خانه گران و معاملات مرداد ۱۴۰۳ بانک مرکزی، قیمت معامله در ۲۲ منطقه، میانگین منطقه یک و کل شهر از ۱۴۰۰ تا ۱۴۰۳، پروانه‌های تابستان ۱۴۰۵، پروانه‌های ۱۴۰۴ به تفکیک منطقه، تیم هشت ساختمان، روش مقایسه جهانی، آزمون پنج‌ساله هزینه. دو نمودار تازه در هر زبان و دو عکس (Mota Ehdaei و Mahdi Mahmoodi، مجوز Unsplash، از همان PDF).
- برداشته یا اصلاح شد: جدول نرخ آگهی ۱۳۸۰ تا امروز، ضریب ۳۱۵ و «۴ تا ۶ برابر رشد واقعی»، شاخص کیلید و دیدبان با لینک صفحه اول، نمودار یک میلیون دلار، «پول خوابیده»، شمار خانه‌های ساید پارک (۱۵۶ یا ۱۶۲)، سال‌های بتیس دروس، یکی دانستن «آفرینش محمودیه» و مهرآفرین. لینک ارگ تجریش از شناسه 781058 (پروژه دیگری از همان دفتر) به 783535 رفت. مساحت میکا: زمین ۵٬۸۴۳ و زیربنا ۵۰ هزار متر.
- اطلس شرکت‌ها: شش پرونده اصلاح شد (بن‌سار، نکست‌آفیس، ارش چهاربعدی، نکسا، علی‌دوست، ای‌تی دیزاین) و دو پرونده تازه آمد: `isatis-architecture` و `arad-architecture-office`. بخش `companies.html#architecture` حالا ۱۱ کارت دارد. `scripts/build_front.py`: فقط دو لینک در داده `HOUSING_CATS`.
- راستی‌آزمایی: جدول منطقه‌ها، میانگین‌ها و شمار معامله با خود گزارش بانک مرکزی سنجیده شد (جمع ۲۲ منطقه ۳٬۶۶۵). سهم‌های ۵٫۶، ۲٫۵ و ۲٫۱ درصد و عددهای نقشه اکوایران در تصویرند و از روی PDF مدیر آمده‌اند. صفحه‌های بن‌سار، لینکدین، تجارت طلایی، ساختمان دولت و پژوهش روشن باز نشد؛ نقل از همان PDF با لینک خودشان.
- اگر صفحه با `build_article.py` دوباره ساخته شد، بعدش `after_build.py` همان پوشه اجرا شود.
- تلگرام: پست ۱۶۰۰ پس از بالا آمدن صفحه در همان جا ویرایش شد (`CLAUDE-2027-01-01-ARCHITECTS-EDIT`)؛ پست تازه فرستاده نشد.
- خطای من: چهار نمودار کنارگذاشته‌شده (`chart-price-*` و `chart-million-*`) را از مخزن پاک کرده بودم و انتشار سایت عکس‌ها (`ditoman-media`) ایستاد، چون عکس منتشرشده آنجا حذف نمی‌شود. همان روز برگردانده شد؛ هیچ صفحه‌ای دیگر آن‌ها را نشان نمی‌دهد. پاک نشوند.

## 2027-01-01 · CL-2027-01-01-01 · nine reports from the news desk: Optimus Gen 3, ten years ahead, Nvidia 2026, cheap solar, JBL speaker, liveable cities, Gilan, meat price, cyber emergency (Claude, project chat)

- New FA/EN page, PDF and images: tesla-optimus-gen-3-video-what-is-proven write-your-life-ten-years-ahead-new-year nvidia-stock-2026-record-sales-value-fell cheap-solar-poor-countries-energy-2026 jbl-speaker-ocean-barnacles-ip67-fact-check most-liveable-cities-2026-copenhagen-lessons gilan-economy-1405-steel-pharma-ports iran-meat-price-farm-to-table-1405 us-states-cyber-emergency-small-organisations (news desk items); world-economy-2027-five-things-to-watch got a new section 9 (weather, self-running AI, buyers) for the desk item on The Economist's 2027 video. Credit line per the manager's decision of 31 Dec 2026: «تولید محتوا: تحریریه دیتومان» / Produced by the Ditoman newsroom; older pages unchanged.

## 2027-01-01 · New page: new-year-2027-celebrations-ranking-economy (Claude, manager's request of 31 Dec)

- New FA/EN page, PDF and images: rankings of the New Year 2027 celebrations (crowd, published cost, Ditoman's view on excitement), their economics and a Nowruz lesson. Content only; no template or script change.
- Crowd and cost figures are early and differ in scope; revisit if organisers publish final counts.
- Credit line: «تولید محتوا: تحریریه دیتومان» / Produced by the Ditoman newsroom.

## 2027-01-01 · CL-2027-01-01-PRICES · New prices also reach the site every half hour (Claude; completes CL-2026-12-31-07)

- Found in the morning check: "Price clock" started "Price strip" on time all night (25 refreshes), but the new prices waited on main until something else was published, because GitHub starts no "workflow_run" after a run that github-actions[bot] started.
- `prices-live.yml` now asks "Publish site (Pages)" itself at its end; `pages.yml` has an input `decide` so that such a request follows the normal rules, and data alone is published when the last publish is 25 minutes old (was 30).
- Rollback: revert this commit.

## 2027-01-02 · `tg.jpg` از سایت اصلی کنار می‌ماند (Claude, site-size session) — نگهبان حجم هشدار داد
- سایت اصلی در یک روز از ۸۷۲ به ۹۶۶ مگابایت رسید (سقف ۱ گیگابایت). ۱ ژانویه ۴۸ گزارش با PDF منتشر شد و نسخه‌ی موقت PDF و عکس‌هایشان تا سه روز روی سایت اصلی هم هست؛ PDFها ۴۳ مگابایت از رشدند.
- تصمیم ۱۷ دسامبر مدیر درباره‌ی عکس‌های فقط آپلودی (`tg.png`) حالا `social/*/tg.jpg` را هم می‌گیرد: ۲۲۱ فایل، ۶۸ مگابایت، هیچ فایل دیگری عوض نشد. تلگرام آن را از مخزن آپلود می‌کند و هیچ صفحه‌ای نشانش نمی‌دهد. اگر صفحه‌ای نشانش بدهد، خودکار برمی‌گردد.
- روند PDF و مهلت سه‌روزه عوض نشد.
- **بازگشت:** `git revert` همین commit و یک Search upkeep.

## 2027-01-01 · برداشتن عکس‌های بی‌استفاده از سایت دوم (Claude, site-size session) — تأیید مدیر، ۳۰ دسامبر
- عکس‌هایی که هیچ صفحه، فهرست یا اسکریپتی نشان نمی‌دهد از سایت دوم برداشته می‌شوند؛ فایل‌ها در مخزن اصلی می‌مانند. فهرست در `scripts/media-off.json` است و درست پیش از push ساخته شد.
- نشانی‌هایی که از ۲۵ دسامبر به بعد (روز اول انتقال) در صفحه‌ای بوده‌اند نگه داشته می‌شوند.
- شرط: اشتراک با thumbهای `telegram/feed.json` و `feed-new.json` پس از `small()` صفر است؛ ابزار در غیر این صورت می‌ایستد.
- سایت سوم با فایل‌های واقعی دیده شد: ۱۹۳ فایل، ۶۱ مگابایت، همه بایت‌به‌بایت درست؛ پست‌های ۱ ژانویه با نشانی PDF همان سایت رفتند.
- **منتشر شد:** ۱ ژانویه ۲۳:۵۸ UTC (`55359360c`). ۱٬۱۰۸ عکس، ۹۲ مگابایت؛ سایت دوم ۷۰۸ به ۶۱۶ مگابایت، ۶٬۷۱۱ فایل. اشتراک با ۶۶۴ عکس صفحه‌های posts صفر بود.
- بررسی زنده: `posts.html` (۷۵۷ کارت) و `posts.en.html` (۵۴۸ کارت) روی موبایل تا آخر باز شد، بدون عکس خراب و بدون کارت بی‌عکس. هر ۴٬۲۱۰ عکس لازم سایت دوم جواب ۲۰۰ داد. هشت صفحه‌ی دیگر (فارسی، انگلیسی، روسی، عربی) در ۳۹۰ و ۱۴۴۰ پیکسل سالم بود.
- **بازگشت:** `python3 scripts/media_site.py unused --undo`، push و یک اجرای Publish در `ditoman-media`. فرمان در نسخه‌ی جدا آزمایش شد.

## 2026-12-31 · باز شدن سایت سوم (Claude, site-size session) — دستور مدیر، ۳۱ دسامبر
- `ditoman-media-2` در `data/media-site.json` با `"open": true` فایل‌های تازه را می‌گیرد. فایل‌های `ditoman-media` و نشانی‌هایشان سر جایشان می‌مانند. رفتن خودکار از ۷۴۰ مگابایت همان است.
- میز خبر برای `pdf_media.py publish` از این پس `sesoroush/ditoman-media-2` را لازم دارد (`data/series/README.md` گام ۹).
- **منتشر شد:** ۳۱ دسامبر ۲۳:۲۵ UTC (`e19c3884c`). نشانی، عکس و PDF آزمایشی سایت سوم باز است؛ ده صفحه‌ی زنده در ۳۹۰ و ۱۴۴۰ پیکسل بدون عکس خراب. تا ۲۳:۵۹ هنوز فایل تازه‌ای نیامده بود و سایت سوم خالی است (هر ۲۲ PDF تازه روی سایت دوم بود)؛ برنامه‌ریز با یک عکس آزمایشی در نسخه‌ی محلی آن را به سایت سوم داد. اولین فایل واقعی باید بررسی شود.
- سایت دوم: ۷۰۸ مگابایت. سایت اصلی: حدود ۹۱۲.
- **بازگشت:** `git revert -m 2 e19c3884c`، یا: جای `true` و `false` در `data/media-site.json` عوض شود و `media_site.help_script()` یا یک Search upkeep اجرا شود. آنچه تا آن وقت روی سایت سوم رفته، همان‌جا می‌ماند و باز می‌شود.

## 2026-12-30 · فایل‌های تازه سبک‌تر (Claude, site-size session) — تأییدشده، انتشار شب ۳۱ دسامبر
- از عکس‌های `social/` و `editorial/` فقط آنهایی به سایت عکس‌ها می‌روند که صفحه، اسکریپت یا فهرستی نامشان را برده باشد (`media_site.py shown`). نسخه‌های آپلود تلگرام و اینستاگرام در مخزن می‌مانند.
- عکس تازه از ۴۰ کیلوبایت به بالا (قبلاً ۲۰۰) با همان آزمون «تفاوت دیده نشود» سبک می‌شود. PDF: کیفیت از ۷۰ شروع می‌شود با همان آزمون‌ها، لوگوها بی‌افت بهتر بسته می‌شوند، فونت و عکس تکراری یک بار می‌ماند.
- اندازه‌گیری، گزارش‌های ۲۳ تا ۳۰ دسامبر: عکس هر گزارش ۱٫۳۳ به ۰٫۳۹ مگابایت (۱۱۴ گزارش)، PDF ۱٫۰۰ به ۰٫۹۲ (نمونه‌ی ۳۲تایی).
- خطایی که مدیر پیدا کرد: `small()` در `posts.html` نشانی `16x9-800.webp` را در مرورگر به `16x9-400.webp` تبدیل می‌کند و اسکریپت فقط `card.webp` را می‌شناخت؛ ۱۵۶ فایل ۴۰۰ پیکسلی به‌اشتباه بی‌استفاده شمرده شدند. حالا یک تابع (`media_site.small`) هر دو تبدیل را دارد و در `shown`، `names`، `list_map` و `pages_trim.py` به کار می‌رود.
- آزمون: خود `small()` هر دو صفحه روی همه‌ی thumbهای feed اجرا و مقایسه می‌شود؛ اسکریپت تازه‌ای که نشانی عکس بسازد آزمون را رد می‌کند؛ هر شب در کار سبک‌سازی اجرا می‌شود. در مرورگر، ۱۲ صفحه روی موبایل باز شد: هیچ عکسی بیرون از فهرست خواسته نشد. جز این دو صفحه فقط `join-bar.js` نشانی می‌سازد که پوشه‌اش از قبل مستثناست.
- اندازه‌های یک جلد همیشه روی یک سایت می‌مانند (`plan`)، چون `posts.html` نشانی ۴۰۰ را از نشانی ۸۰۰ می‌سازد؛ با باز شدن سایت سوم لازم است.
- `publish_check.py --gate` یادآوری می‌کند که PDF تازه هنوز روی سایت دوم نیست و دستورش را می‌نویسد؛ جلوی چیزی را نمی‌گیرد. ۳۱ دسامبر ۱۱ گزارش از ۱۷ با نشانی ditoman.com رفتند، چون کسی درخواست کپی نزده بود یا کپی به خطای گذرای GitHub خورده بود.
- تأیید مدیر، ۳۰ دسامبر: انتشار این بخش در شب ۳۱ دسامبر.
- **منتشر شد:** ۳۱ دسامبر ۲۲:۳۰ UTC (`6b16ce652`). آزمون‌ها سالم، فهرست برداشت روی main و شاخه یکی، انتشار سایت و Search upkeep بدون خطا، صفحه‌های زنده در ۳۹۰ و ۱۴۴۰ پیکسل بدون عکس خراب. بازگشت: `git revert -m 2 6b16ce652` (نه `-m 1`: والد دوم main است).
- سایت از امروز با `pages.yml` منتشر می‌شود؛ بررسی فرصت آرام در `media-slim.yml` این نام را هم می‌شناسد. برداشتن عکس‌های بی‌استفاده‌ی سایت دوم در یک شب جدا، با فهرست تازه.

## 2026-12-30 · CL-2026-12-30-13 · PDFهای تازه روی سایت دوم (Claude, site-size session) — روی شاخه، منتظر تأیید مدیر
## 2026-12-31 · CL-2026-12-31-08 · گزارش مرجع معماران و ساختمان‌های شاخص تهران و نه پرونده شرکت (Claude, project chat)

- نوع: محتوا، به دستور مستقیم مدیر (۳۱ دسامبر: مقاله کامل، پرونده دفترها در بانک شرکت‌ها و بخشی برای آن‌ها در معماری). صفحه تازه فارسی و انگلیسی، PDF، دو نمودار و یک طرح مقایسه سبک‌ها در هر زبان، ۱۲ عکس: `tehran-architects-landmark-buildings-styles`.
- پرونده‌های تازه، دوطرفه با گزارش: `fluid-motion-architects`، `bonsar-architecture`، `nextoffice`، `arsh-4d-studio`، `fmzd-architects`، `alidoost-and-partners`، `zandigan-architects`، `at-design-architects`، `nexa-building-group`. در `companies.html` بخش تازه `#architecture` (معماری و ساختمان‌سازی، ۹ کارت). `build_companies.py` روی همه اجرا نشد؛ فقط همین نه صفحه با `company_page()` ساخته شد.
- `scripts/build_front.py`: فقط داده `HOUSING_CATS` (گزارش در صدر «معماری و طراحی» و لینک دفترها). کد و قالبی عوض نشد.
- لوگو: برای هیچ دفتری نیامده است. فهرست دریافت لوگو و عکس در `assets/fetch.txt` ثبت نشد، چون سامانه ایمنی نشست آن را نپذیرفت؛ تصمیم با مدیر.
- راستی‌آزمایی: ورودی، فهرست‌های اینستاگرامی یک مشاور املاک بود. شش خطای آن فهرست‌ها در بخش ۷ گزارش آمده، بی‌نام منتشرکننده. نام‌هایی که سند مستقل نداشتند (دلیری، ابراهیم‌زاده، محمودی، موسی‌پناه، غلام‌پور، جوانمرد، حجت، سیدی) فقط به نام آمده‌اند و بیشتر سازنده‌ها پرونده نگرفتند.
- لینک کیلید و دیدبان ایران (قیمت‌های آذر) به صفحه اصلی آن سایت‌هاست؛ لینک دقیق هر دو باید جایگزین شود. قیمت متوسط کل تهران در سال‌های میانی چون لینک قابل‌ارجاع نداشت نیامد.
- عکس‌ها از ویکی‌انبار: Safa Daneshvar (CC BY-SA 4.0 و CC0)، mehrad afkham (CC BY-SA 3.0)، ninara (CC BY-SA 2.0)، LE.B.B (CC0)، Kasir (CC BY-SA 4.0)، Jan Honvehlmann (CC BY-SA 4.0)، Daniel Case (CC BY-SA 3.0)، Kidfly182 (CC BY 4.0). از پروژه‌های یازده معمار فقط ارگ تجریش عکس مجاز داشت.
- اگر صفحه با `build_article.py` دوباره ساخته شد، بعدش `data/series/standalone/tehran-architects-landmark-buildings-styles/after_build.py` اجرا شود.
- تلگرام و اینستاگرام: فرستاده نشده؛ منتظر تأیید مدیر.

## 2026-12-31 · CL-2026-12-31-07 · The site publishes itself, and prices refresh every half hour (Claude, on the manager's order of 31 Dec; FREEZE exception)

- Publishing: the manager switched Settings > Pages > Source to "GitHub Actions" and set `PAGES_FROM_ACTIONS=true` at 20:13 UTC. "Publish site (Pages)" (`pages.yml`) now publishes; GitHub's "pages build and deployment" no longer runs, so do not wait for it: ask for the page on ditoman.com instead. A build that has started is no longer cancelled by the next push. Before the switch 77 of the last 100 builds were cancelled. Test run 53003819474: 11,715 files, every one identical with GitHub's publish. First publish 20:13 to 20:19 UTC.
- Rollback: Source back to "Deploy from a branch" (main, root) and the variable to false.
- `.github/workflows/price-clock.yml` (new): starts "Price strip" at about :07 and :37. GitHub's cron ran it 6 to 11 times a day instead of 48. Off: disable the workflow "Price clock".
- New report PDFs: right after the push of a report run `python3 scripts/pdf_media.py publish <slug>` (data/series/README.md, step 9). On 31 December 11 of 17 new PDFs were posted with the ditoman.com address because this was left out.

## 2026-12-31 · CL-2026-12-31-06 · Aluminium recycling report and three Golpayegan company records (Claude, project chat)

- New FA/EN page, PDF, three charts in each language and images: aluminium-recycling-electricity-savings-iran (news desk item: a video claim on the electricity in recycled aluminium, checked). Credit line: «تولید محتوا: تحریریه دیتومان» / Produced by the Ditoman newsroom.
- New FA/EN company records, linked both ways with the report: golpayegan-melting-technology negin-aluminium-golpayegan azin-zob-golpayegan. The recycling section of companies.html goes from 5 to 8 cards. No logo or factory photo with a free licence was found, so they carry the labelled illustration.
- PDF: its internal links were set to https://ditoman.com/ by hand. `scripts/make_pdf.py` writes them as file:// paths of the machine that builds the PDF (seen in the PDFs of 30 and 31 December too), so they do not open for readers. Not changed here because it is a script: for the next Code session.
- No template or code change. Ten photo requests in assets/fetch.txt marked done.

## 2026-12-31 · CL-2026-12-31-05 · Telegram: a post waits for its page, and a repeated photo is stopped (Claude, on the manager's order of 31 Dec; FREEZE exception)

- Why: the 09:33 post of 31 December linked a report that opened only at 09:58, and its photo had already been used on 15 and 29 December.
- `scripts/post_ready.py` (new) and a step in `telegram.yml`: every ditoman.com page a post links is asked for on the live site until it opens, up to two hours; if it still does not open nothing is sent and the run fails. Pages already open cost a second. If the site does not answer at all for ten minutes the post goes out with a warning.
- `scripts/photo_repeat.py` (new), asked by `publish_check.py --gate`: a report post whose picture is the picture of an earlier report post (same source in data/photos.json, or the same photograph by a fingerprint) is stopped. Fixed cards, books, `social/pick-*` and a post of the same page are not looked at. A run by hand (`--allow-repeat`) may still repeat on purpose.
- Tests (branch run 53004720969, nothing sent): 69 live pages open at once; a missing page is stopped; the cyber-defence post is stopped with and without Pillow; the 12 newest posts pass. Fingerprints of 179 pictures: one photo 0 to 5 bits apart, different photos 30 or more; limit 10.
- For whoever writes posts: run `python3 scripts/photo_repeat.py telegram/<slug>.md` before the push (added to EDITORIAL_RULES.md and data/series/README.md).
- Rollback: revert this commit.

## 2026-12-31 · CL-2026-12-31-04 · Copper tariff, self-funding AI agents, India crypto platform ID, kids smartwatch, ten trends 2027 and UAE ports fact check (Claude, project chat)

- New FA/EN page, PDF and images: us-refined-copper-tariff-2027-london-price-iran self-funding-ai-agents-suleyman-ban-explained india-crypto-platforms-permanent-id-form-167 kids-smartwatch-security-setracker-parents-guide business-trends-2027-ten-numbers-iran-business uae-ports-472-vessels-circular-cancelled-fact-check (news desk items). Credit line per the manager's decision of 31 Dec 2026: «تولید محتوا: تحریریه دیتومان» / Produced by the Ditoman newsroom; older pages unchanged.

## 2026-12-31 · CL-2026-12-31-03 · English search descriptions on 18 English report pages (Claude, project chat)

- 18 English pages of 29 to 31 December (news desk reports with a short English subtitle) carried the Persian meta, og and twitter description, and so did their items in feed.en.xml. Each now has its own English description; it is also kept in scripts/meta.json so that later builds keep it. No template or code change.
- For whoever adds a report with data/series/standalone: put the English description in scripts/meta.json ("page.html": {"en": {"desc": …}}), because build_en_pages.py uses the English subtitle only when it is longer than 40 characters.

## 2026-12-31 · CL-2026-12-31-02 · brain navigation map, innovation index 2026, e-government index, iPhone 17 free zones, Sejam dividends and caviar (Claude, project chat)

- New FA/EN page, PDF and images: brain-navigation-map-11-regions-berkeley iran-global-innovation-index-2026 iran-e-government-index-2026 iphone-17-iran-free-zones-registry-guide sejam-dividends-average-vs-your-payment iran-caviar-seven-year-wait-economics (news desk items). Credit line per the manager's decision of 31 Dec 2026: «تولید محتوا: تحریریه دیتومان» / Produced by the Ditoman newsroom; older pages unchanged.

## 2026-12-31 · CL-2026-12-31-01 · گزارش مرجع «ژاپن دوباره در قاب»، چشم‌انداز ۲۰۲۷ (Claude, project chat)
- نوع: محتوا (دستور مستقیم مدیر، ۳۱ دسامبر: مقاله کامل برای سایت و خبر کامل برای تلگرام). صفحه تازه فارسی و انگلیسی، PDF بیست‌صفحه‌ای، سه نمودار دوزبانه و عکس‌ها: `japan-2027-stocks-industry-technology-trade-iran`. ورودی، شش اسکرین‌شات از ویدئوی ۳۰ دسامبر بلومبرگ بود.
- گزارش ۱۶ دسامبر `japan-economy-2027-outlook` (پول و نرخ بهره) سر جایش ماند و دوطرفه لینک نشد؛ گزارش تازه به آن لینک می‌دهد. آن صفحه هنوز می‌گوید افزایش نرخ دسامبر قطعی نیست؛ نرخ ۱۸ دسامبر ۱٫۵ درصد شد.
- قاب: بازار، دستمزد، بازسازی شرکت‌ها، ربات و تراشه، تجارت با آمریکا و چین فقط از دید اقتصادی و بی‌داوری، ایران و ژاپن با یک تاریخ آغاز (۱۹۲۹) و آمار ۲۰۱۴ به بعد؛ دوره پیش از انقلاب نیامده است. بخش «برآورد دیتومان» با برچسب تحلیل؛ متن توصیه سرمایه‌گذاری نیست.
- ۶۴ منبع. خود ویدئوی بلومبرگ و متن کامل جپن تایمز باز نشد (فقط عنوان و متن نمایه‌شده)؛ چند عدد بازار از یک خبرنامه است که به آمار بورس ژاپن استناد می‌کند. همه در یادداشت پایان گزارش آمده است. سرانه‌ها حساب دیتومان.
- عکس‌ها از ویکی‌انبار، همه با برچسب آرشیوی: Morio (شینجوکو و فوجی، CC BY-SA 3.0؛ مجوز از صفحه نسخه «revised» همان عکس خوانده شد)، Chris 73 (تالار بورس توکیو، CC BY-SA 3.0)، Michael KR (ربات‌های موتومن، CC BY-SA 4.0)، Hetarllen Mumriken (ربات دوبازو، CC BY-SA 2.0). اصل‌ها در `assets/brand-src/photos/japan27-*`. عکس‌های تالاب انزلی که جست‌وجو آورد نشان خبرگزاری داشت و به کار نرفت.
- پیوند برگشتی فقط در داده `data/companies/bahman-group.json`؛ صفحه `bahman-group` در اجرای بعدی سازنده شرکت‌ها به‌روز می‌شود. اسکریپت یا قالبی تغییر نکرد.
- تلگرام: پیام‌های ۱۵۳۰ (عکس) و ۱۵۳۱ (متن)، ۳۱ دسامبر ۱۱:۲۸ UTC، پس از دیدن صفحه زنده. فقط یک بار رفته است؛ دوباره فرستاده نشود. نشانی PDF در پست از سایت دوم است.
- اگر صفحه با `build_article.py` دوباره ساخته شد، بعدش `data/series/standalone/japan-2027-stocks-industry-technology-trade-iran/after_build.py` اجرا شود (جدول‌ها در موبایل و متن جایگزین عکس‌ها). عکس‌های درون PDF دستی به JPEG فشرده شد تا زیر ۳ مگابایت بماند.
## 2026-12-30 · CL-2026-12-30-29 · Free zones, cyber defence, Dakar and Akwaba reports (Claude, project chat)

- New FA/EN page, PDF and images: free-zones-lessons-shenzhen-jebel-ali-mauritius, small-organisation-cyber-defence-five-habits, dakar-electric-brt-digital-green-transition, akwaba-ivory-coast-culture-of-welcome (news desk item).

## 2026-12-30 · CL-2026-12-30-28 · خبر خاص دیتومان: منطقه آزاد ایران، افغانستان و تاجیکستان (Claude, project chat)
- نوع: محتوا (دستور مستقیم مدیر، ۳۰ دسامبر: مقاله کامل، برچسب «خبر خاص دیتومان»، سایت و تلگرام). صفحه تازه فارسی و انگلیسی، PDF، نقشه و عکس‌ها: `iran-afghanistan-tajikistan-free-trade-area`. ورودی، پستی در اینستاگرام درباره «یکی شدن سه کشور» بود.
- قاب گزارش: سناریوی اقتصادی، نه خبر توافق. مرز، پرچم و قانون هر سه کشور سر جایش است و در خود گزارش آمده که هیچ دولتی چنین تصمیمی اعلام نکرده است.
- عددهای پست سنجیده شد: دهمین پهنه جهان درست؛ ۱۴۷ میلیون نفر برای ۲۰۲۵ (۲۰۲۶: ۱۴۹ میلیون)؛ «بیش از ۵۰۰ میلیارد دلار» قدیمی است (حدود ۳۵۳ میلیارد، برآورد اکتبر ۲۰۲۶ صندوق بین‌المللی پول).
- پیوند برگشتی در `farab` و `esfedan-saffron` (داده و صفحه). `build_companies.py` اجرا نشد و اسکریپت یا قالبی تغییر نکرد.
- اگر صفحه با `build_article.py` دوباره ساخته شد، بعدش `data/series/standalone/iran-afghanistan-tajikistan-free-trade-area/after_build.py` اجرا شود (جدول‌ها در موبایل).
- عکس‌ها، همه از ویکی‌انبار: Kondephy (CC BY-SA 4.0)، Ibrahim Rustamov (CC BY-SA 2.5)، Safa Daneshvar (CC BY-SA 3.0)، Emad Yeganehdoost (CC BY 4.0)، Zinhor Nasri (CC BY-SA 4.0)، Carl Montgomery (CC BY 2.0). نقشه: دیتومان بر پایه Natural Earth.
- ۳۱ دسامبر: پست تلگرام رفت (`telegram/iran-afghanistan-tajikistan-free-trade-area.md`). توضیح تصویرها در همین صفحه تمیز شد؛ سازنده عمومی، نشانی لینک اعتبار عکس را هم در `alt` می‌نویسد و گزارش‌های دیگر هم شاید همین را داشته باشند (قالب دست نخورد).
- باز: نتیجه محموله آزمایشی دوشنبه تا مرز ایران هنوز منتشر نشده؛ چند منبع فقط از متن نمایه‌شده خوانده شد (در یادداشت پایان گزارش آمده).

## 2026-12-30 · CL-2026-12-30-27 · راهنمای «دیما»، شعبه دیجیتال بانک ملت + تکمیل پرونده بانک ملت (Claude, project chat)
- نوع: محتوا (دستور مستقیم مدیر، ۳۰ دسامبر). صفحه تازه فارسی و انگلیسی، PDF، سه نمودار و عکس‌ها: `dima-bank-mellat-digital-branch-guide`. ورودی، سه تصویر استوری درباره «دیما» و جشنواره «میلیاردیما» بود؛ گزارش آگهی نیست و کد دعوت ندارد.
- اطلس: پرونده `bank-mellat` از قبل بود و تکمیل شد (مشتریان، شعبه‌ها، سپرده و تسهیلات با سرانه، دیما، خط زمان، پنج منبع تازه، `meta_desc`). برای خود دیما پرونده جدا ساخته نشد، چون شرکت نیست. پیوند برگشتی در behpardakht-mellat, bank-saman, bank-pasargad, bank-mehr-iran, bank-saderat, snapp-pay, digipay.
- `build_companies.py` اجرا نشد؛ در صفحه‌های موجود فقط همان خط تازه اضافه شد. بخش پرسش‌ها در `bank-mellat.html` دستی است و با ساخت دوباره می‌افتد.
- اصلاح نگارش: نام برند در ۲۹ پرونده بانکی «دیتومن» نوشته شده بود و «دیتومان» شد (داده، صفحه و `scripts/companies_banks_2026_12.py`).
- جدول‌ها و توضیح تصویرهای همین گزارش: اگر با `build_article.py` دوباره ساخته شد، بعدش `data/series/standalone/dima-bank-mellat-digital-branch-guide/after_build.py` اجرا شود.
- عکس‌ها: Maometto (CC BY-SA 4.0) و Ali Safdarian (CC BY 3.0)، هر دو از ویکی‌انبار. عکس‌های `dima-atm.*` که جست‌وجوی خودکار آورد به کار نرفت.
- باز: متن سایت‌های ایرانی از نمایه جست‌وجو خوانده شده؛ تعداد کاربران فعال، سازنده نرم‌افزار و هزینه امروز صدور کارت پیدا نشد (در خود گزارش آمده).

## 2026-12-30 · CL-2026-12-30-26 · Cement power and waste heat recovery report (Claude, project chat)

- New FA/EN page, PDF and images: cement-power-waste-heat-recovery-iran (news desk item).

## 2026-12-30 · CL-2026-12-30-13 · PDFهای تازه روی سایت دوم (Claude, site-size session) — تأییدشده، منتشرشده در شب ۳۰ دسامبر
- دستور مدیر، ۳۰ دسامبر: PDFهای تازه روی `ditoman-media`، همه‌ی PDFهای فعلی سر جایشان. نوع infra، استثنای FREEZE. شاخه: `claude/pdf-media-2026-12-30` در هر دو مخزن.
- تازه: `scripts/pdf_media.py`، `scripts/test_pdf_media.py`. تغییر: `share.js` (دکمه)، `lang.js` و `404.html`، گام ارسال `telegram.yml` و `telegram-edit.yml`، `build_feed.py`، `tg_admin.py`، `pages_trim.py`، گزارش شبانه، ناشر سایت دوم (`scripts/media_repo/publish.py`)، راهنمای میز (`data/series/README.md` گام ۹). شرح: `coordination/MEDIA_SITE.md`.
- متن و زمان پست‌ها عوض نمی‌شود: فقط نشانی پشت لینک PDF، همان لحظه‌ی ارسال و فقط اگر فایل روی سایت دوم با همان بایت‌ها باز شود؛ وگرنه نشانی ditoman.com، و آن PDF برای همیشه همان‌جا می‌ماند.
- آزمون با یک PDF (`fednow-cross-border-private-payments-2027`): دکمه ۱۳ حالت (رایانه، اندروید، آیفون و مرورگر داخل تلگرام شبیه‌سازی‌شده؛ سایت دوم خاموش، کند یا بی‌فایل) قبول؛ گام ارسال با گیرنده‌ی ساختگی قبول. روی خود ditoman-media و روی گوشی واقعی هنوز آزموده نشده، چون انتشار منتظر تأیید است.
- انتشار: اول `publish.py` و زمان‌بندی در main مخزن دوم، بعد `python3 scripts/pdf_media.py freeze` روی آخرین main و یک push. بدون `data/pdf-current.json` هیچ چیز عوض نمی‌شود.
- تأیید مدیر، ۳۰ دسامبر: انتشار در پنجره‌ی همان شب. شرط‌ها: مخزن سوم خودکار پیش از ۸۰۰ مگابایت، انتشار هیچ‌وقت متوقف نشود، بررسی اولین PDF و پستش روی سایت زنده، و بازگشت به ditoman.com اگر مشکلی بود.
- رفتن خودکار به `ditoman-media-2`: از ۷۴۰ مگابایت به بعد فایل تازه به سایت بعدی می‌رود، به شرطی که جواب بدهد (`media_site.py switch`). سایت پر فقط فایل تازه نمی‌گیرد و دیگر با خطا نمی‌ایستد.
- نتیجه (۳۰ دسامبر، push در 22:03 UTC، `8f8588eae`): ۲۴۹ PDF قبلی همه باز و هم‌اندازه. اولین PDF تازه `cement-power-waste-heat-recovery-iran`: push در 22:29، باز روی سایت دوم در 22:31، پست تلگرام 1515 در 22:37 با نشانی سایت دوم. دکمه در اندازه‌ی موبایل و رایانه همان بایت‌ها را داد. درخواست کپی را این جلسه زد، نه میز خبر.
- دیده شد: صفحه‌ی همان گزارش تازه 23:00 زنده شد، چون pushهای پیاپی ده ساخت Pages را لغو کردند؛ پست ۲۳ دقیقه زودتر از صفحه رفته بود.
- بازگشت فقط برای PDFها: `"pdfs": false` در `data/media-site.json` و یک Search upkeep. عکس‌ها دست نمی‌خورند. فایل‌ها از مخزن اصلی پاک نمی‌شوند.

## 2026-12-30 · CL-2026-12-30-25 · Refinery complexity report (Claude, project chat)

- New FA/EN page, PDF and images: refinery-complexity-more-value-per-barrel (news desk item).

## 2026-12-30 · CL-2026-12-30-24 · Europe inflation 2027 report (Claude, project chat)

- New FA/EN page, PDF and images: europe-inflation-2027-household-guide (news desk item).

## 2026-12-30 · CL-2026-12-30-23 · Mobarakeh, traffic and AI homework reports (Claude, project chat)

- New FA/EN page, PDF and images: mobarakeh-steel-domestic-rebar-story, cities-that-cut-traffic-congestion, ai-homework-learning-penalty-students (news desk item).

## 2026-12-30 · CL-2026-12-30-22 · گزارش مرجع آب ایران و پاکستان + ۲ پرونده شرکت (Claude, project chat)
- نوع: محتوا (دستور مستقیم مدیر، ۳۰ دسامبر). صفحه تازه فارسی و انگلیسی، PDF و عکس‌ها: `iran-pakistan-water-cooperation-2026`. ورودی، پست اینستاگرامی دیدار ۹ دی اسلام‌آباد بود؛ متن خبرگزاری پاکستان نشان می‌دهد هنوز سندی امضا نشده و گزارش همین را می‌گوید.
- پرونده‌های تازه اطلس: `pumpiran`, `farab`؛ دو کارت در `companies.html` (تجهیزات صنعتی ۱۴ به ۱۶) و پیوند برگشتی در kayson, azarab, machine-sazi-arak, aryasasol, mobarakeh-steel.
- `build_companies.py` اجرا نشد؛ در صفحه‌های موجود فقط همان خط تازه اضافه شد. اسکریپت و قالب تغییر نکرد. برچسب‌ها در `data/tags.json` (override) آمد.
- جدول‌های همین صفحه در موبایل تمام‌ستون دیده می‌شوند. اگر صفحه با `build_article.py` دوباره ساخته شد، بعدش `data/series/standalone/iran-pakistan-water-cooperation-2026/after_build.py` اجرا شود.
- عکس‌ها: ESA Copernicus Sentinel-2 (CC BY-SA 2.0)، سولماز دریانی (CC BY-SA 4.0)، M samadi (CC BY-SA 3.0)، همه از ویکی‌انبار.
- باز: چند منبع فقط از متن نمایه‌شده خوانده شده (در یادداشت پایان گزارش آمده)؛ نشان و عکس مستند پمپیران و فراب با مجوز بازنشر نداریم.

## 2026-12-30 · CL-2026-12-30-21 · مقاله مرجع «طلا یا بیت‌کوین؟» (Claude, project chat)
- دستور مدیر، ۳۰ دسامبر: مقایسه کامل طلا و بیت‌کوین برای سایت و تلگرام. صفحه تازه فارسی و انگلیسی، PDF، سه نمودار و عکس‌ها: `gold-vs-bitcoin-full-comparison`.
- بازده، سقوط، نوسان، حباب و سرانه از `market/series` و `market/latest.json` حساب شده است. قیمت‌ها عکس لحظه‌ای ۹ دی است و با نوار قیمت عوض نمی‌شود.
- جدول‌های همین صفحه در موبایل تمام‌ستون دیده می‌شوند؛ قالب عمومی تغییر نکرد. اگر صفحه با `build_article.py` دوباره ساخته شد، بعدش `data/series/standalone/gold-vs-bitcoin-full-comparison/after_build.py` اجرا شود.
- لینک به مقاله تازه در سه گزارش مرتبط اضافه شد: `gold-2026-one-metal-two-economies-iran`، `crypto-year-end-analysis-2026`، `bitcoin-50k-trust-or-new-era`.

## 2026-12-30 · CL-2026-12-30-20 · Stock perpetuals court ruling report (Claude, project chat)

- New FA/EN page, PDF and images: stock-perpetual-futures-court-ruling-explained (news desk item).

## 2026-12-30 · CL-2026-12-30-19 · نوار سیاه بالای سایت وسط صفحه (Claude, command chat)
- دستور مدیر، ۳۰ دسامبر («نوار رو درست کن»). استثنای FREEZE، رفع خطا. در دسکتاپ، نوار لوگو و دکمه‌ها در صفحه‌هایی که `site.css` ندارند (گزارش، کتاب، درس) ۱۳۰ پیکسل از وسط کنار بود.
- `scripts/nav_v2.py` و همان خط در `theme.css`: عرض و وسط‌چینی `.hd2-bar` در خود سرصفحه نوشته شد، برابر با صفحه‌ی اول. صفحه‌ی اول و موبایل تغییر نکرد.
- آزمون: ۷۰ صفحه در ۳۲۰، ۳۹۰، ۸۰۰، ۱۰۲۴، ۱۴۴۰ و ۱۹۲۰. بازگشت: revert همین commit.

## 2026-12-30 · CL-2026-12-30-18 · پرچم‌های زبان روی منوی باز (Claude, command chat)
- دستور مدیر، ۳۰ دسامبر: وقتی «همه‌ی بخش‌ها» باز است و دکمه‌ی زبان زده می‌شود، پرچم‌ها پشت منو می‌ماندند. حالا روی منو باز می‌شوند و منو باز می‌ماند. استثنای FREEZE، رفع خطا.
- فایل: `lang.js` (کلاس `is-open` روی `.lang-wrap`، لایه ۱۳۰). طرح و چیدمان تغییر نکرد.
- آزمون: ۱۲ صفحه در ۳۹۰ و ۱۴۴۰، فارسی، انگلیسی، عربی و ترکی: پرچم‌ها، منو و جستجو. بازگشت: revert همین commit.

## 2026-12-30 · CL-2026-12-30-17 · محاسبه‌گر داخل مقاله استقلال مسکن تهران (Claude, project chat)
- نوع: ابزار تعاملی، دستور مستقیم مدیر. آدرس مقاله، متن، عکس‌ها و منابع تغییر نکرد؛ فقط دکمهٔ «با حقوق خودت حساب کن» و بخش #calculator در فارسی و انگلیسی اضافه شد.
- فایل‌ها: tehran-calculator.js و tehran-calculator.css (۹۹ ردیف نمونه داخل js)، data/series/standalone/independent-living-tehran-30m-salary/add_calculator.py.
- مهم: اگر صفحه با build_article.py دوباره ساخته شد، بعدش add_calculator.py اجرا شود وگرنه محاسبه‌گر می‌افتد.
- حریم خصوصی: مبالغ کاربر ذخیره یا ارسال نمی‌شود؛ GA4 و GoatCounter فقط نام رویداد (calc_*) را می‌گیرند.
- تلگرام و تبلیغ: چیزی منتشر نشد.

## 2026-12-30 · CL-2026-12-30-16 · Skydive voice computer control report (Claude, project chat)

- New FA/EN page, PDF and images: skydive-voice-computer-control-mouse-history (news desk item).

## 2026-12-30 · CL-2026-12-30-15 · New Year Eve report (Claude, project chat)

- New FA/EN page, PDF and images: new-year-eve-markets-customs-leap-second (news desk item).

## 2026-12-30 · CL-2026-12-30-14 · New Year Eve report (Claude, project chat)

- New FA/EN page, PDF and images: new-year-eve-markets-customs-leap-second (news desk item).

## 2026-12-30 · CL-2026-12-30-13 · Collectibles emotional yield report (Claude, project chat)

- New FA/EN page, PDF and images: collectibles-emotional-yield-art-wine-diamonds (news desk item).

## 2026-12-30 · CL-2026-12-30-12 · FedNow and private payments report (Claude, project chat)

- New FA/EN page, PDF and images: fednow-cross-border-private-payments-2027 (news desk item).

## 2026-12-30 · CL-2026-12-30-11 · متروباس ۲۶ متری و حمل‌ونقل عمومی تهران + ۶ پرونده شرکت (Claude, project chat)
- نوع: محتوا (دستور مستقیم مدیر). دو مقاله فارسی/انگلیسی: tehran-metrobus-26m-electric-2026 و tehran-public-transport-fleet-2026.
- پرونده‌های تازه: oghab-afshan, esna, iran-khodro-diesel, parsian-shetab, tehran-wagon-manufacturing, wagon-pars؛ پیوند برگشتی در mapna و bahman-group.
- build_companies.py اجرا نشد؛ فقط صفحه‌های همین کار ساخته شد. اسکریپت و قالب تغییر نکرد.
- عکس‌ها: ویکی‌انبار (Kabelleger / David Gubler, CC BY-SA 4.0؛ Masih mahmudi, CC BY-SA 4.0؛ KK70088, CC BY-SA 2.0). عکس متروباس تازه با مجوز بازنشر نداریم.
- باز: قیمت قرارداد و کد مدل منتشر نشده؛ چند منبع فقط از خلاصه جست‌وجو خوانده شده؛ افزودن مقاله‌ها به automotive.html به تغییر build_front.py نیاز دارد (منتظر تأیید).

## 2026-12-30 · CL-2026-12-30-10 · Testosterone study report FA/EN (Claude, project chat)
- Added testosterone-risk-investing-study-explained (pages, PDF, social images, index entries).

## 2026-12-30 · CL-2026-12-30-09 · Cobalt report FA/EN (Claude, project chat)
- Added cobalt-kashan-blue-to-batteries-cuba-reserves (pages, PDF, social images, index entries).

## 2026-12-30 · CL-2026-12-30-08 · سبک کردن «تازه‌ها» و عکس‌های مرور مطبوعات و رسانه‌های جهان (Claude, project chat)
- دستور مدیر، ۳۰ دسامبر؛ استثنای FREEZE، روی شاخه‌ی جدا، ادغام فقط با تأیید مدیر. طراحی تغییر نکرده است.
- «تازه‌ها»: `scripts/build_feed.py` کنار `telegram/feed.json` فهرست کوتاه `telegram/feed-new.json` (پنج روز آخر) را هم می‌سازد و هر دو workflow تلگرام آن را با هم ثبت می‌کنند. صفحه اول فهرست کوتاه را می‌گیرد (۸۲۶ ← ۱۴۲ کیلوبایت فشرده) و فهرست کامل را فقط با «پست‌های قدیمی‌تر» یا پیوند یک پست قدیمی.
- مطبوعات و جهان: گوشی نسخه‌ی ۷۲۰ پیکسلی عکس روز را می‌گیرد (حدود ۵۴۰ ← ۱۰۰ کیلوبایت)؛ لمس عکس و دانلود همان فایل کامل است. `scripts/press/build.py` از این پس خودش می‌سازد؛ فایل‌های `*-w720.webp` هم باید با عکس‌های روز ثبت شوند. اگر نباشند، عکس کامل نشان داده می‌شود.
- آزمون: ۶۵۴ کارت فارسی و ۴۷۲ کارت انگلیسی و پیوند پست‌های قدیمی، پیش و پس یکسان؛ چهار صفحه‌ی مرور در ۳۹۰ و ۱۴۴۰ بدون جابه‌جایی.
- بازگشت: revert همین commit.
- پیوست، ۳۰ دسامبر، دستور مدیر: در `posts.html` و `posts.en.html` عکس عمومی بخش‌ها (`editorial/_desk-*`) از همان اول با آدرس سایت رسانه خواسته می‌شود، چون فقط آنجا منتشر شده است. پیش از این یک درخواست ناموفق (۴۰۴) داشت.

## 2026-12-30 · CL-2026-12-30-07 · گزارش میز خبر: خودروی پرنده و چتر نجات (Claude, project chat)

- صفحه تازه flying-car-parachute-xpeng-safety (فارسی، انگلیسی، PDF). عکس: Tim Wu، CC BY-SA 4.0.

## 2026-12-30 · CL-2026-12-30-05 · صفحه‌های سبک‌تر روی موبایل (Claude, project chat)
- دستور مدیر، ۳۰ دسامبر: «Optimis the site asap». استثنای FREEZE؛ روی شاخه‌ی جدا ساخته شد و فقط با تأیید مدیر ادغام می‌شود. طراحی، چیدمان، منو، فونت، رنگ و نشانی صفحه‌ها تغییری نکرده است.
- مشکل: گوشی برای کارت‌ها و عکس‌های کوچک بزرگ‌ترین فایل را می‌گرفت، مثلاً عکس ۱۶۰۰ پیکسلی برای کارتی به عرض نصف صفحه.
- تغییر: `scripts/build_front.py` و `scripts/home_page.py` عرض واقعی کارت‌ها را می‌نویسند؛ `scripts/light_pictures.py` (تازه) برای عکس‌های سنگین نسخه‌ی سبک می‌سازد و در گام آخر ساخت صفحه‌ها می‌گذارد؛ `lang.js` اگر نسخه‌ی سبک جواب ندهد عکس اصلی را نشان می‌دهد؛ `seo.yml` نسخه‌های تازه را commit می‌کند. ۹۳۲ عکس سبک، ۳۳ مگابایت؛ حجم سایت منتشرشده حدود ۸۷۰ مگابایت. `_config.yml`: پوشه‌هایی که عکس تازه دارند فایل به فایل نوشته شده‌اند تا عکس تازه منتشر شود. شرح کامل: `coordination/MEDIA_SITE.md`.
- حجم بار اول روی گوشی (۳۹۰ پیکسل، 3x)، کیلوبایت، در برابر main همان روز: صفحه‌ی اول ۲۱۸۴ ← ۱۰۷۸؛ بازار ۵۳۱۱ ← ۸۵۲؛ فناوری ۴۴۲۰ ← ۷۴۴؛ چراغ روشن ۴۳۹۰ ← ۸۱۴؛ راستی‌آزمایی ۱۸۵۶ ← ۶۹۹؛ آثار هنری ۳۶۶۳ ← ۸۷۹؛ ایران ۳۷۰۹ ← ۲۲۱۶؛ تازه‌ها ۲۲۶۷ ← ۱۶۲۵؛ ابزارها ۱۵۰۴ ← ۱۰۳۶؛ یک گزارش نمونه ۷۱۵ ← ۵۱۵.
- سرعت، Lighthouse موبایل با اینترنت و پردازنده‌ی کندشده، میانه‌ی سه بار، همان محتوا: صفحه‌ی اول، عکس اصلی ۴٫۶ ← ۲٫۵ ثانیه و امتیاز ۸۰ ← ۹۴؛ بازار، امتیاز ۹۴ ← ۹۵ و زمان بدون تغییر (آنجا متن زودتر از عکس می‌آید).
- آزمون: جای همه‌ی عکس‌ها و بلندی صفحه در ۱۸۲۸ صفحه‌ی فارسی و انگلیسی (۳۹۰) و نمونه‌ی ۱۴۴۰ و زبان‌های دیگر، پیش و پس، یکسان؛ ۲۸ صفحه در ۳۲۰، ۳۹۰، ۷۶۸ و ۱۴۴۰ بدون خطای کنسول، درخواست ناموفق، اسکرول افقی یا عکس شکسته؛ test_media_site، test_home_feed، test_price_pages، test_tg_utm، image_quality، audit_editorial_images و home_check قبول.
- بازگشت: در `scripts/light_pictures.py` مقدار `ON = False` و یک بار اجرای Search upkeep؛ بعد از آن، اگر لازم بود، revert همین commit و اجرای «Home page» با full=true.

## 2026-12-30 · CL-2026-12-30-06 · دو گزارش دیگر ایران به عربی و ترکی (Claude, project chat)
- دستور صریح مدیر، ۳۰ دسامبر («همه کارهایی که قبلش سوال کردی رو انجام بده»)؛ استثنای FREEZE، نوع content. شماره‌ی 05 برای شاخه‌ی سبک‌سازی موبایل نگه داشته شده است.
- عربی و ترکی: `desert-farming`، `iran-russia-railway-rasht-astara`. ترجمه با هوش مصنوعی. بازگشت: revert همین کامیت.

## 2026-12-30 · CL-2026-12-30-04 · اصلاح چهار تیتر، و دو شرکت زعفران به عربی و ترکی (Claude, project chat)
- تأیید صریح مدیر، ۳۰ دسامبر («همه کارهایی که قبلش سوال کردی رو انجام بده»)؛ استثنای FREEZE، نوع content.
- تیترها: iran-potato-harvester-mashhad (فارسی: «از طراحی رایانه‌ای تا مزرعه»)؛ انگلیسی reshadat-q4-living-platform-sadra («living-quarters platform»)، iran-canned-food-ready-meals-export («ready-meal shelf and its export potential»)، persepolis-women-academy-football-revenue («women's and academy teams»). همان عبارت در classic، sadra و فایل‌های منبع هم درست شد. نشانی صفحه‌ها عوض نشده؛ پست‌های تلگرام دست نخورده‌اند. متن انگلیسی این سه صفحه در نسخه‌ی دوزبانه‌ی پنهان صفحه‌ی فارسی (`scripts/fa_only.py`) هم درست شد تا Search upkeep تیتر قبلی را برنگرداند.
- عربی و ترکی: `esfedan-saffron`، `saharkhiz-saffron`. ترجمه با هوش مصنوعی. بازگشت: revert همین کامیت.

## 2026-12-30 · CL-2026-12-30-03 · گزارش میز خبر: نفوذ به محیط آزمایشی گوگل و درس امنیتی (Claude, project chat)

- صفحه تازه google-gemini-model-code-theft-security-lesson (فارسی، انگلیسی، PDF).

## 2026-12-30 · CL-2026-12-30-02 · دو گزارش از میز خبر: آزمایشگاه‌های کوانتوم و کسب‌وکار یک‌نفره (Claude, project chat)

- صفحه فارسی و انگلیسی، عکس و PDF: iran-quantum-teaching-labs-sharif-isfahan-beheshti و one-person-business-new-jobs-youth-skills
- عکس‌ها از ویکی‌مدیا (CC BY 2.0 و CC0) با برچسب «عکس مرتبط/تزیینی»

## 2026-12-30 · CL-2026-12-30-01 · فونت برند روی جلد PDF گزارش‌ها (Claude, project chat)
- تأیید مدیر، ۲۹ دسامبر؛ استثنای FREEZE. فقط `scripts/make_pdf.py`: صفحه‌ی جلد فونتی نداشت و با فونت پیش‌فرض دستگاه ساخته می‌شد؛ حالا IRANYekanX است و سطر لاتین و نشانی صفحه Poppins (تا عدد داخل نشانی فارسی نشود).
- آزمون: سه PDF با اسکریپت قبلی و تازه ساخته و مقایسه شد؛ شمار صفحه‌ها و متن همه‌ی صفحه‌های داخلی یکسان ماند. هیچ workflowی این اسکریپت را اجرا نمی‌کند و صفحه‌های سایت تغییری ندارند.
- از این پس PDF تازه با جلد درست ساخته می‌شود؛ PDFهای قبلی دوباره ساخته نشده‌اند. بازگشت: revert همین commit.
## 2026-12-29 · CL-2026-12-29-18 · یک گزارش دیگر ایران به عربی و ترکی (Claude, project chat)
- دستور صریح مدیر، ۲۹ دسامبر («همه رو استفاده کن برای کاری که مونده»)؛ استثنای FREEZE، نوع content.
- عربی و ترکی: `arash-ferdowsi-dropbox-cloud-storage`. ترجمه با هوش مصنوعی. بازگشت: revert همین کامیت.

## 2026-12-29 · CL-2026-12-29-17 · هفت گزارش دیگر ایران به عربی و ترکی (Claude, project chat)
- دستور صریح مدیر، ۲۹ دسامبر («همه رو استفاده کن برای کاری که مونده»)؛ استثنای FREEZE، نوع content.
- عربی و ترکی: `bank-credit-non-oil-exports-iran`، `tarif-taarof-tarefe-one-root`، `iran-women-physicists-top-100-ad-index-2027`، `iran-dust-sources-region-2026`، `cities-2050-heat-passive-cooling-badgir`، `frankincense-supply-traceability`، `china-us-iran-electricity-2026`. ترجمه با هوش مصنوعی. بازگشت: revert همین کامیت.

## 2026-12-29 · Claude (project chat)
- Two articles by management order (FA+EN, PDF): bis-basel-bank-of-central-banks-history, how-countries-write-ai-rules-red-flag-act. Documented history only; no unverified claims.
## 2026-12-29 · CL-2026-12-29-16 · سه گزارش دیگر ایران به عربی و ترکی (Claude, project chat)
- دستور صریح مدیر، ۲۹ دسامبر («همه رو استفاده کن برای کاری که مونده»)؛ استثنای FREEZE، نوع content.
- عربی و ترکی: `global-literacy-iran-2026`، `fateh-reactor`، `pistachio-ai`. ترجمه با هوش مصنوعی. بازگشت: revert همین کامیت.

## 2026-12-29 · CL-2026-12-29-15 · شش گزارش دیگر ایران به عربی و ترکی (Claude, project chat)
- دستور صریح مدیر، ۲۹ دسامبر («همه رو استفاده کن برای کاری که مونده»)؛ استثنای FREEZE، نوع content.
- عربی و ترکی: `sina-surgical-simulator-training-before-operating-room`، `cinnagen`، `morvarid-eo`، `iranian-ground-jay-endemic-bird`، `iran-potato-harvester-mashhad`، `iran-nanofilters-power-plants`. ترجمه با هوش مصنوعی. بازگشت: revert همین کامیت.

## 2026-12-29 · CL-2026-12-29-14 · یک گزارش دیگر ایران به عربی و ترکی (Claude, project chat)
- دستور صریح مدیر، ۲۹ دسامبر («همه رو استفاده کن برای کاری که مونده»)؛ استثنای FREEZE، نوع content.
- عربی و ترکی: `iran-turkey-power-capacity-2026`. ترجمه با هوش مصنوعی. بازگشت: revert همین کامیت.

## 2026-12-29 · CL-2026-12-29-13 · دو گزارش دیگر ایران به عربی و ترکی (Claude, project chat)
- دستور صریح مدیر، ۲۹ دسامبر («همه رو استفاده کن برای کاری که مونده»)؛ استثنای FREEZE، نوع content.
- عربی و ترکی: `iran-yeast-industry-export-markets`، `turkey-energy-hub-2026`. ترجمه با هوش مصنوعی. بازگشت: revert همین کامیت.

## 2026-12-29 · CL-2026-12-29-12 · دو گزارش دیگر ایران به عربی و ترکی (Claude, project chat)
- دستور صریح مدیر، ۲۹ دسامبر («همه رو استفاده کن برای کاری که مونده»)؛ استثنای FREEZE، نوع content.
- عربی و ترکی: `azadi-milad-towers-tehran`، `liqvan-cheese-ripening-caves`. ترجمه با هوش مصنوعی. بازگشت: revert همین کامیت.

## 2026-12-29 · CL-2026-12-29-11 · صفحه‌ی آموزش با ۱۰۰ درس در هشت زبان (Claude, project chat)
- دستور صریح مدیر، ۲۹ دسامبر («همه صفحه اول و همه قسمت ایران رو توی همه زبانا داشته باشیم»)؛ استثنای FREEZE، نوع content و template.
- متن‌های تازه‌ی صفحه‌ی آموزش (۱۰ مسیر، درس‌های ۸۱ تا ۱۰۰) به ترکی، روسی، آلمانی، فرانسوی، اسپانیایی، پرتغالی و چینی. بی این‌ها نسخه‌ی این زبان‌ها روی ۸۰ درس می‌ماند.
- `learn-hub.js`: متن خانه‌ی جست‌وجو و دکمه‌ی «دیدن درس‌ها» در همه‌ی زبان‌های غیرانگلیسی فارسی بود؛ حالا به زبان همان صفحه است. طرح و رفتار عوض نشد.
- `scripts/build_lang_pages.py`: واژه‌ی یک‌حرفی انگلیسی («A») پیش از لینک هم با کلید مخصوص همان صفحه ترجمه می‌شود. بازگشت: revert همین کامیت.

## 2026-12-29 · CL-2026-12-29-10 · دو گزارش دیگر ایران به عربی و ترکی (Claude, project chat)
- دستور صریح مدیر، ۲۹ دسامبر («همه رو استفاده کن برای کاری که مونده»)؛ استثنای FREEZE، نوع content.
- عربی و ترکی: `divandarreh-hydroponic-greenhouse`، `reshadat-q4-living-platform-sadra`. ترجمه با هوش مصنوعی. بازگشت: revert همین کامیت.

## 2026-12-29 · Claude
- آموزش: درس‌های ۹۱ تا ۱۰۰، صفحه‌ی آموزش تازه با ۱۰ کارت دسته و جست‌وجو (`learn-hub.js`، `learn-hub.css`)، عکس کوچک روی کارت درس‌ها (`photos/learn100/cards/`). تغییر طراحی؛ استثنای FREEZE با تأیید صریح مدیر («همه رو منتشر کن»، ۲۹ دسامبر). صفحه‌ی اصلی تغییر نکرد. بازگشت: revert همین commit.
- آموزش: درس‌های ۸۱ تا ۹۰ (انرژی، مهندسی و آینده‌ی صنعت) با عکس‌های Commons، از فایل مدیریت (`Ditoman-Lessons-81-90.pdf`)؛ بخش تازه و عدد ۹۰ در learn، دکمه‌ی «درس بعدی» در lesson80. استثنای FREEZE به درخواست مدیر. نشانی گزارش Visteon در درس‌های ۸۶ و ۹۰ به نسخه‌ی nrel.gov تغییر کرد. منبع درس ۸۷ (NIST SP 916) باز و بررسی نشد. بدون تلگرام.
## 2026-12-29 · CL-2026-12-29-09 · شش گزارش ایران به عربی و ترکی، و دو اصلاح صفحه‌ی اول عربی (Claude, project chat)
- دستور صریح مدیر، ۲۹ دسامبر («عربی و ترکی اول» و «همه رو استفاده کن برای کاری که مونده»)؛ استثنای FREEZE، نوع content.
- عربی و ترکی: `hormuz-oil-household-economy`، `iran-shetab-mir-card-payment-russia`، `iran-canned-food-ready-meals-export`، `iran-trademark-ranking-global-brand-export`، `fakoor-sanat-180m-euro-dri-plant`، `kashan-ornamental-fish-industry`. ترجمه با هوش مصنوعی؛ همه‌ی عددها با متن اصلی مقابله شد.
- صفحه‌ی اول عربی: تیتر فارسی «ایرانی که ساخته شد» و لینک‌های فارسی و انگلیسی پانوشت درست شد. بازگشت: revert همین کامیت.

## 2026-12-29 · CL-2026-12-29-08 · بخش ایران و صفحه‌ی درس‌ها در هشت زبان (Claude, project chat)
- دستور صریح مدیر، ۲۹ دسامبر («همه صفحه اول و همه قسمت ایران رو توی همه زبانا داشته باشیم»)؛ استثنای FREEZE، نوع content و template.
- شش صفحه‌ی تازه در عربی، ترکی، روسی، آلمانی، فرانسوی، اسپانیایی، پرتغالی و چینی: `iran-technology`، `companies`، `iran-services`، `iran-vehicles`، `iran-built`، `navigator`. متن‌ها دوباره در هر زبان خوانده و حدود ۴۵۰ جمله اصلاح شد (بازخوانی با هوش مصنوعی؛ هنوز بومی‌زبان انسانی نخوانده).
- `learn` در هشت زبان با هر ۸۰ درس به‌روز شد (نسخه‌های قبلی روی ۵۰ درس مانده بود)؛ درسی که هنوز فقط انگلیسی است برچسب EN دارد.
- دکمه‌های Email و SMS در صفحه‌های ترجمه‌شده «undefined» نشان می‌داد؛ `share.js` اصلاح شد. عددها در هر زبان با شیوه‌ی همان زبان نوشته می‌شود و وسط عدد یا پیش از علامت‌های فرانسوی خط نمی‌شکند (`scripts/i18n/lang_rules.py`).
- شرح عکس‌ها و نام ۳۵ شرکت در صفحه‌های عربی بخش ایران به عربی نوشته شد. جست‌وجوی `iran-services` متن روی صفحه را هم می‌گردد.
- همه‌ی صفحه‌های عربی یک شیوه‌ی رقم دارند (2026، نه ٢٠٢٦). در همه‌ی زبان‌ها: جدول دوستونی `iran-vehicles` در موبایل جا می‌شود، متن معرفی دسته در `companies` تمام‌عرض است، و پیش از لینک «راهنمای مجوزها» در شش صفحه‌ی شاخه فاصله گذاشته شد.
- آزمون: هر صفحه در هشت زبان در ۳۹۰ و ۱۴۴۰ پیکسل، بی سرریز و بی خطای اسکریپت؛ هیچ رشته‌ی ترجمه‌نشده‌ای نمانده. بازگشت: revert همین کامیت‌ها و اجرای Search upkeep.

## 2026-12-29 · CL-2026-12-29-07 · ساخت لینک‌های درون متن سریع شد (Claude, project chat)
- `scripts/build_links.py`؛ استثنای FREEZE، نوع infra، برای کامل شدن انتشار CL-2026-12-29-06. دو اجرای Search upkeep در سقف ۴۵ دقیقه نیمه‌کاره ماند: وقتی منو یا نشانی یک اسکریپت در همه‌ی صفحه‌ها عوض شود، ۳٬۱۱۹ صفحه از نو لینک می‌شود و این گام به‌تنهایی بیش از ۲۸ دقیقه می‌کشید (اجرای کامل شبانه هم به همین سقف می‌خورد).
- حالا برای هر صفحه فقط واژه‌هایی آزموده می‌شود که در همان صفحه هستند: حدود ۲۰ برابر سریع‌تر، با همان لینک‌ها (۱٬۰۲۰ صفحه‌ی اتفاقی با ۱٬۵۶۷ لینک و ۶٬۴۰۱ شکل نوشتن واژه‌ها با روش قبلی مقایسه شد، بی تفاوت).
- بازگشت: revert همین کامیت.

## 2026-12-29 · Claude (project chat)
- Two desk articles (FA+EN, PDF): state-companies-408-review, mehrieh-14-coin-cap-fact-check. Telegram after pages are live.

## 2026-12-29 · Claude (project chat)
- Three desk articles (FA+EN, PDF, licensed photo): spacex-lunarlink-moon-internet, birth-order-firstborn-success-research, zcash-post-quantum-upgrade. Telegram posts follow after the pages are live.

## 2026-12-29 · Claude (project chat)
- گزارش تازه `independent-living-tehran-30m-salary` (فارسی، انگلیسی، PDF) از PDF مدیریت؛ به دستور مدیر. فقط محتوا.

## 2026-12-29 · Claude (project chat)
- Expanded three short articles (Kashan ornamental fish, Divandarreh greenhouse, Mashhad potato harvester) in place to full reference length, FA+EN, new PDFs. Correction: Divandarreh first phase is 5 ha of a 10 ha site (not 10 ha operating).

## 2026-12-29 · CL-2026-12-29-06 · صفحه‌ی اول تازه در هشت زبان، با بازخوانی واژه‌ها (Claude, project chat)
- دستور صریح مدیر، ۲۹ دسامبر («همه صفحه اول و همه قسمت ایران رو توی همه زبانا» و «همه رو بذار دیگه، انجام بده»)؛ استثنای FREEZE، نوع template و content.
- `index.<ar|tr|ru|de|fr|es|pt|zh>.html` با همان چیدمان صفحه‌ی اول فارسی و انگلیسی ساخته می‌شود (`build_front.edition` از راه `home_page.body`، و `nav_v2.edition`). فقط گزارش‌ها و درس‌هایی می‌آیند که در آن زبان هستند؛ لینک به صفحه‌ی انگلیسی برچسب EN دارد. در هر اجرا آخر از همه ساخته می‌شود تا تیترها از صفحه‌های تازه بیایند.
- واژه‌های صفحه‌ی اول هر زبان بازخوانی شد (بازخوانی با هوش مصنوعی؛ هنوز بومی‌زبان انسانی نخوانده) و فرهنگ واژه‌ها اصلاح شد: عربی برای عراق، امارات، عمان و عربستان (نام خلیج فارس هم در عربی یکدست شد)، ترکی، روسی، آلمانی، فرانسوی، اسپانیایی (۱۱۹ سطر روسی در سه گزارش اسپانیایی)، پرتغالی پرتغال، چینی. صفحه‌ی قیمت‌ها در هشت زبان کامل شد.
- انگلیسی: «Company bank» شد «Company database»، «Areas of Iran» شد «Iran by topic»، «Gold and coin» شد «Gold and coins»، «Learning rewards» شد «Learn and earn»، سربرگ «Inside Iran». متن صفحه‌ی اول فارسی عوض نشد.
- پنجره‌ی جست‌وجو و نوار قیمت در هر زبان با واژه و شیوه‌ی عدد همان زبان. پانوشت نسخه‌ها: فارسی و انگلیسی هم اضافه شد.
- آزمون: هشت زبان در ۳۲۰، ۳۹۰، ۷۶۸ و ۱۴۴۰ پیکسل، بی سرریز، بی خطا، بی عکس شکسته؛ `scripts/test_home_feed.py` قبول. بازگشت: revert همین کامیت و اجرای Search upkeep.

## 2026-12-29 · Claude (project chat)
- دو گزارش تازه `divandarreh-hydroponic-greenhouse` و `iran-potato-harvester-mashhad` (فارسی، انگلیسی، PDF)؛ به دستور مدیر. فقط محتوا.

## 2026-12-29 · Claude (project chat)
- گزارش تازه `kashan-ornamental-fish-industry` (فارسی، انگلیسی، PDF)؛ به دستور مدیر. گلخانه دیواندره و کمباین سیب‌زمینی پس از آن. فقط محتوا.

## 2026-12-29 · CL-2026-12-29-05 · نسخه‌ی قدیمی عکس‌های سایت دوم: ۳ روز به جای ۱۴ روز (Claude, project chat)
- دستور صریح مدیر، ۲۹ دسامبر («بله ۳ روز»)؛ استثنای FREEZE، نوع infra. `hold_days` در `data/media-site.json` از ۱۴ به ۳ رفت.
- دلیل: سایت منتشرشده ۱٬۰۶۷ مگابایت برآورد شد (سقف Pages یک گیگ) و حدود ۳۸۷ مگابایت آن نسخه‌ی قدیمی عکس‌هایی بود که صفحه‌ها از سایت دوم می‌خوانند.
- فایل‌ها در مخزن می‌مانند؛ فقط از انتشار کنار می‌روند. `scripts/test_media_site.py` قبول.
- بازگشت: `hold_days` را ۱۴ کنید؛ اجرای بعدی Search upkeep نشانی‌های قدیمی را برمی‌گرداند.

## 2026-12-29 · Economy · علائم تجاری ایران، رتبه ۱۲ جهان (news desk)
- صفحه تازه `iran-trademark-ranking-global-brand-export` (فارسی و انگلیسی، PDF، عکس تلگرام). منبع عددها: WIPO 2026. رتبه ۶۴ خارج، ۴۸ درخواست مادرید و دو درصد کاهش داخل/خارج تأیید نشد و نیامد.
- Content only. No changes to templates, scripts or workflows.

## 2026-12-29 · Claude (project chat)
- گزارش مرجع تازه‌ی `iran-export-capacity-map-goods-services` (درون ایران · تجارت و صادرات)، فارسی و انگلیسی، با ۶۲ منبع، چهار نمودار، PDF و عکس تلگرام؛ به دستور مدیر. فقط محتوا؛ هیچ قالب، اسکریپت یا workflow تغییر نکرده است. پست تلگرام پس از بالا آمدن صفحه افزوده می‌شود.
- `assets/fetch.txt`: سی خط درخواست عکس که پیش‌تر انجام شده بود با «# done:» علامت خورد تا دوباره دانلود نشود. هیچ خطی از کار دیگران پاک نشد.

## 2026-12-29 · Claude (project chat)
- گزارش تازه‌ی `wealth-beyond-money-today` (زندگی و فرهنگ · سبک زندگی)، فارسی و انگلیسی، با PDF و عکس تلگرام؛ به دستور مدیر. فقط محتوا؛ هیچ قالب، اسکریپت یا workflow تغییر نکرده است. پست تلگرام پس از بالا آمدن صفحه افزوده می‌شود.

## 2026-12-29 · Claude (project chat)
- Management's rule: at least 9 minutes between one Telegram post and the next. telegram.yml now queues and waits; push posts as usual, no need to time them by hand.

## 2026-12-27 · Claude (project chat)
- Management's order: five popular reference reports sent to Telegram again, ~15 min apart, updated text and real photos (telegram/drafts/resend-*.md, social/<slug>/tg-resend.jpg). Sent by manual dispatch; do not resend.

## 2026-12-27 · Claude (project chat)
- Telegram posts for three reports never announced: iran-top-500-companies, iran-bank-card-sheba-codes, iran-nanofilters-power-plants (square photos in social/<slug>/tg.jpg). Management's order.

## 2026-12-29 · CL-2026-12-29-01 · Claude (project chat): new home page, by management's order, during the freeze
- دستور مدیر: «۳ ۴ ۵ اوکی منتشر کن». فقط index.html و index.en.html: چیدمان تازه‌ی صفحه‌ی اول؛ پس از این، چیدمان تا ۳۱ مارس ۲۰۲۷ قفل است.
- `scripts/home_page.py` بدنه‌ی صفحه، `home.css` ظاهر آن (فقط همین دو صفحه)؛ `scripts/build_front.py` و `scripts/nav_v2.py` آن را صدا می‌زنند. پایه: شاخه‌ی codex/ditoman-home-fa-en-20261228 (جداگانه ادغام نشود).
- چهار کارت: چراغ روشن، بانک شرکت‌ها، ترازوی دیتومان، یادگیری. ده عکس واقعی و دارای مجوز در `img/home/`؛ صاحبان عکس‌ها در photo-credits.html.
- آزمون: ۳۲۰، ۳۶۰، ۳۹۰، ۷۶۸ و ۱۴۴۰ پیکسل، فارسی و انگلیسی؛ home_check قبول. هشت زبان دیگر تغییری نکرده‌اند.
- بازگشت: revert همین commit و اجرای workflow «Home page» با full=true.
- CL-2026-12-29-02، رفع خرابی: Search upkeep از ۰۸:۵۸ با نوع عکس «photo» در data/editorial.json متوقف می‌شد (credits_page)؛ برچسب گزارش تازه دیگر از «خبر و تحلیل» خوانده نمی‌شود و بخش اصلی گزارش می‌آید (home_feed.py).

## FREEZE — تا ۳۱ مارس ۲۰۲۷ (۱۱ فروردین ۱۴۰۶)

از ۱۸ دسامبر ۲۰۲۶ تا ۳۱ مارس ۲۰۲۷ سایت منجمد است. **فقط محتوا** اضافه می‌شود: خبر و گزارش، خلاصه‌ی کتاب، قیمت‌ها (و پست‌های تلگرام همین محتوا).
- ساختار، منو، قالب‌ها، طراحی، فونت‌ها، رنگ‌ها، لوگو و نشانی‌ها تغییر نمی‌کنند.
- `scripts/`، `.github/workflows/`، `theme.css` و فایل‌های قالب تغییر نمی‌کنند. workflowها همان‌طور که هستند اجرا می‌شوند.
- استثنا فقط با دستور صریح مدیر: رفع خرابی‌ای که انتشار محتوا یا درستی عدد را از کار بیندازد. چنین تغییری روی شاخه‌ی جدا ساخته می‌شود و پیش از ادغام تأیید می‌گیرد.

### 2026-12-29 · Site review follow-up, by management's approval
- `bank-credit-non-oil-exports-iran`: ردیف ۰٫۲۱ به جدول برگشت (منبع تریبون اقتصاد، بازنشر اکوایران، را مدیر خواند و تأیید کرد)؛ نام ردیف‌های ۰٫۲۱ و ۰٫۱۸ «مدل اصلی / main model» شد.
- برچسب‌های گزارش دبی («چین» حذف) و شتاب–میر؛ کاور اسکناس یورو ۱۶:۹ شد (فقط فایل عکس)؛ دو لینک بخش‌دار صفحه‌های عربی.
- استثنای FREEZE با تأیید مدیر: دو خط در `scripts/build_ar_pages.py` برای همان لینک‌ها.
- گزارش دورکاری تغییر نکرد. طراحی و صفحه‌ی اول دست نخورد؛ پست تلگرام فرستاده نشد. بازگشت: revert همین merge.

### 2026-12-29 · Site review fixes (content and HTML), by management's approval
- تاریخ شمسی پنج گزارش، لینک ویکی‌پدیای گزارش شتاب–میر، چند خطای نگارشی فارسی و انگلیسی، و نسخه‌ی انگلیسی فهرست منابع `ai-health-early-detection`.
- ردیف ۰٫۲۱ به جدول `bank-credit-non-oil-exports-iran` اضافه نشد: متن منبع اکوایران مستقیم خوانده نشد.
- HTML: بستن `div` جاافتاده و حذف تگ‌های بسته‌ی اضافه در صفحه‌های گزارش؛ DOM رندرشده پیش و پس از تغییر یکسان بود. دو صفحه‌ی `bitcoin-realized-loss-292-billion.html` و `persepolis-women-academy-football-revenue.html` به‌خاطر تداخل، نسخه‌ی main ماندند.
- استثنای FREEZE با تأیید مدیر، فقط برای نام ماه در نسخه‌ی انگلیسی صفحه‌ی قیمت‌ها: `scripts/nav_v2.py` (و `prices.html`، `prices.en.html`).
- طراحی، منو، رنگ، چیدمان و workflowها تغییر نکردند. پست تلگرام ساخته نشد.
- بازگشت: revert همین merge.

### 2026-12-29 · Economy & markets · Bitcoin realized loss; Persepolis women and academy (news desk)
- دو گزارش دوزبانه `bitcoin-realized-loss-292-billion` (عکس مرتبط سکه نمادین، Shixart1985، CC BY 2.0) و `persepolis-women-academy-football-revenue` (عکس آرشیوی المپیک نوجوانان ۲۰۱۰، Monfie، CC BY 2.5)، PDF و کارت صفحه اول.
- پرونده تازه `persepolis-club` در اطلس شرکت‌ها (بخش تازه «ورزش و سرگرمی») با پیوند دوطرفه.
- تاریخ دقیق مجمع پرسپولیس تأیید نشد و نیامده است.
- Content only. No changes to templates, scripts or workflows.

### 2026-12-29 · Science & technology · Iranian ground jay (news desk)
- گزارش دوزبانه `iranian-ground-jay-endemic-bird` با PDF، عکس خود پرنده (موسی مزینانیان، CC BY 4.0) و کارت صفحه اول.
- Content only. No changes to templates, scripts or workflows.

### 2026-12-29 · Science & technology · Growing cities, passive cooling and the Yazd windcatcher (news desk)
- گزارش دوزبانه `cities-2050-heat-passive-cooling-badgir` با PDF، عکس مرتبط برج‌های دوحه (P. Hughes، CC BY 4.0) و کارت صفحه اول.
- Content only. No changes to templates, scripts or workflows.

### 2026-12-28 · Economy & markets · Shetab-Mir card payments in Russia (news desk)
- گزارش دوزبانه `iran-shetab-mir-card-payment-russia` با PDF، عکس مرتبط پرداخت با گوشی (کمیسیون اروپا، CC BY 4.0) و کارت صفحه اول.
- سقف، کارمزد و فهرست بانک‌ها در منابع نبود و در متن همین گفته شده است.
- Content only. No changes to templates, scripts or workflows.

### 2026-12-28 · Inside Iran · Fakoor Sanat €180m DRI contract (news desk)
- گزارش دوزبانه `fakoor-sanat-180m-euro-dri-plant` با PDF، عکس آرشیوی فولاد مبارکه (CC BY-SA 3.0) و کارت صفحه اول.
- پرونده تازه `fakoor-sanat` در اطلس شرکت‌ها با پیوند دوطرفه.
- Content only. No changes to templates, scripts or workflows.

### 2026-12-28 · News & analysis · World economy 2027 (news desk)
- گزارش دوزبانه `world-economy-2027-five-things-to-watch` با PDF، عکس آرشیوی بندر آنتورپ (CC BY 4.0) و کارت صفحه اول.
- برای ایران رقم جداگانه‌ای در منابع خوانده‌شده نبود و عددی نیامده است.
- Content only. No changes to templates, scripts or workflows.

### 2026-12-28 · Economy & markets · Bank lending and non-oil exports (news desk)
- گزارش دوزبانه `bank-credit-non-oil-exports-iran` با PDF، عکس آرشیوی بندر شهید رجایی (CC BY 4.0) و کارت صفحه اول.
- متن مقاله علمی دیده نشد؛ عددها از روایت اکوایران است و ناهم‌خوانی‌های آن در متن گفته شده.
- Content only. No changes to templates, scripts or workflows.

### 2026-12-28 · Lights On · Kian Beheshtian, 17, and SoodSood (Claude, manager's request in chat)
- گزارش دوزبانه `sodsod-online-store-without-stock-iran` (چراغ روشن · کارآفرینی؛ ورودی: اسکرین‌شات‌های پست اینستاگرام بنیان‌گذار از ارائه در رویداد «تا ثریا»، قزوین): روش کار سامانه، تعرفه سه پلن و حساب سربه‌سر آن‌ها (محاسبه دیتومان)، رقبا، نکته‌های پیش از باز کردن فروشگاه بی‌انبار و شرط ۱۸ سال برای اینماد. ۲۱ منبع.
- تأیید نشد و در متن همین‌طور آمده است: عنوان «اولین پلتفرم دراپ‌شیپینگ ایران» (چند نام دیگر هم همین را گفته‌اند)، عددهای فروشنده و محصول (فقط گفته شرکت)، ثبت «هلدینگ کیان صنعت سینا» و نسبت شرکت با آژانس تکنوکیان. سایت sodsod.ir از محیط کار باز نشد و متن آن از نمایه جست‌وجو خوانده شد. نسخه‌ای از اپلیکیشن در بازار و مایکت پیدا نشد.
- چون بنیان‌گذار زیر ۱۸ سال است، عکس، راه تماس و نشانی صفحه شخصی او نیامده است؛ لطفاً در به‌روزرسانی‌ها هم اضافه نشود.
- پرونده تازه `sodsod` در اطلس شرکت‌ها، با پیوند دوطرفه به گزارش؛ نشان واقعی شرکت هنوز نداریم.
- عکس‌ها از ویکی‌انبار، هر دو از سرای سعدالسلطنه قزوین با برچسب «عکس مرتبط»: Masoumeh Alsadat Malakouti و Behnam Minaei، هر دو CC BY-SA 4.0 (اصل‌ها در `assets/brand-src/photos/sodsod-saad-al-saltaneh-passage.jpg` و `sodsod-saad-al-saltaneh-caravan.jpg`). PDF، کارت فهرست و مربع شبکه‌ها با نشان D. پست تلگرام جدا و پس از زنده شدن صفحه می‌رود.
- Content only. No changes to templates, scripts or workflows.

### 2026-12-28 · Economy & markets · Reshadat Q4 living platform and SADRA record (news desk)
- گزارش دوزبانه `reshadat-q4-living-platform-sadra` (چراغ روشن · صنعت دریایی)، PDF، عکس توضیحی با مجوز CC BY-SA 2.0 و کارت صفحه اول.
- پرونده صدرا (`data/companies/sadra.json`) با سکوهای P4 و Q4 رشادت و پیوند دوطرفه با گزارش کامل شد.
- Content only. No changes to templates, scripts or workflows.

### 2026-12-28 · Fact check · seven "boring" high-paying remote jobs (news desk)
- گزارش دوزبانه `boring-high-paying-remote-jobs-fact-check` از میز خبر (ورودی: لینک ویدئویی در ام‌اس‌ان؛ دو کارت با همین لینک یکی شد): ادعاهای ویدئوی مارک تیلبری (یوتیوب، ۲۰ اوت ۲۰۲۵) درباره هفت شغل دورکاری، کنار میانه دستمزد و پیش‌بینی اشتغال اداره آمار کار آمریکا (نماینده خدمات مشتریان ۴۴٬۷۷۰ دلار و منفی ۵ درصد؛ پشتیبانی رایانه ۶۲٬۸۹۰ دلار و منفی ۳ درصد) و سهم آگهی‌های دورکاری (رابرت هاف، فصل سوم ۲۰۲۶: ۴ درصد). خود ویدئو باز نشد؛ فهرست و عددهایش از رونوشت و خلاصه در سه صفحه یکسان. پنج شغل عنوان رسمی نداشت و همین در متن گفته شده. برای ایران و همسایگان عددی نوشته نشد. هشت منبع، دو محاسبه دیتومان. عکس مرتبط (پله سوم) از ویکی‌انبار: `Business woman at home in her bedroom working on her laptop. (51236863108).jpg`، Nenad Stojkovic، CC BY 2.0، برش‌خورده، با برچسب «عکس مرتبط» (اصل در `assets/brand-src/photos/desk-remotejobs-k.0.jpg`). مربع شبکه‌ها با نشان D، PDF و کارت فهرست؛ پست تلگرام جدا و پس از زنده شدن صفحه. خط‌های desk-remotejobs از `assets/fetch.txt` و نامزدهای استفاده‌نشده پاک شد.
- Content only. No changes to templates, scripts or workflows.

### 2026-12-28 · Life & culture · a 41 sqm Milan home for three (news desk)
- گزارش دوزبانه `milan-41sqm-family-apartment-casa-nuoro` از میز خبر (ورودی: لینک ویدئویی در ام‌اس‌ان): آپارتمان ۴۱ مترمربعی دو معمار در میلان («کازا نوئورو») که برای خودشان و نوزادشان از نو چیده شده؛ هفت ترفند طراحی، جدول ۱۲ عدد (قیمت پیشنهادی میلان، خانه پرازدحام و سهم هزینه مسکن در ایتالیا و اتحادیه اروپا)، چهار درس. جزئیات خانه از گزارش Never Too Small (۱۸ ژوئن ۲۰۲۶)؛ خود ویدئو باز نشد. برای ایران فقط تیتر اقتصادنیوز نقل شد و عددی نوشته نشد. هفت منبع، دو محاسبه دیتومان. عکس مرتبط (پله سوم) از ویکی‌انبار: `Martesana a Crescenzago.JPG`، Remulazz، CC BY-SA 3.0، برش‌خورده، با برچسب «عکس مرتبط» (اصل در `assets/brand-src/photos/desk-milan41-h.1.jpg`). مربع شبکه‌ها با نشان D، PDF و کارت فهرست؛ پست تلگرام جدا و پس از زنده شدن صفحه. خط‌های desk-milan41 از `assets/fetch.txt` و نامزدهای استفاده‌نشده پاک شد. جست‌وجوی ویکی‌انبار از راه `fetch-assets` در این اجرا فقط به بعضی عبارت‌ها جواب داد.
- Content only. No changes to templates, scripts or workflows.

### 2026-12-28 · Learn · lessons 71 to 80 published (Claude, manager's explicit order in chat)
- دستور مدیر، ۲۸ دسامبر ۲۰۲۶: ادامه درس‌ها پس از رسیدن فایل ChatGPT بررسی و سریع منتشر شود. ده درس «اقتصاد و شناخت جهان» دوزبانه. عددها در پایگاه بانک جهانی و خلاصه ۲۰۲۵ سازمان بین‌المللی کار کنترل شد؛ لینک منبع‌ها به صفحه قابل خواندن بانک جهانی تغییر کرد. عکس درس‌های ۷۲، ۷۴ و ۸۰ عوض و عکس ۷۳ دوباره برش خورد.
- `learn.html`: بخش تازه، عدد ۸۰ و کارت «تازه‌ترین درس» (درس ۸۰). دکمه «درس بعدی» در درس ۷۰. متن درس‌های دیگر، نشانی‌ها، پاداش و منو تغییر نکرد. پست تلگرام فرستاده نشده است.

### 2026-12-28 · Learn · lessons 51 to 70 published (Claude, manager's explicit order in chat)
- دستور مدیر، ۲۸ دسامبر ۲۰۲۶، ۱۵:۴۲ لیسبون: «منتشر کن و بقیه را خودت بنویس» و بعد «همه رو هم سریعتر بفرست رو سایت». درس‌های ۵۱ تا ۶۰ (هوش مصنوعی و فناوری) و ۶۱ تا ۷۰ (کارآفرینی و کسب‌وکار) دوزبانه، هر کدام با عکس دارای مجوز از ویکی‌انبار (`photos/learn100/p151.jpg` تا `p170.jpg`، اعتبار در `scripts/lessons/credits100.json`) و پنج پرسش ویژه. متن از ChatGPT، راستی‌آزمایی و ویرایش از Claude.
- استثنای FREEZE با همین دستور، فقط برای نمایش این درس‌ها: `scripts/lessons/build.py` (عکس و نام عکاس در درس‌های ۵۱ تا ۱۰۰)، عدد درس‌ها در `scripts/build_guides.py` و `scripts/meta.json`، دو بخش تازه در `learn.html` و دکمه «درس بعدی» در درس ۵۰. متن درس‌های ۱ تا ۵۰، نشانی‌ها، پاداش و منو تغییر نکرد.
- درس‌های ۷۱ تا ۱۰۰ هنوز منتشر نشده‌اند؛ بسته قدیمی آن‌ها قالبی است و نباید استفاده شود. پست تلگرام فرستاده نشده است.

### 2026-12-28 · Economy & markets · Taiwan recycling report expanded, five recycling company records (Claude, manager's request in chat)
- گزارش `taiwan-trash-pay-as-you-throw-recycling-iran` در همان نشانی کامل‌تر شد: زباله تر و تجربه کره جنوبی، مشهد، قیمت هر نوع پسماند خشک در تهران با نمودار دوزبانه، کارخانه‌های بازیافت ایران، حساب یک شروع کوچک، مجوزها و پرسش‌های پرتکرار. PDF از نو ساخته شد. پست تلگرام این گزارش صبح رفته است و دوباره فرستاده نمی‌شود.
- پنج پرونده تازه در اطلس شرکت‌ها، رشته تازه «بازیافت و اقتصاد چرخشی» (`recycling`): `eco-recycling-app`، `bazist`، `saina-delijan-fiber`، `nemouneh-fiber`، `reeno-ewaste`؛ پیوند دوطرفه با گزارش و با `kavir-moghava-ardestan`. آنچه تأیید نشد در `unconfirmed` هر پرونده آمده است؛ نشان و عکس واقعی شرکت‌ها هنوز نداریم.
- `data/links.json`: پیوند خودکار `eco-recycling-app` فقط با «اپلیکیشن اکو» ساخته می‌شود، چون «اکو» به‌تنهایی نام سازمان همکاری اقتصادی هم هست.
- Content only. No changes to templates, scripts or workflows.

### 2026-12-28 · اقتصاد و بازار · فرزندآوری و نرخ تولد (Claude, manager's request in chat)

- گزارش دوزبانه `should-we-have-a-child-birth-rates-2026` (ورودی: اسکرین‌شات‌های پست اکونومیست؛ همان کارت `y77sla4t8bkb2split01` میز خبر، که گفت‌وگوی Claude برداشت تا دوباره ساخته نشود): تولدهای ایران ۱۳۹۴ تا ۱۴۰۴، مقایسه باروری با همسایگان و جهان، دلایل تردید، وام‌ها و سبد خانوار؛ سرانه و درصدها محاسبه دیتومان. عکس مرتبط از ویکی‌انبار با روش fetch-assets: Shixart1985، CC BY 2.0، برش‌خورده (اصل در `assets/brand-src/photos/desk-baby-c.0.jpg`). Content only. No changes to templates, scripts or workflows.

### 2026-12-28 · Economy & markets · Taiwan's paid trash bag and the recycling business (Claude, manager's request in chat)
- گزارش دوزبانه `taiwan-trash-pay-as-you-throw-recycling-iran` (ورودی: پنج اسکرین‌شات از ویدئوی اینستاگرام DW Environment): قاعده کیسه پولی و بازیافت رایگان در تایپه، تاریخچه ۱۹۶۸ تا ۲۰۲۶، سه منبع مالی، شش کسب‌وکار، چهار نکته راستی‌آزمایی (کیسه پولی فقط در تایپه و نیوتایپه است و کل زباله کم نشده)، مقایسه با کره، ژاپن، آلمان، ترکیه و پاکستان، عددهای ایران، شش ایده و برنامه هفت‌روزه خانه. ۵۳ منبع؛ محاسبه‌های دیتومان برچسب دارند. متن کامل چند خبر ایرانی (اکوایران، نماد اقتصاد، همشهری آنلاین، کافه‌بازار) باز نشد و همین در یادداشت صفحه آمده است.
- نمودار دوزبانه، چهار عکس دارای مجوز از ویکی‌انبار (عکس اصلی: Luke Hsu، CC BY-SA 2.0، ژانویه ۲۰۱۷، با برچسب آرشیوی)، PDF و کارت فهرست. پست تلگرام جدا و پس از زنده شدن صفحه می‌رود.
- Content only. No changes to templates, scripts or workflows.

### 2026-12-28 · Site · Reader feedback row under every report and book summary (Claude, approved by the manager 28 Dec after seeing the picture; CL-2026-12-28-04)
- `feedback.js`: five buttons ("useful", "learned something new", "clear", "incomplete", "something is wrong" with a second row of four). No text box, no counts. It stands before the "follow us" box, Persian and English pages only.
- `scripts/build_chrome.py` puts the script line on every page that `build_seo.py` counts as a report or a book summary, so Search upkeep adds it to the existing pages and to every new one; `build_ar_pages.py` and `build_lang_pages.py` take it out in the other eight languages.
- A vote is the event `feedback` in Google Analytics and `feedback-<button>/<page>` in GoatCounter, one per browser and page. Tested on 60 pages, phone and desktop; the counters themselves were simulated.

### 2026-12-28 · Iran Navigator · UNESCO page: Iraq is 1.3 in the table of every language (Claude; CL-2026-12-28-03)
- The correction in CL-2026-12-28-02 reached only the Persian and Arabic tables; English, Turkish, Russian, Chinese, Portuguese, Spanish, French and German still showed 1.2 while their text said 1.3. Fixed, and `scripts/build_unesco.py` now rounds both the same way.

### 2026-12-28 · Iran Navigator · UNESCO page in eight languages, new logo on its photos (Claude, manager's request; CL-2026-12-28-02)
- `iran-unesco` in ar, tr, ru, zh, pt, es, fr, de (texts: `data/i18n/src/<lang>-20261228-navigator-4.json`; `scripts/i18n/unesco_page.py` for photo credits and numbers), with hreflang and sitemap. All seven pages of stage 1 are now in every language.
- 85 photos in `iran/tourism/unesco`: current logo instead of the old teal emblem (`scripts/build_unesco.py`); six photos whose source is not in the repository got it on a solid plate over the old one. Photo and photographer pairs were checked against the credits on the page.
- All languages, Persian and English too: cards, numbers and the Iran row had pale text on the light background and are readable now; the chart of years ran against its axis on right-to-left pages; Iraq in the table is 1.3 as in the text.

### 2026-12-28 · Economy & markets · 2027 as a preview of 2035: Iran and the economy (Claude, manager's request in chat)
- گزارش دوزبانه `global-heat-2027-preview-2035-iran-economy` (ورودی: چهار اسکرین‌شات از پست اینستاگرام اقلیم واشنگتن‌پست، ۲۳ دسامبر ۲۰۲۶): پیش‌بینی ۱٫۷ درجه‌ای هاسفادر برای ۲۰۲۷ و معنای «پیش‌نمایش ۲۰۳۵»، ال‌نینوی رکورددار (WMO، کوپرنیک)، وضعیت ایران (بارش پاییز، سدها، برق)، جدول مقایسه با همسایگان و جهان، چهار مسیر اثر بر اقتصاد، سبد خانوار، پنج فرصت کسب‌وکار و تقویم پیگیری. ۲۲ منبع؛ سرانه‌ها محاسبه دیتومان با برچسب. متن کامل واشنگتن‌پست از محیط کار باز نشد و همین در یادداشت صفحه آمده است.
- دنباله گزارش `el-nino-2027-hottest-year` (۲۴ نوامبر) است، نه جایگزین آن: مبانی ال‌نینو تکرار نشده و دو صفحه به هم لینک شده‌اند (یک سطر در «بیشتر بخوانید» گزارش قبلی).
- عکس مرتبط از ویکی‌انبار: طلوع خورشید از ایستگاه فضایی (iss073e0299808، ناسا، مالکیت عمومی) و عکس درون متن از زاگرس و کارون ۳ (ISS047-E-68516، ناسا، مالکیت عمومی). مربع شبکه‌ها با نشان D، PDF یازده‌صفحه‌ای و کارت فهرست. پست تلگرام جدا و پس از زنده شدن صفحه می‌رود.
- Content only. No changes to templates, scripts or workflows.

### 2026-12-28 · Cars · BYD's rise, state support and Iran's car market (Claude, manager's request in chat)
- گزارش دوزبانه `byd-rise-state-support-iran-car-industry` (ورودی: پنج اسکرین‌شات از گزارش «۶۰ دقیقه» سی‌بی‌اس درباره بی‌وای‌دی): تاریخچه از ۱۹۹۵، سازندگان شرکت، راه گرفتن بازار چین، سندهای منتقدان و سندهای شرکت درباره یارانه، مقایسه قاعده‌های بازار چین و ایران، هزینه و فایده حمایت دولت و پنج شرط آن، صادرات تا نوامبر ۲۰۲۶، مقایسه با تسلا و پنج خودروساز دیگر، نقشه قطعه‌های خودروی برقی در بورس تهران و هشت زمینه کار برای جوان‌ها. ۴۱ منبع؛ محاسبه‌های دیتومان برچسب دارند. «مافیای خودرو» فقط به نقل از رسانه آمده و درباره هیچ شخص یا شرکتی داوری نشده است؛ بخش نظامی و سیاسی گفت‌وگو نیامده و همین در یادداشت صفحه گفته شده است.
- دو نمودار دوزبانه و سه عکس دارای مجوز از ویکی‌انبار (عکس اصلی: کشتی خودروبر بی‌وای‌دی، با برچسب آرشیوی؛ اصل‌ها در `assets/brand-src/photos/byd-*`)، PDF، کارت فهرست، برچسب‌ها و پیوند دوطرفه با پرونده ایران‌خودرو، سایپا، گروه بهمن، مپنا، ملی مس، ایران‌ترانسفو و فولاد مبارکه. فونت جلد فقط در همین PDF درست شده و `scripts/make_pdf.py` دست نخورده است.
- منتظر تصمیم مدیریت: فهرست گزارش‌های صفحه «خودرو» داخل `scripts/build_front.py` (بخش منجمد) است؛ این گزارش هنوز در آن فهرست نیست. پست تلگرام جدا و پس از زنده شدن صفحه می‌رود.
- Content only. No changes to templates, scripts or workflows.

### 2026-12-28 · Science & technology · Floating data centres and Iran's chance (Claude, manager's request in chat)
- گزارش دوزبانه `floating-data-centers-ai-sea-iran` (ورودی: پنج اسکرین‌شات از ویدئوی اقلیم واشنگتن‌پست درباره نمونه شناور آیکیدو): از پتنت ۲۰۰۹ گوگل تا نمونه راهی نروژ، هفت پروژه با توان و وضع هر کدام، هزینه و درآمد هر مگاوات، مزیت‌ها و گره‌ها، ظرفیت ایران (سکوسازی، گاز مشعل، باد خزر، گرمای خلیج فارس)، همسایگان و سه مسیر تا ۲۰۳۵. ۴۳ منبع؛ محاسبه‌های دیتومان برچسب دارند. رقم رسمی کل ظرفیت مراکز داده ایران پیدا نشد و منبع‌ها درباره بخش روشن مرکز لین‌گانگ یک‌دست نیستند؛ هر دو در متن آمده است.
- نمودار دوزبانه و شش عکس دارای مجوز از ویکی‌انبار (عکس اصلی: سکوی ویندفلوت پرتغال، با برچسب «عکس مرتبط؛ سازه آیکیدو نیست»؛ اصل‌ها در `assets/brand-src/photos/fdc-*.jpg`)، PDF، کارت فهرست و پیوند دوطرفه با پرونده ایزوایکو، صدرا و ابر آروان. فونت جلد فقط در همین PDF درست شده و `scripts/make_pdf.py` دست نخورده است. منتشر شد: سایت ۲۸ دسامبر ۰۵:۳۷ UTC، پست تلگرام ۰۸:۱۳ UTC (پیام‌های ۱۳۷۶ و ۱۳۷۷)؛ دوباره فرستاده نشود. برای اینستاگرام چیزی فرستاده نشده است.
- Content only. No changes to templates, scripts or workflows.

### 2026-12-28 · Science & technology · Maria Ressa, the Nobel laureate and platform power (Claude, manager's request in chat)
- گزارش دوزبانه `maria-ressa-nobel-prize-zuckerberg-platform-power` (ورودی: اسکرین‌شات پست اینستاگرام ان‌بی‌سی نیوز): روایت زندگی ماریا رسا، نوبل صلح ۲۰۲۱، پرونده ۲۶ حساب جعلی فیسبوک در ۲۰۱۶، دلیل تعبیر «دیکتاتور» درباره زاکربرگ و طرف دیگر ماجرا (نامه ۲۰۱۹ و مقاله ۲۰۲۰ خود او). فقط اطلاع‌رسانی، با نقل از هر دو طرف؛ بخش سیاسی گفت‌وگو نیامده است. متن کامل ان‌بی‌سی از محیط کار باز نشد و نقل‌قول‌ها از دو رسانه بازگوکننده است؛ همین در یادداشت صفحه آمده. بیست منبع، سه محاسبه دیتومان. عکس آرشیوی از ویکی‌انبار: `2025-10-19 Buchmesse Maria Ressa (4).jpg`، Jaramo81، CC BY 4.0، برش‌خورده (اصل در `assets/brand-src/photos/desk-ressa-x1.jpg`). مربع شبکه‌ها با نشان D، PDF و کارت فهرست؛ پست تلگرام جدا و پس از زنده شدن صفحه.
- Content only. No changes to templates, scripts or workflows.
### 2026-12-28 · Iran Navigator · population map in eight languages (Claude, manager's request; CL-2026-12-28-01)
- `iran-population-map` in ar, tr, ru, zh, pt, es, fr, de: full text, hreflang and sitemap (`OPEN_PAGES`), no Persian or English picture left in the page.
- New pictures `social/iran-population-map/{map,century}-<lang>.webp`, drawn by `scripts/population/charts.py` from the numbers of the Persian report, with the current logo; `charts.place()` puts them in the pages.
- `theme.css`: on wide screens the search, menu and language buttons of the translated report pages were on the wrong side of the logo; now in their place.

### 2026-12-27 · Economy & markets · The Haft-Seen of money (Claude, manager's request in chat)
- گزارش دوزبانه `haft-seen-of-money-2027-nowruz-1406` (ورودی: هفت اسکرین‌شات از پست اینستاگرام فوربس، «شش کار مالی پیش از ۲۰۲۷»): چارچوب اختصاصی دیتومان با هفت قدم (سبد، سقف، سررسید، سپر، سهم فردا، سند، سوغات) برای خانواده‌های ایران و ایرانیان آمریکا، آلمان، کانادا، ترکیه و بریتانیا؛ راستی‌آزمایی عددهای فوربس، مقایسه خرج خانوار ایران و آمریکا، قدرت خرید ارز در ایران، سه مسیر تا اسفند و پیش‌بینی صندوق بین‌المللی پول. ۲۷ منبع، دو نمودار دوزبانه، PDF، کارت فهرست و پیوند برگشتی از سه گزارش. عکس مرتبط از ویکی‌انبار: Katzenfee50، CC0 (اصل در `assets/brand-src/photos/h7-table-a.jpg`). پست تلگرام جدا و پس از زنده شدن صفحه؛ اینستاگرام فقط پیش‌نویس و منتظر تأیید مدیر.
- رفع خرابی: در `data/photos.json` نوع عکس گزارش `iran-national-smart-id-card-backlog-1405` با مقدار نامعتبر `photo` ثبت شده بود و از ۱۶:۴۷ UTC همه اجراهای Search upkeep را متوقف می‌کرد (جست‌وجو، نقشه سایت و برچسب‌ها). مقدار درست `real` است.
- Content only. No changes to templates, scripts or workflows.

### 2026-12-27 · Science & technology · AI, homework and exams: a lesson for startups (Claude, manager's request in chat)
- گزارش دوزبانه `ai-homework-up-exams-down-startup-lesson` (ورودی: دو اسکرین‌شات از پست اینستاگرام اکونومیست): پژوهش CEPR روی ۲۶٬۸۱۱ دانش‌آموز، آزمایش‌های ترکیه (PNAS)، کنیا (Management Science) و هاروارد (Scientific Reports)، جدول عددها، جدول ۱۵ تا ۵۰ سال و سه ایده استارتاپی؛ نُه منبع. به خواست مدیر برای سرعت، پست تلگرام (۱۹:۱۰ لیسبون) پیش از صفحه رفت و لینک گزارش پس از زنده شدن صفحه به آن اضافه می‌شود. نمودار اکونومیست استفاده نشد؛ عکس آرشیوی از ویکی‌انبار (Arash.pt، CC BY-SA 4.0، شریف ۲۰۱۶، برشی متفاوت از گزارش زنان در مدیریت).
- Content only. No changes to templates, scripts or workflows.

### 2026-12-27 · Economy & markets · China's shipbuilding and Iran's chance (Claude, manager's request)
- گزارش دوزبانه `china-shipbuilding-rise-iran-shipyards`: پنجاه سال کشتی‌سازی چین، خریداران، فولاد و نیروی کار، قرارداد نفتکش‌های ایران و چین، جایگاه ایران و ترکیه، چهار گام پیشنهادی، کروز، فرهنگ دریا و دو روایت سیاسی و امنیتی. نمودار تحویل کشتی، پنج عکس دارای مجوز از ویکی‌انبار، PDF و پیوند به پرونده شش شرکت. وضعیت امروز کارگاه‌های بندرعباس و بوشهر و رقم رسمی تازه کل کارکنان چین تأیید نشد و در متن آمده است.
- منتشر شد: سایت ۲۷ دسامبر، پست تلگرام ساعت ۱۹:۳۶ به وقت لیسبون (پیام‌های ۱۳۴۶ و ۱۳۴۷). پس از انتشار، توضیح چهار عکس در هر دو زبان از آدرس خام پاک شد. دو خط `ship-adora` در `assets/fetch.txt` دیگر لازم نیست و با تغییر بعدی آن فهرست پاک شود.
- Content only. No changes to templates, scripts or workflows.

### 2026-12-27 · Company records · shipbuilding and marine industry (Claude, manager's request)
- پنج پرونده تازه در بانک شرکت‌ها، فارسی و انگلیسی: `isoico`، `sadra`، `arvandan-shipbuilding`، `nitc`، `khouzestan-oxin-steel`؛ و پیوندهای مرتبط در پرونده `irisl`. دسته تازه «کشتی‌سازی و صنایع دریایی» در `companies.html`. هر عدد منبع و تاریخ دارد؛ رقم‌های گفته خود شرکت‌ها برچسب دارند.
- عکس‌ها از ویکی‌انبار: Dastaan.tk (CC BY-SA 4.0) و Kees Torn (CC BY-SA 2.0). صدرا، اروندان و اکسین هنوز عکس آزاد ندارند و طرح خنثی گرفته‌اند.
- گزارش بلند کشتی‌سازی چین و ایران همان روز پس از تأیید مدیر منتشر شد (مدخل بالا).
- Content only. No changes to templates, scripts or workflows.

### 2026-12-27 · Lights on · Iran canned and ready food exports (Claude, manager's request)
- گزارش دوزبانه `iran-canned-food-ready-meals-export`: کنسرو ماهی، رب و خورشت آماده؛ مقایسه صادرات ۲۰۲۳ (WITS) با همسایگان، واردات عراق و امارات، پنج ایده استارتاپی. رقم‌های تولید برآورد سندیکاست. عکس مرتبط از ویکی‌انبار (Alice Wiegand، CC BY-SA 4.0) با برچسب. پرونده شرکت‌های کنسروی هنوز ساخته نشده.
- Content only. No changes to templates, scripts or workflows.

### 2026-12-27 · Economy & markets · why tomatoes get dear in winter (news desk)
- گزارش دوزبانه `iran-tomato-price-winter-supply-gap-1405` از میز خبر (ورودی: خبر فارس درباره گوجه ۳۹۸ تا ۵۳۰ هزار تومانی و موز ۳۷۰ تا ۳۹۵ هزار تومانی در غرب تهران): منطق فصلی قیمت گوجه در برابر موز وارداتی، پیش‌بینی تولید ۱٫۲ میلیون تن گوجه زمستانه و مقایسه تولید و سرانه با ترکیه، مصر و جهان (فائو ۲۰۲۲). متن خبرهای ایرانی باز نشد و فقط تیتر هفت رسانه نقل شده؛ هشت منبع، چهار محاسبه دیتومان. عکس مرتبط (پله سوم) از ویکی‌انبار: `Tomatoes at a market in Maracaibo.jpg`، Wilfredo Rodríguez (Wilfredor)، CC0، برش‌خورده، با برچسب «بازار ایران نیست» (اصل در `assets/brand-src/photos/desk-tomato-stall.3.jpg`). مربع شبکه‌ها با نشان D، PDF و کارت فهرست؛ پست تلگرام جدا و پس از زنده شدن صفحه.
- Content only. No changes to templates, scripts or workflows.

### 2026-12-27 · Economy & markets · UK Boxing Day footfall (news desk)
- گزارش دوزبانه `uk-boxing-day-footfall-discounts-spread-2026` از میز خبر (ورودی: چهار عکس از صفحه گاردین، ۲۷ دسامبر ۲۰۲۶): افت ۹٫۴ درصدی خریداران باکسینگ‌دی بریتانیا به شمارش MRI Software، عددهای سنسورماتیک و نظرسنجی بارکلیز (به نقل از ایونینگ استاندارد)؛ شش منبع، یک محاسبه دیتومان (سرانه). برای ایران و همسایگان عدد مشابهی در منابع نبود. عکس آرشیوی از ویکی‌انبار: `Oxford Street December 2006.jpeg`، Ysangkok، مالکیت عمومی، برش‌خورده (اصل در `assets/brand-src/photos/desk-boxing-x1.jpg`). مربع شبکه‌ها با نشان D، PDF و کارت فهرست؛ پست تلگرام جدا و پس از زنده شدن صفحه.
- Content only. No changes to templates, scripts or workflows.

### 2026-12-27 · Science & technology · humanoid or purpose-built factory robots (news desk)
- گزارش دوزبانه `humanoid-robots-factory-kawasaki-purpose-built` از میز خبر (ورودی: اسکرین‌شات پست اینستاگرام فایننشال تایمز): گفته مدیرعامل صنایع سنگین کاوازاکی درباره ربات انسان‌نما در تولید انبوه (گفت‌وگوی ۲۷ دسامبر ۲۰۲۶؛ متن اصلی پشت دیوار اشتراک است و نقل‌قول‌ها از سه رسانه بازگوکننده آمده)، نمونه‌های طرف مقابل (ب‌ام‌و و فیگر، شفلر، پژوهش فراونهوفر به نقل از تی‌تری‌ان)، عددهای نیمه نخست ۲۰۲۶ کانترپوینت ریسرچ و آمار ۲۰۲۵ فدراسیون جهانی رباتیک؛ هشت منبع، سه محاسبه دیتومان. برای ایران و همسایگان عددی در منابع نبود. عکس مرتبط (پله سوم) از ویکی‌انبار: `AGIBOT-X2- by JxFile MWC26.jpg`، Jorge Jaramillo، CC BY 4.0، برش‌خورده، با برچسب «ربات کاوازاکی نیست» (اصل در `assets/brand-src/photos/desk-humanoid-x5.jpg`). مربع شبکه‌ها با نشان D، PDF و کارت فهرست؛ پست تلگرام جدا و پس از زنده شدن صفحه.
- Content only. No changes to templates, scripts or workflows.
### CL-2026-12-27-04 — ایران نویگیتر در هشت زبان، بخش دوم: انرژی و حمل‌ونقل
- نوع: محتوا و زبان‌ها (ادامه‌ی دستور مدیر در CL-2026-12-27-03؛ ۲۷ دسامبر: «همه کاری که باید ادامه بدی میتونی رو ادامه بده»).
- ۱۶ صفحه‌ی تازه: `iran-energy` و `iran-transport` در هشت زبان، با hreflang و sitemap.
- نقشه‌ی شرکت‌ها (`iran-map.js?v=7`): برچسب‌ها در هشت زبان به زبان همان صفحه‌اند (`scripts/i18n/mapdata.py`)؛ پیش از این انگلیسی یا فارسی می‌ماندند.
- پنجره‌ی مشخصات شرکت (`.ir-sheet` در `theme.css`): نوشته‌های تیره روی زمینه‌ی تیره روشن شد، در همه‌ی زبان‌ها.
- مانده: نقشه‌ی جمعیت و یونسکو؛ سپس فناوری و شرکت‌ها.

### CL-2026-12-27-03 — ایران نویگیتر در هشت زبان، بخش اول
- نوع: محتوا، زبان‌ها و SEO (دستور مدیر، ۲۶ دسامبر: «تو هر 8 زبان ایران ناویگیتر رو کلا بیار»؛ ۲۷ دسامبر پس از دیدن تصویر: «آره نشون میده … ترجیحاً رو همه زبونا بیاریم بالا کم کم»؛ استثنای FREEZE).
- ۲۴ صفحه‌ی تازه: `iran-resources`، `iran-industry`، `iran-tourism` در ar، tr، ru، zh، pt، es، fr، de. ترجمه‌ها در `data/i18n/src/<lang>-20261227-navigator-1.json`.
- صفحه‌ی اول هشت زبان با بخش ایران نویگیتر شروع می‌شود (`NAV_EDITION` در `scripts/build_front.py`).
- دکمه‌ی زبان: `EDITIONS` در `lang.js` باید با `scripts/lang_pages.json` هماهنگ بماند.
- گوگل: صفحه‌های `OPEN_PAGES` (`scripts/i18n/hl.py`) در همه‌ی زبان‌ها index، hreflang و sitemap دارند؛ بقیه‌ی صفحه‌های هشت زبان مثل قبل noindex می‌مانند.

### 2026-12-27 · Economy & markets · year-end crypto analysis (management request in chat)
- گزارش دوزبانه `crypto-year-end-analysis-2026` (متن و قالب تأییدشده مدیر در چت): قیمت‌ها از Revolut X، PCE، ETF، Glassnode، سه سناریو تا ۳۱ دسامبر و اعلام بررسی هفتگی از دوشنبه ۴ ژانویه. عکس Satheesh Sankaran (ویکی‌انبار، CC BY 2.0). PDF و پست تلگرام.
- Content only. No changes to templates, scripts or workflows.

### 2026-12-27 · Science & technology · Iranian farm robot and spot spraying (news desk)
- گزارش دوزبانه `iran-farm-robot-spot-spraying-pesticide` از میز خبر (ورودی: متن کوتاه و یادداشت مدیر): خبر ربات خودران کشاورزی ایرانی با «دقت ۹۸ درصد» فقط در حد تیتر پنج رسانه نقل شده، چون متن هیچ‌کدام از محیط میز باز نشد؛ درصد صرفه‌جویی سم، نام اعضای تیم و پیوند با ربوکاپ که فقط در یادداشت کارت بود و در منبعی دیده نشد، در متن نیامده است. بدنه گزارش: سازوکار سمپاشی نقطه‌ای، آمار ۲۰۲۳ فائو (۳٫۷۳ میلیون تن، ۲٫۴۰ کیلوگرم در هکتار)، آزمایش سویا در دانشگاه آرکانزاس (۴۳ تا ۵۹ درصد)، نیشکر (۳۵ درصد)، ادعای جان دیر، و اینکه عدد دقت را چطور بخوانیم؛ سرانه محاسبه دیتومان. برای ایران و همسایگان عدد مصرف در هکتار دیده نشد و نیامد. عکس مرتبط (پله سوم) از ویکی‌انبار با روش fetch-assets: `Autonomous compact tractors in a Texas vineyard, Nov 2012.jpg`، ASIrobots، CC BY-SA 3.0، برش‌خورده، با برچسب «عکس مرتبط؛ خودِ ربات ایرانی نیست» (اصل در `assets/brand-src/photos/desk-agri-c.0.jpg`؛ نامزدهای دیگر و خط‌های fetch میز پاک شد). مربع شبکه‌ها با نشان D، PDF و کارت فهرست؛ پست تلگرام جدا و پس از زنده شدن صفحه.
- Content only. No changes to templates, scripts or workflows.

### 2026-12-27 · Science & technology · video games and cognition (news desk)
- گزارش دوزبانه `video-games-cognition-brain-boost-research` از میز خبر (ورودی: دو اسکرین‌شات از پست اینستاگرام واشنگتن پست): مقاله ریچارد سیما (دسامبر ۲۰۲۵، خوانده‌شده از بازنشر اسپوکسمن ریویو) درباره اثر بازی‌های اکشن و راهبردی بر توجه، یادگیری و پیری مغز، هشدارهای خود پژوهشگران، مرور ۲۰۲۳ در PLOS ONE (۶۳ پژوهش، اندازه اثر ۰٫۲۵)، عددهای ۲۰۲۶ نیوزو به نقل از یک رسانه و پیمایش ۱۴۰۲ بنیاد ملی بازی‌های رایانه‌ای به نقل از خبرگزاری صداوسیما؛ سرانه‌ها محاسبه دیتومان. مقاله‌های علمی اصلی جداگانه باز نشده و همین در یادداشت صفحه آمده است. تصویر رسانه دیگر استفاده نشد؛ عکس آرشیوی از ویکی‌انبار با روش fetch-assets: `Hands holding video game controller (50811892858).jpg`، Vu Hoang، CC BY 2.0، برش‌خورده (اصل در `assets/brand-src/photos/desk-games-b.0.jpg`؛ نامزدهای دیگر و خط‌های fetch میز پاک شد). مربع شبکه‌ها با نشان D، PDF و کارت فهرست؛ پست تلگرام جدا و پس از زنده شدن صفحه.
- Content only. No changes to templates, scripts or workflows.

### 2026-12-27 · Lights on · Iranian bone graft powder, Ideh Zist Farmed (news desk)
- گزارش دوزبانه `iran-bone-graft-xenograft-ideh-zist-farmed` از میز خبر: پودر استخوان و غشای زنوگرفت گاوی یک شرکت دانش‌بنیان (ایسنا به نقل از اندیشه معاصر، ۲۹ آذر ۱۴۰۵، و خبرگزاری صداوسیما)؛ نام شرکت در متن خبرگزاری‌ها نیست و از تطبیق مشخصات محصول با صفحه یک فروشنده به دست آمده و همین در متن گفته شده است. نام «استیکی بون» در هیچ منبعی برای این شرکت نبود و فقط به‌عنوان نام عمومی یک روش توضیح داده شد. بازار جهانی از دو مؤسسه پژوهش بازار (برآورد). پرونده تازه شرکت در بانک شرکت‌ها: `data/companies/ideh-zist-farmed.json` و صفحه `ideh-zist-farmed` (فارسی و انگلیسی)، با لینک دوطرفه؛ فهرست `companies.html` دست نخورد و در اجرای بعدی سازنده شرکت‌ها به‌روز می‌شود. عکس مرتبط از ویکی‌انبار با روش fetch-assets: `Dr.Ihab Hanna teaching in a dental implants live surgeries Course.jpg`، RWC Implant Study Club، CC0، برش‌خورده، با برچسب «عکس مرتبط؛ خودِ محصول این شرکت نیست» (اصل در `assets/brand-src/photos/desk-bone-b.3.jpg`). مربع شبکه‌ها با نشان D، PDF و کارت فهرست؛ پست تلگرام جدا و پس از زنده شدن صفحه.
- Content only. No changes to templates, scripts or workflows.

### CL-2026-12-27-02 — ربات قیمت، ربات صفحه‌ی اول و لوگوی تازه روی بنر کتاب‌ها
- نوع: پایداری ربات‌ها و لوگو (دستور مدیر، ۲۶ و ۲۷ دسامبر ۲۰۲۶: «همه رو انجام بدیم»؛ «لوگوی فارسی … الان جدید مناسبه، روی همه جا باید عوض شه»؛ استثنای FREEZE).
- `daily-report.yml`: ذخیره‌ی گزارش و ثبت پاسخ تلگرام تا شش بار تکرار می‌شود. ۲۶ دسامبر گزارش شب به‌خاطر یک push ردشده به تلگرام نرفت.
- `home.yml`: فایل‌هایی که سازنده دست می‌زند ولی مال صفحه‌ی اول نیست دیگر جلوی rebase را نمی‌گیرد (`--autostash`)؛ ۲۶ دسامبر هفت اجرا با «You have unstaged changes» خطا داد. نام آن فایل‌ها در لاگ چاپ می‌شود.
- `scripts/books/logo_stamp.py` (تازه) و `publish.py`: بنرهایی که پیش از لوگوی نهایی ساخته شده‌اند، درست پیش از ارسال هر کتاب نوار بالایشان با لوگوی تازه عوض می‌شود؛ بقیه‌ی بنر پیکسل به پیکسل همان است. همه‌ی بنرها یک‌جا عوض نشد تا مخزن بی‌دلیل سنگین نشود. نوار آماده: `brand/book-top.png`.
- زمان پست کتاب (تسک زمان‌بندی‌شده): شروع ۰۷:۴۰ و ۲۱:۴۰ تهران، ارسال ۰۸:۰۳ و ۲۲:۰۳ (تأیید مدیر، ۲۷ دسامبر).
- آزموده نشد: اجرای واقعی حلقه‌ی تکرار هنگام برخورد دو push.
- بازگشت: revert همین کامیت.
- وضعیت بازبینی: approved (مدیر)

### CL-2026-12-25-05 — برچسب‌های پنهان در صفحه‌های فارسی
- نوع: رفع ایراد نمایش (دستور مدیر، ۲۵ دسامبر ۲۰۲۶، ۰۹:۵۸ لیسبون: «ایراد برچسب‌ها را امشب منتشر نکن: فقط روی شاخه‌ی جدا آماده و آزمایش کن و قبل از ادغام، تعداد دقیق صفحه‌ها و یک عکس قبل و بعد نشانم بده.»؛ استثنای FREEZE) · شاخه: `claude/section-tags-visible-2026-12-25`. منتشر شد ۲۷ دسامبر ۲۰۲۶ با همان اصلاح روی نسخه‌ی روز main.
- ایراد: پایین صفحه‌های فارسی، برچسبی که به یک بخش سایت لینک دارد («خلاصه کتاب»، «هنر و فرهنگ»، «سلامت و پزشکی») اگر پیش از یک برچسب دیگر بیاید دیده نمی‌شود. لینک در خود صفحه هست؛ فقط خواننده آن را نمی‌بیند.
- علت: تابع `pairs()` در `lang.js` عنصرِ بی‌زبانِ پیش از یک عنصر فارسی را نیمه‌ی انگلیسی آن می‌گیرد و پنهان می‌کند. این برچسب‌ها هر دو زبان را در خودشان دارند و نیمه‌ی چیزی نیستند. همین شرط در `scripts/fa_only.py` از قبل درست بود.
- اصلاح: یک شرط در `lang.js`؛ عنصری که خودش `.i-fa` و `.i-en` دارد نیمه‌ی انگلیسی به حساب نمی‌آید. هیچ صفحه‌ای، قالبی یا رنگی عوض نمی‌شود و ساخت دوباره لازم نیست.
- شمارش در مرورگر، نه حدس: هر ۳٬۰۴۵ صفحه‌ای که `lang.js` دارد با نسخه‌ی قدیم و تازه باز شد. ۴۴۲ صفحه‌ی فارسیِ منتشرشده (از ۶۶۵ صفحه‌ی برچسب‌دار) برچسب پنهان دارند: ۳۳۷ خلاصه‌ی کتاب، ۹۰ گزارش و ۱۵ درس؛ روی هم ۴۶۷ برچسب. بعد از اصلاح: صفر.
- همین شرط ۶۸ صفحه‌ی دیگر را هم درست می‌کند (۲ تا مشترک؛ جمع ۵۰۸): نوع منبع کنار عددها در ۴۷ پرونده‌ی شرکت («آمار رسمی»، «گزارش رسانه»)، لینک «تماس» در پانویس ۱۷ صفحه‌ی راهنما، نام میز و ویراستار در ۴ گزارش، و «صادرکننده/گیرنده» در راهنمای چک صیادی.
- آزمون: در هیچ صفحه‌ای متن دیگری کم یا زیاد نشد (`learn-earn` که پرسش‌هایش هر بار اتفاقی است با پرسش‌های یکسان سنجیده شد)؛ صفحه‌های زبان‌های دیگر بی تغییر. ۵۰۸ صفحه‌ی اثرپذیر در عرض ۳۲۰، ۳۹۰، ۷۶۸ و ۱۴۴۰: خطای اسکریپت و اسکرول افقی تازه صفر.
- آزمون رسمی 51773206414: introduced_browser، visual، seo_new، core_seo، changed_page_errors، drift_new و lost_edits همه صفر؛ تنها یافته همان ۱۸ ردیف قدیمی search. «failure» آن فقط به همین دلیل است.
- بازگشت: revert همین یک کامیت.
- وضعیت بازبینی: approved (مدیر، ۲۷ دسامبر ۲۰۲۶، ۱۳:۳۳: «اصلاح برچسب‌های پنهان در 508 صفحه منتشر شود. بله 100%»).

### CL-2026-12-27 — پرونده ریپل و XRP کامل شد (Claude، دستور مدیریت)
- صفحه what-is-xrp-ripple-escrow-2027 (همان نشانی): تاریخچه، آزمایش ۳۶۵ میلی‌ثانیه، مرور ۲۰۲۶، ارزش‌گذاری و سه سناریوی ۲۰۲۷، عکس تازه (susi-paku / Pakutaso)، PDF و پست تلگرام.

### 2026-12-27 · Economy & markets · women in management, world and Iran (management request in chat)
- گزارش دوزبانه `women-in-management-iran-world-2026`: گزارش سازمان بین‌المللی کار (۳ نوامبر ۲۰۲۶)، مقایسه با کشورها، آمار ایران (لینکا، بانک جهانی، دانشجویان، دانش‌بنیان، مشارکت اقتصادی). عکس آرشیوی ویکی‌انبار (Arash.pt، CC BY-SA 4.0، برش‌خورده)، مربع شبکه‌ها با نشان D، PDF و کارت فهرست؛ پست تلگرام پس از زنده شدن صفحه.
- Content only. No changes to templates, scripts or workflows.

### 2026-12-27 · Economy & markets · Japan's megabanks in India (news desk)
- گزارش دوزبانه `japan-megabanks-india-credit-boom` از میز خبر (ورودی: اسکرین‌شات پست سی‌ان‌بی‌سی): سرمایه‌گذاری بیش از ۷ میلیارد دلاری ژاپن در هند (آوریل تا سپتامبر ۲۰۲۶)، سه معامله MUFG و شریرام فایننس (بیانیه رسمی ۸ آوریل ۲۰۲۶)، SMBC و یس بانک، میزوهو و آوندوس، رشد اعتبار هند و مفهوم سرمایه صبور؛ نُه منبع. صفحه اصلی سی‌ان‌بی‌سی از محیط میز باز نشد و متنش از بازنشر دیلی سان خوانده شد؛ سرانه محاسبه دیتومان است. عکس آرشیوی از ویکی‌انبار با روش fetch-assets: `Skyscrapers in Marunouchi, Tokyo 20190420 1.jpg`، DXR، CC BY-SA 4.0، برش‌خورده (اصل در `assets/brand-src/photos/desk-japan-india-marunouchi.3.jpg`؛ نامزدهای دیگر و خط‌های fetch میز پاک شد). مربع شبکه‌ها با نشان D، PDF و کارت فهرست؛ پست تلگرام جدا و پس از زنده شدن صفحه.
- Content only. No changes to templates, scripts or workflows.

### 2026-12-27 · Economy & markets · the CD comeback and Gen Z (news desk)
- گزارش دوزبانه `cd-sales-comeback-gen-z-physical-music` از میز خبر (ورودی: اسکرین‌شات ویدئوی سی‌ان‌بی‌سی و یادداشت مدیر): ارسال ۱۷٫۵ میلیون سی‌دی در نیمه نخست ۲۰۲۶ در آمریکا با ۴۵٫۷ درصد رشد و درآمد ۱۷۱٫۱ میلیون دلاری (گزارش نیم‌سال انجمن صنعت ضبط آمریکا)، عدد ۱۶ درصدی لومینیت به نقل از رسانه‌ها و توضیح فرق این دو، گزارش جهانی ۲۰۲۶ فدراسیون جهانی صنعت موسیقی، آمار بریتانیا و سرانه‌ها با محاسبه دیتومان؛ ده منبع. متن خبر سی‌ان‌بی‌سی باز نشد و همین در گزارش گفته شده؛ برای ایران آماری با منبع پیدا نشد و عددی نیامده است. عکس آرشیوی از ویکی‌انبار با روش fetch-assets: `CD rack.JPG`، Arbitrarily0، CC BY-SA 3.0، برش‌خورده (اصل در `assets/brand-src/photos/desk-cd-comeback-collection.0.jpg`؛ نامزدهای دیگر و خط‌های fetch میز پاک شد). مربع شبکه‌ها با نشان D، PDF و کارت فهرست؛ پست تلگرام جدا و پس از زنده شدن صفحه.
- Content only. No changes to templates, scripts or workflows.

### 2026-12-27 · News & analysis · XSTO A6 wheel-legged robot (news desk)
- گزارش دوزبانه `xsto-a6-wheel-legged-robot-balance` از میز خبر (متن از اجرای ۲۶ دسامبر، ده منبع): ربات چرخ‌پای ۵ کیلویی A6 از XSTO، عددهای سازنده، توضیح آونگ وارونه، مقایسه با Ascento و DIABLO و آمار ۲۰۲۵ فدراسیون جهانی رباتیک. تصویر: به دستور مستقیم مدیر روی کارت (۲۷ دسامبر ۲۰۲۶، ۹:۲۰)، همان تصویری که خودش پیوست کرد (225806.png، قاب ویدئوی معرفی محصول از خود سازنده، ربات روی چمن)؛ در شرح عکس سایت (فارسی و انگلیسی) و خط اعتبار تلگرام با اعتبار «تصویر: XSTO، شرکت سازنده» و لینک صفحه رسمی محصول آمده و در `data/editorial.json` ثبت شده است (مجوز آزاد ندارد و در photos.json ثبت نشد). مربع شبکه‌ها با نشان D، PDF و کارت فهرست؛ پست تلگرام جدا و پس از زنده شدن صفحه.
- Content only. No changes to templates, scripts or workflows.

### CL-2026-12-26-06 — صفحه‌ها هنگام باز شدن نمی‌پرند (انگلیسی و «تازه‌ها»)
- نوع: fix (تأیید مدیر، ۲۶ دسامبر ۲۰۲۶؛ استثنای FREEZE) · همان اصلاح شاخه‌ی `claude/upbeat-thompson-6htx4v`، روی main امروز
- `scripts/build_en_pages.py`: صفحه‌ی انگلیسیِ قفل‌شده از اول انگلیسی باز می‌شود (۲۶۰ صفحه، هر کدام یک خط).
- `scripts/skin.css` و همان دو خط در `theme.css`: جای فهرست `posts.html` و `posts.en.html` از اول نگه داشته می‌شود.
- آزمون محلی، CLS پیش ← پس، ۳۹۰/۱۴۴۰: posts 0.13/0.08 ← 0.02/0.04؛ posts.en 0.16/0.16 ← 0.02/0.00؛ companies.en 0.50/0.49 ← 0.08/0.07؛ art-works.en 0.16/0.40 ← 0.03/0.01؛ iran-unesco.en 0.60/0.28 ← 0.00.
- بازگشت: revert همین کامیت.

### CL-2026-12-26-05 — حجم سایت: فایل‌های ورودیِ سازنده‌ها از انتشار بیرون رفت (حدود ۶۴ مگابایت)
- نوع: infra (تأیید مدیر، ۲۶ دسامبر ۲۰۲۶؛ استثنای FREEZE) · فقط `_config.yml`، بیرون از بلوک‌های خودکار
- از انتشار، نه از مخزن: `data/iran/wiki/bank-media`، `data/i18n/src`، `data/i18n/work`، `brand/archive`، `brand/source` و ۴۷ فایل `editorial/*/pdf-cover.jpg` (۱٬۱۳۱ فایل). نشانی مستقیم این فایل‌ها روی ditoman.com دیگر باز نمی‌شود.
- آزمون: هیچ صفحه، اسکریپت صفحه، فید یا فهرست منتشرشده‌ای مسیر هیچ‌کدام را صدا نمی‌زند. برآورد حجم روی main پیش از انتشار: ۹۸۷ ← ۹۲۴ مگابایت.
- PR #82 دست نخورد. بازگشت: revert همین کامیت.

### 2026-12-26 · News & analysis · gene-silencing injection for Alzheimer's, first human results (news desk)
- گزارش دوزبانه `alzheimers-tau-gene-silencing-injection-trial` از میز خبر (ورودی: چهار اسکرین‌شات پست نیوزویک): داروی آزمایشی ARO-MAPT، کاهش میانگین تا ۷۳ درصدی تاو در مایع مغزی‌نخاعی داوطلبان سالم (بیانیه Arrowhead، ۱۴ اکتبر ۲۰۲۶)، آغاز درمان نخستین بیمار اروپایی (یو‌سی‌ال، ۲۱ دسامبر ۲۰۲۶)، هشدار پژوهشگران مستقل (مرکز رسانه‌ای علم بریتانیا)، عددهای سازمان جهانی بهداشت و سرانه محاسبه دیتومان؛ ده منبع. روشن نوشته شده که عدد مربوط به نشانگر زیستی است، نه بهبود بیماران، و گزارش توصیه پزشکی نیست. عکس آرشیوی از ویکی‌انبار با روش fetch-assets: `NHNN and ION.jpg`، Montano336، CC BY-SA 3.0، برش‌خورده (اصل در `assets/brand-src/photos/desk-aro-nhnn-a.1.jpg`؛ نامزدهای دیگر و خط‌های fetch میز پاک شد). مربع شبکه‌ها با نشان D، PDF و کارت فهرست؛ پست تلگرام جدا و پس از زنده شدن صفحه.
- Content only. No changes to templates, scripts or workflows.

### 2026-12-26 · علم و فناوری · سینا سیم، به‌روزرسانی فن‌بازار و پرونده سینا (news desk)
- گزارش تازه sina-surgical-simulator-training-before-operating-room (فا/انگلیسی، PDF)، بخش روز افتتاح در iran-research-tech-expo-1405، و تکمیل پرونده sina-robotics در اطلس (خلاصه، مشخصات، مسیر، منابع، لینک دوطرفه). حضور سینا در نمایشگاه تأیید نشده؛ ادعای «یک‌پنجم قیمت» به سینا نسبت داده نشد؛ عکس گزارش تازه توضیحی است (دستگاه سینا نیست).
- Content only. No changes to templates, scripts or workflows.

### 2026-12-26 · News & analysis · Maldives' new entry law and its tourism economy (news desk)
- گزارش دوزبانه `maldives-tourism-economy-entry-law-2026` از میز خبر، به دستور مستقیم مدیر روی کارت (۲۶ دسامبر ۲۰۲۶، ۱۹:۴۷): بخش خبری فقط نقل از منابع و بی‌داوری، با روایت هر دو طرف و بدون نام مقام؛ بخش اصلی اقتصادی (۲٬۲۴۶٬۵۱۶ گردشگر در ۲۰۲۵، سهم ۲۰٫۳ درصدی از تولید ناخالص داخلی و ۸۵ درصدی از درآمد ارزی به نوشته بانک جهانی، سرانه‌ها محاسبه دیتومان). خبر رسمی دفتر ریاست‌جمهوری مالدیو نامی از اسرائیل نبرده و همین در متن آمده است؛ مورد دوتابعیتی‌ها تأییدنشده علامت خورد. ۱۵ منبع. عکس آرشیوی از ویکی‌انبار با روش fetch-assets: `Male-total.jpg`، Shahee Ilyas، CC BY-SA 3.0، برش‌خورده (اصل در `assets/brand-src/photos/desk-maldives-male.1.jpg`؛ نُه نامزد دیگر و خط‌های fetch پاک شد). مربع شبکه‌ها با نشان D، PDF و کارت فهرست؛ پست تلگرام جدا و پس از زنده شدن صفحه.
- Content only. No changes to templates, scripts or workflows.

### 2026-12-26 · News & analysis · China's CE-25A all-electric plane, first piloted flight (news desk)
- گزارش دوزبانه `china-comac-ce-25a-electric-plane-first-piloted-flight` از میز خبر (متن از اجرای ۱۴:۴۵ UTC، هفت منبع). تصویر: به دستور مستقیم مدیر روی کارت (۲۶ دسامبر ۲۰۲۶، ۱۸:۳۸)، همان تصویری که خودش پیوست کرد؛ ساخته هوش مصنوعی است و در شرح عکس سایت (فارسی و انگلیسی) و خط اعتبار تلگرام با برچسب «تصویر مفهومی، ساخته هوش مصنوعی؛ عکس خودِ هواپیمای CE-25A نیست» آمده و در `data/editorial.json` با kind=illustration ثبت شده است (در photos.json ثبت نشد). جست‌وجوی ویکی‌انبار با پنج عبارت عکس آزادی از خود هواپیما نداد. مربع شبکه‌ها با نشان D، PDF و کارت فهرست؛ پست تلگرام جدا و پس از زنده شدن صفحه.
- Content only. No changes to templates, scripts or workflows.

### 2026-12-26 · Economy & markets · labour's share and profit-sharing for workers (news desk)
- گزارش دوزبانه `iran-labour-share-profit-sharing-workers` از میز خبر: سهم جبران خدمات از ارزش افزوده ایران (۳۰ درصد در ۱۳۹۴، ۲۵ درصد در ۱۴۰۲؛ فقط «به نقل از اقتصادآنلاین»، چون صفحه‌های ایرانی از محیط میز باز نشد و جدول اصلی دیده نشد)، سازمان بین‌المللی کار (۴ سپتامبر ۲۰۲۴)، فرانسه، مرکز ملی مالکیت کارکنان آمریکا و گزارش PEPPER V. نگاه اقتصادی، بدون داوری. عکس آرشیوی داده مدیر: خط آهنگری تراکتورسازی ایران، ۲۰۲۱ (Rootdm، CC BY-SA 4.0، برش‌خورده)، مربع شبکه‌ها با نشان D، PDF و کارت فهرست. انتشار با تأیید مدیر روی کارت؛ پست تلگرام جدا و پس از زنده شدن صفحه.
- Content only. No changes to templates, scripts or workflows.

### 2026-12-26 · Economy & markets · the hidden cost of alcohol (news desk, held for manager's approval)
- گزارش دوزبانه `hidden-cost-of-alcohol-economy-health` از پیش‌نویس آماده مدیر (PDF): عددهای سازمان جهانی بهداشت (۲۰۱۹)، مرور مانتای و همکاران (۲۰۲۱)، مرور گان و همکاران (۲۰۱۸)، NIAAA و پژوهش دانمارک؛ نگاه اقتصادی، بدون داوری. جمله‌هایی که منبعشان باز نشد حذف شد. عکس آرشیوی همان پیش‌نویس (Santeri Viinamäki، CC BY-SA 4.0، برش‌خورده)، مربع شبکه‌ها با نشان D، PDF و کارت فهرست. روی شاخه `desk/2026-12-26-hidden-cost-of-alcohol-economy-health` منتظر تأیید مدیر (مثال قیمتی فرضی و موضوع حساس)؛ پست تلگرام فقط پس از تأیید و زنده شدن صفحه.
- Content only. No changes to templates, scripts or workflows.

### 2026-12-26 · News desk · رتبه امنیت سایبری ۱۵ صرافی رمزارز
- صفحه iran-crypto-exchanges-security-ranking-2026 (فارسی و انگلیسی)، PDF، تصویرها، کارت در classic، لینک برگشتی از اطلس صرافی‌ها؛ تلگرام پس از بالا آمدن صفحه.
- باز: برای کیف پول من، عصر تتر، پارس‌بیت، پول‌نو، صراف، ایرانی‌کارت و موربیت پرونده و لوگو در سایت نیست.
- Content only. No changes to templates, scripts or workflows.


### 2026-12-26 · Economy & markets · independence behind closed doors: leaving the parental home (news desk)
- گزارش دوزبانه `youth-independence-leaving-parental-home-iran` از پیش‌نویس آماده مدیر (PDF): سن ترک خانه والدین در اروپا (یورواستات ۲۰۲۵)، شواهد ایران (داده ۱۹۸۴ تا ۲۰۱۶)، بیکاری جوانان بهار ۱۴۰۵ و سهم مسکن از خرج خانوار شهری ۱۴۰۴؛ عددهایی که منبعشان باز نشد حذف شد. عکس آرشیوی همان پیش‌نویس: ساختمان‌های تهران، ۲۰۰۸ (Farzaaaad2000، CC BY-SA 3.0، برش‌خورده)، مربع شبکه‌ها با نشان D، PDF و کارت فهرست. پست تلگرام جدا و پس از زنده شدن صفحه.
- Content only. No changes to templates, scripts or workflows.

### 2026-12-26 · Lights On · two Iranian physicists in the top 100 women scientists list (news desk)
- گزارش دوزبانه `iran-women-physicists-top-100-ad-index-2027` از میز خبر: مریم زینلی (صنعتی شریف) و عبیده جعفری (صنعتی اصفهان) در فهرست ۱۰۰ زن دانشمند برتر AD Scientific Index نسخه ۲۰۲۷؛ عددها با چهار منبع سنجیده شد و روش رتبه‌بندی (شاخص اچ) توضیح داده شد. عکس واقعی آشکارساز CMS که مدیر روی کارت گذاشت (فقط برش و تغییر اندازه؛ نام عکاس و مجوز روی کارت نیامده و از مدیر خواسته شد)، مربع شبکه‌ها با نشان D، PDF و کارت فهرست. پست تلگرام جدا و پس از زنده شدن صفحه.
- Content only. No changes to templates, scripts or workflows.

### 2026-12-26 · News desk · five reports with real photos supplied by management
- پنج گزارش دوزبانه از میز خبر، هر کدام با عکس واقعی که مدیر روی کارت گذاشته بود (فقط برش و تغییر اندازه)، PDF، مربع شبکه‌ها با نشان D و کارت فهرست: `china-belt-road-private-firms-ecrl` (پل راه‌آهن ساحل شرقی مالزی، angys، CC BY-SA 4.0)، `liqvan-cheese-ripening-caves` (روستای لیقوان، Mr.farshbaf، CC BY-SA 4.0)، `frankincense-supply-traceability` (درخت کندر در وادی دوکه، Krzysztof Ziarnek, Kenraiz، CC BY-SA 4.0)، `unusual-buildings-converted-into-homes` (برج مراقبت فِرن، عکس آرشیوی، Peter Moore، CC BY-SA 2.0)، `iran-budget-1406-salary-rise-tax-exemption` (ساختمان مجلس، عکس آرشیوی، Ataramesh، CC BY-SA 4.0؛ فقط بُعد اقتصادی، بدون نام مقام و بدون داوری، طبق تأیید مدیر).
- ثبت در `data/editorial.json`، `data/photos.json`، `data/tags-assigned.json`، `pdf/index.json` و `sitemap.xml` (ده خط تازه، دستی). `search-index.json` و صفحه اول را workflowهای خود سایت می‌سازند. پست تلگرام هر گزارش جدا و پس از زنده شدن صفحه.
- Content only. No changes to templates, scripts or workflows.

### 2026-12-26 · Learn · Irving Kahn and the margin of safety (news desk)
- گزارش دوزبانه `irving-kahn-86-years-margin-of-safety` از میز خبر: زندگی کاری ایروینگ کان (۱۹۰۵ تا ۲۰۱۵)، معامله ۳۰۰ دلاری ژوئن ۱۹۲۹، شاگردی بنجامین گراهام، حاشیه امنیت و درس‌های آن؛ با بلومبرگ، وال‌استریت ژورنال، فوروارد و ویکی‌پدیا سنجیده شد. فقط بُعد اقتصادی و آموزنده. عکس آرشیوی داده مدیر: جمعیت مقابل بورس نیویورک، ۱۹۲۹ (کتابخانه کنگره آمریکا، بدون محدودیت شناخته‌شده برای انتشار، برش‌خورده) به جای کارت داده قبلی؛ مربع شبکه‌ها با نشان D، PDF و کارت فهرست. انتشار با تأیید مدیر (SMA)؛ پست تلگرام جدا و پس از زنده شدن صفحه.
- Content only. No changes to templates, scripts or workflows.

### 2026-12-26 · News & analysis · Pakistan closes Al Jazeera's Islamabad bureau (breaking, manager's order)
- گزارش دوزبانه `pakistan-al-jazeera-islamabad-bureau` (دستور مدیر، ۲۶ دسامبر ۲۰۲۶، ۰۸:۱۲ لیسبون): روایت هر دو طرف با منبع، پیشینه‌ی شبکه و نگاه رسانه‌ای، بی‌داوری. عکس آرشیوی تحریریه‌ی DR (James Cridland، CC BY 2.0) با برچسب «نه دفتر الجزیره»، PDF، کارت فهرست. پست تلگرام «خبر فوری» با عکس (طبق دستور مدیر) پس از زنده شدن صفحه.
- Content only. No changes to templates, scripts or workflows.

### CL-2026-12-26-04 — نقش فرش ایرانی در سه جای سایت
- نوع: ظاهر (دستور مدیر، ۲۵ دسامبر ۲۰۲۶، ۱۴:۲۹ لیسبون؛ پس از دیدن پیش‌نمایش، ۲۶ دسامبر ۱۱:۱۷: «آره اوکی، مورد قبوله، برای شروع خوبه»؛ استثنای FREEZE). شاخه: `claude/carpet-motifs-2026-12-26`.
- نوار حاشیه‌ی فرش بالای پابرگ همه‌ی صفحه‌ها؛ دو نوار بالا و پایین «ایران را با داده بشناسیم» در صفحه‌ی اول؛ فرش پشت عنوان صفحه‌ی هنر، فرهنگ و میراث.
- فقط `theme.css` (بلوک carpet:start تا carpet:end) و دو عکس `img/carpet-band.webp` و `img/carpet-field.webp`. هیچ متن، پیوند یا صفحه‌ای عوض نشد. منبع: فرش اردبیل، مالکیت عمومی (`data/iran/visual.json`).
- آزمون: ۱۴ صفحه‌ی نمونه در کروم، فایرفاکس و سافاری، رایانه و گوشی، ۸۴ بررسی بدون مشکل. آزمون رسمی کامل اجرا نشد (سقف ۱۱۰ دقیقه، مانند CL-2026-12-25-09).
- بازگشت: حذف همان بلوک از `theme.css`.
- وضعیت بازبینی: approved (مدیر، ۲۶ دسامبر ۲۰۲۶)

### CL-2026-12-26-03 — لوگوی فارسی نهایی
- نوع: لوگو (دستور صریح مدیر، ۲۶ دسامبر ۲۰۲۶، ۰۸:۲۸ لیسبون: «این لوگوی اصلی دیتومن بشه، نهایی بشه، توی همه چی»؛ استثنای FREEZE).
- حلقه کامل است و با خط هم‌ضخامت به «ت» و «و» وصل می‌شود؛ شکاف دور حلقه حذف شد. لوگوی انگلیسی و نشان D تغییر نکرد.
- فایل‌ها: `brand/source/fa-v3-final-white.png` (تازه)، `scripts/make_brand.py`، `brand/logo|web|svg/ditoman-fa-v2-*` (نام‌ها ثابت ماند)، `geometry.json`، `sizes.json`، `theme.css` (فقط جای دیسک آسمان)، `og-site.jpg`، `og-home.jpg`، `og-image.jpg`.
- PDFها و کاورهای پیش‌تر منتشرشده عوض نشدند؛ ساخت‌های تازه لوگوی نو را می‌گیرند.
- بازگشت: revert همین کامیت.
- وضعیت بازبینی: approved (مدیر)

### CL-2026-12-26-02 — صفحه‌ی ابزارهای مالی: عکس، آیکون، جست‌وجو و مبدل زنده
- نوع: ظاهر و کاربری (دستور مدیر، ۲۵ دسامبر ۲۰۲۶، ۱۷:۱۰ تا ۲۱:۴۷ لیسبون؛ پس از دیدن پیش‌نمایش، ۲۶ دسامبر ۰۷:۳۴: «فعلا خوبه، همینا رو جمع‌بندی کن بذاریم… بذار رو وبسایت»؛ استثنای FREEZE). شاخه: `claude/tools-hub-2026-12-25`.
- فقط `tools.html` و `tools.en.html`: ۲۶ کارت با یک شیء واقعی روی زمینه‌ی مشکی، آیکون، نام و یک جمله؛ جست‌وجو، دکمه‌ی دسته‌ها و مبدل زنده از `market/latest.json`. هیچ ابزار یا پیوندی حذف نشد و صفحه‌ی خود ابزارها عوض نشد.
- فایل‌های تازه: `tools-hub.css`، `tools-hub.js`، `scripts/tool_icons.py`، `img/tools/` (حدود ۱٫۵ مگابایت، بارگذاری هنگام نیاز)، `data/tools-photos.json` (عکاس، مجوز، منبع). تغییر: `scripts/build_tools.py`.
- عکس‌ها از ویکی‌مدیا کامنز با مجوز آزاد، پرچم‌ها از flag-icons (MIT)؛ نام عکاس‌ها پایین صفحه. رنگ قلک به فیروزه‌ای عوض شده و همان‌جا نوشته شده است.
- آزمون: ساخت با گام‌های خود سایت (51858457327)، کروم، فایرفاکس و سافاری در رایانه، تبلت و گوشی. آزمون رسمی کامل اجرا نشد (سقف ۱۱۰ دقیقه، مانند CL-2026-12-25-09).
- بازگشت: revert همین کار.
- وضعیت بازبینی: approved (مدیر، ۲۶ دسامبر ۲۰۲۶)

### CL-2026-12-26-01 — ایران نویگیتر: عکس پشت هر شاخص و نام استان‌ها روی نقشه
- نوع: ظاهر و خوانایی (دستور مدیر، ۲۵ دسامبر ۲۰۲۶، ۲۱:۵۲ لیسبون؛ پس از دیدن پیش‌نمایش، ۲۶ دسامبر ۰۷:۳۴: «فعلا خوبه، همینا رو جمع‌بندی کن بذاریم… بذار رو وبسایت»؛ استثنای FREEZE). شاخه: `claude/iran-glance-map-2026-12-25`.
- «ایران در یک نگاه»: هر ده کارت عکس خودش را دارد، عدد و منبع زیر عکس؛ هیچ عدد، منبع یا پیوندی عوض نشد. نام عکاس، مجوز و منبع زیر هر کارت و در `data/iran/navigator.json`.
- نقشه‌ی استان‌ها (فارسی و انگلیسی): نام هر ۳۱ استان روی نقشه؛ استان‌های کوچک با خط راهنما. جای نام‌ها در `scripts/iran_provinces.py` (NAMES).
- `scripts/build_front.py`: برچسب تازه‌ی «موضوعی» برای عکس‌های `subject`؛ نبودش ساخت کامل سایت را متوقف می‌کرد.
- آزمون: ده زبان در کروم، فایرفاکس و سافاری، رایانه، تبلت و گوشی؛ ۳۱ نام با کلیک روی استان سنجیده شد. آزمون رسمی کامل اجرا نشد (سقف ۱۱۰ دقیقه، مانند CL-2026-12-25-09).
- بازگشت: revert همین کار.
- وضعیت بازبینی: approved (مدیر، ۲۶ دسامبر ۲۰۲۶)

### CL-2026-12-25-12 — بنر ۳۴ کتاب قدیمی و «کتاب امروز» صفحه اول
- نوع: design / fix (دستور صریح مدیر SMA، ۲۴ دسامبر ۲۰۲۶؛ استثنای FREEZE، فقط همین محدوده) · شاخه: `claude/beautiful-euler-4zipa2`
- `scripts/books/cover_v2.py`: اگر عنوان بیشتر از دو خط شود یا متن زیرش به پانویس برسد، فونت عنوان از ۱۳۰ پنج‌تا پنج‌تا کم می‌شود (کف ۹۰). بقیه‌ی قالب همان است. آزمون: ۴۰ بنر از ۳۲۷ بنر فعلی با کد قدیم و تازه، پیکسل به پیکسل یکی.
- `social/<slug>/` برای ۳۴ کتاب دارای `meta.json`: `post.png`، `post.webp`، `card.webp`، `thumb.webp` با `--no-en` دوباره ساخته شد (۱۶۰۰×۹۰۰). صفحه‌ها، متن، تاریخ، عکس‌های انگلیسی و `telegram/` دست نخوردند؛ پستی فرستاده نمی‌شود.
- `scripts/build_front.py`: «کتاب امروز» کتابی است با تازه‌ترین `posted_at` در `data/books/state.json`، با عنوان و عکس از `search-index.json`؛ اگر پیدا نشود مثل قبل. چیدمان عوض نشد. `index.html` را `home.yml` پس از ادغام می‌سازد (در این شاخه نیست).
- آزمون: صفحه‌ی اول فارسی و انگلیسی در ۳۹۰ و ۱۴۴۰، بی سرریز افقی و بی خطای کنسول (درخواست‌های بیرونی در آزمون بسته بود).
- باز: `book-absent-superpower`، `book-stop-letting-everything-affect-you`، `book-cryptocurrency-all-in-one-for-dummies` فایل `meta.json` ندارند و دست نخوردند.
- بازگشت: revert همین کامیت.
- وضعیت بازبینی: approved (مدیر: «بله، امشب در بازه‌ی ۲۲ تا ۶ ادغام کن. سه کتاب باقی‌مانده بماند برای بعد»)؛ ادغام ۲۵ دسامبر ۲۰۲۶ UTC

### CL-2026-12-25-11 — عنوان انگلیسی دو کارت آرشیو
- نوع: رفع خطا · کارت `nin-national-information-network-2026` و `starlink-mobile-future-of-wireless` در `classic.html` و `classic.en.html`.
- اثر خطا: این دو کارت فقط عنوان فارسی داشتند؛ در آرشیو انگلیسی متن فارسی دیده می‌شد و دو صفحه در میز «علم و فناوری» نبودند. عنوان و توضیح انگلیسی از خود دو صفحه آمده است.
- بازگشت: revert همین کامیت.
- وضعیت بازبینی: approved (مدیر، ۲۵ دسامبر ۲۰۲۶، ۲۲:۳۳ لیسبون: «بله لطفا هر اصلاحی لازمه انجام بده که درست‌تر شه سایت.»)

### CL-2026-12-25-10 — کارت «صنعت ساعت» در آرشیو بسته شد
- نوع: رفع خطا · `classic.html` و `classic.en.html`، دو خط پایانی کارت `iran-watch-industry-trade-2026` که در ادغام همان گزارش افتاده بود.
- اثر خطا: کارت بعدی، `iran-top-500-companies`، خوانده نمی‌شد و آن صفحه در میز «اقتصاد و بازار» و منابع تصاویر نبود.
- آزمون: هر ۲۶۰ کارت هر دو فایل بسته است؛ پس از ساخت، هر دو صفحه‌ی مرجع در `markets.html` و `photo-credits.html` هستند.
- بازگشت: revert همین کامیت.
- وضعیت بازبینی: approved (مدیر، ۲۵ دسامبر ۲۰۲۶، ۲۲:۳۳ لیسبون: «بله لطفا هر اصلاحی لازمه انجام بده که درست‌تر شه سایت.»)

### CL-2026-12-25-01 — بسته‌ی مرجع: ده پرونده‌ی شرکت از نو، رتبه‌ی ۴۰ شرکت، فهرست ۵۰۰ شرکت و کد بانک‌ها
- نوع: محتوا (درخواست مدیر، ۲۴ دسامبر ۲۰۲۶، ۲۳:۰۶ و ۲۳:۱۲ لیسبون: محتوای مرجع ماندگار) · شاخه: `claude/reference-pack-2026-12-25`. **منتشر شد:** ۲۵ دسامبر ۲۰۲۶، ساعت ۲۲:۰۰ لیسبون، با یک کامیت و یک push؛ شاخه‌ی پشتیبان: `backup-2026-12-25-reference-pack`.
- چرا: در ۲۸ روز تا ۲۲ دسامبر، پرونده‌ی شرکت‌ها ۶۸۷ نمایش از ۲٬۰۰۸ نمایش سایت در گوگل را داشت و ۲ کلیک؛ متن بیشترشان خیلی کوتاه بود.
- ده پرونده با منبع هر رقم، فارسی و انگلیسی: دیوار، اسنپ، دیجی‌کالا، کافه‌بازار، ایتا، صباایده، آپارات، مبین‌نت، همکاران سیستم و ایران‌خودرو (متن فارسی هر کدام حدود ۳ تا ۶ برابر شد).
- بررسی دوم منبع‌ها پیش از انتشار (۲۵ دسامبر): دو نام مدیرعامل کهنه بود و اصلاح شد (مبین‌نت: رضا خلیلی؛ کافه‌بازار: منوچهر صدری). رقم‌های تازه‌تر اضافه شد: درآمد و سود گروه دیجی‌کالا از صورت مالی، تولید هشت‌ماهه‌ی ایران‌خودرو، بررسی دوم کاربران ایتا که با آمار رسمی فرق دارد، و تاریخ درست آغاز آپارات شورتس.
- چهل پرونده‌ی دیگر: رتبه در ۵۰۰ شرکت برتر (سال مالی ۱۴۰۳ و سال قبل) و، جز بانک‌ها، فروش سال و رشد آن. از `data/iran/imi/imi500_1403.json` و `imi500_1402.json`. تاریخ «آخرین بررسی» این چهل پرونده عوض نشد، چون بقیه‌ی متنشان دوباره بررسی نشده است.
- پرونده‌ی ۲۹ بانک و مؤسسه: شش رقم اول کارت و کد شبای همان بانک، از فهرست‌های متن‌باز (برای توسعه تعاون و ایران و ونزوئلا از فهرست‌های منتشرشده).
- لینک داخلی: ۴۴ پرونده به فهرست ۵۰۰ شرکت و ۲۹ پرونده به جدول کد بانک‌ها، از بخش «گروه و پرونده‌های مرتبط»؛ پس دو صفحه‌ی تازه بی‌لینک نمی‌مانند.
- صفحه‌ی تازه `iran-top-500-companies`: هر ۵۰۰ شرکت با فروش، رشد، صنعت و لینک ۴۴ پرونده. دسته‌بندی صنعت و نام انگلیسی ۲۱۳ شرکت کار دیتومان است، نه سازمان مدیریت صنعتی.
- صفحه‌ی تازه `iran-bank-card-sheba-codes`: شش رقم اول کارت و کد شبای ۲۹ بانک و ۷ نام ادغام‌شده، از تطبیق پنج فهرست متن‌باز. فهرست رسمی بانک مرکزی باز نشد و صفحه هم همین را می‌گوید.
- «پرسش‌های متداول» ده پرونده‌ی اول از نو نوشته شد و حالا در کلید `faq` همان فایل داده است؛ متن قبلی رقم‌های کهنه داشت (ایران‌خودرو ۲۰۲۳، همکاران سیستم ۵۳ هزار مشتری).
- **هشدار برای انتشار:** `scripts/build_companies.py` را برای این کار اجرا نکنید. بخش «پرسش‌های متداول» ۱۲۸ پرونده از کامیت `786aa70a` (۱۳ دسامبر) مستقیم در HTML است و در هیچ فایل داده‌ای نیست؛ آن سازنده همه را پاک می‌کند. به جایش `python3 coordination/release/reference_pack.py` فقط ۶۷ پرونده و دو صفحه‌ی همین بسته را می‌سازد و آن بخش را نگه می‌دارد (آزموده شد: هیچ متنی از ۵۷ پرونده‌ی دیگر کم نشد).
- آزمون محلی: ۵۰ پرونده و دو صفحه‌ی تازه در عرض ۳۹۰ و ۱۴۴۰ بی اسکرول افقی و بی خطای جاوااسکریپت. زنجیره‌ی `scripts/preflight/build.sh` یک بار کامل اجرا شد: نقشه‌ی سایت و نمایه‌پذیری بی هشدار تازه.
- مانند هر گزارش دیگر ثبت می‌شوند (۲۵ دسامبر): کارت هر دو صفحه در `classic.html` و `classic.en.html` (بی آن در میز «اقتصاد و بازار»، منابع تصاویر و برچسب‌ها نمی‌آمدند)، سه برچسب، عبارت‌های لینک خودکار در `data/links.json`، منبع دو عکس در `data/photos.json` و PDF هر دو صفحه. علامت منفی رشد در جدول فارسی سمت درست نشست.
- سه خطا که پیش از انتشار پیدا و رفع شد (۲۵ دسامبر): ۱) سازنده‌ی پرونده‌ها `lang.js` را در صفحه نمی‌گذارد و متن انگلیسی ۶۷ پرونده پنهان می‌ماند؛ ابزار حالا `lang_unify.fix` خود سایت را صدا می‌زند. ۲) عبارت «since 2004» در توضیح انگلیسی صباایده سه بار تکرار می‌شد. ۳) دو نام مدیرعامل کهنه بود (بالا). مقایسه‌ی خط‌به‌خط ۱۳۴ صفحه با نسخه‌ی زنده: از ۵۷ پرونده‌ای که فقط چیزی به آن‌ها اضافه شده هیچ خطی کم نشده است.
- آزمون رسمی 51742526152 و 51763400998 هر دو به سقف ۱۱۰ دقیقه خوردند و نتیجه ندادند، چون گام لینک‌ها روی سرور گیت‌هاب برای هر طرف حدود ۴۴ دقیقه طول می‌کشد؛ طرف نسخه‌ی زنده تا پایان رفت و تفاوتی نداشت. همان ابزارها بیرون از گیت‌هاب کامل اجرا شد: ۵۷۰ نما در سه عرض، خطای تازه‌ی مرورگر صفر، یافته‌ی تازه‌ی سئو صفر، تفاوت ظاهری صفر. خطای ۱ همان‌جا پیدا شد. ساخت دوباره‌ی کامل روی نسخه‌ی نهایی: از ۱۴۴ صفحه فقط یک برچسب نامرئی در `companies.en.html` عوض شد که Search upkeep خودش می‌نویسد.
- بازگشت: revert همین ادغام.
- ساخت آخر: شامگاه ۲۵ دسامبر از نو و کامل روی main تازه، پس از اصلاح منو و هفت گزارش آن روز؛ پیوند گزارش پساب در پرونده‌ی فولاد مبارکه نگه داشته شد.
- وضعیت بازبینی: approved (مدیر، ۲۵ دسامبر ۲۰۲۶): ۰۷:۳۶ لیسبون «ببین اگه کارهایی که باید بکنیم کاملا درسته و آسیب نمیزنه و زحمت دوباره نیست، موافقم انجام بده.» و ۰۹:۵۸ «انتشار بسته طبق برنامه، امشب بعد از ۲۲.» تأیید فقط برای همین بسته است؛ واژه‌نامه‌ها (CL-2026-12-25-02) و پست تلگرام را در بر نمی‌گیرد.

### CL-2026-12-25-09 — ایران نویگیتر تصویری: عکس‌های ایران و فرش اردبیل
- نوع: ظاهر و محتوا (دستور مدیر، ۲۵ دسامبر ۲۰۲۶، ۱۴:۲۹ لیسبون؛ پیش‌نمایش را ساعت ۱۵:۴۰ تأیید کرد: «همه اینا مورد تایید… انجام بده سریع»؛ استثنای FREEZE). شاخه: `claude/iran-visual-2026-12-25`.
- بالای `iran.html` پنج عکس تمام‌عرض که آرام عوض می‌شوند (خرقان، شهداد، چغازنبیل، حرم امام رضا، دماوند)، با دکمه‌ی توقف؛ سه ردیف عکس (طبیعت، هزاره‌ها، ایمان و شعر) و بخش فرش با زمینه‌ی فرش اردبیل. هیچ بخش پیشین حذف نشد؛ عنوان و شعار از متن به روی عکس رفت.
- فایل‌های تازه: `scripts/iran_visual.py`، `data/iran/visual.json` (متن‌ها، عکاس، مجوز و منبع هر عکس)، `iran-visual.css`، `iran-visual.js`، `img/iran-visual/` (حدود ۵ مگابایت)، ترجمه‌ی هشت زبان در `data/i18n/src/*-20261225-iran-visual.json`. تغییر: `scripts/iran_gateway.py`، `scripts/build_iran.py` و صفحه‌های `iran*.html`.
- عکس‌ها از ویکی‌مدیا کامنز با مجوز آزاد (CC BY، CC BY-SA، CC0 یا مالکیت عمومی)، بریده‌شده؛ نام عکاس و پیوند منبع زیر هر عکس است. تاریخ‌های باستانی از یونسکو، لوور و V&A.
- سرعت: فقط عکس اول با صفحه بارگذاری می‌شود؛ بقیه هنگام نیاز.
- آزمون: آزمون رسمی منو (51803240081) سر سقف ۱۱۰ دقیقه قطع شد و نتیجه نداد، چون `build_links` هر بار ۴۳ دقیقه می‌گیرد. به جایش همان بررسی‌ها بدون این گام در هر دو سو اجرا شد (51817003418): سئو، drift و خطای صفحه صفر؛ ۳۰ یافته‌ی تازه‌ی مرورگر همه یک چیز بود (چهار عکس منتظر، نشانی خالی داشتند) و پس از آن اصلاح شد؛ ۱۸ خطای قدیمی search؛ سه مورد iran.html در main هم هست. آزمون کروم، فایرفاکس و سافاری (رایانه، آیفون، آی‌پد، اندروید): ۹۵ از ۹۶، و مورد آخر (واژه‌ی بلند آلمانی در صفحه‌ی ۳۲۰) قدیمی بود و درست شد.
- بازگشت: revert همین کار و یک اجرای «Search upkeep».
- وضعیت بازبینی: approved (مدیر، ۲۵ دسامبر ۲۰۲۶)

### CL-2026-12-25-08 — منو از سمت دکمه‌ی خودش باز می‌شود و سرتیترهایش زرد شد
- نوع: رفع اشکال و خوانایی (دستور صریح مدیر، ۲۵ دسامبر ۲۰۲۶، ۱۴:۲۹ و ۱۴:۳۰ لیسبون: «این باید اصلاح شه» و «حتما تو همه جا اعمال کن»؛ استثنای FREEZE). شاخه: `claude/menu-side-2026-12-25`.
- پیش‌تر کشوی منو در سمت مخالف دکمه باز می‌شد. حالا در رایانه و تبلت درست زیر دکمه و در موبایل از همان سمت و زیر نوار مشکی باز می‌شود: راست در فارسی، چپ در انگلیسی. دکمه‌ی بستن همیشه دیده می‌شود. `menu.js` جای دکمه را اندازه می‌گیرد. کار آماده‌ی شاخه‌ی `claude/nifty-albattani-5yr32l` (فقط رایانه) در همین ثبت آمده است.
- سرتیتر بخش‌های منو در همه‌ی زبان‌ها: زرد، ضخیم‌تر، با خط زرد سراسری زیر هر کدام.
- فایل‌ها: `theme.css`، `menu.js` و همان CSS در `scripts/nav_v2.py`. هیچ لینک، نام یا ترتیبی در منو عوض نشد و هیچ صفحه‌ای ویرایش نشد.
- آزمون: ده صفحه‌ی فارسی و انگلیسی در عرض ۳۶۰، ۳۹۰، ۷۶۸، ۱۲۸۰ و ۱۹۲۰، بالای صفحه و پس از اسکرول: صفر ایراد. زبان‌های دیگر پنل تمام‌عرض خود را دارند و فقط رنگ سرتیترشان عوض شد.
- بازگشت: revert همین کامیت و یک اجرای «Search upkeep».
- وضعیت بازبینی: approved (مدیر، ۲۵ دسامبر ۲۰۲۶)
### CL-2026-12-25-07 — تالار بورس: پایان معاملات از ۸ دی ۱۴۰۵ ساعت ۱۳:۰۰ است
- نوع: درستی داده (پیشنهاد Claude، ۲۴ دسامبر ۲۰۲۶، ۲۳:۱۴ لیسبون؛ استثنای FREEZE با تأیید صریح مدیر) · شاخه: `claude/bourse-hours-2026-12-29`
- علت: بورس تهران اعلام کرد معاملات پیوسته از سه‌شنبه ۸ دی ۱۴۰۵ (۲۹ دسامبر ۲۰۲۶) از ۹:۰۰ تا ۱۳:۰۰ است (پیش‌تر ۱۲:۳۰) و معاملات پایانی از ۱۳:۱۵ تا ۱۳:۳۰ انجام می‌شود. منبع: [اقتصاد آنلاین](https://www.eghtesadonline.com/fa/news/2181637/)، [اقتصادنیوز](https://www.eghtesadnews.com/بخش-اقتصادی-67/822200-ساعت-معاملات-بورس-تغییر-کرد).
- `scripts/bourse_hall.py` و `bourse-live.js`: ساعت پایان به تاریخ بستگی دارد (تا ۲۸ دسامبر ۱۲:۳۰، از ۲۹ دسامبر ۱۳:۰۰)، پس هر روزی می‌شود ادغامش کرد. نشان «بازار باز است» و برچسب تأخیر از همین ساعت می‌آید.
- `.github/workflows/bourse-live.yml`: گرفتن داده تا ۱۳:۴۰ تهران (پیش‌تر ۱۳:۱۰) تا قیمت پایانی از دست نرود. کارت ساعت ۱۴:۰۰ تلگرام عوض نشد.
- آزمون: شانزده حالت با ساعت ساختگی، فارسی و انگلیسی (پیش و پس از ۸ دی)؛ بی خطای جاوااسکریپت. آزمون رسمی 51706484662 (۲۵ دسامبر ۲۰۲۶): خطای تازه‌ی مرورگر، سئو و صفحه‌ی تغییرکرده صفر؛ فقط ۱۸ خطای پذیرفته‌شده‌ی search.
- بازگشت: revert همین کامیت.
- وضعیت بازبینی: approved (مدیر، ۲۵ دسامبر ۲۰۲۶، ۱۳:۵۸ لیسبون: «اگر آزمون سالم بود پیش از سه‌شنبه منتشر کن»)

### 2026-12-25 · News & analysis · Christmas Eve spacewalk and the station cooling pump (news desk)
- گزارش دوزبانه `iss-spacewalk-cooling-pump-repair` از میز خبر: راهپیمایی فضایی ۲۴ دسامبر ۲۰۲۶ برای تعویض پمپ مدار خنک‌کننده B ایستگاه فضایی بین‌المللی (۶ ساعت و ۲۰ دقیقه، دو لوله از چهار لوله جدا شد)، سازوکار مدار آمونیاک، مقایسه با تعویض‌های ۲۰۱۰ و ۲۰۱۳ و درس نگهداری. منابع: سه نوشته ناسا، اسپیس‌فلایت ناو، اسپیس‌دات‌کام. تاریخ راهپیمایی دوم طبق ناسا «زودتر از ۲۷ دسامبر نه» است. تصویر: قاب پخش زنده ناسا (مالکیت عمومی، داده مدیر)، مربع شبکه‌ها با نشان D، PDF، کارت فهرست. پست تلگرام جدا و پس از زنده شدن صفحه.
- Content only. No changes to templates, scripts or workflows.

### 2026-12-25 · Lights On · Iran's watch industry and trade (news desk, data card)
- گزارش دوزبانه `iran-watch-industry-trade-2026` از میز خبر: ۶۲ برند ساعت با مالکیت ایرانی، پنج کارخانه ساعت دیواری، برآورد صنفی کاهش واردات و مقایسه با صادرات سوئیس و همسایگان. عکس مجاز از موضوع در دسترس نبود؛ تصویر اصلی «کارت داده دیتومان» است (ساخته با `scripts/series/cover.py`) و انتشار منتظر تأیید مدیر (SMA) در میز خبر می‌ماند. پست تلگرام جدا و پس از زنده شدن صفحه.
- اصلاح داده در `data/photos.json`: نوع تصویر سه گزارش میز خبر (`subject` و `concept`) به مقدارهای شناخته‌شده سازنده صفحه اول (`real` و `related`) برگشت، چون `build_front.py` با مقدار ناشناخته متوقف می‌شد. برچسب و اعتبار عکس در خود صفحه‌ها دست نخورد.
### 2026-12-25 · News & analysis · US–China trade truce, rare earths and chips (news desk)
- گزارش دوزبانه `us-china-trade-truce-rare-earths-chips-2027` از میز خبر (پیش‌نویس مدیر): تمدید توافق تجاری آمریکا و چین تا ۱۰ ژوئیه ۲۰۲۷ (آسوشیتدپرس، یورونیوز، ایشیا تایمز)، سهم ۶۰، ۹۱ و ۹۴ درصدی چین در زنجیره خاک‌های کمیاب (آژانس بین‌المللی انرژی)، تولید و ذخایر (سازمان زمین‌شناسی آمریکا)، فروش ۷۹۱٫۷ میلیارد دلاری نیمه‌هادی، سرانه‌ها و جای ایران. فقط بُعد اقتصادی، بدون داوری. عکس آرشیوی بندر یانگشان از Bruno Corpet (ویکی‌مدیا کامنز، CC BY-SA 3.0، از عکس‌های ثبت‌شده مخزن؛ عکس پیوست مدیر ساخته هوش مصنوعی بود و استفاده نشد)، مربع شبکه‌ها با نشان D، PDF و کارت فهرست. پست تلگرام جدا و پس از زنده شدن صفحه.
- Content only. No changes to templates, scripts or workflows.

### 2026-12-25 · Lights On · Wastewater of nine towns to Mobarakeh Steel (news desk)
- گزارش دوزبانه `iran-wastewater-industrial-economy` از میز خبر (پیش‌نویس مدیر): سرمایه‌گذاری ۵۰ میلیون یورویی فولاد مبارکه در تصفیه پساب ۹ شهر و بازگشت سالانه حدود ۸٫۵ میلیون مترمکعب آب به تولید (به نقل از خبرگزاری مهر)، مصرف آب هر تن فولاد، مقایسه با انجمن جهانی فولاد، بازار تجهیزات و درس آن. عکس Hasan Majidi (ویکی‌مدیا کامنز، CC BY-SA 3.0، داده مدیر)، مربع شبکه‌ها با نشان D، PDF، کارت فهرست و پیوند دوطرفه با پرونده فولاد مبارکه. پست تلگرام جدا و پس از زنده شدن صفحه.
- Content only. No changes to templates, scripts or workflows.

### 2026-12-25 · Economy & markets · Shrinkflation and unit prices (news desk)
- گزارش دوزبانه `shrinkflation-hidden-cost-of-shopping` از میز خبر: کوچک‌سازی بسته‌ها، نمونه ۴۴ درصدی Which? در بریتانیا (۲۷ مارس ۲۰۲۶)، سهم ۲٫۹ درصدی از اداره آمار کار آمریکا، قانون فرانسه و کره جنوبی و حساب قیمت هر کیلو. عکس مفهومی SKopp (ویکی‌مدیا کامنز، CC BY-SA 3.0، داده مدیر)، مربع شبکه‌ها با نشان D، PDF و کارت فهرست. انتشار فقط پس از تأیید مدیر (SMA) در میز خبر؛ پست تلگرام جدا و پس از زنده شدن صفحه.
- Content only. No changes to templates, scripts or workflows.

### 2026-12-25 · News & analysis · Migrants and remittances in the Middle East (news desk)
- گزارش دوزبانه `migrants-remittances-mena-economy-2026` از میز خبر: یادداشت مدیر منطقه‌ای IOM در الجزیره (۱۸ دسامبر ۲۰۲۶)، ۶۳ میلیارد دلار حواله منطقه، رکورد ۴۷٫۳ میلیارد دلاری مصر، ۷۲۸٫۶ میلیارد دلار جهانی با سرانه، هزینه ارسال ۶٫۴ درصد و درس آن. عکس آرشیوی Mosbatho (ویکی‌مدیا کامنز، CC BY 4.0، داده مدیر)، مربع شبکه‌ها با نشان D، PDF و کارت فهرست. فقط بُعد اقتصادی. انتشار فقط پس از تأیید مدیر (SMA) در میز خبر؛ پست تلگرام جدا و پس از زنده شدن صفحه.
- Content only. No changes to templates, scripts or workflows.

### 2026-12-25 · Lights On · Iran's pickle industry
- گزارش دوزبانه `shirvan-pickle-industry-iran-export` (۱۲ بخش، پرسش‌های پرتکرار، ۴۱ منبع): خیار شیروان و روستای زوارم، ظرفیت چهار قطب کشور، شش قیمت بازار داخل، صادرات دو ردیف گمرکی ۲۰۰۱۱۰ و ۰۷۱۱۴۰ در WITS (۱۲٫۲ میلیون دلار در ۲۰۲۳)، مقایسه ایران و هند در عراق، حساب یک بسته ۷۰۰ گرمی، هفت ایده و نقشه ۹۰ روزه. دو نمودار دوزبانه، چهار عکس ویکی‌مدیا کامنز (CC BY-SA 3.0، CC BY-SA 4.0، CC BY 4.0)، PDF و کارت فهرست. به دستور صریح مدیر (SMA)؛ پست تلگرام جدا و پس از زنده شدن صفحه.
- Content only. No changes to templates, scripts or workflows. Photo candidates removed from assets/brand-src and assets/fetch.txt.

### 2026-12-25 · Lights On · Eleven industries, export capacity and jobs
- گزارش دوزبانه `iran-eleven-industries-export-capacity`: ۱۱ صنعت با ظرفیت رشد، مقایسه با ترکیه، پاکستان و عربستان، ارزش هر کیلو صادرات، سرانه، نردبان پنج‌پله، شغل‌ها و نمایشگاه‌ها. دو نمودار دوزبانه، عکس Maasaak (ویکی‌مدیا کامنز، CC BY-SA 4.0)، PDF، کارت فهرست و واژه‌های پیوند داخلی در `data/links.json`. به دستور صریح مدیر (SMA)؛ پست تلگرام جدا و پس از زنده شدن صفحه.
- Content only. No changes to templates, scripts or workflows.

### 2026-12-25 · Industry · Iran's eyewear industry
- گزارش مرجع دوزبانه `iran-eyewear-lens-industry` (۱۴ بخش، پرسش‌های پرتکرار): تاریخ عینک در جهان و ایران، ماده و ساخت عدسی، آمار WITS واردات ۲۰۲۱ تا ۲۰۲۵ با محاسبه سرانه و میانگین، دوازده برند، عینک هوشمند ۲۰۲۶ و فرصت‌ها؛ با چهار پرونده شرکت تازه (عادل لنز، آذین دید فراز نوین، توس اپتیک، آیبک طب)، نمودار دوزبانه، پنج تصویر ویکی‌مدیا کامنز (مالکیت عمومی، CC BY 2.0، CC BY 4.0، CC BY-SA 4.0)، PDF و کارت فهرست. به دستور صریح مدیر (SMA)؛ پست تلگرام جدا و پس از زنده شدن صفحه.
- Content only. No changes to templates, scripts or workflows. Photo candidates removed from assets/brand-src and assets/fetch.txt.

### CL-2026-12-25-06 — ابزارهای مالی، دسته‌ی دوم: ده ماشین‌حساب تازه (منتشر شد)
- نوع: feature (ادامه‌ی دستور مدیر، ۲۳ و ۲۴ دسامبر ۲۰۲۶، برای کار بیشتر روی ابزارهای مالی؛ استثنای FREEZE فقط با تأیید صریح او). شاخه: `claude/market-tools-set2`. تأیید مدیر: ۲۵ دسامبر ۲۰۲۶، ۰۹:۰۶ لیسبون («باید آپلود شه روی سایت تست بشه»)؛ ۱۲:۱۵ خواست به‌جای شب، همین امروز برود. آزمون رسمی 51708685444 بی یافته‌ی تازه (فقط ۱۸ خطای قدیمی search)؛ از مبنای آن آزمون تا این انتشار هیچ کد سایتی روی main عوض نشده است.
- چه اضافه می‌شود، هر کدام فارسی و انگلیسی: `inflation-calculator`، `payroll-calculator`، `eidi-severance-calculator`، `cheque-date-calculator`، `installment-calculator`، `gold-unit-converter`، `savings-goal-calculator`، `capital-increase-calculator`، `treasury-yield-calculator`، `remittance-calculator`. فهرست `tools.html` بیست ابزار را در پنج گروه نشان می‌دهد.
- فایل‌های تازه: `scripts/build_tools_more.py` (فرم‌ها و متن‌ها) و `data/cpi-iran.json` (شاخص قیمت مصرف‌کننده، با منبع هر عدد و روش به‌روزرسانی). `tools.js`، `tools.css`، `scripts/build_tools.py` و آزمون‌ها بزرگ‌تر شدند. در `scripts/build_front.py` فقط زیرنویس همان خانه‌ی «ابزارهای مالی» عوض می‌شود. در `data/links.json` چهارده موضوع اضافه شد تا گزارش‌هایی که از موضوع یک ابزار نام می‌برند به آن لینک بدهند. منو، قالب‌ها، `theme.css` و workflowها دست نخورده‌اند.
- عددهای رسمی و منبعشان: حداقل مزد روزانه‌ی ۱۴۰۵ ۵۵۴٬۱۸۵ تومان، مسکن ۳ میلیون، بن ۲٫۲ میلیون، تأهل ۵۰۰ هزار، سنوات ماهی ۵۰۰ هزار و اولاد سه روز مزد (مصوبه‌ی شورای عالی کار، ۲۴ اسفند ۱۴۰۴)؛ بیمه ۷ و ۲۳ درصد با سقف هفت برابر حداقل مزد؛ معافیت مالیاتی عیدی ۴۰ میلیون تومان؛ شاخص قیمت مرکز آمار ایران با پایه‌ی ۱۴۰۰ تا آبان ۱۴۰۵ (۷۹۷٫۵)؛ مثقال ۴٫۶۰۸۳ گرم و مظنه با عیار ۷۰۵؛ ارزش اسمی سهم ۱۰۰ تومان.
- نگه‌داری: هر بهار `LABOUR` و `TAX_1405` در `tools.js` و متن دو صفحه‌ی حقوق و عیدی؛ با هر گزارش تازه‌ی مرکز آمار `data/cpi-iran.json`. بقیه‌ی ابزارها عدد سالانه ندارند.
- هم‌پوشانی: مقایسه‌ی شرکت‌ها و بازده بورس در برابر دلار، طلا و تورم در دامنه‌ی Issue #68 است و اینجا ساخته نشد.
- آزمون: `node scripts/tools/test_tools.js` (۱۷۰ از ۱۷۰)؛ شاخص قیمت، تورم‌های اعلام‌شده‌ی مرکز آمار را دقیقاً بازمی‌سازد (آبان ۱۴۰۵: ۴٫۷، ۹۱ و ۸۰٫۱ درصد) و خالص دریافتی حداقل‌بگیر با جدول‌های منتشرشده یکی است. `scripts/tools/browser_check.py` روی ۱۶۸ نمایش (۲۱ صفحه، دو زبان، چهار عرض): بدون خطا، بدون اسکرول افقی.
- بازگشت: حذف شاخه؛ پس از ادغام، revert کامیت ادغام و یک اجرای «Search upkeep».
- وضعیت بازبینی: approved (مدیر، ۲۵ دسامبر ۲۰۲۶)

### 2026-12-25 · Economy & markets · The January AI bill
- گزارش دوزبانه `ai-bill-january-2027`: بازار شب کریسمس، بازده ۵ درصدی اوراق ده‌ساله آمریکا، پول نقد و خرج چهار غول فناوری در فصل سوم ۲۰۲۶ از گزارش‌های رسمی شرکت‌ها، سرانه، گزارش دسامبر BIS، درس فیبر نوری، هزینه پول در ایران، پنج پرسش و تقویم ژانویه به وقت تهران. نمودار دوزبانه، عکس ویکی‌مدیا کامنز (Aude، CC BY 4.0)، PDF و کارت فهرست. به دستور صریح مدیر (SMA)، برای ساعت ۸ تا ۹ صبح لیسبون؛ پست تلگرام جدا و پس از زنده شدن صفحه.
- Content only. No changes to templates, scripts or workflows.

### CL-2026-12-24-12 — ابزارهای مالی: ده ماشین‌حساب و صفحه‌ی «ابزارهای مالی»
- نوع: feature (دستور صریح مدیر، ۲۳ دسامبر ۲۰۲۶؛ استثنای FREEZE). شاخه: `claude/market-tools-2026-12-23`، آماده‌سازی روی main تازه: `claude/market-tools-release`. شماره‌ی این ثبت روی شاخه CL-2026-12-23-11 و در آزمون رسمی 51659997058 شماره‌ی CL-2026-12-24-07 بود؛ هر دو به کارهای دیگری رسیده بودند.
- چه اضافه شد: `tools.html` (فهرست) و ده صفحه‌ی ابزار، هر کدام با نسخه‌ی انگلیسی: `currency-converter`، `gold-calculator`، `coin-bubble-calculator`، `loan-calculator`، `deposit-calculator`، `rent-deposit-calculator`، `salary-tax-calculator`، `trade-calculator`، `number-to-words`، `import-cost-calculator`.
- فایل‌های تازه: `scripts/build_tools.py` (سازنده، مثل `build_services.py` با `build_front.shell`)، `tools.js` (محاسبه‌ها)، `tools.css` (ظاهر، فقط همین صفحه‌ها)، `scripts/tools/test_tools.js` (۸۳ آزمون عددی) و `scripts/tools/browser_check.py` (آزمون مرورگر). `theme.css`، قالب‌ها، منو و workflowها تغییر نکردند.
- تنها تغییر در فایل موجود: یک خط در `scripts/build_front.py` (`tools()`): خانه‌ی «ابزارهای مالی» در ردیف ابزار صفحه‌ی «اقتصاد و بازار». کامیت جدا دارد تا بشود جدا تأیید یا رد کرد.
- داده: نرخ‌ها در مرورگر از `market/latest.json` و `market/series/*.json` خود سایت خوانده می‌شود؛ با تغییر قیمت‌ها ساخت دوباره لازم نیست. هیچ عددی از کاربر ذخیره یا ارسال نمی‌شود. حجم افزوده حدود ۲ مگابایت (۲۲ صفحه‌ی HTML، بدون تصویر).
- عددهای قانونی و عرفی و منبعشان: مالیات بر ارزش افزوده‌ی طلا ۱۰٪ فقط روی اجرت و سود، سود فروشنده تا ۷٪ (قانون بودجه‌ی ۱۴۰۵)؛ پلکان مالیات حقوق ۱۴۰۵ (معاف تا ۴۰ میلیون تومان، سپس ۱۰، ۱۵، ۲۰، ۲۵ و ۳۰٪)؛ وزن سکه‌ی تمام ۸٫۱۳۳ گرم با عیار ۹۰۰؛ عرف تبدیل رهن و اجاره ۳۰ هزار تومان برای هر میلیون. همه‌ی نرخ‌ها در ابزار قابل تغییرند. با قانون بودجه‌ی ۱۴۰۶ باید `TAX_1405` در `tools.js` و فهرست صفحه‌ی مالیات به‌روز شود.
- هم‌پوشانی: ابزار بازده بورس در برابر دلار، طلا و تورم در دامنه‌ی Issue #68 است و اینجا ساخته نشد. «قیمت در تاریخ خرید» و «ترازوی دیتومان» که در `prices.html` هستند تکرار نشدند و از صفحه‌ی فهرست به آن‌ها لینک داده شد.
- آزمون: `node scripts/tools/test_tools.js` (۸۳ از ۸۳)؛ `scripts/tools/browser_check.py` روی ۸۸ نمایش (۱۱ صفحه، فارسی و انگلیسی، عرض ۳۲۰، ۳۹۰، ۷۶۸ و ۱۴۴۰): بدون خطای JS، بدون اسکرول افقی، عددها برابر محاسبه‌ی مستقل.
- بازبینی پیش از انتشار (۲۴ دسامبر)، روی همان صفحه‌ها: زیر نرخ‌ها در روز کاری فقط ساعت می‌آمد و روز نوشته نمی‌شد؛ اکنون روز و ساعت تهران می‌آید («۳ دی ۱۴۰۵، ساعت ۱۶:۵۹»). نیم‌سکه، ربع‌سکه و تتر از تاریخچه‌ی روزانه می‌آیند و روزشان کنارشان نوشته می‌شود. عددهای بلند روی موبایل دو تکه نمی‌شوند، کادر دوم داخل خانه‌ها برداشته شد، جدول‌ها روی موبایل کامل دیده می‌شوند و فرمول قسط وام در متن فارسی به ترتیب درست خوانده می‌شود.
- آزمون رسمی (اجرای 51327190523، ۲۳ دسامبر): خطای تازه‌ی مرورگر و سئو صفر؛ ۱۱۱ مورد `drift_new` و `lost_edits` چون صفحه‌ها به شکل خام سازنده ثبت شده بودند. اصلاح: همان ۲۲ صفحه به شکلی که زنجیره‌ی `scripts/preflight/build.sh` تحویل می‌دهد ثبت شد؛ ساخت دوباره از همین کامیت، صفر تفاوت. اجرای 51357190240 روی شاخه (۲۳ دسامبر): بدون هیچ مورد تازه. اجرای 51659997058 (۲۴ دسامبر) روی main + SEO فاز ۲ تا ۴ + همین نسخه: introduced_browser، seo_new، changed_page_errors، lost_edits، visual و core_seo همه صفر؛ شش ردیف `drift_new` فقط `prices.html` و `tmn.html` است که برای SEO پذیرفته شده؛ هیچ موردی درباره‌ی صفحه‌های ابزار نیست.
- بازگشت: revert کامیت ادغام این کار (`git revert -m 1`) و یک اجرای «Search upkeep».
- وضعیت بازبینی: approved (مدیر): ۲۳ دسامبر ۲۰۲۶ «وقتی پاک شد منتشر کن، بعد از SEO، با یک push و ساخت تازه»؛ ۲۴ دسامبر ۲۰۲۶ «منتظر ردیف بازخورد نمان؛ همین که SEO روی main نشست منتشر کن». در پنجره‌ی شبانه‌ی ۲۴ دسامبر ۲۰۲۶.

### CL-2026-12-24-12 — هیچ جای خالی در سایت نماند: هشت مورد
- نوع: ساختار و محتوا (دستور مدیر، ۲۴ دسامبر ۲۰۲۶، ۲۱:۲۷ لیسبون: «همه رو انجام بده»؛ استثنای FREEZE) · شاخه: `claude/empty-places-2026-12-24` · ظاهر سایت و نشانی صفحه‌ها عوض نشد. فهرست بررسی: سند پروژه `claude/empty-places-audit-2026-12-24.md`.
- تقویم بازار هفتگی شد (شنبه‌ها): `calendar.html` فقط رویدادهای پیش روی همان هفته را نشان می‌دهد، زیر آن پنج رویدادی که هر هفته تکرار می‌شوند (با منبع؛ ساعت تهران و لیسبون از ساعت نیویورک حساب می‌شود)، و نسخه‌های پیشین در یک فهرست بسته. پس صفحه حتی اگر یک نوبت ساخته نشود خالی نیست. `scripts/calendar/build.py`: کلید `"weekly": true` و روز رویداد اصلی (`key.date`)؛ راهنما بالای همان فایل.
- نخستین تقویم هفتگی، ۵ تا ۱۱ دی ۱۴۰۵ (`calendar/data/2026-12-26.json`)، با منبع هر رویداد. در کارت هفتگی شش رویداد به ترتیب روز و ساعت می‌آید (پیش‌تر چهار)، نام روز دیگر به کلمه‌ی بعدی نمی‌چسبد و رویداد تمام‌روز ساعت ساختگی ندارد. پست تلگرامش شنبه ۰۸:۰۰ تهران جدا فرستاده می‌شود.
- عضویت: `account.html` از منو، پانویس و منوی هشت زبان دیگر بیرون رفت و noindex شد؛ نشانی‌اش مانده است.
- راستی‌آزمایی: `fact-check.html` حالا صفحه‌ی همان میز است (`build_front.factcheck()`): یازده گزارش منتشرشده، هفت پرسش سنجیدن ادعا و دو لینک. هر گزارش تازه‌ی این میز خودش اضافه می‌شود. از `en_handwritten.json` و `static_en_skip.json` بیرون آمد.
- ایران نویگیتر: برچسب «به‌زودی» شش حوزه، فیلترهای آینده و وعده‌ی مقایسه برداشته شد؛ کادر مقایسه حالا شش گزارش منتشرشده دارد (`compare` در `data/iran/navigator.json`) و سه حوزه یک گزارش تازه گرفتند. رشته‌های تازه در `data/i18n/src/*-20261224-iran.json` برای هشت زبان.
- شاخه‌های ایران نویگیتر: ۱٬۷۴۷ ردیف «در حال تکمیل» در مشخصات شرکت‌ها دیگر چاپ نمی‌شود؛ فقط داده‌ای که داریم می‌آید (`build_iran.py`، `iran-map.js` نسخه‌ی ۶).
- راهنمای مجوزها: ده فصل نیامده حذف شد؛ هر شش شاخه به صفحه‌ی خودش در ایران نویگیتر لینک دارد.
- کتابخانه: ۳۶۲ کتاب آماده کارت دارند و همه باز می‌شوند؛ ۳۶۰ کتاب دیگر در یک فهرست بسته‌ی متنی‌اند. نشانی `books.html#book-x` آن کتاب را در فهرست باز می‌کند.
- قیمت‌ها و خودرو و مسکن: دو کاشی «به‌زودی»، دسته‌ی خالی خودروی کلاسیک و فهرست «بخش‌هایی که آماده می‌شوند» برداشته شد؛ «قوانین و تعرفه» به دو گزارش منتشرشده لینک دارد.
- پرونده‌ی شرکت‌ها (۱۷۸): بخش «هنوز تأیید نشده» از صفحه رفت و در داده‌ی `data/companies/*.json` ماند. هشدارهایی که به رقم روی صفحه مربوط بود کنار همان رقم آمد (مجوز ۱۰ صرافی، نیروی کار نیلپر و کاله، سال شروع گلرنگ، تولید کاغذ پارس، شهر کویر مقوا).
- `who-owns-the-news.html` و `account.html` (فارسی و انگلیسی): قلم سایت (به‌جای قلم پیش‌فرض مرورگر) و لبه‌ی درست؛ سرریز ۸ پیکسلی در موبایل رفع شد.
- ایراد آزمون ۵۱۶۶۱۷۸۸۲۹۸: لینک نسبی در متن منبع گزارش مسکن (`data/series/.../article-*.md`) کامل نوشته شد.
- آزمون رسمی: اجرای 51681573061 (نسخه‌ی کامل) و 51678970714: خطای تازه‌ی مرورگر، سئو و صفحه‌ی تغییرکرده صفر؛ ۳۶ ردیف `visual` در همان صفحه‌هایی که عمداً عوض شدند؛ `lost_edits` صفحه‌ی قیمت‌ها فقط لینک‌های «بخش‌های این صفحه» است که این آزمون آن‌ها را نمی‌سازد.
- وضعیت بازبینی: approved (مدیر، ۲۴ دسامبر ۲۰۲۶، ۲۱:۲۷ لیسبون)
- بازگشت: revert همین ادغام.

### CL-2026-12-24-10 — سه ایراد کوچک که بازدیدکننده را به جای خالی یا به‌هم‌ریخته می‌رساند
- نوع: رفع اشکال (مدیر، ۲۴ دسامبر ۲۰۲۶، ۲۰:۱۳ لیسبون: جای بی‌محتوا نباید در سایت بماند؛ استثنای FREEZE) · شاخه: `claude/empty-places-2026-12-24`، روی `claude/today-price-2026-12-24`. حذف «خبرهای کوتاه» کار شاخه‌ی `claude/hopeful-ramanujan-g8x74f` است (CL-2026-12-24-07) و اینجا نیست.
- `theme.css`: فیلترهای دانشنامه‌ی هنر کارت‌های بی‌ربط را پنهان نمی‌کردند (مثلاً «موسیقی و سینما» همه‌ی ۱۰ هنرمند را نشان می‌داد، نه ۳ نفر)؛ کارت‌های ویراستاران در `authors.html` بی‌قالب بود.
- `housing.html`، `scripts/build_front.py` و گزارش `iran-housing-paradox-stagflation-1405`: لینک به راهنمای املاک، که هنوز منتشر نشده، برداشته شد؛ در گزارش به `rent-or-buy-home-iran.html` می‌رود. با روشن شدن `guides_public` لینک صفحه‌ی مسکن خودش برمی‌گردد.
- آزمون: پنج فیلتر هنر و صفحه‌ی ویراستاران در ۳۹۰ و ۱۴۴۰؛ بی خطای جاوااسکریپت و بی اسکرول افقی.
- بازگشت: revert همین کامیت.
- وضعیت بازبینی: approved (مدیر، ۲۴ دسامبر ۲۰۲۶، ۲۱:۲۷ لیسبون)

### CL-2026-12-24-06 — صفحه‌های قیمت: نرخ همان روز و منبع درست؛ لینک‌های غلط «درس N» در خلاصه‌ی کتاب‌ها
- نوع: seo / درستی عدد (دستور مدیر، ۲۴ دسامبر ۲۰۲۶: قفل ظاهر می‌ماند، بهتر کردن سایت آزاد است؛ استثنای FREEZE) · شاخه: `claude/today-price-2026-12-24`، روی `claude/seo-phases-2-4-main`. پس از نشستن SEO فاز ۲ تا ۴ روی main ادغام می‌شود، نه پیش از آن. وضعیت: تأیید مدیر (۲۴ دسامبر ۲۰۲۶، ۱۸:۵۹ لیسبون).
- مشکل: TGJU قیمت پایانی هر روز را پس از بسته شدن بازار در جدول می‌گذارد. برای همین صفحه‌های «قیمت … امروز» در هر دو ساخت روزانه قیمت روز معاملاتی قبل را نشان می‌دادند (۱۹ تا ۲۴ دسامبر، هر پنج روز بازار).
- `scripts/fetch_prices.py`: بخش تازه‌ی `quotes` در `market/latest.json`؛ آخرین نرخ دارایی‌ها با ساعت خود TGJU، از همان پاسخی که از پیش گرفته می‌شد (آزمون واقعی ۲۴ دسامبر، ۲۱:۲۲ تهران: ۱۵ نرخ از ۱۶؛ دلار نیما در آن پاسخ نیست و قیمت پایانی‌اش می‌ماند). بخش‌های قبلی فایل دست نخورد. خطای آن گزارش روزانه را متوقف نمی‌کند.
- `scripts/build_price_pages.py`: تا وقتی قیمت پایانی برسد، آخرین نرخ با ساعتش بالای صفحه، در نمودار، در سطر اول جدول روزها و در پرسش اول می‌آید. روز تعطیل قیمت پایانی آخرین روز بازار می‌ماند. نرخی که بیش از ۲۵٪ با قیمت پایانی قبلی فاصله دارد خطای منبع حساب می‌شود و نمی‌آید. قیمت‌های جهانی فقط وقتی «امروز» حساب می‌شوند که با منبع دوم (نوار قیمت) کمتر از ۲٪ فاصله داشته باشند؛ ۲۴ دسامبر برنت TGJU هنوز عدد دیروز را با ساعت امروز می‌داد.
- جمله‌ی اول با تاریخ و ساعت، و جدول تازه‌ی «میانگین قیمت در هر ماه» (۱۳ ماه شمسی، از همان قیمت‌های پایانی).
- منبع چهار صفحه‌ی بیت‌کوین، اونس طلا، نقره و نفت برنت «Yahoo Finance» نوشته شده بود؛ سری آن‌ها هم از TGJU است (`source` در `market/series`). اصلاح شد.
- `price-now.js` (تازه): اگر نوار قیمت نرخ تازه‌تری گرفته باشد، فقط جعبه‌ی بالای صفحه را به‌روز می‌کند.
- `scripts/build_links.py`: قاعده‌ی «درس ۵» برای لینک میان درس‌های سایت است، ولی روی خلاصه‌ی کتاب‌ها هم اجرا می‌شد و «درس ۵» کتاب را به درس ۵ سایت (رمزارز و پس‌انداز) لینک می‌داد: ۶٬۷۹۷ لینک غلط در ۶۹۴ صفحه‌ی کتاب، و یک «۴۴٫۱٪» در kids-ai-money. اکنون فقط در خود صفحه‌های درس اجرا می‌شود. اجرای کامل شبانه‌ی Search upkeep صفحه‌ها را پاک می‌کند.
- `ticker.js`: در فارسی و انگلیسی هر قیمت نوار بالای سایت به صفحه‌ی خودش می‌رود (پیش‌تر همه به prices.html). ظاهر عوض نشد؛ هشت زبان دیگر مثل قبل.
- `data/links.json`: از متن گزارش‌ها هیچ لینکی به صفحه‌های تک‌قیمت نبود؛ ۱۶ صفحه‌ی قیمت واژه‌ی خود را گرفتند (در شبیه‌سازی حدود ۸۰ لینک).
- گزارش سکوی قطار (en): عنوان صفحه H1 نبود؛ اصلاح شد. خلاصه‌ی «مرده در آب» به کتابی لینک داده بود که هنوز صفحه ندارد (تنها لینک خراب سایت)؛ حالا به خلاصه‌ی «جعبه» (تاریخ کانتینر) می‌رود. ساخت خلاصه‌ی تازه تا ۲۸ ژانویه متوقف است (PLAN-2027-Q1).
- آزمون: `scripts/test_price_pages.py`؛ بازپخش ۶۶ نسخه‌ی واقعی `market/latest.json` از ۱۸ تا ۲۴ دسامبر (۳۶۷ بررسی، بی خطا)؛ ۳۲ صفحه در ۳۲۰، ۳۹۰، ۷۶۸ و ۱۴۴۰ بی اسکرول افقی و بی خطای JS.
- پس از ادغام: `python3 scripts/build_price_pages.py` و ثبت صفحه‌های قیمت در همان push، تا منتظر گزارش بعدی نماند.
- بازگشت: revert همین کامیت و اجرای «Daily market report» با `skip_telegram=true`.
- وضعیت بازبینی: approved (مدیر، ۲۴ دسامبر ۲۰۲۶، ۱۸:۵۹ لیسبون)

### CL-2026-12-24-05 — SEO فاز ۴: IndexNow، نقشه‌ی سایت و پیوند صفحه‌های قیمت
- نوع: seo / workflow (با دستور صریح مدیر، ۲۳ دسامبر ۲۰۲۶؛ استثنای FREEZE)
- IndexNow از پیش بود (کلید در ریشه‌ی سایت، آخرین گام `seo.yml`)، ولی صفحه‌ای را که فقط عنوان یا توضیحش عوض شده بود نمی‌فرستاد. اکنون `scripts/seo/indexnow.py` صفحه‌های تازه، ویرایش‌شده و دارای عنوان یا توضیح تازه را می‌فرستد. خطای آن هرگز انتشار را رد نمی‌کند.
- `sitemap.xml` بررسی شد (۲۴ دسامبر: ۲٬۲۳۰ نشانی)؛ هیچ صفحه‌ی noindex، نشانی گم‌شده یا canonical ناهمخوان در آن نیست و هیچ صفحه‌ی قابل ایندکس فارسی یا انگلیسی بیرون نمانده است. `lastmod` از تاریخ ویرایش محتوا می‌آید، نه از ساخت ربات.
- صفحه‌های قیمت: در `prices.html` پیوند ساده داشتند. زیر جعبه‌ی قیمت صفحه‌ی اول یک سطر پیوند متنی به نه صفحه‌ی قیمت اضافه شد؛ همان سطر در صفحه‌ی اقتصاد و بازارها هم هست (دلار، یورو، یوان، پوند، درهم، طلای ۱۸ عیار، نقره، بیت‌کوین، نفت برنت).
- بند ۳ فاز ۴ (آمار مخاطب) در CL-2026-12-23-05 و -09 انجام شده بود.
- استثناهای پیش‌آزمون، فقط برای همین push (فازهای ۲ تا ۴)، با تأیید مدیر، ۲۴ دسامبر ۲۰۲۶:
  - `account.html` در ۳۹۰ پیکسل ۸ پیکسل بیرون می‌زند (`horizontal-overflow`). همین الان روی main هم هست و در این کار دست نخورد؛ اصلاحش جداست، روی شاخه‌ی `claude/q1-phone-overflow`.
  - شش ردیف `drift_new`: `title`، `metadata` و `structured-data` در `prices.html` و `tmn.html`. عنوان تازه‌ی این دو صفحه را Search upkeep پس از push می‌سازد.
  - جز این دو و ۱۸ خطای قدیمی `search` در صفحه‌ی اول شش زبان دیگر، هیچ مورد قرمز دیگری پذیرفته نیست.
- بازگشت: revert همین کامیت و اجرای «Search upkeep».
- وضعیت بازبینی: approved (مدیر، ۲۳ دسامبر ۲۰۲۶)؛ آوردن روی main تازه با دستور مدیر، ۲۴ دسامبر ۲۰۲۶ · شاخه: `claude/seo-phases-2-4-main` (تغییر `claude/seo-fix-2026-12-23` به‌علاوه‌ی اصلاح‌های بازبینی ۲۴ دسامبر)

### CL-2026-12-24-04 — SEO فاز ۳: تاریخ خورشیدی، ساعت تهران و تغییر صفر
- نوع: build / content display (با دستور صریح مدیر، ۲۳ دسامبر ۲۰۲۶؛ استثنای FREEZE)
- تاریخ: در صفحه‌های فارسی، زمان خبرها در صفحه‌ی اول و صفحه‌های بخش‌ها، «آخرین به‌روزرسانی»، نوار قیمت، قیمت‌های لحظه‌ای و صفحه‌ی توکن با تقویم خورشیدی و ساعت تهران نشان داده می‌شود (نمونه: «۱ دی ۱۴۰۵، ۲۱:۳۴»). `datetime` و JSON-LD همان ISO است. صفحه‌های انگلیسی میلادی می‌مانند، با ساعت تهران. ساعت در هشت زبان دیگر همان است که بود.
- تغییر صفر: وقتی تغییر قیمت پس از گرد کردن ۰٫۰۰٪ است نشان تغییر نمایش داده نمی‌شود. کارت «شرکت امروز» سهمی را که به ۰٫۰۰٪ گرد می‌شود نمی‌نویسد؛ خود پرونده‌ی شرکت تغییر نکرد.
- عکس اصلی صفحه‌ی اول: بررسی شد؛ `fetchpriority="high"`، بدون `loading="lazy"` و با `width` و `height` از پیش درست بود و فقط یک عکس چنین است.
- دست‌نخورده: تاریخ رویدادهای جهان در متن گزارش‌ها و منبع‌ها.
- اصلاح پس از بازبینی (۲۴ دسامبر): نوشته‌ی «به‌روزرسانی» صفحه‌ی توکن در هشت زبان دیگر فارسی یا انگلیسی می‌شد؛ آن زبان‌ها ساعت و نوشته‌ی قبلی خود را نگه می‌دارند (`tmn.html`، `prices.html`، `ticker.js`). در `build_articles.py` و `build_guides.py` سال میلادی دیگر پشت تاریخ خورشیدی نمی‌آید.
- فایل‌ها: `scripts/build_front.py`، `scripts/build_price_pages.py`، `ticker.js`، `search.js` و اسکریپت درون `prices.html` و `tmn.html`.
- بازگشت: revert همین کامیت و اجرای «Search upkeep».
- وضعیت بازبینی: approved (مدیر، ۲۳ دسامبر ۲۰۲۶)؛ آوردن روی main تازه با دستور مدیر، ۲۴ دسامبر ۲۰۲۶ · شاخه: `claude/seo-phases-2-4-main` (تغییر `claude/seo-fix-2026-12-23` به‌علاوه‌ی اصلاح‌های بازبینی ۲۴ دسامبر)

### CL-2026-12-24-03 — SEO فاز ۲: عنوان و توضیح نتیجه‌ی جست‌وجو
- نوع: seo / build (با دستور صریح مدیر، ۲۳ دسامبر ۲۰۲۶؛ استثنای FREEZE)
- توضیح اشتباه: برق چین و آمریکا (en)، خرید یا اجاره‌ی خانه (en)، آب معدنی (en، که توضیح فارسی داشت) و فهرست شرکت‌های صنعت (fa/en) توضیح خودشان را گرفتند؛ در `scripts/meta.json`.
- عنوان: عنوان نتیجه‌ی جست‌وجو برای صفحه‌هایی که در نتایج دیده می‌شدند ولی کلیک نمی‌گرفتند (حداکثر ۶۰ نویسه) و همه‌ی عنوان‌های بلندتر از ۶۵ نویسه از نو نوشته شد. پیش: ۴۸ صفحه‌ی فارسی و ۱۱۷ صفحه‌ی انگلیسی. در ساخت آزمایشی ۲۴ دسامبر هر ۱۵۷ عنوان نشست. ۹ صفحه‌ی قابل ایندکس که پس از ۲۳ دسامبر منتشر شده‌اند هنوز عنوان بلندتر از ۶۵ نویسه دارند و در این کار نیستند.
- `scripts/seo_titles.json` و `scripts/seo_titles.py` (تازه): این عنوان‌ها فقط در آخرین گام (`build_seo.process`) در `<title>` می‌نشینند. تیتر صفحه، کارت‌ها، جست‌وجوی سایت و زبان‌های دیگر همان عنوان خود صفحه را نشان می‌دهند. اگر ویراستار عنوان صفحه را عوض کند، عنوان او می‌ماند.
- اصلاح پس از بازبینی (۲۴ دسامبر): فید و نقشه‌ی خبر گوگل عنوان خود گزارش را می‌نویسند، نه عنوان جست‌وجو؛ نام شرکت در داده‌ی ساختاریافته عوض نمی‌شود؛ دو توضیح انگلیسی دیگر وسط جمله بریده نمی‌شوند.
- آزمون تازه: `scripts/preflight/descriptions.py`. اگر دو صفحه‌ی قابل ایندکس یک توضیح داشته باشند یا توضیح صفحه‌ای مال صفحه‌ی دیگری باشد، preflight رد می‌شود. «Search upkeep» همان را فقط هشدار می‌دهد تا انتشار خبر متوقف نشود.
- نشانی، منو، طراحی، تلگرام و workflowها تغییر نکرد. در این کامیت فقط اسکریپت و داده است؛ صفحه‌ها را «Search upkeep» می‌سازد.
- بازگشت: revert همین کامیت و اجرای «Search upkeep»؛ عنوان‌های صفحه‌های مقاله که در HTML نشسته‌اند با revert کامیت ربات برمی‌گردند.
- وضعیت بازبینی: approved (مدیر، ۲۳ دسامبر ۲۰۲۶)؛ آوردن روی main تازه با دستور مدیر، ۲۴ دسامبر ۲۰۲۶ · شاخه: `claude/seo-phases-2-4-main` (تغییر `claude/seo-fix-2026-12-23` به‌علاوه‌ی اصلاح‌های بازبینی ۲۴ دسامبر)

### 2026-12-24 · Economy & life · Christmas and New Year
- گزارش دوزبانه `christmas-new-year-economy-iran-2026`: فرق ۲۴ و ۲۵ دسامبر با شب و روز سال نو، تاریخ تجاری شدن، بازارها با سرانه، فرق کشورها، کریسمس در ایران از ۴۱۰ میلادی و جشن ۱۶۰۷ جلفای اصفهان، بازار تهران و فرصت‌های ایران. نمودار تقویم (فارسی و انگلیسی)، پنج عکس واقعی از ویکی‌مدیا کامنز (Hamidreza Nikoomaram و Mohammad Berno/Avash: CC BY 4.0، Diego Delso و Dicklyon: CC BY-SA 4.0، Leonhard Lenz: CC0)، PDF و کارت تلگرام. به دستور صریح مدیر (SMA)؛ پست تلگرام جدا و پس از زنده شدن صفحه.
- Content only. No changes to templates, scripts or workflows. Photo candidates removed from assets/brand-src and assets/fetch.txt.

### CL-2026-12-24-07 — حذف بخش «خبرهای کوتاه»
- نوع: ساختار و منو (دستور مدیر، ۲۴ دسامبر ۲۰۲۶؛ استثنای FREEZE) · شاخه: `claude/hopeful-ramanujan-g8x74f` · وضعیت: تأیید مدیر، ادغام در main (۲۴ دسامبر ۲۰۲۶)
- دلیل: از ۵ دسامبر فقط یک نوبت منتشر شد، کار روزانه‌ای برایش ساخته نشده بود، و مرور مطبوعات ایران همان کار را هر روز کامل‌تر انجام می‌دهد.
- حذف شد: `shorts.html`، `shorts.en.html`، `shorts/index.json`، `shorts/og.webp`، `scripts/news/shorts.py`، و لینک‌ها در `scripts/nav_v2.py` (منو و پانویس) و `scripts/build_search.py` (میان‌برهای «تازه‌ها»).
- `redirects/shorts.html` و `redirects/shorts.en.html` (تازه): نشانی قدیم که در تلگرام رفته، به `press.html` و `press.en.html` می‌رود (`permalink` جکیل، noindex).
- `news-feeds.yml`: اجرای ساعتی برداشته شد، چون فقط همین بخش از صف تیترها می‌خواند. اجرای دستی مانده است.
- ماند: عکس کارت ۵ دسامبر، چون آرشیو پست‌های تلگرام (`telegram/feed.json`) آن را نشان می‌دهد.
- صفحه‌های ساخته‌شده و sitemap در این شاخه نیستند؛ پس از ادغام «Search upkeep» منوی همه‌ی صفحه‌ها را دوباره می‌سازد.

### 2026-12-24 · Economy & technology · Iran–China contracts and the AI talks
- گزارش دوزبانه `iran-china-contracts-ai-2026`: خبر گفت‌وگوی شانگهای، جدول زمانی ۲۰۱۶ تا ۲۰۲۶، کارنامه هشت پروژه، تجارت، فرصت‌ها و پرسش‌های پرتکرار. نمودار دوزبانه، دو عکس ویکی‌مدیا کامنز (King of Hearts و Masih mahmudi، CC BY-SA 4.0)، PDF و کارت فهرست. بدون داوری سیاسی. به دستور صریح مدیر (SMA)؛ پست تلگرام جدا و پس از زنده شدن صفحه.
- Content only. No changes to templates, scripts or workflows. Photo candidates removed from assets/brand-src and assets/fetch.txt.

### 2026-12-24 · Economy & society · Gender parity 2026: the top ten and Iran
- گزارش دوزبانه `gender-gap-2026-top-10-iran`: ده کشور نخست گزارش شکاف جنسیتی ۲۰۲۶، مقایسه با ۲۰۰۶، ۲۰۱۰، ۲۰۱۵، ۲۰۲۰ و ۲۰۲۵، بالاترین و پایین‌ترین، ایران و همسایه‌ها، بازار کار جوانان و شش قدم کاربردی. نمودار دوزبانه، عکس‌های ویکی‌مدیا کامنز (Steven Lek، CC BY-SA 4.0؛ tjabeljan، CC BY 2.0)، PDF و کارت فهرست. زیرشاخص سیاسی فقط به صورت عدد و بدون تفسیر آمده است. به دستور صریح مدیر (SMA)؛ پست تلگرام جدا و پس از زنده شدن صفحه.
- Content only. No changes to templates, scripts or workflows. Photo candidates removed from assets/brand-src and assets/fetch.txt.

### 2026-12-24 · Economy & Markets · The economics of "I do" (age at first marriage, Iran and the world)
- گزارش دوزبانه و راستی‌آزمایی سن ازدواج در ایران (۱۲ بخش، چهار دهه، مقایسه سیزده کشور، باروری، امید به زندگی، کار، تحصیل، مهاجرت، پیشنهادها)، با نمودار، دو عکس ویکی‌مدیا کامنز (مصطفی معراجی، CC BY-SA 4.0)، PDF و کارت فهرست. به دستور صریح مدیر (SMA) منتشر شد؛ پست تلگرام جدا و پس از زنده شدن صفحه.
- Content only (article, photos, chart, PDF, listings, link terms). No changes to templates, scripts or workflows. Photo candidates removed from assets/brand-src and assets/fetch.txt.

### 2026-12-24 · Transport & trade · راه‌آهن رشت–آستارا
- گزارش دوزبانه (تاریخچه، کالاها، ظرفیت واقعی، گلوگاه‌ها، ۱۳ نماد بورسی) با پنج پرونده شرکت تازه (ذوب‌آهن اصفهان، توکاریل، ریلی پارسیان، ریل سیر کوثر، کشتیرانی)، نقشه شماتیک، دو عکس ویکی‌مدیا کامنز (CC BY-SA 4.0) و PDF. به دستور صریح مدیر (SMA)؛ پست تلگرام جدا و پس از زنده شدن صفحه. فقط محتوا؛ قالب و اسکریپت تغییر نکرد.

### CL-2026-12-24-11 — صفحه‌ی قیمت: نشان TMN دیگر روی متن نمی‌افتد؛ صفحه‌ی منابع تصاویر دوباره یک‌ستونه شد
- نوع: رفع خرابی ظاهری (گزارش مدیر، ۲۴ دسامبر ۲۰۲۶؛ استثنای FREEZE) · شاخه: `claude/emblem-overlap-2026-12-24`
- چرا: در `prices.html` از عرض ۹۶۰ پیکسل به بالا، نشان نئونی (`.page-hero::after`) روی خط منبع قیمت طلا می‌افتاد و آن را ناخوانا می‌کرد. نشان بیرون از چیدمان است و ردیف دو نرخ سقف عرض نداشت.
- `theme.css` (بیرون از بخش `skin`، پس ساخت دوباره پاکش نمی‌کند): بلوک معرفی از ۹۶۰ پیکسل به بالا جای نشان را خالی نگه می‌دارد؛ نام منبع یک‌جا به خط بعد می‌رود؛ نمودار صفحه‌های قیمت (`.ph-grid`) پس از چرخاندن گوشی یا کوچک کردن پنجره صفحه را از کادر بیرون نمی‌زند.
- `photo-credits.html` و نسخه‌ی انگلیسی: فهرست این صفحه با کارت‌های «تازه‌ها» نام کلاس مشترک (`.pc`) دارد و ستون دوم ۹۲ پیکسلی، کادر و زمینه‌ی آن‌ها را گرفته بود؛ متن له می‌شد و صفحه تا عرض ۱۵۳۶ از کادر بیرون می‌زد. `section.pc` در `theme.css` آن را به شکل تأییدشده‌ی ۲ دسامبر برمی‌گرداند. این کلاس روی `section` فقط در همین دو صفحه هست.
- فقط همین یک فایل. هیچ صفحه، اسکریپت یا workflow عوض نشد. اندازه، رنگ و سمت نشان و فونت‌ها همان است.
- آزمون: ۵۲ صفحه‌ی دارای نشان در ۱۷ عرض (۳۹۰ تا ۳۴۴۰)، ۸۸۴ نما: برخورد ۰ (پیش از اصلاح، `prices.html` در هر عرض ۹۶۰ به بالا). با قلم ۱۸، ۲۰ و ۲۴ پیکسل، نوار اسکرول، تاریخ بلند و قیمت هفت‌رقمی هم ۰. جعبه‌های پایین‌تر از معرفی در ۹ صفحه و ۴ عرض (۴۶٬۲۸۸ جعبه): جابه‌جایی ۰. ۴۹ صفحه‌ی منو و نمونه در ۱۲۸۰، ۱۹۲۰ و ۲۵۶۰: جز منابع تصاویر ایرادی نبود؛ خود آن پس از اصلاح در ۱۰ عرض (۳۲۰ تا ۲۵۶۰) بی برخورد و بی اسکرول افقی.
- تغییر دیدنی در قلم عادی: `prices.html` از ۹۶۰ به بالا، `learn-earn.en.html` از ۹۶۰ تا ۱۱۰۰ (نشان به جعبه‌ی مرحله‌ی ۳ چسبیده بود) و چند نسخه از زبان‌های متوقف.
- بازگشت: revert همین کامیت.
- وضعیت بازبینی: تأیید مدیر، ۲۴ دسامبر ۲۰۲۶

### CL-2026-12-24-02 — یاد بگیر، توکن بگیر: شمارنده‌ی عمومی پاداش و قاعده‌ی مرحله‌ها
- نوع: محتوا و صفحه‌ی learn-earn (دستور صریح مدیر، ۲۴ دسامبر ۲۰۲۶؛ استثنای FREEZE) · شاخه: `learn-earn-counter`
- `learn-earn-ledger.json` (تازه): مرحله‌ها و پاداش‌های پرداخت‌شده با لینک تراکنش. `learn-earn.js` آن را می‌خواند و شمارنده، مقدار پاداش و جدول را در صفحه‌ی فارسی و انگلیسی نشان می‌دهد.
- قاعده: نفر ۱ تا ۱۰۰ = ۵۰۰٬۰۰۰ TMN و ۱۰ سؤال؛ ۱۰۱ تا ۳۰۰ = ۲۵۰٬۰۰۰ و ۲۰ سؤال؛ ۳۰۱ تا ۷۰۰ = ۱۲۵٬۰۰۰ و ۴۰ سؤال. مرحله‌های بعد اعلام نشده است.
- «۱٬۰۰۰ نفر اول» در همه‌ی زبان‌ها «۱۰۰ نفر اول» شد.
- ثبت پرداخت تازه: `python3 scripts/learn_earn_add.py WALLET CODE TX DATE`؛ وضعیت: `--status`.
- باز: آزمون ۲۰ سؤالی باید پیش از نفر ۱۰۱ ساخته شود.
- بازگشت: revert همین کامیت‌ها.

### CL-2026-12-24-01 — آستانه‌ی موقت هشدار حجم: ۹۳۰ مگابایت تا ۷ ژانویه
- نوع: infra (دستور صریح مدیر، ۲۴ دسامبر ۲۰۲۶؛ استثنای FREEZE) · شاخه: `claude/site-size-2026-12-23`
- هشدار کار شبانه (`scripts/media_slim.py --report`) تا پایان ۷ ژانویه ۲۰۲۷ (UTC) از ۹۳۰ مگابایت است و از ۸ ژانویه خودش به ۹۰۰ برمی‌گردد. هشدار ۹۵۰ در `pages_trim.py` و `pages.yml` عوض نشد.
- بازگشت: revert همین کامیت.
- وضعیت بازبینی: دستور مدیر، ۲۴ دسامبر ۲۰۲۶

### CL-2026-12-23-15 — سایت دوم برای عکس‌ها (ditoman-media): آماده و خاموش
- نوع: infra (دستور صریح مدیر، ۲۳ دسامبر ۲۰۲۶؛ استثنای FREEZE) · شاخه: `claude/brave-ritchie-0c1tey` · شرح کامل: `coordination/MEDIA_SITE.md`
- `scripts/media_site.py` و `data/media-site.json` (تازه): نشانی پایه در یک جا؛ عکسی که در سایت دوم با همان محتوا جواب بدهد و از ۲ روز قدیمی‌تر باشد، در صفحه‌ها، فیدها، og:image، JSON-LD و فهرست جست‌وجو نشانی تازه می‌گیرد. نشانی قدیمی ۱۴ روز پس از آخرین استفاده منتشر می‌ماند. فهرست‌هایی که اسکریپت صفحه می‌خواند (پست‌های تلگرام، مطبوعات، جهان) دست نمی‌خورند؛ اسکریپت کوچکی در همان صفحه‌ها نشانی را هنگام خواندن عوض می‌کند.
- `scripts/media_repo/`: محتوای مخزن ditoman-media (کپی هر دو ساعت، بی توکن، هشدار ۸۰۰ مگابایت، هرگز عکس زنده را کنار نمی‌گذارد).
- «Nightly media slim» و Search upkeep این گام‌ها را دارند؛ تا `"on": true` نشود و پوشه‌ای باز نشود، هیچ صفحه‌ای عوض نمی‌شود.
- `scripts/build_links.py`: صفحه‌ای که فقط نشانی عکس‌هایش عوض شده دوباره لینک‌گذاری نمی‌شود؛ وگرنه شب انتقال هر دسته، حدود ۲٬۱۰۰ صفحه از نو ساخته می‌شد.
- آزمون: `scripts/test_media_site.py`؛ ۵٬۴۷۱ عکس و ۲٬۱۳۳ فایل رفت و برگشت، بایت‌به‌بایت یکسان؛ ۷۷ صفحه در ۳۹۰ و ۱۴۴۰ پیکسل با سایت دوم محلی، بی نشانی‌های قدیمی: هیچ عکس خرابی نبود.
- زنجیره‌ی کامل Search upkeep روی دو کپی اجرا شد، یکی با همه‌ی عکس‌ها در سایت دوم و یکی بی آن: پس از برگرداندن نشانی‌ها، همه‌ی صفحه‌های HTML بایت‌به‌بایت یکسان بودند و لینک‌گذاری فقط ۲۳ صفحه را ساخت.
- ۲۳ دسامبر، ۱۰:۲۵ UTC: مدیر مخزن `ditoman-media` را ساخت و دسترسی داد. محتوای `scripts/media_repo/` در آن گذاشته شد و نخستین انتشار (بی عکس) موفق بود، ولی انتشار خودکار گیت‌هاب از شاخه بلافاصله جایش را گرفت: Pages source هنوز «Deploy from a branch» است (`build_type: legacy`). تا مدیر آن را «GitHub Actions» نکند، هیچ عکسی منتقل نمی‌شود؛ workflow خودش جلوی انتشار را می‌گیرد.
- ۲۴ دسامبر، ۰۴:۵۲ UTC و ۲۵ دسامبر، ۰۲:۴۶ UTC: Pages source مخزن ditoman-media هنوز `legacy` («Deploy from a branch»). طبق دستور مدیر تا تأیید آن هیچ عکسی منتقل نمی‌شود. تصمیم‌های ۲۴ دسامبر مدیر در `coordination/MEDIA_SITE.md`.
- ۲۵ دسامبر: نخستین اجرای زیر نظر «Nightly media slim» روی main (اجرای 51712264066، کامیت `12ede1f5`): ۳۴ عکس سبک‌تر، ۱٫۸ مگابایت. برآورد حجم ۹۰۵ مگابایت (ساخت واقعی حدود ۸ مگابایت بیشتر)؛ رشد ۲۴ ساعت ۴۷ مگابایت، بیشتر از ۹ PDF و کارت و عکس گزارش‌های تازه. سبک‌سازی به‌تنهایی جلوی این رشد را نمی‌گیرد.
- ۲۵ دسامبر، ۰۸:۵۳ UTC: Pages source مخزن ditoman-media «GitHub Actions» شد (لاگ: `Pages source: workflow`، اجرای 51758506120) و `manifest.json` جواب ۲۰۰ می‌دهد. به دستور مدیر دسته‌ی اول، `social/`، شب ۲۵ به ۲۶ دسامبر باز شد. تمرین روی main همان روز: ۱۸٬۹۵۱ فایل، همه‌ی صفحه‌ها جز نشانی عکس‌ها یکی.
- شب ۲۵ به ۲۶ دسامبر، دسته‌ی اول: ۲٬۵۸۶ عکس `social/` (۱۷۸ مگابایت) روی سایت دوم، هر فایل بایت به بایت برابر مخزن. ۲٬۲۲۵ عکس (۱۴۹ مگابایت) منتقل شد: ۱٬۰۱۷ صفحه و فید به نشانی تازه اشاره می‌کنند (کامیت `1d03f11a0`). عکس‌های دو روز اخیر شب‌های بعد می‌روند. نشانی‌های قدیمی تا ۱۴ روز منتشر می‌مانند (نمونه‌ی ۳۰۰تایی: همه ۲۰۰)؛ حجم سایت اصلی از حدود ۹ ژانویه کم می‌شود.
- اجرای اول (51869743317) را نگهبان متوقف کرد و چیزی منتشر نشد: در پرسش دوم ۱٬۳۲۴ عکس جواب ندادند. علتش در آن لاگ ثبت نشده؛ در اجرای بعد یک ۵۰۳ دیده شد. `media_site.py` حالا علت را می‌نویسد، با مکث دوباره می‌پرسد، و هر شب فهرست کامل سایت دوم و ۴۰۰ عکس را به نوبت می‌سنجد.
- پس از انتقال، عکس بالای ۸۵۳ صفحه که در برچسبش اندازه نداشت گاهی صفحه را هل می‌داد (نمونه: fusion.ar@1440 از ۰٫۰۰۵ به ۰٫۱۳). `media_site.py` شکل عکس را در برچسب می‌نویسد (`data-room`) تا جایش از اول باز باشد؛ ظاهر صفحه عوض نمی‌شود.
- دیده شد و دست نخورد: پرش قدیمی `companies.en` (۰٫۴۷)، `art-works.en` (۰٫۴۰)، `iran-unesco.en` (۰٫۲۷)، `books` (۰٫۲۴) در عرض ۱۴۴۰.
- PR #82 فقط بررسی شد و چیزی ادغام نشد: PDF های main سبک‌ترند (۱۴٫۷ در برابر ۴۳٫۳ مگابایت) و هر ۱۶ تداخل دارند. حدود ۶۲ مگابایت دیگر (عکس خام بانک‌ها، `data/i18n`، جلدهای PDF، آرشیو برند) منتظر تصمیم مدیر است.
- پس از اصلاح (اجرای 51875887439، کامیت `2216a03b5`): ۲٬۲۵۰ عکس منتقل‌شده؛ ۶۲ نمای زنده (فارسی، انگلیسی، روسی، عربی؛ ۳۹۰ و ۱۴۴۰) بی عکس خراب؛ میانگین پرش ۰٫۰۲۸ در برابر ۰٫۰۳۶ پیش از انتقال و هیچ نمایی بدتر نشد. حجم سایت اصلی: برآورد ۹۴۳ مگابایت (ساخت واقعی حدود ۸ بیشتر)، بسته‌ی فشرده ۷۶۷.
- شب ۲۶ به ۲۷ دسامبر، دسته‌ی دوم: `editorial/` و `assets/art` باز شد. تمرین روی main همان شب: ۱۹٬۶۱۴ فایل، همه‌ی صفحه‌ها و فیدها جز نشانی عکس‌ها یکی. رزرو جای عکس (`data-room`) حالا برای هر عکس منتقل‌شده‌ای است که در برچسبش اندازه ندارد؛ در ۷۸ نما نه پرش و نه تغییر ظاهر.
- نتیجه‌ی دسته‌ی دوم (۲۷ دسامبر، ۰۰:۲۴ UTC، اجرای 52030613690، کامیت `f1a68a5bf`): ۱٬۶۳۰ عکس (۱۱۷ مگابایت) منتقل شد، ۱٬۳۴۲ تا از دو پوشه‌ی تازه و بقیه از `social/`. روی هم ۳٬۸۸۰ عکس منتقل‌شده (۲۶۷ مگابایت)؛ سایت دوم ۴٬۲۴۹ عکس و ۳۱۵ مگابایت دارد و هر ۴٬۲۴۹ فایل بایت به بایت با مخزن یکی است.
- بررسی زنده: ۱۳۸ نما در ۳۹۰ و ۱۴۴۰ (فارسی، انگلیسی، روسی، عربی) بی عکس خراب و بی خطا؛ ۴۰۰ از ۴۰۰ نشانی قدیمی نمونه و ۳۷ از ۳۷ عکس اشتراک‌گذاری ۲۰۰؛ با بستن سایت دوم، چهار صفحه‌ی آزمون عکس‌ها را از نشانی قدیمی گرفتند. `companies.en@1440` میان ۰٫۴۶ و ۰٫۸۰ نوسان دارد؛ پیش از انتقال هم همین بود و آن صفحه عکسی از سایت دوم ندارد.
- `scripts/media_repo/publish.py`: عکس‌ها با یک درخواست گرفته می‌شوند، نه یکی‌یکی. گام کپی از بیش از ۲۰ دقیقه به کمتر از یک دقیقه آمد (سقف کار ۴۰ دقیقه است و دسته‌های بعد به آن می‌خوردند). در ditoman-media هم گذاشته شد.
- حجم سایت اصلی: برآورد ۹۸۸ مگابایت، رشد یک روز ۴۲ مگابایت. نشانی قدیمی دسته‌ی اول و دوم از ۹ و ۱۰ ژانویه کنار می‌رود.
- پیش‌بینی تازه، برآورد «۴۲۰ مگابایت» پایین‌تر را کنار می‌گذارد، چون آن رشد روزانه را نمی‌دید: میانگین ده روز، عکس ۱۷، PDF ۱۲، HTML ۴ و باقی ۲ مگابایت در روز. با قاعده‌ی ۱۴ روز و ماندن PDF ها، سایت حدود ۱ ژانویه به ۱٬۱۰۰ و حدود ۸ ژانویه به ۱٬۳۴۰ مگابایت می‌رسد (با فرض کنار رفتن آن ۶۲ مگابایت) و زیر ۶۰۰ نمی‌آید. با ۵ روز نگه‌داری و PDF های تازه روی سایت دوم: اوج حدود ۹۹۰ در ۳۰ دسامبر و حدود ۶۰۰ در ۶ ژانویه. هر دو قاعده از مدیر است؛ منتظر تصمیم او.
- شب ۲۷ به ۲۸ دسامبر، دسته‌ی سوم: `data/iran`، `iran/` و `photos/` باز شد. تمرین روی main همان شب: ۲۰٬۱۹۶ فایل، همه‌ی صفحه‌ها و فیدها جز نشانی عکس‌ها یکی.
- نتیجه (۲۲:۱۶ UTC، اجرای 52178810475، کامیت `17aca87a1`): ۴۷۰ عکس (۶۶ مگابایت) منتقل شد، ۳۶۰ تا از سه پوشه‌ی تازه. روی هم ۴٬۳۵۰ عکس (۳۳۳ مگابایت). سایت دوم: ۴٬۸۱۵ عکس، ۳۹۶ مگابایت، هر فایل بایت به بایت برابر مخزن.
- بررسی زنده: ۱۲۴ نما در ۳۹۰ و ۱۴۴۰ (فارسی، انگلیسی، روسی، عربی) بی عکس خراب و بی خطا؛ ۶۲ از ۶۲ عکس اشتراک‌گذاری ۲۰۰؛ با بستن سایت دوم همه‌ی عکس‌های چهار صفحه از نشانی قدیمی آمد. ۵۵۷ از ۵۶۰ نشانی قدیمی ۲۰۰؛ سه تای دیگر `pdf-cover.jpg` است که کامیت `87048c85a` (جلسه‌ی «کارهای عقب‌افتاده‌ی کد») کنار گذاشته و هیچ صفحه‌ای نامش را نمی‌برد.
- دیده شد، ربطی به عکس‌ها ندارد: در عرض ۳۹۰، `share.js` گاهی پس از نخستین نمایش دکمه‌ی PDF (`a.pdfdl`) را بالای عنوان می‌گذارد و عنوان ۶۴ پیکسل پایین می‌رود (پرش ۰٫۰۴۶، زیر مرز ۰٫۱). به جلسه‌ی پرش صفحه‌ها گفته شد.
- حجم سایت: برآورد ۹۸۰ مگابایت. رشد روز ۲۷ دسامبر، جدا از آن ۶۴ مگابایتی که کنار رفت، حدود ۶۰ مگابایت بود. پیش‌بینی با میانگین ده روز و قاعده‌های فعلی: ۱٬۱۵۰ در ۱ ژانویه، اوج ۱٬۳۹۰ در ۸ ژانویه. با ۵ روز نگه‌داری و PDF های تازه روی سایت دوم: ۷۷۰ در ۱ ژانویه و ۶۷۰ در ۶ ژانویه؛ زیر ۶۰۰ فقط وقتی می‌ماند که PDF های فعلی (حدود ۱۹۰ مگابایت) هم جای دیگری بروند. منتظر تصمیم مدیر.
- شب ۲۸ به ۲۹ دسامبر، دسته‌ی چهارم: `press/` و `world/` باز شد. پیش از شروع، حجم سایت ۱٬۰۴۱ مگابایت برآورد شد (۶۱ مگابایت بیشتر در یک روز).
- نتیجه‌ی دسته‌ی چهارم (۲۸ دسامبر، ۲۲:۳۱ UTC، اجرای 52397086533، کامیت `02adc52e3`): ۳۳۳ عکس (۸۱ مگابایت) منتقل شد، ۱۳۲ تا از `press/` و `world/`. روی هم ۴٬۶۸۳ عکس (۴۱۵ مگابایت). سایت دوم: ۵٬۱۸۸ عکس، ۴۹۴ مگابایت، هر فایل بایت به بایت درست.
- بررسی زنده: ۱۲۸ نما در ۳۹۰ و ۱۴۴۰ (فارسی، انگلیسی، روسی، عربی) بی عکس خراب و بی خطا؛ میانگین پرش ۰٫۰۱۰ (پیش از انتقال ۰٫۰۰۹۵)؛ ۳۹۲ از ۳۹۲ نشانی قدیمی و ۳۴ از ۳۴ عکس اشتراک‌گذاری ۲۰۰؛ با بستن سایت دوم، عکس‌های چهار صفحه از نشانی قدیمی آمد.
- حجم سایت: برآورد ۱٬۰۴۹ مگابایت (ساخت واقعی حدود ۸ بیشتر)، رشد یک روز ۶۹ مگابایت؛ بسته‌ی فشرده ۸۶۳ مگابایت و انتشار موفق. ۸ مگابایت آن از ۶۸ عکسی است که `pages_trim.py` کنار گذاشته بود و انتقال دوباره منتشرشان کرد. اصلاح شد (با دسته‌ی پنجم به main می‌رود): عکسی که روی سایت اصلی نیست منتقل نمی‌شود.
- شب ۲۹ به ۳۰ دسامبر، دسته‌ی پنجم و آخر: `companies/` و `img/` باز شد (جز `img/social/` که `join-bar.js` نشانی‌اش را خودش می‌سازد). قاعده‌ی نگه‌داری از همان روز ۳ روز است (CL-2026-12-29-05، دستور مدیر).
- خطای زنده، ۲۹ دسامبر حدود ۲۰:۳۶ تا ۲۱:۴۵ UTC: `classic`، `markets` (فارسی و انگلیسی) و فهرست جست‌وجو از جلسه‌های دیگر با نشانی قدیمی عکس‌ها push شده بودند (`95e2106a`، `9a761d66`)، در حالی که با قاعده‌ی ۳ روز آن نسخه‌ها دیگر روی سایت نبودند؛ حدود ۸۰۰ عکس در این صفحه‌ها جواب نمی‌داد. Search upkeep نشانی‌ها را برمی‌گرداند.
- نتیجه‌ی دسته‌ی پنجم (`0afed58d`، ۲۳:۳۵ UTC): ۹۳۳ عکس، ۶۲٫۹ مگابایت، در مجموع ۵٬۶۰۳ عکس از سایت دوم؛ همه‌ی پوشه‌های برنامه باز است. بایت‌ها ۵٬۳۴۱ از ۵٬۳۴۱ درست؛ ۹۰ نمای زنده (فارسی، انگلیسی، روسی، عربی؛ ۳۹۰ و ۱۴۴۰) بی عکس شکسته؛ میانگین جابه‌جایی ۰٫۰۰۹۵ به ۰٫۰۰۹۷؛ نشانی قدیمی و تازه ۳۰۰ از ۳۰۰، عکس اشتراک‌گذاری ۲۵ از ۲۵.
- اندازه: ۹۷۸ مگابایت برآورد (آرتیفکت ۷۷۷)؛ سایت دوم ۵۶۹. آزمون «پایان ۳ روز» روی نسخه‌ی کنار: ۶۹۹ مگابایت، بی هیچ عکس گم‌شده. ۲۳۵ مگابایت آن ۲۳۱ PDF است.
- بررسی ۳۰ دسامبر، ۰۲:۴۶ UTC: ۱٬۹۷۰ نسخه‌ی قدیمی با تاریخ ۲۷ دسامبر کنار رفت؛ ۹۷۸ به ۸۳۲ مگابایت (برآورد)، آرتیفکت ۶۳۱؛ ۹۰ نمای زنده بی عکس شکسته یا خطا.
- پیش‌بینی: با رشد روزانه (PDF ۱۳، صفحه‌ها ۶، دیگر ۲٫۴ مگابایت) کف حدود ۸۰۰ مگابایت در اوایل ژانویه و دوباره حدود ۹۹۵ در ۱۳ ژانویه. هدف زیر ۶۰۰ بی جابه‌جایی PDFها نشدنی است؛ تصمیم با مدیر است.
- برای این که تکرار نشود: `lang.js`، که در همه‌ی ۳٬۱۳۹ صفحه هست، عکسی را که در نشانی قدیمی نیست یک بار از سایت دوم می‌گیرد (نوشته‌ی `media_site.py` از روی `data/media-site.json`). روی همان صفحه‌های خراب آزموده شد: عکس شکسته از ۵ و ۱۰ به صفر. برای هر جلسه: پس از ساختن دستی صفحه‌ها، پیش از push، `python3 scripts/media_site.py apply`.
- پیشنهاد برای مدیر، انجام نشده (با قاعده‌ی ۳ روز دیگر لازم نیست): ۷۶۴ عکس منتقل‌شده (۴۱ مگابایت، بیشتر `og.jpg` و اندازه‌های بی‌استفاده در `editorial/`) را هیچ صفحه، فید، فهرست یا پست تلگرامی نام نبرده است (۴۰٬۸۳۷ نسخه‌ی صفحه‌ها از ۱۲ دسامبر، فایل‌های منتشرشده‌ی امروز و همه‌ی پست‌ها سنجیده شد). می‌شود نشانی قدیمی این‌ها را زودتر از ۱۴ روز کنار گذاشت. چون قاعده‌ی ۱۴ روز از مدیر است، دست نخورد؛ کد آماده‌ی آن در تاریخچه‌ی شاخه هست و برگردانده شد.
- یک رخنه بسته شد: `posts.html` برای `post.webp` فید، `card.webp` را نشان می‌دهد بی آن که نامش را ببرد؛ حالا `names()` و `pages_trim.py` این را می‌دانند.
- حدود ۶۲ مگابایت فایل بی‌استفاده را، به گفته‌ی جلسه‌ی «کارهای عقب‌افتاده‌ی کد»، مدیر به آن جلسه سپرده است؛ این جلسه انجامش نمی‌دهد.
- بازگشت دسته‌ی اول: `"on": false` در `data/media-site.json` و اجرای `python3 scripts/media_site.py restore`.
- برآورد: پس از انتقال همه، سایت اصلی حدود ۴۲۰ مگابایت، سایت عکس حدود ۴۳۰ مگابایت. به خاطر قاعده‌ی ۱۴ روز، کم شدن حجم سایت اصلی از دو هفته پس از نخستین دسته شروع می‌شود.
- بازگشت: `"on": false` در `data/media-site.json` و یک اجرای Search upkeep؛ یا revert.
- وضعیت بازبینی: دستور مدیر، ۲۳ دسامبر ۲۰۲۶

### CL-2026-12-23-14 — حجم سایت، بخش ۲: جلد کتاب‌ها بیرون از انتشار، و فشرده‌سازی بی‌افت PNG و JPEG
- نوع: infra / performance (دستور صریح مدیر، ۲۳ دسامبر ۲۰۲۶؛ استثنای FREEZE) · شاخه: `claude/brave-ritchie-0c1tey`
- `scripts/pages_trim.py`: پوشه‌ی `assets/books` (۶۷٫۶ مگابایت، ۷۲۲ فایل) تا وقتی هیچ صفحه‌ای جلدی را نام نبرد منتشر نمی‌شود. هر جلدی که صفحه‌ای نامش را ببرد، در اجرای بعدی Search upkeep دوباره منتشر می‌شود. هیچ فایلی حذف نشد؛ سازنده‌ی بنر از مخزن می‌خواند.
- `scripts/books/jacket_web.py` (تازه): نسخه‌ی سبک WebP با پهنای حداکثر ۴۸۰ پیکسل برای ۶۰۵ جلد بازبینی‌شده در `assets/books/web/` (۱۷٫۵ مگابایت در مخزن، نه روی سایت). روزی که جلد در صفحه بیاید، همین نشانی نوشته شود. کار شبانه نسخه‌ی جلدهای تازه را می‌سازد.
- `scripts/media_slim.py --lossless`: PNG و JPEGهای منتشرشده بی‌افت دوباره فشرده شدند: ۱٬۴۰۷ فایل، حدود ۱۴ مگابایت کمتر. پیکسل، ابعاد، پروفایل رنگ و EXIF همه یکی است (دو بار جدا مقایسه شد). عکس‌هایی که تلگرام نام برده، فایل‌های دو روز اخیر و فایل‌های دارای Content Credentials دست نخوردند.
- دو PDF سنگین دست نخوردند، چون آزمون‌های `media_slim.py` اجازه نمی‌دهد:
  - `pdf/starship-earth-to-earth-39-minutes.pdf` (۹٫۳ مگابایت): ۸٫۷ مگابایت آن یک فایل پیوست داخل PDF است، `Ditoman-Earth-to-Earth-Claude.zip` (بسته‌ی کاری تحریریه: متن‌ها، یک PDF و شش عکس). برداشتن پیوست یعنی برداشتن یک فایل عمومی؛ تصمیم با مدیر است. بی پیوست حدود ۰٫۶ مگابایت می‌شود.
  - `pdf/iran-dams-half-century-engineering.pdf` (۹٫۴ مگابایت): عکس‌ها با تراکم زیاد (تا ۲۵۱۲ پیکسل) در آن هستند، ولی فایل امضای Content Credentials دارد و هر تغییر امضا را باطل می‌کند.
- کف کار `media_slim.py --pictures` از ۳۰۰ به ۲۰۰ کیلوبایت آمد، با همان آزمون شباهت: ۷۷ عکس سبک‌تر، ۴٫۹ مگابایت کمتر. ابعاد و قالب همه یکی است.
- برآورد حجم منتشرشده: ۹۲۰ ← ۸۳۸ مگابایت. ساخت آزمایشی واقعی (اجرای 51297218245، پیش از گام ۲۰۰ کیلوبایت): ۸۵۰٫۹ مگابایت، یعنی حدود ۸ مگابایت بیش از برآورد. پس از گام ۲۰۰ کیلوبایت (اجرای 51299334424): ۸۴۶٫۰ مگابایت، زیر هدف ۸۵۰.
- پس از ادغام بخش ۱ (۲۴ دسامبر، ۰۲:۴۸ UTC، کامیت `7348b532`، اجرای 51494722824): بسته‌ی فشرده‌ی انتشار ۹۷۲ ← ۸۱۲ مگابایت. هر ۲۰۸ فایل سبک‌شده روی سایت زنده با مخزن یکی بود؛ ۴۶ نمای زنده در ۳۹۰ و ۱۴۴۰ پیکسل (فارسی، انگلیسی، روسی، عربی) بی عکس خراب.
- پیش از ادغام بخش ۲، روی main همان شب (اجرای 51495824225): ۸۶۶٫۸ مگابایت، بسته‌ی فشرده ۶۹۲ مگابایت. از ظهر ۲۳ دسامبر حدود ۲۱ مگابایت محتوای تازه آمده بود (سه گزارش، خلاصه‌های کتاب، مطبوعات)، برای همین هدف ۸۵۰ کمی رد شد. ابزار سبک‌سازی به فایل‌های دو روز اخیر دست نمی‌زند.
- ادغام بخش ۲: ۲۴ دسامبر، ۰۳:۰۷ UTC، کامیت `b4160a4e`. بررسی زنده یک خطا پیدا کرد: Jekyll هر نشانی‌ای را که با متن یک خط فهرست شروع شود کنار می‌گذارد، پس `assets/books` پوشه‌ی `assets/books-template` را هم برد (یک فایل، `linen.jpg`؛ هیچ صفحه‌ای نامش را نمی‌برد). `pages_trim.py` حالا پوشه‌ها را با «/» پایانی می‌نویسد؛ با کد خود Jekyll 3.10 روی همه‌ی فایل‌های مخزن سنجیده شد: فقط همان فایل برگشت.
- نتیجه‌ی شب ۲۴ دسامبر: بسته‌ی فشرده‌ی انتشار ۹۷۲ ← ۸۱۲ (بخش ۱) ← ۶۹۲ مگابایت (بخش ۲)؛ بازشده ۸۶۶٫۸ مگابایت. اصلاح پوشه‌ها: کامیت `e1307724`. هر ۱٬۴۸۴ فایل عوض‌شده روی سایت زنده با مخزن یکی است؛ ۴۶ نمای زنده بی عکس خراب.
- رشد: با همین قاعده‌های انتشار، از ۱۷ تا ۲۳ دسامبر حدود ۷۶۳ ← ۱٬۰۱۲ مگابایت، یعنی میانگین ۴۰ مگابایت در روز پیش از سبک‌سازی شبانه.
- دیده شد، از پیش بوده و دست نخورد: پرش چیدمان گاه‌به‌گاه (CLS) در `press.html`، `books.html` و `iran-unesco`؛ این صفحه‌ها در این ادغام‌ها عوض نشدند.
- بازگشت: revert همین کامیت.
- وضعیت بازبینی: دستور مدیر، ۲۳ دسامبر ۲۰۲۶

### CL-2026-12-23-11 — حجم سایت: PDF و عکس‌های سبک‌تر در همان جا، و نگهبان شبانه
- نوع: infra / performance (با دستور صریح مدیر، ۲۳ دسامبر ۲۰۲۶؛ استثنای FREEZE) · شاخه: `claude/site-size-2026-12-23`
- چرا: سایت منتشرشده ۱٬۱۰۶ مگابایت شد (اجرای 51247407648)؛ سقف GitHub Pages یک گیگابایت است. علت اصلی: `make_pdf.py` عکس‌های WebP متن را بدون فشرده‌سازی داخل PDF می‌گذاشت.
- `scripts/media_slim.py` (تازه): PDF (عکس‌ها حدود ۱۵۰ dpi و JPEG از کیفیت ۸۰، لوگو ۳۰۰ dpi بی‌افت) و WebP/JPG منتشرشده‌ی بالای ۳۰۰ کیلوبایت، با همان نام، نشانی و ابعاد. متن، فونت، لینک و شمار صفحه‌ی PDF و شباهت تصویری هر صفحه پیش و پس مقایسه می‌شود؛ اگر فرقی باشد یا صرفه زیر ۱۵٪ باشد، فایل اصلی می‌ماند. هر فایل یک بار: `scripts/media-slim.json`.
- دست نخورد: `telegram/`، هر عکسی که پست یا workflow تلگرام نام برده، عکس‌های `tg*`، اصل‌های ورودی سازنده‌ها، PNGها، PDFهای دارای Content Credentials، و عکس‌های دو روز اخیر.
- سازنده‌ها: `make_pdf.py` همان مرحله را در پایان اجرا می‌کند و بالای ۳ مگابایت هشدار می‌دهد. سازنده‌های عکس بالای ۳۰۰ کیلوبایت سبک‌ترین نسخه‌ی بی‌تفاوت را ذخیره می‌کنند. `make_thumbs.py` از نسخه‌ی سبک‌شده دوباره کارت نمی‌سازد.
- `.github/workflows/media-slim.yml` (تازه): هر شب ۰۲:۱۷ UTC، نه با push؛ حداکثر یک push، فقط بین ۲۲ تا ۶ UTC و وقتی در ۱۵ دقیقه‌ی اخیر خبری نرفته و انتشاری در جریان نیست. حجم و رشد روزانه در خلاصه‌ی اجرا؛ هشدار از ۹۰۰ مگابایت. نام آن به فهرست `pages.yml` اضافه شد.
- بازگشت: revert همین کامیت (فایل‌های قبلی در تاریخچه‌ی git هستند).
- پیش از ادغام (اجرای 51486963033 روی `803dd1a8`): بسته‌ی فشرده‌ی انتشار ۹۷۲ مگابایت. عدد پس از ادغام در CL-2026-12-23-14 می‌آید.
- وضعیت بازبینی: تأیید مدیر، ۲۳ دسامبر ۲۰۲۶؛ ادغام ۲۴ دسامبر، پنجره‌ی شبانه

### CL-2026-12-23-10 — کتابخانه: هدف ۱٬۰۰۰ کتاب، کتاب‌های تازه، برداشتن سقف روزانه‌ی خلاصه
- نوع: content / decision (دستور صریح مدیر، ۲۳ دسامبر ۲۰۲۶). فقط داده و مستندات؛ هیچ اسکریپت، قالب یا workflow تغییر نکرد.
- چه تغییر کرد: ۹۲ کتاب تازه (سال انتشار ۲۰۲۱ تا ۲۰۲۶) به `data/books/catalog.json` اضافه شد (شماره‌های ۶۳۱ تا ۷۲۲) و فهرست به ۷۲۲ کتاب رسید. منبع هر کتاب در `data/books/added.json` آمده است: فهرست‌های جایزه‌ی کتاب کسب‌وکار فایننشال تایمز (۲۰۲۱ تا ۲۰۲۶)، جایزه‌ی کتاب کسب‌وکار Porchlight (۲۰۲۴ و ۲۰۲۵) و جایزه‌ی کتاب علمی انجمن سلطنتی (۲۰۲۴ تا ۲۰۲۶).
- جلدها: چون شابک نداشتند، در `data/books/jacket-candidates.json` برایشان `"lookup": true` گذاشته شد تا workflow جلد با عنوان و نویسنده جست‌وجو کند. تا جلد بازبینی نشود، خلاصه ساخته نمی‌شود.
- تصمیم‌ها: کتاب‌های موجود می‌مانند (۳۸۹ کتاب پیش از ۲۰۱۷ چاپ شده‌اند و ۱۷۷ تای آن‌ها صفحه‌ی منتشرشده دارند؛ حذفشان به ایندکس و لینک‌های داخلی آسیب می‌زد). قانون سال فقط برای کتاب‌های تازه است: ترجیحاً ۲۰۲۲ به بعد، حداکثر ۲۰۱۷ به بعد. سقف «۵ خلاصه در روز» روی سایت برداشته شد؛ تلگرام همان دو پست کتاب در روز می‌ماند.
- مستندات یکی شد: `scripts/books/README.md` و `coordination/PLAN-2027-Q1.md`.
- بازگشت: revert کامیت‌های «Library: add 92 recent books» و همین کامیت.
- وضعیت بازبینی: دستور مدیر؛ منتظر بازبینی ChatGPT

### CL-2026-12-23-06 — SEO فاز ۱: صفحه‌ی فارسی فقط فارسی
- نوع: seo / build (با دستور صریح مدیر، ۲۳ دسامبر ۲۰۲۶؛ استثنای FREEZE)
- چرا: از ۱٬۰۶۹ صفحه‌ی فارسی قابل ایندکس، ۸۴۸ صفحه بیش از ۳۰۰ واژه‌ی لاتین پنهان داشت و گوگل صفحه‌ی فارسی را سندی دوزبانه و تکرار نسخه‌ی انگلیسی می‌دید.
- چه تغییر کرد: `scripts/fa_only.py` (تازه) در پایان ساخت، متن انگلیسی را از `X.html` برمی‌دارد و آن را فشرده در یک توضیح HTML همان صفحه نگه می‌دارد، چون `X.html` منبع نسخه‌ی انگلیسی و هشت زبان دیگر است. سازنده‌ها پیش از خواندن صفحه آن را برمی‌گردانند. JSON-LD صفحه‌های فارسی هم فارسی شد. نشانی `?lang=en` و انتخاب قبلی انگلیسی به `X.en.html` می‌رود؛ `?lang=fa` مثل قبل است.
- برای ویرایش دستی متن انگلیسی یک صفحه: `python3 scripts/fa_only.py --restore X.html`. شرح کامل در `ARCHITECTURE.md`.
- در این کامیت فقط اسکریپت‌هاست؛ صفحه‌ها را نخستین اجرای «Search upkeep» می‌سازد. نشانی، canonical، hreflang، Open Graph، دکمه‌ی PDF، نوار اشتراک، ظاهر، تلگرام و workflowها تغییر نکرد.
- آزمون: مقایسه‌ی نمایش هر ۱٬۰۶۹ صفحه در ۳۹۰ و ۱۲۸۰ پیکسل؛ نسخه‌ی انگلیسی و هشت زبان دیگر پیش و پس از تغییر یکسان؛ پس از ساخت ۹ صفحه بیش از ۳۰۰ واژه‌ی لاتین دارد (نام کتاب، منبع و اعتبار عکس).
- بازگشت: revert همین کامیت و اجرای «Search upkeep». پیش از revert باید `python3 scripts/fa_only.py --restore` روی صفحه‌ها اجرا و کامیت شود.
- خطای شناخته‌شده: ۱۸ یافته‌ی قدیمی `search` در صفحه‌ی اول شش زبان دیگر، با تأیید مدیر پذیرفته و در فهرست انتظار `PLAN-2027-Q1.md` ثبت شد.
- وضعیت بازبینی: approved (مدیر، ۲۳ دسامبر ۲۰۲۶)

### 2026-12-24 · Culture & life · Iran's peoples and languages, an atlas of 31 provinces
- مقاله مرجع دوزبانه «ایران به چند زبان قصه می‌گوید؟» بر پایه بسته‌ای که مدیر آماده کرد؛ راستی‌آزمایی و گسترش یافت: جدول ۲۷ گروه مردم، آمار زبان مادری ۱۱ استان از اطلس زبان‌های ایران، ۳۱ قاب برای ۳۱ استان، بوم، پیشینه، تقویم آیین‌ها، ظرفیت‌ها و آینده، پرسش‌های پرتکرار و شیوه ارجاع. نقشه شماره‌دار استان‌ها (OCHA / geoBoundaries، CC BY 3.0 IGO، با خط ساحلی Natural Earth)، ۳۷ عکس ویکی‌مدیا کامنز و موزه متروپولیتن با نام عکاس و مجوز زیر هر عکس، PDF، کارت فهرست و واژه پیوند خودکار در data/links.json. به دستور صریح مدیر (SMA) منتشر شد؛ پست تلگرام جدا و پس از زنده شدن صفحه.
- Content only (article, photos, map, PDF, listings, link terms). No changes to templates, scripts or workflows. Anchors for every province: `#gilan` … `#kerman` (English page: `#en-gilan` … `#en-kerman`).

### 2026-12-24 · Economy & markets · Economics in simple language
- گزارش آموزشی دوزبانه «اقتصاد به زبان ساده»: معنی و تاریخ علم اقتصاد (نخستین کرسی دانشگاهی، هاله ۱۷۲۷؛ آدام اسمیت ۱۷۷۶؛ آکسفورد، هاروارد و کمبریج)، نگاه امروز، ده شاخه، اقتصاد ایران از شش پنجره با سرانه، ده اقتصاددان (شش نفر درگذشته و چهار نفر زنده، دو نفر ایرانی: حسین عظیمی آرانی و محمدهاشم پسران)، نقشه یادگیری شش‌قدمی، چهار پرسش پرتکرار و ۵۵ منبع. خط زمان دوزبانه، سه عکس ویکی‌مدیا کامنز (Aminlakestani، CC BY-SA 4.0؛ Kaihsu Tai، مالکیت عمومی؛ موزه آقاخان، CC BY 2.5)، PDF، کارت فهرست، واژه پیوند خودکار در data/links.json و پیوند «بیشتر بخوانید» در 18 صفحه نزدیک. به دستور صریح مدیر (SMA) منتشر شد؛ پست تلگرام جدا و پس از زنده شدن صفحه.
- Content only (article, photos, PDF, listings, link terms, related links). No changes to templates, scripts or workflows. Photo candidates removed from assets/brand-src and assets/fetch.txt.

### 2026-12-24 · Mining & industry · Iran's bentonite (South Khorasan)
- گزارش مرجع دوزبانه بنتونیت (۱۱ بخش، پرسش‌های پرتکرار، جدول جهان و ایران از USGS، معدن‌ها و ذخیره به تفکیک شهرستان، قیمت صادراتی و زنجیره ارزش)، با پنج پرونده شرکت تازه (صنایع تولید پودر بندر امام، درین کاشان، زرین خاک قاین، آتیه فولاد سنگان، کانی کاو کاشان)، سه عکس ویکی‌مدیا کامنز (Paul Peter / CSIRO، CC BY 3.0؛ Olivier Lemoine و Vyacheslav Bukharov، CC BY-SA 4.0)، PDF، کارت فهرست و واژه پیوند خودکار در data/links.json. به دستور صریح مدیر (SMA) منتشر شد؛ پست تلگرام جدا و پس از زنده شدن صفحه.
- Content only (article, five company records, photos, PDF, listings, link terms). No changes to templates, scripts or workflows. Photo candidates removed from assets/brand-src and assets/fetch.txt.

### 2026-12-23 · Science & Technology · Claude's review of Bitcoin's post-quantum upgrade (Anthropic crypto-notes, fact check)
- گزارش دوزبانه و راستی‌آزمایی یادداشت 000011 مخزن anthropics/crypto-notes (بازبینی ۱۷فصلی طرح ۷ دسامبر توسعه‌دهندگان بیت‌کوین): اثبات امنیت SHRINCS، شکاف کانال پرداخت و کیف پول، سه دام دستگاه‌های امضا، هزینهٔ جای بلوک با ستون سرانه، شرکت‌ها و نام‌های مرتبط، وضعیت بازار و پنج پیامد. عددها از متن خود یادداشت گرفته و با CoinDesk، Bitcoin Magazine و Delving Bitcoin تطبیق داده شد. عکس مرتبط از ویکی‌مدیا کامنز (IBM Quantum System One، OJB Quantum، CC BY 4.0)، PDF و کارت فهرست. به دستور صریح مدیر (SMA) منتشر شد؛ پست تلگرام جدا و پس از زنده شدن صفحه.
- Content only (article, photo, PDF, listings, link terms). No changes to templates, scripts or workflows. Photo candidates removed from assets/brand-src and assets/fetch.txt.

### 2026-12-23 · Economy & Markets · The economics of Iranian cinemas (SAMFA box-office data, fact check)
- گزارش دوزبانه و راستی‌آزمایی اقتصاد سینمای ایران (آمار سمفا در نیمهٔ نخست ۱۴۰۳ تا ۱۴۰۵، پاییز ۱۴۰۵، درآمد هر سانس، حساب بلیت خانواده، مقایسهٔ سرانه با ترکیه و فرانسه)، با عکس ویکی‌مدیا کامنز (GTVM92، CC BY-SA 4.0)، PDF و کارت فهرست. پیوند از دو گزارش مرتبط (شب یلدا، اقتصاد شبانه) و واژه‌های پیوند خودکار در data/links.json. به دستور صریح مدیر (SMA) منتشر شد؛ پست تلگرام جدا و پس از زنده شدن صفحه.
- Content only (article, photo, PDF, listings, two read-more links, link terms). No changes to templates, scripts or workflows. Photo candidates removed from assets/brand-src and assets/fetch.txt.

### 2026-12-23 · Mining & industry · Iran, the world's largest strontium producer (celestine, Semnan)
- گزارش مرجع دوزبانه استرانسیوم و سلستین (۱۱ بخش، پرسش‌های پرتکرار، تاریخچه تولید از نشریه‌های USGS، محاسبه ارزش افزوده)، با سه پرونده شرکت تازه (اباسکو، یگانه کانی سمنان، آرسس)، عکس مرتبط ویکی‌مدیا کامنز (Ivar Leidus، CC BY-SA 4.0)، PDF و کارت فهرست. به دستور صریح مدیر (SMA) منتشر شد؛ پست تلگرام جدا و پس از زنده شدن صفحه.
- Content only (article, three company records, photos, PDF, listings). No changes to templates, scripts or workflows. Photo candidates removed from assets/brand-src and assets/fetch.txt.

### 2026-12-23 · Economy & Markets · Best-performing economies of 2026 (The Economist ranking, fact check)
- گزارش دوزبانه و راستی‌آزمایی رتبه‌بندی اکونومیست از ۳۸ اقتصاد OECD (اسلوونی، کره جنوبی، پرتغال)، با هفت عکس ویکی‌مدیا کامنز دارای مجوز، PDF و کارت فهرست. به دستور صریح مدیر (SMA) منتشر شد؛ پست تلگرام پس از زنده شدن صفحه.
- Content only (article, photos, PDF, listings, Telegram post). No changes to templates, scripts or workflows. Unused photo candidates removed from assets/brand-src.

### 2026-12-23 · Consumer markets · Superfakes in Iran and Europe
- Bilingual article on identifying counterfeit goods, the European resale market and the value of an Iranian maker’s name. Includes a credited US public-domain archive photograph and the story listing.
- Content only. No changes to templates, workflows or social publishing.

### 2026-12-23 · Lights On · Recovering water from cooling tower fog
- گزارش دوزبانهٔ سامانهٔ بازیابی مه بنیان انرژی آبان با منبع نمایشگاه فرّ ایران، محاسبهٔ دورهٔ بازگشت و بررسی چهار شرکت بورسی.
- Article, credited archive photograph, public reading PDF and listings only. No Telegram dispatch or automation changes.

### 2026-12-22 · Berlin rents and the proposal for 150,000 homes
- گزارش دوزبانه بازار مسکن برلین با دو عکس آرشیوی و پیوند به پرونده مسکن. دامنه تغییر در فهرست مسکن فقط افزودن نشانی مقاله به گروه بازار مسکن و اقتصاد خانه است.
- Article, photography and listings only. No change to workflow or rendering logic. Telegram is separate.

### 2026-12-22 · Lights On · Active yeast from Fariman to Pakistan
- گزارش دوزبانهٔ خمیرمایه، داده‌های تفکیک‌شدهٔ گمرکی، معرفی هفت عضو سندیکا و پیوند به شرکت‌ها و تالار بورس.
- Added the report, credited CC BY 2.0 archive photograph, public bilingual PDF, archive and search entries. No automation changes or Telegram dispatch.

### 2026-12-22 · AI chips and cloud access · #92
- گزارش فارسی و انگلیسی تجارت توان پردازشی در بخش فناوری با تصاویر آرشیوی دارای مجوز، نسخهٔ PDF و ارجاع به اسناد دادگاه‌ها.
- Article `ai-chips-cloud-access`, its assets and listings only. Revert the publication commit to roll back.

### 2026-12-22 · Rent or buy a home · #88
- گزارش دوزبانهٔ مسکن در بخش اقتصاد و بازار، `rent-or-buy-home-iran.html` و نسخهٔ انگلیسی آن. داده‌های مقاله در `data/series/standalone/rent-or-buy-home-iran` و عکس‌های آرشیوی کنزینگتون و چیتگر با ذکر منبع و مجوز ثبت شد.
- Scope limited to this story, its PDF, photographs and article listings. No automation, template or Telegram changes. Revert the publication commit to roll back.

## نشانگر بازبینی

- آخرین کامیت بازبینی‌شده توسط ChatGPT: **هنوز هیچ** (نخستین بازبینی از `backup-2026-12-03-before` شروع می‌شود)
- تغییرات در انتظار بازبینی:
  https://github.com/sesoroush/ditoman/compare/backup-2026-12-03-before...main

پس از هر بازبینی، Claude این نشانگر را به کامیت بازبینی‌شده جابه‌جا می‌کند و لینک را به `<sha>...main` تغییر می‌دهد.

## قالب هر ورودی

```
### CL-2026-12-23-02 — بورس، راه «د»: هماهنگ شدن با داده‌ی زنده‌ی main
- نوع: infra · شاخه: `claude/q1-bourse-route-d` · برپایه‌ی main (`8f1daf601`)
- چرا: این شاخه تازه‌سازی `bourse.html` را از همان دریافت کارت ظهر ساخته بود. پیش از پایان کار، CL-2026-12-23-01 با دستور تازه‌تر مدیر روی main نشست و همین صفحه را از `market/bourse/live.json` تازه می‌کند. دو نویسنده برای یک صفحه با هم تداخل دارند؛ نسخه‌ی main نگه داشته شد.
- کنار گذاشته شد: `session.json`، `scripts/tse/refresh.py`، گزینه‌ی `--bourse-only` و مرحله‌ی صفحه در `bourse.yml`. نسخه‌ی کامل آن در کامیت `8349486e6` همین شاخه می‌ماند.
- آنچه برای ادغام می‌ماند:
  - `.github/workflows/bourse.yml`: وقتی دروازه اجرا را رد می‌کند، مرحله‌ی ساخت کارت دیگر اجرا نمی‌شود (در GitHub مقدار خالی با `'0'` برابر است). اجراهای 51184722103 و 51130002491 روی main به همین دلیل خطا دادند. شرط و زمان ارسال تلگرام تغییر نکرده است.
  - `scripts/tse/common.py` (تازه) و `scripts/tse/fetch.py`: دریافت خالی یا کمتر از نصف، جای `marketwatch.json` را نمی‌گیرد.
- آزمون: نگهبان با ۰، یک‌سوم و همه‌ی ردیف‌ها؛ `bourse.html` و `bourse.en.html` در ۳۲۰، ۳۹۰، ۷۶۸ و ۱۴۴۰: سرریز ۰، خطای کنسول ۰. رد شدن دروازه هنوز در اجرای واقعی دیده نشده است.
- اثر روی سایت زنده و تلگرام: ندارد.
- وضعیت بازبینی: approved (مدیر، ۲۳ دسامبر)

### CL-2026-12-23-01 — داده‌ی نزدیک به زنده برای صفحه‌ی بورس
- نوع: infra (استثنای FREEZE با دستور صریح مدیر، ۲۳ دسامبر ۲۰۲۶: «هر چه صلاح می‌دانی انجام بده»)
- چرا: `bourse.html` از ۲۶ آبان به‌روز نشده بود، چون فقط از TSETMC پر می‌شد و TSETMC به ماشین‌های GitHub جواب نمی‌دهد.
- چه تغییر کرد:
  - `scripts/bourse/live.py` (تازه): TSETMC و اگر جواب نداد ره‌آورد ۳۶۵؛ خروجی `market/bourse/live.json` (قیمت، تغییر روز، ارزش معامله، شاخص کل، هم‌وزن و فرابورس). تاریخ جلسه از خود منبع می‌آید. پاسخ خالی، ناقص یا قدیمی‌تر فایل را عوض نمی‌کند.
  - `.github/workflows/bourse-live.yml` (تازه): یک اجرا در کل جلسه‌ی معاملاتی (شنبه تا چهارشنبه، ۸:۳۰ تا ۱۳:۱۰ تهران)، هر ۲٫۵ دقیقه یک دریافت. هر پاسخ تازه به شاخه‌ی `live-data` می‌رود و فقط یک بار در پایان جلسه به main (هر push به main ساخت در حال اجرای سایت را لغو می‌کند). به تلگرام چیزی نمی‌فرستد.
  - `bourse-live.js` (تازه) و `scripts/bourse_hall.py`: صفحه در مرورگر فایل را می‌خواند (از سایت و از شاخه‌ی `live-data`، هر کدام تازه‌تر بود) و خط تاریخ، شاخص، نمای بازار، تغییر روز ده شرکت بزرگ و جست‌وجو را تازه می‌کند. خود صفحه هم در ساخت بعدی از همین فایل ساخته می‌شود. نام منبع و نوع قیمت (پایانی یا آخرین معامله) روی صفحه نوشته می‌شود.
- دست نخورد: کارت تلگرام بورس (`bourse.yml`، `scripts/bourse/fetch.py`، `build.py`)، `pages.yml`، قالب و بقیه‌ی صفحه‌ها. شاخه‌ی `claude/q1-bourse-route-d` ادغام نشده است.
- شمارش مثل کارت تلگرام (تصمیم مدیر، ۲۳ دسامبر): نمادهای مثبت و منفی، ارزش معاملات و سه فهرست برتر فقط بورس و فرابورس (flow 1 و 2)، بدون بازار پایه؛ نمادهای بازار پایه با قیمتشان در جست‌وجو می‌مانند. با فایل ۲۱ دسامبر: ۴۳۳ · ۱۵۰.
- حد: زنده‌ی لحظه‌ای نیست؛ تأخیر معمول ۳ تا ۱۰ دقیقه. ره‌آورد نشانی عمومی یک سایت است و قراردادی پشتش نیست.
- آزمون: صفحه با فایل شبیه‌سازی‌شده در مرورگر (فارسی و انگلیسی، با و بدون شاخه‌ی live-data)؛ دریافت واقعی روی GitHub در شاخه‌ی `claude/eager-wright-9ojgwd`.
- وضعیت بازبینی: pending

### CL-2026-12-21-04 — کارت بورس تلگرام: منبع جایگزین و روشن شدن دوباره
- نوع: infra
- چرا: درخواست مدیر، ۲۱ دسامبر. از ۱۶ دسامبر TSETMC به ماشین‌های GitHub جواب نمی‌داد (timeout) و workflow «Tehran exchange midday summary» هم از ۱۹ دسامبر دستی غیرفعال بود.
- چه تغییر کرد: `scripts/bourse/fetch.py` اول TSETMC و اگر جواب نداد ره‌آورد ۳۶۵ را می‌خواند و فقط داده‌ی جلسه‌ی همان روز را می‌پذیرد. قیمت ره‌آورد «آخرین معامله» است و `build.py` همین را روی کارت می‌نویسد. `bourse.yml`: شروع پس از گزارش قیمت ظهر، انتظار تا ۱۴:۰۰، یک ارسال در روز (`market/bourse/posted.json`) تا ۲۱:۳۰، و تا ۵ تلاش روی ماشین‌های دیگر.
- اثر روی سایت زنده: ندارد. شاخه‌ی `claude/q1-bourse-route-d` (تازه شدن خودکار bourse.html) ادغام نشده و پیش از ادغام باید با این نسخه هماهنگ شود.
- آزمون: اجرای کامل روی GitHub بدون ارسال؛ ۷۲۳ نماد، شاخص کل ۱۰٬۴۱۹٬۸۸۰ برابر گزارش خبرگزاری‌ها.
- وضعیت بازبینی: pending

### CL-2026-12-23-04 — شناسه‌ی یکتا برای کارت کتاب‌ها
- نوع: fix · شاخه: `claude/q1-book-ids`
- مشکل: ۶۲۵ شناسه در `books.html` و `books.en.html` دو بار آمده بود (کارت فارسی و انگلیسی)؛ لینک مستقیم در صفحه‌ی انگلیسی به کارت فارسی می‌رفت.
- چه تغییر کرد: `scripts/books/library.py` و `scripts/build_en_pages.py`. در هر صفحه کارتِ زبان همان صفحه شناسه‌ی ساده را دارد و کارت زبان دیگر پسوند `-en` یا `-fa` می‌گیرد. در خود دو صفحه فقط شناسه‌ها عوض شد. نشانی هیچ صفحه‌ی کتابی تغییر نکرد و لینک‌های `books.html#نام-کتاب` همچنان کار می‌کنند.
- آزمون: شناسه‌ی تکراری ۰ در هر دو صفحه؛ ۴ کتاب در ۳۲۰، ۳۹۰، ۷۶۸ و ۱۴۴۰: لینک مستقیم کتاب درست را باز می‌کند و با تعویض زبان روی همان کتاب می‌ماند؛ سرریز ۰، خطای کنسول ۰.
- ادغام: main در این میان چهار خلاصه‌ی تازه گرفت (197bd24)؛ هر دو صفحه با سازنده‌های تازه از داده‌ی main بازسازی شدند (۶۳۰ کتاب)؛ شناسه‌ی تکراری دوباره شمرده شد: ۰ و ۰.
- وضعیت بازبینی: approved (مدیر، ۲۳ دسامبر)

### CL-2026-12-21-03 — پیوندهای درون‌متنی گزارش اقتصاد یلدا
- در نسخه‌های فارسی و انگلیسی قیمت‌ها، آموزش، درس تورم، اقتصاد خانوار، پسته، هزینه زندگی، شاپرک و ایرانیان خارج از کشور، پیوند مرتبط به گزارش یلدای ۱۴۰۵ اضافه شد. شش مقصد درون‌صفحه‌ای برای دسترسی مستقیم به بخش‌های مرتبط در هر زبان.
- بررسی مقصد، زبان و نمایش در چهار عرض. بدون تغییر در قالب‌ها، قیمت‌ها، برنامه‌های خودکار یا ترتیب خبرهای صفحه اول.

### CL-2026-12-23-05 — آمار خصوصی و برچسب لینک‌های تلگرام
- نوع: infra · شاخه: `claude/q1-private-stats-utm`
- آمار: `gsc.yml` دیگر اجازه‌ی نوشتن در این مخزن را ندارد. خروجی به پوشه‌ی `gsc/` در یک مخزن خصوصی می‌رود؛ نام مخزن در متغیر `GSC_DATA_REPO` و کلید آن در Secret `GSC_DATA_TOKEN`. اگر یکی تنظیم نشده باشد یا مخزن خصوصی نباشد، چیزی دریافت نمی‌شود. عدد مخاطب در لاگ عمومی هم چاپ نمی‌شود. تاریخچه از فایل فعلی ادامه پیدا می‌کند.
- فایل‌های قبلی `data/seo/gsc/` حذف نشدند و هنوز در این مخزن و روی خود سایت (`ditoman.com/data/seo/gsc/`) عمومی‌اند؛ `scripts/seo/week1.json` هم چند عدد قدیمی دارد. به تصمیم مدیر، پس از نخستین اجرای موفق در شاخه‌ای جدا از main برداشته می‌شوند.
- تلگرام: `scripts/tg_utm.py` (تازه) به هر لینک ditoman.com برچسب `utm_campaign=<مجموعه>-<تاریخ انتشار>` می‌دهد، مانند `movers-2026-12-22`. مجموعه‌ها: movers، book، press، world، calendar، overnight، shorts، lesson، startup-lesson، prices، نام پوشه‌ی مجموعه (tarif)، lights-on و در بقیه‌ی گزارش‌ها report. هنگام ارسال اعمال می‌شود؛ فایل‌های `telegram/` و پست‌های ارسال‌شده تغییر نمی‌کنند. اگر برچسب‌زدن خطا بدهد، پست با لینک ساده می‌رود.
- در `telegram.yml`، `telegram-edit.yml`، `telegram-admin.yml` و `scripts/tg_admin.py`، و کپشن گزارش قیمت در `daily-report.yml` (متن کپشن همان است). کارت بورس لینکی به سایت ندارد و دست نخورد.
- هم‌زمان رفع شد: لینک‌هایی که از پیش برچسب داشتند دو «?» می‌گرفتند (۱۶۱ مورد در پست‌های موجود).
- آزمون: `scripts/test_tg_utm.py`؛ مقایسه روی ۴۹۷ پست موجود، ۱٬۰۷۹ لینک، هر لینک یک برچسب؛ ۳ پست به‌خاطر برچسب بلندتر از مرز طول می‌گذشتند و ۳ پست برعکس. مرحله‌ی ارسال با تلگرام ساختگی. صفحه‌ای تغییر نکرده است.
- مخزن خصوصی، متغیر و Secret را مدیر ساخته است (۲۳ دسامبر).
- وضعیت بازبینی: approved (مدیر، ۲۳ دسامبر)

### CL-2026-12-21-02 — گزارش اقتصاد شب یلدا ۱۴۰۵
- محتوای فارسی و انگلیسی، نسخهٔ مصور PDF و ماشین‌حساب همراه گزارش در پوشهٔ تصویر همین مطلب، با تأیید انتشار سایت.
- نشانی yalda-night-economy-1405.html و نسخهٔ انگلیسی آن. داده‌های تألیفی در data/series/standalone/yalda-night-economy-1405 و مشخصات تصویر در data/photos.json ثبت شد. قالب و برنامه‌های خودکار دست‌نخورده‌اند.
- بررسی دو زبان، نمایش روی گوشی و رایانه، لینک‌های داخلی و محاسبات سبد. پست تلگرام جداگانه در اختیار مدیر است.

### CL-2026-12-21-01 — گزارش تازه: برق پرتغال در سال ۲۰۲۷
- نوع: content (گزارش فارسی و انگلیسی + PDF + پست تلگرام)
- کامیت(ها): با دستور صریح مدیر (SMA) برای انتشار در سایت و تلگرام، ۲۱ دسامبر ۲۰۲۶.
- منبع: بسته‌ی «Ditoman-Claude-3-News» (متن بازبینی‌شده‌ی ۲۱ دسامبر). روش `data/series/standalone`.
- چه تغییر کرد: `portugal-power-bill-2027.html` و `.en.html`؛ `pdf/portugal-power-bill-2027.pdf`؛ عکس‌های آرشیوی با اعتبار و مجوز در `data/photos.json` و `data/editorial.json`؛ کارت classic؛ `social/portugal-power-bill-2027/`.
- پست تلگرام دو خبر دیگر همان بسته: `iran-research-tech-expo-1405` و `walking-economy-iran-inactivity-cost` (صفحه‌های سایت دست نخورد).
- وضعیت بازبینی: approved (مدیر، ۲۱ دسامبر ۲۰۲۶)

### CL-2026-12-23-09 — برداشتن فایل‌های قدیمی آمار از مخزن عمومی
- نوع: cleanup · شاخه: `claude/q1-remove-old-stats` · به تصمیم مدیر، ۲۳ دسامبر
- چه تغییر کرد: `data/seo/gsc/analytics.json`، `history.json`، `latest.json` و `scripts/seo/week1.json` حذف شدند. هیچ برنامه یا صفحه‌ای به آن‌ها نیاز ندارد.
- پیش‌نیاز انجام شد: اجرای 51252922239 در مخزن خصوصی ذخیره کرد و تاریخچه را ادامه داد (۲۱ روز).
- تاریخچه‌ی git بازنویسی نشد؛ نسخه‌های قبلی در کامیت‌های قدیمی همچنان دیده می‌شوند.
- وضعیت بازبینی: approved (مدیر، ۲۳ دسامبر)

### CL-2026-12-20-02 — گزارش تازه: ایرانِ بیرون از ایران (جامعه، چراغ روشن ایران)
- نوع: content (گزارش فارسی و انگلیسی + PDF + پست تلگرام)
- کامیت(ها): شاخه‌ی `claude/iran-beyond-iran-diaspora`، با دستور صریح مدیر (SMA) برای انتشار امروز در سایت و تلگرام، ۲۰ دسامبر ۲۰۲۶.
- منبع: بسته‌ی «Iran-Guide» (ایرانِ بیرون از ایران، ۲۰ دسامبر). روش `data/series/standalone`.
- چه تغییر کرد: `iran-beyond-iran-diaspora.html` و `.en.html`؛ `pdf/iran-beyond-iran-diaspora.pdf`؛ تصویر شاخص مفهومی ساخته‌ی هوش مصنوعی (برچسب‌دار) در `data/editorial.json`؛ پنج عکس آرشیوی ویکی‌مدیا درون متن با اعتبار و مجوز؛ کارت classic؛ `social/iran-beyond-iran-diaspora/`؛ پیوند دوطرفه در پرونده‌ی مپنا، فولاد مبارکه و کیسون (`related`).
- افزوده‌ی تحریریه: بخش «نقشه، نه شمار» (مقایسه با ترکیه، پاکستان، عراق، افغانستان و عربستان، به ازای هر ۱۰۰ ساکن)، سرانه‌ی تولید عبیدی، پیوندهای درونی به ۱۵ صفحه‌ی سایت.
- نکته‌ی فنی: نوع `concept` در `data/photos.json` صفحه‌ی اعتبار عکس‌ها را در `build_front.py` می‌شکند (KeyError)؛ به همین دلیل این گزارش در photos.json ثبت نشد. رفع آن تغییر اسکریپت است و منتظر تصمیم مدیر.
- دست نخورده: پنج شرکت بی‌پرونده (عبیدی، توکاریل، حمل‌ونقل خلیج فارس، تایدواتر، کشتیرانی) هنوز صفحه‌ی شرکت ندارند.
- وضعیت بازبینی: approved (مدیر، ۲۰ دسامبر ۲۰۲۶)

### CL-2026-12-20-01 — گزارش تازه: آب معدنی ایران از سبلان تا بازار ۱۵ همسایه
- نوع: content (گزارش فارسی و انگلیسی + PDF + پست تلگرام)
- کامیت(ها): شاخه‌ی `claude/iran-bottled-water-industry`، با دستور صریح مدیر (SMA) برای انتشار در سایت و تلگرام، ۲۰ دسامبر ۲۰۲۶.
- منبع: بسته‌ی «Ditoman-Iran-Bottled-Water» (۲۰ دسامبر). متن خبر از نو نوشته نشد؛ روش `data/series/standalone`.
- چه تغییر کرد: `iran-bottled-water-industry.html` و `.en.html`؛ `pdf/iran-bottled-water-industry.pdf` (همان PDF بسته، ۴۸ صفحه با پیوست ۱۰۰ شرکت)؛ عکس شاخص سبلان (Farid Atar، CC BY 3.0، آرشیوی، از ۱۲۸۰ بزرگ‌نمایی شده) در `data/photos.json` و `data/editorial.json`؛ شش عکس درون‌متنی ویکی‌مدیا با اعتبار و مجوز؛ کارت classic؛ `social/iran-bottled-water-industry/`.
- اصلاح تحریریه: اشاره به «اطلس همراه» (منتشرنشده) به پیوست PDF برگشت؛ یک جمله‌ی اطلس حذف شد؛ پیوند رادیو فردا در جدول سرانه با منبع همان ادعا (آسان‌نیوز، خرداد ۱۴۰۲) جایگزین شد.
- دست نخورده: صفحه‌های ۱۰۰ شرکت (نوبت چهارشنبه)، پوشه‌ی private بسته.
- وضعیت بازبینی: approved (مدیر، ۲۰ دسامبر ۲۰۲۶)

### CL-2026-12-18-15 — حساب رسمی اینستاگرام رسانه: ditoman.media
- نوع: fix (لینک) — استثنای FREEZE با دستور مدیر، ۱۸ دسامبر ۲۰۲۶
- کامیت(ها): شاخه‌ی `claude/q1-instagram-link`، ادغام در main با تأیید مدیر (۱۸ دسامبر ۲۰۲۶).
- چرا: حساب رسمی اینستاگرام رسانه `instagram.com/ditoman.media` است. `ditoman.tmn` حساب توکن است.
- چه تغییر کرد:
  - منبع سازنده، تا ساخت‌های بعدی برنگردد:
    - `scripts/nav_v2.py`: منوی کانال‌ها و فوتر.
    - `scripts/build_front.py`: دو جا در صفحه‌ی اول.
    - `scripts/build_seo.py`: `sameAs` سازمان.
    - `join-bar.js`: نوار «دنبال کنید».
  - ۲۴۲۸ صفحه در هر ده زبان، ۸۴۶۵ لینک: فارسی ۹۹۴، انگلیسی ۹۹۴، هر یک از هشت زبان دیگر ۵۵. منو، فوتر، ردیف «با هم دنبال می‌کنیم / Follow along» زیر گزارش‌ها، دکمه‌های صفحه‌ی آموزش، و `sameAs` در داده‌ی ساختاریافته‌ی سازمان. فقط نشانی لینک عوض شد.
- ditoman.tmn می‌ماند:
  - در ردیف «لینک‌های رسمی» توکن (`a.olink`، بخش قرارداد) در `tmn.html` و `tmn.en.html`، یک لینک در هر کدام.
  - همان ردیف در هشت نسخه‌ی دیگر صفحه‌ی توکن (`tmn.ar/de/es/fr/pt/ru/tr/zh.html`)، چون همان اشاره‌ی صریح به حساب توکن است.
  - بقیه‌ی لینک‌های اینستاگرام صفحه‌ی توکن (منو، فوتر، sameAs) به ditoman.media رفتند.
- دست نخورده:
  - `telegram/`: ۶ اشاره در ۴ فایل؛ پست‌های فرستاده‌شده‌اند. `feed.json` در صفحه‌ی «تازه‌ها» نشان داده می‌شود، پس متن دو پست قدیمی همان ditoman.tmn را نشان می‌دهد.
  - `preview/`: ۴۷۰ اشاره در ۲۴۶ پیش‌نمایش طراحی قدیمی.
- آزمون: پس از ساخت دوباره‌ی منو و فوتر (`build_chrome.py`، `build_nav.py`) فقط همان ۱۰ لینک توکن ditoman.tmn ماند. همه‌ی بلوک‌های ld+json معتبرند.
- پیش از ادغام، به دستور مدیر:
  - هم‌گامی با main. دو گزارش تازه‌ی main هنوز ditoman.tmn داشتند (`sameAs`، منو، ردیف «با هم دنبال می‌کنیم / Follow along» و فوتر، چهار لینک در هر صفحه): `ai-video-lie-detector-fact-check-2026` و `iran-turkey-gulf-education-konkur-ai-2026`، فارسی و انگلیسی، ۱۶ لینک به ditoman.media رفت.
  - الگوها: در `coordination/` و `scripts/` هیچ الگو یا نمونه‌ای نشانی ditoman.tmn نداشت؛ سازنده‌ی کتاب‌ها ردیف را از صفحه‌ی موجود کپی می‌کند که حالا درست است. یک سطر راهنما در `coordination/DESIGN_SYSTEM.md` (بخش رابط کاربری) اضافه شد.
  - `scripts/publish_check.py` (استثنای FREEZE با دستور مدیر): هشدار، بدون توقف، برای ditoman.tmn در هر صفحه‌ی ریشه بیرون از ده صفحه‌ی `tmn*.html`؛ در گزارش عادی (`warnings` در `data/publish-log.json` و `::warning` در Actions) و در دروازه‌ی تلگرام برای فایل‌های پست.
- شمارش پس از ادغام: فقط ده صفحه‌ی `tmn.html`، `tmn.en.html`، `tmn.ar/de/es/fr/pt/ru/tr/zh.html`، هر کدام یک لینک.
- وضعیت بازبینی: approved (مدیر، ۱۸ دسامبر ۲۰۲۶)، در main

### CL-2026-12-18-14 — عنوان و توضیح دیوار با متن صفحه می‌خواند
- نوع: fix (SEO، متن)
- کامیت(ها): شاخه‌ی `claude/q1-meta-text-fix`، ادغام در main با تأیید مدیر (۱۸ دسامبر ۲۰۲۶).
- چرا: دستور مدیر، ۱۸ دسامبر: عنوان باید با متن صفحه بخواند. در متن `divar.html` چیزی درباره‌ی مدل درآمدی نیست و آمار صفحه از «گزارش عملکرد ۱۴۰۰» است.
- چه تغییر کرد: `scripts/meta.json`، فقط `divar.html` فارسی. عنوان: «دیوار (divar.ir) چیست؟ معرفی، خدمات و تاریخچه | دیتومان» (۵۵ نویسه). از توضیح «مدل درآمدی» حذف شد و «آمار گزارش ۲۰۲۲» شد «آمار گزارش عملکرد ۱۴۰۰» (۱۴۸ نویسه).
- انگلیسی (`divar.en.html`)، به دستور مدیر روی همین شاخه: عنوان «Divar Iran: Classified Ads, Services and History | Ditoman» (۵۸ نویسه). از توضیح «business model» حذف شد و «2022 reported figures» شد «1400 annual report figures» (۱۵۲ نویسه).
- بی تغییر: `usd-price.html`. صفحه تغییر یک هفته را در جدول تغییرها نشان می‌دهد (مثلاً «یک هفته −۱٫۵٪»)، پس «هفتگی» در توضیح درست است.
- تصمیم مدیر، همان روز: سه جلد کتاب (Hooked، Venture Deals، The Founder's Dilemmas) مربع نمی‌شوند، چون قالب ۱۶:۹ تأییدشده است. عکس‌های ۱۶:۹ فشرده نمی‌شوند و آزمون کیفیت جلد عوض نمی‌شود.
- وضعیت بازبینی: approved (مدیر، ۱۸ دسامبر ۲۰۲۶)، در main

### CL-2026-12-18-12 — Search upkeep سبک: اجرای کامل فقط شبانه، پیوندها موازی
- نوع: fix (انتشار)
- کامیت(ها): شاخه‌ی `claude/q1-upkeep-light`، ادغام در main با دستور مدیر (۱۸ دسامبر ۲۰۲۶، «همه‌ی کارهای باقی‌مانده در همین نشست»).
- چرا: هر بار که فهرست واژه‌ها، صفحه‌های مقصد (مثلاً یک پرونده‌ی شرکت تازه) یا خود اسکریپت عوض می‌شد، پیوندهای درون متن روی همه‌ی صفحه‌ها دوباره ساخته می‌شد: ۱۶ تا ۱۸ دقیقه فقط این مرحله، کل اجرا ۲۷ تا ۲۸ دقیقه، و انتشار گزارش تازه در این فاصله commit را به تعارض می‌کشاند.
- چه تغییر کرد:
  - `scripts/build_links.py`: حالت تازه‌ی `--light`. فقط صفحه‌های تغییرکرده از آخرین کامیتی که پیوند خورده، حتی وقتی واژه‌ها، مقصدها یا اسکریپت عوض شده باشند؛ در این حالت اثر انگشت قبلی نگه داشته می‌شود تا اجرای شبانه همه‌ی صفحه‌ها را دوباره پیوند بزند. اجرای کامل (بی گزینه) صفحه‌ها را موازی پیوند می‌زند (یک پردازه برای هر CPU، حداکثر ۸)؛ خروجی بایت‌به‌بایت همان اجرای یک‌پردازه‌ای است.
  - `.github/workflows/seo.yml`: push، اجرای چهارساعته و اجرای دستی = `--light`. اجرای کامل فقط شبانه، `23 1 * * *` (۰۱:۲۳ UTC، ۰۴:۵۳ تهران)، یا دستی با `full=true`. سقف ۴۵ دقیقه برای هر اجرا (`timeout-minutes`).
  - به انتشار Pages دست زده نشد: Search upkeep هیچ انتشاری را لغو نمی‌کند. لغوهایی که در فهرست اجراها دیده می‌شوند کار خود GitHub Pages است: وقتی push تازه‌تری برسد، ساخت قبلی را کنار می‌گذارد و آخرین نسخه منتشر می‌شود.
- آزمون: اجرای کامل اسکریپت قبلی و اسکریپت تازه روی دو نسخه‌ی جدا از main `18e2642d`: همه‌ی صفحه‌ها بایت‌به‌بایت یکسان (۱۱۸۳۹ پیوند روی ۱۴۶۶ صفحه)؛ فقط اثر انگشت در `links-state.json` فرق دارد، چون هش اسکریپت در آن است. روی این ماشین ۴ هسته‌ای، با هم و هم‌زمان: قبلی ۳۳ دقیقه، تازه ۸ دقیقه و ۴۱ ثانیه. `--light` با اثر انگشت متفاوت: ۱ ثانیه و اثر انگشت قبلی ماند. اجرای کامل روی GitHub پیش از این تغییر (`50269198833`): پیوندها ۲۰ دقیقه و نیم، کل اجرا ۲۸ دقیقه.
- نقطه‌ی بازگشت: کامیت پیش از ادغام روی main.
- وضعیت بازبینی: approved (مدیر، ۱۸ دسامبر ۲۰۲۶)، در main

### CL-2026-12-18-13 — پاک‌سازی SEO: عنوان‌های بلند، پنج صفحه‌ی کم‌کلیک، فشرده‌سازی عکس‌های سنگین
- نوع: fix (SEO)
- کامیت(ها): همان شاخه‌ی `claude/q1-upkeep-light`.
- چه تغییر کرد:
  - `scripts/build_seo.py`: `cap_title`. فقط صفحه‌های فارسی و انگلیسی. عنوان بالای ۶۵ نویسه اول نام برند انتهایش (« | دیتومان»، « | Ditoman» و مانند آن) را از دست می‌دهد. خلاصه‌ی کتاب انگلیسی اگر هنوز بلند باشد، فقط نام کتاب را نگه می‌دارد («Book summary: X»). هیچ واژه‌ی تازه‌ای نوشته نمی‌شود. ۴۶۵ صفحه کوتاه می‌شوند؛ ۱۳۶ صفحه هنوز بالای ۶۵ نویسه‌اند و بازنویسی دستی نشدند (قاعده‌ی «بی بازنویسی انبوه»).
  - `scripts/meta.json`: عنوان و توضیح پنج صفحه با بیشترین نمایش و بی کلیک در Search Console، ۲۸ روز تا ۱۷ دسامبر: `divar.html` (۳۴۸ نمایش)، `snapp.en.html`، `cinnagen-pharma.en.html`، `usd-price.html`، `bank-sepah.en.html`. فقط با واقعیت‌های همان پرونده‌ها؛ دیوار و اسنپ صریحاً می‌گویند «سایت رسمی نیست».
  - ۴۱ عکس سنگین که در صفحه‌ها نشان داده می‌شوند، با همان ابعاد، دوباره فشرده شدند: WebP با کیفیت ۸۰، JPEG با کیفیت ۸۲. فقط وقتی حجم دست‌کم ۲۵٪ کم شد. در مجموع ۲۹٫۸ مگابایت کمتر. نمونه: `social/not-your-fault/post.webp` از ۲٫۰ به ۰٫۳ مگابایت. دروازه‌ی کیفیت جلد روی همه گذشت. عکس‌هایی که دروازه نمی‌پذیرد، فشرده نشدند (`card.webp` و `post.webp` غیرمربع، از جمله جلد کتاب‌ها). پوشه‌ی `telegram/` و تصویرهای برنامه‌های زمان‌بندی‌شده (`press/`، `world/`) دست نخوردند.
- بررسی‌شده و بدون تغییر: پیوند شکسته روی صفحه‌های منتشرشده ۰؛ sitemap با ۱۹۶۶ نشانی، بی تکرار، بی صفحه‌ی noindex؛ canonical خودارجاع روی همه‌ی صفحه‌های قابل نمایه؛ hreflang دوطرفه؛ صفحه‌های راهنما (`guides*`، `guide-sayad-cheque`، فارسی و انگلیسی) همه noindex و بیرون از sitemap.
- وضعیت بازبینی: approved (مدیر، ۱۸ دسامبر ۲۰۲۶)، در main

### CL-2026-12-18-07 — فهرست خبر از همان منبع جست‌وجو: هر گزارش تازه NewsArticle با تاریخ، در نقشه‌ی خبر و هر دو RSS
- نوع: fix (SEO)
- کامیت(ها): شاخه‌ی `claude/q1-news-discovery` (از main `c2cc7c87`)، ادغام در main با تأیید مدیر (۱۸ دسامبر ۲۰۲۶).
- چرا: `homepage_stories` در `scripts/build_seo.py` فقط کارت‌های co-card بخش stories در classic.html را می‌خواند؛ ۱۳ گزارش بی کارت (نوع `report` در جست‌وجو) WebPage بودند، datePublished نداشتند و در news-sitemap.xml، feed.xml و feed.en.xml نبودند. دستور مدیر، ۱۸ دسامبر.
- چه تغییر کرد:
  - `scripts/build_search.py`: قاعده‌ی نوع صفحه در تابع `classify` آمد و `news_pages()` همه‌ی صفحه‌های `story` و `report` را می‌دهد (درس، کتاب، شرکت، اطلس بازارها و صفحه‌های «ایران چه دارد» نه). نتیجه‌ی جست‌وجو همان است، جز دو گزارش: `iran-digital-economy-summit-1405` و `iran-domestic-travel-local-economy-2026` فقط به خاطر پیشوند `iran-` «ایران چه دارد» بودند؛ هر دو پوشه‌ی گزارش و برچسب دسته دارند و در iran.html نیستند. حالا `report` با دسته‌ی خودشان (اقتصاد دیجیتال، گردشگری).
  - `scripts/build_seo.py`: فهرست خبر = `news_pages()`. تاریخ فقط از `first_time` در Git، مثل قبل. کتاب‌هایی که کارت classic دارند همان داده‌ی ساختاری قبلی را نگه می‌دارند ولی وارد RSS نمی‌شوند.
  - `christine-lagarde-wef-chair`، `savor-carbon-butter`، `who-owns-the-news` (فارسی و انگلیسی): توصیف مقاله‌ی دستی بیرون از بلوک seo (با توضیح فارسی حتی در صفحه‌ی انگلیسی و تاریخ روزانه) برداشته شد؛ یکی ماند، از `build_seo` با زبان همان صفحه.
- آزمون: `build_seo.py` کامل روی main و روی شاخه. NewsArticle: ۵۱۸ ← ۵۴۸ صفحه (۱۵ گزارش × دو زبان؛ هیچ صفحه‌ای کم نشد). news-sitemap.xml: ۴۴ ← ۶۰ نشانی. feed.xml و feed.en.xml: هر کدام ۱۵ گزارش تازه (سقف ۵۰ گزارش می‌ماند، پس ۱۵ گزارش قدیمی‌تر بیرون رفتند). `classify` روی ۹۷۷ مدخل search-index.json: فقط همان دو صفحه عوض می‌شوند.
- وضعیت بازبینی: approved (مدیر، ۱۸ دسامبر ۲۰۲۶)، در main
### CL-2026-12-18-06 — بسته‌ی «اعتماد به عدد»: سکه، تقویم، حساب سود، فلش صفر، درس ۳۱، توضیح متای انگلیسی
- نوع: fix (عدد و متن)
- کامیت(ها): شاخه‌ی `claude/q1-trust-fixes` (`b0e7691a`)؛ ادغام در main با تأیید مدیر (۱۸ دسامبر ۲۰۲۶).
- چرا: دستور مدیر، ۱۸ دسامبر. فقط فارسی و انگلیسی.
- چه تغییر کرد:
  1. `prices.html` و `prices.en.html`: کارت «سکه امامی (گزارش روزانه)» تومان خام را با برچسب «میلیون تومان» نشان می‌داد. حالا مثل `ticker.js` بر 1e6 تقسیم می‌کند (عادی و last_known). همین اشکال در ۸ زبان دیگر هست و دست نخورد.
  2. `calendar.html` و `calendar.en.html`، تابع `ev`: تشخیص «ساعت کلمه‌ای» فقط حروف فارسی را می‌شمارد، نه رقم فارسی. ساعت لیسبون فارسی و ساعت‌های انگلیسی درست شد؛ «پنجشنبه» در انگلیسی «Thu» می‌شود. حالت «بعد از بسته شدن بازار» مثل قبل است.
  3. `prices.html#profit` و انگلیسی، تابع `isoOf`: روز نامعتبر (۳۱ در ماه ۳۰ روزه، ۳۰ اسفند در سال غیرکبیسه) و تاریخ آینده دیگر بی‌صدا عوض نمی‌شوند: پیام خطا کنار همان فیلد، بدون عدد.
  4. `scripts/build_front.py` (`market_numbers`): تغییر صفر نشان خنثی بی‌فلش (`fp-chg fl`، رنگ #5C5248 در `theme.css`)؛ داده‌ی ناموجود یا نامعتبر بی‌نشان؛ مثبت ▲ و منفی ▼ مثل قبل.
  5. `lesson31.html`، `lesson31.en.html` و منبع `scripts/lessons/data/lesson31.py`: «این کلمه‌ها همان کلیدند» دقیق شد (عبارت بازیابی + گذرواژه‌ی اختیاری ← seed ← کلیدهای خصوصی). خلاصه، هدف درس و پاسخ پرسش ۱ هماهنگ شد. پنج پرسش ماند.
  6. `scripts/meta.json`: توضیح انگلیسی دست‌نوشته برای `index`، `iran-industry-companies`، `ai-health-early-detection` و `why-songs-get-stuck-in-your-head`؛ همه زیر ۱۵۵ نویسه و بریده‌نشده. سر همان چهار صفحه‌ی `.en.html` با خروجی سازنده هم‌خوان شد.
- آزمون‌ها: سکه ۲٬۵۰۰٬۰۰۰ تومان = «2.5 میلیون تومان» / «2.5 M toman» در هر دو حالت. PPI در ۱۵ دسامبر: تهران ۱۷:۰۰، لیسبون ۱۳:۳۰ در هر دو زبان؛ «پنجشنبه ۱۶:۴۵» و ورودی لاتین سالم. حساب سود: ۳۱ مهر و ۳۰ اسفند ۱۴۰۴ پیام خطا، ۳۰ اسفند ۱۴۰۳ (کبیسه) عدد، تاریخ آینده پیام خطا. صفحه‌ی اول: ۰٪ بی‌فلش، ۱٫۲۱٪ ▲. ۳۲۰، ۳۹۰، ۷۶۸ و ۱۴۴۰ برای هشت صفحه: بی اسکرول افقی، بی خطای صفحه.
- وضعیت بازبینی: approved (مدیر، ۱۸ دسامبر ۲۰۲۶)، در main
### CL-2026-12-18-05 — Search upkeep کوتاه شد: پیوندهای درون متن فقط روی صفحه‌های تغییرکرده
- نوع: perf (workflow)
- کامیت(ها): شاخه‌ی `claude/q1-upkeep-fast-links` (`ae5456c1`)؛ ادغام در main با تأیید مدیر (۱۸ دسامبر ۲۰۲۶). شماره‌ی ۰۴ را دو ورودی دیگر گرفته بودند؛ این ورودی ۰۵ شد.
- چرا: گام «Cross-links in the text» هر بار همه‌ی ۲٬۴۱۵ صفحه را از نو پیوند می‌داد و ۱۸ تا ۳۰ دقیقه طول می‌کشید. گزارش‌هایی که در این فاصله به main می‌رسیدند commit پایان اجرا را با تداخل روبه‌رو می‌کردند (۱۸ دسامبر، ۰۴:۳۵ UTC). دستور مدیر، ۱۸ دسامبر.
- چه تغییر کرد:
  - `scripts/build_links.py`: حالت تازه‌ی `--changed`.
    - یک اثر انگشت از همه‌ی چیزهایی که جز متن خود صفحه پیوندها را تعیین می‌کنند ساخته می‌شود: جدول واژه‌ها و مقصدها، فهرست avoid و skip، این‌که کدام صفحه‌ی مقصد (و درس‌ها) وجود دارد، و خود اسکریپت. هر اجرا آن را در `data/seo/links-state.json` می‌نویسد.
    - اگر اثر انگشت عوض شده باشد (شرکت یا صفحه‌ی موضوعی تازه، تغییر `data/links.json`، تغییر اسکریپت)، یا ذخیره نشده باشد، یا commit پیشین «Update search metadata» پیدا نشود: اجرای کامل مثل قبل.
    - وگرنه: صفحه‌هایی که از آخرین commit «Update search metadata» عوض شده‌اند یا گام‌های قبلی همین اجرا متنشان را عوض کرده‌اند پیوند می‌گیرند. صفحه‌هایی که گام‌های قبلی فقط پیوندشان را برداشته‌اند (متن همان) همان نسخه‌ی commit‌شده را پس می‌گیرند، که دقیقاً خروجی پیوند دوباره است. بقیه دست نمی‌خورند.
  - `.github/workflows/seo.yml`: گام پیوندها `build_links.py --changed` را اجرا می‌کند و `data/seo/links-state.json` در commit پایان اجرا می‌آید.
  - اولین اجرا روی main اجرای کامل است (هنوز اثر انگشتی ذخیره نشده) و از دومی کوتاه می‌شود.
- آزمون‌ها (روی نسخه‌ای از main، با همان گام‌های پیش از پیوند که Search upkeep اجرا می‌کند):
  - اجرای کامل: ۲۸ دقیقه و ۳۶ ثانیه؛ ۱۱٬۷۹۸ پیوند روی ۱٬۴۵۵ صفحه.
  - `--changed` از همان نقطه: ۳۵ ثانیه؛ ۴۱ صفحه پیوند گرفت، ۸۷۵ صفحه همان نسخه‌ی commit‌شده را پس گرفت.
  - هر ۲٬۴۱۵ صفحه با خروجی اجرای کامل بایت به بایت یکی است.
  - اجرای کامل خودکار: با تغییر `data/links.json`، با نبود یک صفحه‌ی مقصد، و بدون اثر انگشت ذخیره‌شده. با برگرداندن `links.json`، دوباره فقط صفحه‌های تغییرکرده.
- وضعیت بازبینی: approved (مدیر، ۱۸ دسامبر ۲۰۲۶)، در main
### CL-2026-12-18-08 — شش اصلاح کوچک: کوکی، یادداشت داخلی، پنج کتاب، «Ditoman's view»، برچسب «معرفی و نقد»، سکه در ۸ زبان
- نوع: fix (متن و داده)
- کامیت(ها): شاخه‌ی `claude/q1-small-fixes` (از main `1f975c39`)، ادغام در main با تأیید مدیر (۱۸ دسامبر ۲۰۲۶).
- چرا: دستور مدیر، ۱۸ دسامبر.
- چه تغییر کرد:
  - الف. `editorial.html` و `editorial.en.html`: جمله‌ی «آمار بازدید را بدون کوکی… می‌شماریم» نادرست بود (همه‌ی صفحه‌ها Google Analytics دارند). حالا: «برای شمارش بازدید از Google Analytics استفاده می‌کنیم که کوکی می‌گذارد. ردیابی شخصی نداریم و داده‌ای نمی‌فروشیم.» و برابر انگلیسی آن.
  - ب. `market/staples.json`: دو یادداشت داخلی (`note` بالایی و `market.note`، درباره‌ی بررسی و تأیید) برداشته شد. هیچ صفحه‌ای `note` را نمی‌خواند (prices، nav_v2، گزارش PDF). یادداشت‌های `sources[]` فقط کد گزارش منبع‌اند و ماندند.
  - ج. پنج کتاب atomic-habits، deep-work، grit، make-it-stick، the-self-driven-child صفحه‌ی فارسی و انگلیسی و جلد (`social/book-…/card.webp`) داشتند، ولی در `data/books/state.json` ثبت نشده بودند. با تاریخ نخستین کامیت صفحه‌ها در Git (۱۳ دسامبر ۲۰۲۶) ثبت شدند و `library.py` کارت‌ها را لینک‌دار کرد؛ کارت‌های `books.en.html` هم. ردیف جدول انگلیسی را Search upkeep (`build_en_pages`) می‌سازد.
  - د. ۲۶۷ کتاب: «the Ditoman's view section» شد «the “Ditoman's view” section»، در منبع (`scripts/books/data/*/meta.json`) و صفحه‌ها (فارسی، که متن انگلیسی را هم دارد، و انگلیسی).
  - ه. برچسب «خلاصه‌ی کامل / full summary» زیر زمان مطالعه شد «معرفی و نقد / overview and review». پایه‌ی هر ۲۸۳ کتاب می‌گوید «not the book's text» و هیچ‌کدام نمی‌گوید متن کامل خوانده شده؛ پس در همه‌ی ۲۷۹ صفحه‌ای که این برچسب را داشتند (و منبع و README) عوض شد.
  - و. `prices.{ar,de,es,fr,pt,ru,tr,zh}.html`: فقط خط کارت سکه‌ی روزانه، تقسیم بر 1e6.
- آزمون‌ها: ۳۲۰، ۳۹۰، ۷۶۸ و ۱۴۴۰: books (فارسی و انگلیسی)، editorial (هر دو)، book-igen (هر دو)، prices.ar و zh: بی اسکرول افقی، بی خطای صفحه. کارت atomic-habits به صفحه‌اش می‌رود. `staples.json` معتبر است و کارت خوراکی prices بدون تغییر.
- وضعیت بازبینی: approved (مدیر، ۱۸ دسامبر ۲۰۲۶)، در main
### CL-2026-12-18-11 — Search upkeep کوتاه: مبنای مقایسه، کامیتی که واقعاً پیوند خورده
- نوع: fix (workflow)
- کامیت(ها): شاخه‌ی `claude/q1-links-base` (از main)، ادغام در main با تأیید مدیر (۱۸ دسامبر ۲۰۲۶).
- چرا: در حالت `--changed`، مبنا آخرین کامیت «Update search metadata» بود؛ آن کامیت روی هر چیزی که در طول اجرا به main رسیده rebase می‌شود، پس صفحه‌های آن کامیت‌ها «پیوندخورده» حساب می‌شدند. ۱۸ دسامبر: اجرای ۰۸:۲۴ (۶۱۸ صفحه) به خاطر «main moved» ثبت نشد و اجرای تکرار از کامیت rebase‌شده شروع کرد؛ ۲۳ پیوند درون متن جدول books.html برنگشت.
- چه تغییر کرد: `scripts/build_links.py` در `data/seo/links-state.json` کامیتی را که پیوند داده (`linked_at`) هم می‌نویسد و اجرای بعد از همان کامیت مقایسه می‌کند (اگر جد HEAD نباشد یا نباشد، مثل قبل). اجرای اول بعد از ادغام کامل است (اسکریپت عوض شده) و books.html را هم دوباره پیوند می‌دهد.
- آزمون: با `linked_at` = کامیت پیش از ادغام small-fixes: ۶۴۷ صفحه، books.html در میان آن‌ها؛ بدون `linked_at`: رفتار قبلی.
- وضعیت بازبینی: approved (مدیر، ۱۸ دسامبر ۲۰۲۶)، در main

### CL-2026-12-18-10 — خلاصه‌ی گزارش اصلی صفحه‌ی اول روی مرز کلمه بریده می‌شود
- نوع: fix (صفحه‌ی اول)
- کامیت(ها): شاخه‌ی `claude/q1-lead-summary-cut` (از main)، ادغام در main با تأیید مدیر (۱۸ دسامبر ۲۰۲۶).
- چرا: `dek()` در `scripts/build_front.py` توضیح را با `[:170]` می‌برید و خلاصه وسط کلمه تمام می‌شد («…با منب»). دستور مدیر، ۱۸ دسامبر.
- چه تغییر کرد: تابع `clip`: متنی که جا می‌شود کامل می‌ماند؛ بلندتر از ۱۷۰ نویسه روی آخرین فاصله بریده می‌شود، ویرگول و نشانه‌ی آخر برداشته می‌شود و «…» می‌گیرد. برای فارسی و انگلیسی، گزارش اصلی و کارت اول.
- آزمون: صفحه‌ی اول فارسی: «…و سه نقش…» به جای «…با منب». انگلیسی جا می‌شود و کامل است. ۳۲۰، ۳۹۰، ۷۶۸ و ۱۴۴۰: بی اسکرول افقی، بی خطا.
- وضعیت بازبینی: approved (مدیر، ۱۸ دسامبر ۲۰۲۶)، در main
### CL-2026-12-18-09 — «تازه‌ها»: پست‌های بی‌تاریخ در نام فایل، با تاریخ نخستین کامیت در Git
- نوع: fix (فید)
- کامیت(ها): شاخه‌ی `claude/q1-feed-undated` (از main)، ادغام در main با تأیید مدیر (۱۸ دسامبر ۲۰۲۶).
- چرا: `scripts/build_feed.py` فقط فایل‌های `telegram/*.md` با پیشوند تاریخ را می‌خواند؛ ۵۱ پست فرستاده‌شده (۳ تا ۱۸ دسامبر، همه با message_id در لاگ telegram.yml) در posts.html نبودند. دستور مدیر، ۱۸ دسامبر. نام فایل‌ها عوض نشد.
- چه تغییر کرد: پست بی‌تاریخ، روز UTC کامیتی را می‌گیرد که نخستین بار آن فایل را افزود (نام‌های تاریخ‌دار هم در ۱۵۰ از ۱۵۳ مورد روز UTC را دارند) و در همان روز، به ترتیب زمان کامیت، بعد از پست‌های تاریخ‌داری که پیش از آن آمده‌اند می‌نشیند. در کلون کم‌عمق (checkout پیش‌فرض telegram.yml) تاریخچه اول کامل می‌شود؛ اگر نشود، پست‌های بی‌تاریخ مثل قبل بیرون می‌مانند و تاریخ نادرست نوشته نمی‌شود.
- آزمون: feed.json ۳۷۹ ← ۴۳۰ پست؛ هیچ پستی کم یا عوض نشد و ترتیب پست‌های قبلی همان ماند. امروز: کتاب (۰۵:۴۲) < ماسه (۰۶:۰۸) < اقتصاد دیجیتال (۰۶:۲۳). کلون کم‌عمق: تاریخچه کامل شد (حدود ۹۰ ثانیه، بعد از ارسال). posts.html و posts.en.html در ۳۲۰، ۳۹۰، ۷۶۸ و ۱۴۴۰: بی اسکرول افقی، بی خطا.
- وضعیت بازبینی: approved (مدیر، ۱۸ دسامبر ۲۰۲۶)، در main

### CL-2026-12-18-04 — گزارش رویداد اقتصاد دیجیتال ایران + ۵ پرونده‌ی شرکت تازه 
- نوع: content (گزارش ویژه + بانک شرکت‌ها)
- شاخه: `claude/ides-1405-digital-economy`؛ ادغام در main فقط با تأیید مدیر. پست تلگرام در `drafts/2026-12-18/` است و پس از زنده شدن صفحه به `telegram/` می‌رود.
- چه: گزارش دوزبانه‌ی `iran-digital-economy-summit-1405` (روش `data/series/standalone`، قالب who-controls-world-water-2026)، PDF، تصویر سردبیری (تصویرسازی آینه‌کاری با برچسب «تصویرسازی»، `editorial.json`)، تصویر تلگرام و پست اینستاگرام ۴:۵ و کپشن در `social/<slug>/`.
- بانک شرکت‌ها: پنج پرونده‌ی تازه `snapp-pay`، `digipay`، `nobitex`، `wallgold`، `zibal` (هر واقعیت با منبع؛ لوگو و عکس محصول در «هنوز تأیید نشده»). فیلد `related` در digikala، snapp و golrang به گزارش و پرونده‌های تازه. `slug` برای نوبیتکس و زیبال در `data/iran/private.json` تا در اطلس فناوری به پرونده وصل شوند.
- ساخت: build_companies، build_iran و زنجیره‌ی seo (بدون build_links کامل؛ CI روی main اجرا می‌کند). فقط فایل‌های همین کار نگه داشته شد.
- تکمیل (۱۸ دسامبر، از گزارش پژوهشی مدیر): واقعیت‌های اعلام‌شده‌ی خود شرکت‌ها (سایت رسمی، با برچسب «به گفته‌ی شرکت») در پنج پرونده؛ دیدگاه شریعتمدار (زومیت) و موضوع سخنرانی فدایی در گزارش. لوگوی رسمی هنوز نیست.
- وضعیت بازبینی: approved (مدیر، ۱۸ دسامبر ۲۰۲۶)، در main. محتوای فقط برپایه‌ی برنامه‌ی اعلام‌شده حذف شد.
### CL-2026-12-18-05 — گزارش تازه: ماسه پشت در (شبکه‌های کاهی، جوانان و برنامه قابل اندازه‌گیری)
- نوع: content (گزارش فارسی و انگلیسی)
- کامیت(ها): شاخه‌ی `claude/sand-grids-iran`، با دستور صریح مدیریت (SMA) برای انتشار، ۱۸ دسامبر ۲۰۲۶.
- چرا: گزارش ۲۳صفحه‌ای «وقتی ماسه پشت در می‌رسد» با خبر امید برای جوانان، مقایسه با چین، نقشه شرکت‌ها و دانش‌بنیان‌ها.
- چه تغییر کرد: `sand-grids-iran.html` و `.en.html`؛ کارت classic؛ عکس شاخص (Zhang 2018، CC BY 4.0، مرتبط) در `data/photos.json` و `data/editorial.json`؛ پنج عکس درون‌متنی با اعتبار نویسنده و مجوز؛ `pdf/sand-grids-iran.pdf`؛ برچسب‌ها؛ `social/sand-grids-iran/` (تلگرام و ۷ اسلاید اینستاگرام).
- محدودیت‌های اعلام‌شده در متن: شرکت بورسی با محور مهار ماسه پیدا نشد؛ برخی ادعاهای شرکت‌ها و عددهای جدول قم مستقل بازبینی نشده؛ سرانه ننوشته شد.

### CL-2026-12-18-03 — جست‌وجوی داخلی: دسته‌ی درست برای گزارش‌هایی که کارت classic ندارند
- نوع: fix (جست‌وجو)
- کامیت(ها): شاخه‌ی `claude/q1-search-report-category` (`b8b0a4cb`)، ادغام در main با تأیید مدیر (۱۸ دسامبر ۲۰۲۶، پنجره‌ی شبانه).
- چرا: `scripts/build_search.py` دسته را فقط از کارت‌های classic.html می‌گرفت؛ ۱۹ گزارش (مرندی، فناپ، داووس، مجلس اعیان، سایبرتراک، ...) «بخش سایت / Section» بودند و داووس در فهرست گزارش‌های posts.html نبود. دستور مدیر، ۱۸ دسامبر.
- چه تغییر کرد:
  - `scripts/build_search.py`: صفحه‌ای که کارت classic ندارد ولی گزارش است (`NewsArticle` یا پوشه‌ی `data/series/standalone`)، و خلاصه‌ی کتاب نیست، دسته را از برچسب خود صفحه (`lesson-badge`، بخش اول؛ «گزارش ویژه» دسته حساب نمی‌شود) و نوع تازه‌ی `report` می‌گیرد. گزارش‌های دارای کارت مثل قبل `story` با دسته‌ی کارت‌اند.
  - نوع `report` (نه `story`) عمداً است: صفحه‌ی اول، صفحه‌های دسته، اعتبار عکس‌ها، نویسندگان، `build_seo` و بررسی‌ها فقط `story` را می‌خوانند و این گزارش‌ها مثل قبل بیرون از آن‌ها می‌مانند. آزمون با `story` نشان داد صفحه‌ی اعتبار عکس‌ها با `KeyError: 'concept'` می‌ایستد.
  - ترتیب فهرست: `report` بعد از همه‌ی `story` ها؛ پس سه پیشنهاد «تازه از دیتومان» جست‌وجو همان می‌ماند.
  - فهرست گزارش‌های posts.html و posts.en.html: گزارش‌های `report` مثل گزارش‌های standalone به ترتیب زمان انتشار میان بقیه می‌آیند.
  - `search.js`: برچسب نوع `report` همان «خبر / News» است و همان امتیاز +۱ خبرها را می‌گیرد.
  - ۲۷۷ خلاصه‌ی کتاب دست نخوردند (بعداً).
- آزمون‌ها (ساخت کامل `build_search.py`، که `build_front.py --live` را هم اجرا می‌کند، روی دو نسخه‌ی main، قبل و بعد):
  - فایل‌های متفاوت فقط `search-index.json`، `posts.html`، `posts.en.html` (فقط درون بلوک report-archive) و `search.js`. صفحه‌ی اول، صفحه‌های دسته، اعتبار عکس‌ها و بقیه‌ی صفحه‌ها بایت به بایت یکی.
  - `search-index.json`: ۹۶۸ مدخل قبل و بعد؛ ۱۹ مدخل عوض شد و همه پیش‌تر «بخش سایت» بودند؛ فقط `k`، `c`، `ce`. فهرست ۱۸۰ `story` با همان ترتیب. هیچ گزارش `NewsArticle` دیگری «بخش سایت» نماند.
  - posts.html و posts.en.html: داووس چهارم (به ترتیب زمان)؛ بلاکچین، نزدک و ژاپن هم که نبودند آمدند (۱۹۸ ← ۲۰۲).
  - جست‌وجوی «مرندی» و «فناپ» در ۳۹۰ و ۱۴۴۰: «خبر · سلامت» و «خبر · بورس»؛ گزارش فناپ از ردیف سوم به اول آمد.
- دو برچسب به تصمیم مدیر همان می‌ماند: گزارش بافت «علم و فناوری»، `startup-lesson-01-cash-runway` «استارتاپ».
### CL-2026-12-18-02 — صفحه‌ی اعتبار عکس‌ها در برابر رکورد ناقص مقاوم شد (بند «ب»)
- نوع: fix (build)
- کامیت(ها): شاخه‌ی `claude/q1-home-labels-posts-cards`، همراه کار ۱؛ ادغام با همان تأیید مدیر.
- چرا: رکورد عکس گزارش دانیلا آمودی در `data/photos.json` فیلد `year` نداشت و `credits_page` در `scripts/build_front.py` با `KeyError: 'year'` می‌ایستاد. Search upkeep از ۲۲:۲۷ UTC در ۱۷ دسامبر دو بار شکست خورد. داده با بند «الف» روی main درست شد (`9cc6b51b`). این بند جلوی تکرار را می‌گیرد. دستور مدیر، ۱۸ دسامبر.
- چه تغییر کرد: در `credits_page` سه فیلد اختیاری با `.get` خوانده می‌شوند: نبود `year` به «ثبت نشده» / «not recorded» می‌رسد، نبود `licence_url` به نام مجوز بی‌لینک و نبود `source` به «Wikimedia Commons» بی‌لینک. فیلدهای لازم (`file`، `sizes`، `caption`، `author`، `licence`، `kind`) مثل قبل‌اند.
- آزمون‌ها: `credits_page` با یک رکورد بدون `year`، `licence_url` و `source`: بی‌خطا، «ثبت نشده» و «not recorded» در خروجی. `build_front.py --live` کامل با `photos.json` بدون `year` برای دانیلا آمودی: کد خروج ۰ (در این ساخت محلی آن گزارش در فهرست نبود، پس آزمون اصلی همان آزمون اول است).
- وضعیت بازبینی: approved (مدیر، ۱۸ دسامبر ۲۰۲۶)، در main همراه کار ۱

### CL-2026-12-18-01 — برچسب دسته در صفحه‌ی اول و کارت‌های صفحه‌ی «تازه‌ها»
- نوع: feature (ظاهر)
- کامیت(ها): شاخه‌ی `claude/q1-home-labels-posts-cards`، هم‌گام با main و ادغام با یک push با تأیید مدیر (۱۸ دسامبر ۲۰۲۶).
- کار ۱، صفحه‌ی اول: برچسب مشکی و طلایی به متن ساده تبدیل شد (بی‌زمینه، بی‌کادر، لینک #192B78، متن #5C5248، حدود ۱۳٫۵ پیکسل، وزن ۶۰۰). نام دسته همان دسته‌ی خود گزارش است (سلامت، خودرو، فناوری، ...)، نه بخشی که گزارش در آن قرار گرفته، و لینک مستقلی به صفحه‌ی آن دسته است؛ کارت‌ها جعبه‌ای با یک لینک کشیده‌ی تیتر شدند تا لینک داخل لینک نباشد. گزارش اصلی: «گزارش منتخب · دسته» در یک سطر. تیترها در موبایل کامل (بی «…»). سبک تازه در `theme.css` (بلوک desk-labels) است، پس با ساخت معمول home-only که فقط `<main>` را عوض می‌کند هم می‌ماند؛ `!important` مشکی و طلایی از `theme.css` و `scripts/build_front.py` برداشته شد. `scripts/home_check.py` هر دو شکل کارت را می‌خواند.
- کار ۲، `posts.html` و `posts.en.html`: هر پست یک کارت کوتاه (تاریخ، تیتر پررنگ، یک خط خلاصه، عکس کوچک در گوشه)؛ کارت به صفحه‌ی گزارش می‌رود، و اگر صفحه ندارد همان‌جا باز می‌شود؛ موبایل یک ستون، دسکتاپ دو ستون. پست‌های یک گزارش در دو روز (بخش‌ها یا ارسال دوباره) یک کارت با یک خط توضیح. صفحه‌ی انگلیسی تیتر را از عنوان انگلیسی گزارش (فهرست گزارش‌ها در همان صفحه) می‌گیرد؛ پیش‌تر فقط امضای کانال را نشان می‌داد. نشانی صفحه، `telegram/feed.json`، فهرست گزارش‌ها (report-archive) و جست‌وجو دست نخوردند.
- آزمون: ۳۲۰، ۳۹۰، ۷۶۸ و ۱۴۴۰، فارسی و انگلیسی: بی اسکرول افقی، بی خطای صفحه؛ کلیک روی عکس و تیتر به گزارش، کلیک روی دسته به صفحه‌ی دسته؛ کارت بی‌صفحه باز می‌شود؛ لینک #id یک پستِ ادغام‌شده به کارت خودش می‌رسد. `test_home_feed.py` و `home_check.py` گذشتند.
- دو اصلاح به دستور مدیر (۱۸ دسامبر)، در `posts.html` و `posts.en.html`:
  - کارت‌های پست بلافاصله بعد از عنوان و دو دکمه می‌آیند. بلوک «گزارش‌ها و آرشیو» و «کتابخانه» (report-archive) بی هیچ حذفی زیر کارت‌ها رفت؛ `build_search.py` این بلوک را میان دو نشانه‌اش در همان جا بازنویسی می‌کند، پس جایش می‌ماند. متن noscript «Browse reports below» شد.
  - یادداشت «این گزارش در کانال در N پست آمد…» دیگر روی کارت نیست (فراخوانی، تابع `note` و سبک `.pc-note` برداشته شد). گروه‌بندی پست‌های یک گزارش در یک کارت مثل قبل است.
  - آزمون: ۳۲۰، ۳۹۰، ۷۶۸ و ۱۴۴۰، فارسی و انگلیسی: بی اسکرول افقی، بی خطای صفحه، ۲۰ کارت، صفر یادداشت، فهرست گزارش‌ها و کتابخانه زیر کارت‌ها.
- برچسب‌های صفحه‌ی اول: تأیید مدیر، ۱۸ دسامبر ۲۰۲۶.
- وضعیت بازبینی: approved (مدیر، ۱۸ دسامبر ۲۰۲۶)، در main

### CL-2026-12-17-08 — قاعده‌ی push به main در PLAN-2027-Q1
- نوع: docs
- کامیت(ها): شاخه‌ی `claude/q1-publish-rules`؛ approved، در main (push شبانه‌ی ۱۷ دسامبر ۲۰۲۶).
- چه: سه قاعده‌ی مدیر (۱۷ دسامبر): یک push برای هر کار؛ ۱۵ دقیقه صبر پس از هر گزارش یا پست تلگرام؛ کارهای غیرفوری یک‌جا بین ۲۲ تا ۶ UTC.

### CL-2026-12-17-07 — تلگرام: دو پستی که با چند ثانیه فاصله push می‌شوند، هر دو و به ترتیب می‌روند
- نوع: fix (workflow)
- کامیت(ها): شاخه‌ی `claude/q1-telegram-burst` (`ea27bd2a`، `269a1fab`)؛ approved، در main (push شبانه‌ی ۱۷ دسامبر ۲۰۲۶).
- نقطه‌ی بازگشت: main هنگام ساخت شاخه.
- مشکل: `telegram.yml` گروه هم‌زمانی نداشت. دو push پشت‌سرهم دو اجرای موازی می‌ساختند. هر اجرا فقط فایل push خودش را می‌فرستد، پس تکراری نبود، اما ترتیب تضمین نبود و دو اجرا سر push کردن `feed.json` به هم می‌خوردند. گروه `concurrency` راه‌حل نیست: GitHub فقط یک اجرای منتظر نگه می‌دارد و با سه push پشت‌سرهم، اجرای وسطی را لغو می‌کند و یک پست گم می‌شود.
- تغییر (فقط `.github/workflows/telegram.yml`):
  - گام تازه‌ی «Wait for earlier posting runs»: هر اجرا تا پایان همه‌ی اجراهای قبلی همین workflow صبر می‌کند (حداکثر ۲۰ دقیقه، بعد با هشدار می‌فرستد). هیچ اجرایی لغو نمی‌شود.
  - گام فید: از آخرین main ساخته می‌شود و تا سه بار push می‌کند؛ اجرای آزمایشی یا روی شاخه چیزی push نمی‌کند.
  - ورودی آزمایشی `dry_run`: هیچ پیامی به تلگرام نمی‌رود.
- آزمون (۱۷ دسامبر، روی شاخه، بدون ارسال واقعی): سه اجرا با ۲ ثانیه فاصله (459 کند، 460 و 461 تند). ارسال‌ها: 459 در ۱۳:۰۱:۲۰ تا ۱۳:۰۲:۰۰، 460 در ۱۳:۰۲:۰۸، 461 در ۱۳:۰۲:۲۴. هر سه موفق، به ترتیب، هیچ‌کدام لغو نشد، هر کدام فقط فایل خودش. تشخیص فایل‌ها برای دو push پشت‌سرهم به‌طور محلی آزموده شد.
- اصلاح ۱۷ دسامبر (دستور مدیر): سقف انتظار ۳ دقیقه؛ اگر پرسیدن از GitHub خطا دهد، دو بار دیگر پرسیده می‌شود و بعد بی‌انتظار با هشدار می‌فرستد؛ پیش از `reset --hard` فایل‌های تغییرکرده نشان داده می‌شوند و اگر چیزی جز files.txt باشد، در `.kept/` نگه داشته و همراه اجرا بارگذاری می‌شود. ورودی آزمایشی `test_ask_error`.
- آزمون دوم (۱۷ دسامبر، شاخه، بدون ارسال): سه اجرای ۴۶۲ تا ۴۶۴ به ترتیب؛ اجرای ۵ دقیقه‌ای ۴۶۶ (۱۳:۱۶:۴۸ تا ۱۳:۲۱:۴۸) و اجرای ۴۶۷ که پس از ۳ دقیقه، ۱۳:۲۰:۰۲، با هشدار فرستاد؛ اجرای ۴۶۸ با خطای پرسش: سه تلاش، بعد ارسال فوری با هشدار. در همه‌ی اجراها «Files changed ... by the earlier steps: none».
- آزموده نشده: push واقعی به main و ارسال واقعی به کانال.

### CL-2026-12-17-09 — انتشار سایت با workflow خودمان (روی main در حالت فقط مشاهده)
- نوع: feature (workflow)
- کامیت(ها): شاخه‌ی `claude/q1-pages-workflow` (`440be36b`، روی `c519e70d`).
- چه: `.github/workflows/pages.yml`، همان ساخت Jekyll گیت‌هاب (`actions/jekyll-build-pages@v1` با همان ورودی‌ها). ساخت و استقرارِ شروع‌شده هرگز لغو نمی‌شود (دو گروه هم‌زمانی بی‌لغو). push هایی که فقط داده‌ی ربات‌اند (`market/latest.json`، `data/seo/**`، `data/books/claims.json`، `coordination/**`)، اگر سایت کمتر از ۳۰ دقیقه پیش منتشر شده باشد، انتشار جدا راه نمی‌اندازند و با انتشار بعدی می‌روند. تا متغیر `PAGES_FROM_ACTIONS` برابر true نشود، هیچ کاری نمی‌کند.
- آزمون (۱۷ دسامبر، اجرای 50065602973 روی شاخه): خروجی با artifact انتشار خود گیت‌هاب (اجرای 50061229087، کامیت `c519e70d`) یکی است: ۱۱۸۸۴ فایل، ۱٬۲۷۵٬۶۹۸٬۳۱۳ بایت، SHA-256 همه‌ی فایل‌ها برابر؛ ۲۴ فایل پوشه‌های `_desk-*` در هر دو.
- اصلاح پس از بازبینی مدیر: commit هایی که workflowها با توکن پیش‌فرض push می‌کنند هیچ workflow دیگری را با push راه نمی‌اندازند (فقط انتشار خود GitHub مستثناست؛ بررسی‌شده روی commit های ربات ۱۷ دسامبر). پس `pages.yml` تریگر `workflow_run` گرفت برای ۲۴ workflow که به main push می‌کنند، بدون تغییر در خود آن‌ها. تصمیم، main را با آخرین commit منتشرشده مقایسه می‌کند، پس اجرایی که push نکرده چیزی منتشر نمی‌کند. اگر همان commit در حال انتشار باشد، دوباره منتشر نمی‌شود. حالت «فقط مشاهده» (وقتی `PAGES_FROM_ACTIONS` true نیست): فقط تصمیم را می‌نویسد و نسبت به آخرین انتشار خود GitHub می‌سنجد؛ چیزی نمی‌سازد.
- آزمون محلی تصمیم روی وضعیت واقعی main: commit محتوا ← «انتشار»؛ commit نوار قیمت ۱۲:۳۳ ← ۱۰ دقیقه پس از انتشار «با انتشار بعدی»، ۴۰ دقیقه پس از انتشار «انتشار».
- آزموده نشده: راه افتادن واقعی با `workflow_run` (فقط وقتی فایل روی main باشد ممکن است)، گام استقرار.
- برگشت: Settings > Pages > Source به «Deploy from a branch» (main، root) و `PAGES_FROM_ACTIONS` = false.
- وضعیت: approved؛ ۱۷ دسامبر ۲۰۲۶ در push شبانه روی main رفت، **در حالت فقط مشاهده** (`PAGES_FROM_ACTIONS` روشن نشده و تنظیمات Pages عوض نشده). همراه با نگهبان حجم ۹۵۰ مگابایت و آزمون thumb های feed.json (`5a5d923e`).

### CL-2026-12-17-10 — حجم انتشار زیر سقف ۱ گیگابایت GitHub Pages (هیچ فایلی حذف نشد)
- نوع: fix (انتشار)
- کامیت(ها): شاخه‌ی `claude/q1-pages-trim` (`b9923117`)؛ approved، در main (push شبانه‌ی ۱۷ دسامبر ۲۰۲۶)؛ بلوک exclude از main همان شب دوباره ساخته شد: ۲٬۱۰۴ ورودی، ۱٬۴۲۱ مگابایت کنار، برآورد انتشار ۸۹۲ مگابایت.
- چه: `scripts/pages_trim.py` (همان سازوکار بخش exclude در `_config.yml`): پوشه‌ی `preview/` منتشر نمی‌شود و صفحه‌هایش دیگر «استفاده‌کننده»ی عکس حساب نمی‌شوند؛ PNGهای `press/` و `world/` و `social/*/tg.png` و `post.png` فقط وقتی منتشر می‌شوند که یک فایل منتشرشده نامشان را ببرد. فیلد `image` در `telegram/feed.json` دیگر دلیل نگه داشتن نیست (تأیید مدیر، ۱۷ دسامبر؛ posts.html آن را نمایش نمی‌دهد)؛ فیلد `thumb` همچنان حساب می‌شود. تلگرام (telegram.yml و telegram-edit.yml) عکس را با `photo=@` از مخزن می‌فرستد، پس اثری روی ارسال ندارد.
- نگهبان حجم: `pages_trim.py` (در Search upkeep) و گام تازه‌ی ساخت در `pages.yml` اگر حجم بازشده‌ی انتشار از ۹۵۰ مگابایت بگذرد، هشدار در خلاصه‌ی اجرا می‌نویسند. آزمون مقایسه‌ی `pages.yml` حالا بررسی می‌کند همه‌ی عکس‌های فیلد `thumb` در خروجی منتشرشده باشند.
- هیچ فایلی از مخزن حذف نشد.

### CL-2026-12-17-06 — هر انتشار، اگر قیمت‌ها از ۲ ساعت کهنه‌تر باشند، یک بار نوار قیمت را راه می‌اندازد
- نوع: fix (workflow)
- کامیت(ها): شاخه‌ی `claude/q1-price-refresh-on-publish`، ادغام در main با تأیید مدیر (۱۷ دسامبر ۲۰۲۶).
- نقطه‌ی بازگشت: `d69d67e9`
- چرا: زمان‌بندی GitHub در ۱۷ دسامبر سه تا شش ساعت عقب بود و نوار قیمت تازه هرگز از روی زمان‌بندی اجرا نشد. قیمت‌ها از ۲ ساعت کهنه‌تر شدند. دستور مدیر، ۱۷ دسامبر (پیشنهاد ۱).
- چه تغییر کرد:
  - `.github/workflows/home.yml`: یک گام آخر تازه.
    - اگر `market/latest.json` روی main از ۲ ساعت کهنه‌تر باشد، `prices-live.yml` یک بار راه می‌افتد.
    - اگر نوار قیمت در حال اجرا یا در صف باشد، دوباره راه نمی‌افتد.
    - این گام همیشه آخر و با `continue-on-error` اجرا می‌شود، پس هیچ خطایی در آن ساخت و push صفحه‌ی اول را نمی‌ایستاند.
    - روی شاخه‌ای جز main فقط می‌نویسد «would be started».
    - مجوز تازه: `actions: write`.
  - `scripts/price_freshness.py`: حالت تازه‌ی `stale` (کد خروج ۰ یعنی کهنه).
  - زمان‌بندی دو workflow دست نخورد.
- آزمون‌ها:
  - محلی، با همان کد گام و یک `gh` جعلی، در پنج حالت:
    - قیمت تازه: راه نیفتاد.
    - قیمت کهنه: یک بار راه افتاد.
    - نوار قیمت در حال اجرا: راه نیفتاد.
    - راه‌اندازی شکست خورد: هشدار آمد و کد خروج ۰ ماند.
    - روی شاخه: راه نیفتاد.
  - روی GitHub، اجرای `50053595630` روی شاخه: کهنگی را تشخیص داد و چون نوار قیمت در حال اجرا بود، دوباره راهش نینداخت. صفحه‌ی اول مثل قبل ساخته و بررسی شد.
- وضعیت بازبینی: approved (مدیر، ۱۷ دسامبر ۲۰۲۶)؛ اولین راه‌اندازی واقعی در گزارش مدیر

### CL-2026-12-17-05 — صفحه‌ی اول خودکار: جدیدترین گزارش تیتر اول، پس از هر انتشار؛ نوار قیمت هر نیم ساعت
- نوع: feature (منطق صفحه‌ی اول و دو workflow تازه؛ بدون تغییر ظاهر)
- کامیت(ها): شاخه‌ی `claude/q1-home-auto`، ادغام در main با تأیید مدیر (۱۷ دسامبر ۲۰۲۶).
- نقطه‌ی بازگشت: `1c348f98` (main هنگام ساخت شاخه)
- علت مشکل ۱۷ دسامبر:
  - **تیتر اول:** `push-ups-at-98` در `data/front.json` تا ۱۸ دسامبر ساعت ۰۹:۰۰ پین شده بود.
  - **مقاله‌های جاافتاده:** یک گزارش فقط وقتی به صفحه‌ی اول می‌رسید که منتشرکننده دستی یک کارت در `classic.html` می‌گذاشت. ۱۵ گزارش منتشرشده کارت نداشتند و هرگز روی صفحه‌ی اول نیامدند (در گزارش پیشین به اشتباه ۱۷ نوشته شده بود). هیچ‌کدام پیش‌نویس یا عمداً پنهان نیست: همه در sitemap هستند، noindex نیستند و در not_lead یا image_quarantine نیستند. ۱۴ مورد پست تلگرام دارند و battery-price ندارد.
  - **دیر به‌روز شدن:** صفحه‌ی اول را فقط Search upkeep می‌ساخت (حدود ۳۵ دقیقه) و نیمی از اجراهایش به main نمی‌رسید.
  - **قیمت‌ها:** فقط دو بار در روز با گزارش روزانه تازه می‌شدند.
- چه تغییر کرد:
  - `scripts/home_feed.py` (تازه): قاعده‌ی ترتیب.
    - زمان انتشار، به این ترتیب: `datePublished` با ساعت؛ وگرنه زمان نخستین کامیت صفحه روی main؛ وگرنه تاریخ صفحه.
    - هر گزارشی که جلد سرمقاله در `data/editorial.json` دارد، خودبه‌خود در فهرست می‌آید، بی‌کارت دستی.
    - تیتر اول = جدیدترین؛ «انتخاب تحریریه» = سه گزارش بعدی.
    - پین با `from` و `until`: گزارش بعدی که پس از `from` منتشر شود، تیتر اول را پس می‌گیرد.
  - `scripts/build_front.py`:
    - صفحه‌ی اول از `home_feed` ساخته می‌شود.
    - `--home-only` فقط `index.html` و `index.en.html` را می‌نویسد.
    - با `"home_auto": true` در `data/front.json`، ساخت کامل (Search upkeep) به صفحه‌ی اول دست نمی‌زند. بقیه‌ی صفحه‌ها بایت‌به‌بایت مثل main ساخته می‌شوند.
  - `scripts/home_check.py` (تازه): پس از هر انتشار بررسی می‌کند که گزارش تازه تیتر اول باشد، هیچ گزارشی دو بار نیامده باشد، و گزارش تازه‌ای که پست تلگرام دارد روی صفحه باشد. اگر نه، هشدار در خلاصه‌ی اجرا می‌آید و اجرا ناموفق می‌شود.
  - `.github/workflows/home.yml` (تازه):
    - پس از هر push صفحه یا پست تلگرام، و هر نیم ساعت، صفحه‌ی اول را می‌سازد، push می‌کند و بررسی می‌کند.
    - اگر هنگام push تداخل پیش بیاید، از main تازه دوباره می‌سازد (سه بار).
  - `.github/workflows/prices-live.yml` و `scripts/price_freshness.py` (تازه):
    - هر نیم ساعت `market/latest.json` تازه می‌شود و فقط همین فایل commit می‌شود.
    - اگر گزارش روزانه در حال اجرا باشد، کنار می‌کشد.
    - اگر قیمتی از دست برود، فایل قبلی را نگه می‌دارد.
    - اگر قیمت‌ها بیش از ۲ ساعت کهنه باشند، هشدار در خلاصه‌ی اجرا می‌آید.
  - `data/front.json`: `home_auto: true` و توضیح تازه‌ی پین. پین‌های موجود دست نخوردند، ولی چون `from` ندارند، دیگر جلوی گزارش تازه‌تر را نمی‌گیرند.
- فقط گزارش تیتر اول یا انتخاب تحریریه می‌شود (`home_feed.can_lead`). درس‌ها، خلاصه‌ی کتاب، پرونده‌ی شرکت و بازار اطلس هرگز تیتر اول یا انتخاب تحریریه نمی‌شوند، حتی اگر جدیدترین باشند. آزمون: `scripts/test_home_feed.py`، که در `home.yml` پیش از هر ساخت هم اجرا می‌شود.
- `home.yml` با تاریخچه‌ی کامل git کار می‌کند (`fetch-depth: 0`)، چون زمان انتشار از نخستین کامیت صفحه خوانده می‌شود.
- push خود ربات اجرای تازه‌ای راه نمی‌اندازد (push با توکن پیش‌فرض برنامه‌ای را شروع نمی‌کند). کامیت‌های «Home page:» هم صریحاً کنار گذاشته می‌شوند.
- `home.yml` فقط وقتی commit می‌کند که `index.html` یا `index.en.html` واقعاً تغییر کرده باشد. ساخت برای داده‌ی یکسان بایت‌به‌بایت یکسان است.
- **بازگشت (rollback):**
  - **صفحه‌ی اول:** در `data/front.json` مقدار `"home_auto": false` بگذارید. آن‌گاه:
    - `home.yml` کاری نمی‌کند؛
    - Search upkeep دوباره صفحه‌ی اول را با منطق قبلی می‌سازد (کارت‌های classic.html و پین بدون `from`).
    - آزموده شد: خروجی همه‌ی صفحه‌ها با main پیش از این تغییر بایت‌به‌بایت یکی بود.
  - **نوار قیمت:** workflow «Price strip» را در Actions غیرفعال کنید (Disable workflow). گزارش روزانه مثل قبل کار می‌کند.
- اصلاح پس از ادغام (۱۷ دسامبر، پس از اولین اجرای واقعی):
  - **مشکل:** Search upkeep پس از ساخت، head و footer صفحه‌ی اول را دوباره می‌نویسد (meta، hreflang، داده‌ی منو با `nav_v2`). `home.yml` هم head خودش را می‌نوشت. پس این دو هر بار کار هم را برمی‌گرداندند: کامیت اضافه، و تداخل در push.
  - **اصلاح:** `home.yml` حالا فقط بخش `<main>` (محتوای صفحه‌ی اول) را جایگزین می‌کند. head و footer همان می‌ماند که روی main است.
  - **بازسازی کامل:** برای تغییر استایل‌های `build_front.py`، `home.yml` را دستی با `full=true` اجرا کنید.
- دست‌نخورده: `seo.yml`، منطق SEO، ظاهر، صفحه‌های هشت زبان دیگر، گزارش روزانه و `market.yml`.
- آزمون‌ها: در گزارش مدیر، ۱۷ دسامبر.
- وضعیت بازبینی: approved (مدیر، ۱۷ دسامبر ۲۰۲۶)؛ نتیجه‌ی اولین اجراهای واقعی در گزارش مدیر

### CL-2026-12-17-04 — «Search upkeep»: هشدار و اجرای دوباره‌ی خودکار وقتی push نمی‌شود
- نوع: fix (workflow)
- کامیت(ها): شاخه‌ی `claude/q1-upkeep-retry`، ادغام در main با تأیید مدیر (۱۷ دسامبر ۲۰۲۶).
- نقطه‌ی بازگشت: `75303e18` (main هنگام ساخت شاخه)
- چه تغییر کرد (فقط `.github/workflows/seo.yml`؛ هیچ اسکریپتی تغییر نکرد):
  - **هشدار:** اگر `git pull --rebase` به تداخل بخورد یا push سه بار شکست بخورد، اجرا یک هشدار (`::warning`) و یک بند در خلاصه‌ی اجرا می‌نویسد. پیش از این، اجرا بی‌صدا «موفق» تمام می‌شد.
  - **اجرای دوباره:** همان اجرا با `gh workflow run` اجرای تازه‌ای از main می‌سازد، حداکثر دو بار (ورودی `attempt`: ۰، ۱ و ۲). پس از دو بار، فقط هشدار «gave up» می‌آید و اجرای زمان‌بندی‌شده یا push بعدی کار را انجام می‌دهد.
    - این لازم است چون push با توکن پیش‌فرض برنامه‌ی دیگری را راه نمی‌اندازد.
    - مجوز تازه: `actions: write`.
  - **ورودی آزمایشی `simulate`** (`conflict` یا `push_fail`): فقط برای اجرای دستی. چیزی نمی‌سازد، commit و push نمی‌کند و فقط هشدار و اجرای دوباره را نشان می‌دهد.
  - **ایمنی:** اجرایی که روی شاخه‌ای جز main باشد، هرگز push نمی‌کند.
  - **صف هم‌زمانی:** گروه `concurrency` به ازای هر شاخه جدا شد (`search-upkeep-<ref>`). اجراهای main مثل قبل پشت سر هم می‌مانند و اجرای آزمایشی روی شاخه آن‌ها را عقب نمی‌اندازد.
- چرا: از ۲۶ اجرای «موفق» اخیر، ۱۲ اجرا هیچ push نکرده بودند. یک بار درستی تا حدود ۹ ساعت منتظر ماند. دستور مدیر، ۱۷ دسامبر ۲۰۲۶.
- اثر روی سایت زنده: پس از ادغام، فقط رفتار «Search upkeep» هنگام تداخل.
- آزمون‌ها:
  - `actionlint` بدون خطا.
  - گام Commit همان‌طور که در فایل است، روی یک مخزن ساختگی محلی (با `gh` جعلی) اجرا شد:
    - تداخل واقعی در تلاش ۰: هشدار آمد و تلاش ۱ ساخته شد.
    - تداخل واقعی در تلاش ۲: هشدار «gave up» آمد و اجرای دیگری ساخته نشد.
    - push ردشده (سه بار) در تلاش ۱ و ۲: همان رفتار.
    - push عادی: بدون هشدار.
  - اجراهای `simulate` روی GitHub در گزارش آمده‌اند.
- وضعیت بازبینی: done (مدیر، ۱۷ دسامبر ۲۰۲۶)

### CL-YYYY-MM-DD-NN — عنوان کوتاه
- نوع: feature | fix | seo | design | content-system | infra | docs
- کامیت(ها): <sha> روی main  (شاخه‌ی کار: <branch>)
- نقطه‌ی بازگشت: <backup branch یا sha>
- چه تغییر کرد: ...
- چرا: ... (تصمیم مدیر / یافته‌ی QA / مرجع)
- فایل‌ها/بخش‌ها: ...
- اثر روی سایت زنده: ظاهر / محتوا / عملکرد / هیچ
- آزمون‌ها: موبایل، زبان‌ها، SEO، سیستم انتشار — نتیجه
- ریسک و نکته برای بازبین: ...
- وضعیت بازبینی: pending | reviewed (QA-…) | changes-requested (QA-…)
```

---

### CL-2026-12-17-03 — «بخش‌های این صفحه» روی صفحه‌های مرجع بلند (فارسی و انگلیسی)
- نوع: feature
- کامیت(ها): شاخه‌ی `claude/q1-section-index`، هم‌گام‌شده با main در ۱۷ دسامبر (books.html/en از main گرفته شد و کادر دوباره ساخته شد) و ادغام در main با تأیید مدیر.
- نقطه‌ی بازگشت: `9648a3a2` (main هنگام ساخت شاخه)
- چه تغییر کرد:
  - `scripts/section_index.py` (تازه): بالای محتوای صفحه یک کادر «بخش‌های این صفحه» می‌گذارد، به ظاهر منوی بخش‌های `iran.html`: کادر کرم، عنوان پررنگ و پیوندهای آرام.
    - پیوندها از تیترهای اصلی (h2) همان صفحه ساخته می‌شوند و با لمس، به همان بخش می‌پرند.
    - در موبایل (تا ۶۰۰ پیکسل) یک ردیف افقی قابل اسکرول است، با برچسب کوتاه یک یا دو کلمه‌ای. در صفحه‌های پهن برچسب کامل تیتر می‌آید. کادر در هر دو حالت هنگام پایین رفتن بالای صفحه می‌ماند.
    - بخشی که خواننده در آن است پررنگ می‌شود و در ردیف دیده می‌ماند.
    - کادر میان `<!-- secidx:start -->` و `<!-- secidx:end -->` است. اجرای دوباره همان را از تیترهای فعلی می‌سازد و `--remove` صفحه را دقیقاً به حالت قبل برمی‌گرداند.
    - کادر یک `<nav>` است که جست‌وجوی داخلی آن را نمی‌خواند. اگر صفحه کمتر از چهار بخش پیدا کند، کادر ساخته نمی‌شود.
  - صفحه‌ها (فقط فارسی و انگلیسی):
    - `navigator`: ۵ بخش.
    - `iran-services`: ۸ بخش.
    - `companies`: ۱۴ بخش.
    - `books`: ۵ بخش.
    - `prices`: ۹ بخش.
  - چند تیتر h2 که شناسه نداشتند شناسه گرفتند: `the-six-branches-up-close`، `books-new`، `why-summaries-fa/en`، `summaries-fa/en`، `read-more-fa/en` و `sources-fa/en`.
    - تیتر «قیمت هر دارایی، جداگانه» در `prices` شناسه‌اش را در مرورگر می‌گیرد، نه در فایل. صفحه‌های هشت زبان دیگرِ قیمت از `prices.html` ساخته می‌شوند و شناسه‌ی درون فایل به آن‌ها هم می‌رسید.
    - جز کادر و این شناسه‌ها، هر صفحه با main یکی است: هیچ متنی جابه‌جا یا حذف نشده و نشانی، منو، فوتر و صفحه‌ی اول دست نخورده‌اند.
  - کادر روی این سه صفحه گذاشته نشد، چون کمتر از چهار بخش اصلی دارند:
    - `markets-atlas`: یک فهرست فیلترشونده از کارت بازارها و کاروانسراها است، نه چند بخش.
    - `learn`: سه h2 دارد (خلاصه‌های تازه، مسیر یادگیری و جمع‌بندی). شش موضوع آن جزء خود مسیرند.
    - `calendar`: هیچ h2 ثابتی ندارد و فهرستش در مرورگر پر می‌شود.
  - اتصال به برنامه‌های خودکار:
    - `.github/workflows/seo.yml` (نگهداری جست‌وجو): پس از گام «پیوندهای درون متن»، `section_index.py` روی همه‌ی صفحه‌ها اجرا می‌شود.
    - `.github/workflows/daily-report.yml`: پس از ساخت صفحه‌های قیمت، `section_index.py prices.html` اجرا می‌شود.
    - هر دو گام هرگز اجرای برنامه را نمی‌ایستانند.
- چرا: دستور مدیر، ۱۷ دسامبر ۲۰۲۶ (قابلیت کوچک، نه تغییر ساختار). گام اول (راهنمای مجوزها) تأیید شد.
- اثر روی سایت زنده: پس از ادغام، فقط همین ده صفحه.
- آزمون‌ها:
  - Chromium در ۳۲۰، ۳۹۰، ۷۶۸ و ۱۴۴۰، فارسی و انگلیسی، روی هر پنج صفحه:
    - اسکرول افقی صفر و خطای کنسول صفر.
    - برچسب کوتاه در ۳۲۰ و ۳۹۰ و برچسب کامل در ۷۶۸ و ۱۴۴۰ دیده شد.
    - هر پیوند به بخش خود پرید و بخش جاری پررنگ شد.
  - ساخت آزمایشی:
    - `build_price_pages.py` و `price_summary.py` کادر صفحه‌ی قیمت را نگه داشتند.
    - این سه اسکریپت کادر را پاک می‌کنند: `build_services.py` (iran-services)، `build_companies.py` (companies) و `scripts/books/build.py` (books). پس از آن‌ها، `section_index.py` کادر را بایت‌به‌بایت همان ساخت.
    - زنجیره‌ی کامل نگهداری جست‌وجو هم روی شاخه و هم روی main اجرا شد. هر ۴۴۰ صفحه‌ی هشت زبان دیگر در دو اجرا یکی بودند و هیچ‌کدام کادر نداشتند. بار اول شناسه‌ی `price-pages` به `prices.*.html` رسیده بود. پس از اصلاح بالا، دوباره ساخته شدند و یکی بودند.
- ریسک و نکته برای بازبین:
  - سه اسکریپتی که عامل‌ها دستی اجرا می‌کنند (خدمات، شرکت‌ها و کتاب‌ها) کادر را تا اجرای بعدی نگهداری جست‌وجو پاک می‌کنند. دست به آن‌ها نزدم، چون کار عامل دیگر است.
  - اجراهای اخیر نگهداری جست‌وجو هنگام push به تداخل خوردند و بی‌صدا با «موفق» تمام شدند (`49916090245`، `49916444614` و `49927937340`). تا این حل نشود، کادر پس از آن سه اسکریپت دیر برمی‌گردد.
  - Safari، Firefox و گوشی واقعی آزموده نشده‌اند.
  - نام نخست کلاس (`.sx`) با پنجره‌ی جست‌وجوی سایت یکی بود و به `.sidx` تغییر کرد.
- یافته‌ی جدا (کار عامل کتاب؛ بازنویسی نشد):
  - سه خلاصه‌ی کتاب امروز canonical ندارند و عنوان فارسی‌شان تکه‌ی انگلیسی دارد.
  - علت: `scripts/books/build.py` عنوان را `Book Summary: … | خلاصه کتاب … | Ditoman` می‌نویسد و بلوک seo (canonical) را برمی‌دارد. این دو را قرار است نگهداری جست‌وجو درست کند (`build_en_pages` و `build_seo`).
  - آن اجراها به همان تداخل push خوردند و درستی هرگز در main ننشست.
- وضعیت بازبینی: approved (مدیر، ۱۷ دسامبر ۲۰۲۶)

### CL-2026-12-17-02 — ترتیب ده‌بخشی صفحه‌ی اول، منو و پانویس پنج‌ستونی، صیقل ظاهری صفحه‌ی اول (فارسی و انگلیسی)
- نوع: design
- کامیت(ها): `cb92ba6a`، `2979a7f0` و `2592250d` روی شاخه‌ی `claude/q1-home-order`، هم‌گام‌شده با main در ۱۷ دسامبر و ادغام در main با تأیید مدیر.
- نقطه‌ی بازگشت: `b4a070d2` (main هنگام ساخت شاخه)
- چه تغییر کرد:
  - `scripts/build_front.py` (`front()`): صفحه‌ی اول به ترتیب دستور مدیر ساخته می‌شود:
    ۱. گزارش اصلی و انتخاب تحریریه
    ۲. تازه‌ها
    ۳. بازار، شامل اقتصاد و بازار با قیمت‌ها و گزارش‌ها، و هزینه‌ی زندگی کنار کادر تازه‌ی «بورس و تقویم بازار»
    ۴. درون ایران، شامل ایران نویگیتر با شرکت امروز، و راهنماهای کاربردی (راهنمای مجوزها و بانک شرکت‌ها) کنار کادر «بازار روز»
    ۵. بنر تهران و مسیرهای سریع
    ۶. چراغ روشن
    ۷. علم و فناوری
    ۸. خودرو، و ستون‌های معماری و مسکن، سلامت و هنر
    ۹. یادگیری امروز و TMN
    ۱۰. پانویس پنج‌ستونی
  - کادر «راهنماها و هزینه‌ی زندگی» تقسیم شد: هزینه‌ی زندگی به بخش ۳ رفت و راهنماها به بخش ۴.
  - شروع هر بخش با `data-fs="N"` نشانه‌گذاری شده است.
  - طراحی، عکس، رنگ، فونت و لوگوی بخش‌ها همان است. همه‌ی پیوندها، تصویرها و واژه‌های صفحه‌ی پیشین سر جایشان هستند (با ساخت نسخه‌ی پیشین از همان داده مقایسه شد).
  - افزوده‌ها (همه با اجزای طراحی موجود):
    - کادر «بورس و تقویم بازار»، به شکل کادر راهنماها.
    - «بازار روز»: هر روز (تاریخ تهران) یک مقصد از اطلس بازارها، فقط از ۶۴ بازار ایرانی که عکس دارای منبع و هر دو صفحه را دارند (بند «الف»)، در قالب کارت شرکت امروز، با نام عکاس و مجوز. چون صفحه هر روز بازسازی نمی‌شود، یک اسکریپت کوچک کارت را در مرورگر به بازار همان روز برمی‌گرداند.
    - ستون «معماری، ساختمان و مسکن»، به شکل ستون‌های سلامت و هنر. ترتیب ستون‌ها: مسکن، سلامت، هنر.
  - اندازه‌گیری عمق پیمایش: هر یک از ده بخش وقتی به دید بیاید، یک بار در هر بازدید ثبت می‌شود:
    - GA4: رویداد `home_section` با پارامترهای `section` (مثل `03-markets`)، `section_index` و `page_lang`.
    - GoatCounter: رویداد `home-depth-<fa|en>-NN-name`.
  - `scripts/nav_v2.py` (`home_order`): صفحه‌ای که ترتیب ده‌بخشی دارد دیگر جابه‌جا نمی‌شود.
  - بند «ب»: `scripts/nav_v2.py` (`COLS5`، `panel()`، پانویس) و همه‌ی ۱۸۹۶ صفحه‌ی فارسی و انگلیسی. منوی کامل و پانویس در پنج ستون: خبر و تحلیل، بازار، درون ایران، یادگیری، زندگی و فرهنگ. صفحه‌های سازمانی (درباره، خط‌مشی، منابع تصاویر، تماس، وایت‌پیپر) و کانال‌ها جدا، زیر ستون‌ها. دو دکمه‌ی بالا و دو تب «خانه» و «درون ایران» دست نخورده‌اند. هیچ پیوندی حذف نشد و نشانی‌ای عوض نشد (اجتماع پیوندهای منو و پانویس قبل و بعد مقایسه شد).
  - بند «ج» (صیقل ظاهری، طبق Ditoman-Home-Full-Preview.pdf)، فقط در صفحه‌ی اول: یک بلوک CSS به نام `HOME_CSS` در `build_front.py` که با `shell(extra_css=...)` پس از theme.css می‌آید، به‌علاوه‌ی `kind_note()`:
    - کارت‌های خبر در تازه‌ها، اقتصاد و بازار، چراغ روشن، علم و فناوری و خودرو بدون کادر سفید هستند: عکس، تیتر، تاریخ و یک خط زیر آن. کادرهای هزینه‌ی زندگی، بورس و تقویم، راهنماها، بازار روز، یادگیری امروز و TMN مانده‌اند.
    - برچسب دسته فقط در تازه‌ها و گزارش اصلی/انتخاب تحریریه دیده می‌شود.
    - برچسب «عکس آرشیوی»، «تصویر مرتبط» و «تصویر مفهومی» از روی عکس به خط تاریخ رفت (`تاریخ · برچسب`). گزارش ویژه‌ی چراغ روشن برای این کار یک خط تاریخ گرفت.
    - فاصله‌ی همه‌ی بخش‌ها یکسان است: ۵۶ پیکسل در عرض بیش از ۹۶۰ و ۴۰ پیکسل در عرض کمتر. مسیرهای سریع ۱۴ پیکسل زیر بنر، چون یک بخش‌اند.
    - عکس‌های یک ردیف یک قاب دارند: ۳:۲ در دسکتاپ، ۱:۱ در ردیف‌های موبایل. عکس قاب را پر می‌کند و جلد طراحی‌شده کامل دیده می‌شود.
    - در موبایل و تبلت، چراغ روشن، علم و فناوری و خودرو به شکل ردیف درمی‌آیند: عکس کوچک در یک سمت، تیتر و تاریخ در سمت دیگر.
    - سرصفحه: لوگو هم‌اکنون وسط نوار سیاه است (فاصله‌ی بالا و پایین برابر). مرکز لوگو، دکمه‌ی منو و دکمه‌های جست‌وجو و زبان در یک ارتفاع است و لوگو در وسط افقی است، پس تغییری لازم نبود.
- چرا: دستور مدیر، ۱۷ دسامبر ۲۰۲۶ (یک بار مرتب و سپس قفل تا ۳۱ مارس ۲۰۲۷).
- اثر روی سایت زنده: پس از ادغام، ترتیب بخش‌های صفحه‌ی اول فارسی و انگلیسی. صفحه‌ی هشت زبان دیگر (`edition()`) دست نخورده است.
- آزمون‌ها:
  - Chromium در ۳۹۰ و ۱۴۴۰، فارسی و انگلیسی، قبل و بعد (عکس‌ها در `coordination/previews/home-order-2026-12-17/`): اسکرول افقی صفر، خطای JS صفر.
  - هر ده رویداد عمق در هر چهار حالت ثبت شد (GA4 در `dataLayer`؛ GoatCounter با جایگزین آزمایشی).
  - چرخش «بازار روز» با جلو بردن تاریخ ۱ و ۲ روز در هر دو زبان درست بود.
  - رفت‌وبرگشت `nav_v2` (restore و apply) همان فایل را می‌دهد.
  - `scripts/seo/check.py`: دو هشدار قدیمی روی `nasdaq-2026-gains-erased`، بی‌ربط به این تغییر.
  - بند «ج»: Chromium در ۳۲۰، ۳۹۰، ۷۶۸ و ۱۴۴۰، فارسی و انگلیسی، قبل و بعد. اسکرول افقی صفر و خطای JS صفر بود. پیوندها و تصویرهای صفحه با نسخه‌ی پیش از «ج» برابرند و هیچ واژه‌ای کم نشده است. عکس‌های صفحه‌ی اول، منوی باز و پانویس در `coordination/previews/home-polish-2026-12-17/` هستند.
- ریسک و نکته برای بازبین:
  - `index.html` و `index.en.html` با داده‌ی امروز بازسازی شده‌اند، پس گزارش‌های تازه‌تر هم آمده‌اند (همان کاری که بازسازی عادی می‌کند).
  - گزارش رویداد GA4 بر اساس `section` نیاز به ثبت «custom dimension» در GA4 دارد.
  - «بازار روز» فقط مقصدهای ایرانی را نشان می‌دهد (بند «الف»).
  - عکس‌های پیش‌نمایش به دستور مدیر پیش از ادغام حذف شدند.
  - پیش از ادغام: شاخه با main هم‌گام شد (۷ کامیت تازه: سه خلاصه‌ی کتاب و گزارش استارشیپ). صفحه‌ی اول با داده‌ی امروز دوباره ساخته شد. `nav_v2.py` منو و پانویس را روی ۵ صفحه‌ی تازه ساخت: `book-hooked`، `book-venture-deals`، `book-the-founders-dilemmas` (فقط فارسی) و `starship-earth-to-earth-39-minutes` (فارسی و انگلیسی).
  - پس از هم‌گامی، از صفحه‌های فارسی و انگلیسی ریشه‌ی سایت فقط `404.html` منوی پنج‌ستونی ندارد، طبق `SKIP` در `nav_v2.py`. پیش‌نویس‌های پوشه‌ی `preview/` و قالب‌های `scripts/` صفحه‌ی سایت نیستند و دست نخوردند.
  - قفل: منو، صفحه‌ی اول و ظاهر سایت تا ۳۱ مارس ۲۰۲۷ قفل‌اند و فقط محتوا اضافه می‌شود (ثبت در PLAN-2027-Q1.md).
  - امروز هیچ عکس «مفهومی» در صفحه‌ی اول نیست. برچسب «تصویر مفهومی» در کد هست ولی در صفحه‌ی زنده دیده نشده است.
  - برچسب عکس روی خود عکس در صفحه‌های بخش‌ها (هاب‌ها) مانده است. بند «ج» فقط صفحه‌ی اول را تغییر می‌دهد.
- وضعیت بازبینی: approved (مدیر، ۱۷ دسامبر ۲۰۲۶)

### CL-2026-12-16-01 — برنامه‌ی سه‌ماهه، کار ۱: تاریخ بورس و قیمت‌ها
- نوع: fix
- کامیت(ها): `8116c3fe` روی شاخه‌ی `claude/q1-task1-bourse-prices-dates`، ادغام در main با تأیید مدیر (۱۶ دسامبر ۲۰۲۶)
- نقطه‌ی بازگشت: `701d842b` (main هنگام ساخت شاخه)
- چه تغییر کرد:
  - `bourse.html` و `bourse.en.html`: تاریخ آخرین جلسه‌ی معاملاتی و زمان دریافت داده جدا نمایش داده می‌شوند. اگر داده بیش از یک روز کاری بورس (شنبه تا چهارشنبه، پس از ۱۲:۳۰ تهران) عقب باشد، برچسب «با تأخیر» / «Delayed» می‌آید. برچسب هنگام ساخت صفحه و دوباره هنگام باز شدن صفحه در مرورگر محاسبه می‌شود، چون صفحه فقط گاهی بازسازی می‌شود.
  - `scripts/tse/fetch.py`: در هر دریافت، `data/iran/tse/meta.json` نوشته می‌شود: زمان دریافت و تاریخ جلسه از market overview سامانه‌ی TSETMC. اگر TSETMC تاریخ ندهد، `session_date` خالی می‌ماند و صفحه می‌گوید «ثبت نشده»؛ تاریخ حدس زده نمی‌شود.
  - `data/iran/tse/meta.json`: نسخه‌ی اولیه با زمان کامیت آخرین دریافت (`aa89a84f`، 2026-11-17T11:46:30Z = ۲۶ آبان ۱۴۰۵، ۱۵:۱۶ تهران). آن دریافت تاریخ جلسه را ثبت نکرده بود، پس `session_date` خالی است.
  - `scripts/fetch_prices.py`: اگر منبعی قطع باشد، آخرین مقدار درست آن با زمان خودش (`as_of`) در بخش تازه‌ی `last_known` نگه داشته می‌شود، حداکثر ۳۰ روز. بخش‌های اصلی `iran`، `global` و `forex` دست نخورده‌اند، پس گزارش روزانه و تلگرام هیچ عدد قدیمی را تازه نمی‌پندارند.
  - `prices.html` و `prices.en.html` (کارت‌های قیمت لحظه‌ای) و `scripts/nav_v2.py` (کاشی‌های بالای صفحه): وقتی منبع قطع است، مقدار قبلی با تاریخ خودش و یادداشت «آخرین مقدار ثبت‌شده؛ منبع فعلاً پاسخ نمی‌دهد» نمایش داده می‌شود، نه جای خالی. برای Nobitex و CoinGecko که در مرورگر خوانده می‌شوند، آخرین مقدار روی همان دستگاه (localStorage) نگه داشته می‌شود. اگر CoinGecko پاسخ ندهد، بیت‌کوین از Yahoo در `latest.json` با زمان خودش نمایش داده می‌شود. هر کارت ارز ایران حالا زمان اعلام نرخ خودش (`quoted_at`) را نشان می‌دهد، نه زمان کل دریافت.
- چرا: دستور مدیر، PLAN-2027-Q1، بخش دوم، کار ۱.
- اثر روی سایت زنده: ظاهر خط تاریخ تالار بورس و یادداشت کارت‌های قیمت. منو، طراحی، رنگ‌ها، فونت و نشانی‌ها تغییر نکرده‌اند. رنگ یادداشت (`#b03021`) و رنگ برچسب (`#090909` / `#FFD000`) از رنگ‌های موجود همین صفحه‌ها هستند.
- آزمون‌ها: Chromium (Playwright) با سرور محلی، bourse و prices فارسی و انگلیسی در عرض‌های ۳۲۰، ۳۹۰، ۷۶۸ و ۱۴۴۰: اسکرول افقی صفر، خطای JS صفر، خطای کنسول صفر (درخواست‌های بیرونی در محیط آزمون عمداً قطع بودند). سناریوی قطع منبع (latest.json بدون `iran`، با `last_known`): شش کارت با تاریخ خودشان و یادداشت. قاعده‌ی «با تأخیر» با پنج حالت (چهارشنبه عصر، شنبه پیش و پس از ۱۲:۳۰، یکشنبه پس از ۱۲:۳۰، داده‌ی ۲۶ آبان) در پایتون و مرورگر یکسان بود. `scripts/seo/check.py`: صفر هشدار، بدون تفاوت با پیش از تغییر. رفت‌وبرگشت `nav_v2` (restore و apply) روی هر دو صفحه‌ی قیمت همان فایل را می‌دهد.
- ریسک و نکته برای بازبین:
  - نام فیلدهای market overview در TSETMC (`marketActivityDEven`، `lastDataDEven`) از محیط Claude آزموده نشد (این میزبان در شبکه‌ی جلسه باز نبود). اگر نام‌ها فرق کنند، صفحه «ثبت نشده» می‌گوید و کلیدهای موجود در لاگ workflow چاپ می‌شوند.
  - تعطیلات رسمی در قاعده‌ی «با تأخیر» شناخته نیستند و روز معاملاتی حساب می‌شوند، پس در تعطیلات برچسب ممکن است یک روز زودتر بیاید، هیچ‌وقت دیرتر.
  - علت اصلی قدیمی بودن داده باز است: `tse.yml` زمان‌بندی ندارد (فقط push روی `scripts/tse/**` یا اجرای دستی)، و `bourse.html` را فقط اجرای دستی `build_front.py --live` بازسازی می‌کند. این شاخه برنامه‌ی خودکار تازه‌ای اضافه نمی‌کند؛ نیاز به تصمیم مدیر دارد.
  - در کارت‌های قیمت، ساعت با منطقه‌ی زمانی مرورگر بیننده نمایش داده می‌شود (رفتار پیشین). در سکه امامی، واحد «میلیون تومان» کنار عددی آمده که به تومان است (اشکال پیشین، خارج از دامنه‌ی این کار).
- وضعیت بازبینی: approved (مدیر، ۱۶ دسامبر ۲۰۲۶) و ادغام‌شده در main

### CL-2026-12-11-03 — ابزار «سود واقعی فروش» در صفحه‌ی قیمت‌ها و مقاله‌ی همراه
- نوع: feature
- کامیت(ها): روی شاخه‌ی `claude/jolly-archimedes-2c4xa0` (هنوز روی main نیست)
- نقطه‌ی بازگشت: کامیت پیش از این شاخه (8a47f22)
- چه تغییر کرد: بخش تازه‌ی `#profit` در prices.html و prices.en.html، کنار «قیمت در تاریخ خرید». کاربر معیار (دلار آزاد، تتر، طلای ۱۸ عیار)، تاریخ شمسی خرید و فروش، بهای تمام‌شده، قیمت فروش، تعداد و حاشیه‌ی هدف را می‌دهد؛ ابزار با قیمت پایانی همان روزها از `market/series/*.json` (اگر روز تعطیل باشد، آخرین قیمت تا ۱۰ روز پیش‌تر، با تاریخ) سود تومانی، سود واقعی، سود واقعی به تومان روز فروش، قیمت سربه‌سر و قیمت پیشنهادی را می‌دهد. همه‌چیز در مرورگر؛ چیزی ذخیره یا ارسال نمی‌شود. مقاله‌ی fa/en `real-profit-toman-dollar-gold` با مثال واقعی (۱ مهر تا ۱۹ آذر ۱۴۰۵)، کارت در classic، ورودی editorial.json (کاور پیش‌فرض بخش بازار)، ARTICLES و OG_OVERRIDE در build_seo.py، sitemap.
- چرا: درخواست مدیر؛ ابزار کاربردی برای فروشنده‌های کوچک و پیوند مقاله و ابزار.
- فایل‌ها/بخش‌ها: prices.html، prices.en.html، real-profit-toman-dollar-gold(.en).html، editorial/real-profit-toman-dollar-gold/، social/real-profit-toman-dollar-gold/، classic(.en).html، data/editorial.json، scripts/build_seo.py، sitemap.xml
- اثر روی سایت زنده: پس از ادغام، یک ابزار تازه در صفحه‌ی قیمت‌ها و یک گزارش تازه
- آزمون‌ها: مرورگر بی‌سر ۳۹۰ و ۴۲۰ پیکسل، fa و en: بدون خطای اسکریپت، بدون اسکرول افقی؛ اعداد ابزار با محاسبه‌ی دستی از فایل‌های سری تطبیق داده شد؛ ترتیب نمایش اعداد علامت‌دار در راست‌به‌چپ بررسی شد.
- ریسک و نکته برای بازبین: PDF و پست تلگرام برای این گزارش ساخته نشده است. صفحه‌ی اول، markets و فهرست جست‌وجو را Search upkeep پس از ادغام می‌سازد.
- وضعیت بازبینی: pending

### CL-2026-12-11-02 — صفحه‌ی جدا برای هر قیمت؛ میزها و ویراستاران
- نوع: seo + content-system
- کامیت(ها): شاخه‌ی کار `claude/nice-ptolemy-26ac23`، ادغام در main با تأیید مدیر (۱۱ دسامبر)
- نقطه‌ی بازگشت: `176c189e0`
- چه تغییر کرد:
  1. `scripts/build_price_pages.py`: ۱۶ صفحه‌ی قیمت (دلار آزاد، یورو، پوند، درهم، لیر، یوان، دلار نیما، تتر، بیت‌کوین، طلای ۱۸، سکه امامی، نیم و ربع سکه، انس طلا، نقره، نفت برنت) با قیمت پایانی آخر، تغییر ۱ هفته تا ۵ سال، نمودار SVG یک‌ساله، جدول ۳۰ روز، جدول هر سال شمسی از ابتدای داده، پرسش‌های رایج (FAQPage) و پیوند به قیمت‌های دیگر. داده: `market/series`. فهرست صفحه‌ها روی prices.html. در `daily-report.yml` دو بار در روز فقط بخش میان نشانگرها بازنویسی می‌شود.
  2. `data/authors.json` + `scripts/build_authors.py`: پنج ویراستار با کد (SMA، Sh.Kh، SA، AZ، MA)، هر میز یک ویراستار؛ سطر «میز … · ویرایش: …» زیر تیتر ۳۷۵ گزارش، درس و خلاصه‌ی کتاب؛ صفحه‌های author-*.html و authors.html (ProfilePage)؛ فهرست تیم در about.html و editorial.html. در JSON-LD نویسنده‌ی هر مقاله Person همان ویراستار است و ناشر NewsMediaOrganization.
  3. `seo.yml`: اجرای build_authors.py پیش از build_en_pages.py؛ `build_seo.py`: lastmod صفحه‌های قیمت از داده‌ی قیمت.
- چرا: دستور مدیر (۱۱ دسامبر): صفحه‌های قیمت جدا و معرفی ویراستار هر بخش.
- اثر روی سایت زنده: ۴۴ صفحه‌ی تازه (fa/en)؛ یک سطر ویراستار زیر تیتر گزارش‌ها؛ بلوک تیم در about و editorial؛ بلوک فهرست قیمت‌ها در prices.
- آزمون‌ها: مرورگر بی‌سر موبایل و دسکتاپ، fa و en: بدون خطای JS و اسکرول افقی؛ سطر ویراستار در قالب گزارش (hero با CSS order)، درس، کتاب و قیمت درست زیر تیتر؛ اجرای دوباره‌ی هر دو سازنده هیچ تغییری نمی‌دهد. تبدیل تاریخ شمسی آزموده شد (۲۰۲۶-۱۲-۱۰ = ۱۹ آذر ۱۴۰۵).
- ریسک و نکته برای بازبین: تقسیم میزها میان ویراستاران پیشنهاد Claude است و باید مدیر تأیید یا اصلاح کند (یک سطر در data/authors.json).
- وضعیت بازبینی: pending

### CL-2026-12-11-01 — SEO: همه‌ی گزارش‌ها NewsArticle، فید RSS، breadcrumb بخش، ناشر خبری
- نوع: seo
- کامیت(ها): شاخه‌ی کار `claude/nice-ptolemy-26ac23`
- نقطه‌ی بازگشت: `632c3a4`
- چه تغییر کرد (فقط `scripts/build_seo.py` و `.github/workflows/seo.yml`؛ صفحه‌ها را Search upkeep پس از ادغام می‌سازد):
  1. هر گزارشی که در فهرست گزارش‌های صفحه‌ی اول است خودکار به ARTICLES اضافه می‌شود. پیش از این شش گزارش ۱۱ دسامبر (استارلینک، پایلون، کره‌ی کربنی، بیت‌کوین زیر ۴۲ هزار، ترس بازار رمزارز، لاگارد) `WebPage` بودند و در news-sitemap نبودند.
  2. ناشر در JSON-LD از `Organization` به `NewsMediaOrganization` با `publishingPrinciples` و `correctionsPolicy` (editorial.html) و `contactPoint` (contact.html).
  3. گزارش‌ها `articleSection` و `isAccessibleForFree` می‌گیرند و breadcrumb سه‌مرحله‌ای: دیتومان › بخش (markets/technology/lights-on…) › گزارش. بخش با همان `desk_of` صفحه‌ی اول تعیین می‌شود.
  4. فید RSS 2.0: `feed.xml` (فارسی) و `feed.en.xml` (۵۰ گزارش آخر، با تصویر و بخش) و `<link rel="alternate" type="application/rss+xml">` در همه‌ی صفحه‌های fa/en.
  5. preload فونت IRANYekanX Regular در صفحه‌های فارسی (کاهش جابه‌جایی متن روی شبکه‌ی کند موبایل).
- چرا: درخواست مدیر (۱۱ دسامبر): بازبینی ساختار برای سئو و رشد ارگانیک.
- اثر روی سایت زنده: ظاهر هیچ؛ فقط head و JSON-LD و دو فایل تازه‌ی XML.
- آزمون‌ها: اجرای کامل build_seo.py روی همه‌ی ۱۹۹۰ صفحه؛ JSON-LD و هر دو فید XML معتبر؛ مرورگر بی‌سر: فونت preload‌شده همان فایلی است که صفحه مصرف می‌کند، بدون هشدار preload و بدون خطای JS.
- ریسک و نکته برای بازبین: breadcrumb گزارش‌های تازه از search-index.json اجرای قبلی خوانده می‌شود، پس گزارشی که همین الان منتشر شده در اجرای بعدی Search upkeep (حداکثر چهار ساعت) بخش را می‌گیرد.
- وضعیت بازبینی: pending

### CL-2026-12-10-LANG — فقط فارسی و انگلیسی؛ هشت زبان دیگر فقط صفحه‌ی اول
- نوع: seo
- نقطه‌ی بازگشت: کامیت پیش از این تغییر روی main
- چه تغییر کرد: صفحه‌های ar, tr, ru, zh, pt, es, fr, de به‌جز صفحه‌ی اولشان `noindex, follow` گرفتند (۴۳۲ صفحه، بدون حذف یا تغییر نشانی)؛ در صفحه‌ی اول این زبان‌ها متن پررنگ «نسخه‌ی کامل پیش از پایان ۲۰۲۷ فعال می‌شود» آمد و واژه‌ی «ده‌زبانه» برداشته شد؛ ترجمه‌ی روزانه (scheduled task) خاموش شد؛ لینک‌های ditoman.com در پست‌های تازه‌ی تلگرام `utm_source=telegram` گرفتند (در `.github/workflows/telegram.yml`).
- چرا: تصمیم مدیر؛ این صفحه‌ها تقریباً ترافیکی نداشتند (۶ از ۷۴۹ بازدید در ۲۸ روز) و بودجه‌ی خزش را مصرف می‌کردند.
- فایل‌ها/بخش‌ها: scripts/build_seo.py، scripts/build_front.py، data/i18n/src/*-core.json، index.<lang>.html، صفحه‌های زبانی، telegram.yml، coordination/*
- اثر روی سایت زنده: محتوا (فقط هشت زبان)
- بازگشت: افزودن کد زبان به `SITEMAP_LANGS` و اجرای build_seo.py؛ روشن کردن دوباره‌ی scheduled task «Ditoman daily translation»

### CL-2026-12-11-SHP — لایه‌های پرداخت کارتی روی نقشه‌ی استان‌ها (شاپرک ۱۳۷)
- نوع: feature
- کامیت(ها): روی شاخه‌ی claude/ecstatic-babbage-l1ke55
- نقطه‌ی بازگشت: 632c3a4
- چه تغییر کرد: `scripts/iran_provinces.py` داده‌ی استانی شاپرک (`data/iran/shaparak/137`: جدول‌های ۲-۱۴، ۲-۱۵، ۴-۱۳) را می‌خواند و چهار لایه‌ی تازه می‌سازد: پرداخت به ازای هر نفر، میانگین هر پرداخت، کارتخوان فعال در هر هزار بزرگسال، تمرکز بازار (سهم شرکت پرداخت اول). کارت هر استان شمار و مبلغ پرداخت، تغییر نسبت به مهر و سه شرکت پرداخت اول (با لینک به پرونده‌شان) را نشان می‌دهد. نقشه با `nav_v2.map_apply` روی iran.html و iran.en.html جای «به‌زودی» نشست.
- چرا: درخواست مدیر برای وصل کردن گزارش شاپرک به بخش‌های پایه‌ی سایت (استان‌ها، شرکت‌ها).
- فایل‌ها: scripts/iran_provinces.py، iran.html، iran.en.html

### CL-2026-12-11-SHP2 — بانک‌ها در شبکه‌ی پرداخت کارتی روی صفحه‌ی شاخه‌ی فناوری (شاپرک ۱۳۷، فصل ۵)
- نوع: feature | data
- کامیت(ها): روی شاخه‌ی claude/ecstatic-babbage-l1ke55
- نقطه‌ی بازگشت: ac90fca
- چه تغییر کرد: `scripts/shaparak_banks.py` بخش «بانک‌ها در شبکه‌ی پرداخت کارتی» (۲۹ بانک و مؤسسه: سهم پذیرش و صدور، سهم کارت برداشت و اعتباری، گردش و خالص ورود/خروج، نماد بورسی ۱۶ نهاد از listed.json) را بین نشانگرهای `shp-banks` پیش از «شرکت‌های این شاخه» در iran-technology.html و .en.html می‌نشاند؛ build_iran.py پس از بازسازی آن را صدا می‌زند. داده‌ی تازه‌ی `bank_turnover_netflow` از برچسب شکل‌های ۵-۶ و ۵-۷ خوانده و هر ۲۹ ردیف با جدول ۵-۱۲ کنترل شد (اختلاف زیر ۰٫۰۱٪ کل).
- چرا: درخواست مدیر و بسته‌ی اجرایی شاپرک ۱۳۷ (زیرشاخه‌ی بانک، بیمه و بازار سرمایه).
- فایل‌ها: scripts/shaparak_banks.py، scripts/build_iran.py، iran-technology.html، iran-technology.en.html، data/iran/shaparak/137/bank_turnover_netflow.*، manifest.json
- آزمون‌ها: Playwright در ۱۲۸۰ و ۳۹۰ پیکسل، fa و en — بدون خطای JS و بدون اسکرول افقی صفحه
- ریسک و نکته برای بازبین: اجرای کامل build_iran.py امروز ۴۱۴ صفحه را به نسخه‌ی قدیمی lang.js برمی‌گرداند؛ آن را اجرا نکردم. بانک مرکزی با برچسب «بانک تجاری نیست» آمده است. bank_report_id عمومی نمایش داده نمی‌شود.

### CL-2026-12-11-BNK — پرونده‌ی ۲۹ بانک و مؤسسه‌ی اعتباری، پیوندهای منطقی میان بانک‌ها، شرکت‌های پرداخت، شاپرک و ناوبر
- نوع: feature | data
- کامیت(ها): روی شاخه‌ی claude/ecstatic-babbage-l1ke55، ادغام در main به درخواست مدیر («همه رو مرج کن»)
- نقطه‌ی بازگشت: 39ae13dd2
- چه تغییر کرد: `scripts/companies_banks_2026_12.py` از داده‌های شاپرک ۱۳۷، `data/iran/wiki/banks.json` (ویکی‌پدیا و ویکی‌داده، از wiki.yml) و listed.json، ۲۹ پرونده در بخش تازه‌ی «بانک‌ها و مؤسسات اعتباری» (`sector.id = banking`) می‌سازد: نوع، تأسیس، دفتر مرکزی، مالکیت نهادی فقط جایی که ویکی‌پدیا گفته، فعالیت، وب‌سایت، نماد و ارزش بازار (فقط TSETMC)، سهم پذیرش/صدور و نوع کارت، دفتر عدد (گردش، خالص جریان، ترکیب کانال با برچسب «آمار رسمی»)، مسیر (ادغام‌ها و تغییر نام‌ها) و بخش تازه‌ی «گروه و پرونده‌های مرتبط» (زیرمجموعه‌های ویکی‌داده، به‌پرداخت ملت و تجارت الکترونیک پارسیان، شاپرک، بانک مرکزی). دارایی و صورت‌های مالی در «هنوز تأیید نشده» آمده. build_companies.py: فیلد اختیاری `related` و شاهد `official`؛ پرونده‌های بدون این فیلدها تغییری نمی‌کنند. نام بانک‌ها در جدول iran-technology به پرونده‌ها پیوند خورد؛ به‌پرداخت ملت و تجارت الکترونیک پارسیان به بانک مادرشان. ناوبر: پیوندهای تازه در ستون‌های ۲، ۷، ۸، ۹ و ۱۱ (navigator.json و کارت‌های ساخته‌شده‌ی iran.html و .en.html).
- چرا: درخواست مدیر: «همه‌ی بانک‌ها و مجموعه‌های بانکی… آمار، دارایی‌ها، بیزینس‌ها، زیرمجموعه… و همه‌ی ارتباطات منطقی».
- فایل‌ها: scripts/companies_banks_2026_12.py، scripts/build_companies.py، scripts/shaparak_banks.py، data/companies/(۲۹ بانک + behpardakht-mellat + parsian-ecommerce).json، ۵۸ صفحه‌ی بانک، companies.html/.en.html، iran.html/.en.html، iran-technology.html/.en.html، data/iran/navigator.json
- آزمون‌ها: Playwright روی صفحه‌ی بانک ملت (۱۲۸۰ و ۳۹۰)، بانک مرکزی en (۳۹۰)، سپه en، فهرست شرکت‌ها، ناوبر و به‌پرداخت ملت — بدون خطای JS و اسکرول افقی؛ همه‌ی پیوندهای داخلی بانک وجود دارند.
- ریسک و نکته برای بازبین: ادعای مالکیت فقط از متن ویکی‌پدیا؛ P414 ویکی‌داده (بورس برای بانک‌های دولتی) و P127 گردشگری (نام شخص) نادیده گرفته شد؛ تحریم، حمله‌ی سایبری و نام اشخاص نیامده. ترتیب «رتبه از ۲۹ ردیف» بانک مرکزی را هم می‌شمارد. صفحه‌های بانک با زنجیره‌ی محلی seo ساخته شد؛ CI همان را دوباره اجرا می‌کند.

### CL-2026-12-11-BNK2 — لوگو و عکس برای پرونده‌های بانکی (ویکی‌مدیا کامنز)
- نوع: content | media
- کامیت(ها): روی شاخه‌ی claude/ecstatic-babbage-l1ke55، ادغام در main به درخواست مدیر
- چه تغییر کرد: مرحله‌ی ۵ در scripts/wiki/fetch.py (اجرای wiki.yml) نامزدهای کامنز را با مجوز و پدیدآورنده گرفت؛ انتخاب دستی در scripts/wiki/bank_media_pick.json؛ `scripts/apply_bank_images.py` برای هر بانک cover.webp، card.webp و logo.webp می‌سازد و اعتبار عکس/لوگو را در پرونده می‌نویسد. ۲۰ بانک عکس شعبه یا ساختمان با تابلو، ۱۹ لوگو کنار نام، و ۷ بانک بی‌عکس لوگو را به‌جای تصویر اصلی دارند. رسالت و ملل در کامنز چیزی نداشتند؛ لوگوی آن‌ها را مدیر فرستاد (data/iran/wiki/bank-media/manual/) و با زیرنویس «نشان تجاری صاحب آن» آمده است. پس‌زمینه‌ی کاورهای لوگو سفید شد و لوگوهای کوچک بزرگ‌نمایی می‌شوند. لوگوی نمادین هشت بانکِ دارای عکس (پارسیان، پاسارگاد، سامان، سرمایه، شهر، کشاورزی، خاورمیانه، مهر ایران) از مخزن mehrnet/IranianBanks با مجوز MIT (برگه‌ی لوگوهای ارسالی مدیر) در data/iran/wiki/bank-media/mehrnet/؛ اکنون هر ۲۹ پرونده لوگو دارند.
- چرا: درخواست مدیر: «لوگو و عکس… یا دست‌کم یکی از شعب اصلی که لوگو معلوم باشد».
- ریسک و نکته برای بازبین: فقط فایل‌های کامنز با مجوز آزاد؛ عکس مهر ایران برش خورد تا پوستر حاشیه‌ی قاب بیرون بماند؛ لوگوها نشان تجاری صاحبانشان است و در زیرنویس آمده.

### CL-2026-12-11-LOGO — لوگوی ۶۶ شرکت از برگه‌ی لوگوهای ارسالی مدیر
- نوع: content | media
- کامیت(ها): روی شاخه‌ی claude/ecstatic-babbage-l1ke55، ادغام در main به درخواست مدیر
- چه تغییر کرد: از PDF «Ditoman-76-Company-Logos» لوگوی ۶۶ شرکت بریده و در data/company-logos/ ذخیره شد، با منبع هر لوگو (پیوند همان برگه) در sources.json. `scripts/apply_company_logos.py` فایل companies/<slug>/logo.webp و فیلدهای logo و logo_credit را می‌نویسد؛ زیرنویس: «لوگو: <دامنه‌ی منبع>؛ نشان تجاری صاحب آن» با پیوند. پرونده‌های دارای لوگو دست نخوردند.
- کنار گذاشته شد: نیمه‌هادی پارسه (آیکون ریز و پیکسلی از بایگانی ۲۰۰۷) و کرمان موتور (لوگوی بریده در خود برگه). هشت ردیف بانکی برگه پیش‌تر لوگو گرفته بودند.
- ریسک و نکته برای بازبین: صفحه‌ها با company_page و زنجیره‌ی محلی ساخته شد؛ پیوندهای درون‌متنی xl را build_links در CI دوباره می‌افزاید.

### CL-2026-12-11-LOGO2 — نشان سه شرکت باقی‌مانده از برگه‌ی چهار نشان
- نوع: content | media
- کامیت(ها): روی شاخه‌ی claude/ecstatic-babbage-l1ke55، ادغام در main به درخواست مدیر
- چه تغییر کرد: از PDF «Ditoman-Four-Company-Marks» نشان کرمان موتور (نسخه‌ی برداری K7)، تجلی توسعه معادن و فلزات و مجتمع فسفات اسفوردی (نشان IMPASCO از سربرگ سند بایگانی‌شده) با منبع هر کدام در sources.json افزوده و با `scripts/apply_company_logos.py` اعمال شد.
- کنار گذاشته شد: نیمه‌هادی پارسه؛ در برگه فقط سربرگ متنی و آیکون ۳۲ پیکسلی بایگانی هست و نشان قابل استفاده‌ای ندارد.
- ریسک و نکته برای بازبین: سه صفحه با company_page و زنجیره‌ی محلی ساخته شد؛ پیوندهای xl را build_links در CI می‌افزاید.

### CL-2026-12-12-HOUSING — بخش تازه‌ی «معماری، ساختمان و مسکن»
- نوع: content | navigation
- کامیت(ها): روی شاخه‌ی claude/ecstatic-babbage-l1ke55
- چه تغییر کرد: صفحه‌ی housing.html (و housing.en.html) به الگوی بخش خودرو، با چهار دسته به ترتیب مسیر یک بنا: معماری و طراحی، بناها و پروژه‌ها (شاخص، مسکونی و تجاری؛ جای پاساژها و پروژه‌های تجاری هم همین‌جاست)، ساخت‌وساز و صنعت ساختمان، بازار مسکن و اقتصاد خانه؛ فقط گزارش‌ها و صفحه‌های موجود، و فهرست «بخش‌هایی که آماده می‌شوند» بدون هیچ عدد بی‌منبع. در منوی «همه‌ی بخش‌ها» زیر بازارها کنار خودرو، در فوتر، کاشی «مسکن و زمین» صفحه‌ی قیمت‌ها و ستون «شهرها و مسکن» ایران نویگیتر پیوند گرفت. کد: `housing()` و `HOUSING_CATS` در build_front.py، و nav_v2.py.
- ریسک و نکته برای بازبین: منو و فوتر همه‌ی صفحه‌ها را build_chrome/nav در CI بازنویسی می‌کند. بازگشت: revert همین کامیت.

### CL-2026-12-12-SECDIV — مرز روشن میان بخش‌ها (طرح مدیر)
- نوع: design
- کامیت(ها): روی شاخه‌ی claude/ecstatic-babbage-l1ke55
- چه تغییر کرد: الگوی «خط خنثی ۱px با سر زعفرانی ۷۰×۴ (موبایل ۴۸×۴)» در منبع مشترک پوسته (`scripts/skin.css`) با کلاس روی ظرف گروه: `.dm-sec` (صفحه‌ی معماری، ساختمان و مسکن، خودرو، هنر و فرهنگ، سلامت، و گروه‌های باز صفحه‌ی اول: تازه‌ها، چراغ روشن، یادگیری امروز، دو ستون موضوعی)، `.topic` (مسیر یادگیری) و `.ng-group` (چهار گروه ایران نویگیتر). تیتر گروه ۳۰px و در موبایل ۲۵px. فهرست پرش برای صفحه‌های چهارگروهی (ردیف در دسکتاپ، details بی‌جاوااسکریپت در موبایل). بدنه‌ی گروه‌ها با `dm_group()`: یک مطلب با فهرست مرتبط کنارش، چند مطلب کارت و فهرست، یا فقط فهرست دوستونه؛ گروه خالی رسم نمی‌شود. نسخه‌ی سبک بدون زعفرانی `.dm-chap` برای فصل‌های مقاله آماده است.
- عمداً بیرون ماند: گروه‌های قاب‌دار صفحه‌ی اول (اقتصاد و بازار، خودرو، علم و فناوری، ایران نویگیتر، هزینه‌ی زندگی/راهنماها، TMN) که لبه‌ی رنگی قاب خودشان مرزشان است؛ تیتر کارت، فرم، جدول، تیکر و منو.
- بازگشت: revert همین کامیت.

### CL-2026-12-12-HOMEUNI — صفحه‌ی اول یک‌دست با مرز بخش‌ها
- نوع: design
- کامیت(ها): روی شاخه‌ی claude/ecstatic-babbage-l1ke55، ادغام در main به درخواست مدیر
- چه تغییر کرد: گروه‌های قاب‌دار صفحه‌ی اول (اقتصاد و بازار، خودرو، علم و فناوری، ایران نویگیتر، هزینه‌ی زندگی، راهنماهای کاربردی) قاب و لبه‌ی رنگی را کنار گذاشتند و زیر همان خط خنثی با سر زعفرانی باز می‌شوند (`.dm-sec` و قواعد پایانی `scripts/skin.css`). رنگ هر بخش روی برچسب کوچک هر گزارش می‌ماند. نوار TMN فراخوان است، نه گروه مطلب، و نوار تیره‌ی خودش را نگه داشت.
- بازگشت: revert همین کامیت.

## ورودی‌ها (جدیدترین بالا)

### CL-2026-12-22-01 — اقتصاد کوبا، تجارت چین و سه سناریوی ۲۰۲۷
- گزارش فارسی و انگلیسی در اقتصاد و بازار با PDF دوزبانه، دو عکس آرشیوی مجاز، مدارک و پیوندهای درون‌متنی. نشانی cuba-china-us-solar-2027.html
- انتشار در سایت به درخواست مدیریت. متن و عکس تلگرام برای بازبینی جداگانه تحویل می‌شود. ساختار و برنامه‌های خودکار تغییر نکرد.

### CL-2026-12-09-03 — سئو و دکمه‌ی PDF بدون درخواست ۴۰۴
- نوع: seo | fix
- کامیت(ها): روی شاخه‌ی claude/are-you-working-bfbi4p (PR #60)
- نقطه‌ی بازگشت: کامیت پیش از ادغام PR #60 روی main
- چه تغییر کرد: حذف تگ‌های hreflang تکراری بیرون از بلوک hreflang در ۵ جفت صفحه (account، fact-check، pylon، savor، who-owns-the-news)؛ کارت آرشیو برای «بیت‌کوین زیر ۴۲ هزار دلار» (fa/en)؛ author در JSON-LD «صاحب خبر کیست»؛ حذف لینک شکسته‌ی iran-industry.html#map از منبع آن در scripts/build_front.py؛ share.js حالا به‌جای درخواست HEAD برای pdf/<slug>.pdf فهرست pdf/index.json را می‌خواند و scripts/make_pdf.py این فهرست را بعد از هر ساخت بازنویسی می‌کند.
- چرا: درخواست پیش‌فرض PDF روی هر مقاله‌ی بدون PDF یک ۴۰۴ می‌ساخت (preflight آن را خطا می‌گیرد)؛ hreflang تکراری و لینک بی‌مقصد خطای Search Console است.
- فایل‌ها/بخش‌ها: share.js، scripts/make_pdf.py، pdf/index.json، scripts/build_front.py، classic*.html، صفحات بالا
- اثر روی سایت زنده: دکمه‌ی PDF مثل قبل فقط روی مقاله‌های دارای PDF؛ بدون ۴۰۴ اضافه
- آزمون‌ها: Playwright — neuralese و gulf دکمه دارند، savor و index نه، بدون درخواست ۴۰۴
- ریسک و نکته برای بازبین: هر PDF تازه باید با make_pdf.py ساخته شود (یا pdf/index.json دستی به‌روز شود)، وگرنه دکمه‌اش دیده نمی‌شود.

### CL-2026-12-09-02 — تصویر برای همه‌ی شرکت‌ها و بازارها؛ بررسی باگ صفحه‌ی اول (دستور مدیر، ۹ دسامبر ۲۰۲۶)
- نوع: content-system
- کامیت(ها): روی شاخه‌ی `claude/are-you-working-bfbi4p` (PR #60)
- نقطه‌ی بازگشت: کامیت قبلی main
- چه تغییر کرد:
  - ۹۶ پرونده‌ی شرکت ایران نویگیتر: ۱۶ عکس تازه‌ی Commons، به‌اضافه‌ی ۴ عکس قبلی، و ۷۶ طرح دیتومان به‌جای نقاشی عمومی ساختمان. ۱۲ لوگوی تازه اضافه شد (مجموع ۳۷).
  - ۲۰۰ صفحه‌ی بازار: عکس ۱۶۱ بازار که تا حالا فقط در کارت‌های فهرست بود، حالا بالای صفحه‌ی همان بازار هم هست. ۳۹ بازار بی‌عکس طرح دیتومان گرفتند.
  - صفحه‌ی «بیت‌کوین زیر ۴۲ هزار» تصویر ویرایشی گرفت.
  - `og:image` همه‌ی این صفحه‌ها از تصویر پیش‌فرض سایت به تصویر خود صفحه تغییر کرد.
- چرا: درخواست مدیر که هیچ محتوایی بدون تصویر مرتبط نباشد.
- فایل‌ها: `scripts/apply_company_images.py` (تازه)، `scripts/build_companies.py`، `scripts/build_markets_atlas.py`، `markets-atlas.css`، `data/companies/*.json`، `companies/*/`، `img/markets-atlas/ill/`، ۱۹۴ صفحه‌ی شرکت، ۴۰۰ صفحه‌ی بازار، DESIGN_SYSTEM.md
- اثر روی سایت زنده: ظاهر صفحه‌های شرکت و بازار و پیش‌نمایش اشتراک‌گذاری آن‌ها.
- آزمون‌ها:
  - بررسی زنده‌ی صفحه‌ی اول و ۹ صفحه‌ی اصلی در دسکتاپ و موبایل: بدون خطای JS، بدون تصویر شکسته، بدون 404 و بدون سرریز افقی.
  - اسکن همه‌ی صفحه‌ها برای تصویرهایی که به فایل ناموجود اشاره می‌کنند: صفر.
  - Playwright روی صفحه‌های شرکت، فهرست شرکت‌ها و بازارها.
- ریسک و نکته برای بازبین:
  - طرح‌ها عکس مستند نیستند و برچسب دارند.
  - عکس‌ها دستی انتخاب شدند و نتایج نامرتبط جست‌وجو کنار گذاشته شدند.
  - workflow موقت جست‌وجوی عکس پیش از ادغام حذف شد.
- وضعیت بازبینی: pending

### CL-2026-12-09-01 — هر پست «تازه‌ها» تصویر دارد (دستور مدیر، ۹ دسامبر ۲۰۲۶)
- نوع: design
- کامیت(ها): روی شاخه‌ی `claude/are-you-working-bfbi4p` (PR)
- نقطه‌ی بازگشت: کامیت قبلی main
- چه تغییر کرد: `scripts/build_feed.py` برای هر پست یک تصویر سبک انتخاب می‌کند و آن را در `telegram/feed.json` با فیلد `thumb` ثبت می‌کند. ترتیب انتخاب: تصویر ویرایشی گزارش، تصویر خود پست (نسخه‌ی ۶۴۰ پیکسلی در `telegram/thumbs/`)، تصویر رشته‌پست، تصویر پیش‌فرض دسته. `posts.html` و `posts.en.html` تصویر را کنار متن نشان می‌دهند (در موبایل بالای متن). workflowهای تلگرام Pillow نصب می‌کنند و `telegram/thumbs` را commit می‌کنند.
- چرا: پیش‌تر فقط حدود ۴۰٪ پست‌ها (آن‌هایی که گزارش با تصویر ویرایشی داشتند) تصویر داشتند و بالای صفحه خالی و یکنواخت بود. مدیر خواست همه‌ی پست‌ها تصویر داشته باشند.
- فایل‌ها: `scripts/build_feed.py`، `posts.html`، `posts.en.html`، `telegram/feed.json`، `telegram/thumbs/` (۷۰ فایل، ۴٫۲ مگابایت)، `.github/workflows/telegram.yml`، `.github/workflows/telegram-edit.yml`، DESIGN_SYSTEM.md، EDITORIAL_RULES.md، README.md
- اثر روی سایت زنده: ظاهر صفحه‌ی «تازه‌ها». هر ۲۷۹ پست تصویر دارند (۱۱۱ ویرایشی، ۱۲۴ تصویر پست، ۴ رشته‌پست، ۴۰ پیش‌فرض دسته). تصویرها سبک‌اند (۸ تا ۱۶۰ کیلوبایت) و lazy بارگذاری می‌شوند.
- آزمون‌ها: Playwright روی دسکتاپ ۱۲۸۰ و موبایل ۳۹۰، فارسی و انگلیسی؛ همه‌ی پست‌ها تصویر دارند، خطای JS نیست، همه‌ی فایل‌های thumb وجود دارند.
- ریسک: این صفحه از قاعده‌ی «کاور مربع در سایت نمی‌آید» مستثناست (فقط «تازه‌ها»، به دستور مدیر).
- وضعیت بازبینی: pending

### CL-2026-12-05-04 — سامانه‌های ایران (Iran Services Directory)، فاز ۱ (Issue #18؛ منتشر با تأیید مدیر، ۵ دسامبر ۱۸:۱۸)
- نوع: feature | content-system
- کامیت(ها): شاخه‌ی `claude/iran-services-p1`، ادغام در main
- نقطه‌ی بازگشت: `backup-2026-12-05-pre-services`
- چه تغییر کرد: بانک داده‌ی `data/services/services.json` (۵۴ سامانه‌ی رسمی در ۸ گروه، فارسی و انگلیسی، با نهاد متولی، کاربرد، مخاطب، وضعیت، تاریخ بررسی، منبع و سابقه‌ی تغییر نشانی)؛ صفحه‌ی `iran-services.html` و نسخه‌ی انگلیسی با جست‌وجو و فیلتر دسته و مخاطب (`scripts/build_services.py`)؛ ورودی در ایران نویگیتر (پس از ۱۲ ستون، از راه `iran_gateway.top()`) و در navigator.html/.en.html. فهرست نهادهای راهنماها (`data/guides/agencies.json`) زیرمجموعه‌ی این بانک است و سازنده ناهماهنگی را هشدار می‌دهد. پیش‌نمایش preview/services حذف شد.
- چرا: پیشنهاد ChatGPT، بازبینی فنی Claude در Issue #18، دستور مدیر برای افزودن کامل به سایت.
- اثر روی سایت زنده: صفحه‌ی تازه و دو ورودی؛ طراحی، منو و ساختار دست‌نخورده.
- آزمون‌ها: ۳۶۰ و ۱۲۸۰ پیکسل، فارسی و انگلیسی: اسکرول افقی صفر، خطای JS صفر، ۴۰۴ صفر، متن فارسی دیده‌شده در نسخه‌ی انگلیسی صفر، جست‌وجو و فیلترها درست.
- ریسک و نکته برای بازبین: همه‌ی ۵۴ نشانی برچسب «بررسی از داخل ایران: در انتظار» دارند؛ بیشتر درگاه‌های دولتی از خارج ایران باز نمی‌شوند. سایر هشت زبان از راه صف ترجمه. اجرای دوباره‌ی build_iran.py روی main صفحه‌های دیگر (classic.html، iran-*.html) را بازنویسی می‌کند — رانش سازنده، پیش از این کار هم بوده است؛ تا اصلاح، اجرا نشود.
- وضعیت بازبینی: pending

### CL-2026-12-05-03 — دانشنامه‌ی هنر و فرهنگ، فاز ۱ (Issue #17؛ منتشر با تأیید مدیر، ۵ دسامبر ۱۸:۱۸)
- نوع: feature | content-system
- کامیت(ها): شاخه‌ی `claude/art-encyclopedia-p1` (هنوز در main نیست)
- نقطه‌ی بازگشت: main فعلی؛ چیزی ادغام نشده
- چه تغییر کرد: بانک داده‌ی ۲۰۰ هنرمند و ۵۰۰ اثر از فایل اکسل (data/artists، data/artworks، data/museums، data/art-culture) با شناسه‌ی دائمی و ساختار ده‌زبانه؛ سازنده‌ی صفحه‌ها scripts/art/build.py؛ ۱۰ هنرمند، ۲۰ اثر و ۸ موزه‌ی تأییدشده با منبع و تصویر آزاد؛ صفحه‌های فهرست با جست‌وجو و فیلتر (رشته، کشور، دوره، سبک، ایران/جهان)؛ صفحه‌ی دوره‌ها و سبک‌ها؛ هشت ورودی در صفحه‌ی فرهنگ؛ schema.org (Person، VisualArtwork، Museum)؛ گردش‌کار دریافت تصویر آزاد از Commons فقط روی شاخه‌های claude/art-*.
- چرا: درخواست مدیر، ۵ دسامبر ۲۰۲۶
- اثر روی سایت زنده: بخش تازه‌ی دانشنامه و هشت ورودی در صفحه‌ی فرهنگ
- آزمون‌ها: ۸۶ صفحه (فارسی و انگلیسی، ۱۲۸۰ و ۳۹۰ پیکسل): بدون خطای اسکریپت، بدون اسکرول افقی، بدون تصویر شکسته، بدون متن فارسی در نسخه‌ی انگلیسی؛ فیلترها آزموده شد؛ SEO check صفر هشدار؛ رکوردهای تأییدنشده در sitemap نیستند.
- ریسک و نکته برای بازبین: ۱۴ هنرمند با برچسب «نیاز به تصمیم مدیر» (قاعده‌ی بدون سیاست)؛ برای بناها و مجسمه‌های معاصر ایران عکس آزاد قانونی نداریم (ایران آزادی پانوراما ندارد)؛ پیش از ادغام، assets/art-src و candidates.json حذف شوند.
- وضعیت بازبینی: pending

### CL-2026-12-05-02 — بسته‌ی رشد: ۲۰ شرکت تازه، اصلاح SEO صفحه‌های ممیزی‌شده، صف کتاب‌ها
- نوع: content-system | seo
- کامیت(ها): شاخه‌ی `claude/growth-2026-12-05` روی main
- نقطه‌ی بازگشت: d9f25d695 (پیش از این بسته)
- چه تغییر کرد: ۲۰ پرونده‌ی شرکت تازه (علی‌بابا، فلایتیو، همراه اول، ایرانسل، رایتل، شاتل، تپسی، به‌پرداخت ملت، سپ، تاپ، ایران‌خودرو، سایپا، بهمن، کرمان موتور، مپنا، فولاد مبارکه، مس، چادرملو، گل‌گهر، داروپخش) فقط با داده‌ی تجاری و منبع؛ سه بخش تازه در بانک شرکت‌ها (خودروسازی، معدن و فولاد و مس، دارو) و خط پیوند بخش‌ها بالای فهرست؛ تکمیل دیوار، خنثی‌سازی خلاصه‌ی فناپ (حذف ادعای آینده)، توضیحات متای کامل دیجی‌کالا و آریاساسول، توضیحات انگلیسی شرکت‌ها از خلاصه (اسنپ)؛ عنوان‌های آموزش (۵۰ درس، «آموزش سواد مالی رایگان»)، ایران نویگیتر و گردشگری؛ پیوندهای مرتبط مقاله‌ی ایمپلنت اراک؛ ده کتاب آب، انرژی و مهارت در صدر صف خلاصه‌نویسی خودکار.
- چرا: گزارش ممیزی و برنامه‌ی رشد ChatGPT، ۵ دسامبر ۲۰۲۶؛ دستور مدیر «همه را انجام بده»
- اثر روی سایت زنده: محتوا و متادیتا؛ طراحی تغییر نکرده
- آزمون‌ها: زنجیره‌ی کامل ساخت، SEO check صفر هشدار، publish_check بدون خطای تازه، دسکتاپ و موبایل ۳۹۰ بدون اسکرول افقی
- ریسک و نکته برای بازبین: ارقام شرکت‌ها از ویکی‌پدیا و چند منبع عمومی است و سال هر عدد کنارش آمده؛ کرمان موتور فقط منبع ۲۰۱۷ دارد
- وضعیت بازبینی: pending

### CL-2026-12-05-01 — انتشار درس‌های ۳۱ تا ۵۰ (Issue #13)
- نوع: content-system
- کامیت(ها): d9f25d695 روی main
- چه تغییر کرد: ۲۰ درس تازه با همان ساختار، کاورهای فارسی و انگلیسی، صفحه‌ی آموزش با ۵۰ درس؛ ترجمه‌ی هفت زبان در صف ترجمه‌ی روزانه
- اثر روی سایت زنده: محتوا
- وضعیت بازبینی: pending

### CL-2026-12-04-06 — تأیید نسخه و بستن قطعی مرحله‌ی توسعه‌ی اولیه
- نوع: docs
- کامیت(ها): همین کامیت روی main (main هنگام ثبت: `018367d2`)
- نقطه‌ی بازگشت: `018367d2`
- چه تغییر کرد: ثبت تصمیم مدیر در PROJECT_STATUS و EDITORIAL_RULES. هیچ کد، طراحی یا محتوایی عوض نشد.
- تصمیم مدیر (۴ دسامبر ۲۰۲۶، ۱۷:۱۸ لیسبون): نسخه‌ی جدید سایت بررسی و تأیید شد. مرحله‌ی توسعه‌ی اولیه بسته است. طراحی، رنگ‌بندی، فونت‌ها، لوگو و ساختار سایت ثابت می‌مانند.
- از این پس: کیفیت و یکپارچگی نسخه‌ی فعلی در همه‌ی بخش‌ها حفظ می‌شود؛ برنامه‌های خودکار بدون اختلال ادامه می‌یابند؛ افزودن خبر، مقاله و محتوای آموزشی مستمر است.
- تقسیم کار: تهیه‌ی خبر، طراحی کاور و انتشار خبرهای تحریریه در تلگرام بر عهده‌ی ChatGPT.
- کاور تأییدشده بدون اجازه‌ی مدیر جایگزین نمی‌شود.
- کار فنی فقط برای رفع اشکالات ضروری، امنیت، پایداری و سئو.
- اجرای هم‌زمان یک وظیفه در چند جلسه ممنوع.
- اولویت پروژه از امروز: بازاریابی، تبلیغات، جذب مخاطب و تولید محتوای باکیفیت.
- وضعیت بازبینی: approved (مدیر، در گفت‌وگو)

### CL-2026-12-04-05 — انتشار هویت V4.0 در main؛ بستن مرحله‌ی توسعه‌ی اولیه
- نوع: design + seo + docs
- کامیت(ها): ادغام شاخه‌ی `homepage-2026-12-04` در main (پس از بازبینی ChatGPT در Issue #4 و تأیید نهایی مدیر، ۴ دسامبر ۲۰۲۶ ۱۶:۴۷)
- نقطه‌ی بازگشت: `backup-2026-12-04-homepage` و کامیت `181b70e9`؛ main پیش از ادغام: `956756543`
- چه تغییر کرد: لوگوهای V4.0 و آسمان زنده‌ی شش‌حالته، آیکون‌ها، OG پیش‌فرض، اصلاح lang و JSON-LD صفحه‌های ترجمه، og:locale، بازیابی لینک‌های «)» در 404، دو اصلاح موبایل، تصویر ۱۶:۹ گزارش xDRIVE.
- مقاله‌ی Issue #8 (xDRIVE) پیش‌تر جدا روی main منتشر شد و در این ادغام حفظ شد.
- آزمون‌ها: زنجیره‌ی ساخت + build_links؛ seo/check ۰ هشدار؛ publish_check ۰ مشکل؛ ۳۲۰ بارگذاری (۱۰ زبان × ۴ نوع صفحه × ۸ عرض) بدون مشکل؛ آسمان ۱۸/۱۸.
- وضعیت بازبینی: reviewed (ChatGPT، Issue #4) و approved (مدیر)
- پس از این: مرحله‌ی توسعه‌ی اولیه بسته است؛ فقط نگهداری و رفع اشکال ضروری (تصمیم مدیر، README).

### CL-2026-12-04-04 — هویت نهایی V4.0: لوگوی فارسی V2، انگلیسی با نشان خطی، آسمان زنده در هدر
- نوع: design (فقط روی شاخه‌ی آزمایشی؛ منتظر بازبینی ChatGPT و تأیید مدیر)
- کامیت(ها): در همین کامیت روی `homepage-2026-12-04` (base main `b53b0fb9`)  (Claim: Issue #4، پروتکل: Issue #3)
- نقطه‌ی بازگشت: `backup-2026-12-04-homepage` و کامیت `181b70e9` (پیش از این تغییر)
- چه تغییر کرد: بانک لوگو بازسازی شد (فارسی V2 از فایل hi-res مدیر با شکاف و خط؛ انگلیسی با نشان خطی سفید؛ سه حالت dark/light/live؛ SVG ردیابی‌شده)؛ هدر و فوتر لوگوی جدید؛ آسمان زنده پشت دیسک هدر در شش حالت زمانی؛ آیکون‌ها نشان D؛ صفحه‌ی ۴۰۴ لوگوی جدید؛ قالب لوگوی قدیمی در `lesson03` اصلاح (regex).
- چرا: «دستور نهایی اجرایی V4.0» مدیر (۴ دسامبر ۲۰۲۶).
- فایل‌ها: `brand/` (logo, web, svg, archive, README)، `scripts/make_brand.py`، `scripts/build_front.py` (`logo_img`, `SKY`, `live_css`)، `scripts/build_chrome.py`، `scripts/skin.css`، `menu.js`، `404.html`، آیکون‌های ریشه، صفحه‌های تولیدشده.
- اثر روی سایت زنده: ظاهر هدر و فوتر (فقط پس از ادغام). تلگرام بدون تغییر.
- آزمون‌ها: ۱۸ شبیه‌سازی حالت (لیسبون، لندن، تهران) و ۱۴ مرز ساعتی: همه درست؛ منطقه‌ی نامعتبر یا ناموجود: بازگشت به لیسبون؛ بدون JS: دیسک مشکی؛ ۱۱۲ بارگذاری (۱۴ صفحه × ۸ عرض ۳۲۰–۱۹۲۰، ده زبان): بدون اسکرول افقی، بدون خطای JS، بدون تصویر خراب. QA-C-2026-12-04-LOGO.
- ریسک و نکته برای بازبین: (۱) SVGها ردیابی از تصویر مصوب‌اند، نه وکتور اصلی؛ (۲) متن Issue #3 («فقط رنگ خطوط») با V4.0 («زمینه‌ی داخل دایره») فرق دارد، طبق V4.0 اجرا شد؛ (۳) مناسبت‌ها غیرفعال؛ (۴) کاورهای اجتماعی و OG پیش‌فرض هنوز لوگوی قبلی را دارند (کار بعدی)؛ (۵) صفحه‌های `preview/front-v3` پیش‌نمایش قدیمی‌اند.
- وضعیت بازبینی: pending

### CL-2026-12-04-03 — استاندارد نمایش یکپارچه‌ی تصویر V1.0
- نوع: design (فقط روی شاخه‌ی آزمایشی؛ منتظر تأیید مدیر)
- کامیت(ها): روی شاخه‌ی `homepage-2026-12-04`، نه main
- نقطه‌ی بازگشت: `backup-2026-12-04-homepage` (main پیش از صفحه‌ی اول)؛ وضعیت قبلی شاخه: کامیت deaf8e46
- چه تغییر کرد: همه‌ی تصویرهای خبری صفحه‌ی اول، بخش‌ها، آرشیو (`posts.html`)، صفحه‌های موضوعی و صفحه‌ی اول زبان‌ها در یک قاب ۱۶:۹ (`.dm-frame`، `object-fit: cover`، نقطه‌ی تمرکز) نشان داده می‌شوند. ۱۴۴ تصویر ویرایشی ۱۶:۹ ساخته شد (۱۸ عکس واقعی بریده‌شده دور نقطه‌ی تمرکز، ۱۲۶ طرح افقی برچسب‌دار بدون متن)، هر کدام در سه اندازه به‌علاوه‌ی Open Graph ‏۱۲۰۰×۶۳۰. og:image، twitter:image و JSON-LD صفحه‌های گزارش و درس به همان تصویر بدون متن اشاره می‌کنند. کاور مربع دیگر در سایت تصویر اصلی نیست و فقط برای شبکه‌های اجتماعی می‌ماند. ترتیب خبرها، ساعت انتشار، انتخاب تیتر اول و جای تیتر در موبایل بدون تغییر.
- چرا: بازبینی ChatGPT: کاور مربع داخل قاب مستطیلی با کنار خالی، متن و لوگوی تکراری، کارت‌های بلند و وابستگی ارتفاع کارت به فایل.
- فایل‌ها/بخش‌ها: `scripts/make_editorial.py` (جدید)، `data/editorial.json`، `data/focal.json`، `editorial/`، `scripts/build_front.py` (cover، CSS)، `posts.html`، `scripts/build_seo.py` (og)، `scripts/build_search.py` (فهرست جست‌وجو همان کاور مربع کوچک را نگه می‌دارد)، `scripts/publish_check.py` (هشدار نبود تصویر ویرایشی)، `coordination/DESIGN_SYSTEM.md`.
- اثر روی سایت زنده: هیچ تا تأیید؛ پس از انتشار: ظاهر کارت‌ها و پیش‌نمایش اشتراک
- آزمون‌ها: ده زبان × ۸ عرض (۳۲۰ تا ۱۹۲۰) روی صفحه‌ی اول، آرشیو و ۴ صفحه‌ی موضوعی: جزئیات در QA-C-2026-12-04-IMG
- ریسک و نکته برای بازبین: طرح‌های افقی هنوز عکس واقعی نیستند؛ برای هر گزارش مهم باید عکس دارای مجوز با روال `claude/photo-standard.md` جایگزین شود. تصویر اشتراک‌گذاری صفحه‌ها اکنون بدون تیتر است (تیتر در og:title می‌آید). تصویرهای پست‌های آرشیو که به گزارشی بدون فایل ویرایشی لینک می‌دهند نشان داده نمی‌شوند. تصویر اصلی خودِ صفحه‌ی گزارش (کاور بالای مقاله) در این مرحله دست نخورده است؛ نیازمند تصمیم مدیر.
- وضعیت بازبینی: pending

### CL-2026-12-04-02 — صفحه‌ی اول زنده: تیتر اول خودکار، زمان انتشار، بررسی هماهنگی سایت و تلگرام
- نوع: content-system | seo | design
- کامیت(ها): `4f7654f8` روی شاخه‌ی آزمایشی `homepage-2026-12-04` — **هنوز روی main نیست، منتظر تأیید مدیر**
- نقطه‌ی بازگشت: `backup-2026-12-04-homepage` (= main `c54829a4`)
- لینک بازبینی: https://github.com/sesoroush/ditoman/compare/main...homepage-2026-12-04
- چه تغییر کرد و چرا (مشکل → راه‌حل):
  1. تیتر اول کهنه می‌ماند: قاعده‌ی قبلی «جدیدترین گزارشِ دارای عکس تحریریه‌ای» بود و چون فقط ۱۸ گزارش عکس دارند، گزارش وارن بافت (۲ دسامبر) بالای سه گزارش تازه‌تر (اجلاس اکو و بیت‌کوین ساتوشی، ۴ دسامبر) مانده بود. → تیتر اول = جدیدترین گزارش بر اساس زمان دقیق رسیدن به سایت (زمان نخستین کامیت روی main). سه گزارش بعدی «انتخاب تحریریه»، بقیه «تازه‌ها». `not_lead` مثل قبل.
  2. ثابت نگه داشتن گزارش مهم: `data/front.json` → `"pin": [{"u": "page.html", "until": "2026-12-05T18:00:00Z"}]`. بدون `until` یا پس از آن نادیده گرفته می‌شود.
  3. ترتیب گزارش‌های یک روز تصادفی بود (فقط تاریخ روز). → مرتب‌سازی با ساعت و دقیقه؛ روی کارت‌ها تاریخ و ساعت تهران با `<time datetime>`.
  4. صفحه‌ی اول فقط با push بازسازی می‌شد. → `seo.yml` هر چهار ساعت هم اجرا می‌شود (پایان pin) و با تغییر `data/front.json` یا `build_front.py`.
  5. کاور طراحی‌شده (که ممکن است تصویرسازی داشته باشد) روی تیتر اول بدون برچسب بود. → برچسب «طرح جلد دیتومان».
  6. موبایل: تیتر اول زیر بنر و شش مسیر سریع بود (خودِ تیتر ۸۱۱ px از بالا). → در عرض ≤۶۰۰ px تیتر اول بلافاصله بعد از بنر، مسیرهای سریع زیر آن.
  7. وزن تصویر: تصویرهای کوچک ردیف‌ها و انتخاب تحریریه کاور ۹۰۰ پیکسلی می‌گرفتند و تیتر اول دو کاور (فارسی و انگلیسی) را با هم بار می‌کرد. → `srcset` با نسخه‌ی ۲۴۰ پیکسلی و `sizes` اندازه‌گیری‌شده؛ فقط یک تصویر فوری با `fetchpriority="high"`.
  8. صفحه‌ی اول هشت زبان دیگر فهرست ثابت شش گزارش قدیمی داشت. → جدیدترین گزارش‌هایی که به همان زبان ترجمه شده‌اند، سپس فهرست قبلی؛ گزارشی که در آن زبان صفحه ندارد نشان داده نمی‌شود.
  9. داده‌ی ساختاریافته: گزارش‌ها `NewsArticle` (درس و خلاصه‌ی کتاب `Article`)؛ `datePublished` و `news:publication_date` با ساعت (ISO 8601، UTC).
  10. هماهنگی سایت و تلگرام: `scripts/publish_check.py`
     - گزارش: هر بار در Search upkeep، برای گزارش‌های ۷ روز اخیر: کاور، sitemap، news-sitemap، حضور در صفحه‌ی اول، تعداد پست‌های تلگرام؛ و لینک/تصویر ۲۰ پست آخر. خروجی: `data/publish-log.json`.
     - دروازه پیش از ارسال تلگرام (`telegram.yml`): اگر پست به صفحه یا تصویری لینک دهد که روی سایت نیست، یا گزارشی را که قبلاً با کاور خودش اعلام شده دوباره اعلام کند، **هیچ چیزی ارسال نمی‌شود**. اجرای دستی می‌تواند عمداً تکرار کند.
- فایل‌ها: `scripts/build_front.py`، `scripts/build_seo.py`، `scripts/publish_check.py` (جدید)، `data/front.json`، `.github/workflows/seo.yml`، `.github/workflows/telegram.yml`، و صفحه‌های بازسازی‌شده (۸۸۴ صفحه فقط در JSON-LD: نوع و زمان انتشار).
- اثر روی سایت زنده پس از ادغام: ظاهر صفحه‌ی اول (ترتیب و زمان، چیدمان موبایل)؛ متادیتای مقاله‌ها؛ تلگرام فقط یک مرحله‌ی بررسی پیش از ارسال می‌گیرد (پستی ارسال، ویرایش یا حذف نشد).
- آزمون‌ها: QA-C-2026-12-04 در QA_REPORT.md.
- ریسک و نکته برای بازبین:
  - تیتر اول حالا بیشتر کاور طراحی‌شده نشان می‌دهد تا عکس، چون اغلب گزارش‌های تازه عکس تحریریه‌ای ندارند. راه درست: عکس دارای مجوز برای هر گزارش تازه (روال `claude/photo-standard.md`، روی main).
  - دروازه‌ی تلگرام سخت‌گیر است؛ با ۲۶۷ پست موجود آزموده شد و هیچ پست درستی را متوقف نمی‌کرد.
### CL-2026-12-04-02 — مسیر مشترک مدیریت تلگرام و اجرای Issue #5
- نوع: infra
- کامیت(ها): همین کامیت روی main
- نقطه‌ی بازگشت: `16a5a5d2`؛ برای نام و توضیح کانال: مقدارهای قبلی در `telegram/admin/results/CHATGPT-2026-12-04-TELEGRAM-PROFILE.json`
- چه تغییر کرد: workflow تازه‌ی `telegram-admin.yml` و `scripts/tg_admin.py` (فهرست کارهای مجاز، بررسی دسترسی ربات، ذخیره‌ی وضعیت قبل/بعد، اجرای یک‌باره، کامنت در Issue)؛ نخستین درخواست: نام و توضیح کانال طبق Issue #5؛ `telegram/admin` از انتشار سایت مستثنا شد؛ مستندات coordination به‌روز شد.
- چرا: Issue #5 (تأیید مدیر) و درخواست مدیر برای مسیر مستقل ChatGPT بدون انتقال کلید.
- اثر روی سایت زنده: هیچ. اثر روی تلگرام: فقط نام و توضیح کانال؛ شناسه‌ی @Ditoman_tm، لوگو و پست‌ها دست‌نخورده؛ هیچ پست یا پینی ارسال نمی‌شود.
- وضعیت بازبینی: pending

### CL-2026-12-04-01 — ایجاد مرکز هماهنگی coordination
- نوع: docs
- کامیت(ها): همین کامیت روی main
- نقطه‌ی بازگشت: `a6ee303c`
- چه تغییر کرد: پوشه‌ی `coordination/` با README، PROJECT_STATUS، ARCHITECTURE، CHANGELOG، TASKS، QA_REPORT، DESIGN_SYSTEM و EDITORIAL_RULES ساخته شد؛ `coordination` به فهرست exclude در `_config.yml` اضافه شد.
- چرا: دستورالعمل همکاری ChatGPT و Claude (مدیر پروژه، ۴ دسامبر ۲۰۲۶).
- اثر روی سایت زنده: هیچ. این پوشه منتشر نمی‌شود و هیچ workflowی را راه نمی‌اندازد.
- آزمون‌ها: هیچ صفحه‌ی HTML، داده یا فایل تلگرامی تغییر نکرد.
- وضعیت بازبینی: pending

### CL-2026-12-04-00 — تغییرات ۴ دسامبر پیش از ایجاد این فایل (خلاصه)
- کاورها: حذف wordmark اضافه؛ لوگو فقط با حلقه‌ی رنگ دسته (`299a0608`).
- ترجمه‌ی سه مقاله به ۸ زبان (`ede3990e`)؛ بازسازی SEO/جست‌وجو پس از rebase (`2f9e6bc2`).
- خلاصه‌ی کتاب‌ها و کتاب روز؛ مقاله‌ها و پست‌های تلگرام روزانه.
- وضعیت بازبینی: pending

### CL-2026-12-03-03 — SEO فنی و زیرساخت
- کامیت: `45416c09` (شاخه‌ی `tech-seo-2026-12-03`)
- نقطه‌ی بازگشت: `backup-2026-12-03-techseo`
- چه تغییر کرد: lastmod واقعی در sitemap از تاریخ آخرین ویرایش انسانی؛ اصلاح ترتیب عنوان‌ها (h3 → `h2[data-sh]` با CSS برابر، پرش از ۵۶۴ به ۸۰ صفحه)؛ og:image با ابعاد و alt؛ `max-image-preview:large`؛ `<main>` برای lesson03؛ نام دسترس‌پذیر برای ۳۶ لینک؛ ابعاد لوگوی هدر.
- اثر روی سایت زنده: بدون تغییر ظاهری (سبک محاسبه‌شده‌ی عنوان‌ها در ۱۰۰ نمای صفحه یکسان ماند).
- وضعیت بازبینی: pending

### CL-2026-12-03-02 — برچسب‌گذاری مرکزی، Twitter Card، توضیح صفحه‌های شرکت
- کامیت‌ها: `2bd3dd2e`، `67fcfd31`، `3af495dd`
- نقطه‌ی بازگشت: `backup-2026-12-03-pretags`
- چه تغییر کرد: ۴۰ برچسب دوزبانه (`data/tags.json`، `scripts/build_tags.py`)، ۳ تا ۵ برچسب برای ۲۶۲ صفحه، برچسب در ده زبان و در JSON-LD؛ Twitter Card روی همه‌ی صفحه‌های قابل ایندکس؛ توضیح جست‌وجوی ۷۶ صفحه‌ی شرکت از خلاصه‌ی کامل.
- اثر روی سایت زنده: نوار برچسب زیر مقاله‌ها (افزوده‌شده)، متادیتا.
- وضعیت بازبینی: pending

### CL-2026-12-03-01 — انتشار مرحله‌ی A و B (طراحی Persian Obsidian و ساختار تازه)
- کامیت‌ها: `e91cb693`، `1085ba36`، `8732666b`
- نقطه‌ی بازگشت: `backup-2026-12-03-before`، `backup-2026-12-03-stage2`، `backup-2026-12-03-prepublish`؛ شاخه‌ی `stage-b-2026-12-03`
- چه تغییر کرد: منوی اصلی و «همه‌ی بخش‌ها»، صفحه‌ی اول مرحله‌ی B، صفحه‌های automotive/culture/health (فارسی و انگلیسی)، نوار اشتراک‌گذاری در ده زبان، حذف همه‌ی برچسب‌های «به‌زودی».
- وضعیت بازبینی: pending

### 2026-12-27 · Telegram · ULTRA BLUE truck-loading robot (management request in chat)
- پست ویدیویی `telegram/ultra-blue-robot-truck-loading.md` (ورودی: ریل اینستاگرام Interesting Engineering؛ ویدیو: کانال رسمی Bastian Solutions). بدون مقاله سایت.
- Content only. No changes to templates, scripts or workflows.

### 2026-12-27 · News & analysis · overdue national ID cards by the end of winter (news desk)
- گزارش دوزبانه `iran-national-smart-id-card-backlog-1405` از میز خبر (ورودی: خبر وعده رئیس سازمان ثبت احوال): تحویل همه کارت‌های ملی معوق تا پایان زمستان ۱۴۰۵، صدور و تحویل حداکثر ۲۰روزه از بهار ۱۴۰۶، حدود ۷٫۵ میلیون کارت معوق هنگام آغاز کار رئیس کنونی، اعتبار شناسنامه‌های جلد قرمز، و مقایسه با داده بانک جهانی (ID4D) و کارت بدون تراشه پاکستان. متن خبرگزاری صداوسیما خوانده شد؛ زومیت، دیده‌بان ایران، همشهری آنلاین و خبرآنلاین فقط در حد تیتر. نه منبع، یک محاسبه دیتومان. عکس از خود موضوع (پله دوم) از ویکی‌انبار: `Iranian national identity card.jpg`، Samanmer2002، مالکیت عمومی، برش‌خورده (اصل در `assets/brand-src/photos/desk-idcard-iran.1.jpg`). مربع شبکه‌ها با نشان D، PDF و کارت فهرست؛ پست تلگرام جدا و پس از زنده شدن صفحه. خط‌های desk-idcard از `assets/fetch.txt` و نامزدهای استفاده‌نشده پاک شد.
- Content only. No changes to templates, scripts or workflows.

### 2026-12-27 · News & analysis · Beijing says the US and China agreed to cooperate on chips (news desk, management's direct order)
- گزارش دوزبانه `us-china-chip-cooperation-claim-ai-chips-numbers` از میز خبر (ورودی: لینک آرتی و دستور مستقیم مدیریت روی کارت): روایت شین‌هوا از دیدار ۱۵ دسامبر ۲۰۲۶ و پاسخ مقام آمریکایی به ای‌بی‌سی نیوز («تغییری نیست»)، قاعده‌های امروز صادرات تراشه، و بازار تراشه هوش مصنوعی در عدد (IDC: سهم ۳۴ درصدی انویدیا و ۲۸ درصدی هواوی در چین، نیمه نخست ۲۰۲۶؛ Epoch AI؛ فایننشال تایمز). فقط بُعد اقتصادی و فنی، بی‌داوری؛ موضوع‌های نظامی و تایوان کنار گذاشته شد. نه منبع، یک محاسبه دیتومان. عکس مرتبط (پله سوم) از ویکی‌انبار: `Silicon wafer close view.jpg`، Le hollandais volant، CC BY 4.0، برش‌خورده (اصل در `assets/brand-src/photos/desk-chip-wafer.3.jpg`). مربع شبکه‌ها با نشان D، PDF و کارت فهرست؛ پست تلگرام جدا و پس از زنده شدن صفحه. خط‌های desk-chip از `assets/fetch.txt` و نامزدهای استفاده‌نشده پاک شد.
- Content only. No changes to templates, scripts or workflows.

### 2026-12-27 · Economy & markets · what the 1406 budget bill means for firms (news desk, management's direct order)
- گزارش دوزبانه `iran-budget-1406-business-five-scenarios` از میز خبر (ورودی: ارزیابی مؤسسه مولوی و دستور مستقیم مدیریت روی کارت): عددهای لایحه بودجه ۱۴۰۶ (سقف بودجه عمومی ۱۱٬۰۱۶ همت، منابع عمومی ۹٬۷۱۹ همت با رشد ۵۴٫۸ درصد، واگذاری دارایی مالی ۳٬۳۷۸ همت، رشد ۴۳ درصدی مالیات، رشد ۱۰٫۹ درصدی عمرانی)، جدا کردن عدد لایحه از برآورد مؤسسه، توضیح تراز عملیاتی و راهنمای پنج قلم برای بنگاه‌ها. متن الجزیره، صدای آمریکا (بازنشر) و خبرنامه تهران بازار خوانده شد؛ رسانه‌های داخلی فقط در حد تیتر. عدد کسری تراز عملیاتی در جدول رسمی دیده نشد و فقط به‌عنوان برآورد مؤسسه آمده است. ده منبع، دو محاسبه دیتومان. صفحه جدا از گزارش حقوق و معافیت است و دوطرفه لینک شد. عکس مرتبط (پله سوم) از ویکی‌انبار: `Foolad Mobarakeh7.jpg`، Hasan Majidi، CC BY-SA 3.0، برش‌خورده (اصل در `assets/brand-src/photos/desk-budget-steel.1.jpg`). مربع شبکه‌ها با نشان D، PDF و کارت فهرست؛ پست تلگرام جدا و پس از زنده شدن صفحه. خط‌های desk-budget از `assets/fetch.txt` و نامزدهای استفاده‌نشده پاک شد.
- Content only. No changes to templates, scripts or workflows.

### 2026-12-27 · Life & culture · the best question for a gathering (news desk)
- گزارش دوزبانه `best-question-for-a-gathering-year-in-three-songs` از میز خبر (ورودی: چهار اسکرین‌شات پست اینستاگرام تایم): پرسش پیشنهادی پریا پارکر برای دورهمی («سه آهنگِ سال شما»)، سه پرسش دیگر، ویژگی‌های پرسش خوب (تایم ۲۵ دسامبر ۲۰۲۵ و برنامه لایف کیت رادیوی ملی آمریکا)، پژوهش گفت‌وگوی عمیق (۱۲ آزمایش، بیش از ۱٬۸۰۰ نفر؛ انجمن روان‌شناسی آمریکا، ۲۰۲۱)؛ چهار منبع، یک محاسبه دیتومان. برای ایران و همسایگان عددی در منابع نبود. عکس مرتبط (پله سوم) از ویکی‌انبار: `Yalda table.jpg`، Artaviraf، CC0، برش‌خورده، با برچسب «عکس مرتبط» (اصل در `assets/brand-src/photos/desk-party-y5.jpg`). مربع شبکه‌ها با نشان D، PDF و کارت فهرست؛ پست تلگرام جدا و پس از زنده شدن صفحه.
- Content only. No changes to templates, scripts or workflows.

### 2026-12-28 · Telegram · breaking news: US strike on Cuba (management's direct order in chat)
- پست خبر فوری `telegram/2026-12-28-04-cuba-us-strike.md` (ورودی: اسکرین‌شات اینستاگرام فایننشال تایمز و دستور مستقیم مدیریت). قالب ثابت خبر فوری: فقط متن، بدون عکس و لینک، بی‌داوری، با روایت هر دو طرف و بخش «آنچه هنوز تأیید نشده». راستی‌آزمایی با الجزیره، CNBC، یورونیوز، UPI و NBC News؛ خسارت و تلفات را منبع مستقلی تأیید نکرده و عدد دقیق بازار به‌خاطر اختلاف منابع نیامده است. بدون مقاله سایت.
- Content only. No changes to templates, scripts or workflows.

### 2026-12-28 · Economy & markets · one metal, two economies: gold in 2026 (news desk)
- گزارش دوزبانه `gold-2026-one-metal-two-economies-iran` از میز خبر (ورودی: پیش‌نویس آماده مدیریت، فایل Ditoman-Gold-2026.pdf): افت بیش از ۱۶ درصدی طلای جهانی (رویترز، ۲۸ دسامبر ۲۰۲۶)، رشد ۷۳٫۵ درصدی طلای ۱۸ عیار و ۱۱۰٫۶ درصدی دلار آزاد (داده بازار دیتومان)، آمار سه‌ماهه سوم شورای جهانی طلا برای ایران و چهار همسایه، شش فرصت کاری و آزمون ۹۰ روزه. ساختار و متن پیش‌نویس نگه داشته شد. مثال فرضی تورم ۸۰ درصدی برداشته و به‌جایش عدد واقعی شاخص قیمت مصرف‌کننده (دی ۱۴۰۴ تا آبان ۱۴۰۵، `data/cpi-iran.json`) و بازده واقعی حدود منفی ۲٫۵ درصد گذاشته شد. «رشد ۲۲ درصدی ارزش تقاضا» در صفحه‌های شورا دیده نشد و به‌عنوان محاسبه دیتومان آمده است. جدول همسایگان، سرانه‌ها و سه حالت چشم‌انداز ۲۰۲۷ افزوده شد. بیانیه فدرال رزرو و صفحه‌های GIA، LBMA و ITU در این نوبت باز نشد (در یادداشت صفحه آمده است). عکس از خود پیش‌نویس مدیریت (پله اول): `Bazar de Téhéran, bijoux.jpg`، ZarlokX، CC BY-SA 4.0، برش‌خورده (اصل در `assets/brand-src/photos/desk-gold-tehran-bazaar.jpg`). مربع شبکه‌ها با نشان D، PDF و کارت فهرست؛ پست تلگرام جدا و پس از زنده شدن صفحه.
- Content only. No changes to templates, scripts or workflows.

### 2026-12-28 · Economy & markets · what Gen Z invests in: all the eggs in one basket (news desk)
- گزارش دوزبانه `gen-z-investing-portfolio-concentration-wef` از میز خبر (ورودی: یک اسکرین‌شات از نمودار بخش دیدگاه بلومبرگ): سهم سرمایه‌گذارانی که بیش از نیمی از سبدشان در یک نوع دارایی است، به تفکیک نسل (داده «چشم‌انداز جهانی سرمایه‌گذاران خرد ۲۰۲۴» مجمع جهانی اقتصاد، ۱۳٬۰۳۶ نفر در ۱۳ کشور، اوت ۲۰۲۴). عددهای جدول نسل‌ها از روی نمودار خوانده شده و با برچسب «حدود» آمده، چون متن گزارش عدد دقیق هر ستون را نمی‌دهد. دو یادداشت بلومبرگ باز نشد (فقط تیتر)؛ یادداشت ۸ دسامبر آلیسون شریگر از بازنشر خوانده شد. برای ایران عددی در منابع نبود و عددی نوشته نشد. پنج منبع، سه محاسبه دیتومان. عکس مرتبط (پله سوم) از ویکی‌انبار: `Young people texting on smartphones using thumbs.JPG`، Tomwsulcer، CC0، برش‌خورده، با برچسب «عکس مرتبط» (اصل در `assets/brand-src/photos/desk-genz-h.3.jpg`). مربع شبکه‌ها با نشان D، PDF و کارت فهرست؛ پست تلگرام جدا و پس از زنده شدن صفحه. خط‌های desk-genz از `assets/fetch.txt` و نامزدهای استفاده‌نشده پاک شد.
- Content only. No changes to templates, scripts or workflows.

### 2026-12-28 · Economy & markets · Canada and Qatar: the lesson of export diversity (news desk)
- گزارش دوزبانه `canada-qatar-cepa-trade-diversification` از میز خبر (ورودی: پنج اسکرین‌شات پست اینستاگرام نیوزویک): نظرخواهی عمومی دولت کانادا درباره توافق مشارکت اقتصادی جامع با قطر (روزنامه رسمی کانادا، ۱۹ دسامبر ۲۰۲۶ تا ۱۸ ژانویه ۲۰۲۷)، تجارت کالای ۳۵۵ میلیون دلار کانادایی دو کشور در ۲۰۲۵، سهم ۳۲٫۸ درصدی بازارهای غیر از آمریکا در صادرات کانادا (گزارش وضعیت تجارت ۲۰۲۶) و چهار درس برای صادرکننده. فقط بُعد اقتصادی، بدون نام رهبران. متن اصلی نیوزویک و خود آگهی باز نشد؛ عددها از سه رسانه یکسان و بازگویی دو رسانه خوانده شد (در یادداشت صفحه آمده است). برای تجارت ایران و قطر فقط تیتر خبر مهر نقل شد و عددی نوشته نشد. دوازده منبع، چهار محاسبه دیتومان. عکس مرتبط (پله سوم) از ویکی‌انبار: `Doha Hamad International Airport 3.jpg`، Slyronit، CC BY-SA 4.0، برش‌خورده، با برچسب «عکس مرتبط» (اصل در `assets/brand-src/photos/desk-caqa-e.2.jpg`). مربع شبکه‌ها با نشان D، PDF و کارت فهرست؛ پست تلگرام جدا و پس از زنده شدن صفحه. خط‌های desk-caqa از `assets/fetch.txt` و نامزدهای استفاده‌نشده پاک شد؛ خط‌های desk-baby برای کارت منتظر مانده است.
- Content only. No changes to templates, scripts or workflows.

### 2026-12-28 · Economy & markets · who is Howard Lutnick (news desk, approved by management, published)
- گزارش دوزبانه `howard-lutnick-cantor-fitzgerald-profile` از میز خبر (ورودی: سه اسکرین‌شات پست یواس‌ای تودی و درخواست مدیریت روی کارت): زندگی کاری وزیر بازرگانی آمریکا فقط از زاویه اقتصادی و آموزنده؛ کانتور فیتزجرالد، بازسازی شرکت پس از ۱۱ سپتامبر ۲۰۰۱ (۶۵۸ از ۹۶۰ همکار، تعهد ۲۵ درصد سود، بیش از ۱۸۰ میلیون دلار)، واگذاری شرکت به پسران، و خبر ویدئوی اقلیم با هر دو روایت و بدون داوری. شش منبع، دو محاسبه دیتومان. چون درباره شخص و مقام رسمی است، روی شاخه `desk/2026-12-28-howard-lutnick-cantor-fitzgerald-profile` مانده و تا تأیید مدیریت در برنامه میز خبر به main نمی‌آید. عکس از خود موضوع (پله دوم) از ویکی‌انبار: `Howard Lutnick 2025.jpg`، Daniel Torok، مالکیت عمومی، برش‌خورده (اصل در `assets/brand-src/photos/desk-lutnick-e.1.jpg`). خط‌های desk-lutnick از `assets/fetch.txt` و نامزدهای استفاده‌نشده پاک شد.
- Content only. No changes to templates, scripts or workflows.

### 2026-12-28 · Economy & markets · the world is drinking less (Claude, manager's request in chat)
- گزارش دوزبانه `world-drinking-less-healthy-life-2026` (ورودی: هشت اسکرین‌شات از ویدئوی CNBC درباره مازاد ویسکی): افت مصرف جهانی، زنجیره صنعت، دلایل، شواهد سلامت، جایگاه ایران و فرصت نوشیدنی‌های بدون الکل. به گزارش ۲۶ دسامبر درباره هزینه پنهان الکل لینک دارد و تکرار آن نیست.
- عکس: پارک ملی یلوستون، مالکیت عمومی (ویکی‌انبار). PDF، کارت صفحه اول و پست تلگرام.
- Data fix for the Lutnick desk session: `data/photos.json` kind "photo" → "archive" for howard-lutnick-cantor-fitzgerald-profile ("photo" is not a known kind and made build_front.py fail for every report).
- Content only. No changes to templates, scripts or workflows.

### 2026-12-28 · News & analysis · three AI labs bar code-breaking; Google joins (news desk)
- گزارش دوزبانه `ai-labs-bar-code-breaking-google-gemini-cryptography` از میز خبر (ورودی: تیتر «بیت‌کوین پس از هشدار رمزنگاری» در خلاصه خبر بلومبرگ و اسکرین‌شات پست یاهو فایننس؛ دو کارت هم‌موضوع ادغام شد): محافظ‌های گوگل دیپ‌مایند روی Gemini Carbon و Neon از ۲۷ دسامبر ۲۰۲۶، ممنوعیت Anthropic (۸ دسامبر) و OpenAI (۱۷ دسامبر)، آنچه بسته و آنچه آزاد ماند، بیانیه ۲ دسامبر و هشت شرکت، افت بیت‌کوین با نام منبع هر عدد، جدول زمان کوچ به رمزنگاری پساکوانتومی، نظر مخالفان و درس‌ها. نوشته خود دیپ‌مایند و بیانیه‌های رسمی باز نشد؛ همه عددها از رسانه‌هایی است که متنشان خوانده شد (در یادداشت صفحه آمده است). برای ایران و همسایگان عددی در منابع نبود. هفت منبع، سه محاسبه دیتومان. تکرار گزارش‌های ۳ تا ۲۳ دسامبر درباره کوانتوم و بیت‌کوین نیست و به آن‌ها لینک دارد. عکس مرتبط (پله سوم) از ویکی‌انبار: `Bitcoin mining farm.jpg`، Marko Ahtisaari، CC BY 2.0، برش‌خورده، با برچسب «عکس مرتبط» (اصل در `assets/brand-src/photos/desk-crypt-mining.jpg`). مربع شبکه‌ها با نشان D، PDF و کارت فهرست؛ پست تلگرام جدا و پس از زنده شدن صفحه.
- Content only. No changes to templates, scripts or workflows.

### 2026-12-28 · Economy & markets · Stake tokenises property on Solana: stage and white paper (news desk)
- گزارش دوزبانه `stake-solana-tokenized-real-estate-dubai` از میز خبر (ورودی: چهار اسکرین‌شات از ویدئوی حساب اینستاگرام سولانا): نخستین عرضه توکنی استیک روی سولانا (۲۴ دسامبر ۲۰۲۶، از ۵۰۰ دلار، ۲ تا ۵ میلیون دلار، پشتوانه چهار ملک درمانی در آمریکا)، فرق آنچه روی صحنه گفته شد («یک ملک، یک توکن» در دبی) با آنچه عرضه شده (ادعای قراردادی بر پرداخت‌های یک صندوق)، نقش واقعی بلاکچین، طرح دولتی دبی، خطرها و چهار درس. آموزشی و بی‌توصیه؛ بازده ۸ درصدی فقط به‌عنوان پیش‌بینی تأییدنشده مدیر صندوق آمده است. سپیدنامه و خود ویدئو باز نشد؛ جزئیات از سه رسانه‌ای است که متن عرضه را خوانده‌اند و بخش دبی از دو منبع دست‌دوم (در یادداشت صفحه آمده است). برای ایران عددی در منابع نبود. نه منبع، یک محاسبه دیتومان. عکس مرتبط (پله سوم) از ویکی‌انبار: `Dubai Marina Towers by night.jpg`، Gfilip، CC BY-SA 4.0، برش‌خورده، با برچسب «عکس مرتبط» (اصل در `assets/brand-src/photos/desk-stake-marina.jpg`). مربع شبکه‌ها با نشان D، PDF و کارت فهرست؛ پست تلگرام جدا و پس از زنده شدن صفحه. خط‌های desk-stake از `assets/fetch.txt` و نامزدهای استفاده‌نشده پاک شد.
- Content only. No changes to templates, scripts or workflows.

### 2026-12-28 · Economy & markets · how much does a president move stocks? (news desk, held for management)
- گزارش دوزبانه `sp500-returns-by-president-what-moves-markets` از میز خبر (ورودی: سه اسکرین‌شات از پست اینستاگرام یک حساب سرمایه‌گذاری با نمودار بازده S&P 500 در دو دوره ریاست‌جمهوری): سنجش عددهای نمودار با داده بازار (۲۳٫۹ درصد از ۲۰ ژانویه ۲۰۲۵ تا ۲۴ دسامبر ۲۰۲۶؛ ۶۹٫۶ درصد بازده قیمتی دوره ۲۰۱۷ تا ۲۰۲۱ در برابر ۸۰٫۷ درصدِ نمودار)، جدول ۱۷ دولت از ۱۹۲۹، چهار یافته پژوهشی (سانتا کلارا و والکانوف، پاستور و ورونزی، راتلج، ونگارد)، سه عاملی که قیمت سهام را می‌سازد و چهار درس. فقط بُعد اقتصادی و آموزشی، بدون داوری درباره دولت، حزب یا شخص؛ خبرهای سیاسی و نظامیِ متن پست نیامده است. برای ایران و همسایگان پژوهش هم‌روشی نبود و عددی ساخته نشد. یازده منبع، چهار محاسبه دیتومان. چون موضوع به نام یک رئیس‌جمهور گره خورده و در لبه خط‌مشی است، روی شاخه `desk/2026-12-28-sp500-returns-by-president-what-moves-markets` مانده و تا تأیید مدیریت در برنامه میز خبر به main نمی‌آید. عکس آرشیوی و مرتبط (پله سوم) از ویکی‌انبار: تالار معاملات بورس نیویورک، Carol M. Highsmith، کتابخانه کنگره، مالکیت عمومی، برش‌خورده (اصل در `assets/brand-src/photos/desk-sp500-nyse-floor.jpg`). مربع شبکه‌ها با نشان D، PDF و کارت فهرست. خط‌های desk-sp500 از `assets/fetch.txt` و نامزدهای استفاده‌نشده پاک شد.
- Content only. No changes to templates, scripts or workflows.
- 28 دسامبر ۲۰۲۶، شب: مدیریت در برنامه میز خبر تأیید کرد؛ صفحه به main آمد و پست تلگرام پس از زنده شدن صفحه جدا فرستاده می‌شود.

### 2026-12-30 · Telegram · dancing robot video (management's direct order in chat)
- پست `telegram/2026-12-30-90-dancing-robot-hotpot-video.md`: ربات رقصان رستوران هایدیلائو (مارس ۲۰۲۶) با پیش‌نمایش ویدیوی یوتیوب NBC News (`video-first`). فقط تلگرام، بدون مقاله سایت.
- Content only. No changes to templates, scripts or workflows.
