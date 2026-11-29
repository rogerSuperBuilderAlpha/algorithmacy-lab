# Research notes: Strawson / Russell

**Role of this file.** Roger's instruction (2026-11-29) is that the working brief for this exchange is the Gemini Deep Research prompt in [`strawson-russell-gemini-prompt.md`](strawson-russell-gemini-prompt.md). This file keeps the first-pass research notes behind that prompt (what is documented, what is inference, what is unverified). Use the prompt first.

For the fourth series post in the proposed order (tracker row 13; cluster C), to be drafted from [`../TEMPLATE.md`](../TEMPLATE.md). Prepared 2026-11-29. This is a writing brief, not a draft of the post.

**Source limits, read first.** The two exchange papers were not read in full for this brief. Strawson (1950) and Russell (1957) sit on Oxford Academic and JSTOR and are paywalled there. What this brief documents about those two papers comes from the *Stanford Encyclopedia of Philosophy* entry "Descriptions," Oxford Academic issue pages, a Routledge collected-papers abstract of Russell (1957), Crossref records, and publicly visible first-page excerpts of the 1957 reply. Russell (1905), "On Denoting," is public domain in the United States and is openly available; this pass confirmed its bibliographic identity and public-domain status, but did not re-read the 15-page text line by line for quotation. *Introduction to Logical Theory* (1952) was seen only as a Routledge Revivals preview of the Methuen reprint (title leaf, preface, and table of contents). Donnellan (1966) and Kripke (1977) were not read. Check each claim against the PDFs or the printed books before the post uses it. The mappings onto prompts, models and feeds are **proposals** (inference), not positions either author took.

## 1. The exchange

In July 1950, *Mind* 59(235) published Strawson's "On Referring" (Strawson, 1950), pages 320-344. Oxford Academic lists the item as Volume LIX, Issue 235, July 1950, under the issue heading "III. On Referring," DOI 10.1093/mind/LIX.235.320. Crossref matches title, author, volume, issue, pages and DOI.

Seven years later, in July 1957, *Mind* 66(263) published Russell's "Mr. Strawson on Referring" (Russell, 1957), pages 385-389. Oxford Academic lists it under Discussions, not among the main articles, in Volume LXVI, Issue 263, July 1957, DOI 10.1093/mind/LXVI.263.385. Crossref matches title, author, volume, issue, pages and DOI. The next discussion in that issue, D. M. MacKay's "Complementary Descriptions," begins on p. 390, which is why a page range ending at 392 would be wrong.

The exchange is a two-piece, delayed reply, not a same-issue symposium. There is no Strawson rejoinder in *Mind*. Between the two papers, Strawson published *Introduction to Logical Theory* (Methuen, 1 October 1952; also Wiley, New York, 1952; x + 266 pages). That book, especially Chapter 6, "Subjects, Predicates, and Existence," is background that develops the presupposition account. Strawson's "Identifying Reference and Truth-Values" (Strawson, 1964) is a later restatement. Russell's 1905 "On Denoting" is the indispensable background: it is the theory Strawson attacks, but it is not itself one of the two exchange pieces.

A reprint of Strawson (1950) appears in Antony Flew's *Essays in Conceptual Analysis* (Macmillan, 1956, pp. xi + 265, confirmed by a 1959 review in *Philosophy*). Russell (1957) says the references that follow in his reply are to that reprint. Page numbers in the 1957 paper may therefore point to Flew (1956), not to *Mind* (1950). A reprint of Russell (1957) appears in *The Collected Papers of Bertrand Russell, Volume 11* (original collected-papers edition commonly dated 1997; a 2024 Routledge issue is Crossref 10.4324/9781003557357-109, pages 630-634). An earlier series note mistakenly called this Volume 1.

## 2. Each side's core claims

