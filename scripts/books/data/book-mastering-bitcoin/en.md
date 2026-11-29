## At a glance

| Item | Detail |
|---|---|
| Title | Mastering Bitcoin: Programming the Open Blockchain |
| Author | Andreas M. Antonopoulos; with David A. Harding in the third edition |
| Publisher | O'Reilly Media |
| Published | First edition December 2014; second edition 2017 |
| Latest edition | Third edition, late 2023, about 400 pages, 14 chapters |
| Access | The book's text is published on GitHub under an open Creative Commons licence |
| Subject | How bitcoin works inside, and how it stays secure |

**The idea in one line:** bitcoin is not magic; it is a handful of understandable ideas, keys, signatures, transactions, blocks and consensus, stacked so that strangers can trust one shared ledger without a middleman.

## What this book is, and why we picked it

Mastering Bitcoin is the best-known technical book on bitcoin. The publisher says its opening chapters are also written for non-technical readers, investors and executives, and the rest for developers and engineers.

The book is not about price. It is about what exactly happens when someone sends bitcoin: where a key comes from, what a transaction looks like, who confirms it and why the ledger cannot be tampered with.

The third edition was rewritten with David Harding and, according to the publisher, covers newer developments: Taproot, Tapscript, Schnorr signatures and the Lightning Network.

We picked it because understanding the mechanism is the best protection against hype and fraud. Here we go through the same ideas without code, using everyday examples.

## Ten lessons from under bitcoin's bonnet

> These ten lessons are Ditoman's teaching frame built on the third edition's chapter list, not quotations from the book. The analogies are ours.

### Lesson 1. Bitcoin is a network, not a company

Bitcoin has no head office, chief executive or main server. Thousands of computers around the world run the same software, and each keeps a copy of the ledger of transactions.

Think of a neighbourhood account book where, instead of one bookkeeper, every house holds a copy.

**The takeaway:** nobody "runs" bitcoin; there are rules, and every member checks them independently.

~ On Ditoman: [What is blockchain?](lesson01.html) and [Why bitcoin was created](lesson03.html)

### Lesson 2. The private key is ownership

At a bank, ownership means our name in the bank's books. In bitcoin, ownership means knowing one very large secret number: the private key.

From that key a public key is made, and from that an address. The address can be given to anyone, like an account number; but nobody can work back from the address to the private key.

**The takeaway:** whoever has the key has the money; and if the key is lost there is no "forgot my password".

~ On Ditoman: [Where is my money? From bank account to digital wallet](lesson13.html)

### Lesson 3. A wallet holds keys, not coins

A bitcoin wallet is more like a key ring than a purse. The coins sit on the shared ledger; the wallet only keeps the keys and signs with them.

The third edition gives a whole chapter to wallet recovery: a few plain words from which all the keys can be rebuilt.

**The takeaway:** those recovery words are the asset itself. They belong on paper in a safe place, not in a photo on a phone.

~ On Ditoman: [How not to lose your digital money](lesson17.html)

### Lesson 4. A transaction is like spending a banknote, not lowering a balance

Bitcoin has no "account balance" in the banking sense. Each transaction has inputs, earlier receipts not yet spent, and outputs.

It is like paying with a large banknote: the whole note is spent, part goes to the seller and the rest comes back to us as change.

**The takeaway:** that is why a wallet sometimes creates a fresh address for the change; it is design, not an error.

~ On Ditoman: [Address, network, fee: how a crypto transaction works](lesson16.html)

### Lesson 5. Every coin has a lock

Each transaction output is locked with a condition: "only someone who … may spend this". The simplest condition is a signature from the holder of one key. It can be more elaborate: two signatures out of three people, or spendable only after a set time.

Taproot, covered in the third edition, is a way to record such elaborate conditions more compactly and more privately.

**The takeaway:** bitcoin is not only "sending money"; it is money you can attach conditions to.

### Lesson 6. Digital signatures: proof without revealing the secret

A digital signature proves to the network that the sender holds the private key, without the key itself being seen. Any small change to the transaction makes the signature invalid.

The third edition also explains a newer kind of signature, Schnorr, which among other things lets several signers produce one joint signature.

**The takeaway:** bitcoin's security rests on mathematics, not on trust in an institution.

### Lesson 7. A fee is an auction for space in a block

Space in each block is limited. When many transactions are waiting, miners first take those that pay more fee for their size.

