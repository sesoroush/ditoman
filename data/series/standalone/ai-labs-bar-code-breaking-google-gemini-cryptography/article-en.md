# Google bars Gemini from code-breaking: what three AI labs agreed

In less than a month, three of the largest AI labs have banned their models from one kind of work: finding new ways to break encryption.

Google is the latest. According to Digital Trends and Yahoo Finance, Google DeepMind said on Sunday 27 December 2026 that it had begun rolling out new safeguards on two of its models, Gemini Carbon and Neon. Anthropic had done the same on 8 December and OpenAI on 17 December.

In this report we look together at what exactly was closed and what stayed open, where the story began, why bitcoin shook, what cryptographers say, and what makes sense for anyone who runs a system or holds a wallet.

A note first: DeepMind's own post and the official statements did not open for us. What follows comes from several outlets whose text we read, each named beside its figures.

## At a glance

- What happened: from 27 December 2026 Google DeepMind is switching on safeguards for Gemini Carbon and Neon that stop them helping to break widely used cryptography.

- Three things closed: breaking widely used cryptographic schemes, weakening the mathematics they rest on, and advances in the part of complexity theory that touches cryptography.

- What stays open: teaching cryptography, security reviews, checking mathematical proofs and helping to move code to post-quantum cryptography.

- Background: on 2 December 2026 US security agencies called for a faster move to new cryptography, and eight large companies backed the call. Bitcoin fell from about 60,000 dollars to near 41,000 dollars in three days.

- What has not been shown: no source says bitcoin's cryptography, or any named scheme, has been broken.

- Ditoman's view: a lock on the model buys time, but it is not the fix. The fix is replacing the cryptography itself, and that starts with an inventory.

## 1. Why does this matter?

Cryptography is what keeps our messages, bank cards, online shopping and crypto wallets safe. It rests on a few mathematical problems that are extremely hard for a computer to solve.

Until now the main worry was the quantum computer. A new question has arrived: what if AI becomes good enough at mathematics to find a shortcut to those same problems?

The three companies that build the most advanced models have answered by closing the door on that kind of research. The decision affects researchers, banks, exchanges and anyone with data to protect.

## 2. Where did it begin?

On 2 December 2026 the US National Security Agency published guidance on speeding up the move to post-quantum cryptography. According to Fortune, a joint statement of about 500 words on "recent advances in cryptographic and cybersecurity capabilities" appeared at the same time, citing AI models that solve mathematical problems once thought unsolvable.

Eight companies endorsed it: Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI and Oracle. They urged organisations to move to the post-quantum algorithms of the US National Institute of Standards and Technology (NIST) "as soon as possible".

On 5 December OpenAI and Anthropic issued a joint statement. According to Yahoo Finance, they had found weaknesses "in some internet cryptography" while testing unreleased models. No algorithm was named. As quoted by the knowledge hub of the firm BIT, the statement says: "The weaknesses are in the underlying mathematics and have always existed." The two companies said the findings do not affect the NIST standards and are not an immediate threat to the public.

## 3. Three decisions in twenty days

Anthropic banned the work on 8 December, including for vetted researchers. According to Yahoo Finance, the company estimated that fewer than 0.006% of Claude Opus sessions would be affected.

OpenAI's ban took effect on 17 December.

Google DeepMind said on 27 December that it had begun rolling out the safeguards on Carbon and Neon. According to Yahoo Finance, Google said this followed "extensive discussions with defenders and engagement with the U.S. government", and that it expects only "a limited number of very specific requests" to be affected.

## 4. What was closed, and what stayed open?

According to Digital Trends, Google's safeguards block three things:

- Breaking widely used cryptographic schemes.

- Weakening the mathematics those schemes depend on.

- Narrowing the gaps between computational complexity classes where that affects cryptography.

These remain allowed (Digital Trends and Resultsense):

- Moving code to post-quantum algorithms and building on cryptographic libraries.

- Security reviews and defensive work.

- Textbook-level study.

- Generating and checking mathematical proofs.

Google itself accepts that the filter will sometimes refuse a legitimate request. As quoted by Resultsense, DeepMind wrote that the guardrails "can occasionally result in unnecessary refusals".

One point is still open: Google has not said what happens to a user who breaks the rule. Its revised Prohibited Use Policy takes effect on 5 January 2027, and according to Yahoo Finance the preview read on 27 December did not mention cryptography.

## 5. Why did bitcoin shake?

Bitcoin signs transactions with elliptic-curve cryptography. That is why any news about weak cryptography moves its market.

The figures, each with its source:

- Fortune (3 December): bitcoin fell from near 60,000 dollars to just below 51,000 dollars, a drop of nearly 15%.

- BIT's knowledge hub: the low on 5 December was about 40,900 dollars, and on 6 December the price recovered to about 46,500 dollars. By Ditoman's arithmetic, the distance from 60,000 to 40,900 dollars is about 32%.

- The same source, citing CoinGlass: about 1.8 billion dollars of leveraged positions were liquidated in 24 hours.

- 28 December: the price shown beside the Yahoo Finance and CoinCodex pages was about 48,500 dollars, down 2 to 3% on the day.

These are reports of the past, not a forecast of the price.