**Documented, Strawson.** Later summaries, especially the *Stanford Encyclopedia of Philosophy* entry "Descriptions," attribute the following to "On Referring." Confirm in the 1950 text. Referring is something a speaker does with an expression on an occasion, not something a sentence or an expression does by itself (Strawson, 1950, as summarized in later discussions). A sentence can be meaningful independently of a particular occasion of use; what is true or false is a use, or the statement a use is used to make (Strawson, 1950, as summarized). The sentence "The present King of France is bald" (some discussions use "wise"; confirm the wording in 1950) remains significant as a sentence. A present use of it, when there is no present King of France, is neither true nor false (Strawson, 1950, as summarized in the *Stanford Encyclopedia of Philosophy* entry "Descriptions"). The existence of a unique present King of France is presupposed by the use, not entailed as part of the sentence's truth conditions. If that presupposition fails, the question of truth or falsity does not arise in the ordinary way. The 1950 wording, the exact three-way distinction among sentence, use and utterance, and any page numbers are [unverified] against the *Mind* text.

**Documented, Russell, 1905 background.** "On Denoting" offers the theory of definite descriptions. On the standard reading, "The F is G" is analyzed as: there is one and only one F, and it is G. If nothing uniquely satisfies the description, the sentence is false, not meaningless, and not without a truth-value. The theory is meant to explain how such a sentence can be significant when nothing answers to the description, without positing a Meinongian object. The printed examples include "the present King of France" and "Scott is the author of Waverley" (standard accounts of Russell, 1905; confirm wording in the public-domain text).

**Documented, Russell, 1957.** The publicly visible opening says that Strawson's 1950 article aims to refute the theory of descriptions, that some philosophers Russell respects think it has succeeded, and that a polemical reply is called for. Russell says he is "totally unable to see any validity whatever in any of Mr. Strawson's arguments" (Russell, 1957, opening, as quoted in the Routledge collected-papers abstract and in publicly posted first-page excerpts). He says Strawson identifies two problems Russell had treated as distinct: the problem of descriptions and the problem of egocentricity (Russell, 1957, as quoted in those excerpts). He says that if "present" were replaced by "in 1905," "the whole of his argument would have collapsed" (Russell, 1957, as quoted in those excerpts; confirm the *Mind* page). He offers non-egocentric mathematical descriptions as test cases, and he quotes his earlier account of "this" and related words from *Human Knowledge* (the excerpt cites p. 107 of that book; confirm the edition). On the standard later reading, Russell still treats a present utterance of "The present King of France is bald" as false (*Stanford Encyclopedia of Philosophy*, "Descriptions"). That truth-value claim, and the rest of the five-page note, are [unverified] against the full 1957 text.

**Background only, not yet used as evidence.** *Introduction to Logical Theory* (1952) develops presupposition and entailment in Chapter 6 (contents list in the 2011 Routledge Revivals preview: section 7, p. 173; section 10, on singular statements beginning with "the" and "a," p. 184). Strawson (1964) returns to identifying reference and truth-values. Donnellan (1966) distinguishes referential and attributive uses of definite descriptions. Kripke (1977) distinguishes speaker's reference and semantic reference. None of these later texts was read for this brief.

## 3. Fault lines

Both sides share a problem: how a definite description can figure in a significant sentence when nothing uniquely answers to it. Both reject, on a first reading of the later summaries, the idea that such a sentence is meaningless, and both decline to populate the world with Meinongian nonexistent kings. Confirm that shared rejection in the texts. The split concerns whether truth and reference attach to sentences, or to uses, and whether a failed unique reference makes the claim false or leaves it without an ordinary truth-value.

1. **Sentences, or uses.** Strawson locates referring and truth-value in a use of a sentence by a speaker on an occasion (Strawson, 1950, as summarized). Russell's 1905 analysis assigns truth conditions to the sentence, and the 1957 reply treats Strawson's occasion-sensitivity as, in the main, a different problem (Russell, 1957, as quoted in excerpts).
2. **Presupposition, or entailment (existence and uniqueness as part of the truth conditions).** On the later summaries, Strawson says a use of "The present King of France is bald" presupposes that there is a unique present King of France (Strawson, 1950, as summarized). Russell's 1905 analysis makes that existence-and-uniqueness claim part of what the sentence says, so its failure makes the sentence false.
3. **Egocentricity, or descriptions.** Russell (1957, as quoted in excerpts) says Strawson has run together egocentric words, whose reference shifts with the occasion, and definite descriptions, which pose the same problem even when no egocentric word is present. Whether Strawson (1950) in fact relies on "present" in the way Russell alleges is [unverified].
4. **What to say when reference fails.** Neither true nor false (Strawson, 1950, as summarized). False (Russell, 1905, as usually read; Russell, 1957, as usually read). Confirm both verdicts in the primary texts.

