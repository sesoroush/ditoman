# One vial, 384 wells and a chemical puzzle

An AI-designed experiment failed across an entire robotic test plate. Why did chemists working with a single glass vial get the product they were looking for?

The chemists collected just [19.5 milligrams of purified material](https://cen.acs.org/business/start-ups/google-ai-robotics-carbon-carbon-coupling-synthesis/104/web/2026/12) from that vial. It was enough to change the question. Instead of asking whether the idea was worth pursuing, the researchers could now ask what had gone wrong on the plate.

In a [joint account published on 30 November 2026](https://molecule.one/posts/near-autonomous-chemical-reaction-discovery-with-gemini-and-maria), Google DeepMind and Molecule.one describe how Gemini and Maria helped them join two molecular fragments in a single vessel. It took 31 days to get from the initial research question to the results of a second round of robotic screening.

For medicinal chemists, the attraction is choice. If they can make several variations on a molecular framework, they have more candidates to compare.

The [preprint](https://doi.org/10.26434/chemrxiv.15012886/v2) had [yet to undergo peer review](https://cen.acs.org/business/start-ups/google-ai-robotics-carbon-carbon-coupling-synthesis/104/web/2026/12) when the findings were announced. Testing any potential medicine for safety and efficacy would require [further studies](https://www.fda.gov/patients/learn-about-drug-and-device-approvals/drug-development-process).

## A laboratory built to learn from failure

[Piotr Byrski and Paweł Włodarczyk-Pruszyński](https://techcrunch.com/2026/11/30/new-ai-driven-chemistry-discovery-points-the-way-to-alien-science/) met in medical school. With Stanisław Jastrzębski, they began working on automating chemistry in [2018](https://indico.cern.ch/event/1361918/contributions/5876728/). Their [early software in 2019](https://www.sunfish-partners.com/announcing-our-investment-in-molecule-one-which-offers-ai-powered-synthesis-design-for-chemists/) let chemists draw a molecule and compare different ways of making it.

@@FIG editorial/gemini-maria-ai-chemistry-one-pot-2026/robot.webp|A robot moves plates between stations. Archive photograph, cropped. [Maggie Bartlett / NCATS, NIH](https://commons.wikimedia.org/wiki/File%3ANCATS_Robots_%285964663649%29.jpg) · [Public domain](https://creativecommons.org/publicdomain/mark/1.0/)

## [Molecule.one](https://molecule.one/) and the data missing from papers

In [the company’s account](https://molecule.one/posts/how-does-it-feel-to-run-a-laboratory-used-mainly-by-an-ai), its Warsaw team ran into a problem in 2022. Published papers tend to give the most attention to experiments that worked. Models trained on that literature miss many of the paths that led nowhere. [The team](https://molecule.one/team) built a laboratory that would record both outcomes. Maria brings its software, experimental records and robotic equipment together.

## [Google DeepMind](https://deepmind.google/about/) and the choice of question

DeepMind began in 2010 and [joined forces with Google Brain in 2023](https://deepmind.google/blog/announcing-google-deepmind/). For the latest project, Google’s science team, led on this work by Vivek Natarajan, used Gemini 4 Argon. Researchers set broad priorities for the search. [Gemini and Maria proposed ten ideas](https://molecule.one/posts/near-autonomous-chemical-reaction-discovery-with-gemini-and-maria). Chemists checked their originality, the accuracy of their citations and lab safety, then picked three to test.

## One atom out, one bond in

Imagine two pieces held together by a temporary connector. Could you take out the connector and fasten the two ends directly to each other?

The pieces here come from two common families of starting materials, amines and aldehydes. After the first stage, a nitrogen atom sits between two carbons. In the next, the nitrogen leaves and the two carbons [form a direct bond](https://molecule.one/posts/near-autonomous-chemical-reaction-discovery-with-gemini-and-maria). Chemists call this kind of change to a molecule’s underlying framework skeletal editing.

The part of the molecular framework that changes

C–N–C → C–C

## Where the idea came from

[Sean Kennedy and colleagues reported in Nature in 2021](https://www.nature.com/articles/s41586-021-03448-9) that they could remove nitrogen directly from a class of amines. [Holovach and colleagues in 2023](https://pubmed.ncbi.nlm.nih.gov/36445790/) used the two stages discussed here to build a collection of compounds. In [2024, Ting Guo’s team](https://www.nature.com/articles/s44160-024-00559-9) reported another way of performing the second stage that worked with a variety of starting materials.

## What did this team add?

[The Gemini and Maria project](https://doi.org/10.26434/chemrxiv.15012886/v2) showed that, in selected cases, both stages could run in one vessel without separating and purifying the intermediate. For chemists comparing many samples, every purification step avoided could save time and work. There is a trade-off. Anything left over from the first stage can interfere with the next.

The team calls the route [G-M1-001-RA](https://molecule.one/posts/near-autonomous-chemical-reaction-discovery-with-gemini-and-maria). “One-pot” means that both stages take place in the same vessel. [Watch the team’s five-second animation.](https://molecule.one/images/blog/gemini-maria/discovery-animation.mp4)

## When zero became a clue

The search began on [2 October 2026](https://techcrunch.com/2026/11/30/new-ai-driven-chemistry-discovery-points-the-way-to-alien-science/). Given broad guidance, could a model identify a promising question to test? Ten days later, Maria [planned a 384-well screen in 30 minutes](https://molecule.one/posts/near-autonomous-chemical-reaction-discovery-with-gemini-and-maria). That was planning time alone. Running the experiments and interpreting the measurements took several more days.

@@FIG editorial/gemini-maria-ai-chemistry-one-pot-2026/team.webp|Researchers at a separate laboratory. Archive photograph, cropped. [CSIRO](https://commons.wikimedia.org/wiki/File%3ACSIRO_ScienceImage_2385_A_Laboratory.jpg) · [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/)

## Why the negative result mattered

The intermediate appeared in [65.3% of the wells](https://molecule.one/posts/near-autonomous-chemical-reaction-discovery-with-gemini-and-maria). The first stage had often worked. Yet the team detected no final product in any well. In parallel, human chemists ran an experiment designed by the AI systems. They recovered the 19.5-milligram sample at [5.2% isolated yield](https://cen.acs.org/business/start-ups/google-ai-robotics-carbon-carbon-coupling-synthesis/104/web/2026/12).

Chromatography and mass spectrometry led chemists to [an incompatibility between a solvent and a reagent](https://molecule.one/posts/near-autonomous-chemical-reaction-discovery-with-gemini-and-maria). Material needed for the second stage was being consumed in a side reaction. Both the researchers and the models had missed the problem before the experiments began.

## What the robot did

A [photograph from Maria Lab in Chemical & Engineering News](https://cen.acs.org/business/start-ups/google-ai-robotics-carbon-carbon-coupling-synthesis/104/web/2026/12) shows an [Opentrons OT-2](https://opentrons.com/products/ot-2-robot) transferring liquids. Chemists and Maria designed the next round together. Results from the second robotic screen were in by [1 November](https://techcrunch.com/2026/11/30/new-ai-driven-chemistry-discovery-points-the-way-to-alien-science/).

## How many of the 96 pairs worked?

In the [second round](https://doi.org/10.26434/chemrxiv.15012886/v2), 1,728 microlitre-scale experiments compared two routes. In the main route the team paired 12 amines with eight aldehydes, making 96 distinct pairs. Each was tested under several conditions. The number of successes depends on which conditions count.

Pairs with an estimated yield above 10%

| Conditions | Pairs |
|---|---|
| Under at least one set of conditions | 37 of 96 |
| Under the best single set for all pairs | 30 of 96 |

About 38.5% of the pairs passed the test. The yield of each individual reaction is a separate measurement. [Data source](https://cen.acs.org/business/start-ups/google-ai-robotics-carbon-carbon-coupling-synthesis/104/web/2026/12)

## What the instrument saw and what the chemists recovered

An instrument can estimate how much of a product is present in a mixture. Isolated yield measures what the chemists actually recover after separation and purification, as a fraction of the theoretical maximum. Some material can be lost along the way.

In [a separate bench evaluation of nine pairs](https://cen.acs.org/business/start-ups/google-ai-robotics-carbon-carbon-coupling-synthesis/104/web/2026/12), the team isolated three products at yields of 3.9% to 20.5%. The robotic screen still required solvent evaporation between stages. The chemists demonstrated the uninterrupted one-pot version at the bench.

## Were 39 molecules new to science?

Across the two routes, [39 of the 52 reported products](https://molecule.one/posts/near-autonomous-chemical-reaction-discovery-with-gemini-and-maria) had no exact match in two commercial catalogues, [Enamine REAL](https://enamine.net/compound-collections/real-compounds/real-database) and [Freedom Space](https://chem-space.com/freedom-space). The two catalogues served as reference points. An absent entry cannot establish who first made a molecule or whether it has any therapeutic effect.

## What would be worth repeating?

[Michigan’s Tim Cernak and Berkeley’s Richmond Sarpong](https://cen.acs.org/business/start-ups/google-ai-robotics-carbon-carbon-coupling-synthesis/104/web/2026/12) offered complementary views. Cernak saw value for drug research even at modest yields. Sarpong flagged the low yields and limited range of inputs. A chemist might need just a few milligrams for the next test. A manufacturer needs consistent quality at an acceptable cost, batch after batch.

## How much time did the 31 days save?

[C&EN](https://cen.acs.org/business/start-ups/google-ai-robotics-carbon-carbon-coupling-synthesis/104/web/2026/12) reported no cost comparison with existing routes. A fair test of speed would require comparable teams solving the same problem. [Maria’s earlier work with OpenAI in June 2026](https://openai.com/index/ai-chemist-improves-reaction/) addressed a different reaction. The timelines alone cannot tell us which model was faster.

Jastrzębski told [TechCrunch](https://techcrunch.com/2026/11/30/new-ai-driven-chemistry-discovery-points-the-way-to-alien-science/) he envisions “alien science”, in which machines explore thousands of paths humans might overlook. That remains an ambition. Here the AI [misinterpreted some papers it cited](https://molecule.one/posts/near-autonomous-chemical-reaction-discovery-with-gemini-and-maria).

## A classroom exercise for Iran

In [a 2020 paper](https://onlinelibrary.wiley.com/doi/10.1155/2020/3690781), a team including researchers at Tehran University of Medical Sciences and Tarbiat Modares University described how they organised 2,696 entries on natural substances using 16 attributes in the UNaProd database. Their project was separate. It illustrates how a team can turn scattered knowledge into comparable, searchable records.

Try this in class. Ask two groups to identify independently what each figure counts, how it was measured and the total it came from. If their answers differ, go back to the source and find out why.

Further reading from Ditoman includes [Tencent’s work on drug design](ai-drug-design-tencent-nature.en.html), [the gap between protein design and treatment](ai-protein-design-and-health-2026.en.html) and [a reader’s guide to AI Engineering](book-ai-engineering.en.html).
