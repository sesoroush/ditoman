## At a glance

| Item | Detail |
|---|---|
| Title | Computer Networking: A Top-Down Approach |
| Authors | James F. Kurose and Keith W. Ross |
| Publisher | First edition Addison-Wesley; recent editions Pearson |
| Published | First edition 2001, subtitled "Featuring the Internet"; ninth edition September 2025 |
| Length | 712 pages in the first edition; 720 pages in the ninth |
| Structure | Eight chapters in the ninth edition |
| Subject | How the internet works, layer by layer, from applications down to wires and radio |

**The idea in one line:** To understand networks, start where we meet them every day, the applications, and go down step by step to see what happens underneath.

## What this book is, and why we picked it

This is a university textbook, not a general-interest book. Its authors are two networking professors who, by their own account, have each taught the subject for more than thirty years and met in a class at Columbia University in 1979.

The book's mark is in its title: top-down. Most older textbooks began with wires and signals and reached applications last. Kurose and Ross went the other way. As they explain it, a student who starts with the web, email and video is motivated and can write a network application early.

According to the authors, the book has been translated into 14 languages. They also offer slides, video lectures, interactive exercises and Wireshark labs free on their website.

We picked it because card payments, mobile banking, blockchains and AI all ride on this network. Whoever understands the network understands the digital world better.

On this page everything is said simply, with everyday examples. You do not need to be a programmer to follow.

## Ten lessons from the layers of the internet

> These ten lessons are Ditoman's teaching frame built on the order of the book's chapters, not quotations from it. The examples are ours.

### Lesson 1. The internet is a network of networks

Chapter one gives the big picture. The internet is not one machine or one company. Thousands of separate networks, from a home network to the carriers', are joined together and talk by shared rules.

Those shared rules are called protocols. Like the manners of a conversation: first a greeting, then a question, then an answer.

**The takeaway:** the internet's strength comes from shared rules, not from a shared owner.

~ On Ditoman: [Who runs a blockchain?](lesson27.html)

### Lesson 2. Data travels in pieces

A photo or message does not go in one piece. It is cut into small pieces called packets. Each packet finds its own way and at the destination they are put back together.

Like moving house with several vans: they may take different streets and some arrive later.

From here chapter one reaches delay, packet loss and line capacity, the things we feel as a slow internet.

**The takeaway:** slowness does not always have one cause; delay, lost packets and low capacity are three different things.

### Lesson 3. Split a big job into layers

A network is too complex for anyone to design all at once. The answer is layering: each layer has one clear job and talks only to the layer above and below.

Like the post: the letter writer does not think about the lorry's route, and the driver does not read the letter.

The book walks through five layers from the top: application, transport, network, link and physical.

**The takeaway:** this is not only for networks; any big job becomes doable when split into independent layers.

### Lesson 4. The application layer: where we are

Chapter two is about what we see: the web, email, video streaming. Most follow a simple pattern: one side asks and the other, the server, answers.

Part of this chapter is DNS, the internet's phone book, which turns a site's name into a numeric address.

The ninth edition adds the newest version of the web's protocol, HTTP/3, and content delivery networks, servers that keep a copy of content near the user so it arrives faster.

**The takeaway:** when a site does not open, the fault may be in the name, the server or the path; these are not the same.

### Lesson 5. The transport layer: reliable or fast?

Chapter three compares two ways of delivering data. TCP is like registered post: it takes a receipt and resends anything lost. UDP is like ordinary post: fast and simple, with no guarantee.

For moving money or a file, reliability matters more. For a video call, speed.

**The takeaway:** in engineering as in life, we rarely get the most reliable and the fastest together; we need to know which one we need.

~ On Ditoman: [When you tap your card, how does the money move?](lesson14.html)

### Lesson 6. Congestion: the road belongs to everyone

The internet's lines are shared. If everyone sends at full speed, the network jams and nobody gets anything.

TCP has an answer: each sender starts gently, raises its speed little by little and backs off at the first sign of crowding. The ninth edition also explains newer methods that detect crowding from delay.

**The takeaway:** a shared resource lasts when each user adjusts its share to the state of the others.

### Lesson 7. The network layer: addresses and routes

Chapters four and five are about getting a packet from one side of the world to the other. Each device has an address, the IP address, and devices called routers move the packet forward hop by hop.

The book splits this in two. One part is forwarding the packet at each router, like an officer at a crossroads pointing the way. The other is deciding which route is best, like someone drawing the map of the whole city.

Today that map-drawing is done more and more by central software, and the ninth edition studies a real example from Google.

**The takeaway:** separating doing from deciding makes a system both simpler and easier to change.

~ On Ditoman: [Address, network, fee: how a crypto transaction works](lesson16.html)

### Lesson 8. The link layer: from this device to the next

Chapter six goes one step lower: how data gets from one device to its neighbour, for example from a laptop to a modem over a network cable.

