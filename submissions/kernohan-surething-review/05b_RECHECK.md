# Stage 6b Recheck: Risk and the Sure-thing Postulate Under Algorithmacy

- Project: /workspace/kernohan-surething-review/
- Target: pipeline/04_MANUSCRIPT_REV1.md (SHA prefix d85f4bdd)
- Change log: pipeline/HANDOFF_06A.md (prefix 67a59938)
- Baseline: pipeline/04_MANUSCRIPT.md (prefix da2bb305)
- Stage 5 audit: pipeline/05_AUDIT_AND_REDTEAM.md (prefix a32edaa6)
- Mode: book-review, final pass
- Date: December 31, 2026 (America/New_York)

## Verdict and Counts

- Verdict: ACCEPT
- CRITICAL: 0
- MAJOR: 0
- MINOR: 0
- All nine Stage 5 findings (M1-M3, m1-m6) are resolved. The two added sentences are accurate. No new defect appears in the diff.

## Finding Status

| ID | Site | Status | New text |
| --- | --- | --- | --- |
| M1 | L57 | RESOLVED | `## Where the Proofs Hold and Where the Technical Claims Fail` |
| M2 | L99, L119 | RESOLVED | L99: "Together, these findings form the hinge between Kernohan and my numeracy model of algorithmacy." L119: "though I note a conceptual tension between continuous weight substitution in that model and my thesis that earlier modes refactor instead of vanishing (Algorithmacy Lab, 2026g)." No third-person "Roger" or "Hunt" remains in the body. |
| M3 | L37 | RESOLVED | "Choosing Y over X is supported by fewer tickets on the minimum outcome, more tickets on the maximum outcome, a higher mode, and a higher median, showing that relative frequencies open lottery choices to rational criticism even when underlying tastes are subjective (Kernohan, 2026, pp. 9-10)." The added sentence is checked below. |
| m1 | L55 | RESOLVED | "Section 5 closes with a normative dilemma before Section 6 draws the concluding implications (Kernohan, 2026, pp. 18-19)." Matches the Stage 5 revision exactly. The dilemma paragraph sits at the end of Section 5 on pp. 18-19, and "6. Conclusion" begins on p. 19. |
| m2 | L93, L162, L196 | RESOLVED | L93: "(Dietrich et al., 2021; Mongin, 2019)". L162: "Dietrich et al., 2021;". L196: "Dietrich, F., Staras, A., & Sugden, R. (2021). Savage's response to Allais as Broomean reasoning. *Journal of Economic Methodology*, 28(2), 143-164." Crossref rechecked live: print date 2021-04-03, online 2020-12-24, volume 28, issue 2, pp. 143-164. No "Dietrich" citation still says 2020. The entry stays between Carnap (1947) and Ellsberg (1961), and both multi-work groups stay in alphabetical order. |
| m3 | L67 | RESOLVED | The writer chose the preferred pin: "In fact, Savage introduces seven postulates, P1 through P7, where P1 through P6 govern finite-consequence acts and P7 extends dominance to acts with infinite consequence sets (Savage, 1954, pp. vii, 77)." Re-verified in the Internet Archive OCR of the 1954 edition: the page headed "5.4] THE EXTENSION OF UTILITY TO MORE GENERAL ACTS 77" contains "adjoining a new postulate, P7" and the statement "P7 If f < (>) g(s) given B for every s e B, then f < (>) g given B.", before the page-78 marker. |
| m4 | L67 | RESOLVED | "Kernohan frames a defender's objection on page 11 around the premise that Savage's framework lacks a preference relation over consequences, overlooking Savage's explicit definition of consequence preference through constant acts immediately before P3 (Kernohan, 2026, p. 11; Savage, 1954, p. 25)." The added sentence is checked below. |
| m5 | L71 | RESOLVED | "Two further boundaries keep this assessment fair: I draw no claims from Kernohan's quotation attributed to page 8 of Hausman's article, and I treat Kernohan's claims on page 15 regarding majority and minority counts at the 1952 Paris colloquium as unverified rather than established fact." |
| m6 | L69, L37, L107 | RESOLVED | L69: "Jean Baccelli and Lorenz Hartmann". L37 split: "Savage derived an interval utility scale from ordinal preferences over acts instead of assuming ratio-scale dollar prizes. Section 3 therefore converts Table 1 into ordinal ranks in Table 3, mapping $2,500,000 to 1st, $500,000 to 2nd, and $0 to 3rd (Kernohan, 2026, p. 8)." L107 is ruled on below. |