## 4. Relation to algorithmacy

**Documented, Roger.** Algorithmacy is a new way of navigating the world, categorically distinct from literacy, and "definitely post-text" (Hunt, 2026). The Longino/Kitcher post names intent specification, idempotent interpretation and governance intuition as working terms (Hunt, 2026). For Application Layer Communication, this brief uses the three-operation wording: interpret the intermediary, specify intent through it, and keep track of it as it changes. The tracker hook for this exchange is already an algorithmacy hook: "Strawson says speakers refer, not sentences. A prompt is a sentence waiting for a use, so intent specification is a Strawson problem."

**Proposal 1, the preferred tie: a prompt is a sentence waiting for a use.** A prompt is first of all a string. On Strawson's 1950 account, as later summarized, referring is something a speaker does with an expression on an occasion (inference from Strawson, 1950, as summarized). Specifying intent, on that mapping, is a use, not a property of the sentence-type sitting in a box. On Russell's 1905 account, a descriptive sentence already has logical content, including existence and uniqueness conditions, whether or not anyone is now using it (inference from Russell, 1905, as usually read). Neither author wrote about prompts. The contrast is the author's.

**Proposal 2: failed unique reference in generated text.** Outputs that mention "the 2024 paper by X" or "the CEO of Y" when nothing uniquely fits are, on a Russellian reading, false, and on a Strawsonian reading may fail to say something true or false (inference). Use only with a checkable example, and only as a supporting hook.

**Proposal 3: ALC read through the dispute.**

- **Specify intent.** On the Strawson mapping, a prompt specifies intent only when it is used, in a context, to do something. On the Russell mapping, the descriptive content is already in the words.
- **Interpret.** A definite description in a model's reply can be read as a used referring device, or as a sentence with truth conditions. Those are different standards for whether the output has come off.
- **Keep track.** The same prompt-string can be a different use when the model, the index or the date has changed. Russell's 1957 appeal to egocentricity, if confirmed, is the closest official hook for words such as "current" or "the latest" whose reference shifts with the occasion (inference from Russell, 1957, as quoted in excerpts).

**Proposal 4: occasion-sensitivity as a supporting hook.** Russell's charge that Strawson has confused descriptions with egocentric words (Russell, 1957, as quoted in excerpts) is the most concrete hook for reused prompts and templates that still contain "today," "current," or "the latest." Use as a supporting hook, not as a claim Russell made about software.

**Caution for the series.** The 1905-1957 texts predate language models and prompt interfaces. Do not attribute a prompt, feed or model claim to either author.

## 5. Candidate thesis lines and hook

1. **Two philosophers agree that a sentence with an empty definite description is still meaningful, yet they disagree on whether a use of that sentence is false, or neither true nor false.**
2. **A prompt is a sentence waiting for a use, and the 1950-1957 debate is the best map of what that difference is worth.**
3. **If referring is something speakers do, then writing a prompt is not yet specifying an intent (inference from Strawson, 1950, as summarized).**

**Hook.** Someone types a request into a model or a search box and hits return. The words look complete on the screen before anything happens. Then the system answers with a definite description that may or may not fit anyone or anything. Strawson has a name for the difference between the sentence on the page and the use just made of it. Russell says the logical content was already in the words, and that a failed description makes the claim false. Start there, then go back to 1905 and 1950.

**Working title options:** "A sentence waiting for a use." "Who refers, the prompt or the speaker?" "When 'the' fails."

## 6. Suggested post angles for Roger

