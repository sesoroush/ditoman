# AI, hacking and bitcoin: is decentralisation the answer?

A flaw in Microsoft's web software, tracked as NemesIIS (CVE-2026-142748), became a wave of attacks in December 2026. Microsoft shipped the fix on 8 December 2026; targeted exploitation began on 9 December ([SOCRadar](https://socradar.io/blog/global-nemesiis-campaign-cve-2026-142748/)).

The flaw affects classic ASP.NET on Microsoft IIS. SOCRadar recorded malicious loaders on 532 hosts in 56 countries and hands-on intrusions at 23 organisations, including three US federal civilian agencies. Huntress counted a much larger number of affected servers, about 3,247. The two counts are independent and should not be added together.

## What role did AI play?

Reports describe a tool called Artex, an open-source AI penetration-testing platform backed by a language model ([Korea Times, republishing the New York Times](https://www.koreatimes.co.kr/world/20261205/china-linked-hackers-used-ai-to-breach-us-agencies-nyt-reports)). According to SOCRadar's analysis, it ran 70 tasks with 914 sub-tasks between 27 November and 9 December 2026. Most of the work was unauthenticated reconnaissance. The intrusions themselves were run by hand, and it is not clear whether the tool wrote the exploit scripts.

So AI sped up reconnaissance and scale. It does not show that encryption broke or that the attack was fully automatic.

## Who is behind it?

Media reports have linked the activity to groups connected with a particular country. No official source has confirmed this, and the technical analysis has not named an actor. This article names no country and relies only on what has been confirmed.

## Has bitcoin been hacked?

Not in the absolute sense. The bitcoin network has had software incidents, but none of them gave anyone control of the whole network.

- **2010:** A calculation error allowed roughly 184.5 billion invalid bitcoins to be created. [Source: Bitcoin Wiki](https://en.bitcoin.it/wiki/CVE-2010-5139). Once the software was fixed, those transactions were removed from the valid chain.
- **2013:** Differences between software versions caused a temporary chain split. Developers and miners had to coordinate to return to one chain. [Source: BIP 50](https://bips.dev/50/)
- **2018:** Bitcoin Core disclosed a bug that allowed unauthorised inflation and service disruption. [Source: Bitcoin Core notice](https://bitcoincore.org/en/2018/09/20/notice/). Disclosure is not the same as a successful attack.

## How the architectures differ

On bitcoin, nodes independently enforce the same validation rules. Compromising one node does not give control of the network. By contrast, organisational systems that share software can be exposed to the same flaw at once, even if their servers are in different countries.

That difference matters, but in this wave the damaged systems were organisations' web servers, not the bitcoin protocol. This story is not directly about the bitcoin network.

| | Organisational servers | Bitcoin network |
|---|---|---|
| Structure | Central management and organisational access | Independent node validation under shared rules |
| Point of failure | Shared software flaw or admin account | Consensus bug, private keys and wallets |
| Privacy | Access can be restricted | Transactions are public; full anonymity is not guaranteed |

## Post-quantum: not the same question

Today's AI is not the same as quantum computing. NIST released its first post-quantum standards in 2024 to prepare for future threats ([NIST](https://www.nist.gov/news-events/news/2024/08/nist-releases-first-3-finalized-post-quantum-encryption-standards)). They neither prove that bitcoin is broken today nor guarantee it is safe forever.

## What should organisations and users do?

- **Organisations:** keep an up-to-date inventory of systems and dependencies, apply patches quickly, limit access, and keep tested, independent backups.
- **Users:** protect the recovery phrase, check the authenticity of wallet software, and never trust fake messages or requests for a private key.

## Ditoman's view

Decentralisation is a feature of architecture, not a security guarantee. Bitcoin is designed to record and validate transactions, not to keep confidential medical or administrative records. The value of this story is in separating distributed trust, data protection and risk management. AI can speed up both attack and defence, but the right architecture, the speed of fixes and user education still decide the outcome.

## Sources

- [SOCRadar, NemesIIS analysis (CVE-2026-142748)](https://socradar.io/blog/global-nemesiis-campaign-cve-2026-142748/)
- [Dark Reading, NemesIIS exploitation](https://darkreading.com/vulnerabilities-threats/nemesiis-exploitation-surges-attackers-asp-net-keys)
- [Korea Times, republishing the New York Times report on Artex](https://www.koreatimes.co.kr/world/20261205/china-linked-hackers-used-ai-to-breach-us-agencies-nyt-reports)
- [Bitcoin Core, notice of 20 September 2018](https://bitcoincore.org/en/2018/09/20/notice/)
- [Bitcoin Wiki, CVE-2010-5139](https://en.bitcoin.it/wiki/CVE-2010-5139)
- [BIP 50, 2013 chain fork post-mortem](https://bips.dev/50/)
- [NIST, post-quantum standards 2024](https://www.nist.gov/news-events/news/2024/08/nist-releases-first-3-finalized-post-quantum-encryption-standards)
