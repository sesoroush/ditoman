## At a glance

| Item | Detail |
|---|---|
| Title | AI Engineering: Building Applications with Foundation Models |
| Author | Chip Huyen; engineer, author of Designing Machine Learning Systems, who also taught Machine Learning Systems Design at Stanford |
| Publisher | O'Reilly Media |
| Published | December 2024 on the publisher's page; paperback January 2025 |
| Length | About 530 pages, in ten chapters |
| Level | Intermediate to advanced, according to the publisher |
| Subject | How to build a dependable product on ready-made AI models |

**The idea in one line:** Building an AI demo is easy today; the engineering is turning it into a product that works correctly, quickly and at a sensible cost, and whose quality can be measured.

## What this book is, and why we picked it

Until a few years ago, building a smart application meant training the model yourself. Now there are large ready-made models you can plug into, much like electricity. The book calls them foundation models, and calls the work of building products on them AI engineering.

A simple picture: a foundation model is like a very well-read new employee who knows nothing about your company. The book is about how to brief that person, hand over the files, check the work and, if needed, train them.

On the book's resource page the author says plainly that it is not a step-by-step tutorial with code and is not tied to any one tool, because tools age faster than principles.

We picked it because this is one of the most sought-after skills of these years, and learning it does not require a large laboratory.

## Ten lessons for building products on ready-made models

> These ten lessons are Ditoman's teaching frame built on the table of contents and the publisher's description, not quotations from the book.

### Lesson 1. The job has changed: from building models to building with them

Chapter 1 explains why AI engineering has become a field of its own and how it differs from traditional machine-learning engineering and from web development.

The main difference: we no longer have to build the model from scratch. Our work is choosing a model, adapting it to our need and measuring the result.

**The takeaway:** getting into this field has become easier, but doing it well still takes engineering.

~ On Ditoman: [How will AI change the future of our money?](lesson21.html)

### Lesson 2. The problem first, the model second

Before anything technical, the book asks what is worth building. Chapter 1 surveys common uses, from coding and writing to education, conversational bots and automating office work, and then turns to judging an idea and planning in stages.

**The takeaway:** the first question is not which model. It is: what problem are we solving, for whom, and how will we know it is solved?

### Lesson 3. Know the model: it does not give fixed answers

Chapter 2 looks inside the model: what data it was trained on, how large it is, and how it samples its answer.

The practical upshot is simple. A language model is not a calculator that always returns one answer. It is more like a person who phrases things a little differently each time, and is sometimes confidently wrong.

**The takeaway:** a product built on a model must be designed from the start for "sometimes wrong".

### Lesson 4. Evaluation, the hardest and most important part

Two full chapters out of ten go to evaluation, which shows how seriously the author takes it. When answers are free text, scoring them is not simple.

The book sets the methods side by side: comparing with a reference answer, comparing two models with each other, and using another model as a judge. The limits of a machine judge get a section of their own.

**The takeaway:** what cannot be measured cannot be improved. Write the yardstick before you build.

### Lesson 5. Choose the model: build or buy?

Chapter 4 deals with model selection: use a ready-made service, or run an open-source model yourself? How far can public leaderboards be trusted?

The book's answer is a purpose-built evaluation pipeline: a test made of your own kind of work, not someone else's general exam.

**The takeaway:** the top model on the leaderboard is not necessarily the best one for your job. Test with your own data.

### Lesson 6. Prompting is engineering, not magic

Chapter 5 is about instructing the model: clear instructions, giving a few examples, and the difference between a system prompt and a user message.

The other half of the chapter is defensive. A hostile user can, with a cleverly written text, push the model into doing what it should not. The book reviews these attacks and ways to lower the risk.

**The takeaway:** treat a prompt like code: keep versions, test it, and harden it against abuse.

### Lesson 7. Give the model information, not only instructions

The model knows nothing about your company's documents. The method the book explains in chapter 6 is called RAG: before answering, the system finds the relevant documents and puts them in front of the model.

It is like an open-book exam. The student need not have memorised everything; we only have to put the right page in front of them.

**The takeaway:** many wrong answers come from missing information, not a weak model. Fix the context first.

### Lesson 8. Agents: when the model starts acting

