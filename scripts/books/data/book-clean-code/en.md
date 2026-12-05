## At a glance

| Item | Detail |
|---|---|
| Title | Clean Code: A Handbook of Agile Software Craftsmanship |
| Author | Robert C. Martin, known as "Uncle Bob"; an author and signatory of the Agile Manifesto |
| First edition | August 2008, Prentice Hall (Pearson), 464 pages, 17 chapters |
| Latest edition | Second edition, September 2025, Addison-Wesley Professional; a comprehensive rewrite, according to the publisher |
| Subject | How to write code the next person can read, understand and change |

**The idea in one line:** Code that works is not finished yet; it is finished when the next person can read it and change it without fear.

## What this book is, and why we picked it

Clean Code is one of the most cited books in the programming trade. Its author has spent decades as a programmer and teacher, and the SOLID principles are credited to him.

The first edition has 17 chapters. It starts with names, functions and comments, moves on to error handling, tests and classes, and ends with several real cases of code being cleaned up step by step and a list of code smells. Its examples are in Java.

The book has devoted fans and serious critics. We put both side by side.

We picked it because programming is one of the skills that lets a person work for anywhere in the world, and in a team, writing readable code is worth as much as writing correct code.

## Ten lessons for code that gets read

> These ten lessons are Ditoman's teaching frame built on the book's chapter topics and main ideas, not quotations from it.

### Lesson 1. We write code for people

A computer runs any correct code, tidy or messy. People feel the difference: the colleague who opens the same file tomorrow, or we ourselves six months from now.

The book starts here: most of a programmer's time goes into reading existing code, not writing new code. Making reading easier makes all the work faster.

**The takeaway:** the reader of the code is its main customer.

### Lesson 2. A good name is half the work

The second chapter of the first edition is only about names. The name of a variable or function should say what the thing is and why it is there, without sending the reader off to search the rest of the code.

A simple example: a variable called d says nothing; "days until due date" says everything.

**The takeaway:** if a name needs a comment to be understood, change the name.

### Lesson 3. Small functions that do one job

The book's best-known advice is that each function should be short and do one thing, and that work at different levels, business logic and storage details for instance, should not be mixed in one function.

It is also the book's most disputed advice. Critics say that splitting too far leaves the reader lost among dozens of tiny pieces. We come back to this in the critique section.

**The takeaway:** the goal is clarity, not shortness; a good function is one you can understand at a glance.

### Lesson 4. Comments do not make up for bad code

The book is strict about comments inside code: first try to make the code speak for itself. A comment that has gone stale and no longer matches the code is worse than none.

But comments are not always bad. The reason for a decision, a warning about a consequence and the description of an interface's contract are things code alone does not say.

**The takeaway:** code says what; a good comment says why.

### Lesson 5. Tidy layout is a form of respect

Consistent formatting, meaning spacing, ordering and line length, is not decoration. When the whole team follows one rule, the eye can focus on meaning instead of shape.

**The takeaway:** the team's rule matters more than any one person's taste; agree once and let a tool apply it.

### Lesson 6. Errors are part of the design

The book gives a full chapter to error handling and another to boundaries, the places where our code meets someone else's library or service.

Both carry the same message: keep the error path separate and clear so the main logic is not buried under checks, and keep outside code behind a thin layer of our own so that a change there does not ripple everywhere.

**The takeaway:** a program can be trusted when it also has a plan for the bad day.

~ On Ditoman: [Ethereum and smart contracts: a program that runs itself](lesson28.html)

### Lesson 7. Tests are the safety net for change

Without automated tests every change is a risk, and people slowly become afraid to touch the code. With tests, the code can be tidied with confidence.

The book says test code should be as clean as the main code. The author is a well-known advocate of test-driven development, tests first and code second. That method has its own critics too.

**The takeaway:** tests are not a cost; they are the permit to change things.

### Lesson 8. One responsibility per class

The same logic as functions, at a larger scale: each class or module should have only one reason to change. A class that does everything shakes with every small change.

