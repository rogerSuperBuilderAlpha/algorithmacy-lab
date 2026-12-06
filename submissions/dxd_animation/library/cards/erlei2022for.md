---
key: erlei2022for
apa: "Erlei, A., Das, R., Meub, L., Anand, A., & Gadiraju, U. (2022). For what it’s worth: Humans overwrite their economic self-interest to avoid bargaining with AI systems. In *CHI Conference on Human Factors in Computing Systems* (pp. 1–18). ACM. https://doi.org/10.1145/3491102.3517734"
authors: "Erlei, Alexander; Das, Richeek; Meub, Lukas; Anand, Avishek; Gadiraju, Ujwal"
year: 2022
title: "For What It’s Worth: Humans Overwrite Their Economic Self-interest to Avoid Bargaining With AI Systems"
venue: "CHI Conference on Human Factors in Computing Systems (CHI ’22)"
volume: ""
issue: ""
pages: "1–18"
doi: "10.1145/3491102.3517734"
url: ""
type: proceedings
facets: [F27]
claims: [p6, m6, p3, p2]
role: contrast
load: exists
read_depth: full_text
object_read: "version: ACM publisher PDF of the CHI ’22 paper (pdfinfo: 18 pp., Creator 'LaTeX with acmart 2021/05/01 v1.78', Producer 'pdfTeX-1.40.19; modified using iText 4.2.0 by 1T3XT', CreationDate 12 Mar 2022); p. 1 carries the ACM reference format with 'CHI ’22, April 29-May 5, 2022, New Orleans, LA, USA', 'ACM ISBN 978-1-4503-9157-3/22/04', the DOI and 'This work is licensed under a Creative Commons Attribution International 4.0 License'; no printed page numbers, so locators are PDF pages with section numbers; crossref.json gives the same five authors, title, pp. 1–18, published 2022-04-27, CC BY 4.0; place: ~/iit-playground/dxd_animation_local/pdfs/erlei2022for/ (PDF + .txt layout layer + .ro.txt reading-order layer made today with pdftotext + crossref.json + openalex.json + sha256.txt), fetched from the Leibniz University Hannover repository (FETCH_LOG.tsv, route openalex_location_pdf); date: 2026-12-04; sha256 of the PDF: 986774ec863f523228d059bd53689be9ae9517be9544381e5ff0b3351c0c89ff (recomputed with shasum -a 256; matches sha256.txt and FETCH_LOG.tsv); sha256 of .txt: 1aa9d70677770418c8eb891ab9662af017eae497955f003cf19848dc1ce1e67f; sha256 of .ro.txt: f09efce260548474f9a816504539bf55c4f805954b3dd337089cd25c969fba7d; the OSF materials (screenshots, instructions, regression tables) were not opened; card written by an Opus 5.5 writer (S5, run dxda-lib-2026-12e)"
verified: corrected
verified_against: "ACM CHI '22 PDF from the Hannover repository (sha256 986774ec…, recomputed, matches sha256.txt and FETCH_LOG.tsv; 18 pp.), pp. 4–5 and 7–14 read in full with pdftotext, pp. 1 and 3 checked for the loci and headings, pp. 2 and 6 not read; all 30 loci rechecked per page with whitespace and hyphens normalized (loci 5 and 28 by hand in the layout layer, locus 24 across the p. 12/13 break); crossref.json; ../PAPER_v3.md §6 (P2a, P3b, P6) and §7; triage/RUN7_E.md row 2; 2026-12-04, S6 verifier, Opus 5.5"
prior_cards: []
status: candidate
added: 2026-12-04
run: dxda-lib-2026-12e
---

## What it argues

Alexander Erlei, Richeek Das, Lukas Meub, Avishek Anand and Ujwal Gadiraju (Göttingen, IIT Bombay, Hannover, TU Delft) ask how people respond when they must bargain with an AI that acts for someone else, and whether that response follows their own economic expectations. They use an ultimatum game in which "responders choose to bargain with either another human, another human with an AI decision aid or an autonomous AI-system acting on behalf of a passive human proposer" (locus 1, abstract, p. 1).

