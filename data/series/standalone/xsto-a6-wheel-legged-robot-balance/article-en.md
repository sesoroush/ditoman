# A 5 kg two-wheeled robot that jumps: how the XSTO A6 balances

A 5 kg robot stands on two wheels, jumps with its legs, leans, and rolls off a half-metre ledge without falling over. It is called the A6, and its maker is a company known until now mostly for electric wheelchairs.

In this report we look together at what the robot is, how it keeps its balance, which figures come from the company, what it still does not do by itself, and what a workshop or a university can learn from it.

The robot was back in view this week through a short video by [Interesting Engineering](https://www.instagram.com/reel/Dha8mhtAei8/); the product itself has been on show since at least October 2025.

## At a glance

- What it is: the A6, a wheel-legged robot from the Chinese company XSTO; 5 kg, with a height adjustable from 26 to 36 cm.

- What it does: balances on two wheels, jumps about 15 cm and, according to the maker, handles a 50 cm drop.

- Announced figures: top speed 4 km/h, 3 hours of use per charge, 3 hours to recharge.

- Price: $1,399 in the company's official US store (26 December 2026; list price $1,999).

- What it does not do by itself: find its own way. The maker says the robot is driven with a remote controller and that autonomous navigation is not a standard capability.

- Ditoman's view: every figure here comes from the maker, and we have seen no independent test. The good news is that a robotics learning platform has become smaller and cheaper.

## 1. Why does this matter?

A wheeled robot is fast and efficient, but a single step stops it. A legged robot climbs the step, but it is slow and power-hungry. A wheel-legged robot tries to have both: roll on flat ground and use its legs when an obstacle appears.

The idea is not new; the size and the price are. What was a final-year project for a student team at a major university a few years ago is now sold in a 5 kg box at the price of a good laptop. For a student, a technical school or a small workshop, that means easier access to a learning tool.

## 2. Who makes it?

XSTO is the brand of Zhongshan Xiaoshentong Innovation Technology, founded in 2016 in Zhongshan, in China's Guangdong province. The [company website](https://www.xsto.com/) lists electric and smart wheelchairs, self-balancing mobility devices and stair-climbing robots as its main products, and says it exports to more than 120 countries and regions. That number is the company's own statement.

This is the instructive part: a self-balancing wheelchair and a two-wheeled robot share one problem, which is keeping upright a body that naturally wants to fall. A company that solved it for carrying people has taken that knowledge into a new product.

## 3. What does the robot look like and do?

The A6 has two wheels, each joined to the body by a folding leg. As the legs bend and straighten, the robot's height changes from 26 to 36 cm. According to the [company's technical page](https://en.xsto.com/innovation-exploration-details/1.html), it has 10 degrees of freedom and 6 high-torque servo drives.

It is driven with a wireless (Bluetooth) controller from 10 to 15 metres away. A camera, a laser sensor and other sensors can be added, and the company says it is open to "secondary development", meaning programming and customisation by the buyer.

The [official store](https://www.xstomobility.com/products/wheeled-bipedal-robot-a6) names uses such as education, research, patrolling an area and companionship, and says the robot climbs 35-degree slopes.

## 4. Key numbers

| Measure | Figure | Unit | Date | Source |
|---|---|---|---|---|
| Robot weight | 5 | kg | 2026 | XSTO technical page |
| Adjustable height | 26 to 36 | cm | 2026 | XSTO technical page |
| Top speed | 4 | km/h | 2026 | XSTO technical page |
| Jump height | 15 (15.5 elsewhere) | cm | 2026 | XSTO technical page and store |
| Maximum vertical drop | 50 | cm | 2026 | XSTO technical page |
| Battery | 22.2 V, 2.5 Ah | about 55 Wh (Ditoman's arithmetic) | 2026 | XSTO technical page |
| Use per charge | 3 | hours | 2026 | XSTO technical page |
| Charging time | 3 | hours | 2026 | XSTO technical page |
| Controller range | 10 to 15 | metres | 2026 | XSTO technical page |
| Price in the official US store | 1,399 (list: 1,999) | US dollars | 26 December 2026 | XSTO store |
| Price in a media report | about 2,000 | US dollars | 11 July 2026 | autoevolution |
| Global sales of professional service robots | almost 250,000 (up 24%) | units | 2025 | International Federation of Robotics |
| Global sales of consumer service robots | almost 34.2 million (up 37%) | units | 2025 | International Federation of Robotics |

Two simple sums from Ditoman: if a 55 Wh battery runs down in 3 hours, the robot's average draw is about 18 watts, roughly an energy-saving light bulb. And if 34.2 million consumer robots are divided by a world population of about 8.2 billion, 2025 sales come to about 4 units per thousand people. Both are estimates, not official statistics.

## 5. How does it stay up?

Stand a broom upright on your palm. To stop it falling, your hand keeps moving towards the side the broom is leaning. Engineers call this the "inverted pendulum" problem, and a two-wheeled robot does exactly the same thing.

A sensor in the body continuously measures the tilt angle and how fast it is changing. The robot's computer works out how far and which way the wheels must turn to bring the base back under the centre of mass. The legs act as springs: they fold before a jump, absorb the shock on landing, and keep the body level when one wheel is on higher ground.

XSTO does not name its control method; it speaks only of "proprietary AI algorithms" for recovering balance after an impact. In university-linked examples the method is spelled out. The [technical paper on the DIABLO robot](https://arxiv.org/html/2407.21500v2) (2024), for instance, explains that its balance is kept by a classical controller built on this same inverted-pendulum model.

## 6. What does it not do by itself?

The Interesting Engineering video speaks of "the one thing it can't do by itself". We found the answer on the maker's own page: the A6 keeps its own balance, but it does not find its own way.

In the FAQ on its technical page, the company writes that the robot works with a remote controller and that autonomous navigation is not a standard capability. Balance is automatic; deciding where to go is up to a person.

A note for accuracy: the [autoevolution](https://www.autoevolution.com/news/i-m-trying-to-figure-out-what-to-use-this-self-balancing-autonomous-robot-for-it-s-still-cool-272715.html) report (11 July 2026) describes the robot as autonomous. We have gone by the maker's own statement. Autonomous navigation is possible by adding sensors and programming, but it is not in the box.

Three more things are not announced: the load the robot can carry, the type of processor, and the result of any independent test of the figures above.

## 7. Where does the world stand?

Wheel-legged robots have been built in laboratories for several years. We put two well-known examples beside the A6:

| Robot | Maker | Year | Weight | Use per charge | Note |
|---|---|---|---|---|---|
| Ascento 2 | Engineering students at ETH Zurich, Switzerland | 2020 | 10.4 kg | about 1.5 hours | 8 km/h, jumps 40 cm |
| DIABLO | Direct Drive Technology and Sun Yat-sen University, China | 2024 | 22.9 kg | up to 3 hours | carries 4 kg while standing |
| A6 | XSTO, China | 2025 | 5 kg | 3 hours | 4 km/h, jumps 15 cm |

The Ascento figures are from [New Atlas](https://newatlas.com/robotics/ascento-wheeled-legged-robot/) (12 June 2020) and the DIABLO figures from its own technical paper.

The comparison is clear: the A6 is lighter, slower and a weaker jumper than both. It was not built for records; it was built to fit on a classroom or workshop bench.

The [International Federation of Robotics](https://www.media-outreach.com/news/germany/2026/09/30/491164/global-sales-of-professional-service-robots-surge-24/) gave the bigger picture on 30 September 2026: in 2025 almost 250,000 professional service robots were sold worldwide (24% more than the year before) and almost 34.2 million consumer service robots (37% more). About 7,000 humanoid robots were sold that year. The data comes from 238 suppliers and is not projected to the whole industry.

For Iran and its neighbours we found no official figures on sales or production of wheel-legged robots, and we have not made any up.

## 8. Lesson and opportunity

Lesson one: the know-how of one product can be carried to the next. XSTO took balance control from wheelchairs to a robot. Any workshop that has gone deep in one skill can ask which other product that skill would serve.

Lesson two: read "automatic" carefully. Automatic balance is not automatic navigation. Before buying any smart device, ask which job it does by itself and which job stays with you. This is the habit taught in [five questions before buying](lesson06.en.html).

Lesson three: a maker's number is a claim until someone independent measures it. The jump height is 15 cm on one company page and 15.5 cm on another; the gap is small, but it is a reminder to read every figure with its source and date.

Opportunity: the inverted pendulum is a classic exercise in control courses at engineering schools, and its parts, a motor, a sensor and a control board, are familiar tools in robotics labs. The [Farre Iran](farre-iran-2026-technology-industry.en.html) report reviews one hundred Iranian technologies; a robotics learning platform is likewise a product whose market is schools, technical schools and universities, and building one starts with a university and a workshop working together.

## 9. Further learning

To see what robots do to work and jobs, read the [summary of Rise of the Robots](book-rise-of-the-robots.en.html) and the [summary of Human + Machine](book-human-machine.en.html).

The report [When Jobs Change](ai-future-of-work.en.html) opens the same question for Iran, and [China's high-tech surge](china-hightech-october.en.html) shows the industrial background to this story.

Ditoman's short lessons are at [Learn and earn](learn-earn.en.html).

Last updated: 26 December 2026.
