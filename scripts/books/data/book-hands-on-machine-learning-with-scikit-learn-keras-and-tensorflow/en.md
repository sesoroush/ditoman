## At a glance

| Item | Detail |
|---|---|
| Title | Hands-On Machine Learning with Scikit-Learn, Keras, and TensorFlow |
| Author | Aurélien Géron, machine learning consultant and lecturer; formerly at Google, where he led YouTube's video classification team (2013 to 2016) |
| Publisher | O'Reilly Media |
| First edition | March 2017 (then without Keras in the title) |
| Editions | Second: September 2019; third: October 2022, 864 pages |
| Structure | Nineteen chapters in two parts: the fundamentals of machine learning; neural networks and deep learning |
| Newer version | In October 2025 the author published a PyTorch version: Hands-On Machine Learning with Scikit-Learn and PyTorch |

**The idea in one line:** machine learning is learned by building; with real examples, short code and as little theory as needed, we start from a simple model and work step by step up to neural networks.

## What this book is, and why we picked it

This is one of the best-known practical books on machine learning. It is not a novel; it is read with a pencil and a laptop. Each chapter explains an idea, shows it in Python code and ends with exercises.

Part one works with the Scikit-Learn library and teaches the classic models. Part two uses Keras and TensorFlow for neural networks: images, text, generative models and reinforcement learning.

According to the publisher, programming experience is all that is needed to start, although the publisher itself lists the book's level as intermediate to advanced.

We picked it because machine learning sits behind much of what we meet every day: film suggestions, bank fraud detection, machine translation and smart assistants. On this page we write no code; we go through the main ideas so that they can be followed with no background.

## Ten lessons for building models from data

> These ten lessons are Ditoman's teaching frame built on the book's table of contents and description, not quotations from it. The everyday examples are ours.

### Lesson 1. A machine learns from examples, not from instructions

In ordinary programming we write the rule: "if the email contains this word, it is spam." In machine learning we hand the program thousands of labelled emails and it finds the rule itself.

The book's first chapter is a map of this territory: learning with labels, without labels and from rewards, and the usual troubles of each.

**The takeaway:** wherever we cannot write the rule but have plenty of examples, machine learning has a place.

### Lesson 2. A project starts with a question, and most of it is data

Chapter two walks through one project from start to finish: defining the problem, getting the data, looking at it, cleaning it, choosing a model, tuning it and finally launching it.

Choosing the algorithm is only one of these steps. A large part of the work is understanding and preparing the data, like a cook who spends most of the time shopping, washing and chopping.

**The takeaway:** no clever model rescues useless data.

### Lesson 3. Set the exam with unseen questions

A model that has merely memorised its practice examples falls short in the real world. This is called overfitting.

So we put part of the data aside from the start and never show it to the model, in order to test with it at the end, like a teacher who does not set the exam from the solved handout.

**The takeaway:** a model's score on data it has already seen proves nothing.

### Lesson 4. "Per cent correct" is not always a good measure

The classification chapter deals with measurement. Suppose only one in every thousand bank transactions is fraud. A model that always says "fine" is right 99.9 per cent of the time and catches no fraud at all.

So we must ask separately: how many of the real cases did it find? And of those it flagged, how many were right? The two usually trade off against each other.

**The takeaway:** before building a model, decide which mistake costs us more.

### Lesson 5. Simple models first

Before neural networks, the book gives several chapters to simpler models: linear models, support vector machines and decision trees.

A decision tree is like a game of twenty questions: it reaches an answer through a few yes-or-no questions, and we can see why it gave that answer. For tabular data, such as a list of customers or sales, these models are often enough.

**The takeaway:** a simple model we understand is a better starting point than a complex one we do not.

### Lesson 6. Several average models together beat one good model

Chapter seven is about ensemble learning. If we ask a hundred people with different viewpoints and take a vote, the answer is usually more accurate than any one of them.

A random forest is just that: a large number of decision trees, each of which has seen part of the data, voting together.

**The takeaway:** variety cancels errors, in models, in teams and in decisions.

### Lesson 7. Patterns can be found without labels

There is not always someone to label the data. The last two chapters of part one cover this: clustering, which groups similar things; spotting unusual cases; and dimensionality reduction, which condenses hundreds of columns into a few important ones.

A shop can use clustering to see how many kinds of customers it has, without knowing the kinds in advance.

**The takeaway:** sometimes the first useful job is simply to see the shape of the data.

### Lesson 8. A neural network: layers adjusted bit by bit

