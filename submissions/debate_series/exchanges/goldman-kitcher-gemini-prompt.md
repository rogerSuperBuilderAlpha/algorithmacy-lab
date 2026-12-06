# Gemini Deep Research prompt: Goldman / Kitcher (with Talbott and Copp)

For the second series post. Prepared 2026-11-28. Roger asked for a prompt to feed to Gemini Deep Research, with the output shaped like the live Longino/Kitcher post ("Are texts knowledge?", full text in [`../longino-kitcher/SOURCE_POST.md`](../longino-kitcher/SOURCE_POST.md)).

**How to use.** Copy everything between the two `PASTE` lines into Gemini Deep Research. Nothing else in this file needs to go in. The prompt is self-contained.

**After Gemini answers.** Treat the output as a draft, not a source. Check every quotation, page number and DOI against the paper. The repo's citation rules are in [`../TEMPLATE.md`](../TEMPLATE.md). Supporting research notes (what is documented and what is not, from a first pass) are in [`goldman-kitcher-brief.md`](goldman-kitcher-brief.md). Update the tracker when the draft is checked.

**Known limits that shaped the prompt.** The five 2002 pieces are paywalled at Wiley and no open full text was found, so the prompt tells Gemini to say when it only saw an abstract. The Goldman reply (pp. 215-227) was not seen at all in the first pass.

=== PASTE FROM HERE ===

# Task

You are a research assistant helping a doctoral candidate write one Substack post in a series. Produce a single, finished, source-checked draft of the post, plus an APA 7 References list and a short verification log. Use deep research: find and read the primary papers, then write the post.

The post covers one paired exchange in philosophy: the 2002 book symposium on Alvin Goldman's *Knowledge in a Social World* in *Philosophy and Phenomenological Research*. It must follow the exact structure of an existing, published model post (described section by section below).

## 1. The exchange to cover

Philosophy and Phenomenological Research 64(1), January 2002. Five pieces:

1. Goldman, A. I. (2002). Précis of *Knowledge in a social world*. *Philosophy and Phenomenological Research, 64*(1), 185-190. https://doi.org/10.1111/j.1933-1592.2002.tb00151.x
2. Kitcher, P. (2002). Veritistic value and the project of social epistemology. *Philosophy and Phenomenological Research, 64*(1), 191-198. https://doi.org/10.1111/j.1933-1592.2002.tb00152.x
3. Talbott, W. J. (2002). The case for a more truly social epistemology. *Philosophy and Phenomenological Research, 64*(1), 199-206. https://doi.org/10.1111/j.1933-1592.2002.tb00153.x
4. Copp, D. (2002). Goldman on the goals of democracy. *Philosophy and Phenomenological Research, 64*(1), 207-214. https://doi.org/10.1111/j.1933-1592.2002.tb00154.x
5. Goldman, A. I. (2002). Reply to commentators. *Philosophy and Phenomenological Research, 64*(1), 215-227. https://doi.org/10.1111/j.1933-1592.2002.tb00155.x

The book under discussion: Goldman, A. I. (1999). *Knowledge in a social world*. Oxford University Press. https://doi.org/10.1093/0198238207.001.0001

These citations were checked against Crossref. Do not change them. The shape is a hub, not a duel: Goldman opens and closes, and three commentators (Kitcher, Talbott, Copp) each press a different point. The post's two main "sides" are Goldman and Kitcher, with Talbott and Copp as additional voices, and the post must say plainly that it is five pieces, not two.

### What is already known (use it, but verify it)

These points come from abstracts and opening passages. Confirm each against the full text where you can get it.

