# Exchange hall · review for #68 and #69

This draft covers the FA and EN bourse pages. Leave the separate social card and Telegram job alone. Management requires an approved company visual for every issuer and approval before any merge or release.

## Build and checks

From the repository root, run these offline checks. The browser check needs Playwright and Chromium. Set CHROMIUM for an existing browser executable.

```sh
python3 -m unittest discover -s scripts/tse/tests
node --check bourse-tools.js
python3 scripts/build_front.py --live --bourse-only
python3 scripts/tse/tests/browser_check.py
python3 scripts/tse/media.py --csv scripts/tse/missing-artwork.csv --require-all
```

The last command intentionally reports incomplete coverage until every company has a verified image in both languages. The CSV is a review queue in descending market value. It is excluded from Pages. The 13 December snapshot has 386 of 800 companies illustrated in FA and 256 in EN. Among the largest 100 these counts are 100 and 78. No generic icons or fabricated marks fill gaps.

Add a reviewed local file under companies/exchange, map its exact ISIN and language in artwork.json, and include path, credit, source and a translated alt for photos. Keep official logos intact. Use a neutral logo or real company premises or product when the mark has Persian lettering on the English site. The profile fallback reads existing Ditoman approvals, including language restrictions. Image credits and URLs are available in the comparison. The [Iran Market Cap directory](https://iranmarketcap.com/) provided issuer marks matched by ticker and name, with the source asset recorded per row. These are trademarks of their respective owners. Source attribution does not establish a new license. Check reuse rights before publication. Commons credits link to file and license information. Additional marks use the issuers’ own sites and [MehrNet’s bank directory](https://github.com/mehrnet/IranianBanks/tree/eaaa56ee8a9a777271bc375df100182aab44558d). The six bank PNGs include a [copy of its MIT license](../../companies/exchange/MehrNet-LICENSE.txt). A dark backing preserves white marks without changing the source logo. No remote image dependency is required. The additional marks come from [Azki](https://www.azki.com/), [Logoyab](https://logoyab.com/), [CompaniesMC](https://companiesmc.ir/) and the North-West Housing Investment and Asia Water trademarks embedded on pages 79 and 87 of the linked PDF. Only the standalone marks are included. No editorial photograph or page is reused.

## Sources and interpretation

- The initial 13 December 2026 close comes from a [dated TSETMC archive](https://github.com/alitamizi/tse-data/tree/a79f98f09938a576e762e164baa5522cf64f1657). To reproduce in an isolated checkout, run `python3 scripts/tse/bootstrap.py /path/to/that/archive` with its data and history_raw directories. Only use this for the original snapshot. The registry supplements the site's original marketwatch.json and listed.json with 28 TSETMC matches in additional.json. Baharan moved boards, so the retired IRO7GKHP0001 line is excluded. No cross-board price splicing. The 13 December trading session was archived shortly after midnight in Tehran following late corrections. Check the market dates, not the archive wall clock. The snapshot contains 798 priced stocks, of which 752 traded. The latest.csv source has a close for IRO3ITMC0001 but no prior history shard. The two unpriced issuers remain searchable. The initial prior index levels use the same provider's daily point differences.
- The [TSETMC](https://www.tsetmc.com/) day percentage uses the exchange reference price. Two-date changes use unadjusted closing prices, with dividends and capital actions excluded. Do not mix in adjusted series. All daily trading requires both trades and turnover. Capitalisation includes the last close of inactive stocks. USD estimates disclose the observed exchange-rate date. Market value and turnover are billion toman unless specified. The ranking uses trillion toman. The groups are Ditoman classifications, not exchange sector indices.
- Two stocks must trade on both dates. Presets prefer shared endpoints with both nominal benchmarks. With CPI selects the common span covered by sourced monthly CPI reports, initially four months. A manually selected missing benchmark remains blank. CPI is monthly and the real price change is the price ratio divided by the CPI ratio, less one. Keep the links in cpi.json current when adding releases. The USD and gold series are the existing Ditoman market histories.
- Direct filings link to [Codal](https://www.codal.ir/). The dated interim statement extract has 91 company entries, with the Fundai source per ISIN, statement period and ending Solar Hijri date. Million rial amounts divided by 10,000 give billion toman. The 1403 sales observations use the local [IMI](https://imi100.imi.ir/Ranking/p/500) matches with two ambiguous mappings suppressed. The SEC peer examples use separate FY 2025 USD amounts. Reports, CPI, company facts and illustrations require periodic editorial updates. Only display exports, production and employment with a matching dated or attributed source.

## Learning exercise

The three questions use exactly the two stocks, closing prices, dates and CPI availability in the returns table. The user can download a local calendar with optional day 7, 30 and 90 reviews. Each event contains a fragment link that restores the ISINs and dates if still available. No account data, score persistence, wallet access, reward claims or changes to the existing Learn and Earn rules. Keep this formative exercise separate from any future server-side assessment. The calendar needs a published version of the updated page to restore a case.

## Operation

The proposed hall job is confined to main on manual selection or Saturday through Wednesday at 19:50 Tehran, after late corrections. It writes the two HTML files, dated snapshot and history shards. It rejects missing leaders, missing boards, low prior-capitalisation overlap, missing session indices, stale dates and six mismatched sentinel closes. A failed fetch leaves the last committed dated snapshot intact. Existing Codal links are retained when the top-20 refresh fails. A 13 December read-only check replayed 754 watch rows and 44 TSETMC histories confirming zero trades on the exact date. Prices, share counts, trade counts, volume and turnover agreed with the pinned archive for all 798. Missing watch entries require dated zero-trade records and retain the prior last traded close and share count. If the exchange omits a date, changes the listing or reports a trade, the job stops for review. A full scheduled run in Actions is unverified. The old fetch.py job remains separately selectable. No external publication was requested for this draft.

To withdraw before approval close the unmerged PR. After an approved deployment, pause the hall job and revert the reviewed changes together with any subsequent hall-only data commits. Preserve unrelated work and verify the scoped build before further release.