Here questions like these are solved: what if two devices talk at once? How do we know an error has crept into the data?

The same chapter reaches data centres, buildings full of thousands of servers that run cloud services and AI.

**The takeaway:** every packet's global trip is made of many local steps; each must be taken correctly.

### Lesson 9. Wireless and mobile: when there is no wire

According to the authors, chapter seven changed most in the ninth edition. Wi-Fi, 5G, Bluetooth, low-orbit satellite internet and the internet of things are all in it.

Wireless is harder than wired: the signal fades, walls get in the way and devices interfere with each other. A mobile network has one more job: as we move, to hand the connection from one tower to the next without dropping the call.

**The takeaway:** the comfort of wireless is not free; behind it is careful engineering for an unstable medium.

### Lesson 10. Security has to be designed in

Chapter eight asks: in a network where data passes through dozens of intermediaries, how can we be sure nobody read or changed it, and that the other side is who it claims to be?

The answer has three parts: encryption for secrecy, digital signatures for integrity and authentication to know the other side. The padlock beside a site's address, TLS, and the Wi-Fi password scheme, WPA3, are everyday examples.

**The takeaway:** the internet was first built for trust, not for security; security was added layer by layer later, and still is.

~ On Ditoman: [How not to lose your digital money](lesson17.html)

## The eight chapters in one table

| Chapter | Subject | Everyday example |
|---|---|---|
| 1 | Computer networks and the internet | The big picture; packets, delay, layers |
| 2 | Application layer | Web, email, DNS, video streaming |
| 3 | Transport layer | TCP and UDP; reliable delivery and congestion control |
| 4 | Network layer: data plane | IP addresses and forwarding at the router |
| 5 | Network layer: control plane | Choosing routes and software-run networks |
| 6 | Link layer and LANs | Network cable, switches, data centres |
| 7 | Wireless and mobile networks | Wi-Fi, 5G, Bluetooth, satellite |
| 8 | Security in computer networks | Encryption, TLS, WPA3 |

## Which edition? What is dated?

The latest edition is the ninth, published in 2025.

- **Always valid:** the logic of layering, packets, addressing, reliable delivery and congestion control. These basics have not changed from the first edition to today

- **Dated in old editions:** technology detail. Older editions have little or nothing on HTTP/3, 5G, recent Wi-Fi, TLS 1.3 and software-defined networking

If you only want the concepts, an older edition will do. If you read for professional work, use the latest edition or the free material on the authors' website.

## Ditoman's view: what is in it for us?

> This section is Ditoman's analysis, not the authors' view.

First, a base skill. Networking sits under every digital job: web and mobile programming, security, cloud computing, data and AI. Whoever learns this base well understands each new technology faster.

Second, the learning path is within reach. The authors' video lectures, slides and exercises are free on their website. To start you need only a computer, patience and some English.

Third, a better grasp of digital money. A card transaction, a crypto transfer and a banking app are all packets travelling over these layers. Knowing what the padlock beside an address means, and why public Wi-Fi calls for care, helps us look after our own digital assets.

Fourth, for businesses. The owner of an online shop or a startup need not be a network engineer, but knowing where slowness comes from and what a server closer to the customer changes makes technical and cost decisions clearer.

And fifth, a way of thinking. Layering, shared rules and separating deciding from doing are useful in running a team or a business too.

## Critique and limits

We did not find a serious written critique of this textbook that we could cite. What follows are limits that show in the book's structure and in the authors' own explanations.

- **The physical layer is thin:** the eight chapters include no separate chapter on signals, cables and radio. A reader interested in hardware and communications needs another source too

- **Not everyone agrees with top-down:** the authors themselves say the other way is to start from the bottom. Some teachers prefer that, since each layer is built on the one below

- **It is internet-centred:** the authors say the book's focus is the internet. Other kinds of network get less attention

- **It is long and academic:** about 720 pages with many exercises and details. It is heavy for a general reader, and reading without hands-on practice is not enough

- **Companion material is not fully updated yet:** according to the authors' website, the videos are based on the eighth edition and are being updated for the ninth

- **Limits of this summary:** we have not read the full text. This page is a simple road map and does not replace the textbook, its exercises and its labs

## Who is it for?

- Students of computing, electrical engineering or IT taking a networking course

- Programmers who want to know what happens beneath their code

- Anyone heading into security, cloud computing or network administration

- Curious readers who only want to understand how the internet works; for them chapter one and the authors' free videos are a good start

**Ditoman's wrap-up:** The internet is not magic; it is a few simple layers stacked on each other, each doing one job well. This textbook shows that step by step, from the app we open every day to the wave that crosses the air. Learning it takes time, but it is a base that serves for years. We follow it together.

**Closing question:** the next time a site opens slowly, which layer do you think the problem is in?
