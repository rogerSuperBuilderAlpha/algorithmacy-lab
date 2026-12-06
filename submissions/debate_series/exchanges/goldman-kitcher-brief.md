# Research notes: Goldman / Kitcher (with Talbott and Copp)

**Role of this file.** Roger's instruction (2026-11-28) is that the working brief for this exchange is the Gemini Deep Research prompt in [`goldman-kitcher-gemini-prompt.md`](goldman-kitcher-gemini-prompt.md). This file keeps the first-pass research notes behind that prompt (what is documented, what is inference, what is unverified). Use the prompt first.

For the second series post, to be drafted from [`../TEMPLATE.md`](../TEMPLATE.md). Prepared 2026-11-28. This is a writing brief, not a draft of the post.

**Source limits, read first.** None of the five 2002 pieces was read in full for this brief. Wiley holds all five behind a paywall, and no open full text was found (OpenAlex lists them as closed). What this brief documents comes from the opening text and abstracts of the Kitcher, Talbott and Copp commentaries (as shown on PhilPapers and R Discovery), the Goldman précis abstract and table of contents, Goldman's 1999 *Crítica* article, a passage of Goldman (1999) quoted by Fallis (2006), and the Stanford Encyclopedia entry on social epistemology. Goldman's reply (pp. 215-227) was not seen at all, so every statement about it is marked [unverified]. Check each claim against the Wiley PDFs before the post uses it. The mappings onto platforms, feeds and models are **proposals** (inference), not positions any of the five authors took.

## 1. The exchange

The exchange is a book symposium. Goldman's *Knowledge in a Social World* appeared in 1999 (Goldman, 1999a). In January 2002, *Philosophy and Phenomenological Research* 64(1) carried five pieces on it: Goldman's précis (Goldman, 2002a), commentaries by Kitcher (2002), Talbott (2002) and Copp (2002), and Goldman's "Reply to Commentators" (Goldman, 2002b). Crossref confirms titles, authors, volume, issue and pages for all five. It also gives the commentator's initials as William J. Talbott and David Copp, which closes the open question in [`goldman-kitcher.md`](goldman-kitcher.md).

The shape is a hub, not a duel. Goldman speaks first and last, and three critics each press a different point. That differs from Longino/Kitcher, where two authors reviewed each other. The post should say so early, because "Goldman versus Kitcher" overstates the symmetry. Talbott and Copp carry weight of their own, and Kitcher's commentary is not a plain attack: it endorses three of Goldman's points before objecting (Kitcher, 2002).

## 2. Each side's core claims

**Documented, Goldman.** Social epistemology, on Goldman's conception, is normative and chiefly concerned with truth rather than with justification, and it judges social practices by their causal effect on true and false belief (Goldman, 1999b). In his terms, a practice is intellectually good when, on average, it increases the truth-possession of its users (Goldman, 1999b). He rejects consensus as the aim, since agreement on a falsehood is no intellectual achievement (Goldman, 1999b). The précis describes the book as extending epistemology toward political philosophy, legal philosophy, "Internet epistemology" and the philosophy of education, with a concerted turn to "applied epistemology" (Goldman, 2002a). The book's table of contents, as reproduced with the précis, includes a chapter on "The Technology and Economics of Communication" and one on "Speech Regulation and the Marketplace of Ideas" (Goldman, 2002a). Veritistic value, the book's measure, is assessed "relative to questions of interest," and Goldman wants interests to play a "moderate" rather than "pervasive" role (Goldman, 1999a, pp. 89, 95, as quoted in Fallis, 2006).

**Documented, Kitcher.** Three of Goldman's points are accepted: the emphasis on truth, the differentiation of kinds of truth, and the consequentialist aim of improving existing practices (Kitcher, 2002). The principal objection is that veritistic value "is inadequate to the task he sets himself," and the commentary promises to show why "meliorative social epistemology" is so difficult (Kitcher, 2002). Veritistic value is relativized to agents, so an agent's lack of belief on a question the agent does not care about does not count as low value (Kitcher, 2002). The opening text breaks off there. One later reading treats this line of criticism as a problem about interests and weights, and cites Kitcher (2002, pp. 192-) for it (Fallis, 2006). The remainder of Kitcher's argument is [unverified].

**Documented, Talbott.** The book is praised as one of the most effective explanations of why truth matters, with the wish that it had left traditional epistemology further behind (Talbott, 2002). Two forms of traditionalism are named. The first is that, although the topic is social epistemology, the analytical framework is largely individualistic (Talbott, 2002). The second concerns the book's theoretical section, where "the emphasis on proof and on general argument" leads Goldman to something the opening text does not finish (Talbott, 2002). That second complaint is [unverified].

**Documented, Copp.** Social epistemology has much to offer political philosophy, and the treatment of freedom of expression and the critique of postmodernist views of truth earn praise, but the account of the epistemic requirements of democracy contains "instructive mistakes" (Copp, 2002). The stakes are two values, democracy and knowledge, and the book raises questions both about what democracy requires and about its impact on how knowledge is distributed (Copp, 2002). What Copp takes the mistakes to be is [unverified].

