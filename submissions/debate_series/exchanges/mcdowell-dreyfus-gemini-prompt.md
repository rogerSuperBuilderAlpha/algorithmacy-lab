# Gemini Deep Research prompt: McDowell / Dreyfus

For the third series post (proposed order; it is row 11 in the full tracker). Prepared 2026-11-29. Roger asked for a prompt to feed to Gemini Deep Research, with the output shaped like the live Longino/Kitcher post ("Are texts knowledge?", full text in [`../longino-kitcher/SOURCE_POST.md`](../longino-kitcher/SOURCE_POST.md)). The model for this prompt's own shape is [`goldman-kitcher-gemini-prompt.md`](goldman-kitcher-gemini-prompt.md).

**How to use.** Copy everything between the two `PASTE` lines into Gemini Deep Research. Nothing else in this file needs to go in. The prompt is self-contained.

**After Gemini answers.** Treat the output as a draft, not a source. Check every quotation, page number and DOI against the paper. The repo's citation rules are in [`../TEMPLATE.md`](../TEMPLATE.md). Supporting research notes (what is documented and what is not, from a first pass) are in [`mcdowell-dreyfus-brief.md`](mcdowell-dreyfus-brief.md). Update the tracker when the draft is checked.

**Known limits that shaped the prompt.** The 2005 APA address sits on JSTOR / the APA member site, and the four 2007 *Inquiry* pieces are behind the Taylor & Francis paywall. A shorter 2006 *Topoi* version of Dreyfus's opening argument is also paywalled (Springer). The 2013 Schear volume is a Routledge book. No open full text of the primary 2005-2007 pieces was confirmed in the first pass, so the prompt tells Gemini to say when it only saw an abstract, and to flag every paywalled source it could not read in full. The first pass did not read any of the 2005-2007 full texts.

=== PASTE FROM HERE ===

# Task

You are a research assistant helping a doctoral candidate write one Substack post in a series. Produce a single, finished, source-checked draft of the post, plus an APA 7 References list and a short verification log. Use deep research: find and read the primary papers, then write the post.

The post covers one paired exchange in philosophy: the 2005-2007 debate between John McDowell and Hubert L. Dreyfus on whether skilled, embodied coping is conceptual all the way out, or rests on a pre-conceptual background. It must follow the exact structure of an existing, published model post (described section by section below).

## 1. The exchange to cover

The debate opens with Dreyfus's 2005 APA Pacific Division presidential address and is then staged, in four alternating pieces, in *Inquiry* 50(4), August 2007. A 2013 edited volume returns to the dispute with new essays by both authors and a wider set of commentators. The *Inquiry* issue is the structural twin of the series' first post (four pieces, one issue, two replies). The post must say plainly that the 2007 issue is four pieces, preceded by a 2005 address, not a two-person article pair.

Primary pieces, in historical order:

1. Dreyfus, H. L. (2005). Overcoming the myth of the mental: How philosophers can profit from the phenomenology of everyday expertise. *Proceedings and Addresses of the American Philosophical Association, 79*(2), 47-65.

   No DOI was found in Crossref for this article. It is the published text of Dreyfus's APA Pacific Division presidential address. The official 2005 Pacific Division program lists the address for Friday, March 25, 2005, 7:00-8:00 p.m., Grand Ballroom, under a different title: "How Analytic Philosophers Can Profit From What Continental Philosophers Say About Everyday Skillful Coping." Use the 2005 published title and pages for citation. Mention the program title only if you are explaining the occasion, and do not treat the program title as the published title.

2. McDowell, J. (2007). What myth? *Inquiry, 50*(4), 338-351. https://doi.org/10.1080/00201740701489211

3. Dreyfus, H. L. (2007). The return of the myth of the mental. *Inquiry, 50*(4), 352-365. https://doi.org/10.1080/00201740701489245

   Crossref's title carries a footnote asterisk. Omit the asterisk, as the printed title does.

4. McDowell, J. (2007). Response to Dreyfus. *Inquiry, 50*(4), 366-370. https://doi.org/10.1080/00201740701489351

5. Dreyfus, H. L. (2007). Response to McDowell. *Inquiry, 50*(4), 371-377. https://doi.org/10.1080/00201740701489401

These four 2007 citations were checked against Crossref (volume, issue, pages and DOIs). Do not change them unless you find a published typographical correction and log it.

