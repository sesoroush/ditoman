# Can AI Spot a Lie in a Video?

One pause, three measurements and a simple lesson: timing an answer is not the same as detecting a lie


## At a glance

- December 11, 2026: OpenAI introduced GPT-6.3 Astra, a model that takes in the sound and pictures of a video directly and can revisit parts of it.
- A widely shared image puts a 5.1-second counter next to Mark Zuckerberg's face and presents his pause as a sign of concealment. We could not confirm that the tool behind it is an official OpenAI product.
- Ditoman's measurement of the hearing audio gives three different numbers: 1.5 seconds from the end of the question to the first "um", 5.2 seconds from "um" to "no", and 6.7 seconds from the end of the question to "no".
- In 14 experiments with 7,565 participants, listeners rated slower answers as less sincere. That measures the listener's impression, not lying.
- A research model for detecting deception from sound and video was correct 70.52 percent of the time in one test and 55.08 percent in another. In a two-way problem, random guessing gives about 50 percent.
- "The first iPhone was five months late" is another clipped-video story: the gap between the two markets was 133 days, and Steve Jobs said "in the U.S." in the same sentence.

## 1. A pause everyone saw

April 10, 2018. A joint hearing of the U.S. Senate Judiciary and Commerce committees on Facebook, social media privacy and the use and abuse of data. Senator Dick Durbin asked Mark Zuckerberg whether he would be comfortable sharing the name of the hotel where he had stayed the night before. He paused and said, "Um, uh, no." ([Senator Durbin's page with video and audio](https://www.durbin.senate.gov/newsroom/press-releases/durbin-questions-facebook-ceo-mark-zuckerberg))

Watch only those seconds and it is tempting to look for signs of concealment. But the question was about willingness to share, not about a fact. Zuckerberg never named a hotel, so there was no claim to check against a booking record.

Ditoman does not judge that hearing or the speaker. We chose this example because the pause is familiar to everyone and you can check our measurement yourself.

AI can time a pause. A pause alone cannot establish that someone lied.

## 2. Where do we start the clock?

On the official audio, the last word of the question ends about six seconds in. The first "um" begins at 7.5 seconds, a second "uh" comes at about 11.7 and "no" starts at 12.7. Each of these can serve as the start of the clock, and each gives a different answer:

| From | To | Seconds |
|---|---|---|
| End of question | "um" | 1.5 |
| "um" | start of "no" | 5.2 |
| End of question | "no" | 6.7 |

Times are approximate and are Ditoman's own measurement of the hearing audio; our fact-checking could not re-listen to the original independently, so one more listen is needed before publication. The Irish outlet TheJournal.ie described the same pause as a full eight seconds ([TheJournal.ie report](https://www.thejournal.ie/zuckerberg-facebook-data-3951393-Apr2018)). The spread matters more than any single number: "response time" has a definition, and whoever builds the tool chooses it.

The next question asked whether he would share the names of people he had messaged that week. His answer was more direct: he would probably not choose to say so publicly ([NPR transcript](https://www.nhpr.org/2018-04-10/lawmakers-question-facebook-founder-mark-zuckerberg-about-data-privacy-lapses)). There too, words came before the "no", so a "pause" is not always empty silence. We have not measured the timing of that answer.

The 5.1 seconds on the shared image is close to the "um"-to-"no" span, and sounds are audible in that interval. A single frame cannot tell us where its creator started the clock or how the video was edited.

## 3. What does face analysis actually measure?

OpenAI introduced GPT-6.3 Astra on December 11, 2026. It is available in ChatGPT and Codex on paid plans and through the API as gpt-6.3-astra, and it takes in audio and video directly rather than converting them to text and still frames first ([Unite.AI report](https://www.unite.ai/openai-launches-gpt-6-3-astra-with-native-audio-and-video-perception/)). In the API, developers use a video_read tool, and the model decides which parts of the video to request ([OpenAI developer guide](https://developers.openai.com/api/docs/guides/tools-video-understanding)).

OpenAI itself cautions that the model may inspect only parts of a recording, can miss brief events, and that timestamps, transcriptions and speaker labels may be inaccurate ([OpenAI Help Center](https://help.openai.com/en/articles/20001708-analyze-uploaded-videos-with-video-understanding)).

For faces, tools such as [Google's MediaPipe](https://developers.google.com/edge/mediapipe/solutions/vision/face_landmarker) estimate about 478 three-dimensional landmarks. They can tell you how far the lips part or how the eyelids move in each frame. How far the lips part does not tell you which words were spoken, let alone whether they were true.

"Lie detector" demos typically weight several signals (response time, vocal pitch, lip and eyelid movement) and output a score from zero to 100. This is Ditoman's analysis, not a claim about a specific product: such a score is a weighted sum of chosen signals, not a probability of lying. A score of 87 out of 100 cannot be read as an 87 percent chance of a lie.

## 4. Why does silence sound suspicious?

Imagine asking a friend, "Did you like the food?" Once, the answer is an instant "yes". Another time they wait several seconds and then say the same word. Which do you believe more?

Ignazio Ziano and Deming Wang ran 14 experiments with 7,565 participants in total (members of the public in the U.S. and U.K. and French students) and found that listeners judged slower replies as less sincere ([abstract at James Cook University](https://researchonline.jcu.edu.au/65230/); [APA release](https://www.apa.org/news/press/releases/2021/02/answer-quickly)). According to Psychology Today's summary, in one experiment a delay of about five seconds lowered average sincerity from 3.84 to 2.44 on a seven-point scale, and raised the share who judged the speaker guilty from 40 to 73 percent ([Psychology Today](https://psychologytoday.com/ie/blog/questions-character/202107/the-slower-you-respond-the-less-truthful-you-appear)).

What matters for us: the researchers measured the listener's impression. The effect shrank when the delay could be explained by mental effort or when the answer was socially undesirable,. So how we read a pause depends on context, and knowing that helps us judge more carefully. That is where learning helps.

A scientific review by Vrij, Hartwig and Granhag in the Annual Review of Psychology (2019) likewise found that common beliefs about nonverbal cues to deception are largely mistaken, and that people are not good at spotting lies from behaviour ([abstract](https://researchportal.port.ac.uk/en/publications/reading-lies-nonverbal-communication-and-deception/); [Language Log summary](https://languagelog.ldc.upenn.edu/nll/?p=50676)). The book [The Culture Map](book-the-culture-map.en.html) adds a reminder: in high-context cultures much of the message goes unsaid and is read from tone and situation, so a pause or a "no" does not mean the same thing everywhere.

## 5. What changes outside the test setting?

Xiaobao Guo and colleagues tested a model that combines sound, facial images, gaze and facial movements ([arXiv:2405.06995](https://arxiv.org/abs/2405.06995)). The result depended on which recordings were used:

| Test | Atten-Mixer accuracy |
|---|---|
| Trained and tested on courtroom footage | 70.52% |
| Trained on courtroom footage, tested on one of the laboratory sets | 55.08% |

The scale runs from 0 to 100 percent, and in a true/false problem random guessing gives about 50 percent. The paper's best combination averaged about 58.6 percent across cross-domain tests (numbers from version 3 of the paper, tables 1 and 4).

These are percentages of correct answers by a research model in two specific tests. They say little about Astra's accuracy or about any individual speaker. The message is plain, though: a method that works in one setting loses ground when the setting changes.

Even when a document proves a statement wrong, one question remains that no tool answers: did the speaker know it was wrong at the time?

## 6. Five companies, five different jobs

Finding a quote, authenticating a file and assessing deception are separate tasks. The sources below offer no common test that would crown a best "lie detector". This comparison relies only on capabilities each company has documented.

| Company and tool | What the documentation says | Note for users |
|---|---|---|
| OpenAI, GPT-6.3 Astra | Direct audio and video understanding; revisits parts of a video | Check suggested timestamps against the original recording |
| Google, Gemini and MediaPipe | Gemini samples video at one frame per second by default, with a custom rate; MediaPipe returns facial landmark coordinates | Fast motion needs a higher rate ([Gemini docs](https://ai.google.dev/gemini-api/docs/video-understanding)) |
| Microsoft, Azure AI Video Indexer | Persian (fa-IR) appears in its supported-language list ([language table](https://learn.microsoft.com/azure/azure-video-indexer/language-support)) | Test names, numbers and negations on your own real recordings |
| TwelveLabs, video search | Search across speech, scenes and on-screen text ([docs](https://docs.twelvelabs.io/docs/concepts/modalities)) | Good for finding the moment a product first appears, not for judging people |
| Deceptio.ai | The vendor describes linguistic analysis of spoken and written communication for credibility assessment ([listing](https://www.carahsoft.com/deceptio.ai)) | A vendor claim; we did not test it on Persian interviews |

Ditoman's suggestion before buying: give a few Persian interviews to two people and have them mark statements and timestamps independently. Then count how many statements each tool misses and how often it assigns a quote to the wrong speaker.

## 7. Was the first iPhone five months late?

On January 9, 2007, in San Francisco, Steve Jobs introduced the iPhone. He said it would ship in June in the U.S., and that he hoped it would reach Europe in the fourth quarter and Asia in 2008 ([keynote transcript](https://singjupost.com/steve-jobs-iphone-2007-presentation-full-transcript/); [Apple press release](https://www.apple.com/newsroom/2007/01/09Apple-Reinvents-the-Phone-with-iPhone.html)). Cut the video right at "June", put the November launch beside it, and a five-month delay appears.

Apple's annual report records that it began shipping iPhone in the U.S. on June 29, 2007, and in the U.K. and Germany on November 9, 2007 ([Apple Form 10-K, SEC](https://www.sec.gov/Archives/edgar/data/320193/000104746907009340/a2181030z10-k.htm); [Apple's U.K. sale announcement](https://www.apple.com/newsroom/2007/11/06iPhone-on-Sale-This-Friday-Night-at-Apple-O2-and-Carphone-Warehouse-Retail-Stores-in-the-UK)). The gap between those dates is 133 days, about four and a half months, and between two different markets. Keep the geography in the quote and the apparent delay disappears.

The lesson: a recording makes a promise harder to deny. It can also restore the condition that a short clip left out. We wrote about a related risk in [The CEO's Voice, But Not the CEO](deepfake-ceo.en.html).

## 8. Which word should you listen for in a Persian interview?

This is a hypothetical example, not a report of a real case. Suppose a factory manager says: "If the second line opens, annual capacity will reach 100,000 units." Hold on to the word "if". First check that the second line has opened, then check the rated capacity. Sales figures answer a different question.

It is the habit taught by books such as [How to Lie with Statistics](book-how-to-lie-with-statistics.en.html), [The Data Detective](book-the-data-detective.en.html) and [Factfulness](book-factfulness.en.html): before believing or rejecting a claim, ask "How do I know this, and how sure am I?" ([The Scout Mindset](book-the-scout-mindset.en.html)).

## 9. The Ditoman view

The good news is that we have a new tool. Searching a two-hour session and landing on the right minute saves a great deal of time for Iranian students, researchers and journalists, provided we treat the tool as a stopwatch, not a judge.

Five simple habits to start today:

- Ask what the tool actually measures: timing, tone, lip movement or text.
- Check suggested timestamps against the original file.
- Read the full text before and after the clip, and keep the conditions ("if", "in the U.S.").
- Before trusting a tool, test a Persian sample with two independent annotators.
- Use the tool to find the moment, not to judge the person.

A suggestion for Iranian universities and knowledge-based companies: no shared benchmark has yet been published for evaluating video tools on spoken Persian. An open set of Persian interviews with accurate transcripts and timestamps, reviewed independently by several people, would help Persian-language research and build scientific credibility. Iran has strong analytical and mathematical talent, and building such a benchmark puts it to work at very low cost. (This is Ditoman's proposal, not a report of an existing project.)

Keep going: [Ditoman Fact Check](fact-check.en.html), [When AI Stops Speaking Human](ai-neuralese-human-oversight.en.html), [Universities in the Age of AI](universities-in-the-age-of-ai.en.html), [When Jobs Change](ai-future-of-work.en.html), [The Last Human Privacy](brain-computer-interface-mental-privacy.en.html) and [Learn to Think Better](learn-to-think-10-skills-10-books.en.html).

Read, learn and earn: [free Ditoman lessons](learn.en.html) and [Learn and Earn](learn-earn.en.html).

## Frequently asked questions

### Can AI detect a lie from video?
It can measure timing, sound and facial movement, but a pause, a tone or a lip movement alone is not a reliable sign of lying. Research also shows model accuracy drops when the test set changes.

What can GPT-6.3 Astra do with video?
It takes in the sound and pictures of a video directly and revisits parts of it. OpenAI warns that timestamps, transcription and speaker identification may be inaccurate.

### Why does a pause before answering look suspicious?
In 14 experiments with 7,565 participants, listeners rated slower answers as less sincere. That measured the listener's impression, and the effect was smaller when the delay could be explained by thinking.

What should I do before trusting a video-analysis tool?
Test your own Persian sample with two independent annotators, check timestamps against the original file, and read the full context.

###
