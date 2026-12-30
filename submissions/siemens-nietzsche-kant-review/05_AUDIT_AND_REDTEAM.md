# Stage 5: Audit and Red Team

**Verdict: REVISE** (on the ACCEPT / REVISE / REJECT scale: REVISE)
**Counts:** 0 CRITICAL, 9 MAJOR, 15 MINOR (12 content, 3 style). Hygiene: 0 findings.
**Manuscript:** `04_MANUSCRIPT.md`, SHA-256 `a61d82508f5d1c6ece0ab975757e782a6e325c29ea29a42b5509e328975824c1`, not edited.
**Mode:** book-review. **Audit date:** December 26, 2026 (ET).

No citation is fabricated and no quotation is wrong. The nine MAJOR findings fall into two groups. M1 to M5 concern fairness to Siemens and Kant, where the review leaves out a half of the evidence that a reader would find. M6 to M9 concern the essay's own argument, where the lab results and the word "opposition" are asked to do more than they can.

## 1. Citations

**Both directions.** 21 of 21 references are cited, and 21 of 21 cited sources have an entry. Missing: 0. Uncited: 0.

**DOIs.** All five listed DOIs return Crossref records that match on author, year, title, journal, volume, and issue.

| Entry | Crossref | Note |
|---|---|---|
| Peters et al., 2006 | 17(5), 407-413 | Match |
| Reyna & Brainerd, 2023 | 2(7), 421-439 | Match; Nature page returned 503 |
| Siemens, 2024 | 10.5040/9781350347182 | Match; resolves with 200 |
| Stark & Vanden Broeck, 2024 | 5(2), Article 26317877241257213 | Match except page range (m7) |
| Wood & Lehdonvirta, 2021 | 19(4), 1369-1396 | Match |

Kleingeld (2004) has a DOI the entry omits (m6). The Sage and OUP links redirect to the right article address, and the fetch of the page then returned 403. All other URLs returned 200.

**Support for the citing sentence.**

| Source | Result | Access |
|---|---|---|
| Siemens, 2024 | Supports, except M1 to M5 | Full text, Bloomsbury HTML |
| Kant, 2:171; 8:21; 8:366-367; 8:386; B 778-779; B 805-806; 7:230 | Supports, except M2 and M3 | Akademie text online |
| Nietzsche, Homer's Contest; GM I 7; 11[303]; 5[71]; 27[24] | Supports, except m1 | Critical edition online |
| Kleingeld, 2004, pp. 309-316 | Supports | Author PDF |
| Selznick, 1949, p. 14 | Supports | Text on the box; page number from my earlier audit |
| Stark & Vanden Broeck, 2024, pp. 5, 14 | Supports | Published PDF, read in my earlier audit |
| Peters et al., 2006; Wood & Lehdonvirta, 2021 | Supports at abstract level | Abstract only |
| Reyna & Brainerd, 2023 | NOT CHECKED beyond metadata | No text available to me |
| Algorithmacy Lab, 2026a to 2026f | Supports the figures; two readings of them do not hold (M6, M7) | Files at the pinned commit |

**Lab references.** 2026a to 2026f are in APA title order (Asymmetric, Conflict, Dual, Findings, Hegel, Thread), each letter points to the right file, and all six links returned 200 at commit `f3dc35a06f63029079c8ac039744085c022397e7`.

**Uncited factual claims.** One needs attention: "no rule of the contest removes it" (L187). It is marked as inference, and red-team point B3 covers it.

## 2. Quotations, page pins, and access

48 quoted spans: 48 VERIFIED, 0 SOFTENED, 0 WRONG, 0 NOT CHECKED. Verified means that the words and page match. It does not mean that the context is complete (see M1 to M3). Three spans, from Stark and Vanden Broeck (two) and Selznick (one), rest in part on my earlier audit for their page numbers.

