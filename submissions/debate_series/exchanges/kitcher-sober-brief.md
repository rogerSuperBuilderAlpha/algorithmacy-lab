# Research notes: Kitcher / Sober

**Role of this file.** Roger's instruction is that the working brief for each exchange is the Gemini Deep Research prompt, here [`kitcher-sober-gemini-prompt.md`](kitcher-sober-gemini-prompt.md). This file keeps the first-pass research notes behind that prompt (what is documented, what is inference, what is unverified). Use the prompt first.

**Source limits, read first.** Read in full: all three primary pieces, as page images of the printed *Philosophy of Science* pages (JSTOR-generated PDFs) posted as course readings on Joel Velasco's teaching page for a systematics course (joelvelasco.net/teaching/systematics/). Kitcher's "Species" has a usable text layer; the text was checked against the page images where the layer runs words together or scrambles a line (notably p. 310). Sober's comment and Kitcher's reply are image-only scans; they were read through OCR (Tesseract 5.5) and every quotation used in the prompt was spot-checked against the page image. These course copies are not publisher or author copies; they were used only to read the text and confirm pages, and the post should cite the journal. Read on Cambridge Core (the journal's current host): the article landing pages for all three pieces (titles, issue data, "Published online by Cambridge University Press: 01 April 2022"); the abstract of Holsinger (1984); the first-page footnote and the reference list of Holsinger (1987). Cambridge Core's first-page preview PDFs returned an access page, not a page image. **Not read:** Ghiselin (1974), Hull (1976, 1978), Mayr, Hennig, Sober (1980), Dupré (1981, 1993, 1999), Kitcher (1989, 2001, 2003 reprint), Holsinger (1984, 1987) beyond the parts named, Mishler and Brandon (1987), Ereshefsky (1992), Stanford (1995), Hull (1999), de Queiroz (2007), Bowker and Star (1999), and Kleinberg (2002) beyond its abstract. A copy of Kitcher (1989) was downloaded from the same course page but not read for this pass. Bibliographic records checked: Crossref and doi.org for the three primary pieces and every DOI listed in the References below; JSTOR stable IDs 187426, 187427 and 187978; Ereshefsky's *Stanford Encyclopedia of Philosophy* entry "Species" (substantive revision 1 April 2022); the IAB Tech Lab Audience Taxonomy page; Google's Privacy Sandbox blog post of October 17, 2025; the archived Topics API repository on GitHub; the NeurIPS proceedings page for Kleinberg (2002). The mappings onto user taxonomies, retired platform taxonomies, clustering and algorithmacy are **proposals** (inference), not positions Kitcher or Sober took.

## 1. The exchange

**The pieces.** Three items in one volume of *Philosophy of Science*:

| Order | Author | Title (as printed) | Issue | Pages | DOI | Received (as printed) |
|---|---|---|---|---|---|---|
| Paper | Philip Kitcher (University of Minnesota) | Species | 51(2), June 1984 | 308-333 | 10.1086/289182 | April 1983 |
| Comment | Elliott Sober (University of Wisconsin-Madison) | Sets, Species, and Evolution: Comments on Philip Kitcher's "Species" | 51(2), June 1984 | 334-341 | 10.1086/289183 | June 1983 |
| Reply | Philip Kitcher (University of Minnesota) | Against the Monism of the Moment: A Reply to Elliott Sober | 51(4), December 1984 | 616-630 | 10.1086/289208 | August 1983; revised October 1983 |

Crossref matches all three for author, title, volume, issue, pages and issue month (checked 2026-12-03). All three DOIs resolve to Cambridge Core.

**Origin.** The exchange began at a live session. Kitcher's first note says an earlier version "was given at the Eastern Division meeting of the American Philosophical Association in December 1982," and thanks "my commentator, Elliott Sober," and "Alex Rosenberg, who chaired the session" (Kitcher, 1984b, p. 308, note †). Sober's note says his paper "is a descendent of one I read at the 1982 Eastern APA symposium on species, commenting on an ancestor of Philip Kitcher's present paper" (Sober, 1984, p. 334, note †). The shape is paper, comment, reply. The comment and the paper were revised after the session and printed together; the reply answers the printed comment six months later.

**APA suffixes.** Strict APA 7 orders same-author, same-year works by title. So **Kitcher, 1984a** is "Against the monism of the moment" (the reply) and **Kitcher, 1984b** is "Species" (the paper). Holsinger (1987) cites them the other way round. The prompt fixes the APA order and tells Gemini to log it.

**Neighbors.** Kent E. Holsinger's "The Nature of Biological Species" (*Philosophy of Science, 51*(2), 293-307) is printed directly before Kitcher's paper. Its abstract says it is "preferable to regard a species as an individual precisely to emphasize this internal structure." Kitcher thanks Holsinger in his first note. It is context, not part of the exchange. Holsinger's 1987 Discussion piece, "Pluralism and Species Concepts, or When Must we Agree with One Another?" (*54*(3), 480-485), thanks "Philip Kitcher and Elliott Sober" for comments on a draft; its subtitle is close to the series question.

**Behind the paper.** Kitcher's first note mentions a "much longer manuscript on this topic (*Species*, eventually to be published in revised and expanded form by Bradford Books)." No such book was found. The paper was reprinted as "Species (1984)" in Kitcher's *In Mendel's Mirror* (2003, pp. 113-134; Crossref).

**Section structure.** "Species": "1. Pluralistic Realism" (p. 308), "2. Sets versus Individuals" (p. 310), "3. The Troubles of Monism" (p. 315), "4. The Possibility of Pluralism" (p. 320), "5. Three Consequences" (p. 328). Sober: no headings. Reply: "1. The Requirements of Modality" (p. 616), "2. Individualism in Retreat" (p. 620), "3. Genealogical Imperialism" (p. 625).

## 2. Each side's core claims

**Kitcher (documented, 1984b).** The abstract names the view: "I defend a view of the species category, pluralistic realism, which is designed to do justice to the insights of many different groups of systematists" (p. 308). Four theses (pp. 308-309): species can be treated as sets of organisms; "there is no unique relation which is privileged in that the species taxa it generates will answer to the needs of all biologists and will be applicable to all groups of organisms. In short, the species category is heterogeneous" (p. 309); there are two main approaches, by "structural similarities" and by "phylogenetic relationships," each with "several legitimate variations" (p. 309); and pluralism about species taxa "is not only compatible with realism about species" (p. 309). He frames the whole paper with "the cynic's" definition: species are what competent taxonomists recognize, and competent taxonomists are those who recognize the true species (p. 308). He closes: "The cynic's definition may be the beginning of wisdom about species. But it is only the beginning" (p. 331).

- *Sets, not individuals.* The argument "Species evolve. Sets are atemporal entities. Hence sets cannot evolve. Therefore species are not sets" commits "the fallacy of incomplete translation" (p. 311). Believing species are sets "does not entail believing" their members share a property (p. 310).
- *Every monist concept fails somewhere.* Mayr's biological species concept is "in its native habitat" with the *Anopheles* sibling species (p. 317), but it would send paleontologists on "a risky trip around Robin Hood's barn" (p. 317) and fails for asexual organisms (pp. 317-319). On his account, "biology needs a number of different approaches to the division of organisms" (p. 319).
- *Two kinds of inquiry.* Structural explanation and historical explanation; "Neither mode of explanation is more fundamental than the other" (pp. 320-321). Historical grouping needs a **principle of continuity** and a **principle of division** (p. 324).
- *No Babel.* Geneticists live with several ways of segmenting DNA by noting "explicitly the principle of segmentation that is being used" (p. 327); paleontologists "are likely to misunderstand one another unless they make clear their principle of lineage division" (p. 327). "To allow pluralism about species and to deny the need for a 'general reference system' in biology is not to unlock the doors of Babel" (p. 327).
- *Realism.* On his account, "the patterning of nature generated in different areas of biology may cross-classify the constituents of nature" (p. 330).

**Sober (documented, 1984).** He opens by warning that philosophers may "take seriously a possible interpretation of the species concept that no longer plays a role in evolutionary theorizing" (p. 334). The genealogical concept "is a going concern," and it "is preempting the word 'species' for itself" (p. 334). He sides with Ghiselin and Hull, for whom species "are chunks of the genealogical nexus" and "individuals whose parts are organisms" (p. 335): "I am not so nonpartisan" (p. 335).

- *Natural kinds are not species.* "Predator may be one; sexuality may be another. But these are not species concepts" (p. 335). "Similarity without theory is empty" (p. 336).
- *A species is not a set.* "If I did not exist, that set would not exist. Yet the species would" (p. 337). Three further objections to Kitcher's reply (p. 338), ending "I suspect the reason is that species aren't sets at all" (p. 338).
- *Grants a point.* The incomplete-translation objection is "entirely correct," though he doubts Hull relied on it (p. 338).
- *Retrospective individuation.* Species individuation "is retrospective" (p. 339); founders are founders "precisely because of what happened later" (p. 339).
- *Limited pluralism.* Inside the historical conception he allows there may be "no unique criterion of individuation" (p. 340) and ends: "For the foreseeable future, pluralism is the 'null hypothesis' that we should attempt to refute" (p. 341).

**Kitcher's reply (documented, 1984a).** "There are rumblings of a new orthodoxy in philosophical systematics" (p. 616); "My present task is to explain why I remain unrepentant" (p. 616). On modality, the requirements "merely oblige us to take care to formulate our modal claims about species in a perspicuous way" (p. 620). On individuals, an olive branch: "You can do the same biology and philosophy of biology in terms of mereology or in terms of standard set theory" (p. 624). On pluralism, Sober's view "allows a limited pluralism," and "I don't want to settle for limited pluralism" (p. 625). "The heart of my pluralism is the thesis that the problem rests on a false presupposition: there is no one, privileged way to divide up the totality of organisms so as to pick out the true minimal units of diversity" (p. 626). On the word: "the issue does not concern words but the roles that certain words are intended to play in biological discourse" (p. 629). Close: "We should not be led to ignore it by the allure of the monism of the moment" (p. 630).

**What both accept (documented).** Evolution, not fixed essences, explains biological diversity (Sober, 1984, p. 336; Kitcher, 1984b, p. 315, note 11, where he stays "agnostic" about non-trivial essences). Genealogy is a legitimate basis for grouping (Kitcher, 1984b, p. 324; Sober, 1984, pp. 334-335). "All swans are white" is no law (Kitcher, 1984b, p. 312; Sober, 1984, p. 338). Species are not mere fictions (Kitcher, 1984b, p. 309).

## 3. Fault lines

1. **Set or individual?** Kitcher argues that species can be sets and that the individuality arguments rest on incomplete translation (Kitcher, 1984b, pp. 310-315). Sober answers with a modal argument and three objections (Sober, 1984, pp. 337-338). Kitcher replies that modal claims need care, not a new ontology, and then offers the draw: set or sum, "it doesn't make much difference" (Kitcher, 1984a, pp. 616-625). *Documented.* By the end of the reply, this fault line has nearly closed on Kitcher's telling. Whether Sober would agree is not in the exchange.
2. **One species concept or several?** Kitcher says no single relation serves all biologists and all organisms (Kitcher, 1984b, pp. 315-327). Sober says the genealogical program is the going concern and other groupings are natural kinds by other names, while allowing pluralism inside genealogy (Sober, 1984, pp. 334-336, 340-341). Kitcher refuses to settle for "limited pluralism" and gives cases where descent is the wrong grouping (Kitcher, 1984a, pp. 625-630). *Documented.* This is the live disagreement.
3. **Who owns the word, and when is a species born?** Sober says the genealogical program is "preempting the word 'species'" and that species individuation is retrospective (Sober, 1984, pp. 334, 339). Kitcher says the issue concerns "the roles that certain words are intended to play," calls the genealogical brief "historically shortsighted," and says divergence criteria can date speciation without waiting for history (Kitcher, 1984a, pp. 626-629). *Documented.*

**The bridge to the model post (inference, to state carefully).** In "Are texts knowledge?", the 2002 Kitcher argues that overlapping maps must be consistent, against Longino's pluralism (the model post's table: "Modest pluralism" against "Ineliminable pluralism"). In 1984 Kitcher is the pluralist against Sober. Cross-classification is not contradiction, so the two may be consistent. Gemini is told to raise this once and to put Kitcher's own reconciliation, if any, in open questions.

