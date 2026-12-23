# What is XRP? Inside Ripple’s billion-unit January unlock


Could a billion XRP leave escrow even if nobody wanted to buy it? Yes. The clue is the recipient address on three records created more than three years ago.


[XRP](https://xrpl.org/about/xrp) is the native asset of the XRP Ledger. Compare the owner and destination in the escrow records for Ripple accounts [10](https://api.xrpscan.com/api/v1/account/r9UUEXn3cx2seufBkDa8F86usfjWM6HiYp/escrows) and [11](https://api.xrpscan.com/api/v1/account/rB3WNZc45gxzW31zxfXdkx8HusAhoqscPn/escrows). In each case the two addresses match. If all three escrows are completed after their time limits expire on 1 January 2027, the XRP becomes available to the same accounts that originally set it aside. That can happen without a single buyer.

A second headline concerns [five US spot XRP exchange-traded funds](https://bykaranteli.com/etf/xrp/2026-12), or ETFs. Between 1 December and the close on 18 December 2026, they recorded net outflows of about $36.1 million. One story concerns investor activity in a market for fund shares. The other concerns access to balances locked years ago. Following the two paper trails shows where the evidence for each story ends.

## How can $35.8 million change hands on a day with no net flow?

On 4 December, [trading across the five funds](https://bykaranteli.com/etf/xrp/2026-12) came to $35.8 million. Suppose Sara sells ten fund shares to Nader on an exchange. The shares change owners. The number outstanding stays the same. Their trade alone gives the fund no reason to move XRP out of its wallet.

### Three numbers on the same screen

Trading value measures what buyers and sellers exchanged. Net flow measures the value of shares created less the value redeemed. Net assets can change simply because the underlying asset moves in price. The distinction follows from [how creations and redemptions work](https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins-24).

| Fund sponsor | Ticker | Net outflow, US$ million |
| --- | --- | --- |
| Bitwise | XRP | 5.4 |
| Franklin | XRPZ | 12.2 |
| Canary | XRPC | 9.6 |
| 21Shares | TOXR | 3.4 |
| Grayscale | GXRP | 5.5 |
| Five-fund total |  | 36.1 |

[Daily and fund-level data](https://bykaranteli.com/etf/xrp/2026-12) in millions of US dollars, rounded. [A second tracker](https://cryptoetf.today/en/xrp-etf-flows) also reports a net outflow of about $36.1 million. The two differ on some daily entries, including 15 December. The breakdown here follows the first series.

In that series, ten of the 14 sessions had zero net flow. Only 3 December recorded a net inflow. On 7 and 8 December combined, about $31.7 million flowed out. Trading in fund shares totalled about $368.7 million over the period, a measure of turnover.

The [Bitwise prospectus](https://s3.us-east-1.amazonaws.com/static.bitwiseinvestments.com/xrp/Bitwise-XRP-ETF-Prospectus.pdf) gives an example. Authorised firms can redeem baskets of 10,000 shares for XRP itself or the cash proceeds of a sale. Even a recorded redemption does not tell us how much XRP was sold immediately. The figures here cover just the five products shown.

Further reading  ·  [How funds work](lesson40.en.html) and [Market value and trading volume](lesson37.en.html).

## Three locks set in 2023

A [time-based escrow](https://xrpl.org/docs/concepts/payment-types/escrow) sets aside a balance and fixes its destination in advance. All three entries below have the same time threshold, midnight UTC at the start of 1 January 2027. Each amount links to the transaction that created it.

| Created | Owner and recipient | Amount in XRP |
| --- | --- | --- |
| 1 July 2023 | [Ripple 10](https://api.xrpscan.com/api/v1/account/r9UUEXn3cx2seufBkDa8F86usfjWM6HiYp/escrows) | [500 million](https://xrpscan.com/tx/7A9A2471060561069E2704C461419B92636D21359ACCE687C94749A0BE6410D2) |
| 1 August 2023 | [Ripple 11](https://api.xrpscan.com/api/v1/account/rB3WNZc45gxzW31zxfXdkx8HusAhoqscPn/escrows) | [300 million](https://xrpscan.com/tx/43367958E42AFD313411D8CA52C1DB72E23E7CBCCDE4750B38E3DCCC40175285) |
| 1 July 2023 | [Ripple 11](https://api.xrpscan.com/api/v1/account/rB3WNZc45gxzW31zxfXdkx8HusAhoqscPn/escrows) | [200 million](https://xrpscan.com/tx/13970EF37CB42DA3FAA98F5E89827F022362465EE701B6F450914DEF60B9FF7F) |
| Three escrows |  | 1 billion |

The [FinishAfter field](https://xrpl.org/docs/references/protocol/ledger-data/ledger-entry-types/escrow) reads 852,076,800 in all three records. The ledger counts seconds from [1 January 2000](https://xrpl.org/docs/references/protocol/ledger-data/ledger-header). The previous validated ledger must have closed after that threshold, and an [EscrowFinish transaction](https://xrpl.org/docs/references/protocol/transactions/types/escrowfinish) must succeed. Anyone can submit the request. The person submitting it cannot redirect the money.

### What actually happened on 1 December?

Ledger 108,682,423 recorded four successful finishes for [100](https://xrpscan.com/tx/583C5B5389407C3F112DFEA65EF76CF8421AA054ED3B749B7386522D6FFFDB1A), [200](https://xrpscan.com/tx/98DE7068C459931D81A76E147DC5CA745207E26C558E3CDC831CF4338C51B2FA), [300](https://xrpscan.com/tx/69DD9F0EDCBACA232D68B0F2F0F20860196D4C66378D01EDB9CBA697B04F4D10) and [400](https://xrpscan.com/tx/9435FABA197CE642111665A0BD44FC06E3F53572511F14DEFB3669E11301E170) million XRP. Later on the same day, two other Ripple accounts placed [300](https://xrpscan.com/tx/1C0A339568FB1E7C14C117C6F1897056AC302684909073917B1B31BDD77206C0) and [400](https://xrpscan.com/tx/2E81C2A96967E90C8B3268A1D0ED99C2B0FE5B9B8811C83A7CEDF357AD8F31A2) million XRP into new escrows with a time threshold of 1 July 2029. Across those six entries, the locked balance fell by 300 million XRP.

The entries tell us how much became available to accounts. To establish a sale we would need evidence of a trade. A transfer to another address alone identifies neither a buyer nor an execution price. The 70% put back in escrow in this example is one observation. January could look different.

[Supply, distribution and unlocks](lesson36.en.html) explains why locked balances, circulating supply and the quantity offered for sale can all differ.

## Why was everything called Ripple?

@@FIG editorial/what-is-xrp-ripple-escrow-2027/xrp.svg|[XRP symbol](https://github.com/spothq/cryptocurrency-icons/blob/master/originals/xrp.svg) from Spot, [CC0](https://creativecommons.org/publicdomain/zero/1.0/). [Network](https://xrpl.org/about/xrp) and [company](https://ripple.com/products/cross-border-payments/).

**XRP** — The native asset. It can move between accounts and pay transaction fees.

**XRP Ledger** — The open-source public ledger that records transactions and their outcomes.

**Ripple** — A company offering cross-border payment services to businesses.



The [project history](https://xrpl.org/about/history) dates the idea to 2011. David Schwartz, Jed McCaleb and Arthur Britto wanted a way to agree on the order of payments without making miners compete to produce blocks. The ledger launched in June 2012. Back then, people used the name Ripple for the network as well as for the money that moved across it.

Chris Larsen joined the group. In September 2012 they started NewCoin, quickly renamed OpenCoin and then Ripple Labs in 2013. Today, a headline that says Ripple signed a contract tells us who signed it. To find out whether demand for XRP might change, we need to see which asset the contract uses for settlement.

### Where did the first 100 billion come from?

All [100 billion XRP](https://learn.xrpl.org/faq/what-is-the-total-supply-of-xrp/) were created at inception. The founders gave the new company [80% of that supply](https://xrpl.org/about/history), or 80 billion units. [Holding XRP](https://s3.us-east-1.amazonaws.com/static.bitwiseinvestments.com/xrp/Bitwise-XRP-ETF-Prospectus.pdf) gives no entitlement to company profits. Its large initial allocation helps explain why the market still pays attention to the dates when Ripple can access its holdings.

In December 2017, [Ripple placed 55 billion XRP into escrow](https://xrpl.org/blog/2017/explanation-of-ripples-xrp-escrow). The original schedule covered 55 monthly instalments of a billion each. Unused amounts could go back into new escrows with later dates. This explains why the clock was still running after the original 55 months had elapsed. The three entries created in 2023 are an example.

Start here  ·  [What is a blockchain?](lesson01.en.html) and [Coins and tokens](lesson29.en.html).

## What becomes final in a few seconds?

Imagine an account sends two conflicting instructions to spend its last available balance. Servers need a common order in which to process them. Under the [consensus protocol](https://xrpl.org/docs/concepts/consensus-protocol/consensus-structure), validators work towards agreement on a set of transactions. Servers then apply a common ordering and rules and compare results against signed validations.

Each server relies on a list of validators it trusts. In normal operation it looks for agreement from at least 80% of that trusted set. The lists need substantial overlap. If too few validators agree, finality can be delayed. Owning more XRP does not in itself give anyone additional votes.

### Capacity and a short observation

[The network website](https://xrpl.org/about/xrp) quotes typical settlement of three to five seconds and a capacity of 1,500 transactions a second. To see the difference between design capacity and actual activity, Ditoman checked ten consecutive ledger versions on 20 December 2026.

| Ledger | Transactions |
| --- | --- |
| [109113546](https://api.xrpscan.com/api/v1/ledger/109113546) | 87 |
| [109113547](https://api.xrpscan.com/api/v1/ledger/109113547) | 80 |
| [109113548](https://api.xrpscan.com/api/v1/ledger/109113548) | 82 |
| [109113549](https://api.xrpscan.com/api/v1/ledger/109113549) | 119 |
| [109113550](https://api.xrpscan.com/api/v1/ledger/109113550) | 65 |
| [109113551](https://api.xrpscan.com/api/v1/ledger/109113551) | 66 |
| [109113552](https://api.xrpscan.com/api/v1/ledger/109113552) | 94 |
| [109113553](https://api.xrpscan.com/api/v1/ledger/109113553) | 66 |
| [109113554](https://api.xrpscan.com/api/v1/ledger/109113554) | 90 |
| [109113555](https://api.xrpscan.com/api/v1/ledger/109113555) | 66 |

Total of 815 transactions in ten ledger versions, averaging 81.5 per ledger.

[Ledger 109,113,546](https://api.xrpscan.com/api/v1/ledger/109113546) through [ledger 109,113,555](https://api.xrpscan.com/api/v1/ledger/109113555), with closing timestamps from 08:45:52 to 08:46:31 UTC. This brief sample includes multiple transaction types. It cannot establish a daily average or a count of successful remittances.

### Where to check the outcome

When a server accepts a submission, processing has only begun. Look for inclusion in a [validated ledger and check the result](https://xrpl.org/docs/concepts/transactions/finality-of-results/look-up-transaction-results). A transaction can appear there with a failure code and still consume a fee. For a payment, check the tesSUCCESS result and the delivered_amount field.

Read next  ·  [Who runs a blockchain?](lesson27.en.html) and [Why Bitcoin was created](lesson03.en.html).

## Does a family receiving pesos need to know about XRP?

@@FIG editorial/what-is-xrp-ripple-escrow-2027/manila.jpg|Manila and the Pasig River, Philippines, 2017. Archive photograph by [Patrick Roque](https://commons.wikimedia.org/wiki/File:Metro_Manila_skyline_at_sunset,_with_Pasig_River,_Ortigas_and_Makati_%28Santa_Mesa,_Manila%29%282017-01-27%29.jpg). Horizontal crop shared under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).



It may never need to. In 2021, [Japan’s SBI Remit](https://www.remit.co.jp/en/kaigaisoukin/information/release20210728/) announced a service for sending money to a [digital wallet](lesson13.en.html) in the Philippines. The customer paid yen. Between the two ends of the transfer, providers used XRP as a bridge between currencies.

In [September 2023](https://www.remit.co.jp/en/kaigaisoukin/information/release20230906/), SBI Remit announced a gradual expansion to bank accounts in the Philippines, Vietnam and Indonesia. Under that arrangement, the remittance company takes the order, SBI VC Trade sends XRP and Tranglo handles the local payout. [SBI says](https://www.sbigroup.co.jp/english/news/pdf/2023/0906_c_en.pdf) this can reduce the cost of funding accounts in advance. The announcement gives no measure of how much a family saved.

### Which route is cheaper?

Suppose two providers each charge a sender a total of 100,000 yen. After all costs, one delivers 37,200 pesos and the other 37,500. With the same timing and terms, the second leaves the family 300 pesos better off. These figures are illustrative. Two simultaneous quotes would let a customer run the same test.

The [World Bank’s methodology](https://remittanceprices.worldbank.org/methodology) also distinguishes the explicit fee from the exchange-rate margin. The time it takes for funds to become available, the process for resolving mistakes and the final amount all matter. See [Sending money abroad](lesson15.en.html) and [Where exchange rates come from](lesson25.en.html).

## The ledger was used. Did anyone buy XRP?

On the [ledger’s built-in exchange](https://xrpl.org/docs/concepts/tokens/decentralized-exchange), people place orders to swap assets. When a pair has few buyers and sellers, going through XRP can improve the outcome. Suppose a seller has a token denominated in euros and wants a token denominated in dollars.

### When two conversions cost less than one

Imagine the direct order returns 1,070 digital dollars. If going from the euro token into XRP and then into the dollar token returns 1,076 after all costs, the alternative route delivers six dollars more. Try to exchange ten times as much and there may be too few willing counterparties at that rate.

The [order-matching engine](https://xrpl.org/docs/concepts/tokens/decentralized-exchange/autobridging) can combine direct and bridged offers. For payments, software can search for [conversion paths](https://xrpl.org/docs/concepts/tokens/fungible-tokens/paths). An [automated market maker](https://xrpl.org/docs/concepts/tokens/decentralized-exchange/automated-market-makers) can also draw on a pool of two assets to quote a price. As the ratio of the two balances changes, the quote moves. The people supplying that liquidity take a risk as well.

### A pilot that also needed a bank

On 6 May 2026, [Ondo reported](https://ondo.finance/blog/ondo-jpmorgan-mastercard-ripple-tokenization) a pilot with Ripple, Mastercard and Kinexys by J.P. Morgan. Ripple redeemed some of its OUSG tokenised US Treasury fund holdings. The ledger processed the asset side in under five seconds. The payment instruction went through [Mastercard’s network](lesson14.en.html) and dollars reached Ripple’s account in Singapore through the banking system.

The five seconds described one part of the pilot. The announcement does not say anyone bought XRP equal to the full dollar amount. That distinction matters when interpreting announcements about partnerships.

On Ditoman  ·  [Growth at three blockchain projects](blockchain-projects-real-growth-2026.en.html), [Tokenising real assets](lesson43.en.html), [Liquidity pool risk](lesson33.en.html) and [What is DeFi?](lesson42.en.html).

## Why is the withdrawal charge different from the network fee?

One XRP is made up of [a million drops](https://xrpl.org/docs/references/protocol/data-types/basic-data-types). At the time of review, the [usual minimum fee](https://xrpl.org/docs/concepts/transactions/transaction-cost) for a standard transaction under normal load was ten drops, or 0.00001 XRP. The ledger destroys that amount. Load and transaction type can change the charge.

### Three separate entries

| Item | What happens to the money? |
| --- | --- |
| Network fee | The transaction consumes it. Validators do not collect it. |
| Account reserve | Under [mainnet rules](https://xrpl.org/docs/concepts/accounts/reserves), the current base is 1 XRP, generally plus 0.2 XRP per qualifying item. Exceptions apply. The reserve stays in the account but is unavailable for ordinary transfers. |
| Service costs | Each exchange sets its own withdrawal charge. The bid-ask spread and slippage can also affect the final amount. |

A reader looking at a balance in Iranian tomans can divide the total tomans paid by the net XRP that actually arrives. If 99 of every 100 units purchased arrive, the effective cost per delivered unit is about 1.01% higher even before the exchange rate moves. This example does not describe any one exchange’s fee schedule.

### Right address, missing credit?

An exchange may share a single receiving address among customers and use a [destination tag](https://xrpl.org/docs/concepts/transactions/source-and-destination-tags) to allocate each deposit. When the receiving service requires a tag, copy it from the deposit page for that asset and network. A missing tag can lead to rejection or require manual reconciliation.

More on Ditoman  ·  [Ten Iranian exchanges](iran-crypto-exchanges-atlas-2026.en.html), [Addresses and networks](lesson16.en.html), [Wallets](lesson31.en.html), [How not to lose your digital money](lesson17.en.html) and [The hidden costs of trading](lesson49.en.html).

## Which questions matter for XRP’s future?

A remittance provider can use XRP for just a few seconds at a time. If the same inventory turns over many times a day, the value of payments can be many times the amount held. In Ditoman’s assessment, total payment value alone tells us little about the demand to hold XRP for extended periods. Whoever holds XRP between conversions bears the risk that its price moves.

### Three tests for the next headline

First, identify the asset. In [December 2024](https://ripple.com/ripple-press/raising-the-standard-for-stablecoins-ripple-usd-launches-globally/), Ripple announced the launch of its dollar stablecoin RLUSD on the XRP Ledger and Ethereum. RLUSD aims to track one dollar. XRP trades at a floating market price. When evaluating an [issued asset](https://xrpl.org/docs/concepts/tokens/fungible-tokens/stablecoins), examine its backing, redemption terms and issuer powers. [Competition in stablecoins](project-faro.en.html) looks at other examples.

Second, change the order size. Compare the rate on a small remittance with the rate on a transfer ten times larger. A worse rate calls for a look at [market depth and slippage](lesson10.en.html). If the quote holds up but the recipient has to wait, examine the local payout process.

Third, look for a completed trade when a headline claims a sale. On 1 January, the sequence to check is the escrow threshold, successful finishes, new locks and evidence of execution. Stop drawing conclusions at the last step you can document.

### From the Ditoman archive

For historical comparisons of XRP and the wider market, see the [weekly market review](bitcoin-weekly-outlook-fear-zone.en.html), [November sell-off](crypto-selloff-nov-2026.en.html), [Bitcoin at $50,000](bitcoin-50k-trust-or-new-era.en.html) and [market reaction to a technology story](bitcoin-quantum-computing-threat.en.html). For a longer view, try [The PayTech Book](book-the-paytech-book.en.html) or the [digital dollars lesson](lesson11.en.html). New to digital dollars and euros? Read [Digital dollars in Istanbul](turkey-digital-dollar-circle-paribu.en.html), [Europe’s digital euro](digital-euro-europe-payments-iran.en.html), and the summaries of [Frontiers of Digital Finance](book-frontiers-of-digital-finance.en.html) and [Money](book-money.en.html). All lessons sit in order on the [50-lesson Ditoman Learn path](learn.en.html).

For a family waiting for a remittance, the number that matters is what they can spend. For a reader trying to make sense of a billion XRP, start with the first document. Who is the recipient?

Ditoman education report, 20 December 2026. Fund figures run through the close on 18 December. This article offers no investment recommendation.