Related later restatements, not substitutes for the 2005-2007 pieces:

- Schear, J. K. (Ed.). (2013). *Mind, reason, and being-in-the-world: The McDowell-Dreyfus debate*. Routledge. https://doi.org/10.4324/9780203076316

  Crossref gives the ebook ISBN 9780203076316 and an issued date of 5 March 2013. The paperback ISBN 9780415485876 appears on the Routledge page and in later reviews. The volume opens with new essays by both authors, then fifteen commissioned chapters (Routledge describes "fifteen specially commissioned chapters" in addition to the opening debate). Use the printed chapter titles and pages from the book itself. Two title variants turned up in a first pass and must be checked against the printed book: the Routledge table of contents lists McDowell's chapter as "The Myth of the Detached Mind," while Crossref and the Taylor & Francis chapter page list "The Myth of the Mind as Detached"; the Routledge table of contents lists Joseph Rouse's chapter as "What is the Phenomenon of Conceptual Articulation?," while Crossref and the Taylor & Francis chapter page list "What is Conceptually Articulated Understanding?" Do not treat either variant as final until you see the book.

- Dreyfus, H. L. (2006). Overcoming the myth of the mental. *Topoi, 25*(1-2), 43-49. https://doi.org/10.1007/s11245-006-0006-1

  This is a shorter, later article with a similar title. Do not conflate it with the 2005 address, and do not cite it as if it were the presidential address.

- A later reprint of the 2005 address appears as a chapter in Dreyfus, H. L. (2014). *Skillful coping: Essays on the phenomenology of everyday perception and action* (M. A. Wrathall, Ed.). Oxford University Press. https://doi.org/10.1093/acprof:oso/9780199654703.001.0001. Crossref lists that chapter at pp. 104-124 (https://doi.org/10.1093/acprof:oso/9780199654703.003.0006). Confirm the printed title and pages before citing the reprint. The citation of record for the address remains Dreyfus (2005).

Background books, to be used only where you can verify the relevant passages and only as background, labeled as such:

- McDowell, J. (1994). *Mind and world*. Harvard University Press. A 1996 paperback with a new introduction is also in print (Harvard University Press, ISBN 9780674576100). Crossref associates DOI 10.2307/j.ctvjghtzj with the 1996 monograph. Confirm which edition you actually read.
- Dreyfus, H. L. (1991). *Being-in-the-world: A commentary on Heidegger's Being and time, Division I*. MIT Press. Confirm the year from the copyright page. Standard citations use 1991, but the current MIT Press catalog lists a publication date of 14 December 1990.
- Dreyfus, H. L., & Dreyfus, S. E. (1986). *Mind over machine: The power of human intuition and expertise in the era of the computer*. Free Press.
- Dreyfus, H. L. (1972). *What computers can't do: A critique of artificial reason*. Harper & Row.
- Dreyfus, H. L. (1992). *What computers still can't do: A critique of artificial reason*. MIT Press.

The shape is a duel that starts with a presidential address and is then written as a four-piece symposium. McDowell is Side A: his prior view (especially in *Mind and World*) is the target of Dreyfus's 2005 critique, and "What Myth?" is his reply. Dreyfus is Side B: he opens the debate and presses the phenomenology of absorbed coping. The 2013 volume is later commentary and restatement, not part of the 2007 issue.

### What is already known (use it, but verify it)

These points come from published abstracts, the official APA program, and publisher pages. Confirm each against the full text where you can get it. If you cannot, keep the claim to what the abstract or program supports and say so in the verification log.

