# What is being sold when an Nvidia chip never crosses a border?

Three documents sit on your desk. The invoice names a company in Singapore. An engineer in Malaysia signs for the server. A team in China uses it remotely. Which address would you give a bank asking where your customer is?

The example is hypothetical. The gap between addresses shows up in real accounts. In [Nvidia’s annual report](https://www.sec.gov/Archives/edgar/data/1045810/000104581025000023/nvda-20250126.htm) for the year ended 26 January 2025, Singapore accounted for $23.684 billion, or 18% of total revenue, by customer billing address. Shipments to Singapore represented less than 2% of total revenue.

[Nvidia](nvidia-yoffie-ai-economy-2026.en.html) explained that some customers centralise billing in Singapore. The gap alone establishes neither destination nor wrongdoing. In its [2026 financial report](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000021/nvda-20260125.htm), Nvidia grouped revenue by the headquarters of its direct customers. Ignoring that change could make an accounting shift look like a market shift.

On 20 December 2026, [CBS’s 60 Minutes](https://www.cbsnews.com/news/singapore-the-us-china-and-nvidia-ai-chips-60-minutes-transcript/) asked about the third address. Who actually uses the chip’s computing power? The next day, the [US House of Representatives](https://clerk.house.gov/Votes/2026382) voted 331 to zero for a bill that explicitly covers cloud access.

## Two contracts for one server

A factory buys a server. If it fails, the production manager checks the warranty. Suppose instead the factory rents computing power for a few hours to inspect production-line images. Which clause guarantees service recovery times and access to data after an outage?

The [Singapore report](https://www.cbsnews.com/news/singapore-the-us-china-and-nvidia-ai-chips-60-minutes-transcript/) describes ‘neoclouds’, companies specialising in computing power for AI. Some operate from Singapore with equipment in Malaysian data centres. Customers send tasks over a network to graphics processing units, or GPUs. The results travel back. The hardware stays put.

@@FIG editorial/ai-chips-cloud-access/summit.webp|Detail of the Summit supercomputer at Oak Ridge National Laboratory, US, 31 May 2018. Cropped archive photograph by [Carlos Jones, ORNL](https://commons.wikimedia.org/wiki/File:Summit_supercomputer_%2844552256680%29.jpg), licensed under [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/). The facility is unrelated to these cases.

During [training](https://developer.nvidia.com/blog/inference-next-step-gpu-accelerated-deep-learning/), an algorithm learns from examples. When the model assesses a new image, that is inference. A data centre might handle training while a computer beside the machine runs the finished model. Where each step runs determines what stops during an outage.

A [cloud bill](https://cloud.google.com/products/compute/gpus-pricing?hl=en) may list processing, networking and storage separately. Eight GPUs running for six hours total 48 GPU-hours. How many products were graded correctly? How much work did systems with [different memory and networks](ai-infrastructure.en.html) deliver?

## Three dates that change the story

### 19 November 2026, the rule takes effect

The [US Commerce Department’s Bureau of Industry and Security (BIS)](https://www.govinfo.gov/content/pkg/FR-2026-11-19/html/2026-23529.htm) imposed licensing requirements on certain exports, re-exports and in-country transfers of equipment to overseas data centres. One rule concerns companies with their own or their ultimate parent’s headquarters in Macau or a Group D:5 country. It applies when suppliers know a centre or linked centres provide or will provide direct or indirect access exceeding 12 million units of [aggregate total processing performance (TPP)](https://media.bis.gov/regulations/ear/772) to or for those companies.

TPP measures combined chip performance. Rental hours measure time. Changes of use may require authorisation. An exception for exclusive use in commercial recommendation systems requires reporting. Separate licensing rules with specific exceptions cover certain chip shipments to Singapore, Malaysia, Thailand, Indonesia and Brazil.

### 20 December, what television simplified

[60 Minutes](https://www.cbsnews.com/news/singapore-the-us-china-and-nvidia-ai-chips-60-minutes-transcript/) identified a distinction. The November provision in question covers data centres outside the US. That does not settle the status of every service hosted in the US. Keeping a chip outside China did not automatically make every earlier deal lawful either. [Official guidance dated 1 December](https://www.bis.gov/media/documents/faq-12.1.2026.pdf) explains that even under earlier rules, the identity of the purchaser or the primary or exclusive end user could matter. Only certain arrangements in place on 19 November qualify for a grace period until 17 February 2027. New activities do not.

### 21 December, the vote in Congress

[Bill S.6088](https://www.govinfo.gov/content/pkg/BILLS-119s6088es/xhtml/BILLS-119s6088es.html) passed the Senate on 20 December and the [House](https://clerk.house.gov/Votes/2026382) the following day. If enacted, it would give Commerce 60 days to issue final licensing rules for certain network and cloud access. Commerce would set the threshold. The November threshold cannot be assumed.

[Reuters](https://www.reuters.com/world/us-house-vote-sweeping-chips-export-control-legislation-2026-12-21/) reported that the bill was sent for signature. As of 06:30 UTC on 22 December, we found no confirmation of signature. The 60 days would run from enactment.

## What exactly did the US courts consider?

On [17 November, the US Justice and Commerce departments](https://www.justice.gov/opa/pr/joint-statement-department-commerce-and-department-justice-megaspeed-investigation) reported charges against 17 defendants across six investigations. That was a snapshot. One investigation can yield several cases with different outcomes.

These six groups of prosecutions span five federal districts. We adapted [Katherine P. Wu’s tracker](https://chipsmugglingtracker.org/cases/) as of 13 December 2026 under its [attribution licence](https://creativecommons.org/licenses/by/4.0/). All concern shipments or attempted shipments of hardware. Defendants are presumed innocent until proven guilty.

| District and case number | What the records show |
| --- | --- |
| [Central District of California](https://chipsmugglingtracker.org/cases/CS-001/), 2:25-cr-00703 | Two defendants pleaded guilty. On [12 June](https://storage.courtlistener.com/recap/gov.uscourts.cacd.986231/gov.uscourts.cacd.986231.74.0.pdf), one received a prison sentence of 12 months and one day. |
| [Middle District of Florida](https://chipsmugglingtracker.org/cases/CS-002/), 8:25-cr-00530 | In the [computing equipment case](https://www.justice.gov/opa/pr/us-citizens-and-chinese-nationals-arrested-exporting-artificial-intelligence-technology), one defendant received 57 months in prison on 22 September. Three pleaded not guilty. |
| [Southern District of Texas](https://chipsmugglingtracker.org/cases/CS-003/), 4:25-cr-00510 and 4:25-cr-00687 | The [plea agreement](https://www.justice.gov/usao-sdtx/media/1420176/dl) combines completed and attempted exports. It does not establish the value delivered. |
| [Southern District of New York](https://chipsmugglingtracker.org/cases/CS-004/), 1:26-cr-00100 | One defendant pleaded guilty in October. A [superseding indictment unsealed on 8 December](https://www.justice.gov/opa/pr/three-defendants-charged-superseding-indictment-conspiring-divert-us-technology-china) accuses three others of diverting servers. |
| [Northern District of Georgia](https://chipsmugglingtracker.org/cases/CS-005/), 1:26-cr-00221, 1:26-cr-00256 and 1:26-cr-00271 | [Two orders](https://www.justice.gov/usao-ndga/pr/chinese-national-and-two-us-citizens-charged-conspiring-smuggle-artificial) never shipped. Two defendants pleaded guilty and one pleaded not guilty. |
| [Central District of California](https://chipsmugglingtracker.org/cases/CS-006/), 2:26-cr-00618 | In [another server case](https://www.justice.gov/opa/pr/california-man-arrested-smuggling-more-300-million-export-controlled-computer-servers-china), the defendant pleaded not guilty on 5 October. We found no final judgment. |

Even the word ‘affirmed’ in an [appeals court](https://www.uscourts.gov/about-federal-courts/court-role-and-structure/about-us-courts-appeals) opinion needs context. In its [30 June decision in case 26-20005](https://www.ca5.uscourts.gov/opinions/unpub/26/26-20005.0.pdf), the Fifth Circuit upheld conditional pretrial release and vacated a bar on immigration detention. The ruling left questions of guilt and the legality of cloud rentals untouched.

We found no blanket ruling on cloud rentals in these public cases. Our review was selective.

## Why did boards and banks get involved?

New York prosecutors allege that some orders were for Singapore’s Megaspeed and its customers. The [indictment](https://www.justice.gov/opa/pr/three-defendants-charged-superseding-indictment-conspiring-divert-us-technology-china) charges three individuals. In a [9 December statement](https://megaspeed.ai/news-announcement.html), Megaspeed said that one defendant whom prosecutors said acted on its behalf had never been an employee or been authorised to act for it. A [separate Singapore investigation](https://www.reuters.com/legal/litigation/singapore-has-legal-basis-action-against-megaspeed-minister-says-2026-12-21/) expanded to three more companies on 21 December. The allegations remain unproven.

[Nvidia’s quarterly report](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000101/R17.htm) describes eight civil actions filed between 9 November and 8 December. What were investors told? How did directors oversee risk?

| Court | Issues and case numbers in Nvidia’s filing |
| --- | --- |
| [US District Court, Northern District of California](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000101/R17.htm) | Two proposed disclosure class actions, 5:26-cv-13448 and 3:26-cv-14120. Two oversight suits brought on the company’s behalf, 3:26-cv-13596 and 3:26-cv-14131. |
| [Santa Clara County Superior Court](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000101/R17.htm) | Case 26CV509582 concerns disclosures in a debt offering. Two oversight suits carried provisional numbers TC26-4766 and TC26-4801. |
| [Delaware Court of Chancery](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000101/R17.htm) | In 2026-1621-KSJM the plaintiff sought independent board oversight of export compliance. The filing records no ruling granting that request. |

[Nvidia says](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000101/nvda-20261025.htm) it announced a standing board committee on export compliance and global trade risk on 17 November. That announcement preceded the Delaware complaint of 4 December.

[Reuters reported on 4 December](https://www.reuters.com/business/finance/new-us-chip-curbs-prompt-tighter-bank-scrutiny-asia-ai-data-centre-financing-2026-12-04/) that banks were scrutinising borrowers more closely, delaying some Asian data centre loan syndications. [CoreWeave’s multiyear contracts](https://s205.q4cdn.com/133937190/files/doc_financials/2025/q4/CoreWeave-Inc-FY25-10-K-7.pdf#page=7) illustrate the concern. Customers commit to paying for reserved capacity even if they use less. Ditoman suggests lenders check each contract. Must customers pay if the provider cannot deliver?

## What a camera misses when a pistachio rolls

A pistachio rolls along a conveyor belt. For a moment the split in its shell faces down. What does the camera see? A single frame can make the shell look closed.

[Mohammad Rahimzadeh and Abolfazl Attar](https://arxiv.org/pdf/2005.03990) of Iran University of Science and Technology and Sharif University of Technology investigated this problem. Their [2021 study](https://arxiv.org/abs/2005.03990) labelled 3,927 pistachios in 423 images. To test the counting method, the researchers tracked 561 moving nuts in six videos totalling 167 seconds. This counting study cannot predict a commercial machine’s performance.

### A test Ditoman proposes for Iranian buyers

Imagine two systems inspecting 1,000 nuts on a [pistachio processing line](pistachio-ai.en.html). Both score 98% accuracy. One rejects 20 good nuts. The other lets 20 that fail the contract specifications into the shipment. Identical error rates conceal different costs, from rework to a possible returned shipment. These figures are illustrative.

Ask the [systems integrator](ai-integrators.en.html) to report both errors separately across several shifts, using your own produce and samples withheld from training. Compare on-site and cloud processing by cost per thousand verified decisions, downtime and the number of complaints upheld.

### Why does this matter for an Iranian contract?

Iran and China both appear in column D:5 of the [official country table](https://www.bis.gov/regulations/ear/740). Under [proposed section 1758A(b)(4)(G)](https://www.govinfo.gov/content/pkg/BILLS-119s6088es/xhtml/BILLS-119s6088es.html), applicants for certain chip licences would have to list remote end users based in Iran or whose ultimate parent is headquartered there.

Neither text alone determines the rules for particular software or services. Have a specialist review the goods, services, parties, intended use and other applicable rules before committing funds.

## If the service stops tomorrow, who answers?

Even a [small business](ai-small-business.en.html) can run a drill. Have the vendor trace an order from data entry to complaint for production, technology and finance managers. Ditoman recommends documenting four answers in a contract appendix.

- What are we buying? Identify the equipment owner, processing location, subcontractors, end user and whoever checks licensing requirements.
- Who keeps work going if the [connection fails](internet-down-digital-resilience.en.html)? Test recovery time, manual procedures and data retrieval in a drill. Establish what happens to advance payments.
- Which model version made the mistake? For disputed decisions, record the essential inputs, model version and human review outcome. Minimise personal data and set a retention period.
- Who can reverse the decision if a complaint succeeds? Assign responsibility and deadlines for reviews, invoice corrections and compensation.

### Where to take a concern

Preserve contracts, invoices and legally permitted records. Pursue commercial disputes in writing through support and contractual procedures. For a federal case, search [PACER](https://pacer.uscourts.gov/find-case) using the table’s case number. Check the date and substance of the latest ruling. Some documents [carry a fee](https://pacer.uscourts.gov/pacer-pricing-how-fees-work).

Use the [confidential BIS form](https://www.bis.gov/forms/confidential-enforcement-lead-tip-form) to report suspected US export violations. To comment on the rule itself, the [official notice](https://www.govinfo.gov/content/pkg/FR-2026-11-19/html/2026-23529.htm) gives a deadline of 19 January 2027 and reference BIS-2026-0628 on the [regulatory portal](https://www.regulations.gov/). Keep confidential customer information out of public comments.

## Ditoman’s view on the right to challenge a decision

Measuring only speed and chip counts overlooks unresolved errors. Imposing the cost of high-risk oversight on small projects could drive [universities](universities-in-the-age-of-ai.en.html) and small workshops out first.

## What is worth competing for?

Drawing on the [OECD AI Principles](https://www.oecd.org/en/topics/ai-principles.html) and the [US National Institute of Standards and Technology’s risk management framework](https://www.nist.gov/itl/ai-risk-management-framework), Ditoman proposes a common minimum standard for buyers and sellers across borders. Small projects can test three commitments.

### Before granting access

Identify users and purposes. Before a contractor passes access on, check the new user and purpose. Providers should be able to suspend that particular access temporarily if they see signs of misuse and document their reasons for independent review. For inventory forecasts, accuracy checks and a way to undo decisions may suffice. Decisions affecting livelihoods or creditworthiness warrant independent assessment and [human authority to intervene](ai-neuralese-human-oversight.en.html).

### After the first mistake

Route reports to someone who can stop dangerous use. Explain how to appeal and when to expect a reply. Publishing anonymised error rates, correction times and the share of decisions overturned on appeal helps future buyers assess providers.

### For projects serving the public

Universities could allocate computing time transparently among low-risk projects using authorised data and [share test results with other researchers](fei-fei-li-open-ai-science-tiered-openness.en.html). Consider weather forecasting. On 25 February 2025, the [European Centre for Medium-Range Weather Forecasts](https://www.ecmwf.int/en/about/media-centre/news/2025/ecmwfs-ai-forecasts-become-operational) put its AI model into operation alongside its physics-based model. It reported improvements of up to 20% on selected measures, including tropical cyclone tracks. The improvement varied by measure.

A trade association could start with three volunteer workshops. Each would log both types of error, downtime and complaint resolution times without disclosing customer information. Within a month, buyers would have evidence beyond a sales pitch.

Back to that pistachio. If the grower questions a lower price tomorrow, can someone retrieve the image, review the grade and correct any error before payment? That is where AI proves its worth to the grower.