## 4. Relation to algorithmacy

**The weak fit, stated plainly.** The series is about texts, knowledge and algorithmic platforms. This exchange is about how biologists should divide organisms into species. Neither paper discusses texts, readers or software. Kitcher's "software" and "hard wiring" (Kitcher, 1984b, p. 323) is a metaphor for developmental programs in organisms. The tracker's own footnote lists Kitcher/Sober among the weakest fits.

**The narrow tie (proposal; inference).** Platforms sort users into groupings (segments, interest categories, audiences). Different vendors sort the same population differently, and each sorting can work for its purpose. The question "When two taxonomies of the same users both work, must they agree?" is the tracker's summary question for this row, and it is the question Kitcher and Sober ask about organisms. The transferable piece is method, not doctrine: Kitcher's requirement that investigators "note explicitly the principle of segmentation that is being used" (Kitcher, 1984b, p. 327) maps onto **intent specification** (state the principle of division before reporting a count or requesting an audience). Sober's point that one program can preempt a word maps onto **governance intuition** (who decides which grouping keeps the name). Kitcher's "monism of the moment" maps onto **keep track** (reference taxonomies get versioned and retired).

**Where the tie belongs.** Only in sections 1 and 11 of the post. Sections 3 to 10 stay with the biology and the philosophy. The prompt asks Gemini to include one candid sentence that the tie is narrow.

