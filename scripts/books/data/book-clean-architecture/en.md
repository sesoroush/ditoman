## At a glance

| Item | Detail |
|---|---|
| Title | Clean Architecture: A Craftsman's Guide to Software Structure and Design |
| Author | Robert C. Martin, known as "Uncle Bob"; author of Clean Code |
| Publisher | Pearson, in the Robert C. Martin Series |
| Published | September 2017; first edition (we found no newer edition) |
| Length | 432 pages, 34 chapters in six parts, plus an appendix |
| Subject | How to divide software into parts so that it can still be changed cheaply and calmly years later |

**The idea in one line:** The heart of a piece of software is its business rules; the database, the web page and the framework are tools, and should be kept to one side so that replacing them does not touch the heart.

## What this book is, and why we picked it

Clean Code was about lines and functions: how to write code that can be read. Clean Architecture stands one step higher: how do we arrange all those functions and files?

A simple example helps. At home we plug the fridge into a socket. If the fridge breaks, we replace it and leave the wiring alone. Now imagine a house where the fridge is soldered straight onto the wires inside the wall. Every replacement means opening the wall.

Most software that "can no longer be touched" is in that state. Martin's point is that architecture means putting the sockets in the right places.

The book starts from the base: programming styles, the five design principles known as SOLID, rules for packaging code, and then the main part on architecture and boundaries. At the end it explains why it calls the database, the web and the framework "details".

We picked it because today almost every business has or commissions software, and the main cost of software is in maintaining and changing it, not in building it the first time.

## Ten lessons on software structure

> These ten lessons are Ditoman's teaching frame built on the book's parts and chapters, not quotations from it. The house, restaurant and shop examples are ours.

### Lesson 1. Good architecture means a low cost of change

In the author's view the measure of an architecture is not the beauty of its diagrams; it is how much human effort it takes to build and maintain the system.

If each new release is more expensive and slower than the last, the structure has a fault, even if the program works correctly today.

**The takeaway:** ask the team, "how much longer does adding a feature take this year than last year?" The answer is your architecture's grade.

### Lesson 2. Two values: what it does and the shape it has

Every piece of software has two values. One is behaviour: what it does today. The other is structure: how easily it can be changed tomorrow.

Managers usually see the first and want it at once. The second is invisible, but matters more in the long run. Martin says defending the structure is part of a programmer's professional duty.

**The takeaway:** urgent work always shouts louder; important work has to be put in the plan on purpose.

### Lesson 3. Programming styles are more "don't" than "do"

The book's second part reviews three main styles: structured, object-oriented and functional. The author's reading is that each takes something away from the programmer: one removes unruly jumps in the code, one removes direct dependence on details, and one removes the free changing of data.

Like traffic rules: they are limits, but those limits are what make traffic possible.

**The takeaway:** good discipline does not reduce freedom; it reduces mistakes.

### Lesson 4. The five SOLID principles: laying the bricks well

The third part explains five design principles whose initials spell SOLID. In plain words:

- Each piece of code should change for one reason only; like the accountant and the storekeeper each keeping their own ledger
- To add a feature, write new code rather than cutting open old code that works
- A replacement part must really be a replacement; like a bulb that fits the same socket
- Do not force anyone to depend on something they do not need
- Important parts should rely on an agreement, not on one particular tool

**The takeaway:** these principles are not a recipe; they are thinking tools so that tomorrow's change does not become today's breakage.

~ On Ditoman: [Book summary: Clean Code](book-clean-code.html)

### Lesson 5. Packaging has rules too

The fourth part is about components: bundles of code that are released and installed together. It asks two questions: what belongs together in one bundle, and how should bundles lean on each other?

The general answer: things that change together belong together, and dependencies must not go round in a circle. If A depends on B and B depends back on A, neither can be tested or replaced alone.

**The takeaway:** in a good warehouse, the shelves can be moved one at a time.

### Lesson 6. The dependency rule: always toward the heart

This is the centre of the book. Picture the software as several circles, one inside another. In the middle are the business rules: for instance "how loan interest is calculated" or "which order is valid". Further out are the things the application does. And in the outermost ring are the tools: the database, the web page, the text-message service.

The rule is this: code in an outer ring may know about an inner ring, but never the reverse. The rule for calculating interest must not know which database the data is stored in.

**The takeaway:** something that rarely changes should not lean on something that changes often.

### Lesson 7. Draw boundaries, and take expensive decisions later

Architecture, in the book's account, is the art of drawing lines: the rules of the business on this side, the tools on that side. The boundary is the socket.

Its great benefit is that we do not have to choose everything on day one. Which database? Which framework? One of the book's reviewers called this his main takeaway: put off decisions about details as long as possible, because the later we decide, the more we know.

**The takeaway:** a good architect keeps options open.

### Lesson 8. The database, the web and the framework are details

