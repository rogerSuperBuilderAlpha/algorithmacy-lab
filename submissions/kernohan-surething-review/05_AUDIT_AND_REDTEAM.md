# Stage 5 Audit and Red Team: Risk and the Sure-thing Postulate Under Algorithmacy

- Project: /workspace/kernohan-surething-review/
- Target: pipeline/04_MANUSCRIPT.md (SHA prefix: da2bb305)
- Mode: book-review (full effort, priority)
- Source: Kernohan, A. (2026). Reasoning about risk and the Sure-thing Postulate. *Economics & Philosophy*, 1-19. Advance online publication (20 November 2026). https://doi.org/10.1017/S0266267126100868
- Upstream files read: 00_BRIEF.md (f2873567), 01_DECONSTRUCTION.md (e6052771), 02_RESEARCH_SYNTHESIS.md (dd2e3eeb), 03_ALGORITHMACY_ANALYSIS.md (7153f58b), 03b_OUTLINE.md (e33ce882), HANDOFF_01.md through HANDOFF_04.md
- Date: December 31, 2026 (America/New_York)

## Verdict and Counts

- Verdict: REVISE
- CRITICAL: 0
- MAJOR: 3 (M1, M2, M3)
- MINOR: 6 (m1, m2, m3, m4, m5, m6)
- Verified counts: 6,619 words before References (7,156 total; score_review.py body_words = 6,174); 30:30 APA 7 citation parity; 15:15 quotations VERIFIED verbatim against rendered PDF pages (14 from Kernohan 2026, 1 from Stark & Vanden Broeck 2024, p. 16).

## Required Rulings (1 through 6)

### Ruling 1: Table 10 Mode Values (p. 16)
Transcribed directly from rendered PDF image page-16.png (Table 10, 12 tickets, B = #1-#8, not-B = #9-#12):
- f(s): B = (4th, 4th, 4th, 3rd, 2nd, 2nd, 1st, 1st), not-B = (4th, 3rd, 2nd, 1st). Counts: 4th=4, 3rd=2, 2nd=3, 1st=3. Mode(f) = 4th.
- g(s): B = (4th, 4th, 3rd, 3rd, 2nd, 1st, 1st, 1st), not-B = (4th, 3rd, 2nd, 1st). Counts: 4th=3, 3rd=3, 2nd=2, 1st=4. Mode(g) = 1st.
- f'(s): B = (4th, 4th, 4th, 3rd, 2nd, 2nd, 1st, 1st), not-B = (3rd, 3rd, 2nd, 2nd). Counts: 4th=3, 3rd=3, 2nd=4, 1st=2. Mode(f') = 2nd.
- g'(s): B = (4th, 4th, 3rd, 3rd, 2nd, 1st, 1st, 1st), not-B = (3rd, 3rd, 2nd, 2nd). Counts: 4th=2, 3rd=4, 2nd=3, 1st=3. Mode(g') = 3rd.

Ruling: Stage 4 (04_MANUSCRIPT.md, L47, L49, L59) is RIGHT and matches the printed Table 10 and p. 16 prose verbatim. Stage 3 (03_ALGORITHMACY_ANALYSIS.md, L71) was WRONG (it wrote Mode(g) = 3rd, Mode(f') = 3rd, Mode(g') = 4th). No manuscript change required.

### Ruling 2: N1 "Six vs Seven Postulates" Claim (L67)
No local copy of Savage (1954) exists on /workspace. Stage 2 verified Savage (1954) via Internet Archive Digital Library of India OCR (in.ernet.dli.2015.223806), which I independently fetched and inspected live:
- Savage (1954), p. vii states only: "Seven postulates, P1, P2, etc., are introduced over the course of several chapters. For ready reference these are, with some explanatory material, reproduced on the end papers."
- Savage (1954), Chapter 5, Section 5.4, p. 77 introduces P7 ("a new postulate, P7, more in the spirit of P1-6... P7 If f <= (>=) g(s) given B for every s in B, then f <= (>=) g given B") to extend P1-P6 beyond finite-consequence acts to acts with infinitely many consequences.