**Design.** Prolific; "a sample of 480 (289 responders, 191 proposers)" (locus 4, p. 4). Proposers choose one of six splits of 500 Coins (Table 1, p. 5); responders state a minimum acceptable offer (strategy method), after first choosing which proposer type to approach, so "we observe self-selection behavior" (locus 27, p. 4). Both AI types carry one description: "The AI-system (Machine-Learning) was trained using prior interactions of comparable bargaining situations and participant personality data." (locus 7, p. 5). The autonomous agent always offered Allocation 3, 200 Coins to the responder (locus 5, p. 5). Responders saw no offers until the end (locus 6, p. 5). Before choosing, each responder gave 18 incentivized beliefs (binarized scoring rule) about whether each proposer type would meet each allocation (Section 3.3, p. 5). The game is one-shot (strategy method, Section 3.1, p. 4); the paper describes no messages between the parties and no interface beyond the choice screens (my reading of Section 3; the screenshots are on OSF and were not opened). The decision aid given to proposers was "a rule-based system based on the real probabilities from the responder sample" (Section 3.2, p. 5), although both sides were told it was a machine-learning system (locus 7).

**Results.**
- **Approach.** Table 4 (p. 8): 142 responders (49.1%) chose the human, 111 (38.4%) the human with an AI aid, 36 (12.5%) the autonomous agent.
- **Demands.** Mean minimum offer 190, 186 and 228 Coins (SD 65.6, 79.2, 84.9; Table 4, p. 8). Those facing the autonomous agent demanded more than those facing the human (H(1) = 6.87, p = .009) or the aided human (H(1) = 7.53, p = .006) (locus 8, p. 7). 39% of them demanded more than half, against 15% and 13% (locus 9, p. 7), and "39% of responder minimum offers would have never been matched by the autonomous AI-System" (locus 10, p. 7).
- **Proposers.** Human and aided-human offers did not differ, 239 vs 227 Coins (locus 11, p. 7; "Result 3", locus 29).
- **Beliefs vs choices.** Aggregate beliefs about the three types were similar (Result 5, p. 8), and responders were if anything "more likely to expect the autonomous AI-system to maximize their income" (locus 13, p. 3). Yet among responders for whom a type maximized expected income, 52% approached the human, 34% the aided human and 12% the autonomous agent (locus 14, p. 9). The sub-sample with one dominant choice shows the same order (locus 15, p. 9). 103 responders (35.6%) gave beliefs the authors classed as unreliable (locus 12, p. 8); the authors report all results on both samples.
- **Fairness.** 60% called the autonomous agent unfair (locus 16, p. 9); this did not separate choosers from avoiders (Result 7, p. 9).
- **Anticipation.** Proposers expected responders to demand more from the agent (locus 17, p. 10). Asked which type they would pick, 68% chose the AI aid, 23% themselves and 10% the autonomous agent (locus 18, p. 10).

**Authors' reading and limits.** Avoidance is social, not economic (RQ2, p. 13). The responder never learned the agent's goal: "we did not disclose the system’s specific objective function to responders" (locus 19), and "explicitly stating an algorithms goal might change behavior" (locus 20; both p. 14). The agent was "a defining element", which may overstate effects where people are used to algorithms (locus 22, p. 14). The authors also do not measure the social motives (locus 23, p. 3). Two explanations they offer are speculative: responders may act more assertively to offset lost power (locus 24, pp. 12–13), or to match what they expect the system to predict about them (locus 26, p. 13). On the consumer side they foresee avoidance or "obfuscation" of algorithmic sellers (locus 21, p. 14).

## What the paper uses it for

