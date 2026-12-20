# Tether burned 474 million USDT. Where did the money go?

If a court sent a summons to your wallet address, how would you know? In the Benson case in New York, a 34-character address identifies one defendant as the owner of a particular wallet. The [summons](https://img1.wsimg.com/blobby/go/c2d4e9f7-438d-48be-b062-0d27b9eddc07/downloads/96b6cbea-066e-4c8d-a11a-63adcd4c84e4/%5B87%5D%202026.07.17%20-%20John%20Doe%20_1%20Summons.pdf?ver=1792700729596), also available [in Persian](https://img1.wsimg.com/blobby/go/c2d4e9f7-438d-48be-b062-0d27b9eddc07/downloads/419d7e5b-e71b-4af4-bf65-1c7101b9bc36/%5B87%5D%202026.07.17%20-%20John%20Doe%20_1%20Summons_Format_F.pdf?ver=1792700729596), gives the defendant 60 days to respond.

On 17 December 2026, the USDT balances at that address and five others on TRON fell to zero in 18 seconds. Ditoman matched [six burn events](https://freezeradar.com/today/2026-12-17) totalling 474.3 million USDT with a [federal judgment](https://cases.justia.com/federal/district-courts/new-york/nysdce/1%3A2026cv02327/660304/114/0.pdf) and a [US Treasury listing](https://ofac.treasury.gov/recent-actions/20260714). Both identify the addresses with the Central Bank of Iran.

The holders lost those balances. Did $474 million disappear from Tether’s reserves too? The answer turns on three separate questions about the ledger, legal ownership and the eventual payout.

## Four and a half minutes later, a near match

The first burn appeared at 02:10:54 UTC. The sixth followed at 02:11:12. Together they removed exactly 474,308,844.258232 USDT. We used the TRON contract [identified by Tether](https://tether.to/en/supported-protocols/) and its [six decimal places](https://tronscan.org/contract/TR7NHqjeKQxGTCi8q8ZY4pL8otSzgjLj6t/code) to calculate the total.

@@FIG editorial/tether-iran-474m-2026/burns-en.png|Burns per address on 17 December 2026, UTC. Ditoman calculations from TronGrid data. Addresses shortened and amounts rounded to two decimal places.

[First event](https://api.trongrid.io/v1/transactions/ab9be2f25533432b537383336d15339742a2ea00aa6f2e2b68a6dcd71416ee08/events) · [Second](https://api.trongrid.io/v1/transactions/5eda6abdcc3875aa5aa8811dafcf8708ffdedae0c685144729136da8e501d679/events) · [Third](https://api.trongrid.io/v1/transactions/ffdc18b6f3e66a047a28a01a4c9e21fa00d273d010274ae478cc991f1315c082/events) · [Fourth](https://api.trongrid.io/v1/transactions/805dfa08501c010c597e105f8fc36327b17202b656406d60301b710e28e2d9d6/events) · [Fifth](https://api.trongrid.io/v1/transactions/5c5373cd39a3ccd12a04b11baeeb420e031017083fbf3075de9abf1cc6589584/events) · [Sixth](https://api.trongrid.io/v1/transactions/3d8573cd5a7e4ce1732e35ac2e35ea092e70dd9e8887fc4ce10fc36d7b73e63b/events)

At [02:15:42](https://api.trongrid.io/v1/transactions/d340e8d4e4f555e9626efd9175e13053f9182531175546bb3c79d85078cdb9da/events), an address [Whale Alert labels Tether Treasury](https://whale-alert.io/transaction/tron/d340e8d4e4f555e9626efd9175e13053f9182531175546bb3c79d85078cdb9da) sent 474,308,844.108231 USDT to an intermediary. At [02:18:33](https://api.trongrid.io/v1/transactions/af8a046b08400038372954ea6a30046d1efbf3eff9c37629eb2432b2992d57ea/events), that address sent the same amount to a [wallet labelled Bitfinex](https://whale-alert.io/transaction/tron/af8a046b08400038372954ea6a30046d1efbf3eff9c37629eb2432b2992d57ea). Adding the two transfers would count the same sum twice.

The difference from the burn total was just 0.150001 USDT. The timing and amount suggest a connection. Neither transfer identifies the Benson judgment as its purpose. As of 20 December, the [public evidence reviewed](https://cryptoslate.com/tether-destroys-474-million-in-iran-linked-usdt-after-us-court-authorizes-liquidation/) did not establish fresh issuance, a completed sale or payment to judgment creditors.

### What happened to the earlier 344 million?

[Tether reported in September](https://tether.io/news/tether-has-supported-nearly-550-million-in-iran-linked-usdt-freezes-as-u-s-expands-sanctions-campaign/) that two addresses had been frozen in April and four more in July. Their respective shares of the December burn were 344.21 million and 130.10 million USDT. The first figure, covered in [Ditoman’s earlier report](iran-crypto-sanctions-pressure.en.html), is already in the total. Adding it again would overstate the loss.

## I hold the key. What can Tether still do?

Imagine keeping 1,000 USDT in a personal wallet. The device holding your key is switched off overnight. Tomorrow you can still use that key to sign a payment. Will the tokens move?

A signature shows you can authorise a request from the address. [Tether’s smart contract](https://tronscan.org/contract/TR7NHqjeKQxGTCi8q8ZY4pL8otSzgjLj6t/code), the program that keeps track of balances, separately checks whether it permits the transfer. The wallet displays what the network records. [Ditoman’s guide to wallets](lesson13.en.html) explains what the device actually holds.

### Three possible outcomes for the same 1,000 USDT

After a freeze, the balance may still appear on screen. The contract rejects outgoing transfers from that address. An administrator can restore the ability to transfer by lifting the restriction.

To burn the balance on TRON, the contract administrator can call destroyBlackFunds on an address already on the blocklist. Its balance falls to zero and the contract’s total supply drops by the same amount. A record called DestroyedBlackFunds remains in the transaction history. See [Deloitte’s technical study on page 65](https://www.fsa.go.jp/policy/bgin/ResearchPaper_dtc_en.pdf#page=65).

In a routine redemption, an eligible customer returns tokens to the issuer to receive conventional currency under [Tether’s terms](https://tether.to/en/legal/). A burn alone provides no receipt for that payment. The 1,000 USDT example is hypothetical.

### Why build that power into a token?

[Tether](https://tether.io/news/tether-has-supported-nearly-550-million-in-iran-linked-usdt-freezes-as-u-s-expands-sanctions-campaign/) uses the controls to cooperate with law enforcement and restrict suspected illicit transfers. [Its terms](https://tether.to/en/legal/) also reserve discretion to freeze tokens in certain circumstances. The power to stop the proceeds of fraud from moving raises the cost of misidentifying an owner.

[Tether says](https://tether.to/en/how-it-works/) it holds reserves against tokens in circulation. They include cash, cash equivalents and other assets. A change to a TRON balance tells us nothing conclusive about the disposal of those assets. [Explore the reserves behind a digital dollar](lesson11.en.html).

## Why did a court in New York have a say?

@@FIG editorial/tether-iran-474m-2026/foley-square-2019.jpg|Thurgood Marshall U.S. Courthouse, New York, 13 February 2019. Archive photo by Carol M. Highsmith, Library of Congress, public domain.

The plaintiffs in Benson v. Islamic Republic of Iran already held final judgments from a federal court in Washington, DC. They went to New York to collect from blocked assets. The [20 October judgment](https://cases.justia.com/federal/district-courts/new-york/nysdce/1%3A2026cv02327/660304/114/0.pdf) put compensatory damages and prejudgment interest at about $10.48 billion. That figure set the ceiling for enforcement. The six addresses held about 474.3 million USDT.

### What about central bank immunity?

US law generally protects [foreign state property in the United States](https://www.law.cornell.edu/uscode/text/28/1609) from attachment and execution. It gives [central bank assets held for the bank’s own account](https://www.law.cornell.edu/uscode/text/28/1611) special protection. The judge relied on [section 201(a) of the Terrorism Risk Insurance Act](https://www.law.cornell.edu/uscode/text/28/1610). Under specified conditions, it makes qualifying blocked assets available to satisfy compensatory awards arising from acts of terrorism.

To explain the New York connection, counsel pointed to Tether’s business with Cantor Fitzgerald, a custodian of some of its reserves. This was [the plaintiffs’ jurisdictional argument](https://img1.wsimg.com/blobby/go/c2d4e9f7-438d-48be-b062-0d27b9eddc07/downloads/8a6c2f3a-d3cd-4f49-977a-c52ad5af32fa/Benson%20et%20al.%20v.%20Islamic%20Republic%20of%20Iran%20et%20a.pdf?ver=1792700729596#page=31) in a particular dispute. It establishes no general power over wallets worldwide.

### What did the plaintiffs ask for? What did the judge allow?

In [part D of their request for relief](https://img1.wsimg.com/blobby/go/c2d4e9f7-438d-48be-b062-0d27b9eddc07/downloads/8a6c2f3a-d3cd-4f49-977a-c52ad5af32fa/Benson%20et%20al.%20v.%20Islamic%20Republic%20of%20Iran%20et%20a.pdf?ver=1792700729596#page=53), the plaintiffs sought a remedy that included burning and reminting. Judge Margaret Garnett’s [20 October default judgment](https://cases.justia.com/federal/district-courts/new-york/nysdce/1%3A2026cv02327/660304/114/0.pdf) extinguished the defendants’ legal interest in the assets it covered. Her [23 November order](https://cases.justia.com/federal/district-courts/new-york/nysdce/1%3A2026cv02327/660304/117/0.pdf) authorised the US Marshals Service to liquidate the USDT. That single page left the technical method unspecified.

## Can a wallet read a summons?

In its [8 July order, docket entry 68](https://dockets.justia.com/docket/new-york/nysdce/1%3A2026cv02327/660304), the court authorised a special token or a tracking link sent to each defendant’s wallet address. It pointed to [documents hosted by the plaintiffs’ lawyers](https://order26cv2327.com/). The court deemed service effective on the date of sending.

Compare the address on the [first summons](https://img1.wsimg.com/blobby/go/c2d4e9f7-438d-48be-b062-0d27b9eddc07/downloads/96b6cbea-066e-4c8d-a11a-63adcd4c84e4/%5B87%5D%202026.07.17%20-%20John%20Doe%20_1%20Summons.pdf?ver=1792700729596) with the fifth row of the chart. The [judgment](https://cases.justia.com/federal/district-courts/new-york/nysdce/1%3A2026cv02327/660304/114/0.pdf) records service on 19 July. The defendants neither appeared nor responded. The judge found the evidence satisfactory. [Section 1608(e)](https://www.law.cornell.edu/uscode/text/28/1608) requires sufficient evidence even on default.

In a [September filing](https://img1.wsimg.com/blobby/go/c2d4e9f7-438d-48be-b062-0d27b9eddc07/downloads/ba9b3a20-d799-4918-bc6f-51446139b62a/Benson%20et%20al.%20v.%20Islamic%20Republic%20of%20Iran%20%E2%80%93%20Me.pdf?ver=1792700729668#page=11), counsel said they had included Persian translations. They cited attempted transfers from two wallets in May, following an earlier notice, as evidence of awareness. Those attempts tell us little about who read the papers served in July.

### Why did notice fail in a related case?

On 30 November, another group of creditors pursuing the two April addresses encountered a problem with notice. They had gone directly to diplomatic service on Iran without first attempting mail requiring a signed receipt. The court [denied their request for certification](https://cases.justia.com/federal/district-courts/new-york/nysdce/1%3A2022cv03100/578332/37/0.pdf) and left the door open to refile.

Benson concerned notice to wallet owners treated as an instrumentality. The second proceeding concerned service on the state itself. [Different rules apply](https://www.law.cornell.edu/uscode/text/28/1608). The second decision left the first judgment intact.

### What if an error comes to light later?

[Federal Rule of Civil Procedure 60](https://www.law.cornell.edu/rules/frcp/rule_60) allows a party to seek relief in defined circumstances, including a void judgment or newly discovered evidence that meets the rule’s conditions. Some grounds carry a one-year limit. Filing the motion does not itself suspend enforcement. The outcome of any challenge in this case cannot be predicted.

## What would show where the money went?

In an [Idaho seizure warrant](https://www.justice.gov/opa/media/1477281/dl?inline=#page=4) dated 5 September 2025, the judge specified the method. Tether was to burn about 1.86 million USDT and reissue equivalent value to a wallet controlled by law enforcement. Compare Attachment A to that warrant with the [New York order](https://cases.justia.com/federal/district-courts/new-york/nysdce/1%3A2026cv02327/660304/117/0.pdf).

Another document illustrates the next step. In an [Ohio federal complaint](https://www.justice.gov/usao-ndoh/media/1391461/dl#page=4), US authorities reported that Tether burned several balances and reissued sums including 3,290,000 and 577,578 USDT to a government-controlled wallet in November 2024. That filing describes execution. A payout to victims would require separate evidence.

### Ditoman’s view on a fair hearing

A creditor with a final judgment has a legitimate interest in collecting it. The owner of an asset should have a meaningful chance to examine the evidence linking them to it and respond before an independent tribunal while the transfer of value can still be stopped. The stakes are particularly high when one country’s court rules on assets attributed to another country’s central bank.

Three practical questions could frame a discussion between legal systems. Who checks that notice actually reached its intended recipient? Where and within what time can a third party claim a share of the funds? If a mistake is proved after enforcement, who is responsible for making good the loss and where will the money come from?

### A test for the next headline

Review the difference between an internal exchange entry and an on-chain withdrawal in [Ditoman’s exchange atlas](iran-crypto-exchanges-atlas-2026.en.html). Now open the [second transfer](https://whale-alert.io/transaction/tron/af8a046b08400038372954ea6a30046d1efbf3eff9c37629eb2432b2992d57ea). Can you see the name of the final account holder or just an exchange label? For a longer read, try our [summary of Blockchain and the Law](book-blockchain-and-the-law.en.html).

We know to the second when the last balance disappeared. Naming the final recipient still requires an enforcement report or a receipt showing who received the proceeds.

### Verification and photo credits

[Transaction reporting](https://cryptowatchdesk.com/news/tether-destroyed-474-million-usdt-six-iran-central-bank-tron-wallets-reissued-bitfinex-benson-marshals-order) · [Further coverage](https://cryptoslate.com/tether-destroys-474-million-in-iran-linked-usdt-after-us-court-authorizes-liquidation/) · [Court directory](https://www.nysd.uscourts.gov/hon-margaret-m-garnett) · [Courtroom](https://tile.loc.gov/storage-services/service/pnp/highsm/55400/55451v.jpg) · [Exterior](https://tile.loc.gov/storage-services/service/pnp/highsm/55400/55469v.jpg) · [Photo rights](https://www.loc.gov/rr/print/res/482_high.html)
