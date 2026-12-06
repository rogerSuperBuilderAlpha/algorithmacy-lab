# Gemini Deep Research prompt: Strawson / Russell

For the fourth series post (proposed order; it is row 13 in the full tracker). Prepared 2026-11-29. Roger asked for a prompt to feed to Gemini Deep Research, with the output shaped like the live Longino/Kitcher post ("Are texts knowledge?", full text in [`../longino-kitcher/SOURCE_POST.md`](../longino-kitcher/SOURCE_POST.md)). The model for this prompt's own shape is [`mcdowell-dreyfus-gemini-prompt.md`](mcdowell-dreyfus-gemini-prompt.md).

**How to use.** Copy everything between the two `PASTE` lines into Gemini Deep Research. Nothing else in this file needs to go in. The prompt is self-contained.

**After Gemini answers.** Treat the output as a draft, not a source. Check every quotation, page number and DOI against the paper. The repo's citation rules are in [`../TEMPLATE.md`](../TEMPLATE.md). Supporting research notes (what is documented and what is not, from a first pass) are in [`strawson-russell-brief.md`](strawson-russell-brief.md). Update the tracker when the draft is checked.

**Known limits that shaped the prompt.** Strawson's 1950 paper and Russell's 1957 reply sit on Oxford Academic and JSTOR and are paywalled there. Russell's 1905 "On Denoting" is public domain in the United States and is openly available (Wikisource and digitized copies of *Mind* 14, October 1905). Strawson's *Introduction to Logical Theory* (1952) is a book (first Methuen, London, also Wiley, New York). Later commentary (Donnellan, 1966; Kripke, 1977; the presupposition literature) is mostly paywalled. The first pass did not read the 1950 or 1957 papers in full. The prompt tells Gemini to say when it only saw an abstract, a reprint, or a secondary quotation, and to flag every paywalled source it could not read in full. "On Denoting" can and should be read in full from a public-domain copy.

=== PASTE FROM HERE ===

# Task

You are a research assistant helping a doctoral candidate write one Substack post in a series. Produce a single, finished, source-checked draft of the post, plus an APA 7 References list and a short verification log. Use deep research: find and read the primary papers, then write the post.

The post covers one paired exchange in philosophy: P. F. Strawson's 1950 critique of Bertrand Russell's theory of definite descriptions, and Russell's 1957 reply. The dispute is whether referring is something a sentence does, with fixed truth conditions, or something a speaker does in a use of a sentence, so that a failed reference can leave the use neither true nor false. It must follow the exact structure of an existing, published model post (described section by section below).

## 1. The exchange to cover

The exchange is two papers, seven years apart, in *Mind*. It is not a same-issue symposium. Strawson opens in July 1950. Russell replies in a short discussion note in July 1957. There is no Strawson rejoinder in *Mind*. Strawson's *Introduction to Logical Theory* (1952) falls between the two papers and develops the presupposition account. Later essays (especially Strawson, 1964) are restatements, not part of the 1950-1957 pair. The post must say plainly that this is a two-piece, delayed reply, not a four-piece issue like the series' first post.

Primary pieces, in historical order, plus the indispensable background paper:

1. Russell, B. (1905). On denoting. *Mind, 14*(56), 479-493. https://doi.org/10.1093/mind/XIV.4.479

   This is background, not one of the two exchange pieces, but the post cannot proceed without it. Crossref and Oxford Academic list the item as Volume XIV, Issue 4, pages 479-493, with that DOI. The printed new-series running head, and JSTOR, list it as New Series, Vol. 14, No. 56 (October 1905), pages 479-493. Both numberings refer to the same issue. Keep 14(56) as the printed issue number unless you find a reason to prefer issue 4, and explain the two systems in the verification log. Do not "correct" 14(56) away. Oxford Academic's title carries a series prefix (Roman "II," followed by a dash and "ON DENOTING"). Cite the article as "On denoting."

   The essay is in the public domain in the United States (published 1905). Open copies include Wikisource and digitized scans of the October 1905 issue. In some life-plus-70 jurisdictions, residual copyright may still apply because Russell died in 1970. Use a public-domain or otherwise lawful copy, and say which copy you read.