- **P6 (gains larger when the intermediary binds a counterpart): what it implies for testing.** The card's reading, not the authors' claim: a test of P6 should measure whether the counterpart accepts the agent at all, and on what terms, before it measures gains. Given a choice, 12.5% of counterparts dealt with an agent that bound a passive principal (Table 4). Those who did demanded more (228 vs 190 Coins). As a result, 39% of their demands could never close with the agent's offer (loci 8–10). Three design consequences follow (my reading). (1) If counterparts are assigned to the triad rather than choosing it, the study measures gains among people who would mostly have gone elsewhere, and it hides the selection that the authors themselves flag: "responders who self-selected into bargaining were significantly more demanding" (locus 28, p. 13). (2) Acceptance and demands should be outcomes, and triad gains should be computed with failed deals counted, not only among closed ones. (3) The paper's own contrast maps onto P6's arms. The AI aid that *advises* one person drew no change in demands (locus 25, p. 12), while the agent that *binds* drew avoidance and higher demands. On the counterpart's side, then, the triad starts from a lower level of acceptance and agreement than the dyad. That is a difference in level, not in the size of the gains the moves produce, which is what P6 predicts. A low baseline may leave more room for the moves to help, or it may leave too few closed deals to measure gains at all; the paper cannot say which (my reading). The paper tests no design move, so P6's prediction about gains *from the moves* is untested here.
- **P2a (a label disclosing whose interest placed an item): an open lead, not evidence.** The agent's objective was never disclosed (locus 19), and the authors suggest that stating it might change behavior (locus 20). Whether a disclosing label raises a counterpart's acceptance of a binding agent is the untested question this leaves (my reading).
- **P3b (counterpart infers the person's limits): indirect, reversed.** Nothing here measures a counterpart inferring the principal's limits. The authors' speculation runs the other way: responders may set demands by what they expect the system to predict *about them* (locus 26). On that speculation, the counterpart adjusts to what it expects the agent to infer about it, which is P3b's concern seen from the other seat (my reading).
- **m6 (the model applies where an intermediary binds a counterpart).** Supports that the binding case differs in kind from the advising case for the party on the other side: the effect "is by far most pronounced for autonomous AI-systems that decide on behalf of another human" (General Discussion, p. 12).
- **Against the triage note** (RUN7_E row 2). The triage's reading that it "Bears on P6 from the counterpart's side; may cut against" is borne out. Its gloss that the counterpart "demands more or walks away" needs one correction: the design has no walk-away. Responders avoid the agent by choosing a human proposer before bargaining (Section 3.2, p. 4), and deals fail only when the offer falls below the stated minimum (Section 3.1, p. 4). The text also shows something the abstract hid: the agent's offer was fixed and never seen before the decision (loci 5, 6), so the result concerns acceptance of an agent as such, not reaction to its behavior. DECISIONS.md also asks that the review use alavi2026when and liu2026sovereignnegotiation against P3b; this card adds no evidence on that point.

## Loci

PDF page numbers (the ACM PDF prints none). Each quotation was checked with `grep -F` against one-line copies of `erlei2022for.ro.txt` and per-page `pdftotext` layers, with whitespace collapsed and end-of-line hyphens joined (scratch script, python3 -I, outside the repo): 27 of 30 found by the script, each on the page given. I checked the other three by hand. Two are hyphen cases, checked in the layout layer `erlei2022for.txt`. In locus 5 the reading-order layer drops the hyphen of a line-final "AI-" ("AIsystem"); the layout layer prints "the AI-" at the line end (line 324). In locus 28 the layout layer prints "self-" at the line end (line 810). Locus 24 runs across the page break from p. 12 to p. 13, with a running head between; each half was found on its page ("Responders without access to a" ends p. 12, "system might act more assertive" opens p. 13).

1. "responders choose to bargain with either another human, another human with an AI decision aid or an autonomous AI-system acting on behalf of a passive human proposer" Abstract, p. 1.
2. "most responders opt for a human opponent and demand higher compensation to reach a contract with autonomous agents" Abstract, p. 1.
3. "responders predicting income maximization for the autonomous AI-system overwhelmingly override economic self-interest to avoid the algorithm" Abstract, p. 1.
4. "finished with a sample of 480 (289 responders, 191 proposers) subjects due to attrition" Section 3, p. 4.
5. "When deployed as an autonomous AI-system in (3), the AI-system always chose the expected value maximizing offer (Allocation 3)." Section 3.2, p. 5.
6. "Since responders did not receive feedback about the proposer’s offer until the experiment was completed, this decision has no influence on responder behavior." Section 3.2, p. 5.
7. "The AI-system (Machine-Learning) was trained using prior interactions of comparable bargaining situations and participant personality data." Section 3.2, p. 5.
8. "subjects who bargained with the autonomous AI-system demanded significantly more than subjects who bargained with a human (H(1) = 6.87, p = .009) or the human with an AI-system (H(1) = 7.53, p = .006)" Section 4.1, p. 7.
9. "responders often demanded more than 50% from the autonomous AI-system (39%), which seldom happened for the human proposer (15% and 13% respectively)" Section 4.1, p. 7.
10. "In contrast, 39% of responder minimum offers would have never been matched by the autonomous AI-System." Section 4.1, p. 7.
11. "There are no differences in proposer offers (239 vs. 227; H(2) = 2.56, p = 0.109)." Section 4.1, p. 7.
12. "We find that 103 (35.6%) responders fall into the unreliable category" Section 4.2.1, p. 8.
13. "Responders are more likely to expect the autonomous AI-system to maximize their income compared to both human proposer types." Introduction, p. 3.
14. "Overall, 52% (56%) approached the human proposer when they maximized the responder’s expected income, 34% (33%) approached the human proposer with the AI-system, and only 12% (12%) approached the autonomous AI-system (reliable in parentheses)." Section 4.2.1, p. 9.
15. "First, nothing changes in terms of likelihood to approach the expected value maximizing proposer type: 47% (57%) human, 28% (26%) human with an AI-system, 14% (12%) autonomous AI-system." Section 4.2.1, p. 9.
16. "For the autonomous agent, 60% indicated perceptions of unfairness." Section 4.2.1, p. 9.
17. "Proposers also correctly anticipated that responders would be more demanding when bargaining with an autonomous AI-system as opposed to a human." Section 4.2.2, p. 10.
18. "the majority of proposers (68%) favored the AI-system decision aid, 23% wanted to bargain on their own, and only 10% would have chosen the autonomous system" Section 4.2.2, p. 10.
19. "For example, we did not disclose the system’s specific objective function to responders." Section 5.2, p. 14.
20. "explicitly stating an algorithms goal might change behavior" Section 5.2, p. 14.
21. "On the consumer side, people might avoid service providers, professionals or sellers who noticeably rely on algorithmic decision units. This either disincentivizes AI-system usage, or promotes obfuscation." Section 5.1, p. 14.
22. "Finally, in our experiment, the system was a defining element, potentially over-stating the effect for situations where people are already used to relying on algorithms." Section 5.2, p. 14.
23. "We do not measure specific social motives that might otherwise explain behavior." Section 2, p. 3.
24. "Responders without access to a system might act more assertive to compensate for a perceived lack of agency or power." Section 5, pp. 12–13.
25. "Responders self-selecting into bargaining with a human do not behave differently when the proposer has the option to use an AI decision aid." Section 5 (RQ1), p. 12.
26. "Similarly, responders who bargain with an AI-system might act more in accordance with what they expect the system to predict about them." Section 5 (RQ1), p. 13.
27. "Hence, we observe self-selection behavior." Section 3.2, p. 4.
28. "In our experiment, responders who self-selected into bargaining were significantly more demanding." Section 5.1, p. 13.
29. "Result 3: Proposer offers do not significantly change with the AI decision aid." Section 4.1, p. 7.
30. "5 (t = 0.95, p < .001)" Section 4.2.2, p. 10.

## Caution

- **An abstract game, before language-model agents.** One-shot ultimatum bargaining over windfall Coins; the agent is described in one sentence (locus 7), makes a fixed offer (locus 5), and says nothing. No interface, labels or moves are varied.
- **Selection, not random assignment.** Responders chose their opponent, so the demand differences compare self-selected groups; only 36 responders approached the autonomous agent (Table 4).
- **Scope of "39%".** Locus 10 does not say whose demands it counts. It matches the 39% of agent-approaching responders who demanded more than half (locus 9): with offers in steps of 100 Coins, a demand above 250 is a demand of at least 300, which the agent's 200 never meets. The card reads it as the agent group, which fits the authors' later statement that "On average, responders demanded more than what was offered" (Section 5, RQ3, p. 13).
- **Belief data are noisy.** 35.6% of responders were classed unreliable (locus 12). The authors report both samples, and the pattern holds in both (loci 14, 15).
- **Objective undisclosed.** Responders were not told what the agent maximized (locus 19), so the result may change with disclosure (locus 20).
- **A likely typo in the source.** Locus 30 reports p < .001 for t = 0.95 among results the authors call non-significant (Section 4.2.2, p. 10); I read the p-value as a typesetting error (my reading).
- **A second label slip.** Locus 11 reports a two-group comparison as "H(2) = 2.56, p = 0.109". The S6 verifier computed that a chi-square tail of 2.56 gives p = 0.110 with df = 1 and p = 0.278 with df = 2, so the p-value fits df = 1; the "(2)" is probably a label error. The conclusion (no difference) is unaffected.
- **The aid was not what participants were told.** Both sides were told the AI-system was machine learning trained on prior interactions and personality data (locus 7); the proposers' aid was in fact rule-based on the responder sample's probabilities (Section 3.2, p. 5).
- **Speculative mechanisms.** The explanations in loci 24 and 26 are the authors' conjectures, not tested.
- **What I read.** The whole paper, pp. 1–14: abstract, Sections 1–6, Tables 1–7, the figure captions (Figs. 1–4, figures not viewed as images) and footnotes. The reference list (pp. 14–18) was not checked entry by entry; the OSF materials were not opened.

## Verification notes (S6)

- Metadata matches crossref.json: five authors in order (Erlei, Das, Meub, Anand, Gadiraju), title, CHI Conference on Human Factors in Computing Systems, pp. 1–18, ACM, published 2022-04-27, CC BY 4.0. Hashes recomputed and match.
- Quotations: 27 of 30 found verbatim on the stated page by script; loci 5 and 28 confirmed by hand as line-end hyphen cases ("the AI-" / "system", "self-" / "selected"); locus 24 confirmed in two halves across the p. 12/13 break.
- Numbers checked: 480 = 289 + 191; Table 4 counts 142/111/36 (I computed 36/289 = 12.46%, so 12.5%), means 190/186/228, SDs 65.6/79.2/84.9; H(1) = 6.87 and 7.53; 39%, 15%, 13%; 239 vs 227; 103 (35.6%); 52/34/12% and 47/28/14%; 60% unfair; 68/23/10%. The t = 0.95 / p < .001 entry is in a list the authors call "no overall differences" (Section 4.2.2, p. 10). The S6 verifier computed that t = 0.95 gives a two-sided p of about .34 under the normal approximation, so p < .001 cannot be right. The card's typo reading stands.
- Corrected locator: "Avoidance is social, not economic" is RQ2, which is on p. 13, not p. 12.
- Labelled as the card's reading: "no messages and no interface beyond the choice screens" (the paper describes none, but does not say so).
- Corrected an overreach in the P6 bullet. The card said the triad's worse baseline "cuts against expecting larger net gains in the triad". P6 predicts the size of the gains from the moves (P2–P4 outcomes, dyad against triad), and a lower baseline is a difference in level that does not bear on gain size either way. Rewritten, and the opening "has to measure" sentence is now labelled as the card's reading. The rest of the paragraph (assignment vs self-selection, counting failed deals, the advise/bind contrast) is a fair inference from loci 8–10, 25 and 28, and is labelled.
- P3b bullet: "worries about being inferred" softened to the authors' speculative wording (locus 26).
- Added omissions: the proposers' aid was rule-based although described as machine learning (Section 3.2, p. 5); the scope of the 39% in locus 10, which the card reads correctly but the source leaves ambiguous; and the H(2) label that fits df = 1 (my computation).