| # | Line | Quoted words | Pin | Result |
|---|---|---|---|---|
| 1 | L11 | an experiment in the philosophy of conflict, | Siemens, 2024, p. 1 | VERIFIED |
| 2 | L13 | The focus of this book is not, however, democratic theory | Siemens, 2024, p. 2 | VERIFIED |
| 3 | L21 | no less than Nietzsche, | Siemens, 2024, p. 3 | VERIFIED |
| 4 | L23 | What does it take to think conflict, real opposition or contradiction as an intrinsic ... | Siemens, 2024, p. 3 | VERIFIED |
| 5 | L29 | nothing at all | Siemens, 2024, p. 23 | VERIFIED |
| 6 | L29 | both terms are positive, | Siemens, 2024, pp. 23-24 | VERIFIED |
| 7 | L35 | pluralistic, multi-layered structure | Siemens, 2024, p. 57 | VERIFIED |
| 8 | L39 | includes conflictual relations and the benefits they provide | Siemens, 2024, p. 83 | VERIFIED |
| 9 | L39 | Kant wages a philosophical war of extermination (Todkrieg, Vernichtungskampf) on all  ... | Siemens, 2024, p. 85 | VERIFIED |
| 10 | L41 | takes on a dual significance as both a stimulant and limit, | Siemens, 2024, p. 91 | VERIFIED |
| 11 | L41 | reciprocal stimulation and reciprocal limitation, | Siemens, 2024, p. 91 | VERIFIED |
| 12 | L43 | collapses | Siemens, 2024, p. 102 | VERIFIED |
| 13 | L43 | but only of its own negation in harmony and consensus | Siemens, 2024, p. 108 | VERIFIED |
| 14 | L45 | the strongest interpretation of Kant's argument, | Siemens, 2024, pp. 116-117 | VERIFIED |
| 15 | L49 | an ingredient of pleasure | Siemens, 2024, p. 129 | VERIFIED |
| 16 | L51 | spur of activity, | Siemens, 2024, pp. 133-134 | VERIFIED |
| 17 | L57 | our unsociability is external to our sociability, | Siemens, 2024, pp. 161-163 | VERIFIED |
| 18 | L59 | the dominant form of egoism in a social order where the ego is identified with a soci ... | Siemens, 2024, p. 170 | VERIFIED |
| 19 | L61 | intrinsic to thoughtful egoism | Siemens, 2024, p. 174 | VERIFIED |
| 20 | L63 | a capacity to resist resisting | Siemens, 2024, pp. 191, 194 | VERIFIED |
| 21 | L69 | affirms, rejoices and shares in its object's power | Siemens, 2024, p. 208 | VERIFIED |
| 22 | L71 | the Jewish priests | Siemens, 2024, pp. 219-222 | VERIFIED |
| 23 | L73 | on the same ground | Siemens, 2024, p. 236 | VERIFIED |
| 24 | L77 | maximal antagonism and maximal order | Siemens, 2024, p. 246 | VERIFIED |
| 25 | L87 | a turning point in the understanding of reality in modern European philosophy | Siemens, 2024, p. 18 | VERIFIED |
| 26 | L93 | conflict must negate itself for the sake of a legal order | Siemens, 2024, p. 240 | VERIFIED |
| 27 | L95 | the destructive effects of the other | Siemens, 2024, p. 108 | VERIFIED |
| 28 | L99 | In Kant's words, | Siemens, 2024, p. 102 | VERIFIED |
| 29 | L99 | just as Hobbes asserted | Siemens, 2024, p. 98 | VERIFIED |
| 30 | L105 | diverse forces and not the same, for these would hold one another in equilibrium! | Siemens, 2024, p. 118 | VERIFIED |
| 31 | L109 | not the result of an equilibrium between two equal forces | Siemens, 2024, p. 61 | VERIFIED |
| 32 | L111 | equal to challenging or pressuring the strongest | Siemens, 2024, p. 119 | VERIFIED |
| 33 | L115 | unsociability is predicated of sociability | Siemens, 2024, p. 161 | VERIFIED |
| 34 | L121 | Nietzsche proposes that the oppressed learn to love and value what they hate and desp ... | Siemens, 2024, p. 236 | VERIFIED |
| 35 | L123 | proposes | (repeats L121, p. 236) | VERIFIED |
| 36 | L129 | Der Wille als Erdichtung, | Siemens, 2024, p. 150 | VERIFIED |
| 37 | L133 | are marked by weak and problematic notions of conflict | Siemens, 2024, p. 1 | VERIFIED |
| 38 | L177 | topologically without inside or outside | Stark & Vanden Broeck, 2024, p. 5 | VERIFIED |
| 39 | L183 | instituted by a third party between two opponents | Siemens, 2024, p. 99 | VERIFIED |
| 40 | L185 | one removes the outstanding individual | Siemens, 2024, p. 124 | VERIFIED |
| 41 | L187 | loathes one-man rule | Siemens, 2024, p. 124 | VERIFIED |
| 42 | L191 | there is an absolute victor to whom none are equal | Siemens, 2024, p. 119 | VERIFIED |
| 43 | L197 | the responsibility for power rather than power itself | Selznick, 1949, p. 14 | VERIFIED |
| 44 | L197 | leverages rather than delegates | Stark & Vanden Broeck, 2024, p. 14 | VERIFIED |
| 45 | L199 | subordinated agency, | Wood & Lehdonvirta, 2021 | VERIFIED |
| 46 | L203 | still feels his existence most and best justified as a function of the whole | Siemens, 2024, p. 169 | VERIFIED |
| 47 | L203 | need not be imposed by coercive means | Siemens, 2024, p. 167 | VERIFIED |
| 48 | L205 | your power demonstrated from the outside, while you do not believe in it yourself | Siemens, 2024, p. 150 | VERIFIED |