- Goldman's veritistic social epistemology judges social practices by their causal effect on true and false belief. A practice is good when, on average, it increases the truth-possession of the people it reaches (Goldman, 1999, Social epistemology, *Crítica*). He rejects consensus as the aim, since agreement on a falsehood is no intellectual achievement. Veritistic value is assessed relative to questions of interest, with interests playing a "moderate" rather than "pervasive" role (Goldman, 1999, pp. 89 and 95, as quoted in Fallis, 2006).
- The book's table of contents (as reproduced with the précis) includes "The Technology and Economics of Communication" and "Speech Regulation and the Marketplace of Ideas". The précis abstract says the book reaches toward political philosophy, legal philosophy, "Internet epistemology" and the philosophy of education.
- Kitcher accepts three of Goldman's points: the emphasis on truth, the differentiation of kinds of truth (some truths matter for practical goals, others have intrinsic significance), and the consequentialist aim of improving existing practices. His principal objection is that Goldman's notion of veritistic value (V-value) is "inadequate to the task he sets himself", and he sets out to show why "meliorative social epistemology" is so difficult. V-value is relativized to agents, so an agent's lack of belief on a question the agent does not care about does not count as low V-value. The rest of Kitcher's argument must be read in the paper.
- Talbott praises the book as one of the most effective explanations in the literature of why truth matters, then says he wishes Goldman had left traditional epistemology further behind. He names two forms of traditionalism: the framework is largely individualistic despite the topic, and, in the theoretical second part of the book, the emphasis on proof and general argument leads Goldman to something that the abstract does not finish. Find out what.
- Copp praises Goldman's treatment of freedom of expression and his critique of postmodernist views of truth, then argues that Goldman's account of the epistemic requirements of democracy contains "instructive mistakes". He frames two values, democracy and knowledge, and the impact of democracy on how knowledge is distributed. Find out what the mistakes are.
- Goldman's reply (pp. 215-227): nothing is known about its content. Find it. If you cannot access it, say so in the verification log and do not describe it.

## 2. The model post you must match

