# Ditoman book summaries: how they are made

Ditoman's library is a list of books in ten fields (`data/books/catalog.json`): the original 100 plus titles added later (101 onward). Every book gets a
bilingual summary page on ditoman.com, a banner in the fixed book template, and a short Telegram post.
One summary goes to Telegram every day at 08:00 Tehran (and 22:00), picked at random from the prepared ones.

## Files

| Path | What it is |
|---|---|
| `data/books/catalog.json` | The list: number, slug, field, titles, authors, year, one-line notes |
| `data/books/state.json` | Per slug: `prepared` date (page is on the site) and `posted` date (went to Telegram) |
| `data/books/priority.json` | Slugs that must be prepared before the random picks, in order (books a page on the site already links to). `pick.py prepare` returns these first |
| `data/books/covers.json` | Which jacket image was fetched for each book. `"reviewed": true` = checked by eye and usable; `"needs_manual": true` = no usable image found, Soroush sends one. An image he sends goes to `assets/books/<slug>.jpg` with `{"source": "supplied by Soroush", "reviewed": true}` |
| `assets/books/<slug>.jpg` | The book's real jacket. A banner is never made without it |
| `scripts/books/data/<slug>/` | The summary's text: `meta.json`, `fa.md`, `en.md`, `telegram.md` |
| `scripts/books/build.py` | Text + jacket → `<slug>.html`, `social/<slug>/*`, library on `books.html` |
| `scripts/books/publish.py` | Prepared book → Telegram post file + homepage card |
| `scripts/books/pick.py` | Random pick (`post`, `prepare N`, `status`) |
| `scripts/books/library.py` | Rebuilds the library block on `books.html` |
| `scripts/books/fetch_covers.py` | Runs on the GitHub runner (workflow "Fetch book jackets") |

The model to copy for a new book is `scripts/books/data/book-the-east-asian-miracle/`.

## Preparing a summary (site only, nothing goes to Telegram)

1. `python3 scripts/books/sync.py claim 5` takes books that have a reviewed jacket and no summary yet (first the ones in
   `data/books/priority.json`, then random ones), records on main that this run is writing them, and prints the slugs.
   Run it before any other work: it makes the tracked files equal to origin/main. Several sessions may be preparing
   books at the same time; the claim (valid for three hours) keeps two of them off the same book. When an article links
   to library books, add their slugs to `data/books/priority.json`. (`pick.py prepare N` only lists candidates.)
2. Research each book with WebSearch (and WebFetch where pages open): the publisher's page, the author's own
   page, a library or bookshop record, and one or two serious reviews. Confirm title, authors, publisher,
   first publication year, edition and what the book covers. Use the catalog's facts only after checking them;
   if the catalog is wrong (author, year), fix `catalog.json` too.
3. Write the four files in `scripts/books/data/<slug>/` (formats below).
4. `python3 scripts/books/build.py <slug>`. Exit code 2 = the banner text does not fit: shorten it and rerun.
5. Look at `social/<slug>/post.png` with the Read tool: the layout must be exactly the fixed template, nothing
   clipped, the jacket is the right book. Open nothing else.
6. `python3 scripts/books/sync.py push <slug>` publishes it (one book, or several slugs at once). Do not `git add`,
   commit, rebase or push by hand: the shared files (`books.html`, `data/books/state.json`, `data/links.json`,
   `scripts/build_seo.py`) change with every book and always conflict. `push` takes main's copy of them, writes this
   book's entries in again and retries until the push lands. Set `BOOKS_COMMIT_TRAILER` (or pass `--trailer`) to the
   Co-Authored-By / Claude-Session lines the session gives.
7. A claimed book that cannot be finished in this run: `python3 scripts/books/sync.py release <slug>`.

## Sending the day's book to Telegram

1. `python3 scripts/books/pick.py post` gives one prepared, not-yet-posted book. If it prints nothing, prepare one first.
2. `python3 scripts/books/publish.py <slug>`, then commit and push. The push of `telegram/<date>-NN-<slug>.md`
   makes the Telegram workflow send the banner and the text.

## What a summary must be (editorial rules)

- **Honest about its basis.** We usually have not read the full text. The summary rests on the publisher's
  description, the table of contents, the author's public talks and serious reviews. `basis_fa` / `basis_en`
  in `meta.json` say exactly that, and the builder prints it at the end of section 1. Never present a lesson
  as a quotation; never invent page numbers, sales figures, chapter titles or quotes.
- **Our own words.** No passages copied from the book or from reviews. At most one short quoted phrase.
- **Every number has a source** in `sources`, and is one we verified in this session.
- **Fixed shape: "ten lessons".** Section 1 «در یک نگاه» (facts table + the idea in one line), section 2 what the
  book is and why we picked it, section 3 the ten lessons (each `### درس N. …`, two or three short paragraphs,
  a «نکته‌ی درس:» line, and where one fits a `~ در دیتومان: [lesson](lessonNN.html)` line), section 4 a table,
  section 5 «نگاه دیتومان» (what it means for an Iranian reader: work, skills, business, saving), section 6
  critique and limits (real criticisms of the book, plus the limits of our summary), section 7 who it is for,
  «جمع‌بندی دیتومان» and «پرسش پایانی». The English file mirrors the Persian one section for section.
