## At a glance

| Item | Detail |
|---|---|
| Title | Build a Large Language Model (From Scratch) |
| Author | Sebastian Raschka, LLM research engineer and former statistics professor at the University of Wisconsin–Madison |
| Publisher | Manning Publications |
| Published | Autumn 2024 (print edition: 29 October 2024) |
| Length | 368 pages; seven chapters and five appendices |
| Prerequisites | Per the publisher: intermediate Python and some knowledge of machine learning |
| Subject | Building a GPT-2-style language model step by step, without ready-made LLM libraries |

**The idea in one line:** The best way to understand a language model is to build a small one yourself, piece by piece.

## What this book is, and why we picked it

A large language model is what runs behind today's chatbots. Most of us only talk to it from the outside.

Raschka takes another route. He starts the reader from an empty Python file and ends with a model that writes text, classifies text and answers instructions. According to the publisher, the model runs on any modern laptop.

We picked it because AI is entering everyone's work and money. Someone who knows what happens inside the box uses it better, and is less likely to be either awed or fooled by it.

## Ten lessons from inside a chatbot

> These ten lessons are Ditoman's teaching frame built on the book's chapter list and description, not quotations from it. The plain examples are ours.

### Lesson 1. A language model is a next-word guesser

The basic job of a language model is simple: given a few words, it guesses the next one. It adds that to the text and guesses again.

Every long chatbot answer is that guess repeated thousands of times.

**The takeaway:** there is no magic behind the curtain; it is statistics and arithmetic at very large scale.

### Lesson 2. First, text has to become numbers

A computer does not understand words; it understands numbers. So text is first cut into small pieces called tokens, and each token gets an ID.

Each ID then becomes a list of numbers that holds meaning, so that related words end up with nearby numbers. That is the book's second chapter.

**The takeaway:** a model's quality begins at this first step: how the data was prepared.

### Lesson 3. Attention: which words should each word look at?

In "the bank of the river was muddy", the word "river" settles what "bank" means. The attention mechanism does just that: for each word it works out which other words in the sentence matter most for understanding it.

The book spends a whole chapter building this mechanism, from its simplest form to the full one.

**The takeaway:** this idea is the heart of today's language models: meaning comes from how words relate to each other.

### Lesson 4. Architecture is stacking those pieces

In chapter four the pieces come together into a complete GPT model: several attention layers stacked up, with a few helper parts that keep training stable.

At this stage the model produces text, but it is gibberish, because it has not learned anything yet.

**The takeaway:** structure alone brings no intelligence. The knowledge sits in numbers that training adjusts.

### Lesson 5. Pretraining: learning from unlabeled text

Training does not need anyone to write the right answers by hand. The text itself holds the answer: the next word. The model guesses, is compared with the real word, and its numbers are nudged. Millions of times.

**The takeaway:** everything a model knows comes from the text it has seen; it carries that text's strengths and flaws with it.

### Lesson 6. You need not train everything from zero

Training a model fully takes a great deal of data and computing power. The book shows how to load the ready weights of a trained model into the structure you wrote yourself.

**The takeaway:** in practice most work starts on the shoulders of existing models, not from scratch.

### Lesson 7. Fine-tuning for one task: classification

A general model can be trained for a specific job with a small amount of new data. Chapter six turns the model into a text classifier, such as telling whether a message is spam.

**The takeaway:** for many jobs in a business, a small well-tuned model is enough.

### Lesson 8. Fine-tuning to follow instructions

This step is the difference between a word guesser and an assistant. In chapter seven the model is trained on examples of instructions and responses, so that when asked for something it answers rather than merely continuing the sentence.

**The takeaway:** a chatbot's polite, obedient manner is not innate; it is learned.

### Lesson 9. There is a cheaper way: LoRA

The book's last appendix introduces a method called LoRA: instead of changing all of a model's numbers, only a small added part is trained. The result is fine-tuning at far lower cost.

**The takeaway:** in this field, clever economy matters as much as computing power.

### Lesson 10. We build in order to understand

The model the reader builds does not compete with the market's giants and is not meant to. But the principles are the same. Someone who has built the small one knows where the big one is strong and where it goes wrong.

**The takeaway:** deep understanding comes from building, not from reading alone.

~ On Ditoman: [How will AI change the future of our money?](lesson21.html)

## The book's path in one table

| Chapter | Topic | What you end up with |
|---|---|---|
| 1 | Understanding large language models | The road map |
| 2 | Working with text data | Text turned into tokens and numbers |
| 3 | Coding attention mechanisms | The heart of the model |
| 4 | Implementing a GPT model | A model that generates text |
| 5 | Pretraining on unlabeled data | A model that has learned |
| 6 | Fine-tuning for classification | A text classifier |
| 7 | Fine-tuning to follow instructions | A simple chatbot |
| Appendices | Introduction to PyTorch, references, exercise solutions, training-loop extras, LoRA | Supporting tools |

## Ditoman's view: what is in it for us?

> This section is Ditoman's analysis, not the author's view.

First, skill. Understanding language models is a skill the world market values today, and it has no borders. The main tools for this book are a laptop and time, not a data centre.

Second, realism. Running training code on an ordinary laptop is slow. One review suggests using free cloud notebooks for the heavy parts. Access to such services from Iran is not always simple and is worth planning for.

Third, for businesses. Lessons 7 and 9 say that for a specific job, such as sorting customer messages in Persian, you do not need the largest model. A small tuned model can be cheaper and stay in your own hands.

Fourth, for everyone, including people who never code: once we know the model is a next-word guesser, we see why it sometimes states falsehoods with full confidence, and we do not accept its figures or financial claims unchecked.

## Critique and limits

- **Not for complete beginners:** the publisher asks for intermediate Python and some machine-learning background. One review also calls the book intensive, says experience with matrix computation is essential and that reading it takes longer than expected

- **The model is small:** what you build is GPT-2-sized, a model from some years ago. The gap to today's systems is wide, and the book does not claim otherwise

- **It does not cover everything:** according to one review, some text-sampling methods and training with human feedback are absent or only brief. The chapter list also shows the subject is building the model itself, not building products on ready-made models

- **Results do not always match the book:** one reader reports that running the code on a personal computer gave outputs that differed from the book in places

- **The field moves fast:** the book dates from 2024. The basics hold, but newer methods must be followed elsewhere; the author himself has another book, on reasoning models, listed for 2026

- **Limits of this summary:** we have not read the full text and did not run the code for this review. The plain explanations in each lesson are ours and do not replace the book's hands-on exercises

## Who is it for?

- Programmers who know Python and want to understand how a language model works inside

- Students of computing, statistics or engineering looking for a serious hands-on project

- Technical managers and founders who want to decide knowingly between "our own model or a ready one?"

- If you do not know Python yet, start with [Python Crash Course](book-python-crash-course.html)

**Ditoman's conclusion:** this book takes the mystery out of AI. It shows that a chatbot is made of a few understandable ideas: turning text into numbers, attention, training by guessing the next word, and tuning for a task. With patience and a laptop, understanding them is within reach.

**A closing question:** if you could tune a small model for one specific task in your own job, what would it be?