The published model post is "Are texts knowledge?" by Roger Hunt (https://rogerhuntphdcand.substack.com/p/are-texts-knowledge), on the 2002 Longino/Kitcher exchange. It is about 4,471 words. Fetch and read it before you write. Match its structure, voice and rhythm. Do not copy its sentences or its content.

**Voice.** Third person, plain, explanatory, written for curious, educated readers who are not philosophers (people who work with AI systems, organizations or platforms). Every technical term is bolded and defined in the sentence that introduces it. Every abstract claim is followed by a concrete everyday example (the model uses footprints in mud, a London Underground map, a courtroom witness). Headings are claims or names, not labels. Paragraphs are short.

**Section order. Produce all eleven sections, in this order.**

| # | Section | Words | What it does |
|---|---|---|---|
| 1 | Algorithmacy frame | 150-180 | A blockquote in Roger's first-person voice. Do not impersonate him at length. Write a three-sentence suggested version, mark it **[SUGGESTION FOR ROGER]**, and keep it consistent with section 3 below. It states the algorithmacy claim, the literacy analogy, names the debate, and tells readers to run the post through an LLM, add their own contribution, and go do something. |
| 2 | Thesis line | 30-40 | One bolded sentence: what the debaters agree on and where they split. The model: "Two philosophers of science agree that no book or journal article ever settles the truth for good, yet they disagree deeply on what makes science trustworthy." |
| 3 | Hook and stakes | 200-250 | Four short paragraphs. An everyday scene that makes the shared problem visible. Both main thinkers reject the common picture. They also reject the opposite extreme. Then one paragraph naming the real disagreement and promising to trace it. |
| 4 | The picture both reject | 280-320 | A bolded heading in the style of "How the Old Storybook Picture of Science Fell Apart". Name the older or naive view (for example, that knowledge is just individual true belief, or that social life only distorts it), explain it in two or three sentences, then give exactly three numbered or bulleted problems with it. |
| 5 | Side A: Goldman | 900-1,000 | Heading in the form "Name: their claim as a sentence". A one-paragraph intro with the bolded name of the view. Then four numbered subsections. Each has a claim as its own heading, a concrete example, one bolded term glossed once, and one contrast with a view the reader might confuse it with. |
| 6 | Side B: Kitcher | 750-850 | Same shape. Open by saying how Kitcher reaches a verdict about Goldman's project from a direction that partly agrees with it. Three numbered subsections. Rely on the 2002 commentary first. Use Kitcher's other work (for example *The Advancement of Science*, *Science, Truth, and Democracy*) only where you can verify it, and label it as background. |
| 7 | The exchange | 550-650 | Say where and when it was published and who wrote what. State that it is five pieces. Then three numbered fault lines of 100-120 words each: A's position, the commentator's objection, and the stake. Then a five-row, two-column comparison table (Question / Goldman / Kitcher, with Talbott and Copp folded in where they differ). Then one bridge figure who sits between the sides (Talbott or Copp, whichever the texts support). |
| 8 | Friction | 300-350 | A heading in the style of "Where Both Ideals Run Into Real-World Friction". One sentence per later critic, a bolded name for the problem, a named scholar and a concrete failure case. Four problems for Goldman, two for Kitcher. |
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

Pick ONE primary angle and write sections 1, 3 and 10 around it. Mention the others only if sources support them. All of these are the author's proposals, not positions held by Goldman, Kitcher, Talbott or Copp. Mark every inference as such.

**Angle A (preferred): what does a feed score?** Goldman judges social practices by their effect on true belief. A ranked feed, a search engine or an AI answer system is a social practice with an objective, and that objective is its de facto score. Goldman's score counts only true belief. A feed's score is usually attention or engagement. Kitcher's complaint, that truth-counting needs a theory of which truths matter and to whom, is the question a ranking system answers without announcing it. ALC tie: to **interpret** an output, a user must treat it as the product of a practice with a score; to **specify intent**, a user fixes the "questions of interest" the output is judged against; to **keep track**, someone has to watch the practice change, because Kitcher's "meliorative" project assumes comparing the current practice with alternatives.

**Angle B: interest-weighting.** Goldman measures value relative to questions of interest, and recommenders weight by revealed user interest. Fallis (2006) argues that the epistemic value of a true belief should be weighted by how interested the person is in the topic. Ask whether a personalized feed can be called epistemically good.

**Angle C: distribution.** Copp's concern for how knowledge is distributed, not only how much exists, raises the question of who receives the well-ranked truth and who receives noise.

**Talbott as a side note.** His charge that the framework is individualistic matches a feature of ALC: the unit of study is two parties and an intermediary, not a lone reader. Use only if his argument supports the mapping.

**Caution.** The 1999 book predates modern feeds. Any link from Goldman to a specific platform is inference. Do not state a platform's ranking objective unless you can cite a checkable source (a company document, a regulator's filing, or a peer-reviewed study).

## 5. Sources to find and verify

Find and read, in this order: the five 2002 pieces (Wiley; use institutional or open copies if you can reach them; if you only see an abstract, say so); chapters of Goldman (1999) relevant to the dispute (foundations, the framework, the technology and economics of communication, democracy); Fallis (2006), Epistemic value theory and social epistemology, *Episteme, 2*(3), 177-188, https://doi.org/10.3366/epi.2005.2.3.177; Goldman (1999), Social epistemology, *Crítica, 31*(93), 3-19, https://doi.org/10.22201/iifs.18704905e.1999.819; Goldman (2000), Replies to reviews of *Knowledge in a social world*, *Social Epistemology, 14*(4), 317-333, https://doi.org/10.1080/02691720010008662; Goldman (2001), Experts: Which ones should you trust? *Philosophy and Phenomenological Research, 63*(1), 85-110; Goldman and Cox (1996), Speech, truth, and the free market for ideas, *Legal Theory, 2*(1), 1-32; Kitcher (2001), *Science, truth, and democracy*, Oxford University Press.