- **Voice.** «با هم دنبال می‌کنیم»: we look at it together, we do not lecture. Hopeful, practical, calm.
  Lead with learning, skill and the future.
- **Neutral.** No political stance from any side. For books on politics, power, a country's system or its
  leaders: report the author's argument as the author's, give the main criticisms, take no side.
- **Plain language for technical books.** Textbooks and specialist titles are explained simply, with everyday
  examples; a reader with no background must be able to follow.
- **Old books, today's use.** For a classic, name the latest authoritative edition and say plainly which of its
  ideas still hold today and which have been overtaken.
- **Author's view apart from ours.** In political-economy and philosophy titles especially, what the author argues
  and what Ditoman thinks are kept in separate, clearly labelled sections.
- **No financial advice.** No buy/sell signals, no price predictions, no disclaimer line.
- **Wording.** Brand is always «دیتومان». Never «زیر فشار» or «نشان بدهی». Persian digits in Persian text.
  Never the founders' names or "OBSERVIANDA". No asterisks anywhere except `**bold**` pairs, which the
  builder and the Telegram workflow turn into real bold.
- **Airy layout.** Short paragraphs; one idea per paragraph; a blank line between blocks.
- **Links.** Link the Ditoman lessons and pages that cover the same idea (`lesson01.html` … `lesson30.html`,
  `learn.html`, other `book-*.html` pages), and real outside sources that open.

## File formats

`meta.json`

```json
{
 "h1_fa": "خلاصه کتاب «روان‌شناسی پول»؛ ده درس درباره‌ی رفتار ما با پول",
 "h1_en": "Book summary: The Psychology of Money, ten lessons on how we behave with money",
 "sub_fa": "یک جمله‌ی معرفی برای زیر تیتر",
 "sub_en": "One sentence under the headline",
 "desc_fa": "توضیح متای صفحه، حدود ۱۶۰ نویسه، با پایان «Ditoman book summary.»",
 "card_en_title": "Short English title for the homepage card and the English cover",
 "card_fa": "یک جمله برای کارت صفحه‌ی اول",
 "card_en": "One sentence for the homepage card",
 "read_min": 12,
 "stats": [["۲۰۲۰", "2020", "سال انتشار", "published"], ["…", "…", "…", "…"], ["۱۰ درس", "10 lessons", "چارچوب آموزشی دیتومان", "Ditoman's teaching frame"], ["۱۲ دقیقه", "12 min", "معرفی و نقد", "overview and review"]],
 "basis_fa": "این صفحه خلاصه و تحلیل دیتومان است، نه متن کتاب. … بر پایه‌ی چه منابعی نوشته شده …",
 "basis_en": "This page is Ditoman's summary and analysis, not the book's text. …",
 "more": [["lesson22.html", "پول ماهانه‌ام کجا می‌رود؟", "Where does my monthly money go?"]],
 "sources": [["Publisher: title (publisher page)", "https://…"]],
 "hashtags": "#خلاصه_کتاب #سواد_مالی #سرمایه_گذاری #کتاب #دیتومان",
 "link_words": {"fa": ["روان‌شناسی پول"], "en": ["The Psychology of Money"]},
 "cover": {
  "gold": "روان‌شناسی",
  "white": "پول",
  "teal": "ده درس درباره‌ی رفتار ما با پول",
  "author": "نویسنده: مورگان هاوزل",
  "latin": "Morgan Housel · The Psychology of Money · 2020",
  "bullets": ["یک جمله‌ی کوتاه.", "یک جمله‌ی کوتاه دیگر."],
  "tags": ["سواد مالی", "رفتار", "پس‌انداز"]
 }
}
```

`fa.md` and `en.md`: a small Markdown subset. `## ` section (numbered automatically from 1), `### ` lesson
heading, plain paragraphs, `- ` bullets, `> ` note, `| a | b |` tables (first row is the header),
`~ ` a muted line, `**bold**`, `[text](url)`. Do not write the «بیشتر بخوانید» and «منابع» sections: the
builder adds them from `more` and `sources`.

`telegram.md`: the post without the image line and without the footer (the scripts add the links to the full
page, the library and the live prices, the signature and the hashtags). First line
`📚 **خلاصه کتاب | <Persian title>؛ <hook>**`, a two- or three-line opening, then the ten lessons, each as an
emoji + bold heading on its own line, a blank line, and one or two sentences, and a bold closing line.
Keep it under about 2,700 characters so the whole post stays below Telegram's 4,096 limit.

## Things that trip the builder

- Do not put `book-stop-letting-everything-affect-you.html` in `more`: that page is the chrome template and the builder
  stops with "text of the template page was left behind".
- `link_words` are auto-linked across the whole site. For a title that is also an ordinary phrase, give the Persian word with
  its guillemets, e.g. `«واقع‌نگری»`, `«تفکر سیستمی»`, so only mentions of the book title are linked. The term must appear
  in the page itself (the headline has it).