- **Angle A (recommended): a prompt is a sentence waiting for a use, so intent specification is a Strawson problem.** It is the tracker's preferred hook, it uses the sentence/use distinction that later summaries already attribute to Strawson (1950), and it gives all three ALC operations a place without forcing a claim either author made about software.
- **Angle B: failed reference in generated text.** More concrete, easier to illustrate, and easier to over-claim, because it turns a logical dispute into a diagnosis of model error.
- **Angle C: occasion-sensitivity and keeping track.** Closest to Russell's 1957 egocentricity reply, but narrower, and dependent on reading the full 1957 note.
- **Template note.** Section 10 of the template ("Today") can carry a named platform or product. Do not name one until a checkable source supports the claim about how it refers, retrieves or reuses prompts.

## 7. Reading list to obtain

**Primary, required before drafting.** Russell (1905), from a public-domain copy (Wikisource or a scan of *Mind* 14, October 1905). Then Strawson (1950) and Russell (1957), from Oxford Academic, JSTOR, or a reprint whose pages are mapped back to *Mind*. Then Chapter 6 of Strawson (1952), confirmed against a 1952 copy.

**Secondary, verified to exist.** Strawson (1964). Donnellan (1966), with end page 304 still to be confirmed in the printed issue (Crossref lists only the start page 281). Kripke (1977), pages 255-276 (do not use 255-296 unless the printed volume shows it). van Fraassen (1968). Stalnaker (1974), editors and pages to be confirmed in the Munitz and Unger volume. Karttunen (1973), standard citation *Linguistic Inquiry, 4*(2), 169-193, but no Crossref record was found in the first pass. Neale (1990), MIT Press. The *Stanford Encyclopedia of Philosophy* entry "Descriptions," as a guide only.

## 8. Risks and misreadings to avoid

1. **Do not treat the exchange as a same-issue symposium.** Two papers, seven years apart. The 1952 book sits between them. The 1964 paper is later.
2. **Do not treat "On Denoting" (1905) as one of the two exchange pieces, and do not skip it.** It is the theory under attack.
3. **Do not confuse Mind issue numberings for 1905.** Printed new-series issue 56 and Oxford Academic / Crossref issue 4 are the same October 1905 issue. Keep 14(56) unless there is a reason to prefer XIV(4), and explain both.
4. **Do not extend Russell (1957) beyond pages 385-389.** The next article begins on p. 390.
5. **Do not take page numbers in Russell (1957) for Strawson as *Mind* (1950) pages without checking.** Russell says he is citing the 1956 Flew reprint.
6. **Do not cite the collected-papers reprint of Russell (1957) as Volume 1.** It is Volume 11.
7. **Do not describe the 1950 or 1957 papers from guesswork or from lecture notes.** This brief has not read them in full.
8. **Do not attribute prompt, feed or language-model claims to either author.** The link is inference.
9. **Do not apply Donnellan's "referential/attributive" or Kripke's "speaker's reference/semantic reference" as if they were 1950 or 1957 terms.**
10. **Do not quote a line from a secondary summary as if you had seen the page in *Mind*.** Label it "as quoted in" or confirm it.

## 9. Unverified items, in one list