Ruling: L67 currently cites only (Savage, 1954, p. vii) for the claim that "P1 through P6 govern finite-consequence acts and P7 extends dominance to acts with infinite consequence sets." That overclaims what p. vii alone supports. Logged as MINOR (m3) with exact verified replacement text pinning (Savage, 1954, pp. vii, 77), plus a strictly p.-vii-bounded alternative.

### Ruling 3: Fairness of the Technical Critique (C16, C40, N1 vs Tables 10 and 13)
Independent verification against rendered PDF page images:
- Table 10 (p. 16): all 48 cells verified; P2 clauses (1)-(3) hold; Mode(f) = 4th < Mode(g) = 1st while Mode(f') = 2nd > Mode(g') = 3rd, violating P2. Valid.
- Tables 13-15 (pp. 17-18): all 60 cells verified; P2 clauses (1)-(3) hold; Median(f) = 4th < Median(g) = 3rd while Median(f') = 4th > Median(g') = 5th, violating P2. Valid.
- C16 (p. 7, fn. 2): verified against page-07.png. Kernohan subtracts 4 green and 1 red from B1 (7G, 3R; 10 candies) and B3 (4G, 1R; 5 candies), altering the probability measure on unequal sample sizes. On a common 10-ticket space (B1 = 7G/3R, B3 = 8G/2R), canceling 7G and 2R leaves 1R vs 1G, selecting B3. Critique is fair and exact.
- C40 (p. 18, fn. 4): verified against page-18.png. Adding n lowest and n highest outcomes to f and g preserves Median(f) < Median(g) instead of producing Median(f) = Median(g); violating P2 requires Median(f') > Median(g') instead of Median(f') < Median(g'); and the recipe omits the CDF-crossing condition at shifted rank (m+1)/2 - n inside B. Critique is fair and exact.
- N1 (p. 14): verified against page-14.png ("Savage assumes six postulates in his model of good rational decision-making, of which only two will concern us here."). Critique is fair once the p. 77 pin is added (m3).
- Fairness nuance on N2 (p. 11, L67): on page-11.png, the premise that "Savage's theory does not contain a preference relation between possible consequences" is voiced as "A defender of Savage might object that...", which Kernohan then accepts to motivate his degenerate-lottery reply rather than noting Savage (1954, p. 25) already defines consequence preference via constant acts. Logged as MINOR (m4) to tighten attribution without weakening the point.

Ruling: Overall FAIR. The review explicitly credits Tables 10 and 13 at L5, L59, L71, L131, and L164, separates peripheral errors from the surviving proofs, and targets claims Kernohan actually prints, needing only the precision fixes in m3 and m4.

### Ruling 4: Heading "Technical Audit: What Holds and What Fails" (L57)
Under /workspace/review-style-corpus/STYLE_GUIDE.md Section 6 and Section 11 Rule 6 (L206: "No process talk... pipeline or tool talk"), late review headings are descriptive noun phrases naming the work's own concepts and tensions (e.g., Building Word Meanings: "Empirical Pressure and Internal Tensions Inside FUSE"; Macomber: "The 1964 Retraction and Tugendhat's Normative Challenge"). No exemplar uses "Technical Audit", which is internal pipeline jargon.

Ruling: FAILS STYLE_GUIDE L206 and Section 6. Logged as MAJOR (M1).
Exact replacement heading: `## Where the Proofs Hold and Where the Technical Claims Fail`

### Ruling 5: Disclosure Byte-for-Byte Match with Macomber 06_FINAL.md
/workspace/macomber-anatomy-of-disillusion-review/pipeline/06_FINAL.md exists.
- Kernohan 04_MANUSCRIPT.md L168: 312 bytes, SHA-256 prefix 619be834.
- Macomber 06_FINAL.md L166: 312 bytes, SHA-256 prefix 619be834.
- Byte-for-byte comparison: IDENTICAL (0 byte differences, 0 Unicode differences).

Ruling: PASS. Logged as a Roger sign-off item (not counted as a defect).

