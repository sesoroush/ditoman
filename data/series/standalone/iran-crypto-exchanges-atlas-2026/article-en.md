# What happens when you press Buy on a crypto exchange?

Your trade has filled. The blockchain shows nothing. Follow an order from the queue of sellers to the exchange ledger and out to a wallet.

@@FIG editorial/iran-crypto-exchanges-atlas-2026/servers-wikimedia-2015.jpg|Archive photo of Wikimedia servers, 2015; photo: Victor Grigas, CC BY-SA 3.0. It illustrates infrastructure and does not show any of the ten exchanges.

### How should we compare ten Iranian exchanges?

One venue promotes its user count. Another advertises zero fees. A buyer has two practical questions. How much will I receive for the money I spend, and when can I move it out?

## The trade filled. Where is the transaction ID?

When both parties hold accounts at one centralised exchange, settlement can occur entirely on its internal books.

### A hypothetical order for ten units

Three sellers are waiting. A buyer wants ten units at a limit of 101 tomans each. This venue gives priority to the best price and then to the earliest order at that price.

| Seller | Available | Price in tomans | Result |
| --- | --- | --- | --- |
| First | 4 | 100 | 4 bought |
| Second | 8 | 101 | 6 bought |
| Third | 7 | 103 | Above the limit |

The buyer pays 400 plus 606, or 1,006 tomans. The average is 100.6. Four of the 1,010 reserved tomans are released. Fees are zero in this example.

### What the screen leaves out

The ledger debits the buyer’s toman balance and credits the two sellers. Ten asset units move the other way. Balances have changed without a new public blockchain transaction.

An external withdrawal needs checks, signing and broadcast. Several withdrawals can share a transaction. The order ID tracks the trade. A network transaction ID tracks the transfer.