Part two opens with neural networks. A network is a stack of layers; each takes numbers, changes them a little and passes them to the next.

Training means this: the network guesses, we compute its error and turn all its adjustment knobs slightly towards a smaller error, millions of times. The book gives a whole chapter to the craft of training deep networks, because in practice it does not go smoothly.

**The takeaway:** a neural network is not magic; it is patient repetition of guess and correction.

### Lesson 9. Each kind of data has its own architecture

The following chapters each take one kind of data. For images, convolutional networks that see edges and textures first and shapes later. For text and anything sequential, recurrent networks and the attention mechanism. Then generative models that produce images themselves, and reinforcement learning, which learns from rewards and trial and error.

The third edition also covers diffusion models and transformers, the family behind the newest AI tools.

**The takeaway:** choose the tool to fit the problem, not the other way round.

~ On Ditoman: [How will AI change the future of our money?](lesson21.html)

### Lesson 10. A model on a laptop is not yet a product

The last chapter is about training and deploying models at scale: a model has to answer thousands of requests, be updated and stay under watch.

The book's own history teaches one more lesson. Each edition's title changed with the tools of the day, and in 2025 the author wrote a PyTorch version; yet part one, the fundamentals, stayed almost the same.

**The takeaway:** tools change, principles stay; spend more of your time on principles.

## The book's map in one table

| Part of the book | In plain words | Everyday example |
|---|---|---|
| Overview and a full project | From a question to a working model | Estimating a house price from its features |
| Classification and measurement | Which class is this, and how sure are we | Spam or a proper email |
| Linear models, trees and forests | Simple, explainable models | Scoring a customer's credit |
| Clustering and dimensionality reduction | Finding patterns without labels | Grouping a shop's customers |
| Neural networks and their training | Layers that learn by guess and correction | Reading handwriting |
| Images, text, generative models | The right architecture for each kind of data | Recognising photos, translating, making images |
| Deploying at scale | From experiment to product | A service that answers real users |

## Ditoman's view: what is in it for us?

> This section is Ditoman's analysis, not the author's view.

First, a global skill. Machine learning is a skill that knows no borders: its tools are free and open source, and a portfolio can be shown from anywhere in the world. For an Iranian programmer or student it is a route to the world job market and to freelancing.

Second, not everyone needs to build models. A manager, accountant or shop owner who understands only lessons 2 to 4 will ask better questions of a technical team or a software vendor: where did the data come from? What did you test the model on? Which of its mistakes costs more?

Third, for a small business. Most businesses' sales, stock and customer data are tabular, and the simple models of part one are enough to forecast sales or spot customers who are drifting away. The first step is keeping data regularly and cleanly, not buying costly hardware.

Fourth, the order of learning. For a beginner: Python first, then part one of this book, then neural networks. Skipping the foundations wastes time.

~ On Ditoman: [Book summary: Python Crash Course](book-python-crash-course.html) and [Book summary: AI Engineering](book-ai-engineering.html)

## Critique and limits

- **Part two's tools are no longer everyone's first choice:** the book is built on Keras and TensorFlow, while much of research and industry works in PyTorch. The author himself published the PyTorch version in 2025. Anyone starting today would do well to compare the two before buying

- **It was written before the wave of large language models:** the third edition came out in October 2022. It covers transformers and diffusion models, but working with ready-made language models and fine-tuning them belongs to the newer version

- **Code ages fast:** libraries change every few months, and part of any printed book's code will not run unchanged on newer versions. The principles of part one do not have this problem

- **"Programming experience is all you need" is optimistic:** the publisher names programming experience as the requirement, but lists the level as intermediate to advanced, and the book runs to 864 pages. Without Python and some school mathematics it is a hard road

- **Light on theory:** the book deliberately keeps theory short. For someone who wants the mathematical reasons behind the methods in depth, it is not enough by itself

- **Limits of this summary:** we have not read the full text and have not run the book's code. We worked from the publisher's pages and the table of contents, and did not rely on an independent review

## Who is it for?

- Programmers who know Python and want to move into machine learning

- Students of engineering, statistics or economics who want to see theory in real code

- Data analysts who work with spreadsheets and reports and want to go one step further

- Managers who do not want to write code but want to understand the data team's language; for them the first chapters and this summary are a good start

**Ditoman's conclusion:** this book is a workshop, not a lecture. Its lasting value is in part one: a clear question, clean data, a fair test and a simple model. The tools of part two have changed and will change again; someone who knows the foundations picks up a new tool quickly.

**A closing question:** what is there in your own work whose rule cannot be written down, but of which you have many examples?