### Ruling 6: Theory Fidelity to Roger's December 19, 2026 Definitions
- Oracy, literacy, algorithmacy definitions (L15): exact match to ARCHITECTURE.md L423-425, using people-as-subject frames. PASS.
- Three parallel conditions + heuristic caveat (L17): exact match. PASS.
- Numeracy refactoring model (Peters et al., 2006; Reyna & Brainerd, 2023) instead of Ong (L17, L95-99): exact match. PASS.
- Statistical literacy kept distinct from algorithmacy (L21, L99, L152, L164): PASS.
- Algorithmacy kept distinct from legibility (L21, L113, L142, L147): PASS.
- Three-way Möbius credits with reference entries (L19, L103, L107, L133, L144, L220, L222, L230): Stark & Pais (2020), Stark & Vanden Broeck (2024, p. 16 verbatim quote verified), Watkins & Stark (2018). PASS.
- Four cooptation modalities (threat, blackmail, inspiration, reason) explicitly framed as Roger's own proposal (L107): PASS.
- In-silico lab labels, open empirical validation gap, and 0.0000 triad-exit flags (L113-L127, L162): PASS.
- Zero claims about AI minds or consciousness (L21, L113): PASS.
- Voice slip: L99 and L119 refer to "Roger Hunt's" in the third person inside Roger's own first-person solo review. Logged as MAJOR (M2).

## Detailed Findings

### MAJOR Findings (3)

#### M1 (STYLE - Heading pipeline/audit jargon, Ruling 4)
- Location: L57
- Original: `## Technical Audit: What Holds and What Fails`
- Issue: "Technical Audit" is internal pipeline jargon barred by STYLE_GUIDE.md L206 and departs from the descriptive noun-phrase headings in Section 6 and the book-review exemplars.
- Revision: `## Where the Proofs Hold and Where the Technical Claims Fail`

#### M2 (STYLE - Third-person self-reference in solo first-person review)
- Location: L99 and L119
- Original L99: `Together, these findings form the hinge between Kernohan and Roger Hunt's numeracy model of algorithmacy.`
- Original L119: `though I note a conceptual tension between continuous weight substitution in that model and Roger Hunt's thesis that earlier modes refactor instead of vanishing (Algorithmacy Lab, 2026g).`
- Issue: Roger B. Hunt III is the sole author of this review (L3) writing in first-person singular ("I", "my own theoretical proposal" at L107). Referring to "Roger Hunt's" in the third person breaks the authorial "I" rule (STYLE_GUIDE.md L201).
- Revision L99: `Together, these findings form the hinge between Kernohan and my numeracy model of algorithmacy.`
- Revision L119: `though I note a conceptual tension between continuous weight substitution in that model and my thesis that earlier modes refactor instead of vanishing (Algorithmacy Lab, 2026g).`

#### M3 (FACTUAL / TABLE 4 - Mathematical misstatement of Table 4 minimum and maximum)
- Location: L37
- Original: `Choosing Y over X is supported by higher minimum, higher maximum, higher mode, and higher median, showing that relative frequencies open lottery choices to rational criticism even when underlying tastes are subjective (Kernohan, 2026, pp. 9-10).`
- Issue: Verified directly against rendered page-09.png (Table 4 and prose). Lottery X has 3 tickets on 3rd, 1 on 2nd, 1 on 1st; Lottery Y has 1 ticket on 3rd, 1 on 2nd, 3 on 1st. Both lotteries share the exact same minimum (3rd) and the exact same maximum (1st). Kernohan p. 9 explicitly contrasts the ticket counts on the minimum (1 vs. 3) and maximum (3 vs. 1), alongside higher mode (1st vs. 3rd) and higher median (1st vs. 3rd, p. 10).
- Revision: `Choosing Y over X is supported by fewer tickets on the minimum outcome, more tickets on the maximum outcome, a higher mode, and a higher median, showing that relative frequencies open lottery choices to rational criticism even when underlying tastes are subjective (Kernohan, 2026, pp. 9-10).`

### MINOR Findings (6)

#### m1 (SECTION ATTRIBUTION - Closing dilemma attributed to Section 6 instead of Section 5)
- Location: L55
- Original: `Section 6 closes the paper with a normative dilemma (Kernohan, 2026, pp. 18-19).`
- Issue: Verified on rendered page-18.png and page-19.png. The normative dilemma paragraph (containing all three quotes on L55) is the final paragraph of Section 5 (spanning pp. 18-19). Heading "6. Conclusion" begins two lines down on p. 19 and draws the consequences for expected utility maximization and Bayesian subjective probabilism.
- Revision: `Section 5 closes with a normative dilemma before Section 6 draws the concluding implications (Kernohan, 2026, pp. 18-19).`