- Dreyfus's 2005 address rejects the claim, which he treats as McDowell's Kantian claim, that perception is conceptual "all the way out." He asks whether that claim can be accepted without denying more basic perceptual capacities shared with prelinguistic infants and higher animals, and he argues that philosophers should not leave the conceptual "upper floors" of knowledge hanging without an account of embodied coping on the "ground floor." He recommends a phenomenological analysis of nonconceptual embodied coping skills, and of the nonconceptual intuitive understanding exhibited by experts (Dreyfus, 2005, as summarized on PhilPapers and in later discussions; confirm in the 2005 text).
- McDowell's "What Myth?" is a reply to that accusation. He says that in previous work he urged that the perceptual experience of rational animals is informed by capacities that belong to their rationality, and, in passing, that something similar holds for intentional action. Dreyfus argued that this embraced a "Myth of the Mental," and that McDowell cannot accommodate the phenomenology of unreflective bodily coping or its importance as a background for conceptual capacities. McDowell replies that Dreyfus misreads his invocation of Aristotle and is thereby led to suppose, wrongly, that McDowell conceives rationality as detached, brought to bear on practical predicaments from a standpoint other than immersion in them. McDowell urges that even unreflective bodily coping, on the part of rational animals, is informed by their rationality. He says Dreyfus mentions Heidegger's distinction, picked up by Gadamer, between being oriented towards the world and merely inhabiting an environment, but then sets it aside, whereas it is crucial for the issue between them. Engaged bodily coping involves responsiveness to affordances, and, for rational animals, that responsiveness belongs to their relation to the world. He connects the idea that conceptual capacities are actualized in perceptual experience with the thought that perceptual experience opens us to the world, and he suggests that the real myth in this area is the conception of rationality underlying Dreyfus's resistance (McDowell, 2007, "What Myth?" abstract).
- Dreyfus's "The Return of the Myth of the Mental" takes McDowell's claim that "in mature human beings, embodied coping is permeated with mindedness" (Dreyfus, 2007, abstract, quoting McDowell, 2007, "What Myth?," p. 339) as a new version of the mentalist myth, untrue to the phenomenon. On Dreyfus's account, embodied skills, when one is fully absorbed in enacting them, have a kind of non-mental content that is non-conceptual, non-propositional, non-rational and non-linguistic. Monitoring what one is doing can help with problem-solving, learning a new skill, or receiving coaching, but such monitoring "degrades performance to at best competence." Dreyfus says McDowell's view has no way to account for that degradation, because the same sort of content would be involved whether one was fully absorbed or paying attention. He distinguishes motor intentionality, and the interrelated solicitations the coping body is intertwined with, from conceptual intentionality and the world of propositional structures it opens onto. An existential phenomenologist can, on this telling, reject traditional foundationalisms while still affirming a ground-floor role for motor intentionality (Dreyfus, 2007, "The Return of the Myth of the Mental," abstract). Confirm the p. 339 quotation against McDowell's paper. Do not reuse it unless you have seen that page or can label it "as quoted in" the Dreyfus abstract.
- McDowell's "Response to Dreyfus" abstract says that Dreyfus acknowledges he was wrong to think practical intelligence, as McDowell conceives it, is situation-independent, but that Dreyfus still thinks McDowell's view of mindedness can be characterized in terms of "detac..." (the publicly visible abstract is truncated there). Find the rest. If you cannot access the paper, say so and do not finish the sentence from guesswork.
- Dreyfus's "Response to McDowell" (pp. 371-377): the first pass did not see an abstract with usable detail. Find it. If you cannot access it, say so in the verification log and do not describe it.
- Do not treat "neo-Sellarsian" or "Heideggerian/Merleau-Pontyan" as labels the 2007 texts themselves use unless you find those words, or close equivalents, in the papers. They appear in later descriptions of the debate and need support from the texts.

## 2. The model post you must match