So the fee does not depend on the amount being sent; it depends on the transaction's data size and on how busy the network is.

**The takeaway:** if we are not in a hurry, we can send at a quieter time for a lower fee.

### Lesson 8. Nodes: check it yourself

A node is a computer that runs the bitcoin software and tests every transaction and every block against the rules. The book gives one chapter to Bitcoin Core, the reference software, and one to the peer-to-peer network.

Nodes pass news of transactions to their neighbours and throw away anything that breaks the rules.

**The takeaway:** on this network we need not take anyone's word; we can check for ourselves.

~ On Ditoman: [Who runs a blockchain?](lesson27.html)

### Lesson 9. Mining: agreement without a boss

If there is no boss, who says which transaction came first? Bitcoin's answer is mining. To build the next block, miners solve a costly computing puzzle; the winner adds the block to the chain and receives a reward.

Each block is tied to the one before. To change an old transaction, all the work done since would have to be redone.

**The takeaway:** cheating is not forbidden; it is made expensive. Security comes from cost.

~ On Ditoman: [What is the bitcoin halving, and why does it come every four years?](lesson30.html)

### Lesson 10. Security is on us; speed comes from the second layer

The last two chapters cover security and second-layer applications. With no bank involved, safekeeping is the user's own job: backups, keys kept offline, and assets spread across more than one place.

A second layer such as the Lightning Network is for small, fast payments: two parties keep score off the chain and only the final result is recorded on the blockchain.

**The takeaway:** more freedom brings more responsibility.

## Fourteen chapters, in plain language

| Third-edition chapters | The question they answer |
|---|---|
| 1 and 2. Introduction; How Bitcoin Works | What path does one payment take from start to finish? |
| 3. Bitcoin Core | What is the reference software and how is it run? |
| 4 and 5. Keys and Addresses; Wallet Recovery | How is ownership proved, and backed up? |
| 6 to 8. Transactions; Authorization and Authentication; Digital Signatures | Who may spend, and on what condition? |
| 9. Transaction Fees | Why are some transactions confirmed sooner? |
| 10 and 11. The Bitcoin Network; The Blockchain | How is data spread, and chained together? |
| 12. Mining and Consensus | How do strangers agree on one ledger? |
| 13 and 14. Bitcoin Security; Second-Layer Applications | How do we keep assets safe and pay faster? |

## Ditoman's view: what is in it for us?

> This section is Ditoman's analysis, not the authors' view.

The first benefit for an Iranian reader is safety. Someone who knows what a private key is and what a recovery phrase does will not readily type it into an unknown site, and understands the difference between "assets I hold" and "assets an exchange holds for me".

The second is skill. The book's text is open and free. For a programmer who wants to enter this field, reading it and running its examples on a test network is a learning path at no cost, and it is a skill the world market pays for.

The third is an engineer's way of seeing. Bitcoin is a good example of solving a hard problem by combining a few simple ideas. That habit of thought is useful in any technical work.

The book says nothing about buying or not buying anything, and neither do we. Understanding how something works is different from deciding about it.

## Critique and limits

- **Much of the book is technical:** the publisher itself recommends only the opening chapters for non-technical readers. The rest is written for developers and engineers and will tire a general reader

- **It says how, not whether:** the book explains the mechanism. The economic and social debates about bitcoin, such as price swings, the energy used by mining or regulation, are not its subject, and its lead author is a well-known advocate of bitcoin. To see both sides one has to read other sources as well

- **A fast-moving field:** the first and second editions are now technically behind. The third dates from late 2023 and has nothing that came after

- **Bitcoin only:** Ethereum and smart contracts are the subject of another book by the same author, not this one

- **Limits of this summary:** we worked from the publisher's description and the chapter list and have deliberately simplified the technical detail. Analogies such as the neighbourhood account book and the banknote are ours and, like any analogy, are not exact

## Who is it for?

- Developers and engineers who want to understand bitcoin at the level of code

- Anyone who holds digital assets and wants to know what keys and wallets really are

- Students and researchers who want an up-to-date, open technical reference

**Ditoman's conclusion:** this book turns bitcoin from a symbol on a chart into a system one can understand. Someone who understands keys, transactions and consensus behaves more safely and reads the news of this field more calmly.

**A closing question:** if your phone were lost today, do you know how you would get your digital assets back?
