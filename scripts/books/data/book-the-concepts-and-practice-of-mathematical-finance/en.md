## At a glance

| Item | Detail |
|---|---|
| Title | The Concepts and Practice of Mathematical Finance |
| Author | Mark S. Joshi (1969 to 2017), professor at the University of Melbourne and earlier a quantitative analyst at the Royal Bank of Scotland |
| Publisher | Cambridge University Press |
| Published | First edition 2003; second and latest edition, November 2008 |
| Length | About 550 pages, with more than 200 exercises and solutions |
| Subject | Pricing options and other derivatives, from intuition to implementing the models |

**The idea in one line:** the price of a derivative does not come from predicting the future; it comes from leaving no way to make a riskless profit.

## What this book is, and why we picked it

Derivatives are contracts whose value depends on the price of something else: an option to buy a share, a gold futures contract, or insurance against a change in interest rates. Banks price large numbers of these contracts every day and measure their risk.

Mark Joshi wrote this book for people starting out in that work. Before his university career he spent several years in the quantitative research team of the Royal Bank of Scotland, and that experience sets the book apart from a purely theoretical text.

According to the publisher, the book does three things together: it explains the intuition behind pricing, shows how models are implemented and adapted, and sets the strengths and weaknesses of the well-known models side by side.

We picked it because few books tell a student "why" and a practitioner "how" at the same time. Here we go through its core without formulas.

## Ten lessons from mathematical finance

> These ten lessons are Ditoman's teaching frame built on the book's main topics, not quotations from it.

### Lesson 1. Everything starts with risk

The book opens with risk, not with formulas. Every financial contract means someone hands a risk to someone else: a farmer afraid of a fall in wheat prices, or a company worried about a dearer currency.

Derivatives are the tools of that transfer. Before any calculation we should ask: who is selling which risk, and who is buying it?

**The takeaway:** know a financial instrument first by the risk it moves, then by its price.

### Lesson 2. Arbitrage, the golden rule of price

Arbitrage means profit with no risk and no capital, like buying a coin cheaply in one market and selling it dearer in another at the same moment.

The book's central idea is simple: in an efficient market such an opportunity does not last. So the fair price of a contract is the price that leaves no route to a riskless profit.

**The takeaway:** most derivatives pricing is logic, not prophecy.

### Lesson 3. The price tree, the simplest model in the world

To start, the book splits the future into two states: the share price goes either up or down. Even this simple model shows that a mix of shares and cash can produce exactly the gains and losses of an option.

Once we can "rebuild" a contract from other things, its price is known too: the cost of building that mix.

**The takeaway:** a good model need not be complex; it must make the idea clear.

### Lesson 4. The "risk-neutral" world

One of the book's most surprising ideas: to price a contract we do not need to know how likely the market thinks a rise is. We can pretend everyone is indifferent to risk and earns only the riskless return.

This is not a psychological assumption; it is a mathematical device that gives the same answer as the logic of arbitrage. Its technical names are the "risk-neutral measure" and the "martingale".

**The takeaway:** sometimes the right question removes the hard one.

~ On Ditoman: [How is bank interest calculated?](lesson24.html)

### Lesson 5. From small steps to continuous motion

If we make the two-state tree finer and finer, we reach a continuous random motion. The mathematics of that motion, Ito calculus, is a tool the book introduces patiently, for a newcomer.

The result of this path is the famous Black-Scholes model: a formula that gives an option's price from the share price, time, the interest rate and the size of price swings.

**The takeaway:** great formulas are usually simple ideas written more precisely.

### Lesson 6. Volatility, the number nobody sees

In the Black-Scholes formula everything can be observed except one thing: future volatility. That hidden number is the heart of the options market.

In practice traders work backwards from market prices and ask what volatility the market has built into the price. This is called "implied volatility".

**The takeaway:** in the options market, people are really trading uncertainty itself.