#### m2 (CITATION YEAR - Dietrich, Staras, & Sugden print issue year 2021)
- Location: L93, L162, L196
- Original: `(Dietrich et al., 2020; Mongin, 2019)` (L93); `Dietrich et al., 2020;` (L162); `Dietrich, F., Staras, A., & Sugden, R. (2020). Savage's response to Allais as Broomean reasoning. *Journal of Economic Methodology*, 28(2), 143-164. https://doi.org/10.1080/1350178X.2020.1857424` (L196).
- Issue: Crossref live check confirms print publication year 2021 for volume 28, issue 2, pp. 143-164 (published online 2020). Under APA 7, an article cited with volume, issue, and page numbers takes the issue year (2021).
- Revision: Update year from `2020` to `2021` at L93, L162, and L196.

#### m3 (PAGE PIN - Ruling 2, Savage 1954 p. vii overclaim on P1-P6 and P7)
- Location: L67
- Original: `In fact, Savage introduces seven postulates, P1 through P7, where P1 through P6 govern finite-consequence acts and P7 extends dominance to acts with infinite consequence sets (Savage, 1954, p. vii).`
- Issue: Savage (1954, p. vii) states only that seven postulates (P1, P2, etc.) are introduced and reproduced on the endpapers; P7's extension beyond finite-consequence acts appears in Section 5.4 on p. 77 (verified live in Savage 1954 IA OCR).
- Revision (preferred, verified): `In fact, Savage introduces seven postulates, P1 through P7, where P1 through P6 govern finite-consequence acts and P7 extends dominance to acts with infinite consequence sets (Savage, 1954, pp. vii, 77).`
- Revision (strictly p.-vii-bounded alternative): `In fact, Savage introduces seven postulates, P1 through P7, reproduced on the endpapers of his first edition (Savage, 1954, p. vii).`

#### m4 (FAIRNESS NUANCE - Ruling 3, N2 attribution on p. 11)
- Location: L67
- Original: `Kernohan asserts on page 11 that Savage's framework lacks a preference relation over consequences, omitting Savage's explicit definition of consequence preference through constant acts immediately before P3 (Kernohan, 2026, p. 11; Savage, 1954, p. 25).`
- Issue: On rendered page-11.png, Kernohan attributes that premise to a hypothetical objector ("A defender of Savage might object that...") before accepting it to motivate his degenerate-lottery reply rather than citing Savage (1954, p. 25).
- Revision: `Kernohan frames a defender's objection on page 11 around the premise that Savage's framework lacks a preference relation over consequences, overlooking Savage's explicit definition of consequence preference through constant acts immediately before P3 (Kernohan, 2026, p. 11; Savage, 1954, p. 25).`

#### m5 (STYLE - Access-label / paywall wording mid-body)
- Location: L71
- Original: `Two further boundaries keep this assessment fair: I draw no claims from Kernohan's quotation attributed to page 8 of Hausman's closed-access article, and I treat Kernohan's claims on page 15 regarding majority and minority counts at the 1952 Paris colloquium as unverified rather than established fact.`
- Issue: "closed-access" is access-label / paywall talk that should not appear mid-body when a single plain scope note already sits at L162.
- Revision: `Two further boundaries keep this assessment fair: I draw no claims from Kernohan's quotation attributed to page 8 of Hausman's article, and I treat Kernohan's claims on page 15 regarding majority and minority counts at the 1952 Paris colloquium as unverified rather than established fact.`