## 5. Candidate thesis lines and hook

**Thesis candidates (not decisions).**

- "Two philosophers of biology agree that species are products of evolution and that grouping organisms by descent is legitimate, yet they split over whether a species is a set or an individual and over whether biology needs one species concept or several."
- Shorter: "Kitcher and Sober agree that evolution made species, yet disagree over whether biology must sort life in one way."

**Hook candidates.**

- Two teams sort the same population. Both groupings work for their jobs, and they disagree at the edges. Then the cynic's definition (Kitcher, 1984b, p. 308) as the turn.
- The 999-in-1000 diagnostic machine (Kitcher, 1984b, p. 318): a concept that works almost everywhere and is still treated as universal.
- The paleontologist's "risky trip around Robin Hood's barn" (Kitcher, 1984b, p. 317) as an everyday image of forcing one tool onto the wrong job.

## 6. Suggested post angles for Roger

**Angle A (preferred): vendor audience taxonomies.** The IAB Tech Lab's Audience Taxonomy page says vendors used "custom taxonomies" with "little or no standardization," so that one could call a segment "Auto-intenders" and another "In-market for cars," and lists demographic, interest-based and purchase-intent approaches (page read 2026-12-03; "Last updated: December 11, 2024"; version 1.1 released April 2020). Kitcher reading (inference): several principles of division, each fit for a question; the remedy is to name the principle. Sober reading (inference): a common taxonomy is a bid for one reference system, close to what Kitcher calls Hennig's "single general reference system" (Kitcher, 1984b, p. 320).