Paraphrase pins were sampled across the Introduction, all five chapters, and the Epilogue. All of them hold except those named in the findings. The correction of "condensation" at p. 143 is right: the critical edition reads "Der Wille als Erdichtung" (27[24]).

**Access disclosures.** The note on sources is accurate about the HTML text, the missing Index, and the unmarked p. 241. A single request to the OAPEN PDF once returned status 200, but every full download I tried, six in all, returned an HTTP 500 error page.

## 3. Coverage

Stage 1 logs 14 of 14 available parts as read, with the Index absent. The manuscript covers the Introduction, Chapters 1 to 5, and the Epilogue. The outline records the claims it leaves out (C11, C12, C25, C43, C46, C57), and C26 appears only in Table 2. No omission changes the account of the book. The statement that the book sets democratic theory aside is fair. Habermas appears only at pp. 124 and 251, as the review says.

## 4. Fidelity to upstream stages

- The writer corrected Stage 3 on ostracism and recorded it. The correction is right.
- "A quarrel at the top" repeats an error from Stage 2, Section 5.2 (M7).
- The lab's headline verdict on the two-principal study was dropped (M7).
- PR #1899 is disclosed as unmerged at L275 and is not cited.
- No other claim changed strength between stages.

## 5. Lab grounding

Every number in Section 5.7 matches the primary outputs.

| Study | Checked against | Result |
|---|---|---|
| Hegel conflict triad | `run.txt` | 6/16, 6/16, 0/16; shares 0.556, 0.556, n/a |
| Dual-interest panel | `panel.csv` | 14 forms; whole-system Φ of 4.0 (`both_gate_AND`) and 2.0 (`split_read_joint`); conflict core at 0.5 with the whole at 0 |
| Asymmetric cooption | `summary.json` | 0 of 18 zero-weight cells with a triadic complex; 11 of 32 two-sided cells at zero macro triadic mass; 0.2003 and 1.0 |

The disagreement between the lab's written findings and its JSON is real for three XOR cells: (0.75, 0.75) 0.0% against 0.2003; (0.75, 1.00) 30.8% against 0.3586; (0.50, 0.75) 75.6% against 0.7089. Using the raw output is right.

The third study uses weighted, noisy updates. The Note to Table 3 calls the gates Boolean, which is fair for the rule and incomplete for the update.

## 6. Theory