The sixth part carries that very name: Details. Three of its chapters say the database is a detail, the web is a detail and frameworks are details.

Many programmers find this strange, because projects usually begin by choosing exactly these. The author does not mean they are unimportant; he means they should not be allowed to decide the shape of the whole program. The framework is a servant, not the owner of the house.

**The takeaway:** use the tool, but do not build the house around it.

### Lesson 9. An architecture that says what it is for

One chapter is called Screaming Architecture. The idea is simple: when you look at the plan of a building, you know at once whether it is a library or a home. A project's folders should say the same.

If at first glance all you see is the name of a framework, and you cannot tell whether the program is a shop or a booking system, the structure is talking about the tool, not about the work.

**The takeaway:** a project's folder layout should tell the story of the business.

### Lesson 10. Testability, and the fact that boundaries are not free

When the heart of the program is separate from the tools, it can be tested in seconds, with no database and no browser. The book treats tests as part of the system itself and introduces a pattern that keeps hard-to-test parts, such as the screen, as simple and logic-free as possible.

But the book also says boundaries cost something. It has chapters on partial boundaries and on weighing the trade-off: a full boundary is not needed everywhere, and judging where is the architect's job.

**The takeaway:** every boundary is an investment; draw it where change is really likely.

~ On Ditoman: [Book summary: Refactoring](book-refactoring.html)

## The circles of clean architecture in one table

| Layer (from inside out) | What lives there | Example in an online shop |
|---|---|---|
| Core business rules | Things that are true even without a computer | Final price = item price, minus discount, plus delivery |
| Use cases | What the user does with the program | Place an order, cancel an order, track a parcel |
| Adapters | Translation between inside and outside | Turning a web form into an "order request" |
| Tools and details | What can be replaced | Database, payment gateway, text-message service, web framework |

The rule: each row may lean only on the rows above it.

## Ditoman's view: what is in it for us?

> This section is Ditoman's analysis, not the author's view.

Our first reading is entirely practical. Every software team leans on outside services: a payment gateway, a text-message provider, maps, cloud hosting. These services change; their price goes up, they stop working or a better option appears. A team that has put them behind a simple boundary switches in a week. A team that has spread their code everywhere takes months.

The second is for freelancers and young programmers. Knowing one framework is a skill with a life of a few years. Understanding structure, meaning what should depend on what, is a skill that travels with you through every language and tool, and the world market pays for it.

The third is for business owners who commission software. You do not need to read code. It is enough to ask: "if we wanted to change the payment gateway, how many days of work is it?" The answer shows the quality of the work better than any diagram or presentation.

The fourth holds outside software as well. A workshop whose whole operation is tied to one supplier or one machine is the house with the fridge soldered to the wall. Keeping the heart of the work apart from the tools of the work is a management principle.

And one caution: for a small project or a first prototype, this many layers can be too much. First build something that works and has customers; draw the boundaries where real pain is felt.

## Critique and limits

- **Organisation and a slow start:** Blaine Osepchuk, in a detailed review, says the book is poorly organised, takes long to reach its point and did not need the chapters on programming styles. Tom Hombergs, although he recommends the book, also finds its beginning and end weak

- **Few examples:** both reviewers say practical examples are scarce and the book's case study feels artificial. Anyone looking for ready code will not find it here

- **Principles as hard law:** according to Osepchuk the SOLID principles are presented as rules without exceptions, and the book says little about the economic cost and benefit of each boundary or about existing legacy systems

- **A broad definition:** Horia Coman says the book defines "architecture" so broadly that little concrete remains, and he is sceptical of the wider clean-code movement, which he sees as suited mostly to large companies. Even so, he writes that he learned a great deal from the book

- **Layers or features?** Hombergs notes that arranging code by layers does not sit fully with the Screaming Architecture idea, which wants structure to follow what the program does. The book's final chapter, written by Simon Brown, takes up this same discussion

- **The book dates from 2017:** we found no newer edition. The principles are not tied to a language or tool and have not aged, but today's discussions of cloud services and AI-assisted programming are not in it

- **Limits of this summary:** we have not read the full text. We worked from the publisher's description, the chapter list and programmers' reviews. The plain-language explanation of each principle and all the examples are ours

## Who is it for?

- Programmers moving from writing code to designing systems

- Technical leads and startup founders who want their product to remain changeable after two years

- Business owners who commission software and want to ask the right questions

- Computing students; it is better to have seen Clean Code and built one real project first

**Ditoman's conclusion:** Clean Architecture is not a manual; it is a way of thinking: know the heart of the work, keep it apart from the tools, and put off expensive decisions as long as you can. Not everyone agrees with all its details, but those three sentences are useful in any project. We follow this road together.

**A closing question:** in your own project or business, which "tool" is tied so tightly to the heart of the work that replacing it has become frightening?
