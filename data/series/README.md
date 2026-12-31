# Ditoman article series

Each series lives in data/series/<series>/ with plan.json (the list of parts, status todo/published) and one folder per part:
data/series/<series>/<NN>-<slug>/ holding meta.json, article-fa.md and article-en.md.

## Publishing one part (the weekly scheduled task does exactly this)
1. Research and verify every fact and number against original sources (WebSearch/WebFetch). Every statistic also gets a per-person figure.
2. Write article-fa.md and article-en.md (same structure; see 01-tarif-taarof-tarefe for the model) and meta.json (copy the model, change every field; "template" stays the slug of an existing article page built by this script).
3. python3 scripts/series/build_article.py data/series/<series>/<NN>-<slug>
4. Cover: python3 scripts/series/cover.py <slug> "<fa1>|<fa2>|<fa3>" "<EN1> · <EN2> · <EN3>" "<faint word>" (three short word pairs; English as large as Persian). Read social/<slug>/tg.png to check it.
5. Register in data/editorial.json (kind illustration, file editorial/<slug>/16x9, og, sizes 1600/800/400, focus "50% 50%", motif "rings").
6. Build chain: build_chrome, build_nav, build_en_pages, build_seo, build_search, build_front.py --live, then scripts/nav_v2.py. Keep only <slug>.html, <slug>.en.html, posts.html, posts.en.html, search-index.json, sitemap.xml, data/editorial.json; git checkout every other changed file.
7. Insert a story card at the top of the story grid in classic.html and classic.en.html (copy the card of part 1).
8. python3 scripts/make_pdf.py <slug>, then make_pdf.write_index().
9. Commit and push the site; when https://ditoman.com/<slug>.html opens, add telegram/<slug>.md (image: social/<slug>/tg.png) and push: that push sends it. The posting run itself waits until every linked page opens (scripts/post_ready.py, up to two hours).
   Before that push run `python3 scripts/photo_repeat.py telegram/<slug>.md` (needs Pillow): a photo that an earlier report post already showed stops the post. Then choose another photo for the page and the post.
   Right after the site push run `python3 scripts/pdf_media.py publish <slug>` (it needs the media repository that is open now in the session, sesoroush/ditoman-media-2 since 31 Dec 2026: add_repo, access push; the command names it). It asks the media site to copy the new PDF
   at once and waits until it opens, usually under two minutes. It never stops the publication: without it, or without an answer, the post goes out with the ditoman.com address and that PDF stays there.
   In the post keep writing https://ditoman.com/pdf/<slug>.pdf, never the media address; the posting run puts the right address behind the words. Never put a link to pdf/<slug>.pdf in the page itself: the button does that.
10. Mark the part "published" with the date in plan.json.