**Angle B: a retired taxonomy.** Google's Topics API used a public taxonomy (469 topics in taxonomy_v2.md, counted 2026-12-03; repository archived). Google's Privacy Sandbox post of October 17, 2025 retires "Topics (Chrome and Android)" among other technologies, citing "low levels of adoption." Kitcher reading (inference): the monism of the moment in miniature. Sober reading (inference): which grouping keeps the name depends on which program remains a going concern.

**Angle C: the formal version.** Kleinberg (2002) proves that "there is no clustering function satisfying all three" of three simple properties (abstract read). A formal cousin of Kitcher's "no unique relation which is privileged" (Kitcher, 1984b, p. 309); inference. Best as one of the three developments under A.

**Not to reuse.** Earlier posts used model self-reports, published model rulebooks and benchmarks. The prompt bars them here.

## 7. Reading list to obtain

Priority order for the post.

1. The three primary pieces through a library (JSTOR or Cambridge Core), to cite the journal from an authorized copy. Already read in course scans.
2. Hull (1978), "A matter of individuality," the main target of Kitcher's section 2.
3. Ghiselin (1974), "A radical solution to the species problem."
4. Holsinger (1987), the closest short bridge piece; read in full before using it.
5. Mishler and Brandon (1987), for an individuality-plus-pluralism position.
6. Ereshefsky (1992) and Stanford (1995), for later pluralism and its critics.
7. Hull (1999) and Dupré (1999), in Wilson (Ed.), *Species: New interdisciplinary essays*.
8. de Queiroz (2007), for the present-day state of species concepts.
9. Dupré (1981; 1993), for promiscuous realism, which Kitcher cites and finds "unconvincing" (Kitcher, 1984b, p. 309, note 2).
10. Bowker and Star (1999), for classification as infrastructure (useful for section 10 and the tie).
11. Kleinberg (2002), full paper, if Angle C is used.
12. Kitcher (1989), "Some puzzles about species," to check whether he keeps or shifts the 1984 view (a copy is on the box at `ks/kitcher89.pdf`, unread).

