# Is crypto’s speculative era really over?

If the price of bitcoin stood still for a year, which crypto services would still have customers? That is the test Ditoman applied to the five uses that Coinbase chief executive Brian Armstrong sees as the future of finance. His company’s accounts offer a clue. Stablecoins gained eight percentage points as a share of net revenue in a year, even as the business brought in fewer dollars.

In [a post on X](https://x.com/brian_armstrong/status/2134800986153886047) late on 20 December 2026 UTC, early the next morning in Tehran, Armstrong argued that the era when most tokens attracted attention largely through speculation had ended. He [named five building blocks](https://www.techtwitter.com/tweet/2e6f448c-4ba5-42fa-b014-9fcb2c1abef9) for the financial system he wants to build. They include bitcoin, digital dollars, round-the-clock trading in tokenized stocks, instant loans through decentralized finance (DeFi) and AI that manages money.


## A bigger share of a smaller business

For every $100 in net revenue Coinbase earned in the third quarter of 2026, about $26 came from stablecoins. A year earlier the figure was about $18. Did Coinbase make more money from stablecoins? Its [quarterly filing](https://www.sec.gov/Archives/edgar/data/1679788/000167978826000122/coin-20260930.htm) shows that the business actually brought in $17.6 million less.

| Measure | Q3 2025 | Q3 2026 |
| --- | --- | --- |
| Company net revenue | 1,762.9 | 1,160.5 |
| Transaction revenue | 1,046.3 | 590.2 |
| Stablecoin revenue | 324.5 | 306.9 |
| Stablecoins as a share of net revenue | 18.4% | 26.4% |

Amounts in millions of US dollars. Ditoman calculated shares from unrounded figures in the [filing for the quarter ended 30 September](https://www.sec.gov/Archives/edgar/data/1679788/000167978826000122/coin-20260930.htm). Coinbase restated prior figures to match its current presentation. The middle two rows cover only part of net revenue.

Transaction revenue fell about 44% and stablecoin revenue about 5%. Overall net revenue fell 34%, so stablecoins accounted for more of what remained. Coinbase says average USDC balances in its products and interest rates both influence what it earns. Transactions still accounted for just over half of net revenue. The accounts of one exchange cannot establish that speculation has ended across crypto.

## What was the Kalshi chart measuring?

Armstrong made no bitcoin price forecast in that post. A [separate market on Kalshi](https://kalshi.com/markets/kxbtcminy/how-low-will-bitcoin-fall-this-year/kxbtcminy-27jan01) asks whether a bitcoin price index will fall below a specified level during the contract period. The index could dip below that line partway through the period and finish the year well above it.

[Market-implied probabilities](https://news.kalshi.com/p/how-to-read-probabilities) change as people trade the contracts. An estimate of the low, the [current price of bitcoin](bitcoin-price.en.html) and its year-end price answer three different questions. None tells us how many people use bitcoin to make payments.


## 1. What does bitcoin do for a seller?

Imagine a freelance designer paid in bitcoin. The designer can check [confirmation of the transfer](https://bitcoin.org/en/how-it-works) on the network. The landlord, however, expects the rent in local currency. If [bitcoin loses value](https://bitcoin.org/en/you-need-to-know) before rent day, the same balance in the designer’s wallet covers less of the bill.

The example separates two questions. Did the money arrive? Will it buy what I need when I need it? The first requires understanding [networks and transfer fees](lesson16.en.html). The second concerns [the choice of an asset for savings](lesson18.en.html). A designer can appreciate [why bitcoin was created](lesson03.en.html) and still choose a different unit for invoicing.

## 2. A digital dollar from invoice to bank account

A [dollar stablecoin](lesson11.en.html) aims to hold its value near one US dollar. Circle says it holds [cash and liquid reserves](https://www.circle.com/transparency) against USDC. Its [direct Circle Mint service](https://www.circle.com/mint-contact) serves large distributors. Individuals generally use an intermediary, so conversion costs matter.

Suppose a customer sends 1,000 USDC for a $1,000 invoice and pays the network fee. If the recipient converts each token at exactly one dollar and pays a combined $8 for conversion and withdrawal, the recipient’s account is credited with $992. The recipient’s cost is 0.8%. To compare that route with a [bank transfer](lesson15.en.html), record the amount that clears and how long it takes to become available on each route.

### How much of the activity pays a bill?

[Artemis and its research partners](https://reports.artemisanalytics.com/stablecoins/artemis-stablecoin-payments-from-the-ground-up-2025.pdf#page=4) surveyed 22 companies and estimated activity at 11 more. They identified $136 billion of stablecoin payments between January 2023 and August 2025 across that sample. The figure covers the entire period. [Visa](https://www.visaonchainanalytics.com/transactions) also filters out some automated activity in its analysis of blockchain transfers. A company moving the same funds back and forth between two wallets can generate a large volume without settling a single new invoice.


## 3. What trades on Saturday when US exchanges are closed?

Tokenizing a stock creates a digital record on a blockchain. What the holder can claim depends on the contract. Suppose news breaks about a US company on Saturday. People trading a token linked to the stock can agree on a new price. Until the primary market reopens, they cannot compare it with a simultaneous trade there. Available orders and the [gap between bids and offers](lesson49.en.html) deserve a closer look.

[On 16 December, Coinbase said](https://www.coinbase.com/blog/the-next-phase-of-growth-for-coinbase-tokenized-stocks-on-base) that tokens linked to more than 200 stocks were available on Base and that cumulative trading in its stock tokens on the network’s [decentralized exchanges](lesson32.en.html) had passed $11 billion since the August launch. One token can change hands many times. Treating [trading volume](lesson37.en.html) as fresh capital would count the same asset repeatedly.

Coinbase also introduced tokens referencing 11 iShares exchange-traded funds. Availability depends on the customer’s jurisdiction. Coinbase says a custodian holds a fund share for each token, while the token itself is a separate product. [US Securities and Exchange Commission staff](https://www.sec.gov/newsroom/speeches-statements/corp-fin-statement-tokenized-securities-012826-statement-tokenized-securities) explain how rights vary across structures. For any [tokenized asset](lesson43.en.html), ask who holds the underlying security, how distributions reach you and what redemption involves.

## 4. How an instant loan can force a sale

In the [Coinbase and Morpho product](https://www.coinbase.com/borrow), bitcoin pledged as collateral becomes a token called cbBTC, locked in a [smart contract](lesson28.en.html). The customer borrows USDC against it. If the debt including interest reaches [86% of collateral value](https://help.coinbase.com/en-gb/coinbase/trading-and-funding/loan/collateral), the contract sells collateral to cover the debt and a penalty. Other [DeFi loans](lesson42.en.html) can have different terms.

| Hypothetical collateral | Debt | Loan-to-value ratio |
| --- | --- | --- |
| $1,000 | $600 | 60% |
| $800 | $600 | 75% |
| $700 | $600 | 85.7% |

Ignoring fees and interest at first, divide $600 by 0.86 to get a liquidation threshold of about $697.67 in collateral value. Now hold the collateral at $700 and add just $2 of interest. Dividing $602 by $700 gives exactly 86%. A [forced sale](lesson10.en.html) can start without another drop in price.


## 5. How much power should AI have over an account?

“How much did we spend on software this month?” and “Pay the subscription renewals” involve different permissions. One requires access to records. The other authorizes a program to move money. Our [lesson on AI and the future of money](lesson21.en.html) explores what that distinction means in everyday life.

There is already a live example in trading. [On 11 November, Coinbase](https://www.coinbase.com/blog/agent-controls) described limits for each trade and for total trading over 24 hours, along with an automatic pause on new orders. The company says it enforces those controls on its servers. If an agent stops trading after a portfolio falls, assets already purchased remain in the account. They can still lose value.

Ask three questions when assessing such a tool. What can it see? Which decisions can it carry out without asking again? If something goes wrong, how can the user revoke access and find out why the agent acted?

## Ditoman’s view | A practical project for students and shops in Iran

[Ditoman’s review of Shaparak’s report for Aban 1405](shaparak-iran-card-payments-aban-1405.en.html), a month spanning October and November 2026, found roughly 4.6 billion successful card transactions in Iran. At that scale, even matching a customer’s payment to a shop’s bank statement is a practical problem worth studying. Iranian card transaction counts and the dollar value of global blockchain transfers measure different things. Dividing one by the other cannot establish market share.

Start with a spreadsheet containing 100 fictional orders and 100 fictional bank entries. Duplicate an order, change one amount and add a refund for a cancelled purchase. Write a program to [match deposits to invoices](lesson41.en.html) and flag exceptions for review. The exercise requires neither real money nor access to an account.

Compare manual and automated review time, errors found and false alarms. A tool that helps a shopkeeper spot an overdue refund sooner gives the shop a reason to use it again. That is a useful test of all five ideas in Armstrong’s post. In a year of flat prices, what problem would the product still solve for its customer?