- A one-word title uses only `gold` on the banner (leave `white` out). Keep `teal` short so it stays at full size.
- The library shows a card only for a book that has its summary (manager, 24 Dec 2026). The catalog's other books are in one
  closed list under the cards, as plain text; a link to `books.html#<slug>` opens that list at the book. Once a summary is
  built, `library.py` gives the book its card and relinks every page that pointed at `books.html#<slug>` to `<slug>.html`.
- Never rebase a book commit by hand; `sync.py push` exists because the shared files always conflict.
- Do not copy a book's famous opening lines or well-known sentences, even reworded closely; say the idea in our own words.

## The banner (fixed template, do not redesign)

`scripts/books/cover.py` holds the approved layout: logo block centred on top, «خلاصه کتاب» pill, gold title
line, white second line, teal subtitle, thin rule, author line, Latin line, a box with two bullets on the
left; the real jacket as a standing book on the right; three tags and the ditoman.com pill below. Only the
texts, the jacket and the faint background glow change. Keep the gold line to one or two words where
possible, the bullets to one short sentence each. If a book has no usable jacket, do not make a banner and do
not prepare the book: `pick.py status` lists those, and Soroush sends the image.

## The daily rhythm (from 1 Dec 2026)

Soroush asked for the library to keep growing by itself and for two posts a day. Tehran times:

| Time | Task | What it does |
|---|---|---|
| 07:40 → 08:03 | Ditoman book of the day | posts one prepared book (slot "am"): a hopeful, planning, work or production book from data/books/morning.json, a good start to the morning (`pick.py post am`) |
| 12:47 | Ditoman books: find 10 new books | adds 10 new best-selling / most-read books in our fields, with reviewed jackets |
| 01:17, 04:17, 07:17, 10:17, 13:17, 16:17, 19:17, 22:17 | Ditoman books: prepare summaries | each run first reviews any waiting jacket candidates, then claims up to 5 books and publishes their summaries (site only). No daily cap on the site since 23 Dec 2026 |
| 21:40 → 22:03 | Ditoman book of the day | posts one prepared book (slot "pm") |

- No daily cap on the site (manager's decision, 23 Dec 2026; it replaces the cap of 5 a day set on 17 Dec 2026): every book in the
  library is to get its summary as fast as the work can be done well. A run takes up to 5 books with `sync.py claim 5`.
  Telegram is unchanged: two book posts a day (am and pm).
- `pick.py slot` says which slot it is and whether that slot's book already went out today.
- `pick.py post` never repeats the field of the previous post, and gives the turn to the field that has waited longest,
  so consecutive posts (every 12 hours) always come from different fields.
- New books: `add.py check` before choosing, `add.py add new-books.json`, push, wait for the jacket workflow, then
  `jackets.py sheet` / `use` / `none` / `clean`, push again. Only books with a reviewed jacket are ever prepared or posted.
- Choosing new books: best-sellers, most-read and most-downloaded books, from anywhere in the world, that fit one of the
  catalog's fields (crypto, fintech, economics, investing, development, political economy, technology and AI, behavioural
  economics and thinking, trade and entrepreneurship, the future of the world economy, law and economics). Keep the fields
  balanced: add to the fields that have fewest books first. Write the reason ("why") for each pick.

## Target: 500 books (from 1 Dec 2026)

Soroush asked for the library to reach at least 500 books, mostly the world's best-selling books of the last four or five
years in our fields: finance and fintech, politics and geopolitics, macro and micro economics, development finance,
financial engineering, crypto and blockchain, economy and science, philosophy, networks, programming, coding and web
design, electronics and new technologies, investing, statistics, maths, physics and chemistry as they serve business,
mining and the economy, culture and art and the economy. Fields added for this: programming, science, resources, culture.
The daily finder adds 20 books a day until the catalog has 500, then stops itself.

## Water, deserts and clean energy (from 2 Dec 2026)

Soroush asked for 50 to 100 books on water, desert use, the environment, renewable and green energy and the energy of the
future, mixed into the daily additions (not added in one block). Two fields were added for them: water («آب، کویر و
محیط زیست») and clean-energy («انرژی‌های نو، سبز و آینده»). Each daily run of the finder includes four books for each of
these two fields until each has 50; the overall target is now 600 books. The book of the day already never repeats the
field of the previous post, so these books come up in turn with the others.

## Target: 1,000 books, recent titles (from 23 Dec 2026)

Soroush asked for the library to reach 1,000 books and for every one of them to have its summary on the site.
The books already in the catalog stay (nothing is removed, no address changes). Every book added from now on must be
recent: published in the last five years where possible (2022 or later), never more than ten years old (2017 or later),
and relevant, current and useful in its field. Pick from sources that can be checked (prize long- and shortlists,
publishers' pages, serious best-of-the-year lists) and write the source in "why". A book added without an ISBN gets
`"lookup": true` in `data/books/jacket-candidates.json`, so the jacket workflow searches by title and author.