#### m6 (STYLE - Author first name consistency + two front-loaded >40-word sentences)
- Location: L69, L37, L107
- L69 Original: `Jean Baccelli and L. Hartmann` -> Revision: `Jean Baccelli and Lorenz Hartmann` (Crossref confirms full given name Lorenz; every other cited scholar in the prose receives a full given name).
- L37 Original (43 words, front-loaded "Because"): `Because Savage derived an interval utility scale from ordinal preferences over acts instead of assuming ratio-scale dollar prizes, Section 3 converts Table 1 into ordinal ranks in Table 3, mapping $2,500,000 to 1st, $500,000 to 2nd, and $0 to 3rd (Kernohan, 2026, p. 8).`
  - Revision: `Savage derived an interval utility scale from ordinal preferences over acts instead of assuming ratio-scale dollar prizes. Section 3 therefore converts Table 1 into ordinal ranks in Table 3, mapping $2,500,000 to 1st, $500,000 to 2nd, and $0 to 3rd (Kernohan, 2026, p. 8).`
- L107 Original (43 words, front-loaded "When"): `When a user relies on static non-P2 heuristics such as chasing the highest modal payout or median return across repeated platform sessions, an adaptive intermediary can observe that habit and sequence locally appealing offers into a globally dominated trajectory (Briggs, 2015; Steele, 2010).`
  - Revision: `An adaptive intermediary can observe a user who relies on static non-P2 heuristics, such as chasing the highest modal payout or median return across repeated platform sessions, and sequence locally appealing offers into a globally dominated trajectory (Briggs, 2015; Steele, 2010).`

## Check 1: Citation Audit (30:30 Parity, APA 7, Live DOI Resolution)

- Parity: 30 references in ## References; all 30 cited in body; 0 missing, 0 uncited, 0 unsorted multi-work parenthetical groups, 0 mid-sentence citations.
- Live DOI resolution: all 21 scholarly DOI references resolved live via Crossref (19) and DataCite (2: Sociologica 8364 and 12221). Savage (1954) verified live via Internet Archive (in.ernet.dli.2015.223806). All 8 Algorithmacy Lab (2026a-h) entries verified live at commit 1e41b0c3 via GitHub connector.
- Kernohan (2026) metadata confirmed: Economics & Philosophy, Advance online publication (First View, 20 November 2026), pp. 1-19, DOI 10.1017/S0266267126100868.
- Reyna & Brainerd (2023) title and pagination confirmed exact: "Numeracy, gist, literal thinking and the value of nothing in decision making", Nature Reviews Psychology, 2(7), 421-439.
- APA 9.45 alphabetical order: PASS.
- APA 9.8 author lists: PASS (Peters et al. 2006 lists all 6 authors accurately with Västfjäll diacritics).
- Single citation defect: Dietrich, Staras, & Sugden issue year 2020 -> 2021 (m2). Zero fabricated citations.

## Check 2: Quotation and Page-Pin Audit (15/15 VERIFIED)