## Added Sentences

### L37, Table 4 ticket counts, checked against rendered p. 9 and p. 10

New text: "Both lotteries have the same worst outcome, the 3rd-ranked one, and the same best outcome, the 1st-ranked one, but three of X's five tickets give the worst outcome compared with one of Y's five (Kernohan, 2026, p. 9)."

Rendered p. 9 states: "Lottery X has 3 tickets inscribed with the agent's 3rd ranked outcome, 1 ticket with the 2nd ranked outcome and 1 ticket with the 1st ranked outcome. Lottery Y has 1 ticket inscribed with the agent's 3rd most preferred outcome, 1 ticket with the 2nd ranked outcome and 3 tickets with the 1st ranked outcome." It also says the minimum in Y "is written on only one ticket, whereas in lottery X the outcome with the Minimum ranking is written on three tickets," and the maximum in Y "is written on three tickets, whereas in lottery X the outcome with the Maximum ranking is written on only one ticket." The Table 4 image agrees: X shows three grey cells under 3rd, and Y shows three under 1st.

Medians, computed from the tickets. Ordered from best to worst, X is 1st, 2nd, 3rd, 3rd, 3rd, so the middle ticket is 3rd. Y is 1st, 1st, 1st, 2nd, 3rd, so the middle ticket is 1st. Rendered p. 10 confirms: "The Median of Lottery X is 3rd. The Median of Y is 1st." Modes: X is 3rd and Y is 1st, as p. 9 states. So Y has the higher mode and the higher median, and the corrected sentence on L37 is right.

Ruling: ACCURATE. It adds no unsupported claim, keeps the strength of the surrounding claim, and is 37 words with no front-loaded clause. Hygiene and style pass.

### L67, the defender's objection, checked against rendered p. 11

New text: "The hypothetical defender holds that Savage's theory contains preferences only between acts, and Kernohan responds with degenerate one-ticket lotteries, in which comparing acts of certain outcomes depends on how the agent ranks those consequences (Kernohan, 2026, p. 11)."

Rendered p. 11: "A defender of Savage might object that the subject matter of Savage's theory includes only (1) possible states of the world ... (2) possible consequences ... (3) act functions from states to consequences ... and (4) the relation 'is not preferred to' between act functions (1972: back matter). Savage's theory does not contain a preference relation between possible consequences, only one between acts or lotteries." Then: "the importance of having information about an agent's preference ranking of the possible consequences of a lottery is especially apparent in the case of degenerate lotteries where the domain of the act function is just one state of the world that will occur with certainty." And: "In degenerate lotteries, the preference relation between acts is extensionally equivalent to the preference relation between consequences." Table 5 is captioned "Three degenerate lotteries with one ticket each".

Ruling: ACCURATE. Each clause is on p. 11. It adds no unsupported claim and does not change the strength of the m4 point. It is 37 words with no front-loaded clause. Hygiene and style pass.

## L107

New text: "An adaptive intermediary can observe a user who relies on static non-P2 heuristics, such as chasing the highest modal payout or median return across repeated platform sessions, and sequence locally appealing offers into a globally dominated trajectory (Briggs, 2015; Steele, 2010)."