~ On Ditoman: [Why do prices suddenly crash?](lesson10.html)

### Lesson 7. Hedging, a bank's daily work

A bank that sells an option is not betting on the market's direction. By buying and selling the underlying asset continually, it keeps its risk neutral. The book takes the practical side seriously: trading costs, model error and the fact that a hedge is never perfect.

**The takeaway:** professionals are risk managers more than price forecasters.

### Lesson 8. Stranger contracts

The book goes beyond the plain option: contracts that die if the price touches a barrier, contracts that depend on the average price over several dates, or ones that can be exercised early.

For each it shows both the differential-equation method and the martingale method, and says which is easier in practice.

**The takeaway:** every new condition in a contract creates a new risk whose price must be seen.

### Lesson 9. Interest rates have a world of their own

A large part of the book covers interest-rate derivatives, a very large market in which banks and companies insure themselves against changes in rates. The book explains the LIBOR market model in detail.

A note for today is needed here: LIBOR was retired in later years and the market moved to new reference rates. The logic of the models still serves, but the names and details have changed.

**The takeaway:** instruments change; the logic of pricing stays.

### Lesson 10. Every model breaks somewhere

The book's final chapters are about the limits of Black-Scholes. Real markets jump, volatility is not constant, and prices show a "volatility smile": the market assumes more volatility for strike prices far from today's price.

The book introduces alternative models and says frankly what each one explains better and what it explains worse.

**The takeaway:** a model is a map, not the territory. The one who succeeds knows where the map is wrong.

## The book in one table

| Concept | In plain words |
|---|---|
| Arbitrage | Riskless, capital-free profit that does not last in an efficient market |
| Replication | Building the same gains and losses as a contract from shares and cash |
| Risk neutrality | A mathematical device that makes pricing independent of forecasts |
| Black-Scholes | The classic option-pricing formula |
| Implied volatility | The volatility the market has built into today's price |
| Volatility smile | A sign that the Black-Scholes assumptions do not fit the real market |

## Ditoman's view: what this book offers us

> This section is Ditoman's analysis, not the author's view.

The derivatives market as the book describes it is not an everyday market for most Iranian readers. Even so, options and futures trade on domestic exchanges, and similar instruments have become common on crypto exchanges. Understanding their logic means, first of all, knowing the risk.

The second lesson is about careers. Mathematical finance is one of the skills the global market buys: a blend of mathematics, programming and market sense. The book's computer projects are a good starting point for a mathematics, physics or engineering student thinking about this field.

The third lesson is humility before models. Knowing which assumption a number came from, and where that assumption could be wrong, helps in every financial decision, from a home loan to saving.

## Criticism and limits

- **Hard to start from zero:** despite its clear language, the book is written for a reader who knows calculus and probability. Without that base, the middle chapters are heavy

- **Before the post-2008 world:** the latest edition came out in November 2008. Later changes, such as the new weight on counterparty risk, valuation adjustments and the retirement of LIBOR, are not in it

- **A focus on derivatives:** the book is not about managing a share portfolio or personal investing and should not be read with that expectation

- **Published reviews are mostly positive:** Risk, Wilmott and SIAM Review called it a balanced start between theory and practice; we did not find a serious published critique

- **The limits of this summary:** we relied on the chapter list, the publisher's description and reviews, not on reading every chapter and exercise

## Who is it for?

- A mathematics, physics, engineering or economics student thinking about quantitative work in finance

- Anyone who wants to understand why an option has the price it has, not just how it is bought and sold

- A programmer who wants to implement financial models themselves

**Ditoman's conclusion:** this book starts mathematical finance where it should, with risk and the logic of arbitrage. It then goes step by step to advanced models and never forgets to say where each model is wrong. Its lasting lesson for everyone, not only specialists, is this: trust the number, on condition that you know the assumption behind it.

**A closing question:** which assumption did your last financial decision rest on, and what would have happened if it had turned out wrong?