| Check | Result |
|---|---|
| December 19, 2026 definitions, with people as subjects | PASS |
| Numeracy as the model, not Ong | PASS |
| Algorithmacy kept apart from legibility | PASS |
| Möbius form | PASS |
| Φ as causal irreducibility, with no claim about consciousness | PASS |
| Cooptation kept apart from conflict | PASS in definition; blurred in M6 and M9 |

## 7. Adversarial read

Ranked by damage within each persona.

**A. A historian of Kant and Nietzsche**
1. *"You misreport the Epilogue."* It damages the review most because it is checkable in two pages. M1 answers it.
2. *"You quote halves of sentences while accusing Siemens of doing so."* It hurts because Section 3.3 makes that charge against him. M2 and M3 answer it.
3. *"Siemens has an answer on equilibrium."* He gives equality a relational sense at pp. 118-120. The review concedes that the reading is disputed. Keep that word.
4. *"Kant's passions for rank are not a means to standing."* The review already grants Siemens's point about instrumentality (p. 161). m3 names whom he disputes.
5. *"A hopeful politics is fair use of 5[71]."* L123 grants this. No change.

**B. An agonistic democratic theorist**
1. *"Cooptation is unequal contest under a new name."* This threatens the essay's contribution. M9 answers by saying whose opposition goes missing.
2. *"You say Siemens ignores us, and he does not."* M4 answers it.
3. *"Operators can be challenged."* Workers contest fees and seek a voice, and law can act from outside. The phrase "from within the ranking" in M9 answers it, and L187 needs no more once Table 1 is scoped.
4. *"One invented case is no evidence about platforms."* The essay discloses this. Keep the disclosure.
5. *"The functional egoist is no freelancer."* M5 answers it.

**C. A reader from integrated information theory or formal methods**
1. *"Your null concerns capture by a party, and your thesis concerns an operator."* M6 answers it.
2. *"Conflict did not shut the worker out; the wiring did."* M7 answers it.
3. *"Eighteen cells are five, and the zero is built in."* M8 answers it.
4. *"You mix micro and macro measures."* m4 and m5 answer it.
5. *"A measure blind to sign cannot speak about contest."* L239 says so. L259 adds that the argument stands without the models, and that is true.

## 8. Hygiene

**0 findings.** `clean_prose.py --inspect` reports no hidden Unicode. There are 0 em dashes, 0 en dashes, no spaced or double hyphens, no banned words, and no formulaic "not X, but Y". Bold appears only on the Keywords label. The title has no subtitle.

## 9. Style

This is a separate judgment from hygiene. **0 MAJOR, 3 MINOR** (s1 to s3). The manuscript has no "First, Second, Third" chain, editorial "we", process narration, rhetorical question, or staccato opening. The roadmap is one sentence. Mean sentence length is 19.3 words across 410 sentences. The ending states a boundary and does not grade the book. Concessions, citations, and quotations survive.

## 10. Mode checks

- Length: 9,197 words, or 8,828 without references. The exemplars run from 5,510 to 8,440 and the brief sets no limit, so this is a note only.
- Abstract: 236 words, above the target of 200 and under the ceiling of 300.
- Quotation is attributed, and my views are marked as mine.
- The placeholder at L277 is intact and must be filled before publication.

## 11. Findings

### CRITICAL
None.

