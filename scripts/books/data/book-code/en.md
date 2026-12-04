## At a glance

| Item | Detail |
|---|---|
| Title | Code: The Hidden Language of Computer Hardware and Software |
| Author | Charles Petzold |
| Publisher | Microsoft Press (a Pearson imprint) |
| Published | First edition 1999; second edition August 2022 |
| Length | Second edition: 480 pages, 28 chapters |
| Subject | How a computer is built up, step by step, from the simplest part to a program |

**The idea in one line:** a computer is not magic; it is a very large number of on-off switches stacked in layers.

## What this book is, and why we picked it

Most of us spend hours a day with a phone and a computer, yet if someone asks "what really goes on inside?" we have no answer.

Charles Petzold wrote this book for that question. He does not begin with chips and jargon. He begins with two friends who want to send each other messages at night with flashlights. Then, chapter by chapter, he adds one part: a switch, a wire, a relay, a logic gate, an adder, memory; until the reader finds they have built a simple computer on paper.

The book came out in 1999. In 2022 the author published a second edition and wrote that the first was "showing its age". The new edition, in his words, goes much deeper into how a processor works, and comes with a companion website of interactive diagrams.

We picked it because understanding the foundations makes everything else in technology easier to learn, from programming to blockchain and artificial intelligence.

## Ten lessons from inside the computer

> These ten lessons are Ditoman's teaching frame built on the table of contents and descriptions of the book, not quotations from it. The everyday examples are ours.

### Lesson 1. A code is an agreement

A code is nothing mysterious. Whenever two people agree that "this sign means that", they have made a code. A traffic light is a code. A school bell is a code.

The book begins right there: two people, two flashlights and an agreement about short and long flashes.

**The takeaway:** a computer does not "understand" anything; it only follows agreements we have set.

### Lesson 2. Two states are enough

The early chapters, with examples such as Braille, show that combinations of just two states can write anything: raised or flat, on or off.

As the number of positions grows, the number of combinations climbs fast. One position gives two states, two give four, three give eight.

**The takeaway:** a simple alphabet does not limit a rich language; two signs are enough to say everything.

### Lesson 3. The circuit, the simplest machine

The next step is taking a flashlight apart: battery, wire, bulb and switch. Electricity flows when the path is closed.

This simple circuit is the first brick of everything that follows. An open switch is zero; a closed switch is one.

**The takeaway:** "zeros and ones" in practice means no current and current.

### Lesson 4. Logic can be built from switches

Wire two switches one after the other and the bulb lights only when both are closed: that is AND. Wire them side by side and one is enough: that is OR.

So a sentence such as "if the door is closed AND the button is pressed, run the machine" can be built from wire and switches.

**The takeaway:** a machine's decisions are our everyday logic translated into circuits.

### Lesson 5. A switch that flips another switch

So far a person flipped the switch. The book turns to the telegraph and the relay: a switch opened and closed by electricity, not by hand.

This is a leap. Once the output of one circuit can flip the switch of the next, circuits can be chained together. From these relays, logic gates are made.

**The takeaway:** automation begins where the result of one step sets off the next.

### Lesson 6. Numbers, in base two

We count with ten digits because we have ten fingers. The book shows this is only a habit and that two digits will do. The number five in that system is 101.

Each of those digits is a bit. Eight bits together make a byte. Hexadecimal is just a shorter way of writing the same bits.

**The takeaway:** file sizes and internet speeds are all counts of these bits.

~ On Ditoman: [What is blockchain?](lesson01.html)

### Lesson 7. Text is numbers too

If we agree that every letter has a number, text becomes numbers as well. The book follows the path from ASCII, made for the English alphabet, to Unicode, which has room for all the world's scripts.

Persian letters appear correctly on our screens thanks to that same worldwide agreement.

**The takeaway:** pictures, sound and text are one thing to a computer: numbers, under different agreements.

### Lesson 8. Adding with gates

Now we have two things: logic gates and binary numbers. The book brings them together and, with a few gates, builds a circuit that adds two numbers. Then it shows that subtraction, with a trick, is a kind of addition.