**Goldman's reply.** [unverified] The reply is the least known piece. Its reference list includes Goldman's 2000 replies to reviewers in *Social Epistemology* and Talbott's co-authored legal-discovery paper (as shown on a citation index), which hints at its terrain, but no position can be attributed to it from that.

## 3. Fault lines

Both sides share a target: the view that knowledge is only a private achievement of a lone mind, with the social world as noise. The split concerns what to measure when you evaluate a social practice.

1. **Truth alone, or truth that matters.** Practices are scored by how much true belief they produce, relative to questions of interest, with interests kept moderate (Goldman, 1999a, pp. 89, 95, as quoted in Fallis, 2006). That treatment is said to be unable to do the job set for it (Kitcher, 2002).
2. **Individual or collective bearer.** The framework is largely individualistic: with the analysis resting on individual belief states (Talbott, 2002). The rival idea is that the practice or institution is itself the thing evaluated.
3. **Knowledge, or knowledge plus its distribution.** For Copp, a democratic evaluation needs to ask how knowledge is spread across citizens, not only how much is produced (Copp, 2002).
4. **Improving the status quo.** Everyone agrees that the aim is to compare existing practice with better alternatives (Kitcher, 2002). Whether a single value like veritistic value can drive the comparison is the open question.

## 4. Relation to algorithmacy

**Documented, Roger.** Algorithmacy is a new way of navigating the world, categorically distinct from literacy, and "definitely post-text" (Hunt, 2026). The Longino/Kitcher post names intent specification, idempotent interpretation and governance intuition as working terms (Hunt, 2026). For Application Layer Communication, this brief uses the three-operation wording that appears in the repo's current algorithmacy text: interpret the intermediary, specify intent through it, and keep track of it as it changes (see `submissions/dxd_foundation/RESEARCH_PLAN.md`, which cites `algorithmacy_ot/manuscript/PAPER.md`). Note that the Derrida/Searle draft uses a different, five-mechanism list. Roger should settle one definition across the series.

**Proposal 1, the strongest tie: a ranked feed is an institution with an implicit score.** Goldman asks of any practice whether it raises or lowers the truth-possession of the people it reaches (Goldman, 1999b). A feed ranker is such a practice. Its designers choose an objective, and the objective is the practice's de facto score. Goldman's score counts only true belief. A feed typically scores attention or engagement, which counts a belief-forming exposure whether or not the belief is true. That contrast is inference, as is the claim that a feed's objective is engagement, so cite a source for any particular platform before the post asserts it. The Goldman/Kitcher debate supplies the vocabulary for asking what a feed's score is, and who set it.

**Proposal 2: interest-weighting is already how recommenders work.** Goldman measures value relative to questions of interest (Goldman, 1999a, p. 89, as quoted in Fallis, 2006). A recommender also weights by the user's revealed interest. Kitcher's worry that interest-relative value is inadequate, and Fallis's proposal to weight each true belief by how interested the person is in the topic, both bear on whether a personalized feed can be called epistemically good (Fallis, 2006). The step from those papers to personalization is mine.

**Proposal 3: ALC read through Goldman.**

- **Interpret.** The user has to read a ranked output, a model's answer or an automated notice as the product of a practice with a score. Goldman's framework gives that reading a standard: ask how reliably the practice yields true belief.
- **Specify intent.** Goldman's "questions of interest" function as a user's stated purpose. When a user tells a platform or a model what they want to know, they are fixing the question set against which the system's output is judged.
- **Keep track.** The meliorative project, comparing today's practice with possible replacements, assumes someone watches the practice as it changes (Kitcher, 2002). Ranking systems change without notice, so tracking is a precondition of any veritistic audit.

**Proposal 4: Talbott and Copp as the edges.** Talbott's complaint that the framework is individualistic matches a feature of ALC: the unit of study is a triad of two parties and a mediator, not a lone reader. Copp's attention to distribution suggests a question about who gets the well-ranked truth and who gets the noise. Both mappings are proposals, and both depend on reading the pieces.

**Caution for the series.** The published Longino/Kitcher post says Goldman's veritism reinforces Kitcher's claim that texts are tools for transmitting truth (Hunt, 2026). The 2002 commentary shows Kitcher agreeing with Goldman's emphasis on truth while objecting to his measure of value (Kitcher, 2002). Post 2 can use that as a bridge, and should correct or soften the earlier line if Roger agrees.

## 5. Candidate thesis lines and hook

1. **A measure of institutions by the truths they produce has to say which truths and whose interests, which is exactly what a ranking system answers without announcing it.**
2. **A feed has a score, and the 2002 exchange is the best map of what the score could be.**
3. **A true belief nobody cares about adds little to a veritistic score, and a true belief only the interested ever see adds something different; both are design choices (inference from Kitcher, 2002).**

**Hook.** Two people open the same app. The same true fact exists in both feeds' archives. One sees it, the other never will. By Goldman's measure, the gap matters only if the second person had a question it would have answered. Kitcher asks who decides that, and Copp asks who ends up knowing. Start there, then go back to 2002.

**Working title options:** "What does your feed score?" "Whose questions count?" "The truth that never reaches you."

