---
key: benk2026same
apa: "Benk, M., & Miller, T. (2026). *Same performance, hidden bias: Evaluating hypothesis- and recommendation-driven AI* (arXiv:2603.15824v1). arXiv. https://doi.org/10.48550/arXiv.2603.15824"
authors: "Benk, Michaela; Miller, Tim"
year: 2026
title: "Same Performance, Hidden Bias: Evaluating Hypothesis- and Recommendation-Driven AI"
venue: "arXiv (cs.HC)"
volume: ""
issue: ""
pages: ""
doi: "10.48550/arXiv.2603.15824"
url: "https://arxiv.org/abs/2603.15824"
type: preprint
facets: [F25]
claims: [p5, m5, p3]
role: method
load: exists
read_depth: full_text
object_read: "version: arXiv v1 preprint, 7 PDF pages in ACM format with printed page numbers in the running head equal to PDF pages; p. 1 carries the stamp 'arXiv:2603.15824v1 [cs.HC] 16 Mar 2026'; pdfinfo CreationDate 17 Mar 2026; csl.json (DataCite) gives version 1 and CC BY 4.0; no venue, conference or DOI of a publisher is printed; main text pp. 1–4, references pp. 4–5, Appendices A–C (figures only) pp. 6–7; place: ~/iit-playground/dxd_animation_local/pdfs/benk2026same/ (PDF + .txt layout layer + .ro.txt reading-order layer made today with pdftotext + csl.json + sha256.txt), fetched from https://arxiv.org/pdf/2603.15824 (FETCH_LOG.tsv, route arxiv_preprint); date: 2026-12-04; sha256 of the PDF: 8b0b0d7d85b37da3f142c8efe1a7f2d12be12303b51ff154c47bdd16003c5da6 (recomputed with shasum -a 256; matches sha256.txt and FETCH_LOG.tsv); sha256 of .txt: 7c2dd914a5bd8bea60f566d55fc018ec6a9a4277ad2b854e25dd3417db550b0a; sha256 of .ro.txt: 4d925484c029bf59e65b500c3981fb4b9d3c763e05fc1de2d87b41c57a31e608; card written by an Opus 5.5 writer (S5, run dxda-lib-2026-12e)"
verified: corrected
verified_against: "arXiv v1 PDF (sha256 8b0b0d7d…, recomputed, matches sha256.txt) with its .ro.txt (4d925484…) and layout .txt (7c2dd914…), pp. 1–7 read in full and p. 7 (Fig. 3) viewed at 250 dpi; csl.json (DataCite; no crossref.json or provenance.txt held); ../PAPER_v3.md §6 (P5a–c), §7.4; triage/RUN7_C.md row 7; 2026-12-04, S6 verifier, Opus 5.5"
prior_cards: []
status: candidate
added: 2026-12-04
run: dxda-lib-2026-12e
---

## What it argues

Michaela Benk (University of Zurich) and Tim Miller (University of Queensland) argue that accuracy and reliance miss what a decision aid does to a person's evidence standard. Their abstract claim: "even when performance remains identical, recommendation-driven designs lower participants’ thresholds for sufficient evidence and introduce a “hidden bias” in their judgments, resulting in a shifted distribution of errors" (locus 1, p. 1). The paper is a 4-page short report with figure-only appendices.

**Design** (pp. 2–3). Word-association puzzles from the OnlyConnectWall dataset: 16 words, and the participant judges whether a named theme is present. "AI assistance was simulated using pre-generated outputs from GPT-4, calibrated to achieve 70% accuracy" (locus 2, p. 2). Five between-subjects conditions: Control (no AI); "Recommendation-driven (RD): AI provides a binary recommendation" (locus 20); RDX, "recommendation plus explanatory information and uncertainty cues" (locus 29); RDH, recommendation with interactive exploration of alternatives; and "Hypothesis-driven (HD): participants explored evidence and uncertainty without a recommendation" (locus 19) (all p. 3). "The conditions varied only in interaction design; task content was identical" (locus 3, p. 3). Prolific, UK: "We recruited 320 UK-based participants from Prolific; after exclusions, 290 remained" (locus 4, p. 3). "Participants completed a training phase with feedback followed by a testing phase without feedback" (locus 17, p. 3); 10 + 10 trials (Fig. 1 caption, p. 6), "our 20-trial design" (locus 14, p. 4).

