# Art & Culture Encyclopedia: how it works

Phase 1, 5 December 2026 (Issue #17). Branch `claude/art-encyclopedia-p1`.

## Data

| Path | What it holds |
|---|---|
| `data/artists/A001.json` … `A200.json` | One artist per file. Permanent id `A###`; it never changes. |
| `data/artworks/W001.json` … `W500.json` | One work per file. Permanent id `W###`. `creator.artists` links to artist ids. |
| `data/museums/M-*.json` | Museums that hold verified works. |
| `data/art-culture/taxonomy.json` | Shared labels: fields, countries (ISO codes), periods, styles, and the eight sections of the culture page. |
| `data/art-culture/media-requests.json` | Which image to look for, per record. |
| `data/art-culture/media.json` | The images actually used, with licence, author and source page. Written by the fetcher. |
| `data/art-culture/candidates.json` | Image candidates for review. Not used by any page. |
| `data/art-culture/index.json` | Built: verified records for search, page titles and schema.org entities. |

Every text field is a language map: `{"fa": ..., "en": ...}`. The other eight site languages are added as keys
(`ar`, `tr`, `ru`, `zh`, `pt`, `es`, `fr`, `de`). The builder falls back to English when a key is missing.

## Status

- `proposed`: from the editorial list. Lives in the data only. No page, not in the sitemap, not searchable on the site.
- `verified`: facts checked against the sources in the record, life status checked, image licence checked. Gets a page.
- `editorial_review.needed`: the record touches the no-politics rule. A manager decision is needed before it can be verified.

Ranking: `rank.position` stays `null`. Ranks are given only within a field, and none is published until sources are complete.

## Making a record verified

1. Research the record. Write its facts with a source for each.
2. Set `status` to `verified` and `last_checked`.
3. Add an image request. Run the art images workflow (pushes to `claude/art-*` start it). Look at the candidates, then set
   `file` (Commons) or `met` (The Met) on the request and run it again. Only public domain, CC0, CC BY and CC BY-SA files are saved.
4. Convert the image: `python3 scripts/art/images.py`. It writes `assets/art/<id>.webp`, 1600 px wide at most.
5. Run `python3 scripts/art/build.py`, then the usual chain (`build_chrome` … `build_links`).

## Images and the law

Buildings and public sculpture are photographed only where freedom of panorama allows it (UK, Germany, Japan, Portugal).
There is no freedom of panorama in Iran: photos of modern Iranian buildings and sculptures are not used, even when they are on Commons.
Works by living artists are shown only through photos their rights allow; otherwise the page says no free image has been found.

## Pages

`scripts/art/build.py` writes:
- `artist-<id>-<slug>.html`, `artwork-<id>-<slug>.html`, `museum-<slug>.html`: one page per verified record.
- `art-artists.html`, `art-works.html`, `art-museums.html`: indexes with search and filters (field, country, period, style, Iran or world).
- `art-styles.html`: periods and styles.

`build_front.py` adds the eight entry tiles to `culture.html`. It shows only the tiles whose page exists.
The existing culture reports on that page are not changed.