2. Strawson, P. F. (1950). On referring. *Mind, 59*(235), 320-344. https://doi.org/10.1093/mind/LIX.235.320

   Crossref lists the volume as LIX, issue 235, pages 320-344, DOI 10.1093/mind/lix.235.320 (same record). Oxford Academic confirms Volume LIX, Issue 235, July 1950, pages 320-344. Oxford Academic's title carries a series prefix (Roman "III," followed by a dash and "ON REFERRING"). Cite the article as "On referring." JSTOR lists New Series, Vol. 59, No. 235 (July 1950). These citations were checked against Crossref and the Oxford Academic issue page. Do not change them unless you find a published typographical correction and log it.

3. Russell, B. (1957). Mr. Strawson on referring. *Mind, 66*(263), 385-389. https://doi.org/10.1093/mind/LXVI.263.385

   Crossref lists the volume as LXVI, issue 263, pages 385-389, DOI 10.1093/mind/lxvi.263.385 (same record). Oxford Academic confirms Volume LXVI, Issue 263, July 1957, pages 385-389, and places the piece under Discussions, not among the main articles. The next item in that issue, D. M. MacKay's "Complementary Descriptions," begins on p. 390. Do not extend Russell's pages to 392 or any later number. Cite the title as "Mr. Strawson on referring." These citations were checked against Crossref and the Oxford Academic issue page. Do not change them unless you find a published typographical correction and log it.

Related later restatements and reprints, not substitutes for the 1950-1957 pieces:

- Strawson, P. F. (1952). *Introduction to logical theory*. Methuen. A concurrent New York issue was published by John Wiley & Sons in 1952 (confirmed by a 1953 review in *The Journal of Symbolic Logic*). The Methuen first edition is dated 1 October 1952 on the reprint title leaf seen in the 2011 Routledge Revivals preview, and runs to x + 266 pages. Chapter 6 is titled "Subjects, Predicates, and Existence." In that contents list, section 7 is "The realistic solution: presupposition and entailment" (p. 173) and section 10 is "Singular statements beginning with 'the' and 'a'" (p. 184). Confirm chapter titles and pages against a 1952 copy before citing them. Use this book only as background for claims you can verify in it, and label that material as background.

- Strawson, P. F. (1964). Identifying reference and truth-values. *Theoria, 30*(2), 96-118. https://doi.org/10.1111/j.1755-2567.1964.tb00404.x

  Later restatement, not part of the 1950-1957 pair. Confirm any reprint pagination separately (it is collected in *Logico-Linguistic Papers*).

- A reprint of "On Referring" appears in Flew, A. (Ed.). (1956). *Essays in conceptual analysis*. Macmillan. A 1959 review in *Philosophy* gives the imprint as London: Macmillan & Co. Ltd., 1956, pp. xi + 265. Russell (1957) says the references that follow in his reply are to this reprint, not to the 1950 *Mind* pagination. If you use a page number from Russell's reply, check whether it points to Flew (1956) or to *Mind* (1950), and say which. The citation of record for Strawson's paper remains Strawson (1950).

- Strawson, P. F. (1971). *Logico-linguistic papers*. Methuen. A later collected-papers volume. Confirm printed pagination before citing any reprint pages from it. One secondary listing put "On Referring" at pp. 1-27 in this book; that listing also misstated the original *Mind* pages, so treat the reprint pages as unverified until you see the book.

- A reprint of Russell (1957) appears as "Mr. Strawson on Referring [1957]" in *The Collected Papers of Bertrand Russell, Volume 11* (Routledge). Crossref gives https://doi.org/10.4324/9781003557357-109, pages 630-634, issued 3 July 2024, with editors named in the record as John G. Slater and Peter Köllner. That 2024 DOI is a later Routledge issue of the collected-papers volume. The original collected-papers edition is commonly dated 1997, under the title *Last Philosophical Testament*. Publisher pages disagree about the subtitle's date range (1943-68 on the McMaster volume page, 1947-68 on some Routledge listings). Confirm the printed title page before citing the book. Do not cite this reprint as Volume 1 (an earlier note in the series files made that error). The citation of record for the reply remains Russell (1957) in *Mind*.

Candidate later commentary, to be used only if you can verify the text and only as later commentary, labeled as such:

- Donnellan, K. S. (1966). Reference and definite descriptions. *The Philosophical Review, 75*(3), 281-304. https://doi.org/10.2307/2183143

  Crossref confirms title, author, journal, volume, issue (3), July 1966, DOI, and start page 281, but lists no end page. The end page 304 is the standard citation and matches the Philosophy Documentation Center file naming for this article. Confirm 281-304 against the printed issue or the publisher PDF before treating the end page as final.

