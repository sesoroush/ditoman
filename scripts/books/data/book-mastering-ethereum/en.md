## At a glance

| Item | Detail |
|---|---|
| Title | Mastering Ethereum: Building Smart Contracts and DApps |
| First-edition authors | Andreas Antonopoulos, Bitcoin writer and teacher, and Gavin Wood, an Ethereum co-founder |
| Publisher | O'Reilly Media |
| First edition | 2018 |
| Latest edition | Second edition, October 2025, with Carlo Parisi, Alessandro Mazza and Niccolò Pozzolini alongside the two original authors |
| Level | Technical; for programmers and anyone who wants to understand the mechanics precisely |

**The idea in one line:** Ethereum is a shared world computer that no one owns; anyone can put a program on it, and that program runs according to its code, not according to anyone's wishes.

## What this book is, and why we picked it

Mastering Ethereum is the reference technical book on Ethereum, from the same author who wrote [Mastering Bitcoin](book-mastering-bitcoin.html). It starts from the basics, keys and wallets, and works up to smart contracts, tokens and security.

One important point: the first edition was written when Ethereum still ran on proof of work, that is, mining. In 2022 Ethereum moved to proof of stake in an event called the Merge. The second edition's preface itself says the first edition had aged for that reason.

The second edition, published in October 2025, has new chapters on network nodes, decentralised finance, consensus, scaling and zero-knowledge proofs. If you plan to read the book, choose the second edition.

We picked this book because understanding much of the crypto world, from tokens to stablecoins, starts with knowing what a smart contract is. Here we explain the technical content in plain words, without code.

## Ten lessons from the book

> These ten lessons are Ditoman's teaching frame built on the book's main topics, not quotations from it.

### Lesson 1. A world computer

Bitcoin was built for one job: moving money. Ethereum went a step further: a network that can run any program. Thousands of computers around the world run the same program and agree on the result.

**The takeaway:** think of Ethereum more as a shared operating system than as a currency.

~ On Ditoman: [Ethereum and smart contracts: a program that runs by itself](lesson28.html)

### Lesson 2. Two kinds of account

Ethereum has two kinds of account. One is an ordinary account that a person controls with a private key. The other is a contract account, which has no key; only its code decides what it does.

**The takeaway:** on Ethereum, both people and programs own accounts.

### Lesson 3. The key is ownership

The book begins with cryptography and wallets. The core message is simple: whoever holds the private key owns the asset. If the key is lost, there is no support desk to bring it back.

**The takeaway:** security in crypto means, first of all, looking after the key properly.

~ On Ditoman: [How not to lose your digital money](lesson17.html)

### Lesson 4. Transactions and gas

Everything on Ethereum, from sending money to running a contract, is a transaction and has a cost. That cost is called gas: the heavier the computation, the more gas.

Gas does two jobs: it pays for the network's work, and it stops programs that would run forever and jam the network.

**The takeaway:** on a shared computer every computation needs a price, or no one is considerate of anyone else.

~ On Ditoman: [Address, network, fee: how a crypto transaction works](lesson16.html)

### Lesson 5. The smart contract, a program that runs by itself

A smart contract is a program published on Ethereum that does its job when its condition is met, with no middleman. The simple example is a vending machine: put the money in, take the item out.

The book teaches the languages used to write these contracts, such as Solidity and Vyper.

**The takeaway:** a smart contract is not smart; it does exactly what was written, not what was meant.

### Lesson 6. Mistakes in code are expensive

A published contract usually cannot be fixed easily, and it often holds real money. That is why the book gives a long chapter to contract security: common mistakes, safe patterns and the importance of code review.

**The takeaway:** in a system with no undo, caution before publishing matters more than anything.

~ On Ditoman: [How to check any token before you touch it](lesson05.html)

### Lesson 7. Tokens, assets built on an asset

Smart contracts can create tokens: assets that live on the Ethereum network. The book explains the common standards, including identical, interchangeable tokens and unique tokens known as NFTs.

**The takeaway:** making a token is easy; giving it value is another matter.

~ On Ditoman: [What is the difference between a coin and a token?](lesson29.html)

### Lesson 8. Oracles, the bridge to the outside world

A blockchain knows nothing about the outside world: not the dollar price, not the score of a match. An oracle is a service that brings that information to a contract. The book explains that this bridge is a sensitive point; if the information is wrong, the contract acts wrongly too.

**The takeaway:** any system is only as trustworthy as its source of information.

### Lesson 9. Decentralised apps and decentralised finance

When several smart contracts work together, a full application is built: an exchange, a lending service or a marketplace. The second edition has a separate chapter on decentralised finance.

**The takeaway:** these tools are open to anyone without permission; that is both the opportunity and the risk.

### Lesson 10. Consensus and scale

The second edition's last chapters take on two big questions: how the network agrees on one version of the truth (consensus through proof of stake), and how to process more transactions more cheaply (layer two and rollups).

**The takeaway:** blockchain technology is still changing; a technical book must be updated every few years too.

## First and second editions in one table

| Topic | First edition (2018) | Second edition (2025) |
|---|---|---|
| Consensus | Proof of work (mining) | Proof of stake, after the 2022 Merge |
| Authors | Antonopoulos and Wood | Plus Parisi, Mazza and Pozzolini |
| New topics | — | Network nodes, decentralised finance, scaling, zero-knowledge proofs |
| Status today | Consensus and roadmap sections are dated | The edition to read |

## Ditoman's view: what does this book offer us?

> This section is Ditoman's analysis, not the authors' view.

For an Iranian reader, the book's biggest benefit is **skill**. Writing smart contracts and reviewing their security are skills the global market values, and they can be done remotely.

Second, **understand before you use.** Many crypto scams exploit users' lack of knowledge. Someone who knows what a smart contract does will not carelessly approve access to their wallet.

Third, **humility before new technology.** The authors themselves saying the first edition had aged is a good lesson: in technology, learning never ends.

This book is about technology, not prices. Here too we say nothing about buying or selling any asset.

## Critique and limits

- **The first edition aged:** the second edition's own preface says the first edition was overtaken by Ethereum's move to proof of stake and its new roadmap

- **Heavy for beginners:** the book is written for programmers, and a reader without a technical background will find much of it hard going

- **Pace of change:** Ethereum's tools, languages and standards change fast; within a few years some details of even the second edition will date

- **An insider's view:** one of the authors is an Ethereum co-founder; the book explains the mechanics well, but leaves less room for outside criticism of the ecosystem

- **Limits of this summary:** we did not work from the full text; this summary rests on the publisher's description, the chapter list and the published preface

## Who is it for?

- Programmers who want to write or review smart contracts

- Anyone working with crypto who wants to know what happens behind the scenes

- Product managers designing a project on a blockchain

**Ditoman's bottom line:** Mastering Ethereum is the technical map of a shared world computer. To read it, choose the second edition. Even if you are not a programmer, understanding a few of its basic ideas, such as keys, gas and smart contracts, makes you a better-informed and safer user.

**A closing question:** the last time a crypto app asked you for access, did you know exactly what you were allowing?
