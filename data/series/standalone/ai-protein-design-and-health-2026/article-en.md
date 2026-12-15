# Have ChatGPT and Claude learned the language of proteins?

Two new studies suggest that general AI models may recognise biological patterns as well as write text. That does not mean drug discovery has arrived. The gap between a lab result and a safe treatment for people is still long. [SingularityHub report](https://singularityhub.com/2026/12/10/chatgpt-and-claude-show-startling-signs-theyve-picked-up-the-language-of-biology/)

## 1. What a protein is and why it matters

Proteins are molecules built from amino acids, and their three-dimensional shape is tied to what they do. Haemoglobin carries oxygen, insulin carries the signal that regulates blood sugar, and enzymes make the body's reactions possible. [2024 Nobel Prize in Chemistry](https://www.nobelprize.org/prizes/chemistry/2024/press-release/)

Three different problems should not be confused:

- **Sequence prediction:** guessing the next amino acid in a chain.
- **Structure prediction:** estimating a protein's three-dimensional shape, as [AlphaFold](https://www.alphafold.ebi.ac.uk/) does.
- **Protein design:** proposing a new molecule with a desired property, which then has to be tested.

## 2. Two findings, two different measures

**Claude: patterns in a biological language.** In a report published on 16 November, two Claude models, Fable 5.2 and Opus 5.5, were tested on 668 little-studied bacterial and archaeal proteins. Fable 5.2 predicted the next residue correctly about 54 percent of the time, against roughly 9 percent on scrambled sequences, a gap of 45.1 points. [Researchers' report](https://xinmingtu.cn/blog/2026/claude-opus-5-5-protein-sequences/) [test details](https://github.com/XinmingTu/LLM-bioseq-probe/blob/main/docs/findings.md)

On this test it beat several open specialist models, including ProGen3-3B and ProtGPT3-10B, but not all specialist models. It is not yet clear how much of this comes from training data, and the report has not been independently peer reviewed.

**GPT-6.2: from design to the lab.** On 24 November OpenAI reported that a pre-release GPT-6.2, working with specialist tools, designed 322 small proteins. The partner lab, Onava, tested them: 35 showed evidence of binding, 10.9 percent, and at least one candidate bound each of five drug targets. [Research & Development World](https://www.rdworldonline.com/proteins-based-on-gpt-6-2-designs-bind-to-five-targets-in-lab-tests/) [OpenAI report](https://openai.com/index/gpt-6-models-demonstrate-intrinsic-protein-design-capabilities/)

The 54 percent and the 10.9 percent measure different things and should not be compared directly. OpenAI itself says binding is only one step: it still needs to show what the proteins do, how selectively they bind, and whether they can be made practically.

@@FIG editorial/ai-protein-design-and-health-2026/lab2.jpg|A researcher in the laboratory; archive photo from the US National Cancer Institute (2005, public domain). It is not from the experiments in this story.

## 3. From prediction to medicine: a long road

A lab result has to pass independent confirmation, human clinical trials and regulatory approval. A real example of this path is a small molecule for pulmonary fibrosis, discovered with generative AI, which was reported in a randomised phase 2a trial. That is clinical progress, not market approval. [PubMed record](https://pubmed.ncbi.nlm.nih.gov/40461817/)

Another example is an engineered enzyme that breaks down PET plastic, reported in Nature in 2020. That work predates these language models and should not be seen as their product. [Nature paper](https://www.nature.com/articles/s41586-020-2149-4)

## 4. Market and investment

In November 2026, Isomorphic Labs, the AI drug-design company within Alphabet's group, announced it had raised $5 billion in a Series C round led by Sequoia and Greenoaks. [HPCwire report](https://www.hpcwire.com/aiwire/2026/11/17/isomorphic-labs-announces-5b-series-c-funding/)

In January 2024 the company announced collaborations with Eli Lilly and Novartis with potential milestone value close to $3 billion. Funds raised, contract ceilings and actual revenue are three different things. [TechCrunch report](https://techcrunch.com/2024/01/07/isomorphic-inks-deals-with-eli-lilly-and-novartis-for-drug-discovery)

## 5. Safety and regulation

An AI-discovered drug must still pass the same safety and efficacy tests. The US Food and Drug Administration has published guidance on using AI in drug development, stressing data credibility and responsible use. [FDA guidance page](https://www.fda.gov/about-fda/center-drug-evaluation-and-research-cder/artificial-intelligence-drug-development)

## 6. Teaching note: who should care?

- **Students and researchers:** learn molecular biology basics, statistics, data literacy and how to evaluate scientific sources.
- **Patients:** distinguish early research, clinical trials and licensed medicines. For treatment decisions, consult a doctor and reliable sources.
- **Iran's pharmaceutical industry:** university–industry cooperation, high-quality data and documentation can create opportunities.
- **Entrepreneurs and investors:** check data quality, real customers, validation costs and intellectual property, not only the excitement around models.

## Books for further reading

- **The Machinery of Life** by David S. Goodsell (Springer, 2009): molecular machines and cell structure, explained visually. [publisher](https://link.springer.com/book/10.1007/978-0-387-84925-6)
- **Deep Medicine** by Eric Topol (Basic Books, 2019): AI in medicine and the human relationship between doctor and patient. [publisher](https://www.hachettebookgroup.com/titles/eric-j-topol/deep-medicine/9781541644632/)
- **The Song of the Cell** by Siddhartha Mukherjee (Scribner, 2022): how we came to understand the cell and cell-based treatments. [publisher](https://www.simonandschuster.net/books/The-Song-of-the-Cell/Siddhartha-Mukherjee/9781982117351)
- **The Gene: An Intimate History** by Siddhartha Mukherjee (Scribner, 2016): the history of genetics and its scientific and ethical consequences. [publisher](https://www.simonandschuster.com/books/The-Gene/Siddhartha-Mukherjee/9781476733500)

## Ditoman's view

The future lies in linking human knowledge, AI and reliable evidence. Language models may help biological research, but a real medicine still has to pass testing, expert review and regulation. To learn how to check any scientific claim, start with [Ditoman Learn](learn.en.html).