- The body of Strawson (1950) beyond later summaries, including the exact example wording ("bald" or "wise"), the exact sentence/use/utterance distinction, the wording of the presupposition claim, and all *Mind* page numbers for quotations.
- The body of Russell (1957) beyond the publicly visible opening and secondary summaries, including the truth-value verdict on "The present King of France is bald," the full treatment of egocentricity, and all *Mind* page numbers for quotations.
- Whether "presuppose" (or "presupposition") is Strawson's own 1950 wording, or a term that becomes explicit only in the 1952 book.
- Page numbers in Russell (1957) that point to Flew (1956) rather than to *Mind* (1950), and the pagination of "On Referring" in that 1956 reprint.
- Reprint pagination of "On Referring" and "Identifying Reference and Truth-Values" in *Logico-Linguistic Papers* (1971 and later editions). One secondary listing put "On Referring" at pp. 1-27 in the 1971 book, but that listing also gave the wrong original *Mind* pages.
- Printed chapter titles and pages in a 1952 copy of *Introduction to Logical Theory*. The 2011 Routledge Revivals preview of the Methuen reprint lists Chapter 6, "Subjects, Predicates, and Existence," with section 7 at p. 173 and section 10 at p. 184.
- The subtitle date range of *The Collected Papers of Bertrand Russell, Volume 11*: 1943-68 on the McMaster volume page, 1947-68 on some Routledge listings.
- The end page of Donnellan (1966): 304 in standard citations and in Philosophy Documentation Center file naming, but not in the Crossref page field, which lists only 281.
- Whether Kripke (1977) should be cited as issue 1 of volume 2 (Wiley) or as volume 2 with no issue (Crossref). Do not use pages 255-296 unless the printed volume shows that range.
- A Crossref record and DOI for Karttunen (1973).
- A Crossref book DOI for Neale (1990), and the exact imprint (cloth or paperback) actually used.
- Editors, pages and imprint for Stalnaker (1974), beyond the standard citation in later bibliographies (Munitz and Unger, *Semantics and Philosophy*, New York University Press, pp. 197-213).
- The edition and page of *Human Knowledge* that Russell (1957) cites as p. 107.
- Residual copyright status of "On Denoting" outside the United States (Russell died in 1970).
- Any claim about a specific model's "reference," a platform's retrieval objective, or a prompt interface's design.

## References

Donnellan, K. S. (1966). Reference and definite descriptions. *The Philosophical Review, 75*(3), 281-304. https://doi.org/10.2307/2183143

Flew, A. (Ed.). (1956). *Essays in conceptual analysis*. Macmillan.

Hunt, R. (2026, November 28). Are texts knowledge? *Substack*. https://rogerhuntphdcand.substack.com/p/are-texts-knowledge

Karttunen, L. (1973). Presuppositions of compound sentences. *Linguistic Inquiry, 4*(2), 169-193.

Kripke, S. (1977). Speaker's reference and semantic reference. *Midwest Studies in Philosophy, 2*, 255-276. https://doi.org/10.1111/j.1475-4975.1977.tb00045.x

Neale, S. (1990). *Descriptions*. MIT Press.

Russell, B. (1905). On denoting. *Mind, 14*(56), 479-493. https://doi.org/10.1093/mind/XIV.4.479

Russell, B. (1948). *Human knowledge: Its scope and limits*. George Allen and Unwin. (Also published 1948 by Simon and Schuster, New York. Confirm which edition Russell (1957) cites as p. 107.)

Russell, B. (1957). Mr. Strawson on referring. *Mind, 66*(263), 385-389. https://doi.org/10.1093/mind/LXVI.263.385

Russell, B. (2024). Mr. Strawson on referring [1957]. In J. G. Slater & P. Köllner (Eds.), *The collected papers of Bertrand Russell: Vol. 11. Last philosophical testament* (pp. 630-634). Routledge. https://doi.org/10.4324/9781003557357-109 (Original collected-papers edition published 1997)

Stalnaker, R. C. (1974). Pragmatic presuppositions. In M. K. Munitz & P. K. Unger (Eds.), *Semantics and philosophy* (pp. 197-213). New York University Press.

Strawson, P. F. (1950). On referring. *Mind, 59*(235), 320-344. https://doi.org/10.1093/mind/LIX.235.320

Strawson, P. F. (1952). *Introduction to logical theory*. Methuen.

Strawson, P. F. (1964). Identifying reference and truth-values. *Theoria, 30*(2), 96-118. https://doi.org/10.1111/j.1755-2567.1964.tb00404.x

Strawson, P. F. (1971). *Logico-linguistic papers*. Methuen.

van Fraassen, B. C. (1968). Presupposition, implication, and self-reference. *The Journal of Philosophy, 65*(5), 136-152. https://doi.org/10.2307/2024557

Back to the [tracker](../TRACKER.md).