## 6. Suggested post angles for Roger

- **Angle A (recommended): what a feed scores.** Use Goldman as the scorer and Kitcher as the question about the scorer. It carries the strongest algorithmacy tie (Proposal 1), needs the fewest unverified claims, and echoes the tracker's one-line hook.
- **Angle B: interest-weighting.** Build on Kitcher and Fallis, and ask whether personalization is epistemically defensible. More technical, and more dependent on the unread middle of Kitcher's commentary.
- **Angle C: distribution.** Build on Copp: not how much truth, but who holds it. Strong democratic stakes, weakest sourcing today.
- **Template note.** Section 10 of the template ("Today") can carry a named platform or product. Do not name one until a checkable source supports the claim about its ranking objective.

## 7. Reading list to obtain

**Primary, required before drafting.** The five 2002 pieces via Wiley (DOIs below), in order: précis, Kitcher, Talbott, Copp, reply. Read the reply first if time is short, because it is the unseen piece. Then Goldman (1999a), chapters 3 and 6.

**Secondary, verified to exist.** Fallis (2006), for the interest-weighting dispute. Goldman (1999b), a short statement of the veritistic conception. Goldman (2001), on how non-experts judge experts. Goldman and Cox (1996), on speech and truth. Goldman (2000), his replies to earlier reviewers. Kitcher (2001), for the democratic background in the earlier post. The Stanford Encyclopedia entry on social epistemology (Goldman 1999 is its starting point for the veritistic approach).

## 8. Risks and misreadings to avoid

1. **Do not call the pair a duel.** Five pieces, three critics (Kitcher, Talbott, Copp).
2. **Do not state Kitcher's full argument.** Only his opening is documented here.
3. **Do not attribute feed or engagement claims to Goldman.** The 1999 book predates modern feeds; the link is inference.
4. **Do not use Fallis as if he were in the symposium.** His 2006 paper is later commentary.
5. **Do not quote without a page.** The quotations above come from abstracts and quoted passages. Add page numbers from the PDFs, or paraphrase.
6. **Do not treat the tool-written summaries that came up in searching as sources.** One summary claimed Copp argues epistemic value cannot override other democratic values. That claim is not in Copp's opening text and is not used here.

## 9. Unverified items, in one list

- The body of Kitcher's argument after the V-value relativization point, including how Fallis's page cite (Kitcher, 2002, pp. 192-) maps onto it.
- Talbott's second form of traditionalism, and the rest of his case.
- What Copp's "instructive mistakes" are.
- Everything in Goldman's reply.
- Page numbers for every quotation.
- Whether the précis page extent (185-190) includes the chapter list as printed. The table of contents came from a database abstract.
- Any claim that a specific platform ranks for engagement.

## References

Copp, D. (2002). Goldman on the goals of democracy. *Philosophy and Phenomenological Research, 64*(1), 207-214. https://doi.org/10.1111/j.1933-1592.2002.tb00154.x

Fallis, D. (2006). Epistemic value theory and social epistemology. *Episteme, 2*(3), 177-188. https://doi.org/10.3366/epi.2005.2.3.177

Goldman, A. I. (1999a). *Knowledge in a social world*. Oxford University Press. https://doi.org/10.1093/0198238207.001.0001

Goldman, A. I. (1999b). Social epistemology. *Crítica, 31*(93), 3-19. https://doi.org/10.22201/iifs.18704905e.1999.819

Goldman, A. I. (2000). Replies to reviews of *Knowledge in a social world*. *Social Epistemology, 14*(4), 317-333. https://doi.org/10.1080/02691720010008662

Goldman, A. I. (2001). Experts: Which ones should you trust? *Philosophy and Phenomenological Research, 63*(1), 85-110. https://doi.org/10.1111/j.1933-1592.2001.tb00093.x

Goldman, A. I. (2002a). Précis of *Knowledge in a social world*. *Philosophy and Phenomenological Research, 64*(1), 185-190. https://doi.org/10.1111/j.1933-1592.2002.tb00151.x

Goldman, A. I. (2002b). Reply to commentators. *Philosophy and Phenomenological Research, 64*(1), 215-227. https://doi.org/10.1111/j.1933-1592.2002.tb00155.x

Goldman, A. I., & Cox, J. C. (1996). Speech, truth, and the free market for ideas. *Legal Theory, 2*(1), 1-32. https://doi.org/10.1017/S1352325200000343

Hunt, R. (2026, November 28). Are texts knowledge? *Substack*. https://rogerhuntphdcand.substack.com/p/are-texts-knowledge

Kitcher, P. (2001). *Science, truth, and democracy*. Oxford University Press. https://doi.org/10.1093/0195145836.001.0001

Kitcher, P. (2002). Veritistic value and the project of social epistemology. *Philosophy and Phenomenological Research, 64*(1), 191-198. https://doi.org/10.1111/j.1933-1592.2002.tb00152.x

Talbott, W. J. (2002). The case for a more truly social epistemology. *Philosophy and Phenomenological Research, 64*(1), 199-206. https://doi.org/10.1111/j.1933-1592.2002.tb00153.x

Back to the [tracker](../TRACKER.md).