The published model post is "Are texts knowledge?" by Roger Hunt (https://rogerhuntphdcand.substack.com/p/are-texts-knowledge), on the 2002 Longino/Kitcher exchange. It is about 4,471 words. Fetch and read it before you write. Match its structure, voice and rhythm. Do not copy its sentences or its content.

**Voice.** Third person, plain, explanatory, written for curious, educated readers who are not philosophers (people who work with AI systems, organizations or platforms). Every technical term is bolded and defined in the sentence that introduces it. Every abstract claim is followed by a concrete everyday example (the model uses footprints in mud, a London Underground map, a courtroom witness). Headings are claims or names, not labels. Paragraphs are short.

**Section order. Produce all eleven sections, in this order.**

| # | Section | Words | What it does |
|---|---|---|---|
| 1 | Algorithmacy frame | 150-180 | A blockquote in Roger's first-person voice. Do not impersonate him at length. Write a three-sentence suggested version, mark it **[SUGGESTION FOR ROGER]**, and keep it consistent with section 3 below. It states the algorithmacy claim, the literacy analogy, names the debate, and tells readers to run the post through an LLM, add their own contribution, and go do something. |
| 2 | Thesis line | 30-40 | One bolded sentence: what the debaters agree on and where they split. The model: "Two philosophers of science agree that no book or journal article ever settles the truth for good, yet they disagree deeply on what makes science trustworthy." |
| 3 | Hook and stakes | 200-250 | Four short paragraphs. An everyday scene that makes the shared problem visible. Both main thinkers reject the common picture. They also reject the opposite extreme. Then one paragraph naming the real disagreement and promising to trace it. |
| 4 | The picture both reject | 280-320 | A bolded heading in the style of "How the Old Storybook Picture of Science Fell Apart". Name the older or naive view (for example, that skilled action is a matter of following inner rules, or that mind and world meet only in detached contemplation), explain it in two or three sentences, then give exactly three numbered or bulleted problems with it. |
| 5 | Side A: McDowell | 900-1,000 | Heading in the form "Name: their claim as a sentence". A one-paragraph intro with the bolded name of the view. Then four numbered subsections. Each has a claim as its own heading, a concrete example, one bolded term glossed once, and one contrast with a view the reader might confuse it with. Rely on "What Myth?" and the 2007 "Response to Dreyfus" first. Use *Mind and World* and the 2013 chapter only where you can verify them, and label that material as background or later restatement. |
| 6 | Side B: Dreyfus | 750-850 | Same shape. Open by saying how Dreyfus reaches a verdict about McDowell's project from the phenomenology of skill. Three numbered subsections. Rely on the 2005 address and the two 2007 Dreyfus pieces first. Use *Being-in-the-World*, *Mind Over Machine*, the AI books, the 2006 *Topoi* article and the 2013 chapter only where you can verify them, and label them as background or later restatement. |
| 7 | The exchange | 550-650 | Say where and when it was published and who wrote what. State that it begins with the 2005 address and continues as four pieces in *Inquiry* 50(4), August 2007. Then three numbered fault lines of 100-120 words each: A's position, B's objection, and the stake. Then a five-row comparison table (Question / McDowell / Dreyfus). Then one bridge figure who sits between the sides (a contributor in Schear, 2013, or a later commentator such as Rietveld, 2010, whichever the texts support). |
| 8 | Friction | 300-350 | A heading in the style of "Where Both Ideals Run Into Real-World Friction". One sentence per later critic, a bolded name for the problem, a named scholar and a concrete failure case. Four problems for McDowell, two for Dreyfus, or another split the later literature actually supports. Do not invent a critic to fill a slot. |
| 9 | Wider chorus | 400-450 | A heading in the style of "A Wider Chorus Against the Final Text". Five or six other thinkers who converge on the same conclusion from different traditions. One bullet each: bolded name, work and year in parentheses, one sentence on the claim, one bolded term. |
| 10 | Today | 330-380 | A heading in the style of "Why Today's Science Is Outgrowing the Static PDF". Exactly three numbered present-day developments, each with a named scholar, document or product, that put the dispute into practice. This is where algorithmacy appears in effect (see section 4 below). |
| 11 | What remains | 140-160 | A bolded heading "What Remains". Two paragraphs. First: what survives the dispute (the shared conclusion). Second: where the sides divide, one sentence per side, then a one-sentence synthesis. |

Total: about 4,000-4,500 words. If a section cannot be supported by sources you can verify, write less and say so in the verification log. Do not pad.

**Where algorithmacy appears.** Only in sections 1 and 10. Sections 3 to 9 stay inside the philosophy and the scholarly record. The frame goes at the top, the philosophy in the middle, the practice near the end.

**Closing.** Section 11 is the close. Do not add a call to action beyond what the blockquote in section 1 already says.

## 3. What "algorithmacy" and ALC mean (use these definitions)

Do not redefine them. Do not attribute claims about them to the philosophers.

- **Algorithmacy** is a new way of navigating the world, in the same way literacy became a new way of navigating the world. It means navigating algorithmically mediated platforms. It is categorically distinct from literacy, not an extension of it: handing someone a text and saying "read it" is the old way. The author's phrase is that it is "definitely post-text".
- **Application Layer Communication (ALC)** is coordinating with other parties through software. Use this three-part working definition: ALC has three operations, **interpret** (read what the intermediary is doing and what its output means), **specify intent** (state what you want so that it survives the intermediary), and **keep track** (follow the intermediary as it changes). Use only these three. Do not add a fourth or a fifth.
- The model post's own working terms are intent specification, idempotent interpretation and governance intuition. You may mention them once in the section 1 suggestion.

## 4. Candidate algorithmacy ties and case angles

Pick ONE primary angle and write sections 1, 3 and 10 around it. Mention the others only if sources support them. All of these are the author's proposals, not positions held by McDowell or Dreyfus. Mark every inference as such.

**Angle A (preferred): is skilled navigation of a feed absorbed coping, or conceptually permeated?** A person who moves through a ranked feed, a search page or a recommendation surface often does so without reciting rules. On Dreyfus's account, that fluent use looks like **absorbed coping**, skillful action that, when it is going well, has no detached, conceptually articulated object in view. On McDowell's account, even unreflective coping by a rational animal is **permeated with mindedness**, informed by conceptual capacities, so the same fluent scrolling is already a way of being open to a world one could, in principle, give reasons about. The feed is then either a field of solicitations one rides, or a conceptually structured space of affordances. ALC tie: to **interpret** a ranked item is, on the Dreyfus mapping, to be solicited by it; on the McDowell mapping, to take it as a thinkable affordance. To **specify intent** is either unnecessary while the skill is absorbed, or already available because the practice is conceptually informed. To **keep track** matters in both pictures, because a silent change in the ranking rule can leave a user "expert" in a practice that no longer exists, and because a conceptually permeated practice should be revisable in the light of reasons.

**Angle B: skill versus specification in prompting.** The series tracker's hook: does skilled use of an LLM run on concepts, or on a trained feel for what to ask? This is the same dispute, moved from bodily skill to promptcraft. Use this only if you can keep the inference label clear. Neither author wrote about language models.

**Angle C: breakdown and monitoring.** Dreyfus's 2007 abstract says that monitoring what one is doing, useful for learning or coaching, degrades expert performance to competence. A feed or a model that suddenly surfaces the unexpected, or that changes its ranking, looks like a breakdown: absorption drops and a user starts to pay attention. Ask what that change in stance does to interpretation and to keeping track. This is a supporting hook, not the preferred main angle.

**Caution.** The 2005-2007 exchange predates today's large language models and most current ranking interfaces. Any link from McDowell or Dreyfus to a specific platform, model or feed is inference. Do not state a platform's design objective, or a model's "skill," unless you can cite a checkable source (a company document, a regulator's filing, or a peer-reviewed study).