The second half of chapter 6 is about agents: a model that does not only talk, but has tools, makes a plan and carries out several steps in a row.

The book also gives a section to how agents fail and how to evaluate them. Every extra step is a new place for error.

**The takeaway:** the more freedom we give a model, the more oversight and limits it needs.

### Lesson 9. Finetuning is the last step, and data the main asset

Chapter 7 is about retraining a model on our own data and, more importantly, about when that is needed and when it is not. The book's overall framework, the publisher says, moves from simple techniques to sophisticated ones.

Chapter 8 turns to data: quality, coverage, quantity, labelling, and even generating synthetic data.

**The takeaway:** prompt first, then add context, and retrain only if that is not enough. In all three, clean data helps more than a bigger model.

### Lesson 10. Speed, cost, and listening to users

Chapter 9 is about making answers faster and cheaper. Chapter 10 puts all the parts together: guardrails, a model router, caches and monitoring.

The book ends on user feedback. In a conversational application the conversation itself is full of signals: did the user correct the answer? Ask again? Give up and leave?

**The takeaway:** an AI product is never finished. The cycle of building, measuring and hearing from users is what improves it.

## The book's map in one table

| Question | Chapter | Short answer |
|---|---|---|
| What should we build? | 1 | Problem and success measure first |
| How does the model work? | 2 | It is probabilistic; it is sometimes wrong |
| How do we know it is good? | 3 and 4 | Build your own evaluation pipeline |
| How do we tell the model? | 5 | Clear, robust prompts |
| How do we give it information? | 6 | RAG and agents |
| When do we retrain? | 7 and 8 | Last of all, with good data |
| How does it get cheap and fast? | 9 | Inference optimisation |
| How does it get better? | 10 | Monitoring and user feedback |

## Ditoman's view: what is in it for us?

> This section is Ditoman's analysis, not the author's view.

The good news in this book for an Iranian reader is that the playing field is more level. Building on a ready-made model does not need a large data centre; it needs an understanding of the problem, good data and the patience to measure. All of that can be practised with a laptop and open-source models.

For someone seeking a skill, the book's order is itself a roadmap: evaluation, prompting, RAG, then the rest. These skills are not tied to one tool, and the global and remote job market wants them.

For a small business, "start simple" saves money. Most needs, such as answering customers from the company's own documents, are met by a good prompt and RAG and never reach model training.

The Persian language is an opportunity too. Models are weaker in Persian, and public tests measure it less. Whoever builds clean data and an evaluation pipeline for Persian owns something not easily copied.

And one caution: in financial, legal and medical work, "sometimes wrong" is not acceptable. There a human must stay in the loop.

## Critique and limits

- **Heavy for beginners:** in his review Milan Kacar calls the book a dense reference that may be too much for a newcomer. The publisher also rates it intermediate to advanced

- **No code or exercises:** the author herself says it is not a step-by-step tutorial. Anyone who wants to build something today needs a hands-on source beside it

- **The finetuning chapter needs background:** Mark Ferree writes that this chapter is hard to apply without a machine-learning foundation, and puts that down to a gap in his own knowledge

- **Focused on language models:** according to Kacar, examples from vision and audio are fewer

- **How fast it dates:** the field changes month by month. The book's principles, such as evaluation and moving from simple to complex, last longer; model names, prices and tool details age sooner. We have seen no second edition so far

- **Available reviews are mostly positive:** we found no independent academic critique; what exists is mainly reviews by technical readers. The line that it is the most-read book on the O'Reilly platform since its release is the author's own statement

- **Limits of this summary:** we did not work from the full text; we worked from the detailed contents and descriptions. The new-employee and open-book-exam examples are ours

## Who is it for?

- Developers who want to get from a demo to a real product

- Product and engineering managers who have to decide on models, cost and risk

- Students and job seekers who want a map of this field's skills

- Curious non-technical readers, if they read chapters 1 and 3 to 6 and skip the mathematical parts

**Ditoman's conclusion:** this book unpacks one sentence over ten chapters: others built the model, but making the product trustworthy is our job. The way is clear too: define the problem precisely, build the measurement early, start with the simplest route and listen to the user.

**A closing question:** if you handed one repetitive task from your own job to a model, how would you know it had done it right?