All 15 quoted spans verified verbatim against rendered PDF page images (Kernohan 2026, FULL TEXT) and local full text (Stark & Vanden Broeck 2024, FULL TEXT):
1. L5: "Reasoning about risk and the Sure-thing Postulate" (Kernohan, 2026, p. 1, title) - VERIFIED (FULL TEXT).
2. L13: "Savage's normative model of rational decision-making is deficient because the Sure-thing Postulate systematically ignores important information contained in lotteries" (Kernohan, 2026, p. 1, Abstract) - VERIFIED (FULL TEXT).
3. L19: "a Möbius-like topology with no inside or outside" (Stark & Vanden Broeck, 2024, p. 16) - VERIFIED (FULL TEXT).
4. L25: "My aim in this paper is to tease out the role of the Sure-thing Postulate in preventing the weighing of statistical features of distributions in rational choice and to show why Savage's overly strong postulate is implausible" (Kernohan, 2026, p. 2, Intro) - VERIFIED (FULL TEXT).
5. L31: "Rather than being the type of reason that directly counts in favour of, or against, a conclusion, it is a type of reason that indirectly blocks the connection between another reason and a conclusion" (Kernohan, 2026, p. 4, Sec. 1) - VERIFIED (FULL TEXT).
6. L35: "They are facts about the whole lottery, not just the part of it, not just facts about the part in area B" (Kernohan, 2026, p. 5, Sec. 2) - VERIFIED (FULL TEXT).
7. L37: "When we transform the lotteries from a ratio scale to an ordinal scale, we lose information" (Kernohan, 2026, p. 8, Sec. 3) - VERIFIED (FULL TEXT).
8. L41: "The Sure-thing Principle rules out the comparison of these statistics, not in the sense of outweighing them, but in the sense of totally undercutting or disabling the comparison of such statistics as any reason at all for choosing between lotteries" (Kernohan, 2026, p. 14, Sec. 4) - VERIFIED (FULL TEXT).
9. L45: "These holistic statistical features of lotteries are what make seemingly irrelevant alternatives relevant" (Kernohan, 2026, p. 14, Sec. 5) - VERIFIED (FULL TEXT).
10. L55: "we should be more certain that choosing on the basis of the Mode or the Median is reasonable than we are that the Sure-thing Postulate, whose status is in question, is plausible" (Kernohan, 2026, p. 18, Sec. 5; section label flagged in m1) - VERIFIED (FULL TEXT).
11. L55: "then it is too weak to serve as a postulate in the derivation of subjective expected utility with subjective probabilities" (Kernohan, 2026, p. 18, Sec. 5; section label flagged in m1) - VERIFIED (FULL TEXT).
12. L55: "then the Sure-thing Postulate is too strong when applied to lotteries over preference-ranked alternatives" (Kernohan, 2026, p. 19, Sec. 5; section label flagged in m1) - VERIFIED (FULL TEXT).
13. L71: "G4 over G2" (Kernohan, 2026, p. 8, Sec. 3, printed slip) - VERIFIED (FULL TEXT).
14. L71: "highest Mode" (Kernohan, 2026, p. 17, Sec. 5, printed slip) - VERIFIED (FULL TEXT).
15. L105: "Act functions are functions from states of the world (lottery tickets) to possible outcomes (preference-ranked prizes)" (Kernohan, 2026, p. 11, Sec. 3) - VERIFIED (FULL TEXT).

## Check 3 & 4: Coverage and Fidelity to Upstream Stages

- Coverage: All 7 units of Kernohan (2026) (unnumbered Intro + Sections 1-6) and all 15 tables (Tables 1-15) plus Footnotes 1-4 are covered accurately (except Table 4 min/max wording in M3 and Section 5/6 boundary in m1).
- Fidelity: Correctly fixed Stage 3's Table 10 slip (Ruling 1); preserved all Stage 2 abstract-only bounds and unverified exclusions (Hausman p. 8, 1952 Paris counts, 1972 Dover unread text); preserved all Stage 3 lab tensions and 0.0000 triad-exit warnings.

## Check 5: Lab Grounding (commit 1e41b0c3)

All 8 cited Algorithmacy Lab studies (2026a-h) verified live at commit 1e41b0c3 via GitHub connector (README.md and FINDINGS.md checked across all 8 paths). Every numerical value reported in L113-L127 (0.6543, 0.5306, 0.0711, 0.0000, 0.1183, 0.1414, 0.0423, 0.0768, 0.1072, 0.1807, 0.0682, 0.6654, 0.6459, 0.6666, 0.5227, 16 unilateral cells, 35.9% XOR at (0.75, 1.00), 0.3521, 0.3912, 0.1074, 0.1230, 0.0360, 0.1354, 0.1784, -0.1321, -0.3478, -0.3841, 1.0000, +1.00, 0.0703, 0.1489, 0.7750) matches the repo data. Every lab mention is labeled in-silico with the validation gap stated and all 0.0000 regimes flagged as possible triad exits.

## Check 7: Adversarial Red Team (Ranked by Damage)

1. [HIGH] Scope defense: Kernohan's defender will argue he is making a narrow, internal philosophical point about Savage's P2 on static lotteries over subjective ordinal outcomes, not proposing a theory of platform governance or empirical psychology. Answer: The review already partially replies at L158-160 via Briggs/Hammond/Steele (normative dominance costs arise inside decision theory itself, not merely in platforms). Keeping that internal normative reply sharp while crediting Tables 10 and 13 fully insulates the review from a "wrong target" charge.
2. [MEDIUM] Table 4 error exposure (M3): A decision theorist reading L37 will immediately spot that Lottery X and Lottery Y have the exact same minimum (3rd) and maximum (1st), undermining the review's credibility right before it critiques Kernohan's own technical slips. Answer: Fixed completely by M3.
3. [MEDIUM] Abstract-only reliance on 15 secondary sources: A specialist referee could challenge citing Briggs (2015), Hammond (1988), Steele (2010), Thoma (2019), and Buchak (2013) from abstracts alone. Answer: Every claim drawn from those 15 sources stays strictly at the theorem/abstract level (no page pins, no unverified proof details), and L162 discloses the bound transparently.
4. [LOW] Modalities of cooptation fit: A sociological reader could ask why threat, blackmail, and inspiration are discussed if only reason fits lottery choice. Answer: L109-111 explicitly test and rule out inspiration while scoping threat and blackmail as conditional, which strengthens rather than weakens the analytical discipline.