### MAJOR
#### M1. The Epilogue is reported as leaning only on the harsher reading of Kant
- **Location:** 3.2, L91, L93, L95; 7, L267
- **Original:** "Chapter 2 contains two verdicts on Kant, and the book ends by leaning on the harsher one." / "Even so, the Epilogue returns to the first verdict and says that for Kant "conflict must negate itself for the sake of a legal order" (Siemens, 2024, p. 240). A reader needs to know that this sentence depends on one of the two readings the book has set out."
- **Problem:** The Epilogue's section on equality (pp. 242-243) takes up the "'approximative' reading" in a "revised, Nietzschean interpretation" that makes limited conflict integral to the league. The sentence quoted from p. 240 also opens by granting Kant's references to the "liveliest competition". The review leaves out both.
- **Fix:** L91, first sentence: "Chapter 2 contains two verdicts on Kant, and the Epilogue carries both forward." L93, from "Even so": "Even so, the Epilogue's general statement on Kant follows the first verdict. It grants his references to the liveliest competition and still says that for him "conflict must negate itself for the sake of a legal order" (Siemens, 2024, p. 240). Its section on equality then takes up the second reading, revised so that limited conflict belongs to the league (Siemens, 2024, pp. 242-243). A reader needs to know that the general statement depends on one of the two." L95, last sentence: "I think the phrase earns more weight in the general statement on p. 240 than he gives it." L267: change "where it holds Kant to a Hobbesian peace" to "where its general statement holds Kant to a Hobbesian peace".

#### M2. Half of Kant's sentence on opposed forces is left out
- **Location:** 3.2, L95
- **Original:** "The destructive effects are what cancel, and the forces remain."
- **Problem:** Kant goes on to say that for reason the result is as if neither force existed (8:366, "als wenn beide gar nicht da wären"). Siemens prints this on p. 108, and it is his evidence for self-negation. A reader who checks will find the omission.
- **Fix:** After the original sentence, add: "Kant adds that for reason the result is as if neither force existed, and Siemens rests his reading on that clause (Kant, 1795, 8:366; Siemens, 2024, p. 108). The clause describes the result, and in the sentence before it the effects are what cancel."

#### M3. Half of Kant's sentence on pleasure and pain is left out, with Siemens's reply
- **Location:** 3.7, L127
- **Original:** "There he says that pleasure and pain are opposed as counterparts, and he glosses the relation in Latin as *realiter oppositum*, real opposition (Kant, 1798, 7:230)." / "Kant's Latin supports that scholar as far as Kant is concerned."
- **Problem:** Kant writes "nicht blos als Gegentheil (contradictorie s. logice oppositum), sondern auch als Widerspiel (contrarie s. realiter oppositum)". The words "nicht blos" leave the logical relation in place, and that is Siemens's stated objection (pp. 134, 150 n. 16). The evidence that favors the scholar is Kant's own comparison: gain and loss (+ and -) in place of gain and lack (+ and 0).
- **Fix:** Replace the first sentence with: "There he says that pleasure and pain are opposed as counterparts as well as logical opposites, and he glosses the first relation as *realiter oppositum*, real opposition (Kant, 1798, 7:230)." Replace the second with: "Siemens replies that the sentence therefore also allows a logical relation (Siemens, 2024, pp. 134, 150). Kant's comparison in the same passage, with gain and loss in place of gain and lack, favors the scholar as far as Kant is concerned (Kant, 1798, 7:230)."

#### M4. The engagement with agonistic theorists is understated
- **Location:** 3.8, L133
- **Original:** "It never shows that weakness in an agonist's text. Bonnie Honig is quoted once with approval, and Chantal Mouffe, William Connolly, and Lawrence Hatab are handled in brief notes that send the reader to earlier articles (Siemens, 2024, pp. 239-240, 250)."
- **Problem:** Connolly is discussed and quoted in the main text on p. 240 ("politics of becoming"). Siemens states a complaint about borrowed pluralism on p. 243 and one about antagonism "eclipsed by 'respect'" on p. 247. Note 7 on p. 250 gives page lists.
- **Fix:** "It never works through that weakness in an agonist's text. The Epilogue quotes Bonnie Honig with approval, sets her beside William Connolly on the politics of disruption, and states two complaints, that agonists borrow their pluralism from Foucault, Derrida, or Schmitt and that respect eclipses antagonism in their work (Siemens, 2024, pp. 239-240, 243, 247). The support for those complaints sits in notes that list pages or send the reader to earlier articles, and Chantal Mouffe and Lawrence Hatab appear only there (Siemens, 2024, p. 250)."

