# Zcash's quantum shield: why crypto networks prepare for a computer that has not arrived

Picture a lock no thief can open today, while we know that one day a tool may be built that can. When do you change the lock? The **Zcash** network has chosen to start now: on 17 December 2026 it switched on new addresses with signatures designed to resist quantum computers, and it targets the next stage for January 2027.

We make no judgement about the coin's price or future. Our subject is a security technology that touches banking, email and digital signatures for all of us.

## At a glance

- 17 December: the NU8 upgrade activated on mainnet at block 3,685,000.

- A new signature scheme, Bonsai, for transparent addresses; using it is optional.

- About 71% of coins sit in transparent addresses and 26% in the private Ironwood pool.

- The Ironwood upgrade is targeted for January 2027 and has not yet happened.

## 1. What does a quantum computer threaten?

Ownership of a crypto asset is proved with a pair of keys: a private key only you hold and a public key others can see. Today's common signatures rest on a maths problem that ordinary computers practically cannot solve. Shor's algorithm shows that a large and stable enough quantum computer could work backwards from the public key to the private one. No such computer has been built and no one knows when it will be.

Moving a worldwide network still takes years. That is why on 2 December 2026 the US National Security Agency told operators of security systems to [speed up the move](https://x.com/ZcashLabs/status/2133409253671211169) to post-quantum cryptography.

## 2. What Zcash did

Zcash has two kinds of address: **transparent**, where balances and transfers show on a public ledger as in Bitcoin, and **shielded**, which hides details. NU8 gave the first kind the [Bonsai](https://www.kucoin.com/news/flash/zcash-maps-quantum-protection-paths-for-97-of-zec-supply) signature. It comes from the SPHINCS+ family, whose security rests on hash functions, and offers 160-bit post-quantum security.

Note that switching a feature on is different from using it. On the morning of activation, of about 12.1 million coins in the transparent pool [only 2.64 coins](https://www.theblock.co/news/ecosystems/2026-12-17-zcash-launches-quantum-resistant-transparent-addresses-ahead-of-planned-upgrade-for-shielded-transactions-455903) sat in the new addresses. Each holder has to move funds, and some wallets are still behind.

## 3. The next stage

The shielded side still relies on older cryptography. Developers plan to protect the Ironwood pool with a proof system called Hinoki in the NU9 upgrade, [targeted for January 2027](https://en.bloomingbit.io/feed/news/127613). If both routes work, reports say nearly 97% of supply will have a path to protection. Having a path is not the same as being protected: that depends on holders moving and on the upgrade succeeding.

Dates in open-source projects are targets, not firm promises. Before activation the code has to be reviewed and tested, and node operators have to install it. We will follow up after January.

## 4. Key numbers

| Measure | Figure | Source |
|---|---|---|
| Activation | 17 December 2026 | The Block |
| Share in transparent addresses | About 71% | CoinDesk |
| Share in the Ironwood pool | About 26% (4.4 million coins) | Bloomingbit |
| Coins in new addresses in the first hours | 2.64 | The Block |
| Zcash block time | 75 seconds | Wikipedia |

## 5. Bitcoin, Ethereum and the rest

Work and debate on quantum protection is also under way in [Bitcoin](bitcoin-quantum-computing-threat.en.html) and [Ethereum](ethereum-vitalik-ai-quantum-security.en.html). According to CoinDesk, Zcash is the first major proof-of-work network with post-quantum signatures on mainnet. Larger networks have more users, wallets and decision makers, so change comes more slowly.

Post-quantum signatures are not free either: hash-based signatures are much bigger and take more room in each block. Engineering means balancing security, speed and fees.

## 6. A quiet threat: "store now, open later"

For confidential data the quantum risk arrives before the computer does. Someone can record an encrypted message today and keep it until the right tool exists years later. For medical files, industrial secrets or contracts that must stay private for decades, the worry is real. Public blockchains are open and permanent too: what is written today can still be read tomorrow.

That is why the move has two parts: signatures, which stop forged transfer orders, and privacy, which has to be protected now against reading in the future. Zcash has started the first for transparent addresses and left the second to the next stage.

## 7. What it means for ordinary users

- No need to rush or panic; no computer with this power exists today.

- Nobody should ever ask for your wallet recovery phrase. "An upgrade" is a favourite excuse of scammers.

- Update wallet software only from its official address.

- Companies and banks can start listing where they use digital signatures.

## 8. The opportunity for Iran (Ditoman's view)

Post-quantum cryptography needs strong mathematics and careful programming, and Iranian universities have real strength in both. Its standards are public, and a student can implement and test them on an ordinary computer. The wider lesson: good security is built before the danger arrives.

## 9. A few terms

You will meet these words often in technology news in the coming years:

A **quantum computer** works with quantum bits and is far stronger for some problems, not for every task. A **hash function** turns data into a short fingerprint that is very hard to reverse. **Post-quantum** means a method that runs on today's computers and is designed to withstand quantum ones.

Main sources are linked in the text; see also [CoinDesk](https://www.coindesk.com/research/the-price-of-permanence-inside-zcash-s-plan-to-outlast-halvings-and-quantum-computers). This article is educational and is not investment advice. Last updated: 29 December 2026.