Candidate later critics and background to check (seen in a first search; verify each exists, says what you claim, and that the year and venue are right): Rysiew (2003), Goldman's *Knowledge in a Social World*, *ProtoSociology*, 18; Brendel (2009), Truth and weak knowledge in Goldman's veritistic social epistemology, *Grazer Philosophische Studien, 79*(1), 3-17; Jäger (2009), Why to believe weakly in weak knowledge, *Grazer Philosophische Studien, 79*(1), 19-40; Pritchard (2016), Veritism and epistemic value, in Kornblith and McLaughlin (Eds.), *Goldman and his critics*, Blackwell, pp. 200-218; the Stanford Encyclopedia of Philosophy entry "Social Epistemology" (revised 2024). For section 9 and section 10, you must find your own candidates. Possible leads, each to be verified before use and dropped if you cannot confirm them: work on epistemic injustice, echo chambers and filter bubbles, network models of scientific communities, bridging-based ranking in community-notes systems, and published platform ranking documents. Do not use any lead you cannot confirm.

## 6. Output rules (follow every one)

1. **Never invent anything.** No invented citations, DOIs, page numbers, quotations, data, scholars or products. If you cannot confirm a source exists and says what you claim, leave it out or mark it **[unverified]** in the text.
2. **Quote only text you have read, with the page.** A quotation taken from a secondary source must be labeled "as quoted in" with that source. If you saw only an abstract, say "abstract" in the verification log.
3. **Mark inferences.** When the post connects a philosopher to a platform, a model or a feed, label it as the author's proposal or inference in the sentence itself.
4. **Claim-first prose.** Open each paragraph with its claim. Put evidence after.
5. **APA 7 citations at the end of the sentence, in parentheses.** Never author-leading. Write "Veritistic value is relative to questions of interest (Goldman, 1999, p. 89, as quoted in Fallis, 2006)." Do not write "Goldman (1999) argues that." When two works share an author and year, use 1999a, 1999b and so on, in References order. In the bullet lists of sections 8 to 10, a scholar's name may appear in bold as the label of the bullet (as in the model), but the claim sentence still ends with the parenthetical citation.
6. **No em-dashes.** Use a period, a comma, or parentheses. Do not use en-dashes as dashes either (page ranges use a hyphen).
7. **No filler patterns.** No "not X, it's Y" pivots. No "it's worth noting", "let's unpack", "delve" or "tapestry". No rhetorical-question stacks. No closing aphorism at the end of a paragraph. No triads used only for cadence. No hedging filler. Name the actor and use the active voice.
8. **Gloss on first use.** Bold each technical term and define it in the same sentence.
9. **A References section in APA 7**, after section 11, listing every work cited in the post. Include DOIs only if you confirmed them. Italicize titles using asterisks.
10. **Do not describe the five 2002 pieces as read unless you read them.** Where the post depends on an argument you could not read, say that in the verification log and keep the post's claim to what the abstract supports.

## 7. Deliverables, in this order

1. **The post**, sections 1 to 11, in Markdown, with headings in the model's style (bold claim-style headings, numbered subsections).
2. **References** (APA 7).
3. **Verification log**: a table with one row per factual claim that rests on a source, giving the claim, the source, what you actually accessed (full text, abstract, quoted in a secondary source), and a status: VERIFIED, PARTLY VERIFIED, or UNVERIFIED. Then a list of every item you marked [unverified] in the post.
4. **Open questions for the author**: anything you could not resolve, any place where two sources disagree, and any claim in the model post about Goldman that the 2002 commentary complicates. (The model post says Goldman's veritism "reinforc[es] Kitcher's claim that texts are tools for transmitting truth". The 2002 commentary shows Kitcher accepting Goldman's emphasis on truth while objecting to his measure of value. Report what you find.)

Write the post for readers, and keep the verification log honest. A shorter draft that is true is better than a longer one that is not.

=== PASTE TO HERE ===