## 5. Sources to find and verify

Find and read, in this order: the 2005 address (JSTOR / *Proceedings and Addresses of the APA* 79(2); a later reprint is in *Skillful Coping*, 2014, if that is the copy you can reach, but cite 2005); the four 2007 *Inquiry* pieces (Taylor & Francis; use institutional or open copies if you can reach them; if you only see an abstract, say so); the opening McDowell and Dreyfus chapters in Schear (2013), then any other chapters you actually use; McDowell (1994/1996) where the 2007 papers depend on it; Dreyfus's background work only where a 2005-2007 claim requires it.

Candidate later critics and background to check (seen in a first search; verify each exists, says what you claim, and that the year, venue and pages are right):

- Rietveld, E. (2010). McDowell and Dreyfus on unreflective action. *Inquiry, 53*(2), 183-207. https://doi.org/10.1080/00201741003612203
- Christensen, W. (2014, November 22). [Review of the book *Mind, reason, and being-in-the-world: The McDowell-Dreyfus debate*, by J. K. Schear, Ed.]. *Notre Dame Philosophical Reviews*. https://ndpr.nd.edu/reviews/mind-reason-and-being-in-the-world-the-mcdowell-dreyfus-debate/
- Mohr, E. J. (2014). Joseph Schear (ed): Mind, reason, and being-in-the-world: The McDowell-Dreyfus debate. *Continental Philosophy Review, 47*(2), 239-242. https://doi.org/10.1007/s11007-014-9296-y