## Check 8: Prose Report (HYGIENE and STYLE Reported Separately)

### Hygiene (PASS)
- clean_prose.py --inspect: 0 flags (length 52,116 chars, total_flagged: 0).
- Em dashes: 0. En dashes: 0. Double hyphens used as dashes: 0. Spaced hyphens: 0.
- Body bold: 0.
- Formulaic "not X, but Y": 0.
- Subtitle in title: None (PASS).
- Plain page numbers only: PASS (no star pagination or backslashes).

### Style (REVISE - M1, M2, m5, m6)
- score_review.py: Band score 88.9% (target >= 85%); avg_sentence_words = 28.4 (band 23.8-29.7); avg_paragraph_words = 98.6 (band 91.2-125.6); authorial_I_per_1000w = 2.27 (band 0.14-2.75); citations_per_1000w = 26.89; headings = 13.
- Editorial "we" outside quotations: 0.
- Praise/grading adjectives: 0.
- Ordinal chains ("First,/Second,/Third,"): 0.
- "Below, I" / "Next, I" roadmaps: 0.
- Rhetorical questions: 0.
- Style defects requiring revision: M1 (L57 "Technical Audit" heading jargon), M2 (L99 & L119 third-person "Roger Hunt's"), m5 (L71 "closed-access" mid-body), m6 (L69 "L. Hartmann" -> "Lorenz Hartmann"; L37 and L107 front-loaded >40-word sentences).
- Note on score_review.py hard-rule item: Figures 1-3 are not yet inserted (only Table 1 is present); per pipeline convention, Figures 1-3 are added at Review Desk and logged below as a sign-off item, not a Stage 4 defect.

## Unverified Items

1. Hausman (2011, p. 8) quotation printed on Kernohan p. 2: closed-access article (DOI 10.1177/0048393110387885); exact wording and p. 8 locator unverified (no claims drawn in manuscript).
2. 1952 Paris colloquium majority/minority participant counts on Kernohan p. 15: Allais (1953) not read in full; explicitly treated as unverified in manuscript (L71, L162).
3. Savage (1972) Dover 2nd rev. ed. physical back-matter layout: metadata-only; all Savage citations in manuscript are pinned strictly to Savage (1954).
4. Fifteen secondary decision-theory and numeracy references worked from published abstracts only (disclosed at L162): Baccelli & Hartmann (2023), Briggs (2015), Buchak (2013), Dietrich et al. (2021), Ellsberg (1961), Hammond (1988), Hausman (2011), McClennen (1990), Mongin (2019), Peters et al. (2006), Pettigrew (2015), Seidenfeld (1988), Steele (2010), Thoma (2019), Wakker (2010).

## Sign-Off Items for Roger (Logged, Not Counted)

1. Disclosure paragraph (L168): matches Macomber 06_FINAL.md L166 byte for byte (312 bytes, prefix 619be834); confirm final approval before publication.
2. Figures 1, 2, and 3: absent from 04_MANUSCRIPT.md (flagged by score_review.py); confirm placement and captions at Review Desk.
3. Four cooptation modalities framing (L107-L111): explicitly framed as Roger's own theoretical proposal; confirm wording.
4. Savage (1954) N1 pin choice (m3): confirm whether to keep the finite/infinite P7 sentence with (Savage, 1954, pp. vii, 77) or trim to the strictly p.-vii-bounded alternative.
5. Length: 6,619 words before References (score_review.py body_words = 6,174, just 16 words below the 6,190-7,171 reference band and right beside held-out Protests at 6,153); confirm acceptable.
