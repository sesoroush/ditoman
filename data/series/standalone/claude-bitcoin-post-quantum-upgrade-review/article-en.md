# Claude's 17-chapter review of Bitcoin's quantum shield: what held, and where the gaps are

On Tuesday 22 December 2026 Anthropic placed 222 cryptography research notes on GitHub with no announcement, each one signed "By Claude". Note 11 is a 17-chapter review of the design that ten Bitcoin developers wrote for the day a quantum computer threatens the network's signatures. The result in one sentence: the mathematics of the backup shield holds, but the road to it runs through wallets, contracts and fees, and that is where the gaps are.

The story travelled on social media under one headline: Claude says cracking a Bitcoin wallet under the proposed upgrade would be about as hard as brute force. The headline is not wrong, but it covers one chapter of seventeen. The other sixteen are about work that is not finished.

Ditoman read the note itself in the [original repository](https://github.com/anthropics/crypto-notes/tree/main/notes/000011-bitcoin-upgrade) and checked its figures against the chapters, the developers' design and specialist press reports. This report does three things: it fact-checks the news number by number, explains the design in plain language, and sets out what the episode means for cybersecurity and for the crypto market.

## 1. The news at a glance

- **What was published:** the public repository [anthropics/crypto-notes](https://github.com/anthropics/crypto-notes), holding 222 numbered notes on cryptography. Its first commit, dated 22 December 2026, is authored under the name Claude. The repository presents its contents as unpolished working notes, offered as they are.
- **Note 11:** a 17-chapter review of the [7 December design](https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338) that Antoine Poinsot posted on the Delving Bitcoin forum on behalf of nine colleagues.
- **The positive finding:** a proof that forging a backup (SHRINCS) signature, with ideal hash functions, is in the note's words "nearly as hard as brute force", even for an attacker content with any one of about a hundred million keys.
- **The critical findings:** a shared payment channel can freeze money, a wallet can sidestep the rule meant to force a backup, the backup key can spend from the first day, and three shortcuts in signing devices open the way to forgery.
- **The cost:** a block holds about 4,728 payments today. With the large backup signature that falls to 321.
- **Status:** none of these designs is active on the Bitcoin network and none has an activation date.
- **The market:** [CoinDesk](https://www.coindesk.com/tech/2026/12/23/anthropic-s-claude-flags-gaps-in-bitcoin-s-plan-to-guard-against-quantum-computers) reported that bitcoin rose above $48,000 that Tuesday.

## 2. Why Bitcoin is thinking about new cryptography

Every bitcoin is spent with a digital signature. Today's signature rests on elliptic-curve mathematics: a public key is easy to make from a private key, and for ordinary computers there is no way back.

A large quantum computer could open that way back. No such machine exists yet, and Ditoman's earlier report, [Can quantum computing break Bitcoin?](bitcoin-quantum-computing-threat.en.html), explains the distance between today and that day. But a network that holds hundreds of billions of dollars of people's savings cannot wait until the last day, because changing the locks of a global network takes years.

December 2026 moved this debate from universities to the market. The sequence was:

| Date | Event |
|---|---|
| 2 and 3 December | An official United States advisory urged a faster move to post-quantum cryptography. [Crypto Briefing](https://cryptobriefing.com/bitcoin-slides-nsa-quantum-warning/) reported that agencies saw no immediate, widespread threat, yet crypto markets fell sharply |
| 7 December | Ten Bitcoin developers published a design for a new kind of output |
| 8 December | Anthropic [barred](https://qz.com/anthropic-claude-ban-break-encryption-usage-policy-120826) the use of Claude to develop new ways of breaking widely used cryptography |
| 17 December | Pieter Wuille published a revised version, named [Waystone](https://postquantum.com/security-pqc/bitcoin-waystone-post-quantum-proposal/) |
| 19 December | James O'Beirne posted a rival design, [Hashstone](https://www.blockhead.co/2026/12/21/bitcoin-developers-split-over-hashstone-and-waystone/) |
| 22 December | Claude's notes appeared |

So the review arrived fifteen days after the first design and five days after its revision. That speed is part of the news, and section 13 returns to it.

## 3. The 7 December design in plain language

Picture a house with two doors.

**The everyday door** opens with a key of the same elliptic-curve kind, but on a larger curve called P-521. Its signature is small and cheap. The design calls this door an ECC leaf.

**The emergency door** opens with SHRINCS, a signature whose security depends only on the SHA-256 hash function. Bitcoin mining has run on that function since the first day, and unlike elliptic curves it has no known quantum shortcut. The design calls this door a PQC leaf.

The central idea is simple. If elliptic curves ever come under threat, the network closes every everyday door with one update. Nobody loses their coins, because everybody has an emergency door. The authors call this disabling without confiscation.

To make wallets take the emergency door seriously, the first design also had a Tripwire: a public P-521 key whose private key nobody holds. If anyone ever spends from it, the curve must have been broken, and the everyday doors close automatically.

The trouble with the emergency door is its size:

| Signature | Size | Against today |
|---|---|---|
| Schnorr today (Taproot) | 64 bytes | 1× |
| P-521 | about 130 bytes | 2× |
| SHRINCS, stateful, at its smallest | 548 bytes | 8.6× |
| SHRINCS, stateless | 5,777 bytes | 90× |

Stateful means the signing device must keep a count of its signatures. One miscount, for example after restoring a wallet from an old copy, lets others forge. Stateless needs no count but is about ten times larger. The note expects most backups to be stateless, because that is safer.

SHRINCS was proposed by Jonas Nick and Mikhail Kudinov at [Blockstream Research](https://blog.blockstream.com/shrincs-324-byte-stateful-post-quantum-signatures-with-static-backups/), and a working group is writing its specification in the [SHRINCS repository](https://github.com/SHRINCS/shrincs-bip).

## 4. What held: the brute-force result explained

This is the part that made the headline. [Chapter 12 of the note](https://github.com/anthropics/crypto-notes/blob/main/notes/000011-bitcoin-upgrade/12-security.md) asks one precise question.

Bitcoin has about 162 million unspent outputs, close to 2 to the power 27 keys. A thief does not need one particular person's key; any of them will do. Is attacking "any one of all" 134 million times easier than attacking a single key?

The proof's answer is no. In SHRINCS every hash is mixed with that key's own public seed and a label for its position. An attacker must therefore pick a target before each guess, and each guess counts against one key only.

| | Classical attack | Quantum attack |
|---|---|---|
| Proved bound, for forging under any of 2^27 keys | 2^127 hash queries | 2^61.7 |
| Brute force against one key | 2^127 | about 2^64 |

The number 2^127 is about 1.7 times 10 to the power 38. A machine computing a trillion hashes a second would need about 5.4 times 10 to the power 18 years, close to 390 million times the age of the universe (Ditoman's calculation, to give a sense of scale).

Two things separate this from a bare claim. First, the main theorems are machine-checked with [Lean](https://lean-lang.org/), meaning a computer has verified each step of the proof. Second, the note also proves a conjecture that the designers of the SPHINCS+ family made in 2019 and on which the earlier security analysis of SHRINCS relied.

Three qualifications belong beside the headline:

- **An ideal model:** the proof treats the hash function as a perfect random function. The note's own [soundness list](https://github.com/anthropics/crypto-notes/blob/main/notes/000011-bitcoin-upgrade/SOUNDNESS.md) says the main limit is the step from an ideal function to the real SHA-256, and that these figures show how far a proof reaches, not what an attack costs.
- **The subject of the proof:** it concerns the backup signature of a proposed design, not today's wallets. The phrase "cracking a Bitcoin wallet" in headlines is loose.
- **The seed phrase:** a key is no stronger than the phrase it comes from. With 2^27 wallets, 24-word phrases leave the table above unchanged; 12-word phrases lower the bounds to 2^101 and 2^49.5.

## 5. The first gap: a contract that freezes when one door closes

For a single owner, closing the everyday door only raises the fee. For two people who share money it is different.

Alice and Bob open a payment channel, like those of the Lightning network. Each can leave alone, because the other has signed an exit transaction in advance. But a signature is valid for one door only.

If Bob signed only for the everyday door and that door is closed, Alice's way out closes with it. The emergency door needs a fresh signature, and Bob can refuse. The money stays frozen until Bob agrees.

In some contracts nobody is left to agree. The note gives the example of bridges whose signers delete their keys after the initial signing; there, disabling could freeze deposits for good.

The proposed remedy is a one-line rule that the note names the cover condition: whatever a party relies on doing through the everyday door, it must also be able to do through the emergency door, alone, and without opening a new way for others to spend. [Chapter 9](https://github.com/anthropics/crypto-notes/blob/main/notes/000011-bitcoin-upgrade/09-channel.md) builds a sample channel that meets it.

For large groups the problem is still open. With SHRINCS a group cannot sign as one shared key as it can today, and every signer adds weight to the transaction.

## 6. The second gap: a wallet that sidesteps the rule, and a backup that is open from day one

**The way round.** The Tripwire was meant to push wallets into building a real emergency door. The note, crediting an idea of Luke Childs, shows a cheaper path: a wallet puts a combined key in the permanent leaf and deliberately publishes the secret of its SHRINCS part. The elliptic-curve key alone then goes on spending, even after disabling.

For a wallet maker this is less work than a real backup, and after disabling it costs a sixth as much to spend as a stateless one. The network cannot forbid it either, because nodes cannot tell a published secret from a leaked one. The economic incentive points toward less security.

This part is partly overtaken by events: the 17 December revision (Waystone) dropped the Tripwire. But according to a [reader's map of the note on Delving Bitcoin](https://delvingbitcoin.org/t/anthropics-note-on-the-december-7-design-a-readers-map-with-measured-block-space-data/3972), the remaining chapters apply to any output that has an everyday door and a SHRINCS backup.

**The open backup.** No rule keeps the emergency door shut until the day of danger. Suppose a hardware wallet checks only the everyday door. A compromised computer can put its own key in the backup and take the coins whenever it likes. Until then every payment works and nothing looks wrong.

[Chapter 4](https://github.com/anthropics/crypto-notes/blob/main/notes/000011-bitcoin-upgrade/04-backup.md) gives wallets four rules: derive the backup key from the wallet's seed in one fixed way (preferably from a 24-word phrase), close its stateful mode with a public constant, salt each backup leaf with a secret value so that spends cannot be linked, and have every device rebuild and check the whole tree itself.

## 7. The third gap: three pitfalls for signing devices

A security proof assumes a signer that makes its own key in one fixed way and signs honestly. A real device takes shortcuts for speed. [Chapter 13](https://github.com/anthropics/crypto-notes/blob/main/notes/000011-bitcoin-upgrade/13-signing-devices.md) demonstrates three pitfalls against the author's own code and the SHRINCS reference code, and stresses that none is an attack on the scheme itself.

**One seed phrase, two wallets.** A stateless signature takes 1.7 million hashes, or 4 to 8 seconds on the small chip of a hardware wallet. The specification therefore suggests a shortcut called pruning, designed by [conduition](https://conduition.io/cryptography/hypertree-pruning/), who also warned of its danger. The note measures that warning. If one seed phrase is used in a hardware wallet that prunes and a software wallet that does not, then after 20 stateless signatures from each there is an even chance that a one-time key has signed twice. From that moment the median cost of a forgery falls from 2^127 to 2^29 hashes, about 537 million, which is within reach of an ordinary computer. The repair is simple and is also conduition's: hash a description of the pruning into the key's seed.

**A device that makes half a key.** If a security module builds only the stateless half, its host computer must complete the rest. A compromised host can put the root of its own tree there and then sign without the device.

**A device that leaks its seed.** A tampered device needs no internet connection to steal. It can hide the seed, encrypted, inside a valid signature and let the owner publish it on the chain.

The note also supplies a tool against this class of error: [156 test vectors](https://github.com/anthropics/crypto-notes/blob/main/notes/000011-bitcoin-upgrade/14-testing.md) for anyone porting the SHRINCS verifier to another language. The author wrote 34 faulty verifiers; the inputs of the official tests caught 11 and these vectors caught all 34. This matters because every Bitcoin node must accept exactly the same signatures. One missing check in one implementation could split the chain.

## 8. The cost of security: block space, fees and checking time

A larger signature means fewer payments per block. [Chapter 8](https://github.com/anthropics/crypto-notes/blob/main/notes/000011-bitcoin-upgrade/08-block-space.md) gives these figures for an ordinary payment with two inputs and two outputs. The last two columns are Ditoman's calculation, with 144 blocks a day and a [world population of about 8.3 billion](https://population.un.org/wpp/):

| Inputs signed with | Payments per block | Payments per day | Per person: one turn every |
|---|---|---|---|
| Taproot, today | 4,728 | 680,832 | 33 years |
| P-521 | 3,361 | 483,984 | 47 years |
| P-521 plus today's curve | 2,890 | 416,160 | 55 years |
| SHRINCS, stateful, smallest | 2,010 | 289,440 | 79 years |
| SHRINCS, stateless | 321 | 46,224 | 492 years |

The per-person column shows that Bitcoin's base layer is not built, even today, for the daily payments of everyone on Earth, and leans on second layers such as Lightning. That is why the payment-channel gap in section 5 is not a technical footnote; it is central.

More figures from the same chapter:

- **Fees:** a stateless input weighs 15 times as much as a P-521 one. A coin that cost 100 satoshis to spend would cost 1,500.
- **Moving in:** moving a million single-key outputs into the new format takes 70 to 230 blocks, about 12 to 38 hours of full blocks.
- **One signature for many inputs:** if the rules let one signature cover all of one owner's inputs, a 20-input backup spend becomes about 90% smaller.
- **Only one chance:** a later update cannot make an already-created leaf cheaper. Such a saving must be in the first rules, or coins that sit untouched for years will pay the full price.

Real data gives the same picture. The author of the reader's map on Delving Bitcoin re-weighed one block in ten from 2026 (4,997 blocks): with P-521 about 79% of today's payments still fit, and with stateless SHRINCS 8%. The post counts about 13 million single-key addresses with exposed public keys, whose move would need at least 910 to 2,990 blocks, between 6 and 21 days of full blocks. The same post says its draft was written with Claude's help and that it has not independently checked the note's proofs.

**Checking time.** No SHRINCS signature fits today's 520-byte limit on script items. If that limit is simply raised, a hostile script can make every node do ten times as much hashing. In the test of [chapter 6](https://github.com/anthropics/crypto-notes/blob/main/notes/000011-bitcoin-upgrade/06-validation.md) the worst block went from 3.1 seconds to 33 seconds, on one processor core. The note says a short rule prevents this.

## 9. SHRINCS or FAEST, and a note on Zcash

The note also weighs an alternative: [FAEST](https://faest.info/), a signature built on the AES cipher. With its fast parameters FAEST is somewhat smaller than stateless SHRINCS and signs about 100 times faster, but verifies two to three times slower. The note's conclusion: for a key that signs rarely, such as a backup key, hash-based signatures are the better fit.

Note 12 in the same repository is about [Zcash](https://github.com/anthropics/crypto-notes/tree/main/notes/000012-pq-zcash) and opens by praising the cryptography of that network's shielded payments. It states that it is not a proposal for Zcash and uses it only as a testing ground. Its result is sobering too: the final proof in Zcash's current plan is about 17.7 kilobytes, against 60 to 84 kilobytes in the experimental post-quantum versions. More security, again, needs more space.

## 10. The companies and names behind the story

| Name | Role in this story |
|---|---|
| Anthropic | Maker of Claude and publisher of the repository. A United States public benefit corporation that [has traded on Nasdaq as ANT since 19 November 2026](https://www.aljazeera.com/economy/2026/11/19/anthropic-starts-trading-in-the-us-after-blockbuster-ipo) |
| Ten Bitcoin developers | Authors of the 7 December design. Antoine Poinsot posted it; Pieter Wuille is one of its authors and published the Waystone revision |
| Blockstream Research | Origin of SHRINCS: Jonas Nick and Mikhail Kudinov |
| SHRINCS working group | Authors of the specification, among them conduition, who gave both the pruning warning and its repair |
| James O'Beirne | Author of the rival design, Hashstone |
| Cloudflare Research | Its vole-mole project; one of the two FAEST pitfalls builds on a finding from it |
| Delving Bitcoin | The technical forum where this whole debate runs, openly and in writing |
| Bitcoin Magazine and CoinDesk | Specialist media that covered the story in detail |

Two points about Anthropic are needed. First, [Bitcoin Magazine](https://bitcoinmagazine.com/news/anthropics-claude-publishes-notes) wrote that the company's main account had posted nothing about the release by Tuesday afternoon; there was no statement and no launch. Second, the release came two weeks after the 8 December ban. That policy bars building new ways to break cryptography, but Quartz reports that finding bugs in cryptographic code and fixing weaknesses remain allowed. The notes stand on that side of the line: proofs, test vectors and review.

## 11. What the market did: an observation, not a forecast

Crypto markets had been under pressure from quantum fears since early December. CoinDesk reported that bitcoin passed $48,000 on Tuesday 22 December. [Crypto Times](https://www.cryptotimes.io/2026/12/23/bitcoin-price-hits-49k-after-claude-quantum-notes-10b-expiry-next/) put the peak at $49,270 and Wednesday morning's price, citing CoinGecko, at $47,165. Zcash rose faster. [Unchained](https://unchainedcrypto.com/zcash-tops-840-as-bitcoin-and-crypto-rally-after-anthropic-posts-cryptography-notes/) wrote that more than half of the jump had been given back by Wednesday morning.

There is a lesson in that behaviour: nothing had changed on the network. No upgrade was activated and no date was announced. The market reacted to a research text, half of which is a list of work still to do. This section is an observation and is not advice to buy or sell.

## 12. What is still unknown

- The notes are, in the repository's own words, unpolished, and they have not been peer reviewed. Independent expert review is still to come.
- The proofs concern ideal models. The note itself says no theorem concerns code, and that its sample programs are written for experiments, not for real use.
- The reviewed design had changed five days before the note appeared, and two rival designs are now on the table.
- Neither has an activation date. Any change to Bitcoin needs broad agreement among developers, miners and users.
- Nobody knows when a dangerous quantum computer will be built.

## 13. The future: five consequences for cybersecurity and the crypto market

This section is Ditoman's analysis, not news.

**One. Public review gets faster and deeper.** Fifteen days separated the design from a 17-chapter review with machine-checked proofs. Work of that kind usually takes several specialists months. The bottleneck moves from writing a review to verifying one, and machine-checked proof, which anyone can run again, is likely to become a normal expectation of any serious proposal.

**Two. The line between defence and attack grows sharper.** The same ability that writes a security proof can look for a way in. The 8 December policy and the 22 December notes are two sides of one decision: attack closed, defence open. Our estimate is that this boundary becomes the main debate of the AI and security industry in 2027.

**Three. Quantum migration is more engineering and coordination than mathematics.** The mathematics of the emergency door passed its test. Every gap was in a higher layer: the wallet, the signing device, the contract, the fee. The main work of the coming years falls to wallet makers, exchanges and second-layer networks.

**Four. Security has a price and someone must pay it.** It is a long way from 4,728 payments a block to 321. Today's choices about signature size will shape fees and capacity for years, and the note shows that some of those choices can be made only once, in the first rules.

**Five. This is not only Bitcoin's story.** Every network, bank and website that relies on elliptic curves has the same road ahead. [Ethereum](ethereum-vitalik-ai-quantum-security.en.html) and Zcash face their own versions of the question. Countries and companies that train post-quantum cryptographers and formal-verification engineers early will stand further ahead in the [quantum race](quantum-race.en.html).

## 14. For bitcoin holders: five practical points

- **Nothing needs doing today.** No upgrade is active and there is no deadline.
- **Watch for fraud.** Any message, site or app that asks for your seed phrase in order to "move to a quantum-safe wallet" is a scam.
- **A 24-word seed phrase gives more margin.** The note calculates this for the future design, but it is a good habit now as well.
- **Do not enter one seed phrase into several different wallets.** The pruning pitfall starts exactly there.
- **Do not reuse an address.** An address that has been spent from has its public key exposed.

These points are general security hygiene, not investment advice.

## 15. Frequently asked questions

**Did Claude hack Bitcoin?**

No. The note reviews a proposed design, and most of it consists of security proofs, suggested rules and testing tools. The pitfalls it demonstrates were run on the author's own experimental code and the reference code, not on the network.

**Is Bitcoin now quantum-resistant?**

No. Two rival designs are under discussion and neither is active.

**What is SHRINCS?**

A digital signature method that relies only on the SHA-256 hash function and is therefore regarded as resistant to quantum computers. Its price is a larger signature.

**Can these proofs be trusted?**

Some of them have been checked by computer with Lean, and anyone can rerun the check. But all of them concern ideal models, and none has yet had independent human review.

## 16. Ditoman's view

Three lessons can be drawn.

First, security is never one strong lock; it is a chain that runs from mathematics to the device to the user's habits. In this review the strongest link was the mathematics, and the weakest were the places where people and software meet. That holds for any business that handles people's money and data.

Second, a network with no chief executive is debating the most important change in its history in the open: design, criticism, revision and criticism again, all in writing and available to everyone. It is a good model for technical decisions in any organisation.

Third, this field is open to all. The repository, the proofs, the test vectors and the forum are free and public. An Iranian engineer or student can read them, run them and join the discussion today. Post-quantum cryptography and formal verification are among the skills the coming decade will need most.
