## At a glance

| Item | Detail |
|---|---|
| Title | Prompt Engineering for Generative AI: Future-Proof Inputs for Reliable AI Outputs |
| Authors | James Phoenix and Mike Taylor |
| Publisher | O'Reilly Media |
| Published | May 2024 |
| Length | 422 pages; "beginner to intermediate" according to the publisher |
| Subject | Writing dependable prompts for text and image models, and building applications with them |

**The idea in one line:** A good prompt is not magic; it is a set of simple principles that can be learned and reused.

## What this book is, and why we picked it

This is a practical guide to working with generative AI models. Chapter 1 introduces five principles, and later chapters go from text to images and to building applications.

The table of contents shows how hands-on it is: an introduction to large language models, standard practice with ChatGPT, advanced techniques with LangChain, vector databases with FAISS and Pinecone, autonomous agents with memory and tools, then image generation with Midjourney and Stable Diffusion. The last chapter is about building AI-powered applications.

We picked it because prompting has become an everyday work skill for many of us, and this book puts it in order.

## Ten lessons from the book

> These ten lessons are Ditoman's teaching frame built on the book's structure, not quotations from it.

### Lesson 1. Give direction

The first of the book's five principles is giving direction. Tell the model who it is, who it writes for and what you want. A vague instruction gets an average answer.

**The takeaway:** most weak answers start as weak instructions.

### Lesson 2. Specify the format

The second principle: say what format you want, a table, a list, JSON or a few sentences. When the output feeds another program, this becomes vital.

**The takeaway:** predictable output makes the next step easier.

### Lesson 3. Provide examples

The third principle: show a few good samples. A model picks up our taste from examples faster than from description.

**The takeaway:** two or three good examples can do more than a paragraph of explanation.

### Lesson 4. Evaluate quality

The fourth principle is evaluation. Without measuring results we cannot tell whether a prompt got better or worse. That is the difference between playing with a tool and engineering.

**The takeaway:** keep a small fixed set of test cases and check every change against it.

### Lesson 5. Divide labour

The fifth principle: break a complex task into small steps, each with a simple prompt you can check. Agents and chains in later chapters rest on this.

**The takeaway:** cut the big problem into pieces, as in any other work.

### Lesson 6. Know the model

Chapter 2 introduces large language models. A simple sense of how a model produces text tells us where we can trust it and where to review.

**The takeaway:** whoever knows the tool is less often surprised.

### Lesson 7. Connect the model to outside knowledge

Vector databases and semantic search appear in the book. The idea is simple: a model does not know everything, so we hand it our own documents to answer from.

**The takeaway:** our own data is our edge.

### Lesson 8. Agents: a model with tools and memory

The chapter on autonomous agents explains that a model can call tools and remember things. This is the step from chatting to automating work.

**The takeaway:** automation without human review still carries risk.

### Lesson 9. Images need prompts too

Three chapters cover image generation: diffusion models, Midjourney and Stable Diffusion. The text principles carry over in another form.

**The takeaway:** the principles are shared; the tools change.

### Lesson 10. From experiment to product

The last chapter is about building a real application. The key point: a good prompt in a chat is not enough; a product needs tests, versioning and monitoring.

**The takeaway:** the real skill is making results repeatable.

~ On Ditoman: [The Ditoman learning path](learn.html)

## The five principles in one table

| Principle | In plain words |
|---|---|
| Give direction | Say what you want and for whom |
| Specify format | Name the shape of the output |
| Provide examples | Show good samples |
| Evaluate quality | Measure the result |
| Divide labour | Build small steps |

## Ditoman's view: what is in it for us?

> This section is Ditoman's analysis, not the authors' opinion.

First, skill. Prompting is like writing a good email: it improves with practice, and a freelancer, manager or student in any city can learn it. No degree needed, only practice.

Second, business. A small Iranian business can speed up repetitive work, such as answering customer questions, summarising reports or drafting text. The fourth principle, measuring, fits here too: measure before and after.

Third, knowledge capital. Our own documents and experience, once connected to a model, build an edge others lack.

Fourth, humility. We review every model answer, above all when it holds numbers or a financial decision.

## Critique and limits

- **Tools change fast:** the book names tools of 2023 and 2024, and parts of it, such as LangChain code and model lists, may date quickly. This is our own reading; the publisher does not say so. The principles of chapter 1 look more durable

- **Technical level:** the middle chapters need some programming; a non-technical reader gets the most from chapters 1 to 3

- **No independent critique found:** in the sources we read there was no detailed independent review. That does not mean none exists

- **Limits of this summary:** we have not read the full text and rely on the table of contents and the chapter 1 preview. We have no verified information on the authors' backgrounds, so we do not give any

## Who is it for?

- Someone who uses ChatGPT every day and wants to be more systematic

- A developer or product builder who wants to make a model-based application

- A manager who wants to know what the team should learn

**Ditoman's conclusion:** the five principles are simple, and the book's main lesson is that prompting is an orderly, learnable skill. Tools change; these principles last longer.

**Closing question:** which of the five principles do you neglect most, and what prompt will you write better with it tomorrow?