## 8. Risks and misreadings to avoid

- **The weak fit.** The biggest risk is forcing the tie. Kitcher and Sober wrote about lizards, molluscs, mosquitoes and fossils. The post should say the tie is narrow and carry over a method (name the principle of division; know who owns the word; expect the reference grouping to change), not a doctrine about platforms. If the section 11 tie does not hold up in the draft, Roger may prefer to soften it or to treat this post as a methods interlude. The tracker footnote still says to place Kitcher/Sober and Salmon/Dowe late; that advice was written before this brief and has not been changed here.
- **Sober as a flat monist.** He is a monist about what kind of thing a species is and open to pluralism inside genealogy (Sober, 1984, pp. 340-341). Kitcher himself calls it "a limited pluralism" (Kitcher, 1984a, p. 625).
- **Kitcher as "anything goes."** He requires each division to correspond to "an objective pattern in nature" (Kitcher, 1984a, p. 626) and calls his view realism.
- **Sober denying natural kinds in biology.** He names candidates (Sober, 1984, p. 335).
- **Kitcher's "software" read as computing.** It is a biological metaphor (Kitcher, 1984b, p. 323).
- **Hull and Ghiselin as participants.** They are the authors whose thesis is under dispute, not parties to the exchange. Holsinger (1984) is a neighbor in the issue.
- **The SEP's version of Sober.** Ereshefsky's SEP entry lists Sober (1984) under a wrong title ("Sets, Species, and Natural Kinds: A Reply to Philip Kitcher's 'Species'") and among those who find pluralism "overly liberal." Take the title and Sober's view from the printed comment.
- **The 1984a/1984b swap.** Holsinger (1987) reverses the suffixes. Use the APA order fixed in the prompt.
- **The Bradford book cited as published.** Not found. Cite only the note.
- **Reading the 2002 Kitcher into 1984.** The map argument in the model post is later. Label by year.
- **Dashes in quotations.** Several quoted sentences contain dashes in print (for example, Sober, p. 335, after "nexus"; Kitcher, 1984b, p. 318, before "as if"). The series bans em-dashes; quote shorter spans.
- **"Already covered."** No post on Collins and Yearley / Callon and Latour, Bloor / Lynch or Kuhn / Popper is published. "Does truth explain itself?" (2026b) and "Do things act on their own?" (2026c) load as drafts but are not in the Substack sitemap or RSS feed as of 2026-12-03, so the prompt cites them by title only, without URLs.

## 9. Unverified items, in one list

1. The exact words of Kitcher's p. 310 sentence on Hull and Ghiselin ("spatio-temporally unrestricted classes"; "should be viewed as individuals"): the text layer is scrambled at that line. Confirm on the page before quoting.
2. Whether Kitcher's book *Species* (Bradford Books) was ever published.
3. Sober's "Williamson (1980)" on p. 335 against his reference list's 1981 (checked on the page image; the slip is in print). Logged, not fixed.
4. "Syd Ceasar" in Sober (p. 339, note 7) against "Sid Caesar" in Kitcher (1984a, p. 626). Both checked on page images; both are printed that way.
5. Hull (1976) end page (Crossref gives the start page only); the brief uses 174-191 from the usual citation, unconfirmed.
6. The editors and publishers of the edited volumes (Wilson, 1999; Ruse, 1989) as printed.
7. Holsinger (1987)'s argument (only footnote and references read).
8. Every later critic in section 9 of the prompt (bibliographic records only).
9. Kleinberg (2002) beyond the abstract, and its page range in the proceedings.
10. The author line of Google's October 17, 2025 Privacy Sandbox post.
11. Whether Kitcher ever reconciles his 1984 pluralism with his 2002 demand that overlapping maps be consistent.
12. OCR accuracy for any Sober or reply passage not spot-checked against the page image. Every passage quoted in the prompt was checked.

## References

Bowker, G. C., & Star, S. L. (1999). *Sorting things out: Classification and its consequences*. MIT Press. https://doi.org/10.7551/mitpress/6352.001.0001

de Queiroz, K. (2007). Species concepts and species delimitation. *Systematic Biology, 56*(6), 879-886. https://doi.org/10.1080/10635150701701083