#### M5. The functional egoist is described as an energetic pursuer of her own interest
- **Location:** 5.4, L203, L207
- **Original:** "The functional egoist pursues her own interest with energy, and the self whose interest she pursues is a role in a larger whole."
- **Problem:** Siemens's functional self is mostly altruistic and obedient (pp. 167, 169-171). Egoism is "very weak" at this stage (p. 167), and the note quoted here calls it "the stage before egoism" (p. 169). The illustrator competes for her own income, so the parallel needs the difference stated.
- **Fix:** L203: "The functional egoist acts from a self that is identified with a role in a larger whole, and even her altruism serves that role (Siemens, 2024, pp. 170-171). Nietzsche calls it a stage before egoism, and says that such a person "still feels his existence most and best justified as a function of the whole" (Siemens, 2024, p. 169)." This replaces the original sentence and the next one. L207, after "The parallel has limits.": "Siemens's cases are mostly patriots, soldiers, and mothers who put a group first, while the illustrator competes for her own income (Siemens, 2024, p. 170)."

#### M6. The third study is used to support a distinction it does not test
- **Location:** 5.7, L243
- **Original:** "The null in the third study matters most to me." / "Capture of a mediator is thus formally distinct from a contest between two parties, and that fits my reason for keeping cooptation apart from conflict."
- **Problem:** In the study, "cooption" means one party captures the mediator's feedback. In Section 5.3, cooptation means an operator draws on the agency of both users. Both illustrators feed the ranking, so their case belongs with the two-sided cells. No cell models an operator with interests of its own, or a direct contest. L263 already lists that model as open.
- **Fix:** Delete both sentences. Open the paragraph: "In the third study, when the mediator learns from one party only, no unit spanning all three nodes appears. That is capture by a party, which is a different thing from the cooptation described in Section 5.3, where an operator draws on both. The two illustrators both feed the ranking, so their case falls among the two-sided cells, and the study does not test my distinction between cooptation and conflict." Continue at "Two-sided feedback is necessary".

#### M7. "A quarrel at the top can shut out those below" credits conflict with an effect of the wiring
- **Location:** 5.7, L241
- **Original:** "In this small panel, a quarrel at the top can shut out those below." / "The two irreducible forms both require the principals to commit jointly."
- **Problem:** In `conflict_XOR` the system reads only the two principals. The same core, with worker and counterpart outside, appears at a Φ of 2.0 in `both_extract_AND`, `rival_OR_extract`, and `NAND_principals` (`panel.csv`). The other conflict form, `agenda_conflict`, has no core. Joint commitment is not enough either, since `both_extract_AND` is reducible as a whole. The error began in Stage 2, Section 5.2, and the lab's headline verdict, CONFLICT_ENCODING, was dropped on the way.
- **Fix:** Replace the first sentence with: "The same core, with the worker and the counterpart outside it, appears at a Φ of 2.0 when the principals are joined by an AND rule, so the exclusion comes from a system that reads only the principals. Under another coding of conflict, opposing agendas, no core appears, and the outcome depends on how the conflict is coded (Algorithmacy Lab, 2026c)." Replace the second with: "The two irreducible forms both require the principals to commit jointly, with the worker and the counterpart read by the same system."

#### M8. The 18 of 18 null reads as 18 separate results
- **Location:** 5.7, Table 3, L235 and Note L237
- **Original:** "No triadic complex in 18 of 18 cells where at least one party's feedback weight is zero"
- **Problem:** A party with zero weight is never read by the mediator, so the null follows from the wiring. With one weight at zero the AND and XOR rules are the same system, and swapping the parties gives identical values (difference 0.000000 in the study output). The 18 cells therefore hold five distinct cases: (0, 0) and one-sided weights of 0.25, 0.50, 0.75, and 1.00.
- **Fix:** Keep the cell. Add to the Note: "With a zero weight the two rules give the same system and the two parties are mirror images, so the 18 cells hold five distinct cases, and the null follows from a wiring in which one party is never read."