- Kripke, S. (1977). Speaker's reference and semantic reference. *Midwest Studies in Philosophy, 2*, 255-276. https://doi.org/10.1111/j.1475-4975.1977.tb00045.x

  Crossref confirms title, author (Saul Kripke only), journal, volume 2, pages 255-276, and the DOI. Crossref lists no issue number. The Wiley page lists Volume 2, Issue 1, September 1977. Some bibliographies give pages 255-296; do not use that range unless you see it in the printed volume. Do not add "Philosophy Documentation Center" as an author (it appears as a spurious additional author in some metadata). A later reprint appears in Kripke, S. (2011). *Philosophical troubles: Collected papers, volume 1*. Oxford University Press, at pp. 99-124 in the Crossref chapter record (https://doi.org/10.1093/acprof:oso/9780199730155.003.0005). Confirm those reprint pages before citing them. The citation of record remains Kripke (1977).

- Neale, S. (1990). *Descriptions*. MIT Press. Confirmed on the MIT Press catalog (cloth ISBN 9780262140454; a paperback ISBN 9780262640312 also appears). No Crossref book DOI was found in the first pass. Confirm the imprint you actually used.

The shape is a critique and a delayed reply. Strawson is Side A: he opens the 1950-1957 exchange, and the series lists him first. Russell is Side B: the 1905 theory of descriptions is the view Strawson attacks, and "Mr. Strawson on Referring" is the 1957 reply. Label 1905 as background whenever you use it. Label 1952, 1964, Donnellan, Kripke, and later presupposition work as background or later commentary, not as part of the two-paper exchange.

### What is already known (use it, but verify it)

These points come from published abstracts, the *Stanford Encyclopedia of Philosophy* entry "Descriptions," Oxford Academic issue pages, a Routledge chapter abstract of Russell (1957), and other secondary discussions. Confirm each against the full text where you can get it. If you cannot, keep the claim to what the abstract or secondary source supports, label it "as quoted in" or "as summarized in," and say so in the verification log. Do not write as if you had the 1950 or 1957 PDF if you did not.

- Russell's 1905 paper offers a theory of **definite descriptions** (phrases of the form "the so-and-so"). On the standard reading, a sentence such as "The present King of France is bald" is analyzed as saying that there is one and only one present King of France, and that he is bald. If nothing uniquely satisfies the description, the sentence is false, not meaningless, and not lacking a truth-value. The theory is designed to explain how such a sentence can be significant even when nothing answers to the description, without positing a Meinongian nonexistent object. Famous examples in the paper include "the present King of France" and "Scott is the author of Waverley." Confirm the exact wording, the formal analysis, and the examples in the 1905 text, which you should be able to read in full.
- Strawson's 1950 paper, as later summarized, distinguishes a **sentence**, a **use** of a sentence, and an **utterance**. Referring, on this account, is something a person does with an expression on an occasion, not something an expression or a sentence does by itself (Strawson, 1950, as summarized in later discussions, including the *Stanford Encyclopedia of Philosophy* entry "Descriptions"; confirm in the 1950 text). The sentence "The present King of France is bald" (or "wise," depending on the wording you actually find) remains meaningful as a sentence. A present use of it, when there is no present King of France, is neither true nor false, because the use **presupposes**, rather than entails, that there is a unique present King of France. If that presupposition fails, the question of truth or falsity does not arise in the ordinary way. Confirm the exact example wording ("bald" or "wise"), the sentence/use/utterance distinction, and the presupposition claim in the 1950 text. Do not assign page numbers from lecture notes or secondary handouts unless you have seen those pages in Strawson (1950) or can label them "as quoted in."
- Russell's 1957 reply, in the publicly visible opening, says that Strawson's 1950 article is intended to refute the theory of descriptions, that some philosophers Russell respects think it has done so, and that a polemical reply is therefore called for. Russell says he is "totally unable to see any validity whatever in any of Mr. Strawson's arguments" (Russell, 1957, opening, as quoted in the Routledge collected-papers abstract and in publicly posted first-page excerpts; confirm in the 1957 text). He says the gist of Strawson's argument is to identify two problems Russell had regarded as distinct: the problem of descriptions and the problem of **egocentricity** (words whose reference depends on the occasion of use, such as "present" or "this"). He says that if "present" in "the present King of France" were replaced by "in 1905," "the whole of his argument would have collapsed" (Russell, 1957, as quoted in publicly posted excerpts; confirm in the 1957 text and give the *Mind* page). He offers non-egocentric examples, including mathematical descriptions, and he refers to his earlier discussion of egocentric words in *Human Knowledge* (Russell cites p. 107 of that book in the excerpted opening; confirm the book edition and the page). On the standard later reading, Russell continues to treat a present utterance of "The present King of France is bald" as false (as summarized in the *Stanford Encyclopedia of Philosophy* entry "Descriptions"). Confirm that truth-value claim in the 1957 text. The piece is only five pages. Read all of them if you can get them.
- Do not treat "presupposition," "speech-act," "pragmatic," "referential," or "attributive" as labels the 1950 or 1957 texts themselves use unless you find those words, or close equivalents, in the papers. "Presuppose" and related wording need to be checked in Strawson (1950) and in the 1952 book. "Referential" and "attributive" are Donnellan's later terms. "Speaker's reference" and "semantic reference" are Kripke's later terms.

## 2. The model post you must match

The published model post is "Are texts knowledge?" by Roger Hunt (https://rogerhuntphdcand.substack.com/p/are-texts-knowledge), on the 2002 Longino/Kitcher exchange. It is about 4,471 words. Fetch and read it before you write. Match its structure, voice and rhythm. Do not copy its sentences or its content.

**Voice.** Third person, plain, explanatory, written for curious, educated readers who are not philosophers (people who work with AI systems, organizations or platforms). Every technical term is bolded and defined in the sentence that introduces it. Every abstract claim is followed by a concrete everyday example (the model uses footprints in mud, a London Underground map, a courtroom witness). Headings are claims or names, not labels. Paragraphs are short.

**Section order. Produce all eleven sections, in this order.**

| # | Section | Words | What it does |
|---|---|---|---|
| 1 | Algorithmacy frame | 150-180 | A blockquote in Roger's first-person voice. Do not impersonate him at length. Write a three-sentence suggested version, mark it **[SUGGESTION FOR ROGER]**, and keep it consistent with section 3 below. It states the algorithmacy claim, the literacy analogy, names the debate, and tells readers to run the post through an LLM, add their own contribution, and go do something. |
| 2 | Thesis line | 30-40 | One bolded sentence: what the debaters agree on and where they split. The model: "Two philosophers of science agree that no book or journal article ever settles the truth for good, yet they disagree deeply on what makes science trustworthy." |
| 3 | Hook and stakes | 200-250 | Four short paragraphs. An everyday scene that makes the shared problem visible. Both main thinkers reject the common picture. They also reject the opposite extreme. Then one paragraph naming the real disagreement and promising to trace it. |
| 4 | The picture both reject | 280-320 | A bolded heading in the style of "How the Old Storybook Picture of Science Fell Apart". Name the older or naive view (for example, that a subject-predicate sentence is meaningful only if its subject names an existing object, or that empty descriptions make a sentence nonsense), explain it in two or three sentences, then give exactly three numbered or bulleted problems with it. Confirm from the texts that both authors really do reject that picture. If the shared rejection is narrower than this, say what it actually is, and do not invent a third problem to fill a slot. |
| 5 | Side A: Strawson | 900-1,000 | Heading in the form "Name: their claim as a sentence". A one-paragraph intro with the bolded name of the view. Then four numbered subsections. Each has a claim as its own heading, a concrete example, one bolded term glossed once, and one contrast with a view the reader might confuse it with. Rely on "On Referring" first. Use *Introduction to Logical Theory* and the 1964 paper only where you can verify them, and label that material as background or later restatement. |
| 6 | Side B: Russell | 750-850 | Same shape. Open by saying how Russell reaches a verdict about Strawson's critique from the 1905 theory and from the distinction between descriptions and egocentricity. Three numbered subsections. Rely on the 1957 reply first, with "On Denoting" used as labeled background wherever the 1957 piece depends on it. Use *Human Knowledge* or the collected-papers reprint only where you can verify them, and label them as background or reprint. |
| 7 | The exchange | 550-650 | Say where and when it was published and who wrote what. State that it begins with "On Referring" in *Mind* 59(235), July 1950, and continues, seven years later, as a short discussion note, "Mr. Strawson on Referring," in *Mind* 66(263), July 1957. Then three numbered fault lines of 100-120 words each: A's position, B's objection, and the stake. Then a five-row comparison table (Question / Strawson / Russell). Then one bridge figure who sits between the sides (Donnellan, 1966, or Kripke, 1977, or another later commentator the texts support). |
| 8 | Friction | 300-350 | A heading in the style of "Where Both Ideals Run Into Real-World Friction". One sentence per later critic, a bolded name for the problem, a named scholar and a concrete failure case. Four problems for Strawson, two for Russell, or another split the later literature actually supports. Do not invent a critic to fill a slot. |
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

Pick ONE primary angle and write sections 1, 3 and 10 around it. Mention the others only if sources support them. All of these are the author's proposals, not positions held by Strawson or Russell. Mark every inference as such.

**Angle A (preferred): a prompt is a sentence waiting for a use, so intent specification is a Strawson problem.** A prompt typed into a model, a search box or a ranking interface is, in the first instance, a string: a sentence, or a sentence-like expression, sitting on a page. On Strawson's account, referring (and, by a natural extension, requesting or instructing) is something a speaker does with that string on an occasion, not something the string does by itself. The prompt has not yet specified an intent until it is used, in a context, by someone, to do something. On Russell's account, a descriptive sentence already has logical content, including existence and uniqueness conditions, whether or not anyone is now using it, and a failure of those conditions makes the sentence false rather than empty. ALC tie: to **specify intent** is, on the Strawson mapping, to use a prompt, not merely to write one; on the Russell mapping, the descriptive content is already there in the words, and the occasion matters less than the analysis of the sentence. To **interpret** an output is to decide whether a definite description in the reply (a named official, a cited paper, a unique result) has been used to refer, or whether it is enough that the sentence have truth conditions. To **keep track** matters because the same prompt-string can be a different use when the model, the index or the surrounding context has changed, even though the words are unchanged.

**Angle B: failed reference in generated text.** Model outputs often contain definite descriptions that do not uniquely fit anything ("the 2024 paper by X on Y," "the CEO of Z"). On a Russellian reading, those sentences are false. On a Strawsonian reading, the use may fail to say something true or false, because a presupposition of unique reference has not been met. Use this only as a supporting hook, and only with a checkable example. Neither author wrote about language models.

**Angle C: occasion-sensitivity and keeping track.** Russell treats some of Strawson's cases as problems of egocentric words, whose reference shifts with the occasion, and he thinks the theory of descriptions is a different problem. A saved prompt, a reused system instruction, or a template that still contains "current," "today," or "the latest" is an occasion-sensitive string. Ask what happens to interpretation and to keeping track when the words stay fixed and the occasion changes. This is a supporting hook, not the preferred main angle.

**Caution.** The 1905-1957 exchange predates language models, ranked feeds and prompt interfaces. Any link from Strawson or Russell to a specific platform, model or prompt practice is inference. Do not state a system's design objective, or claim that a model "refers," unless you can cite a checkable source (a company document, a regulator's filing, or a peer-reviewed study).

## 5. Sources to find and verify

Find and read, in this order: Russell (1905), from a public-domain or otherwise lawful copy; Strawson (1950), from Oxford Academic, JSTOR, or a reprint whose pagination you map back to *Mind*; Russell (1957), likewise; then the 1952 book, where the 1950-1957 claims depend on it; then Strawson (1964), Donnellan (1966), and Kripke (1977) if you use them as later commentary.

Candidate later critics and background to check (seen in a first search; verify each exists, says what you claim, and that the year, venue and pages are right):

- Donnellan (1966) and Kripke (1977), bibliographic details above.
- Strawson (1964), bibliographic details above.
- van Fraassen, B. C. (1968). Presupposition, implication, and self-reference. *The Journal of Philosophy, 65*(5), 136-152. https://doi.org/10.2307/2024557
- Stalnaker, R. C. (1974). Pragmatic presuppositions. In M. K. Munitz & P. K. Unger (Eds.), *Semantics and philosophy* (pp. 197-213). New York University Press. Confirm editors, pages and imprint before citing. No Crossref book-chapter DOI was confirmed in the first pass.
- Karttunen, L. (1973). Presuppositions of compound sentences. *Linguistic Inquiry, 4*(2), 169-193. This is the standard citation in later bibliographies. A Crossref record and DOI were not confirmed in the first pass. Verify before use, and omit the DOI if you cannot confirm one.
- Neale (1990), bibliographic details above.
- The *Stanford Encyclopedia of Philosophy* entry "Descriptions" may be used as a guide to the literature, not as a substitute for the primary papers. If you quote it, cite it as a secondary source and give the current entry's author and revision date.

For section 9 and section 10, you must find your own candidates. Possible leads, each to be verified before use and dropped if you cannot confirm them: work on presupposition and factive verbs, definite descriptions in formal semantics, speaker's reference, hallucination or fabricated unique reference in language-model evaluation, and published accounts of how prompts are reused across changed contexts. Do not use any lead you cannot confirm.

**Paywalls (flag them).** If a source is paywalled and you could not read the full text, say so in the verification log, name the publisher or platform, and keep the post's claim to what an abstract, review or openly quoted passage supports. Do not reconstruct an argument from bibliographic metadata. This was a problem in an earlier post in the series, where paywalled pieces were over-described. Do not repeat that error. In particular, do not describe Strawson (1950) or Russell (1957) as read unless you read them. "On Denoting" (1905) is the exception: a public-domain text is available, and you should read it.

## 6. Output rules (follow every one)

1. **Never invent anything.** No invented citations, DOIs, page numbers, quotations, data, scholars or products. If you cannot confirm a source exists and says what you claim, leave it out or mark it **[unverified]** in the text.
2. **Quote only text you have read, with the page.** A quotation taken from a secondary source must be labeled "as quoted in" with that source. If you saw only an abstract, say "abstract" in the verification log. If you saw a reprint, cite the original year and give the original pages if you have them; if you have only reprint pages, say so.
3. **Mark inferences.** When the post connects a philosopher to a platform, a model, a prompt or a feed, label it as the author's proposal or inference in the sentence itself.
4. **Claim-first prose.** Open each paragraph with its claim. Put evidence after.
5. **APA 7 citations at the end of the sentence, in parentheses.** Never author-leading. Write "Referring is something someone can use an expression to do, not something an expression does (Strawson, 1950, p. 326)." Do not write "Strawson (1950) argues that." When two works share an author and year, use 1950a, 1950b and so on, in References order. Assign those suffixes by strict APA 7 order: alphabetically by title, ignoring initial articles (*A*, *An*, *The*). Do not assign suffixes by chronological or issue order. If an author has only one work in that year, do not add a suffix. In the bullet lists of sections 8 to 10, a scholar's name may appear in bold as the label of the bullet (as in the model), but the claim sentence still ends with the parenthetical citation.
6. **No em-dashes.** Use a period, a comma, or parentheses. Do not use en-dashes as dashes either (page ranges use a hyphen).
7. **No filler patterns.** No "not X, it's Y" pivots. No "it's worth noting", "let's unpack", "delve" or "tapestry". No rhetorical-question stacks. No closing aphorism at the end of a paragraph. No triads used only for cadence. No hedging filler. Name the actor and use the active voice.
8. **Gloss on first use.** Bold each technical term and define it in the same sentence.
9. **A References section in APA 7**, after section 11, listing every work cited in the post. Include DOIs only if you confirmed them. Italicize titles using asterisks.
10. **Do not describe a paywalled piece as read unless you read it.** Where the post depends on an argument you could not read, say that in the verification log and keep the post's claim to what the abstract, a reprint you did read, or a quoted secondary source supports. Flag each such source as paywalled and name what you actually accessed.

## 7. Deliverables, in this order

1. **The post**, sections 1 to 11, in Markdown, with headings in the model's style (bold claim-style headings, numbered subsections).
2. **References** (APA 7).
3. **Verification log**: a table with one row per factual claim that rests on a source, giving the claim, the source, what you actually accessed (full text, abstract, quoted in a secondary source), whether the source was paywalled, and a status: VERIFIED, PARTLY VERIFIED, or UNVERIFIED. Then a list of every item you marked [unverified] in the post.
4. **Open questions for the author**: anything you could not resolve, any place where two sources disagree (including the 14(56) versus XIV(4) numbering for "On Denoting," reprint paginations, and the Volume 11 subtitle date range), and any place where a later restatement (1952, 1964, Donnellan, Kripke) shifts a 1950 or 1957 claim.

Write the post for readers, and keep the verification log honest. A shorter draft that is true is better than a longer one that is not.

=== PASTE TO HERE ===