Dupré, J. (1981). Natural kinds and biological taxa. *The Philosophical Review, 90*(1), 66-90. https://doi.org/10.2307/2184373

Dupré, J. (1999). On the impossibility of a monistic account of species. In R. A. Wilson (Ed.), *Species: New interdisciplinary essays* (pp. 3-22). MIT Press. https://doi.org/10.7551/mitpress/6396.003.0005

Ereshefsky, M. (1992). Eliminative pluralism. *Philosophy of Science, 59*(4), 671-690. https://doi.org/10.1086/289701

Ereshefsky, M. (2022). Species. In E. N. Zalta (Ed.), *The Stanford Encyclopedia of Philosophy*. https://plato.stanford.edu/entries/species/

Ghiselin, M. T. (1974). A radical solution to the species problem. *Systematic Zoology, 23*(4), 536-544. https://doi.org/10.2307/2412471

Google. (2025, October 17). *Update on plans for Privacy Sandbox technologies*. Privacy Sandbox blog. Retrieved December 3, 2026.

Holsinger, K. E. (1984). The nature of biological species. *Philosophy of Science, 51*(2), 293-307. https://doi.org/10.1086/289181

Holsinger, K. E. (1987). Pluralism and species concepts, or when must we agree with one another? *Philosophy of Science, 54*(3), 480-485. https://doi.org/10.1086/289397

Hull, D. L. (1976). Are species really individuals? *Systematic Zoology, 25*(2), 174-191. https://doi.org/10.2307/2412744

Hull, D. L. (1978). A matter of individuality. *Philosophy of Science, 45*(3), 335-360. https://doi.org/10.1086/288811

Hull, D. L. (1999). On the plurality of species: Questioning the party line. In R. A. Wilson (Ed.), *Species: New interdisciplinary essays* (pp. 23-48). MIT Press. https://doi.org/10.7551/mitpress/6396.003.0006

Hunt, R. (2026a). *Are texts knowledge?* Substack. https://rogerhuntphdcand.substack.com/p/are-texts-knowledge

Hunt, R. (2026b). *Does truth explain itself?* Substack. [Not yet in the public archive as of 2026-12-03.]

Hunt, R. (2026c). *Do things act on their own?* Substack. [Not yet in the public archive as of 2026-12-03.]

IAB Tech Lab. (2024). *Audience taxonomy*. https://iabtechlab.com/standards/audience-taxonomy/ (last updated December 11, 2024; retrieved December 3, 2026)

Kitcher, P. (1984a). Against the monism of the moment: A reply to Elliott Sober. *Philosophy of Science, 51*(4), 616-630. https://doi.org/10.1086/289208

Kitcher, P. (1984b). Species. *Philosophy of Science, 51*(2), 308-333. https://doi.org/10.1086/289182

Kitcher, P. (1989). Some puzzles about species. In M. Ruse (Ed.), *What the philosophy of biology is* (pp. 183-208). Kluwer. https://doi.org/10.1007/978-94-009-1169-7_9

Kitcher, P. (2001). *Science, truth, and democracy*. Oxford University Press. https://doi.org/10.1093/0195145836.001.0001

Kitcher, P. (2003). Species (1984). In *In Mendel's mirror: Philosophical reflections on biology* (pp. 113-134). Oxford University Press. https://doi.org/10.1093/oso/9780195151787.003.0005

Kleinberg, J. M. (2002). An impossibility theorem for clustering. In *Advances in Neural Information Processing Systems 15*. [Pages and editors to confirm.]

Mishler, B. D., & Brandon, R. N. (1987). Individuality, pluralism, and the phylogenetic species concept. *Biology and Philosophy, 2*(4), 397-414. https://doi.org/10.1007/BF00127698

Sober, E. (1980). Evolution, population thinking, and essentialism. *Philosophy of Science, 47*(3), 350-383. https://doi.org/10.1086/288942

Sober, E. (1984). Sets, species, and evolution: Comments on Philip Kitcher's "Species." *Philosophy of Science, 51*(2), 334-341. https://doi.org/10.1086/289183

Stanford, P. K. (1995). For pluralism and against realism about species. *Philosophy of Science, 62*(1), 70-91. https://doi.org/10.1086/289840

Williamson, P. G. (1981). Palaeontological documentation of speciation in Cenozoic molluscs from Turkana Basin. *Nature, 293*(5832), 437-443. https://doi.org/10.1038/293437a0