#### M9. "Removes the opposition" never says whose, and conflicts with the essay's own evidence
- **Location:** Abstract, L3; Table 1, L147, L150; 5.3, L195
- **Original:** "Cooptation keeps the person active and removes the opposition." / "Parity among users beside an operator none of them can challenge" / "Remains active while the opposition is removed" / Abstract: "Cooptation keeps people active while it removes the opposition, which separates it from conflict held within measure."
- **Problem:** L193 says the rivals still provoke each other ("The stimulant still works"). L195 and L199 say workers dispute scores, organize against the fee, and "recover an opponent". As worded, the thesis denies both. This scopes the essay's central claim, so Roger should approve it.
- **Fix:** L195: "Cooptation keeps the person active and removes the opposition between her and the party that sets the terms." L147, right cell: "Parity among users beside an operator that none of them can challenge from within the ranking". L150, right cell: "Rivals stay active, while opposition to the operator drops out of view". Abstract: "Cooptation keeps people active while it removes their opposition to the party that sets the terms, which separates it from conflict held within measure."

### MINOR, content
#### m1. My inference is cited to Nietzsche
- **Location:** 3.4, L107
- **Original:** "Forces hold each other in balance when they are equal in strength, and likeness of kind would not be enough (Nietzsche, 1880-1888, 11[303])."
- **Problem:** The note gives the reason clause only. The step from balance to equal strength is the essay's.
- **Fix:** "On my reading of the clause (Nietzsche, 1880-1888, 11[303]), forces hold each other in balance when they are equal in strength, and likeness of kind would not be enough."

#### m2. Missing pin and a missed point
- **Location:** 3.4, L105
- **Original:** "The notebook entry that Siemens uses to open his alternative"
- **Problem:** The entry opens the alternative on p. 109, where an ellipsis stands in place of the "diverse forces" clause. The full wording comes on p. 118.
- **Fix:** After the first full sentence about the entry, add: "He cites it first with an ellipsis at that clause and gives the full wording nine pages later (Siemens, 2024, pp. 109, 118)."

#### m3. "Contested" names no one
- **Location:** 3.5, L115
- **Original:** "The claim that unsociability is external to sociability is also contested."
- **Problem:** Siemens himself notes readings that draw on Kant's Religion (p. 161).
- **Fix:** Add after it: "Siemens rejects readings that draw on Kant's *Religion* (Siemens, 2024, p. 161)."

#### m4. Two measures are mixed
- **Location:** 5.7, L235, L243
- **Original:** "11 of 32 two-sided cells also have zero macro triadic mass"
- **Problem:** "Also" equates two measures. Of those 11 cells, 5 still have a micro-level triad (AND at 0.25/0.25, 0.50/0.50, 0.75/0.75; XOR at 0.25/0.25, 0.50/0.50) and 6 have none.
- **Fix:** "11 of 32 two-sided cells have zero macro triadic mass, and 5 of those 11 still have a triadic complex at the micro level"

#### m5. Unnamed rule and unexplained measure
- **Location:** 5.7, L243
- **Original:** "Under one rule, equal weights of 0.75 give a macro triadic mass of 0.2003, and weights of 0.50 and 1.00 give 1.0"
- **Problem:** The reader cannot find the cells or tell what the number counts.
- **Fix:** "Under the XOR rule, equal weights of 0.75 give a macro triadic mass of 0.2003, which is the share of long-run state probability in which the three nodes form one coarse-grained unit, and weights of 0.50 and 1.00 give 1.0"

#### m6. DOI missing
- **Location:** References, L303
- **Original:** "https://www.rug.nl/staff/pauline.kleingeld/kleingeld-approaching-perpetual-peace.pdf"
- **Problem:** Crossref lists a DOI for the article (HTTP 200, metadata matches).
- **Fix:** Use https://doi.org/10.1111/j.0966-8373.2004.00212.x and mention the author PDF in the note on sources, where it already appears.

#### m7. Page range not in the publisher metadata
- **Location:** References, L319
- **Original:** "*Organization Theory, 5*(2), 1-24."
- **Problem:** Crossref gives an article number and no pages.
- **Fix:** "*Organization Theory, 5*(2), Article 26317877241257213."