The second edition expands this part, with chapters on the SOLID principles, simple design and architecture.

**The takeaway:** good organisation means every change has its own obvious place.

### Lesson 9. Clean code is not written in one go

Several closing chapters of the first edition clean up real programs step by step. The message is that a first version is almost always messy; the professional part is tidying it after it works.

And not everything has to be fixed at once. It is enough to close each file a little tidier than we found it.

**The takeaway:** small, steady improvements beat a big rewrite that never arrives.

~ On Ditoman: [Book summary: The Pragmatic Programmer](book-the-pragmatic-programmer.html)

### Lesson 10. Rules are aids to judgement, not laws

The book ends with a list of smells and heuristics: signs that something in the code is probably wrong, such as duplication, vague names or a function with too many inputs.

The author himself, in his discussion with a critic, says the book claimed no final authority. The second edition also has a part on professional ethics and a chapter on working with AI tools.

**The takeaway:** learn the rule so you know where to set it aside.

## The two editions in one table

| | First edition | Second edition |
|---|---|---|
| Published | August 2008 | September 2025 |
| Publisher | Prentice Hall (Pearson) | Addison-Wesley Professional |
| Example languages | Java | Java, JavaScript, Go, Python, Clojure, C# and C |
| Structure | 17 chapters, from names to code smells | Four parts: code, design, architecture, craftsmanship |
| New | n/a | More on testing, SOLID, architecture, AI, professional ethics |
| Answer to critics | n/a | An appendix titled The Clean Code Debate |

## Ditoman's view: what is in it for us?

> This section is Ditoman's analysis, not the author's view.

First, programming is a skill without borders. Someone writing code in Tehran, Tabriz or Zahedan can work on a project whose team is spread over several countries. In such a team, others know us by our code. Readable code is our track record.

Second, for businesses. Software that only its author understands is a risk: when one person leaves, the work stops. Tidy, tested code moves the company's asset out of people's memories and into the product itself.

Third, artificial intelligence. Now that tools write a large share of code, the skill of reading, judging and tidying code is worth more, not less. Someone who knows what good code looks like gets more out of these tools.

Fourth, the idea is not only for programmers. A spreadsheet, a contract or a report is also good when the next person can understand it.

One suggestion for beginners: read this book next to another point of view, not as the only reference.

## Critique and limits

- **Splitting too far:** John Ousterhout, author of A Philosophy of Software Design, argues in a written discussion with Martin (September 2024 to February 2025) that the book's advice on function length is extreme and that very small functions become entangled. Martin replies that he would rather err on the side of decomposition, and says he has been more balanced in the second edition

- **Comments and tests:** in the same discussion Ousterhout places more value on comments, especially for describing interfaces, and sees test-driven development as encouraging short-term work; Martin disagrees on both

- **Quality of the examples:** a writer who publishes as qntm argued in a widely read 2020 essay that much of the book's example code is itself not good code, while agreeing with some of its advice

- **The first edition has aged:** its examples are Java only, in the style of those years. The publisher presents the 2025 edition as a comprehensive rewrite in several languages; for a reader today the second edition is the better choice

- **Limits of this summary:** we worked from the publisher's descriptions and contents, the author's discussion with his critic and published critiques, not the full text. We have not assessed the code examples ourselves

## Who is it for?

- Programmers who are past "it works" and want their code to be usable in a team

- Technical leads who want a shared vocabulary with their team for code review

- Managers and founders who want to understand where technical debt comes from

- For someone just starting to program, it is better read after a basic tutorial book

**Ditoman's conclusion:** we do not have to accept every rule in this book to benefit from its main question: can the next person understand this code? Good names, small clear parts, tests and steady tidying have value in almost every school of thought. On the exact dose of each, the debate among practitioners continues, and we follow it together.

**A closing question:** the last thing you wrote, whether code, a report or a spreadsheet, would you understand it yourself if you opened it again in six months?
