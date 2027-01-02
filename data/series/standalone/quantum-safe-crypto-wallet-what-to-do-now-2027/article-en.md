## At a glance

Your crypto wallet needs nothing urgent from you today. That is the short answer, and it is best given before any news about quantum computers.

On 30 December Vitalik Buterin explained that Ethereum wallets would be able to take a new key in a single transaction, with no change of address. The same day Zcash said that the shield for its private payments was being prepared for mid-January. Both are good news. But on the main networks of Ethereum and Bitcoin there is still no button for it.

This guide makes three things clear: what is ready, what is not, and six jobs you can do tonight.

## 1. Where things stood on 1 January 2027

| Network | What is ready? | When? | Your job today |
|---|---|---|---|
| Bitcoin | Several proposals, all drafts | No date set | Do not reuse an address |
| Ethereum | Changing the key, on a test network only | Planned for the end of the first quarter or the start of the second, 2027 | Wait, and keep the wallet up to date |
| Zcash | Resistant signatures for transparent addresses, since 17 December | Private part: aiming for mid-January | Read the guide for your own wallet |

Dates here are plans, not promises. In December alone the order of Ethereum's upgrades changed once.

## 2. Where exactly is the danger?

A public key is like an account number, and a private key is like your signature. Today's computers cannot work out the signature from the number. A large enough quantum computer could, on paper. No such machine has been built, and by late December no attack of this kind had been recorded.

The more exposed address is one whose public key has already appeared on the chain, for instance one you have spent from once and that still holds money. Glassnode estimates that about 30 percent of all bitcoin is in that position.

We have written about the danger itself before: [can quantum computers break Bitcoin?](bitcoin-quantum-computing-threat.en.html) Here we go straight to the practical side.

## 3. Ethereum: one transaction, two signatures

Under the plan, your first transaction after the upgrade carries two signatures, one from the old key and one from the new. The wallet does this behind the scenes. From then on the old key is switched off, and the address and the holdings stay where they were.

Three small sentences did not make the headlines:

- The old key is switched off on that network only. If the same address holds money on several networks, each has to be changed separately.
- Permissions you signed earlier for apps may stay alive. A separate proposal deals with them, and it is one step behind.
- There is no way back. Lose the new key and the account is gone.

The new signature is also heavier: 6,772 bytes instead of 65, or about a hundred times as much. That is why its designers are still working on size and fees.

## 4. Zcash: a step ahead, half a step to go

Transparent Zcash addresses have had resistant signatures since 17 December. The next step covers the private part. It is called Hinoki and aims for mid-January. Security reviews began on 28 December, and the block at which it starts has not been announced. Money in the newest pool, Ironwood, does not have to be moved, but owners of hardware wallets will need to perform a key switch on the device. Our [full report on the Zcash shield](zcash-post-quantum-upgrade.en.html) has the background.

## 5. What does "quantum-ready" on the box mean?

The Trezor Safe 7 is sold under that phrase. The company's own guide says such a device does not protect your assets from quantum computers today, because the networks have to be upgraded first. What it means is that the device can recognise future updates and tell a real one from a fake.

So if your present wallet works well and still receives updates, the label alone is no reason to buy. In [lesson 31](lesson31.en.html) we explain which kind of wallet suits whom.

## 6. Six jobs for tonight

- List your addresses: on which networks does each of them hold money?
- Use a fresh address for each new payment you receive. Most Bitcoin wallets do this by themselves.
- Look at old permissions and cancel those you no longer need; [lesson 34](lesson34.en.html) shows how, step by step.
- Find the backup of your recovery phrase and make sure it can be read. Keep it on paper or metal, not on a phone.
- Update the wallet only from the maker's official address.
- Read the news on the network's own blog, not in a group message.

None of them takes more than ten minutes, and all of them are useful even without quantum computers.

## 7. If your coins are on an exchange

In that case the key is not in your hands, so changing it is not your job either. It is the exchange's. Your part is two questions for its official support: what is your plan for the new signatures, and when the network upgrades, for how many hours will deposits and withdrawals be closed?

An exchange with a clear answer has probably begun the work. An exchange that asks you to send your money to another address "for the upgrade" is not an exchange.

## 8. The trap that arrives before the computer

Whenever news this technical becomes popular, the fraudster gets to work before the engineer. The text of the message can be guessed already: "Your wallet is at quantum risk. Enter your 12 words to upgrade."

No genuine team asks for your recovery phrase on a website, in a message or by telephone. Not today, and not on the day the keys really change.

This article is for learning. It is not a suggestion to buy or sell any cryptocurrency or device.

A large quantum computer is still in the laboratory. That message may be on your phone tomorrow.

## Sources

- [The Block: Buterin explains the change of keys, 30 December 2026](https://www.theblock.co/news/ecosystems/2026-12-30-all-done-behind-the-scenes-vitalik-buterin-details-ethereums-planned-switch-to-quantum-safe-wallets-458064)
- [CoinLaw: details of EIP-8141, signature size and limits](https://coinlaw.io/vitalik-buterin-ethereum-quantum-safe-wallet/)
- [BlockchainReporter: the Hinoki plan and its security reviews](https://blockchainreporter.net/zcash-hinoki-post-quantum-audits-mid-january/)
- [Invezz: Zcash's resistant transparent addresses since 17 December](https://invezz.com/news/2026/12/31/zcash-targets-january-2027-for-post-quantum-private-payments/)
- [COINTURK: the key switch for older Zcash notes](https://en.coin-turk.com/zcash-team-proposes-hinoki-upgrade-for-quantum-resistant-privacy-proofs/)
- [BTC Prague: where Bitcoin's proposals stand, December 2026](https://btcprague.com/bitcoin-quantum-computing/)
- [Coin Gabbar: Glassnode's estimate of exposed keys](https://www.coingabbar.com/en/crypto-quantum-readiness-after-ai-elliptic-curve-scare)
- [Trezor: what quantum-ready means](https://trezor.io/guides/trezor-devices/trezor-fundamentals/what-does-quantum-ready-mean)