**Measures.** d′ = Z(H) − Z(F) and c = −0.5[Z(H) + Z(F)] (p. 3); "We consider a user’s ability to detect a theme to be a “hit” and failure to do so a “miss”" (locus 5, p. 3). So the signal is the theme in the task, not the correctness of the AI. Mixed-effects models; "Statistical details are provided in the Appendix" (locus 13, p. 3), but the appendices hold only three figures (pp. 6–7).

**Results** (p. 3).
- Time: HD slowest, RD fastest (locus 12).
- Accuracy: "Brier scores revealed no significant differences in overall accuracy between conditions" (locus 6).
- Criterion: Model 1 had "a significant, conservative baseline intercept (𝛽ˆ = 1.16, 𝑝 < .001)" (locus 21). Against Control, more liberal criteria for "RD (𝛽ˆ = −0.19, SE = 0.06, 𝑝 = .002), DX (𝛽ˆ = −0.34, SE = 0.06, 𝑝 < .001), and RDH (𝛽ˆ = −0.21, SE = 0.06, 𝑝 < .001)" (locus 22; "DX" is the source's label, apparently RDX). "Crucially, the HD condition did not significantly differ from the control group" (locus 7), at 𝛽ˆ = −0.09, SE = 0.06, p = .137 (locus 23). Post hoc, "participants in RD (𝑝 = .0015) and RDX (𝑝 < .0001) significantly lowered their thresholds between the training and testing phases" (locus 24).
- Sensitivity: Model 2 "showed no significant main effect of Condition on" d′ (locus 8); "all conditions showed significantly higher sensitivity in the test phase compared to training" (locus 9), "with the largest improvement occurring in the HD condition" (locus 25), for which no test is given.

**Discussion** (p. 4). Without a recommendation "participants maintain a conservative threshold" (locus 15); recommendations "act as a “moving anchor” that can reshape the user’s strategy as they observe the system" (locus 10); "the presence of a recommendation discourages the cognitive engagement necessary to refine one’s independent discrimination ability" (locus 16). Task knowledge and age "significantly predicted sensitivity, they had no effect on the decision criterion" (locus 26), so "expertise improves discrimination but does not immunize the user against the systemic threshold shifts induced by the interface" (locus 11). They advocate "designs that prioritize the maintenance of stable, independent evidence thresholds" (locus 28).

**Figure 3 against the text** (p. 7; my reading of the plotted points, approximate). The caption says "criterion shifts were specific to recommendation-driven designs" (locus 18). The plotted c values run from about −0.24 to 0.19, not near the model intercept of 1.16 (locus 21), so the figure is on a different scale or summary from Model 1 [unverified which]. In the plot, RD's c moves from about −0.08 (train) to about 0.09 (test) and RDX's from about −0.24 to about −0.09: both move *up*, toward conservative, while the text says RD and RDX "significantly lowered their thresholds between the training and testing phases" (locus 24). In the test phase RD (about 0.09) sits near HD (about 0.08) and Control (about 0.15). RDH ("RHD") also rises slightly, from about −0.08 to about −0.04; Control falls slightly, from about 0.19 to about 0.15. In the d′ panel, HD rises most (about 0.18 to 0.87) and RDX and RDH end lowest (about 0.60 and 0.58). I could not resolve this from the paper. The legend also reads "RHD" where the text says RDH.

## What the paper uses it for

- **§7.4's scoring (d′ and c): supports.** The paper shows a design manipulation moving the criterion while sensitivity and accuracy did not differ by condition (loci 6, 8, 22). An accuracy or reliance score would have missed it. That is direct support for scoring both sensitivity and bias in §7.4 and for P5a's measure listing both. One difference to state: here the signal is a property of the task (theme present, locus 5), not the correctness of the AI's output; §7.4's planted-error detection is closer to this task framing than to Berger et al.'s advice-following framing (my reading).
- **P5b (decision craft raises discrimination): cuts against one version.** The condition that added "explanatory information and uncertainty cues" to the recommendation (RDX, locus 29) moved the criterion furthest toward liberal (β = −0.34, locus 22) and did not raise d′ relative to other conditions (locus 8). If explanation and uncertainty display count as decision craft, they shifted bias, not sensitivity, in this task. The authors' reading is that a recommendation discourages building one's own discrimination (locus 16) (my reading for the P5b link).
- **P5a (manner): no direct test.** No manner, persona or pacing condition.
- **Action move / P3 (the person sets keys before generation): weak support.** The hypothesis-driven design, where the person explores evidence and forms the judgment without a recommendation, kept the criterion at Control's level (loci 7, 23) and, by the authors' description, improved most in sensitivity (locus 25, untested). That fits the idea that keeping the person's own commitment first protects the evidence standard (my reading). It is a dyad with no counterpart.
- **m5: context.** Two decision-support paradigms, not character vs decision craft.
- **Against the triage note** (RUN7_C row 7). The triage, from the abstract, read it "For scoring bias as well as sensitivity" and noted that "hypothesis-driven designs, where the person forms the judgment, kept the evidence standard". The text bears out both. The abstract hid four problems: statistical details are promised but absent (locus 13); condition labels are inconsistent (DX/RDX, RDH/RHD); Figure 3, as I read it, shows RD and RDX criteria rising from training to test where the text says they fell (locus 24); and "experts" in the abstract are participants scoring higher on a task-knowledge measure (locus 26), not domain experts.

## Loci

Printed page numbers from the running heads (pp. 1–7), equal to PDF pages. Each quotation was checked with a scratch script (python3 -I, outside the repo) that collapses whitespace and searches both the whole `benk2026same.ro.txt` and per-page pdftotext layers: 29 of 29 found on the page given. Math symbols are as the text layer renders them (italic Unicode letters such as 𝛽ˆ, 𝑝, 𝑐); where a locus would end inside a formula I cut it before the formula.

1. "even when performance remains identical, recommendation-driven designs lower participants’ thresholds for sufficient evidence and introduce a “hidden bias” in their judgments, resulting in a shifted distribution of errors." Abstract, p. 1.
2. "AI assistance was simulated using pre-generated outputs from GPT-4, calibrated to achieve 70% accuracy" §2.1, p. 2.
3. "The conditions varied only in interaction design; task content was identical." §2.2.1, p. 3.
4. "We recruited 320 UK-based participants from Prolific; after exclusions, 290 remained" §2.2.2, p. 3.
5. "We consider a user’s ability to detect a theme to be a “hit” and failure to do so a “miss”." §2.2.3, p. 3.
6. "Brier scores revealed no significant differences in overall accuracy between conditions" §3.1, p. 3.
7. "Crucially, the HD condition did not significantly differ from the control group" §3.1, p. 3.
8. "showed no significant main effect of Condition on" §3.1 (sensitivity), p. 3.
9. "all conditions showed significantly higher sensitivity in the test phase compared to training" §3.1, p. 3.
10. "recommendations act as a “moving anchor” that can reshape the user’s strategy as they observe the system." §4, p. 4.
11. "expertise improves discrimination but does not immunize the user against the systemic threshold shifts induced by the interface." §4, p. 4.
12. "Participants in HD spent the longest (M=48.5s), while RD was the fastest (M=28.9s)." §3.1, p. 3.
13. "Statistical details are provided in the Appendix." §2.2.3, p. 3.
14. "while our 20-trial design enabled controlled measurement of decision patterns (median completion: 35 minutes)" §4, p. 4.
15. "participants maintain a conservative threshold" §4, p. 4.
16. "the presence of a recommendation discourages the cognitive engagement necessary to refine one’s independent discrimination ability." §4, p. 4.
17. "Participants completed a training phase with feedback followed by a testing phase without feedback." §2.2.2, p. 3.
18. "criterion shifts were specific to recommendation-driven designs." Fig. 3 caption, p. 7.
19. "Hypothesis-driven (HD): participants explored evidence and uncertainty without a recommendation." §2.2.1, p. 3.
20. "Recommendation-driven (RD): AI provides a binary recommendation." §2.2.1, p. 3.
21. "Model 1 (𝑅 2 = .391) revealed a significant, conservative baseline intercept (𝛽ˆ = 1.16, 𝑝 < .001)." §3.1, p. 3.
22. "RD (𝛽ˆ = −0.19, SE = 0.06, 𝑝 = .002), DX (𝛽ˆ = −0.34, SE = 0.06, 𝑝 < .001), and RDH (𝛽ˆ = −0.21, SE = 0.06, 𝑝 < .001)" §3.1, p. 3.
23. "(𝛽ˆ = −0.09, SE = 0.06, 𝑝 = .137)" §3.1, p. 3.
24. "post-hoc tests showed that participants in RD (𝑝 = .0015) and RDX (𝑝 < .0001) significantly lowered their thresholds between the training and testing phases." §3.1, p. 3.
25. "with the largest improvement occurring in the HD condition." §3.1, p. 3.
26. "task knowledge and age significantly predicted sensitivity, they had no effect on the decision criterion." §4, p. 4.
27. "In high-stakes domains, a “liberal” decision strategy (negative 𝑐 values/lower threshold) increases the risk of false accusations, even if accuracy remains high." §1, p. 2.
28. "For high-stakes oversight, we advocate for designs that prioritize the maintenance of stable, independent evidence thresholds." §4, p. 4.
29. "Recommendation + explanation (RDX): recommendation plus explanatory information and uncertainty cues." §2.2.1, p. 3.

## Caution

- **Short report, v1 preprint.** Four pages of text; no venue printed.
- **Missing statistics.** Model specifications, per-condition d′ and c values and the expertise analysis are not reported in the text; the promised appendix details (locus 13) are absent from the held PDF.
- **Text and figure disagree** on the direction of RD/RDX criterion change from training to test (locus 24 vs Fig. 3, my reading of the plot), and Fig. 3's c scale does not match the model intercept (locus 21). Cite the condition effect on c (locus 22) as the authors state it, and the adaptation-over-time claim with this caveat.
- **Small trial count.** 20 trials per person (locus 14), 10 of them in the test phase (Fig. 1, p. 6); SDT rates from 10 trials are coarse (my reading).
- **"Experts"** means higher task knowledge or age as predictors (locus 26), not a recruited expert sample; the authors themselves say they worked "with lay participants" (§4, p. 4), though the Introduction calls the predictor "domain expertise" (p. 2).
- **SDT framing.** The hit is detecting the task theme (locus 5); the paper does not compute discrimination between correct and incorrect AI outputs.
- **What I read.** The whole PDF, pp. 1–7, and a page image of p. 7 (Fig. 3). Figures 1–2 were read from their captions only.

## Verification notes (S6)

- All 29 loci and every body quotation found verbatim in `benk2026same.ro.txt`, each on the page given. Metadata matches csl.json; p. 1 stamp reads "arXiv:2603.15824v1 [cs.HC] 16 Mar 2026". Hashes recomputed and match. No crossref.json or provenance.txt in the folder.
- Confirmed: "Statistical details are provided in the Appendix" (p. 3) while Appendices A–C (pp. 6–7) hold only Figs 1–3; label inconsistencies "DX" (p. 3, for RDX) and "RHD" (Fig. 3 legend, for RDH); β = −0.34, SE = 0.06, p < .001 for "DX" (p. 3); HD β = −0.09, p = .137; intercept 1.16; Model R² .391 / .253.
- **Fig. 3 readings confirmed** at 250 dpi against the axis ticks: RD c ≈ −0.08 → 0.09, RDX ≈ −0.24 → −0.08, Control ≈ 0.19 → 0.15, HD ≈ 0.05 → 0.08; plotted c spans ≈ −0.24 to 0.19. Both RD and RDX rise (toward conservative) from train to test, while the text says they "significantly lowered their thresholds" (p. 3): the contradiction stands. Added RDH and Control movements and the d′ panel values (HD ≈ 0.18 → 0.87; RDX, RDH end lowest ≈ 0.60, 0.58).
- Added to the "Experts" caution that the authors say they worked "with lay participants" (p. 4) while the Introduction speaks of "domain expertise" (p. 2).
- Directions against PAPER_v3 are fair and labelled as the writer's reading.