Routledge's table of contents for Schear (2013), to be confirmed against the printed book, lists chapters by Charles Taylor ("Retrieving Realism"), Robert B. Pippin ("What is 'Conceptual Activity'?"), Sebastian Gardner, Lee Braver, Taylor Carman, Alva Noë, Charles Siewert, Tim Crane, Susanna Schellenberg, Joseph Rouse, Joseph K. Schear ("Are We Essentially Rational Animals?"), Barbara Montero ("A Dancer Reflects"), and Dan Zahavi ("Mindedness, Mindlessness, and First-Person Authority"). Use a chapter only if you have seen it, or a reliable review that quotes it, and label "as quoted in" when you rely on a review.

For section 9 and section 10, you must find your own candidates. Possible leads, each to be verified before use and dropped if you cannot confirm them: work on affordances and unreflective action, expertise and verbal report, recommendation and attention, promptcraft or "AI literacy" studies, and published accounts of how ranking or model behavior changes under user monitoring. Do not use any lead you cannot confirm.

**Paywalls (flag them).** If a source is paywalled and you could not read the full text, say so in the verification log, name the publisher or platform, and keep the post's claim to what an abstract, review or openly quoted passage supports. Do not reconstruct an argument from bibliographic metadata. This was a problem in an earlier post in the series, where five paywalled 2002 pieces were over-described. Do not repeat that error. In particular, do not describe the 2005 address, the two 2007 replies, or any Schear chapter as read unless you read it.

## 6. Output rules (follow every one)

1. **Never invent anything.** No invented citations, DOIs, page numbers, quotations, data, scholars or products. If you cannot confirm a source exists and says what you claim, leave it out or mark it **[unverified]** in the text.
2. **Quote only text you have read, with the page.** A quotation taken from a secondary source must be labeled "as quoted in" with that source. If you saw only an abstract, say "abstract" in the verification log.
3. **Mark inferences.** When the post connects a philosopher to a platform, a model or a feed, label it as the author's proposal or inference in the sentence itself.
4. **Claim-first prose.** Open each paragraph with its claim. Put evidence after.
5. **APA 7 citations at the end of the sentence, in parentheses.** Never author-leading. Write "Even unreflective bodily coping, on the part of rational animals, is informed by their rationality (McDowell, 2007, p. 339)." Do not write "McDowell (2007) argues that." When two works share an author and year, use 2007a, 2007b and so on, in References order. Suggested keys, if you use all four 2007 pieces: McDowell, 2007a ("What Myth?"), Dreyfus, 2007a ("The Return of the Myth of the Mental"), McDowell, 2007b ("Response to Dreyfus"), Dreyfus, 2007b ("Response to McDowell"). In the bullet lists of sections 8 to 10, a scholar's name may appear in bold as the label of the bullet (as in the model), but the claim sentence still ends with the parenthetical citation.
6. **No em-dashes.** Use a period, a comma, or parentheses. Do not use en-dashes as dashes either (page ranges use a hyphen).
7. **No filler patterns.** No "not X, it's Y" pivots. No "it's worth noting", "let's unpack", "delve" or "tapestry". No rhetorical-question stacks. No closing aphorism at the end of a paragraph. No triads used only for cadence. No hedging filler. Name the actor and use the active voice.
8. **Gloss on first use.** Bold each technical term and define it in the same sentence.
9. **A References section in APA 7**, after section 11, listing every work cited in the post. Include DOIs only if you confirmed them. Italicize titles using asterisks.
10. **Do not describe a paywalled piece as read unless you read it.** Where the post depends on an argument you could not read, say that in the verification log and keep the post's claim to what the abstract, program or a quoted secondary source supports. Flag each such source as paywalled and name what you actually accessed.

## 7. Deliverables, in this order

1. **The post**, sections 1 to 11, in Markdown, with headings in the model's style (bold claim-style headings, numbered subsections).
2. **References** (APA 7).
3. **Verification log**: a table with one row per factual claim that rests on a source, giving the claim, the source, what you actually accessed (full text, abstract, quoted in a secondary source), whether the source was paywalled, and a status: VERIFIED, PARTLY VERIFIED, or UNVERIFIED. Then a list of every item you marked [unverified] in the post.
4. **Open questions for the author**: anything you could not resolve, any place where two sources disagree (including the 2013 chapter-title variants and the 1990/1991 year for *Being-in-the-World*), and any place where the 2013 restatements shift a 2007 claim.

Write the post for readers, and keep the verification log honest. A shorter draft that is true is better than a longer one that is not.

=== PASTE TO HERE ===
