## At a glance

| Item | Detail |
|---|---|
| Title | Grokking Algorithms: An Illustrated Guide for Programmers and Other Curious People |
| Author | Aditya Y. Bhargava, a software engineer with a background in computer science and fine arts |
| Publisher | Manning |
| First edition | 2016, 256 pages |
| Latest edition | Second edition, 2024, 320 pages, with a foreword by Daniel Zingaro |
| Subject | The basic algorithms of programming, with more than 400 illustrations and code samples in Python |

**The idea in one line:** An algorithm is nothing to fear; it is a clear set of steps for solving a problem, and with pictures and everyday examples anyone can understand it.

## What this book is, and why we picked it

Most algorithm books open with proofs and formulas, and many readers close them in chapter one. This book takes another road: it shows each idea first with a drawing and a simple example, and only then turns to code.

The publisher says the book has more than 400 illustrations and needs no advanced maths or programming skill. The code samples are in Python.

The second edition came out in 2024. It adds two chapters on trees, updates the code to Python 3 and adds an appendix on very hard problems.

We picked it because understanding algorithms is not only a programmer's business. Search engines, route planners, film recommendations and even blockchains are built on the same few basic ideas.

## Ten lessons for solving problems step by step

> These ten lessons are Ditoman's teaching frame built on the book's contents and description, not quotations from it. The examples are ours.

### Lesson 1. Halve it every time

The book starts with binary search. Suppose we are looking for a name in a sorted notebook. We could go page by page from the start. The better way is to open the middle and each time discard the half the name cannot be in.

Done this way, a list of one billion names takes about 30 steps.

**The takeaway:** the condition is sorted data. Order buys speed.

### Lesson 2. Measure speed by growth, not seconds

The second idea of chapter one is Big O notation. It does not say how many seconds a program takes. It says how much more work there is when the data grows tenfold.

A method that works well on little data may stop working on a lot.

**The takeaway:** before choosing any method, ask: if the job became a hundred times bigger, would this still work?

### Lesson 3. Where and how to keep the data

The book sets arrays beside linked lists. An array is like numbered cinema seats: reaching any seat is instant, but fitting one more person into the middle of a row is hard. A linked list is like a treasure hunt: each note holds the address of the next. Adding is easy and finding is slow.

**The takeaway:** no structure is best in absolute terms. It depends on what we do more often: reading or adding.

### Lesson 4. Hand the big problem to a smaller copy of itself

The chapter on recursion says a function can call itself, like opening a box that holds a smaller box. Only two things are needed: a case where the work ends, and a step that makes the problem smaller.

The next chapter takes the same idea to divide and conquer, and to quicksort.

**The takeaway:** if a job looks too big, look for the smallest version of it that we already know how to solve.

### Lesson 5. Hash tables: finding without searching

A hash table is like the price list a shopkeeper knows by heart: you say the item and hear the price at once. A hash function works out from the name where the data lives.

The book also explains the uses, what happens when two items land in the same slot, and how that affects speed.

**The takeaway:** much of the speed of today's software comes from this one simple idea.

~ On Ditoman: the word hash also appears in blockchains, with a different job: [What is blockchain?](lesson01.html)

### Lesson 6. See the world as a network

A graph is a set of points with lines between them: friends and acquaintances, cities and roads, accounts and transactions. Breadth-first search starts from the nearest neighbours and finds the shortest path by number of steps.

When the lines carry weights, such as time or cost, the book turns to Dijkstra's algorithm. The second edition also adds trees, including the balanced trees that keep databases fast.

**The takeaway:** many problems are half solved once they are drawn as a network.

~ On Ditoman: [Address, network, fee: how a crypto transaction works](lesson16.html)

### Lesson 7. A good, fast answer sometimes beats a perfect one

A greedy algorithm takes the best choice available at each step. It does not always reach the best answer, but it is fast and often reaches a good one.

With a few well-known problems, such as scheduling classes and covering sets, the book shows where that is enough.

**The takeaway:** in real work, a good answer today is often worth more than a flawless one that never arrives.

### Lesson 8. Keep the small answers

Dynamic programming breaks a problem into sub-problems, writes each answer in a table and reuses it. The book's example is the knapsack problem: with limited room, what should we take to carry the most value?

**The takeaway:** do not recalculate what has been calculated once. That holds for a household budget too.

~ On Ditoman: [Where does my monthly money go?](lesson22.html)

### Lesson 9. Some problems really are hard

The second edition's appendix is about problems where an answer can be checked quickly, but no fast way of finding the best answer is known yet.

Recognising them is a skill. Someone who knows them does not spend time hunting for the perfect answer and goes for a good approximation.

**The takeaway:** knowing where not to chase perfection is half of experience.

### Lesson 10. From similarity to machine learning

The chapter on nearest neighbours starts with a simple example: is this fruit an orange or a grapefruit? Look at the few most similar samples. The same idea underlies recommendation systems, and the book uses it as a bridge to machine learning.

The last chapter lists next steps, from Bloom filters to the key exchange behind secure web connections.

**The takeaway:** this book is a door, not a destination. Many roads open after it.

~ On Ditoman: [How will AI change the future of our money?](lesson21.html)

## Each idea in everyday language

| Idea | Everyday example | Where it is used |
|---|---|---|
| Binary search | Opening the notebook in the middle | Searching sorted data |
| Big O | If the guests grow tenfold, how much more work? | Comparing methods |
| Recursion | A box inside a box | Breaking up a big problem |
| Hash table | The price list known by heart | Instant lookup |
| Graph | A map of cities and roads | Routing and networks |
| Greedy | The best choice right now | A fast, acceptable answer |
| Dynamic programming | A table of earlier answers | Optimising with limited resources |
| Nearest neighbours | Who are you most like? | Recommending and classifying |

## Ditoman's view: what is in it for us?

> This section is Ditoman's analysis, not the author's view.

First, skill. Programming is one of the skills the world market pays for, and it can be done from anywhere. The basic algorithms are a fixed part of that skill. The publisher also presents the book as preparation for technical interviews.

Second, a way of thinking. Even if we never write code, these questions serve a business: if customers grow tenfold, will today's method hold? Which job do we redo again and again that could be done once and kept?

Third, understanding the digital world. Wallets, exchanges, mobile banking and blockchains run on these same structures. Someone who knows them meets new financial tools with more awareness.

Fourth, a way of learning. The book shows that a hard subject can be started with a picture and a small example. That method works for any new skill. We follow it together.

## Critique and limits

- **An introduction, not a reference:** the book deliberately leaves out proofs and maths. For a university course or research work, a full textbook is needed after it

- **Selective coverage:** at 320 pages, many algorithms are only named in the where-to-go-next chapter rather than taught

- **Python only:** the code samples are in one language. A reader working in another has to translate them

- **The two editions differ:** the 2016 printing lacks the tree chapters and has older code. Where there is a choice, read the 2024 edition

- **Limits of this summary:** the sources we saw held only the publisher's description and cover endorsements, and we found no serious independent critique. The points above are our own assessment of the contents and description. The figure of more than 100,000 readers is the publisher's statement about the first edition

## Who is it for?

- Anyone who has just started programming and was put off by the heavy algorithm books

- Self-taught programmers who want firmer foundations or are preparing for a technical interview

- Managers, analysts and curious people who want to know how the software around them thinks

**Ditoman's conclusion:** this book shows that a few simple ideas stand behind big software: halving, breaking a problem up, keeping answers and seeing the world as a network. Learning them takes no special talent; it takes patience and good examples.

**A closing question:** which repeated task in your day would free your time if you wrote its set of steps once?