Now the main point: Fortune writes that there is no evidence bitcoin's cryptography has been cracked. A senior Coinbase cryptographer, not named, told the outlet that blockchain assets "are not at risk today". Geoffrey Kendrick of Standard Chartered, as quoted by NeuPortal, called the risk "a threat to old-fashioned Bitcoin wallets, not the blockchain itself".

Developers have moved too. According to BIT, nine Bitcoin Core contributors made post-quantum signatures their top priority on 3 December, aiming for draft proposals by the end of January 2027.

## 6. Key numbers

| Figure | Value | Date | Source |
|---|---|---|---|
| Labs that banned the work | 3 (Anthropic, OpenAI, Google DeepMind) | 8 to 27 December 2026 | Yahoo Finance, Digital Trends |
| Days from the first ban to the third | 19 days | 8 to 27 December 2026 | Ditoman's arithmetic |
| Companies backing the 2 December statement | 8 companies | 2 December 2026 | Fortune |
| Share of Claude Opus sessions affected | Under 0.006% | 8 December 2026 | Anthropic's estimate, via Yahoo Finance |
| The same figure in plain terms | Fewer than 6 sessions in every 100,000 | | Ditoman's arithmetic |
| Cryptanalysis questions Carbon answered before the safeguards | 44 of 52 | 19 December 2026 | Matthew Green's scan, via Yahoo Finance |
| Bitcoin before the warning | Near 60,000 dollars | 2 December 2026 | Fortune |
| Bitcoin, the low | About 40,900 dollars | 5 December 2026 | BIT |
| Leveraged positions liquidated | About 1.8 billion dollars in 24 hours | 3 December 2026 | CoinGlass, via BIT |
| First NIST post-quantum standards | 3 standards | August 2024 | BIT |
| Google's revised policy takes effect | 5 January 2027 | | Yahoo Finance |

A word on the scan by Matthew Green, a cryptographer at Johns Hopkins University: according to Yahoo Finance, it only counted how many questions the model answered. It showed no successful attack and was run before the safeguards were switched on.

## 7. Who migrates when?

This table may be the real news: everyone is pulling forward the date for replacing their cryptography.

| Who | Target | Source |
|---|---|---|
| OpenAI and Anthropic | First half of 2027 | Digital Trends |
| Cloudflare | "Fully post-quantum" by 2027 (earlier 2029) | Fortune |
| Google | 2029 | Yahoo Finance |
| Bitcoin developers | Draft proposals by the end of January 2027 | BIT |
| NIST's plan | Older algorithms deprecated after 2030 and disallowed after 2035 | BIT |

For Iran and its neighbours we found no official timetable for post-quantum migration in the sources we read, and we give no figure.

## 8. What do the critics say?

Not everyone agrees with these locks.

According to Yahoo Finance, the board of the International Association for Cryptologic Research opposed blanket bans on 21 December, writing that automated safeguards "cannot reliably distinguish" attack from defence.

Their argument is simple: cryptography becomes strong by being attacked. A researcher who wants to find a weakness before a wrongdoer does asks the same question an attacker asks.

The companies, for their part, say that until the world has moved to new cryptography it is better that this capability is not open to everyone. Both views have their reasons, and we do not judge between them.

There is a calming note as well: according to BIT, Rob Joyce, a former cybersecurity director of the US National Security Agency, said there has been no break of RSA and that elliptic-curve cryptography remains solid. The UK's National Cyber Security Centre also said there is no immediate, widespread threat.

## 9. The lesson and the opportunity

First lesson: separate the news from the numbers. The market was frightened this month, yet no source has confirmed that any named scheme was broken. Decisions made on headlines are expensive.

Second lesson: an inventory is the first step. According to BIT, the 2 December guidance lists six actions and the first is exactly this: know where you use which cryptography. A bank, an exchange, an online shop and even a small software firm can do it.

Third lesson: old wallets are the more sensitive spot. What analysts say is that any risk falls mostly on addresses whose public key has been seen. Not reusing an address is a good habit that costs nothing.

The opportunity: the move to post-quantum cryptography will take years and needs people: code reviewers, security engineers, mathematicians and teachers. The NIST standards are open and available, and AI models still help with exactly this defensive work. For a mathematics student or a software engineer in Iran, it is a clear career path.

## 10. Further learning

We explained the basics in [Can quantum computing break bitcoin?](bitcoin-quantum-computing-threat.en.html) and the technical detail of the defence plan in [the 17-chapter review of bitcoin's quantum shield](claude-bitcoin-post-quantum-upgrade-review.en.html).

On AI and security, read [AI, hacking and bitcoin](ai-cyberattacks-bitcoin-decentralization-2026.en.html) and [Ethereum's big security test](ethereum-vitalik-ai-quantum-security.en.html). If you hold an account on an exchange, [Iran's crypto exchanges ranked for security](iran-crypto-exchanges-security-ranking-2026.en.html) is useful.

To understand the technology itself, the [summary of Mastering Bitcoin](book-mastering-bitcoin.en.html) is a good start. The live price is on the [bitcoin price](bitcoin-price.en.html) page, and Ditoman's short lessons are at [Learn and earn](learn-earn.en.html).

Last updated: 28 December 2026.
