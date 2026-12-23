## At a glance

| Item | Detail |
|---|---|
| Title | Hands-On Large Language Models |
| Authors | Jay Alammar and Maarten Grootendorst |
| Publisher | O'Reilly Media |
| Published | September 2024 |
| Length | 428 pages |
| Level | Beginner to intermediate, per the publisher's page |
| Structure | Twelve chapters in three parts |

**The idea in one line:** You do not need all the mathematics to work with language models; intuition and pictures are enough to understand how a model works and to build with it.

## What this book is, and why we picked it

The book sets out to show how language AI works and how to use it. In the preface the authors describe an intuition-first approach, and call the book comprehensive and highly visual, a foundation for building with these models rather than a list of fleeting details.

Its topics run from writing and summarising with ready-made models to semantic search, text classification, clustering and topic modelling.

We picked it because language models are now everywhere in work and business, and many of us ask: where do we start so that we are not only users?

## Ten lessons on building with language models

> These ten lessons are Ditoman's teaching frame built on the book's chapter structure, not quotations from it.

### Lesson 1. Turn language into numbers

Chapter 1 gives a short history of language AI, from representing text as a bag of words to dense vectors and the attention mechanism. The central idea is that language has to become numbers before a machine can work with it.

**The takeaway:** everything a model does with text rests on a numerical representation of that text.

### Lesson 2. Tokens and embeddings

Chapter 2 shows how text is broken into tokens and how each token becomes a vector of meaning. It then shows the same idea at work in recommendation systems, such as recommending songs.

**The takeaway:** understanding tokens is a big part of understanding a model's costs and limits.

### Lesson 3. Look inside the model

Chapter 3 opens up the transformer: its inputs and outputs, how the next token is chosen, caching for speed and recent architecture improvements.

**The takeaway:** a model is not a magic box; it has parts we can understand one at a time.

### Lesson 4. Classifying text

Using movie review sentiment, chapter 4 shows two routes: representation models and generative models for classification. One job can be done with different tools at different costs.

**The takeaway:** the bigger model is not always the right choice.

### Lesson 5. Clustering and topic modelling

Chapter 5 shows how to group a large set of articles without labels and find the topic of each group. The BERTopic framework is introduced here.

**The takeaway:** sometimes, before asking for answers, we should look at the structure of our data.

### Lesson 6. Prompt engineering

Chapter 6 starts from the basic ingredients of a prompt and moves to techniques such as giving examples, chaining prompts and step-by-step reasoning.

**The takeaway:** a clear, structured request is a large part of the quality of the answer.

### Lesson 7. Chains, memory and agents

With tools such as LangChain, chapter 7 shows how to connect several steps, give a model memory and build a system out of several models.

**The takeaway:** a real application is usually built from several pieces, not one question.

### Lesson 8. Semantic search and RAG

Chapter 8 explains semantic search, dense retrieval, reranking and retrieval-augmented generation (RAG), including how to evaluate both parts.

**The takeaway:** connect a model to a source we can trust and its answers stay closer to the facts. This is our reading of the purpose of RAG.

~ On Ditoman: [How will AI change the future of our money?](lesson21.html)

### Lesson 9. Beyond text

Chapter 9 covers multimodal models: linking text and images with CLIP and captioning images with BLIP-2.

**The takeaway:** language and images are drawing closer together.

### Lesson 10. Training and fine-tuning

Part III has three chapters: creating embedding models, fine-tuning classification models and fine-tuning generative models, including low-cost methods such as QLoRA and preference tuning.

**The takeaway:** fine-tuning is the last step, not the first; try prompting and retrieval first. That is our advice, not a sentence from the book.

## What is in the book? The structure in one table

| Part | Chapters | Topic |
|---|---|---|
| 1. Understanding language models | 1 to 3 | Introduction, tokens and embeddings, inside the model |
| 2. Using pretrained models | 4 to 9 | Classification, clustering, prompting, chains, search and RAG, multimodal |
| 3. Training and fine-tuning | 10 to 12 | Embeddings, classification, generative models |

## Ditoman's view: what does this book offer us?

> This section is Ditoman's analysis, not the authors' opinion.

The most hopeful point is that this field is open to newcomers: an intuition-first, visual book lets someone who can program, but is not an AI specialist, in.

For Iranian businesses, three jobs close to real life appear in the chapter list: classifying customer comments, finding recurring topics in texts and smart search across our own documents.

For someone investing in their skills: understanding tokens, embeddings and retrieval is knowledge that does not depend on one tool and stays useful as models change.

A practical note: some examples need an API key or suitable hardware, and our access to some services from Iran is more limited. A good part of the path can still be walked with smaller open models.

## Criticisms and limits

- **Speed of change:** the field moves fast. The authors say they aim at intuition rather than fleeting details; still, some named libraries and models will age. This is our own reading

- **Level and prerequisites:** the publisher calls the book beginner to intermediate; we could not read the preface section on prerequisites and do not know exactly what level of programming and maths it assumes

- **Published criticism:** in the sources we read for this page we found no independent, documented critique, and we do not write claims without a source

- **Limits of this summary:** we relied on the chapter list, the publisher's description and part of the preface; we could not open the book's code repository. The ten lessons follow chapter titles and topics, and the detail has to be read in the book

## Who is it for?

- Programmers and data analysts who want to build products with language models

- Technical managers who need to know what each decision, from prompting to fine-tuning, costs

- Students looking for a visual, practical reference in this field

**Ditoman's conclusion:** this book turns the language model from a black box into something understandable. Once we know what it is made of, we can put it to better use. We follow it together.

**Closing question:** if you had a language model at hand tomorrow, which of your own texts would you give it first?