#### m8. One notebook link for notes from several notebooks
- **Location:** References, L307; L107, L121
- **Original:** the entry "Nietzsche, F. (1880-1888)", which links to http://www.nietzschesource.org/eKGWB/NF-1881,11
- **Problem:** 5[71] is in the notebook of 1886-1887, at http://www.nietzschesource.org/eKGWB/NF-1886,5 (HTTP 200).
- **Fix:** Give the notebook year in the text ("note 5[71] of 1886-1887", "note 11[303] of 1881") and add the second link, or split the entry.

#### m9. Links open pages other than those cited
- **Location:** References, Kant entries
- **Original:** Korpora links in the 1784, 1787, 1795, and 1798 entries
- **Problem:** The cited passages sit on other pages of the same site. All four pages below returned HTTP 200.
- **Fix:** Use aa08/021.html (8:21), aa08/367.html (8:367), aa07/230.html (7:230), and aa03/507.html (B 805-806).

#### m10. The note has no number
- **Location:** 3.7, L129
- **Original:** "A note of 1884 ends a paragraph on the feeling of freedom"
- **Problem:** It is 27[24], verified at http://www.nietzschesource.org/eKGWB/NF-1884,27.
- **Fix:** "Note 27[24] of 1884 ends a paragraph on the feeling of freedom"

#### m11. Access is not stated for three sources
- **Location:** Note on sources, L273
- **Original:** "I consulted the article by Wood and Lehdonvirta and the article by Peters and colleagues only in abstract."
- **Problem:** Nothing is said about Selznick, Stark and Vanden Broeck, or Reyna and Brainerd.
- **Fix:** Add one sentence that gives the access for each. Roger or Stage 2 must supply the wording for Reyna and Brainerd, since I could not open it.

#### m12. Empty cell wording
- **Location:** Table 2, L165
- **Original:** "No special category"
- **Problem:** It tells the reader nothing about the framework.
- **Fix:** "Not addressed in this framework"

### MINOR, style
#### s1. Three stacked definitions and unglossed conditions
- **Location:** 5.1, L175
- **Original:** "The three modes run across three parallel conditions, which are phenomenological, cognitive, and coordinative."
- **Problem:** Each definition carries four features, and the three conditions are named without explanation.
- **Fix:** Start a new paragraph at "In algorithmacy". Keep the definitions word for word. Replace the last sentence with: "Each mode has three parallel conditions: phenomenological, cognitive, and coordinative." Roger should supply the gloss for each if he wants one.

#### s2. Announcement
- **Location:** 2, L41
- **Original:** ", which will matter below"
- **Problem:** It announces and adds nothing.
- **Fix:** Cut the clause.

#### s3. A grading word and a remark about the writer
- **Location:** 3.6, L121; 5.4, L203
- **Original:** "The proposal about emancipation is attractive, and it should be credited to Siemens." / "Chapter 4 offers algorithmacy something I did not expect to find in a book on Kant and Nietzsche, a psychology of the coopted person."
- **Problem:** "Attractive" grades the source, and the second remark reports my surprise.
- **Fix:** "The proposal about emancipation should be credited to Siemens." / "Chapter 4 offers algorithmacy a psychology of the coopted person."

## 12. Unverified items

| Item | Reason | Access level |
|---|---|---|
| Print pagination, Index, p. 241 | OAPEN PDF returned HTTP 500 on every full download | HTML only |
| Reyna & Brainerd, 2023 | Nature returned 503 and no abstract was found; Stage 2 reports an earlier full read | Metadata only |
| Peters et al., 2006; Wood & Lehdonvirta, 2021 | Full texts not opened | Abstract |
| Page numbers for Stark & Vanden Broeck and Selznick | Taken from my earlier audit and not opened again today | Earlier check |
| Sage and OUP article pages | Fetch returned 403 | Crossref record |
| Wahrig-Schmidt (1988) and Siemens's articles of 2012 | Known only as Siemens reports them | Not read |