[Coinbase matching rules §1.7](https://www.coinbase.com/international-exchange/legal/trading-rules) · [Reserves and releases](https://docs.tigerbeetle.com/coding/two-phase-transfers/) · [Custody guide](https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins/crypto-asset-custody-basics-retail-investors-investor-bulletin-0) · [Ditoman on Mastering Bitcoin](book-mastering-bitcoin.en.html)

## Who takes the other side of a trade?

A dealer quotes a price and may source inventory elsewhere. An order book matches customers or market makers. In Uniswap pools a smart contract executes against available liquidity. Each trade can move the next price.

### A proposed centralised venue design

| Layer | Software responsibility | Test before launch |
| --- | --- | --- |
| Web and app | Identity, access, unique requests | A retry never buys twice. |
| Matcher | Queue, partial fills, cancellation | Replay produces the same fills. |
| Ledger | Reserve and post per asset | Net changes balance in each asset. |
| Custody | Split authority and approve payouts | No single operator controls transfers. |
| Operations | Reconcile bank, chain and liabilities | Every break has an owner and a trail. |

### What software could run it?

Peatio is one open-source example to study. A custom build might use Go or Rust for matching, a transactional database for its journal and WebSockets for live updates. These are design choices. App screens cannot identify the ten companies’ internal stacks.

Define the service and licensing requirements, secure liquidity, simulate with test balances, commission an independent review and rehearse withdrawal recovery. A packaged system still needs finance, security and support teams.

[Peatio](https://openware.com/sdk/3.0/docs/peatio/overview) · [Duplicate protection](https://docs.tigerbeetle.com/coding/data-modeling/) · [Uniswap pools](https://developers.uniswap.org/docs/get-started/concepts/how-uniswap-works) · [Price impact](https://developers.uniswap.org/docs/get-started/concepts/traders/swaps) · [Hot and cold wallets](https://www.coinbase.com/en-gb/blog/how-coinbase-protects-customer-assets)

## How much engineering time can AI save?

No reliable end-to-end estimate emerged for an exchange. Two experiments show why the kind of programming task matters.

| Experiment | Task | Reported outcome |
| --- | --- | --- |
| Peng et al., 2023 | Implement a JavaScript HTTP server | Developers with Copilot finished 55.8% faster. |
| METR, 2025 | Experienced developers in familiar open-source projects | With early-2025 tools, tasks took 19% longer. |

The results cannot be averaged. A small prototype and a change to a long-running financial system carry very different review costs.

### Three uses with different authority

A coding assistant can draft partial-fill tests. A support model can group reports of delays at one bank. A risk model can flag unusual withdrawals for review. Coinbase describes a real example of machine learning in fraud prevention.

Illustrative budget | Of 100 workdays, suppose 30 are eligible for assistance. Cutting those by 40% saves 12 days. Five extra review days leave a net saving of seven. This is a scenario.

Test matched tasks with and without assistance. Track time to approval, escaped defects and false alerts. Keep signing, balance changes and account releases outside the language model’s authority.

[Copilot trial](https://arxiv.org/abs/2302.06590) · [METR trial](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/) · [Coinbase fraud models](https://www.coinbase.com/blog/using-advanced-machine-learning-models-to-protect-our-users-accounts)

## What would establish authorisation?

As of 18 December 2026 we could not substantiate a final Iranian central bank crypto brokerage operating licence for any of the ten with a publicly checkable record. Records outside public view may exist.

### Iran | Two scopes and two capital thresholds

Article 12 of the rules approved in Mehr 1404 (late September or early October 2025; sources give 5 Mehr, 27 September, and 13 Mehr, 5 October, and we do not settle on one) set initial minimum capital at 400 billion rials for type one and 4 trillion rials for type two, which also covers running a trading platform. That is 40 and 400 billion tomans respectively, subject to revision.

On 9 November 2026 the central bank announced forthcoming application forms. The announcement listed no licensees. Match the company, authorisation number, service scope, validity and issuing authority. Incorporation, e-commerce seals, innovation status and advertising eligibility answer other questions.

In a toman market, payment through a bank and order execution are separate events. Dollar and euro markets also have distinct settlement clocks. In a direct on-chain swap the user signs from a wallet and needs another route back to bank money.

### Europe | Which entity serves you?

In the EU, ESMA publishes the MiCA register of authorised providers. Article 75 requires a custody provider to maintain a register of positions in each client’s name. Match the contracting entity and service with the register.

In the US, Coinbase’s public filing documents its revenue. Trading rules explain execution. A financial filing cannot establish permission for every service in every country.

[Iranian rules](https://www.irancodify.com/b/%D8%AF%D8%B3%D8%AA%D9%88%D8%B1%D8%A7%D9%84%D8%B9%D9%85%D9%84_%D8%AA%D8%A7%D8%B3%DB%8C%D8%B3%D8%8C_%D9%81%D8%B9%D8%A7%D9%84%DB%8C%D8%AA%D8%8C_%D8%A7%D9%86%D8%AD%D9%84%D8%A7%D9%84_%D9%88_%D9%86%D8%B8%D8%A7%D8%B1%D8%AA_%D8%A8%D8%B1_%DA%A9%D8%A7%D8%B1%DA%AF%D8%B2%D8%A7%D8%B1%D8%A7%D9%86_%D8%B1%D9%85%D8%B2%D9%BE%D9%88%D9%84_%D9%85%D8%B5%D9%88%D8%A8_1404-07-13) · [November notice](https://www.tasnimnews.ir/fa/news/1405/08/18/3744512/%D9%81%D8%B9%D8%A7%D9%84%DB%8C%D8%AA-%D8%B3%DA%A9%D9%88%D9%87%D8%A7%DB%8C-%D8%AE%D8%B1%DB%8C%D8%AF%D9%88%D9%81%D8%B1%D9%88%D8%B4-%D8%B1%D9%85%D8%B2%D8%A7%D8%B1%D8%B2-%D9%88%D8%A7%D8%B1%D8%AF-%D9%85%D8%B1%D8%AD%D9%84%D9%87-%D8%AC%D8%AF%DB%8C%D8%AF-%D8%B4%D8%AF) · [Original notice](https://cbi.ir/showitem/36725.aspx) · [Swaps](https://developers.uniswap.org/docs/get-started/concepts/how-uniswap-works) · [Advertising list](https://mihanblockchain.com/crypto-exchanges-authorized-advertising-iran/) · [ESMA register](https://www.esma.europa.eu/esmas-activities/digital-finance-and-innovation/markets-crypto-assets-regulation-mica) · [Article 75](https://www.esma.europa.eu/publications-and-data/interactive-single-rulebook/mica/article-75-providing-custody-and) · [US filing](https://www.sec.gov/Archives/edgar/data/1679788/000167978826000015/coin-20251231.htm) · [Licence guide](navigator.en.html)

## Wallex revenue grew faster than earnings

Multiplying turnover by the highest fee is unreliable. Wallex illustrates why even a known revenue figure explains only part of profitability.

| Billion tomans except percentages | Year to 20 Mar 2025 | Year to 20 Mar 2026 |
| --- | --- | --- |
| Company revenue | 327.1 | 484.2 |
| Net profit | 25.4 | 30.0 |
| Net margin | 7.8% | 6.2% |

Figures follow Tehran Index’s reading of notes 10-3 and 10-2 in filings by shareholder Sarv Roshd Paydar Yekom for Khalgh Servat Sarzamin Parseh. The two Codal originals were inaccessible during review. Figures are rounded and attributed to the secondary source.

Ditoman calculation using unrounded figures | Nominal revenue rose 48% and net profit about 18%. Profit per 100 tomans of sales fell by about 1.6 tomans. The figures alone cannot identify the cause.

For nine other firms we could not tie a credible annual figure to the right entity, period and currency. Missing values are excluded from calculations.

### Who keeps the money?

Customer deposits create obligations. A venue may earn fees, a dealer spread or service income. Rebates and liquidity costs matter. Coinbase reported $7.2 billion of total revenue in 2025, including $4.1 billion in transactions and $2.8 billion in subscriptions and services; the rest was other revenue.

[Wallex figures](https://tehranindex.com/companies/wallex) · [Earlier filing](https://www.codal.ir/Reports/Attachment.aspx?LetterSerial=VkdExZCiPFvSWwNcLNxJVA%3D%3D) · [Later filing](https://www.codal.ir/Reports/Attachment.aspx?LetterSerial=717VeiitGRQGM7I7VlDaCg%3D%3D) · [Coinbase 10-K](https://www.sec.gov/Archives/edgar/data/1679788/000167978826000015/coin-20251231.htm)

## How many Iranians actually traded?

One person can open three accounts, install two apps and trade on only one. Adding the ten platforms’ user counts cannot measure Iran’s market.

### TechRasa estimates for 1403 SH, March 2024–March 2025

| Measure | Estimate | Definition |
| --- | --- | --- |
| Unique registrants | 12–14 million | Cumulative through year-end |
| Unique active traders | 4–5 million | At least one trade that year |
| Domestic turnover | 2,000–2,500 trillion tomans | Sum of purchases and sales on domestic venues |

One hemmat equals one trillion tomans. The turnover estimate excludes offshore platforms and informal markets. This is a historical estimate.

Dividing opposite ends of the ranges gives a rough active-to-registered ratio of 29–42%. Measuring retention would require following a group from signup.

Nobitex reports 5,761,427 users at end-2023 and 11,490,676 at end-2025, growth of about 99.5%. Market share would require comparable active-trader counts over the same period.

### Turnover and wealth answer different questions

Buying one million tomans of an asset and selling it for the same amount creates two million in combined purchases and sales. Turnover per trader cannot tell us savings or annual profits.

[TechRasa report](https://techrasainsight.com/fintech2025/Iran%20FinTech%202025%20-%20Cryptocurrency%20Exchange%20Industry%20-%20TechRasa%20Insight.pdf#page=12) · [Nobitex counts](https://nobitex.ir/mag/annaul-report/2025.pdf#page=5) · [Iran digital economy](iran-digital-economy-summit-1405.en.html) · [Inside Iran](iran.en.html)

## Three different ways access can fail

### 1　Asset theft | Nobitex, 18 June 2025

Chainalysis estimated more than $90 million lost. Nobitex described approximately $100 million in its biennial report and said it covered the loss. The estimate and the company’s compensation account cannot determine each customer’s final outcome.

A hot wallet is online for prompt withdrawals. Cold storage keeps signing keys offline. Ask how much is exposed online and who approves replenishment from cold storage.

[Cold storage](https://www.coinbase.com/en-gb/blog/how-coinbase-protects-customer-assets) · [Chainalysis](https://www.chainalysis.com/blog/nobitex-iranian-exchange-exploit-june-2025/) · [Incident account](https://nobitex.ir/mag/annaul-report/2025.pdf#page=24) · [Compensation statement](https://nobitex.ir/mag/annaul-report/2025.pdf#page=29)

### 2　Banking disruption | 12–15 October 2026

Reports describe a three-day restriction on a remote bank withdrawal service for Nobitex, Bitpin, Ramzinex, Tetherland and Arzinja. Reports also record the expiry of the window. It provides no evidence of crypto theft or a current freeze.

[Tasnim](https://www.tasnimnews.ir/fa/news/1405/07/20/3721260/%D8%AE%D8%AF%D9%85%D8%A7%D8%AA-%D8%A8%D8%A7%D9%86%DA%A9%DB%8C-%D8%B5%D8%B1%D8%A7%D9%81%DB%8C-%D9%87%D8%A7%DB%8C-%D8%B1%D9%85%D8%B2%D8%A7%D8%B1%D8%B2%DB%8C-%D9%85%D8%AD%D8%AF%D9%88%D8%AF-%D8%B4%D8%AF) · [Scope and expiry](https://sahmino.com/markets/calendar/central-bank-limit-on-remote-rial-withdrawals-at)

### 3　Data misuse | Coinbase, May 2025

Coinbase reported that criminals bribed overseas support staff to obtain customer information. Account details can make a fraudulent call convincing. Verify requests through a channel you open independently.

Check the date, liabilities and scope of any reserve report. A wallet snapshot cannot establish solvency. Lack of coverage does not demonstrate a clean incident history.

[Coinbase notice](https://www.coinbase.com/blog/protecting-our-customers-standing-up-to-extortionists) · [PCAOB on reserve reports](https://pcaobus.org/resources/information-for-investors/investor-advisories/investor-advisory-exercise-caution-with-third-party-verification-proof-of-reserve-reports) · [Self-custody risks](https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins/crypto-asset-custody-basics-retail-investors-investor-bulletin-0)

## Five Iranian exchanges named in US Treasury notices and how they responded

The US Treasury's Office of Foreign Assets Control (OFAC) listed Nobitex, Wallex, Bitpin and Ramzinex on 2 June 2026 (12 Khordad 1405) and Aban Tether on 7 August 2026 (16 Mordad 1405). According to the Treasury notices, Nobitex was listed under Executive Orders 13224 and 13902, and the others under Order 13902, which targets operating in Iran's financial sector. Tabdeal, Bit24, Tetherland, OK Exchange and Exir are not named in either notice.

The US Treasury estimated that in 2025 Nobitex accounted for more than 50% of Iranian digital asset inflows, Wallex 12% and Bitpin 10%. It also said Aban Tether processed millions of dollars in transactions involving previously listed exchanges. Ditoman has not independently verified these figures.

After the June announcement, Nobitex said it had prepared for such a scenario and would pursue legal remedies. Bitpin said deposits, withdrawals and trading remained available at the time. Wallex and [Ramzinex](https://arzdigital.com/blog/iranian-crypto-exchanges-response-us-sanctions/) said customer assets were safe. These were the companies’ statements at the time.

In its [response to the August announcement](https://t.me/AbanTether/7447), Aban Tether described transfers between domestic exchanges as routine. The company said it saw no new restrictions on its own operations and expected services to continue as before. [Coverage of the statement](https://mihanblockchain.com/aban-tether-reaction-us-sanctions-ofac/)

According to OFAC, US persons are generally prohibited from transacting with the listed entities unless an authorisation or exemption applies. Foreign financial institutions may also face sanctions for significant transactions. The US designations do not establish whether an exchange has an Iranian operating licence. See [Ditoman’s earlier report](iran-crypto-sanctions-pressure.en.html).

[Notice of 2 June](https://home.treasury.gov/news/press-releases/sb0519) · [Notice of 7 August](https://home.treasury.gov/news/press-releases/sb0598) · [OFAC FAQ 1257](https://ofac.treasury.gov/faqs/1257) · [Radio Farda](https://www.radiofarda.com/a/us-treasury-issues-new-iran-sanctions-targeting-crypto-exchanges/33771171.html) · [Nobitex statement](https://www.zoomit.ir/iran-news/460670-nobitex-statement-on-new-sanctions/) · [Bitpin statement](https://iranbroker.net/news/bitpin-responds-to-u-s-sanctions/) · [Replies of Wallex and others, Digiato](https://digiato.com/iran-technology-news/iran-crypto-exchanges-respond-to-us-sanctions) · [Replies, Arzdigital](https://arzdigital.com/blog/iranian-crypto-exchanges-response-us-sanctions/)

## Which venue charges less for this order?

Take a spot trade worth 10 million tomans before fees. The entry-level customer takes an existing sell order. Only the scheduled trading charge at review time is shown.

| Venue and tier | Maker | Taker | Taker cost equivalent |
| --- | --- | --- | --- |
| Bit24, spot VIP 0 | 0.20% | 0.20% | 20,000 tomans |
| Nobitex, toman base | 0.25% | 0.25% | 25,000 tomans |
| Ramzinex, rial level 1 | 0.20% | 0.25% | 25,000 tomans |

[Bit24 fees](https://bit24.cash/fee/) · [Nobitex fees](https://nobitex.ir/pricing/) · [Ramzinex fees](https://ramzinex.ir/info/commissions/)

### A 5,000-toman advantage can disappear

Bit24 has the lower taker fee among the three. If the same units cost 8,000 tomans more to execute there, that erases the saving. With identical withdrawals and ignoring the small change in fee base, the buyer pays about 3,000 more.

Makers add liquidity and may wait. Takers execute against resting orders. A fee may be deducted in the asset itself. The last column converts it to tomans.

Suggested test | Request quotes in the same minute for identical quantities, pair and withdrawal network. Divide total tomans paid by net units received. Repeat at different hours and record settlement times.

The three tables showed explicit entry-level maker and taker rates. We did not run simultaneous depth or live withdrawal tests across all ten.

## Ten apps and the problem of measuring reach

The final column uses Tehran Index’s Cafe Bazaar capture on 21 September 2026. The middle column records company statements. Different definitions and dates limit comparisons.

| App | Company claim, mostly undated | Bazaar bucket |
| --- | --- | --- |
| [Nobitex](https://nobitex.ir/app-download/) | 11,490,676 users at end-2025 per its biennial report | 5,400,000 |
| [Bitpin](https://bitpin.ir/app-download/) | Over 7 million users in the homepage title | 2,600,000 |
| [Tabdeal](https://tabdeal.org/app) | Over 9 million “active users” without a time window | 2,200,000 |
| [Ramzinex](https://ramzinex.ir/info/applications/) | Over 5 million users on its website | 1,200,000 |
| [Wallex](https://wallex.ir/landing/download/) | Over 5 million users and over 1 million active, period unspecified | 1,100,000 |
| [AbanTether](https://myket.ir/app/ir.aban.th) | Over 5 million users on its website | 900,000 |
| [OK Exchange](https://ok-ex.io/download) | Over 2 million customers on the company profile | 680,000 |
| [Bit24](https://bit24.cash/download/) | Over 2 million users on its website | 600,000 |
| [Tetherland](https://tetherland.ir/application/) | User base grew 16.5% in 1404 SH. No total in the announcement. | 280,000 |
| [Exir](https://www.exir.io/faq/%D8%A7%D9%BE%D9%84%DB%8C%DA%A9%DB%8C%D8%B4%D9%86-%D9%85%D9%88%D8%A8%D8%A7%DB%8C%D9%84-%D8%A7%DA%A9%D8%B3%DB%8C%D8%B1/) | Over 300,000 active users, period unspecified | 6,100 |

Install buckets do not count unique people or monthly users. Tehran Index found a discrepancy between manual and automated readings for Nobitex and Bitpin. This table uses its automated capture.

Reading the cards | Marks identify brands. Reported addresses can differ from current offices. Confirm before visiting. A final central bank operating licence remains unverified for all ten. US sanctions listing is a separate matter and is shown on each card.

[Dataset and method](https://tehranindex.com/insights/iran-crypto-exchange-disclosure) · [Active trader definition](https://techrasainsight.com/fintech2025/Iran%20FinTech%202025%20-%20Cryptocurrency%20Exchange%20Industry%20-%20TechRasa%20Insight.pdf#page=12) · [Company directory](companies.en.html)

## Nobitex and Bitpin

### [Nobitex](nobitex.en.html)

Entity — Rahkar Fanavari Noyan　14007695710

Reported location — Sharif Technology Tower, floor 10, 28 Salehi Blvd, Tehran

App — [Nobitex](https://nobitex.ir/app-download/)　[nobitex.ir](https://nobitex.ir/)

Audience — 11,490,676 users at end-2025 per its biennial report

Revenue — No reliable annual amount found.

US sanctions — [OFAC listing, 2 June 2026](https://home.treasury.gov/news/press-releases/sb0519)

CBI licence — [No verifiable operating licence found.](https://www.tasnimnews.ir/fa/news/1405/08/18/3744512/%D9%81%D8%B9%D8%A7%D9%84%DB%8C%D8%AA-%D8%B3%DA%A9%D9%88%D9%87%D8%A7%DB%8C-%D8%AE%D8%B1%DB%8C%D8%AF%D9%88%D9%81%D8%B1%D9%88%D8%B4-%D8%B1%D9%85%D8%B2%D8%A7%D8%B1%D8%B2-%D9%88%D8%A7%D8%B1%D8%AF-%D9%85%D8%B1%D8%AD%D9%84%D9%87-%D8%AC%D8%AF%DB%8C%D8%AF-%D8%B4%D8%AF)

Formed in summer 2017, the team opened a market that winter. The homepage also mentions over 12 million users. The dated count is the more useful baseline.

[Full record on Ditoman](nobitex.en.html) · [Profile](https://nobitex.ir/about/) · [Location or contact](https://nobitex.ir/contact/) · [Fees](https://nobitex.ir/pricing/) · [Entity](https://iran-gazette.com/c/nizcqfzm4cqz/%D8%B1%D8%A7%D9%87%DA%A9%D8%A7%D8%B1-%D9%81%D9%86%D8%A7%D9%88%D8%B1%DB%8C-%D9%86%D9%88%DB%8C%D8%A7%D9%86) · [Source](https://irangaah.ir/co/rahkar-fanavari-novian) · [Further data](https://nobitex.ir/mag/annaul-report/2025.pdf#page=5) · [Mark](https://nobitex.ir/favicon.ico)

### [Bitpin](bitpin.en.html)

Entity — Sana Imen Mobadele, Anzali Free Zone　14009960142

Reported location — Viana 1, 42 Fatehi Blvd, Licharki Hasan Rud, Bandar Anzali

App — [Bitpin](https://bitpin.ir/app-download/)　[bitpin.ir](https://bitpin.ir/)

Audience — Over 7 million users in the homepage title

Revenue — No reliable annual amount found.

US sanctions — [OFAC listing, 2 June 2026](https://home.treasury.gov/news/press-releases/sb0519)

CBI licence — [No verifiable operating licence found.](https://www.tasnimnews.ir/fa/news/1405/08/18/3744512/%D9%81%D8%B9%D8%A7%D9%84%DB%8C%D8%AA-%D8%B3%DA%A9%D9%88%D9%87%D8%A7%DB%8C-%D8%AE%D8%B1%DB%8C%D8%AF%D9%88%D9%81%D8%B1%D9%88%D8%B4-%D8%B1%D9%85%D8%B2%D8%A7%D8%B1%D8%B2-%D9%88%D8%A7%D8%B1%D8%AF-%D9%85%D8%B1%D8%AD%D9%84%D9%87-%D8%AC%D8%AF%DB%8C%D8%AF-%D8%B4%D8%AF)

The company was registered in April 2021. Alongside quick buys and an order book, it offers loans. Check collateral release and repayment terms separately.

[Full record on Ditoman](bitpin.en.html) · [Profile](https://bitpin.ir/aboutus/) · [Location or contact](https://platform.nftbaz.com/exchanges/bitpin) · [Fees](https://bitpin.ir/fee/) · [Entity](https://iran-gazette.com/c/j66xtujnhgau/%D8%B3%D9%86%D8%A7-%D8%A7%DB%8C%D9%85%D9%86-%D9%85%D8%A8%D8%A7%D8%AF%D9%84%D9%87-%D9%85%D9%86%D8%B7%D9%82%D9%87-%D8%A2%D8%B2%D8%A7%D8%AF-%D8%A7%D9%86%D8%B2%D9%84%DB%8C) · [Source](https://platform.nftbaz.com/exchanges/bitpin) · [Further data](https://bitpin.ir/loan/) · [Mark](https://bitpin.ir/favicon.ico)

## Tabdeal and Wallex

### [Tabdeal](tabdeal.en.html)

Entity — Pishgaman Asr Novin Sharif　14009951776

Office — Sharif Innovation District, Tehran, by appointment

App — [Tabdeal](https://tabdeal.org/app)　[tabdeal.org](https://tabdeal.org/)

Audience — Over 9 million “active users” without a time window

Revenue — No reliable annual amount found.

US sanctions — not named in the Treasury notices of 2 June and 7 August 2026.

CBI licence — [No verifiable operating licence found.](https://www.tasnimnews.ir/fa/news/1405/08/18/3744512/%D9%81%D8%B9%D8%A7%D9%84%DB%8C%D8%AA-%D8%B3%DA%A9%D9%88%D9%87%D8%A7%DB%8C-%D8%AE%D8%B1%DB%8C%D8%AF%D9%88%D9%81%D8%B1%D9%88%D8%B4-%D8%B1%D9%85%D8%B2%D8%A7%D8%B1%D8%B2-%D9%88%D8%A7%D8%B1%D8%AF-%D9%85%D8%B1%D8%AD%D9%84%D9%87-%D8%AC%D8%AF%DB%8C%D8%AF-%D8%B4%D8%AF)

Operations reportedly began in early 2020. Compare the net units from the zero-fee quick-buy quote with a simultaneous spot-market order.

[Full record on Ditoman](tabdeal.en.html) · [Profile](https://tabdeal.org/about-us) · [Location or contact](https://tabdeal.org/contact-us) · [Fees](https://tabdeal.org/commissions) · [Entity](https://iran-gazette.com/c/jeht4ysmvvdy/%D9%BE%DB%8C%D8%B4%DA%AF%D8%A7%D9%85%D8%A7%D9%86-%D8%B9%D8%B5%D8%B1-%D9%86%D9%88%DB%8C%D9%86-%D8%B4%D8%B1%DB%8C%D9%81) · [Source](https://sarmayepedia.com/exchange/%D8%AA%D8%A8%D8%AF%DB%8C%D9%84/) · [Mark](https://tabdeal.org/favicon-fa-ir.png)

### [Wallex](wallex.en.html)

Entity — Khalgh Servat Sarzamin Parseh　14010030821

Reported location — 231 Mirzaye Shirazi St, floor 1, Abbasabad, Tehran

App — [Wallex](https://wallex.ir/landing/download/)　[wallex.ir](https://wallex.ir/)

Audience — Over 5 million users and over 1 million active, period unspecified

Revenue — Year to 20 March 2026, about 484.2 billion tomans per Tehran Index.

US sanctions — [OFAC listing, 2 June 2026](https://home.treasury.gov/news/press-releases/sb0519)

CBI licence — [No verifiable operating licence found.](https://www.tasnimnews.ir/fa/news/1405/08/18/3744512/%D9%81%D8%B9%D8%A7%D9%84%DB%8C%D8%AA-%D8%B3%DA%A9%D9%88%D9%87%D8%A7%DB%8C-%D8%AE%D8%B1%DB%8C%D8%AF%D9%88%D9%81%D8%B1%D9%88%D8%B4-%D8%B1%D9%85%D8%B2%D8%A7%D8%B1%D8%B2-%D9%88%D8%A7%D8%B1%D8%AF-%D9%85%D8%B1%D8%AD%D9%84%D9%87-%D8%AC%D8%AF%DB%8C%D8%AF-%D8%B4%D8%AF)

A co-founder dates the website to late 2018. A shareholder disclosure offers a rare look at the economics of an exchange. See the financial analysis.

[Full record on Ditoman](wallex.en.html) · [Profile](https://wallex.ir/about-us) · [Location or contact](https://www.irangaah.ir/co/khalgh-servat-sarzamin-parseh) · [Fees](https://wallex.ir/commission) · [Entity](https://iran-gazette.com/c/a9du34u8cte6/%D8%AE%D9%84%D9%82-%D8%AB%D8%B1%D9%88%D8%AA-%D8%B3%D8%B1%D8%B2%D9%85%DB%8C%D9%86-%D9%BE%D8%A7%D8%B1%D8%B3%D9%87) · [Source](https://ecomotive.ir/1398/07/03/wallex-interview/) · [Further data](https://tehranindex.com/companies/wallex) · [Mark](https://wallex.ir/icons-v2/favicon-196.png)

## AbanTether and Bit24

### [AbanTether](abantether.en.html)

Entity — Aban Tabadol Arasbaran　14009392670

Reported location — 8 Gozar Mordad, ground floor, Shahrak-e Gharb, Tehran

App — [AbanTether](https://myket.ir/app/ir.aban.th)　[abantether.ir](https://abantether.ir/)

Audience — Over 5 million users on its website

Revenue — No reliable annual amount found.

US sanctions — [OFAC listing, 7 August 2026](https://home.treasury.gov/news/press-releases/sb0598)

CBI licence — [No verifiable operating licence found.](https://www.tasnimnews.ir/fa/news/1405/08/18/3744512/%D9%81%D8%B9%D8%A7%D9%84%DB%8C%D8%AA-%D8%B3%DA%A9%D9%88%D9%87%D8%A7%DB%8C-%D8%AE%D8%B1%DB%8C%D8%AF%D9%88%D9%81%D8%B1%D9%88%D8%B4-%D8%B1%D9%85%D8%B2%D8%A7%D8%B1%D8%B2-%D9%88%D8%A7%D8%B1%D8%AF-%D9%85%D8%B1%D8%AD%D9%84%D9%87-%D8%AC%D8%AF%DB%8C%D8%AF-%D8%B4%D8%AF)

The team dates operations to 2018/19. Registration followed in August 2020. Check withdrawal networks individually even when an asset is listed.

[Full record on Ditoman](abantether.en.html) · [Profile](https://abantether.ir/about-us) · [Location or contact](https://abantether.ir/contact-us) · [Fees](https://abantether.ir/info/fees) · [Entity](https://irangaah.ir/co/tehran/aban-tabadol-arasbaran) · [Source](https://sarmayepedia.com/exchange/%D8%A2%D8%A8%D8%A7%D9%86-%D8%AA%D8%AA%D8%B1/) · [Mark](https://abantether.ir/ssr/static/favicon/apple-touch-icon.png)

### [Bit24](bit24.en.html)

Entity — Pouya Pardazesh Fardad　14008271279

Office — Royal Center, Modiriat Blvd, Saadatabad, Tehran

App — [Bit24](https://bit24.cash/download/)　[bit24.cash](https://bit24.cash/)

Audience — Over 2 million users on its website

Revenue — No reliable annual amount found.

US sanctions — not named in the Treasury notices of 2 June and 7 August 2026.

CBI licence — [No verifiable operating licence found.](https://www.tasnimnews.ir/fa/news/1405/08/18/3744512/%D9%81%D8%B9%D8%A7%D9%84%DB%8C%D8%AA-%D8%B3%DA%A9%D9%88%D9%87%D8%A7%DB%8C-%D8%AE%D8%B1%DB%8C%D8%AF%D9%88%D9%81%D8%B1%D9%88%D8%B4-%D8%B1%D9%85%D8%B2%D8%A7%D8%B1%D8%B2-%D9%88%D8%A7%D8%B1%D8%AF-%D9%85%D8%B1%D8%AD%D9%84%D9%87-%D8%AC%D8%AF%DB%8C%D8%AF-%D8%B4%D8%AF)

Bit24 dates its start to spring 2019. It lists instant buys and spot trading. The cost comparison uses the standard spot schedule.

[Full record on Ditoman](bit24.en.html) · [Profile](https://bit24.cash/about/) · [Location or contact](https://bit24.cash/contact-us/) · [Fees](https://bit24.cash/fee/) · [Entity](https://khanbours.com/exchange/bit24/) · [Source](https://mihanblockchain.com/crypto-exchanges-authorized-advertising-iran/) · [Further data](https://ir.linkedin.com/company/bit24cash) · [Mark](https://bit24.cash/shared/images/favicon.ico)

## Ramzinex and Tetherland

### [Ramzinex](ramzinex.en.html)

Entity — Noavaran Tejarat Electronic Ramzineh　14009372096

Reported location — Unit 901, Sharif Technology Tower, 28 Salehi Blvd, Tehran

App — [Ramzinex and Ramzinex Lite](https://ramzinex.ir/info/applications/)　[ramzinex.ir](https://ramzinex.ir/)

Audience — Over 5 million users on its website

Revenue — No reliable annual amount found.

US sanctions — [OFAC listing, 2 June 2026](https://home.treasury.gov/news/press-releases/sb0519)

CBI licence — [No verifiable operating licence found.](https://www.tasnimnews.ir/fa/news/1405/08/18/3744512/%D9%81%D8%B9%D8%A7%D9%84%DB%8C%D8%AA-%D8%B3%DA%A9%D9%88%D9%87%D8%A7%DB%8C-%D8%AE%D8%B1%DB%8C%D8%AF%D9%88%D9%81%D8%B1%D9%88%D8%B4-%D8%B1%D9%85%D8%B2%D8%A7%D8%B1%D8%B2-%D9%88%D8%A7%D8%B1%D8%AF-%D9%85%D8%B1%D8%AD%D9%84%D9%87-%D8%AC%D8%AF%DB%8C%D8%AF-%D8%B4%D8%AF)

It launched dealer trading in 2017/18 and peer matching a year later. At the first fee level, adding and taking liquidity cost different amounts.

[Full record on Ditoman](ramzinex.en.html) · [Profile](https://ramzinex.ir/info/about-us/) · [Location or contact](https://ramzinex.ir/info/contact-us/) · [Fees](https://ramzinex.ir/info/commissions/) · [Entity](https://arzdigital.com/exchange/ramzinex/) · [Source](https://sahmino.com/markets/calendar/central-bank-limit-on-remote-rial-withdrawals-at) · [Mark](https://ramzinex.ir/favicon.ico)

### [Tetherland](tetherland.en.html)

Entity — Sakouye Tabadol Farda　14010774813

Reported location — Unit 601, Hamila Center, Fallahzadeh Blvd, Pounak, Tehran

App — [Tetherland](https://tetherland.ir/application/)　[tetherland.ir](https://tetherland.ir/)

Audience — User base grew 16.5% in 1404 SH. No total in the announcement.

Revenue — No reliable annual amount found.

US sanctions — not named in the Treasury notices of 2 June and 7 August 2026.

CBI licence — [No verifiable operating licence found.](https://www.tasnimnews.ir/fa/news/1405/08/18/3744512/%D9%81%D8%B9%D8%A7%D9%84%DB%8C%D8%AA-%D8%B3%DA%A9%D9%88%D9%87%D8%A7%DB%8C-%D8%AE%D8%B1%DB%8C%D8%AF%D9%88%D9%81%D8%B1%D9%88%D8%B4-%D8%B1%D9%85%D8%B2%D8%A7%D8%B1%D8%B2-%D9%88%D8%A7%D8%B1%D8%AF-%D9%85%D8%B1%D8%AD%D9%84%D9%87-%D8%AC%D8%AF%DB%8C%D8%AF-%D8%B4%D8%AF)

It began with USDT in 2017/18. A .com access disruption was reported on 7 November 2026. Compare simultaneous two-way quotes and like-for-like network charges.

[Full record on Ditoman](tetherland.en.html) · [Profile](https://tetherland.ir/application/) · [Location or contact](https://arzdigital.com/exchange/tetherland/) · [Fees](https://tetherland.ir/fee/) · [Entity](https://arzdigital.com/exchange/tetherland/) · [Source](https://t.me/s/TetherLand?before=51646) · [Mark](https://tetherland.ir/wp-content/uploads/2024/07/icon-512x512-1-300x300.png)

## OK Exchange and Exir

### [OK Exchange](ok-exchange.en.html)

Entity — Amatis Dadeh Pardaz Mehr Iranian　14006680623

Office — Bahar St, Tajrish, Tehran and Janbaz Sq, Mashhad. No walk-ins.

App — [OK Exchange](https://ok-ex.io/download)　[ok-ex.io](https://ok-ex.io/)

Audience — Over 2 million customers on the company profile

Revenue — No reliable annual amount found.

US sanctions — not named in the Treasury notices of 2 June and 7 August 2026.

CBI licence — [No verifiable operating licence found.](https://www.tasnimnews.ir/fa/news/1405/08/18/3744512/%D9%81%D8%B9%D8%A7%D9%84%DB%8C%D8%AA-%D8%B3%DA%A9%D9%88%D9%87%D8%A7%DB%8C-%D8%AE%D8%B1%DB%8C%D8%AF%D9%88%D9%81%D8%B1%D9%88%D8%B4-%D8%B1%D9%85%D8%B2%D8%A7%D8%B1%D8%B2-%D9%88%D8%A7%D8%B1%D8%AF-%D9%85%D8%B1%D8%AD%D9%84%D9%87-%D8%AC%D8%AF%DB%8C%D8%AF-%D8%B4%D8%AF)

It dates its start to 2017/18. Its terms use the short form Amatis Iranian. The longer name shown here is the reported registry match.

[Full record on Ditoman](ok-exchange.en.html) · [Profile](https://ok-ex.io/support/about-us) · [Location or contact](https://ok-ex.io/support/contact) · [Fees](https://ok-ex.io/info/fees) · [Entity](https://landing.nftbaz.com/exchanges/ok-exchange) · [Source](https://ok-ex.io/info/terms) · [Mark](https://dl.ok-ex.io/asset/favicon.ico)

### [Exir](exir-exchange.en.html)

Entity — Fanavari Zanjireh Bolouk Exir　14009788224

Office — Pardis Technology Park, Pardis, postal code 1654135814

App — [Exir](https://www.exir.io/faq/%D8%A7%D9%BE%D9%84%DB%8C%DA%A9%DB%8C%D8%B4%D9%86-%D9%85%D9%88%D8%A8%D8%A7%DB%8C%D9%84-%D8%A7%DA%A9%D8%B3%DB%8C%D8%B1/)　[www.exir.io](https://www.exir.io/)

Audience — Over 300,000 active users, period unspecified

Revenue — No reliable annual amount found.

US sanctions — not named in the Treasury notices of 2 June and 7 August 2026.

CBI licence — [No verifiable operating licence found.](https://www.tasnimnews.ir/fa/news/1405/08/18/3744512/%D9%81%D8%B9%D8%A7%D9%84%DB%8C%D8%AA-%D8%B3%DA%A9%D9%88%D9%87%D8%A7%DB%8C-%D8%AE%D8%B1%DB%8C%D8%AF%D9%88%D9%81%D8%B1%D9%88%D8%B4-%D8%B1%D9%85%D8%B2%D8%A7%D8%B1%D8%B2-%D9%88%D8%A7%D8%B1%D8%AF-%D9%85%D8%B1%D8%AD%D9%84%D9%87-%D8%AC%D8%AF%DB%8C%D8%AF-%D8%B4%D8%AF)

Exir dates launch to early 2018. The listed office differs from the reported registered location in Marzdaran, Tehran. Domain and phone disruption was reported in February–March 2026.

[Full record on Ditoman](exir-exchange.en.html) · [Profile](https://www.exir.io/about_us/) · [Location or contact](https://www.exir.io/support-ticketing/) · [Fees](https://www.exir.io/exir_fees/) · [Entity](https://irangaah.ir/co/fanavari-zanjire-blok-aksir) · [Source](https://www.exir.io/faq/why-trust-exir/) · [Further data](https://arzdigital.com/exchange/exir/) · [Mark](https://pro.exir.io/favicon.ico)

## Best for which task?

Three starting points emerge for research. Customer asset safety needs stronger evidence.

For operating scale, Nobitex publishes a dated count and an account of recovery. For business analysis, Wallex offers two financial periods. For the base trade examined here, Bit24 had the lowest scheduled taker fee among three venues.

@@FIG editorial/iran-crypto-exchanges-atlas-2026/datacenter-racks-2015.jpg|Archive photo of data centre racks, 2015; photo: Carl Lender, CC BY 2.0. It is not the location of any exchange in this report.

### Three questions before choosing

Which entity is my counterparty? Where can I track assets during a withdrawal pause? If I take personal custody, who protects the backup? Losing the keys can mean losing access permanently.

[Nobitex](https://nobitex.ir/annual-report/) · [Wallex](https://tehranindex.com/companies/wallex) · [Bit24](https://bit24.cash/fee/) · [Custody guide](https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins/crypto-asset-custody-basics-retail-investors-investor-bulletin-0)

### Read on Ditoman

Company records for all ten: [Nobitex](nobitex.en.html) · [Bitpin](bitpin.en.html) · [Tabdeal](tabdeal.en.html) · [Wallex](wallex.en.html) · [AbanTether](abantether.en.html) · [Bit24](bit24.en.html) · [Ramzinex](ramzinex.en.html) · [Tetherland](tetherland.en.html) · [OK Exchange](ok-exchange.en.html) · [Exir (exchange)](exir-exchange.en.html)

[Iran Atlas](iran.en.html) · [Iran Atlas: Technology](iran-technology.en.html) · [Company directory](companies.en.html) · [Licensing navigator](navigator.en.html) · [Lesson 32: centralised or decentralised exchange](lesson32.en.html) · [Lesson 17: how not to lose your digital money](lesson17.en.html) · [Central Bank of Iran](central-bank-of-iran.en.html) · [Sanctions pressure on Iran's crypto](iran-crypto-sanctions-pressure.en.html) · [Iran digital economy report](iran-digital-economy-summit-1405.en.html) · [Mastering Bitcoin](book-mastering-bitcoin.en.html) · [Mastering Ethereum](book-mastering-ethereum.en.html) · [Cryptoassets](book-cryptoassets.en.html) · [Measuring growth](blockchain-projects-real-growth-2026.en.html) · [Ethereum security](ethereum-vitalik-ai-quantum-security.en.html)
