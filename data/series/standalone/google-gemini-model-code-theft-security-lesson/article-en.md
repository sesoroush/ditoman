# Code of two Gemini models was taken: what went, what did not and the lesson for us

Over Christmas, when most offices were quiet, someone got into one of Google's testing environments through a door that was not meant to be open to them. A few days later, on 29 December 2026, Google itself announced it: copies of code from two of its AI models, Gemini 4 Hydrogen and Gemini 4 Carbon, had been taken.

The news matters because it concerns one of the largest builders of artificial intelligence. But its main lesson is not only for technology giants. According to Google, the way in involved an employee credential, the same kind of thing each of us holds for email, banking and online shopping.

## At a glance

- When: 24 and 25 December 2026
- Where: a standalone cloud testing environment hosting Gemini models
- How: a vulnerability involving an employee credential was exploited
- Taken: copies of code from versions of two widely available models
- Google says it has seen no sign of access to user, customer or training data

## 1. What Google said

The [official Google post](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/), written by Heather Adkins, vice president of security engineering, and Chris Betz, chief information security officer of Google Cloud, says the security team blocked the attacker's access and the company is working with law enforcement to identify them.

Google also says it has found no sign that the models were tampered with, that anyone inside the company was involved, that user data was reached or that unreleased models were accessed, and that its products are running normally. The parent company, Alphabet, also recorded the matter in a filing with the US securities regulator.

Several things have not been said: who the attacker is, what the motive was, how the credential was obtained and exactly how much was taken.

## 2. What does "model code" mean?

Think of an AI model as a kitchen. The code is the equipment and the working instructions: the programs that build or run the model. The weights are the flavour that comes out of long training, billions of numbers that decide how the model behaves. The training data are the ingredients.

Google speaks of code and has not defined it closely. Juan Andres Guerrero-Saade, a researcher at the security firm SentinelOne, told [reporters](https://www.spokesman.com/stories/2026/dec/29/google-says-hacker-stole-code-of-two-gemini-ai-mod/) that if it means the system that runs the model and the parts around it, there is not much to worry about, but that if the weights were taken it is a different level of concern. Until that is clear, both "nothing happened" and "everything leaked" are premature.

## 3. Why it matters for the industry

Building an advanced model takes years of research and a great deal of money, which is what makes it a target. Google says it has seen many attempts, against itself and against others, to reach model code, to distil models (training a copycat on the original's answers) and to carry code out.

Isaac Evans of the firm Semgrep called this the first publicly known theft of code from a leading AI company, and suggested the reason may be that Google is good at detecting leaks. In other words, silence elsewhere does not necessarily mean nothing has happened. [CNBC has also reported the story](https://www.cnbc.com/2026/12/29/google-says-attacker-stole-code-of-gemini-ai-models-in-cyber-breach.html).

A related risk is distillation. Someone floods the original model with questions and uses the answers to train a cheaper one, something that needs no break-in at all. Google says it counters this with automated detection and by quickly acting against offending accounts. For ordinary users this probably means companies will watch unusual behaviour, such as floods of automated requests, more strictly (Ditoman estimate).

## 4. Where do intruders usually get in?

Verizon's [2026 Data Breach Investigations Report](https://www.verizon.com/about/news/breach-industry-wide-dbir-finds) gives the wider picture. For the first time in 19 years, exploiting software flaws, with a share of 31 percent, has overtaken stolen credentials as the way in.

The message is clear: keep software up to date and also guard the keys. A strong password is not enough on its own if someone can coax it from you with a fake page.

## 5. Five things you can do tonight

- Turn on two-step sign-in for email, banking and social accounts. The US cyber security agency CISA stresses that [any multi-factor sign-in](https://www.cisa.gov/MFA) is better than none
- Where you can, use a passkey or a security key; these hold up better against fake pages
- Use a different password for every account and keep them in a password manager
- Do not put off updates for your phone, computer and router
- Never give a text-message code to anyone, even someone claiming to be support

## 6. For small businesses

You do not need to be Google to have a testing environment: an old copy of your website, a test panel of an online shop or the account of an employee who left months ago. List those forgotten corners, close access that is no longer needed, give each person only what the job requires and watch for unusual sign-ins.

## The Ditoman view

Three points are worth keeping. First, security is a chain that breaks at its weakest link, and that link is sometimes a testing environment thought to be unimportant. Second, announcing an incident quickly and plainly helps everyone learn. Third, the more valuable AI becomes, the more protecting it becomes a skill in demand; for a young person looking for a trade, cyber security is a serious road.

## Sources

- [Google: unauthorized exfiltration from a testing environment](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/)
- [CNBC: code of Gemini models taken](https://www.cnbc.com/2026/12/29/google-says-attacker-stole-code-of-gemini-ai-models-in-cyber-breach.html)
- [The Spokesman-Review: expert reaction](https://www.spokesman.com/stories/2026/dec/29/google-says-hacker-stole-code-of-two-gemini-ai-mod/)
- [Verizon: 2026 Data Breach Investigations Report](https://www.verizon.com/about/news/breach-industry-wide-dbir-finds)
- [CISA: multi-factor authentication](https://www.cisa.gov/MFA)