Word count: 38 words without the citation, 41 with it. The sentence opens with its subject, "An adaptive intermediary", so it is not front-loaded. Every claim from the baseline sentence remains: the user's reliance on static non-P2 heuristics, the examples of modal payout and median return, repeated platform sessions, the intermediary observing that habit, and the sequencing of locally appealing offers into a globally dominated trajectory, with the same citations. The next sentences on L107 are unchanged, including "I propose organizing platform cooptation across four modalities building on David Stark's Möbius analysis: threat, blackmail, inspiration, and reason" and "This four-modality framework is my own theoretical proposal".

Ruling: PASS.

## Length

- score_review.py body_words: 6,267, recomputed. Inside the band of 6,190 to 7,171, 77 words above the floor. The baseline was 6,174, 16 words below the floor.
- Words before References: 6,715. Total words: 7,252.
- Ruling: ACCEPTABLE. The body is now inside the reference band.

## Regression Checks

- Diff, baseline to REV1: same line count (231). Changed lines: 37, 55, 57, 67, 69, 71, 93, 99, 107, 119, 162, 196. Each is a Stage 5 fix site, and the only additions are the two sentences on L37 and L67. Nothing changed elsewhere. PASS.
- Parity: 30 reference entries, all 30 cited, no citation without an entry, no unsorted multi-work group. PASS.
- Quotations: 15 in REV1, identical to the 15 in the baseline. PASS.
- Table 10: L47 "Mode(f) equals 4th and Mode(g) equals 1st", L49 "Mode(f') equals 2nd and Mode(g') equals 3rd", L59 "Mode(f) = 4th, Mode(g) = 1st, Mode(f') = 2nd, and Mode(g') = 3rd". Unchanged and matching the printed p. 16 table. PASS.
- Theory fidelity: L15 definitions of oracy, literacy, and algorithmacy unchanged; L17 numeracy model instead of Ong unchanged; L21 keeps algorithmacy distinct from legibility and statistical literacy distinct from algorithmacy, with no AI-mind claims; L19 three-way Möbius citation unchanged; L107 frames the four modalities as Roger's own proposal; L113 keeps the in-silico label and the machine-minds disclaimer. PASS.
- Disclosure: REV1 L168 and Macomber 06_FINAL L166 are both 312 bytes, prefix 619be834, byte-identical. PASS.
- Style: score_review.py band score 94.4 percent (baseline 88.9). Authorial I 2.55 per 1,000 words, inside 0.14 to 2.75. No new grading words, no tool or access talk in the body, no editorial "we", no ordinal chain, no "Below, I", no rhetorical question. The only "audit" is inside the approved disclosure on L168. "polemical" on L71 and "sharper" on L99 are unchanged baseline wording and are not grading words about the source. PASS.
- Hygiene: 0 em dashes, 0 en dashes, 0 spaced hyphens used as dashes, 0 body bold, 0 formulaic "not X, but Y", no backslashes, no star pagination. clean_prose.py --inspect on REV1: 0 flags. PASS.
- score_review.py still reports the hard-rule item for Figures 1-3, which are added at Review Desk. Logged as a sign-off item, not a defect.

## Sign-Off Items for Roger (Logged, Not Counted)

1. Disclosure paragraph, REV1 L168, byte-identical to Macomber 06_FINAL L166.
2. Figures 1, 2, and 3, to be placed and captioned at Review Desk.
3. Framing of the four cooptation modalities as Roger's proposal, L107-L111.
4. Savage pin: the writer used the preferred pin (Savage, 1954, pp. vii, 77), re-verified here.
5. Length: 6,267 body words by score_review.py, inside the band; 6,715 words before References.

## Unverified Items (Unchanged from Stage 5)

1. Hausman (2011, p. 8) quotation on Kernohan p. 2. No claim is drawn from it.
2. Majority and minority counts at the 1952 Paris colloquium, Kernohan p. 15. Treated as unverified in the text.
3. Savage (1972) Dover back matter. All Savage citations are pinned to the 1954 edition.
4. Fifteen secondary sources read from their abstracts, disclosed at L162.