The rest of arithmetic, such as multiplication, comes from repeating these steps.

**The takeaway:** the calculator on our phone is, deep down, just very fast adding.

### Lesson 9. Memory and a beat

A circuit that only calculates is not enough; it must also remember. The book shows that if a circuit's output is fed back into its own input, the circuit can "hold" one bit.

Put a great many of these cells together and you have memory. An internal clock is needed too, giving the beat like a conductor so that all the parts step together.

**The takeaway:** a phone's RAM is very long rows of these one-bit cells.

### Lesson 10. From processor to program

In the final part all the pieces meet: the arithmetic logic unit, registers, control signals, loops and jumps. The result is a processor that reads instructions from memory one by one and carries them out. The second edition works this through with a simple real processor, the Intel 8080, as its example.

Then come the higher layers: peripherals, the operating system and the programming languages that make writing instructions easier for people.

**The takeaway:** a program is a list of very simple instructions; its power comes from number and speed, not from the complexity of any one instruction.

~ On Ditoman: [Ethereum and smart contracts: a program that runs itself](lesson28.html)

## The book's path in one table

| Layer | Chapters in the second edition | What gets built |
|---|---|---|
| Codes and agreements | 1 to 3 | A message in two states |
| Electricity and logic | 4 to 8 | Circuit, switch, relay, gate |
| Numbers and text | 9 to 13 | Binary, bit, byte, ASCII and Unicode |
| Arithmetic | 14 to 16 | Adding and subtracting with gates |
| Memory and time | 17 to 19 | Holding a bit, a clock, memory |
| Processor | 20 to 24 | Automated arithmetic, registers, control, loops |
| Software | 25 to 28 | Peripherals, operating system, coding |

## Ditoman's view: what does this book hold for us?

> This section is Ditoman's analysis, not the author's opinion.

First, it lowers the fear. Many people see technology as the territory of "specialists" and stay out. This book shows that under all the complexity are ideas a teenager can follow.

Second, for anyone who wants to learn programming. Quick courses are plentiful, but someone who knows what goes on beneath their code finds errors sooner and picks up new tools more easily. That is a skill the world market buys, and it can be offered from anywhere.

Third, for understanding digital money. Blockchains, wallets and smart contracts all sit on these foundations: bits, numbers and instructions. Someone with that base is better at telling large claims from reality.

Fourth, a way of thinking: anything complex can be opened up layer by layer. That helps in learning accounting, economics or starting a business too.

And one practical suggestion: read this book slowly. One chapter, a pencil and paper, and draw the circuits with your own hand.

## Critique and limits

- **The first edition has aged:** the author himself says the 1999 printing was showing its age. If you get the book, the second edition (2022) is the reference; existing translations may be of the first edition

- **The middle gets heavier:** the processor chapters in the second edition are, the author says, much deeper. A reader with no background will probably need to go more slowly and patiently there. This is our reading of the contents and the author's note

- **It is not a programming course:** the book explains how a computer works, not how to write programs in a particular language. That needs another source

- **The example processor is old:** the Intel 8080 was chosen for teaching the principles because it is simple. Today's chips are far more complex, though they run on the same principles

- **Subjects not to expect:** judging by the table of contents, the book does not cover topics such as machine learning or cryptography

- **Limits of this summary:** we worked from the table of contents, the publisher's description and the author's note, not the full text. The everyday examples on this page are ours and may differ from the book's

## Who is it for?

- Anyone who wants to know what goes on inside their phone and computer, with no technical background

- Someone who has just started programming, or wants to

- School and university students looking for the big picture before specialist courses

- Managers and investors who work with technical teams and want to understand their language better

**Ditoman's conclusion:** this book makes one promise and keeps it: it leaves no step unexplained. It starts with two flashlights and arrives at the processor and the operating system, and on the way shows that understanding technology takes patience more than genius.

**A closing question:** which part of the technology you use every day is still a black box to you?
