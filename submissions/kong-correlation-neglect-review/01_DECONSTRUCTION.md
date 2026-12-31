# Stage 1 Deconstruction: Kong, Lyu, Amin, Bennouna, Huttenlocher, and Ozdaglar (2026)

Project: /workspace/kong-correlation-neglect-review/
Mode: book-review (a single paper reviewed for a Substack audience), full effort
Stage: 1 (Deep Reader)
Prepared: December 31, 2026 (ET)

Label key: QUOTE marks verbatim source wording with its page. SOURCE marks a statement drawn from the source or its metadata. LAB marks material read from rogerSuperBuilderAlpha/algorithmacy-lab. INFERENCE marks a reading or computation by Stage 1. PROPOSAL marks a suggestion for later stages.

Formatting note: The paper prints en dashes in page ranges and in a few compounds, and spaced hyphens in several sentences, for example in the abstract. To keep this file free of dashes, every quotation below is taken from a span that contains no dash. Formulas are transcribed in plain ASCII from the rendered PDF pages. Quotations are checked by script against the PDF text extracted with pdftotext and against the reading-order text, with whitespace and line-break hyphenation normalized.

## 1. Bibliographic Record

SOURCE:
- Authors, in the order printed on the PDF title page: Dingwen Kong (MIT), Liang Lyu (MIT), Saurabh Amin (MIT), Amine Bennouna (Northwestern University), Daniel Huttenlocher (MIT), and Asuman Ozdaglar (MIT) (p. 1).
- Title: AI-Assisted Classification under Correlation Neglect and Trust (p. 1). The title has no subtitle, so nothing is dropped.
- APA 7 reference: Kong, D., Lyu, L., Amin, S., Bennouna, A., Huttenlocher, D., & Ozdaglar, A. (2026). *AI-assisted classification under correlation neglect and trust* (arXiv:2611.05870v1). arXiv. https://doi.org/10.48550/arXiv.2611.05870
- Version: arXiv:2611.05870v1 [cs.GT], stamped 4 Nov 2026 (p. 1). The saved abstract page gives submission on November 4, 2026, which the brief converts to November 3, 2026, at 10:04 PM ET.
- DOI: 10.48550/arXiv.2611.05870. DataCite resolves this DOI and links it to arXiv identifier 2611.05870. The saved abstract page labels it "pending registration".
- Status: arXiv preprint. The first page footer reads "40th Conference on Neural Information Processing Systems (NeurIPS 2026)." (p. 1). Appendix M says "The script will be provided with the camera-ready version." (p. 30). The saved arXiv abstract page lists no journal reference and no comment. SOURCE: cite as the 2026 arXiv v1 preprint.
- License: Creative Commons Attribution 4.0 International (CC BY 4.0), confirmed on the saved abstract page. Keep source/ local under the standing rule.
- Length: 37 PDF pages. Printed page numbers equal PDF page numbers on pp. 2-37; p. 1 is unnumbered.

### Source File Hash Checks

| File | Expected prefix | Computed SHA-256 | Result |
| --- | --- | --- | --- |
| source/kong_2026_correlation_neglect.pdf | bf9857e2 | bf9857e2c1e81b329c26e728cf513606eca32102a1642af93c9be743c998a03e | MATCH |
| source/kong_2026_correlation_neglect.page-marked.txt (layout) | 8c354723 | 8c3547239f9bc8be4e6f35ab9001e5d53666f4f309c8aea37ae97afbc0f068ac | MATCH |
| source/kong_2026_correlation_neglect.reading-order.page-marked.txt | 9e5f4605 | 9e5f46056f801c91492a5f80ef1e45f876387dbabecfa0269b0d43b1b760243e | MATCH |
| source/arxiv_2611.05870_abs.html | none given | 4a80f5d92aa13008632238969885809402141dfcd348d3ffb27d980656105b28 | recorded |
| source/kong2026correlation.md (context card, not evidence) | none given | c207e6b855018108683573cde99cfa5e886d3cb1764304fb42ffadc96bc3997e | recorded |
| pipeline/00_BRIEF.md | 47a08153 | 47a08153dce2a83e73cb5623313260b302ccaecf268fc3ff0b1f0e735f29f716 | MATCH |

SOURCE: Theory files read for grounding, hashes matching the brief: stark_vanden_broeck_2024_unimore.pdf (07f909bd...) and its text extract (96ed578f...), reyna_brainerd_2023_europepmc.xml (abc78429...), peters_2006_pubmed_abstract.xml (27a42136..., ABSTRACT ONLY).

### Known Issues

1. SOURCE: Formulas. Every displayed formula, figure annotation, and table value cited below was checked against the rendered PDF page image (pdftoppm at 110 dpi). Pages inspected visually: 1, 3, 4, 5, 6, 7, 8, 9, 13, 14, 15, 18, 19, 20, 21, 22, 24, 25, 26, 28, 29. The layout text drops hats, splits fractions, and misplaces subscripts, so the images are the check for formulas.
2. SOURCE: Author order. The PDF title page prints Dingwen Kong, Liang Lyu, Saurabh Amin on the first row and Amine Bennouna, Daniel Huttenlocher, Asuman Ozdaglar on the second row (p. 1, confirmed visually). The saved arXiv abstract page lists citation_author in the order Kong, Lyu, Amin, Bennouna, Huttenlocher, Ozdaglar. The reading-order text places the Amine Bennouna block before the Saurabh Amin block. The order used here is Kong, Lyu, Amin, Bennouna, Huttenlocher, Ozdaglar.
3. SOURCE: Identification wording. The abstract, introduction, and Appendix H describe pairing the same workers with different AIs; Appendix L describes a between-subjects design. Both sides are quoted in T1. Not resolved.
4. SOURCE: Venue. The footer reads "40th Conference on Neural Information Processing Systems (NeurIPS 2026)." (p. 1), while arXiv lists the paper as a preprint with no journal reference. Cited here as the arXiv preprint.

## 2. Coverage Log

SOURCE: 37 of 37 pages read cover to cover from the layout page-marked text, cross-checked with the reading-order text, with 21 pages rendered and inspected as images.

| Unit | Pages | Read |
| --- | --- | --- |
| Title, authors, affiliations, arXiv stamp, NeurIPS footer | 1 | yes |
| Abstract | 1 | yes |
| 1 Introduction | 1-3 | yes |
| 2 Model | 3-4 | yes |
| 2.1 The Worker's Decision Rule | 4-5 | yes |
| 2.2 Two Benchmarks | 5 | yes |
| 3 Analysis | 5 | yes |
| 3.1 Performance Objective | 5-6 | yes |
| 3.2 Phase Diagram | 6-8 | yes |
| 3.3 Welfare Decomposition | 8-9 | yes |
| 4 Empirical Evaluation | 9-10 | yes |
| Broader impacts | 10 | yes |
| 5 Conclusion | 10 | yes |
| References (21 entries) | 11-12 | yes |
| Appendix A Behavioral modeling of trust miscalibration | 13 | yes |
| Appendix B More performance objectives (B.1 Log Loss, B.2 Switching Rate, B.3 Exploitable-to-dangerous ratio) | 13-15 | yes |
| Appendix C Proofs for Section 2 | 15-16 | yes |
| Appendix D Proofs for Section 3 | 16-20 | yes |
| Appendix E Generalization of the cue-pool construction | 20 | yes |
| Appendix F Asymmetric Priors (F.1, F.2, F.3 Proof Sketch) | 20-23 | yes |
| Appendix G Sample construction | 23-24 | yes |
| Appendix H Identification of the worker's parameters and regime tests (H.1, H.2) | 24-27 | yes |
| Appendix I Capability-versus-behavior decomposition | 27 | yes |
| Appendix J Overlap heterogeneity across AIs and subjects | 27-28 | yes |
| Appendix K Empirical welfare evaluation | 28-29 | yes |
| Appendix L Departures from theory and what they mean | 29-30 | yes |
| Appendix M Reproducibility | 30 | yes |
| NeurIPS Paper Checklist, items 1-16 | 31-37 | yes |
| Footnotes 1-6 | 3, 5, 6, 22 | yes |
| Figure 1 | 7 | yes |
| Figure 2 | 8 | yes |
| Figure 3 | 22 | yes |
| Table 1 | 9 | yes |
| Table 2 | 29 | yes |
| Unnumbered sample-size summary table | 24 | yes |
| Unnumbered subject overlap table | 28 | yes |

Counts:
- Pages: 37 of 37.
- Main sections: 5 of 5 (Sections 1-5), with 5 subsections (2.1, 2.2, 3.1, 3.2, 3.3).
- Appendices: 13 of 13 (A-M), with subsections B.1-B.3, F.1-F.3, H.1-H.2.
- Units in the log: 36 of 36 read, counting front matter, references, footnotes, figures, tables, and the checklist.
- Figures: 3 of 3. Numbered tables: 2 of 2. Unnumbered tables: 2 of 2. Footnotes: 6 of 6.
- Formal items: 18 registered in Section 5 (1 assumption, 1 remark, 6 lemmas, 5 propositions, 2 corollaries, 2 theorems, 1 definition, plus 3 definitional displays: overlap coefficient, welfare quantities, GAP).
- References: 21 of 21 listed.

## 3. Structural Reading and Outline

### 3.1 Classification

SOURCE: A formal and empirical machine learning paper in the NeurIPS format, primary category cs.GT, with a behavioral model of a human worker, closed-form theorems, and a secondary analysis of the public ChatBench dataset (pp. 1, 9, 30).

### 3.2 What the work is about as a whole

QUOTE: "When does an AI assistant improve human decision-making, and when does it hurt?" (p. 1). QUOTE: "We argue that the answer depends not just on AI accuracy but also on how much its evidence overlaps with the human's and how the human combines the two." (p. 1). INFERENCE: The paper separates three determinants of team accuracy: the AI's capability, the overlap between the AI's evidence and the human's evidence, and two behavioral parameters of the worker, correlation awareness and trust.

### 3.3 Outline in order

1. SOURCE: Abstract (p. 1). States the question, the two primitives, the phase diagram, the claim that a more capable AI can lower accuracy for a correlation-neglecting worker, the double edge of trust, the identification strategy, and the ChatBench results.
2. SOURCE: 1 Introduction (pp. 1-3). Reviews mixed findings on human-AI teams, introduces correlation neglect, previews the model, the phase diagram, the measurement strategy, the welfare split, the ChatBench results, and the design levers, then positions the paper against related literatures.
3. SOURCE: 2 Model (pp. 3-4). Defines cues, the state, log-likelihood ratios, the overlap coefficient, Lemma 2.1, capabilities, Proposition 2.2, and feasibility constraints.
4. SOURCE: 2.1 The Worker's Decision Rule (pp. 4-5). Defines correlation awareness and AI trust, states Assumption 2.3, Lemma 2.4, and Remark 2.5.
5. SOURCE: 2.2 Two Benchmarks (p. 5). Defines the Bayes-rational and correlation-neglect benchmarks.
6. SOURCE: 3 Analysis (p. 5) and 3.1 Performance Objective (pp. 5-6). Defines accuracy and gives Lemma 3.1 and the welfare optimality of the Bayes-rational rule.
7. SOURCE: 3.2 Phase Diagram (pp. 6-8). States Theorem 3.2, Figure 1, Insights 1-4, Corollary 3.3, Figure 2, and three design implications.
8. SOURCE: 3.3 Welfare Decomposition (pp. 8-9). Defines TWL, CNC, UTC, states Proposition 3.4, and defines GAP.
9. SOURCE: 4 Empirical Evaluation (pp. 9-10). Describes ChatBench, Table 1, parameter estimates, overlap heterogeneity, the simulated trust-calibrated rule, and extensions.
10. SOURCE: Broader impacts and 5 Conclusion (p. 10).
11. SOURCE: References (pp. 11-12).
12. SOURCE: Appendices A-M (pp. 13-30). Trust modeling, alternative objectives, proofs, heterogeneous cues, asymmetric priors, sample construction, identification, capability share, overlap heterogeneity, welfare simulation, departures from theory, reproducibility.
13. SOURCE: NeurIPS Paper Checklist (pp. 31-37). Sixteen items with answers and justifications.

### 3.4 Problems the work tries to solve

SOURCE:
- Why empirical evaluations of human-AI teams disagree (p. 1).
- When a more capable AI can hurt team performance (pp. 1-2).
- How to separate overlap, awareness of overlap, and trust as distinct determinants (pp. 2, 4).
- How to identify the worker's behavioral parameters from data (pp. 2, 24).
- How to split accuracy loss into parts tied to different design levers (pp. 2, 8-9).
- When to withhold, provide, or automate the AI signal (pp. 3, 8).

## 4. Interpretive Reading: Key Terms in the Authors' Own Definitions

| Term | Authors' definition or usage | Page |
| --- | --- | --- |
| cues | QUOTE: "atomic units of evidence about the underlying answer that an agent might or might not access" | 3 |
| overlap coefficient lambda | QUOTE: "the share of the AI's cues the human already holds" | 2 |
| overlap coefficient, formal | QUOTE: "measures redundancy of the AI's evidence from the human's standpoint" | 3 |
| worker | QUOTE: "the human decision-maker who has communicated with AI and has access to" both signals | 4 |
| correlation awareness | QUOTE: "representing how well she accounts for that overlap" | 2 |
| correlation neglect | QUOTE: "at α̂ = 0 she perceives the signals as conditionally independent (correlation neglect)" | 4 |
| AI trust | QUOTE: "The worker applies a multiplicative weight" to the AI signal; "a behavioral discount" | 4 |
| undertrust and overtrust | QUOTE: "β̂ < 1 corresponds to AI undertrust; β̂ > 1 corresponds to overtrust" | 4 |
| capability | QUOTE: "The capability τB measures how informative agent B's evidence is." | 3 |
| domain | QUOTE: "the cue pool {1, . . . , N} as the domain (a property of the question type)" | 4 |
| Bayes-rational (BR) | QUOTE: "The worker perceives overlap correctly and applies no trust discount." | 5 |
| correlation neglect (CN) benchmark | QUOTE: "The worker treats" the two signals "as conditionally independent given Y" | 5 |
| complementarity | QUOTE: "complementarity (HA optimal, i.e., the human-AI team is most accurate)" | 6 |
| impairment | QUOTE: "impairment (H optimal)" | 6 |
| automation | QUOTE: "automation (AI optimal)" | 6 |
| augmentation threshold | The lower boundary tau_aug between impairment and complementarity (Theorem 3.2) | 6 |
| automation threshold | The upper boundary tau_auto between complementarity and automation (Theorem 3.2) | 6 |
| total welfare loss | QUOTE: "TWL is the worker's total welfare loss compared to the BR benchmark" | 8 |
| correlation-neglect cost | QUOTE: "The correlation-neglect cost CNC measures the loss from imperfect correlation awareness when trust is calibrated." | 8 |
| undertrust cost | QUOTE: "The undertrust cost UTC measures the gain from calibrating trust while holding the worker's actual awareness level fixed." | 8 |
| welfare gain GAP | QUOTE: "It is used to measure the benefit of AI assistance relative to human-alone performance." | 9 |
| deployment | QUOTE: "a (worker population, AI system, task) configuration with parameters" | 24 |
| switching rate | QUOTE: "the probability that AI assistance changes the worker's decision relative to her unaided choice" | 14 |
| exploitable and dangerous cases | QUOTE: "exploitable cases where the human is wrong but the AI is right, and dangerous cases where the human is right but the AI is wrong" | 14 |
| Has-Rec sample | Pairs where the AI committed to a definite letter recommendation (2,199 rows) | 23 |
| information-behavior divide | The authors' phrase for the two sides that supply the two design levers | 2-3 |

INFERENCE: The authors' "trust" is a multiplicative weight on the AI signal, not a belief (Remark 2.5, p. 5; Appendix A, p. 13). Later stages should attribute this sense to the authors.

## 5. Formal Register

Transcription note: Each item was checked against the rendered PDF page. TRANSCRIBED VISUALLY means the formula was read from the page image because the text extraction was unreliable.

1. SOURCE: Cue model (p. 3, TRANSCRIBED VISUALLY). X_k | Y = 1 ~ N(mu_1, sigma^2), X_k | Y = 0 ~ N(mu_0, sigma^2), mu_1 != mu_0. Per-cue capability theta := (mu_1-mu_0)^2 / (2 sigma^2).
2. SOURCE: Signals (p. 3, TRANSCRIBED VISUALLY). l_H := sum over k in X_H of LLR(X_k); l_A := sum over k in X_A of LLR(X_k).
3. SOURCE: Overlap coefficient (p. 3, TRANSCRIBED VISUALLY). lambda := n_cap / n_A, in [0, 1]. QUOTE: "Equivalently, λ is the population regression coefficient of ℓH on ℓA given Y." (p. 3).
4. SOURCE: Lemma 2.1, Joint distribution of log-likelihood ratios (p. 3, TRANSCRIBED VISUALLY). Conditional on Y, (l_H, l_A) | Y ~ N((2Y-1)(tau_H, tau_A), Sigma), with Sigma = [[2 tau_H, 2 tau_A lambda], [2 tau_A lambda, 2 tau_A]], where tau_H := theta n_H and tau_A := theta n_A.
5. SOURCE: Standalone accuracy (p. 4, TRANSCRIBED VISUALLY). An agent classifying by the sign of l_B is correct with probability Phi(sqrt(tau_B / 2)).
6. SOURCE: Proposition 2.2, Overlap as a domain property (p. 4). QUOTE: "Fix XH with |XH| = nH." QUOTE: "Suppose the AI's cue access XA is a uniformly random subset of size nA drawn without replacement from {1, . . . , N}." QUOTE: "Then E[λ] = nH/N, regardless of nA." QUOTE: "Overlap is therefore not tunable through AI scale alone." (p. 4).
7. SOURCE: Feasibility constraints (p. 4, TRANSCRIBED VISUALLY). Model-agnostic: tau_A <= tau_H / lambda^2. Cue-pool: tau_A <= tau_H / lambda.
8. SOURCE: Correlation awareness and AI trust (p. 4). QUOTE: "The worker's perceived overlap is α̂ · λ." QUOTE: "At α̂ = 1 she perceives overlap correctly" (p. 4).
9. SOURCE: Assumption 2.3, Worker's behavior (p. 4). QUOTE: "(i) Bayesian updating under perceived overlap." QUOTE: "The worker performs Bayesian updating on" the signals and state "under a belief that perceives overlap as α̂λ and capabilities (τH, τA) at their true values." QUOTE: "(ii) Behavioral trust discount." QUOTE: "After Bayesian updating, the worker scales the AI signal lA by a multiplicative factor β̂ in the posterior log-odds." QUOTE: "with no underlying belief interpretation." (p. 4).
10. SOURCE: Lemma 2.4, Worker's decision weights (p. 5, TRANSCRIBED VISUALLY). l-hat = w_H l_H + w_A l_A, with w_H(alpha-hat) = (tau_H-tau_A alpha-hat lambda) / (tau_H-tau_A alpha-hat^2 lambda^2), and w_A(alpha-hat, beta-hat) = beta-hat times tau_H (1-alpha-hat lambda) / (tau_H-tau_A alpha-hat^2 lambda^2).
11. SOURCE: Remark 2.5, Why beta-hat is a behavioral discount, not a belief (p. 5). QUOTE: "Because any such subjective-capability model leaves the Bayesian weight on" the AI signal "unchanged, rendering trust unidentifiable, we model β̂ as a behavioral discount applied after Bayesian updating" (p. 5).
12. SOURCE: Benchmarks (p. 5, TRANSCRIBED VISUALLY). BR: alpha-hat = 1, beta-hat = 1; w_H^BR = (tau_H-tau_A lambda) / (tau_H-tau_A lambda^2); w_A^BR = tau_H (1-lambda) / (tau_H-tau_A lambda^2). CN: alpha-hat = 0, beta-hat arbitrary; l-hat = l_H + beta-hat l_A. QUOTE: "the CN worker treats AI evidence the same regardless of true redundancy." (p. 5).
13. SOURCE: Lemma 3.1, Accuracy of the worker's decision rule (p. 6, TRANSCRIBED VISUALLY). A_HA = Phi(r_HA), with r_HA = (w_H tau_H + w_A tau_A) / sqrt(2 (w_H^2 tau_H + w_A^2 tau_A + 2 w_H w_A tau_A lambda)).
14. SOURCE: Theorem 3.2, Phase diagram under correlation neglect (p. 6, TRANSCRIBED VISUALLY). Fix alpha-hat = 0, beta-hat > 0, symmetric prior. tau_aug(lambda; beta-hat) := ((beta-hat + 2 lambda-2) / beta-hat) tau_H. tau_auto(lambda; beta-hat) := ((2 beta-hat-1 + sqrt((2 beta-hat-1)^2 + 8 beta-hat lambda)) / (4 beta-hat lambda)) tau_H for lambda > 0, with tau_auto(0; beta-hat) = +infinity if beta-hat >= 1/2 and tau_H / (1-2 beta-hat) otherwise. Low overlap (lambda <= 1-beta-hat/2, when beta-hat < 2): complementarity if tau_A < tau_auto; automation if tau_A >= tau_auto. Moderate overlap (1-beta-hat/2 < lambda < 1): impairment if tau_A < tau_aug; complementarity if tau_aug <= tau_A <= tau_auto; automation if tau_A > tau_auto. High overlap (lambda = 1): both thresholds equal tau_H and complementarity collapses to tau_A = tau_H. tau_aug strictly increasing in lambda on (1-beta-hat/2, 1]; tau_auto strictly decreasing on (0, 1].
15. SOURCE: Corollary 3.3, Comparative statics of phase boundaries in trust (p. 7). QUOTE: "The phase boundaries are strictly increasing in β̂ for λ ∈ (0, 1)" (confirmed visually, because the extraction interleaves the derivatives).
16. SOURCE: Overlap derivative (p. 8, TRANSCRIBED VISUALLY). Team SNR strictly decreasing in lambda at alpha-hat = 0 for any beta-hat > 0.
17. SOURCE: Welfare quantities (p. 8, TRANSCRIBED VISUALLY). TWL(alpha-hat, beta-hat) := A_BR-A(alpha-hat, beta-hat); CNC(alpha-hat) := A_BR-A(alpha-hat, 1); UTC(alpha-hat, beta-hat) := A(alpha-hat, 1)-A(alpha-hat, beta-hat).
18. SOURCE: Proposition 3.4, Welfare decomposition (p. 9). QUOTE: "Within the cue-pool feasible region, for every worker (α̂, β̂) ∈ [0, 1] × R>0, we have TWL(α̂, β̂) = CNC(α̂) + UTC(α̂, β̂)." QUOTE: "The correlation-neglect component is nonnegative: CNC(α̂) ≥ 0." QUOTE: "If β̂ ∈ (0, 1] and τA ≥ τH, the undertrust component is also nonnegative; it vanishes when β̂ = 1." GAP(alpha-hat, beta-hat) := A(alpha-hat, beta-hat)-A_H.
19. SOURCE: Appendix A (p. 13, TRANSCRIBED VISUALLY). Under perceived independence the subjective log-likelihood ratio log(phi(l_A; tau-hat_A, 2 tau-hat_A) / phi(l_A; -tau-hat_A, 2 tau-hat_A)) = l_A, independent of perceived capability.
20. SOURCE: Lemma B.1, Expected log loss (p. 13, TRANSCRIBED VISUALLY). Psi(m, v) := E log(1 + exp(-(m + sqrt(v) Z))); L_log = Psi(m_HA, sigma_HA^2).
21. SOURCE: Lemma B.2, Switching rate (p. 14, TRANSCRIBED VISUALLY). S = Phi(sqrt(tau_H/2)) + Phi(r_HA)-2 Phi_2(sqrt(tau_H/2), r_HA; rho), with rho = (w_H tau_H + w_A tau_A lambda) / sqrt(tau_H (w_H^2 tau_H + w_A^2 tau_A + 2 w_H w_A tau_A lambda)).
22. SOURCE: Exploitable-to-dangerous ratio (pp. 14-15, TRANSCRIBED VISUALLY). rho_HA := lambda sqrt(tau_A / tau_H). QUOTE: "The ratio" of exploitable to dangerous probability "exceeds 1 if and only if" tau_A > tau_H (p. 15).
23. SOURCE: Proposition E.1, Heterogeneous cues (p. 20, TRANSCRIBED VISUALLY). The joint law keeps the form of Lemma 2.1 with lambda := tau_cap / tau_A.
24. SOURCE: Lemma F.1, Accuracy under arbitrary priors (p. 21, TRANSCRIBED VISUALLY). A_HA = pi Phi((m_HA + l_prior)/sigma_HA) + (1-pi) Phi((m_HA-l_prior)/sigma_HA).
25. SOURCE: Proposition F.2, Single-agent dominance under symmetric prior transfer to all priors (p. 21). QUOTE: "Fix α̂ = 0 and any β̂ > 0." Dominance at prior 1/2 carries to every prior in (0, 1).
26. SOURCE: Corollary F.3 (p. 21). QUOTE: "Impairment and automation regions under any prior are supersets of symmetric-prior regions" (title confirmed visually; extraction interleaves fraction glyphs). QUOTE: "These conditions characterize the full impairment and automation regions if and only if π = 1/2." (p. 21).
27. SOURCE: Theorem F.4, Phase diagram under correlation neglect with sufficiently balanced priors (pp. 21-22). Assumes beta-hat != 1/2 and a bound on |l_prior|. QUOTE: "Also, λhigh = 1 if and only if π = 1/2." (p. 22). Figure 3 prints lambda_high = 0.926 at pi = 1/4, 1.000 at pi = 1/2, and 0.968 at pi = 2/3 (p. 22, confirmed visually).
28. SOURCE: Definition H.1, Cross-deployment AI-weight ratio (p. 24, TRANSCRIBED VISUALLY). R_A := w_A^d / w_A^(d').
29. SOURCE: Proposition H.2, Cross-deployment signature (p. 24). QUOTE: "Correlation neglect" gives ratio 1. QUOTE: "Best response" gives a ratio not equal to 1 generically when overlaps differ. QUOTE: "The empirical" ratio "thus separates correlation-neglect workers from best-response workers, and locally identifies an interior" alpha-hat "near correlation neglect." (p. 24).

Count: 18 numbered formal items (Assumption 2.3; Remark 2.5; Lemmas 2.1, 2.4, 3.1, B.1, B.2, F.1; Propositions 2.2, 3.4, E.1, F.2, H.2; Corollaries 3.3, F.3; Theorems 3.2, F.4; Definition H.1), plus the definitional displays for the overlap coefficient, the welfare quantities, and GAP.

### 5.1 Figures

- SOURCE: Figure 1, "Phase diagrams under correlation neglect" (p. 7, confirmed visually). Panels (a) undertrust beta-hat = 0.5, (b) calibrated beta-hat = 1, (c) overtrust beta-hat = 1.5. Vertical-axis ticks where impairment becomes active: 0.75, 0.50, 0.25. At lambda = 0.9, tau_aug shifts from 0.60 to 0.80 to 0.87. At lambda = 0.5, tau_auto shifts from 1.41 to 1.62 to 1.72.
- SOURCE: Figure 2, "Accuracy vs. AI capability" (p. 8, confirmed visually). lambda in {0.3, 0.9, 1.0}, alpha-hat = 0, beta-hat = 1, tau_H = 1. Vertical axis labeled accuracy from 0.6 to 0.95.
- SOURCE: Figure 3, "Phase diagram" (p. 22, confirmed visually). beta-hat = 0.285, priors pi = 1/4, 1/2, 2/3.

### 5.2 Tables

Table 1, Per-deployment summary on the Has-Rec sample (p. 9, confirmed visually):

| Deployment | n | A_H | A_HA | A_AI | GAP | Regime (p) |
| --- | --- | --- | --- | --- | --- | --- |
| GPT-4o | 1,160 | 0.600 | 0.851 | 0.884 | +0.251 | Automation (p = 0.002) |
| Llama-3.1-8b | 1,039 | 0.625 | 0.795 | 0.787 | +0.170 | Boundary (p = 0.55) |
| Pooled | 2,199 | 0.612 | 0.824 | none printed | +0.213 | none printed |

Table 2, Accuracy gains from the logistic answer-selection policy, in percentage points (p. 29, confirmed visually):

| Deployment | Gain on disagreements | Full-sample contribution |
| --- | --- | --- |
| GPT-4o | +5.9 | +2.6 |
| Llama-3.1-8b | -3.4 | -1.4 |
| Pooled | +1.4 | +0.6 |

Unnumbered sample-size summary (p. 24, confirmed visually): workers in raw study 643; matched answer-first pairs 2,884; Has-Rec pairs 2,199 (GPT-4o 1,160, Llama-3.1-8b 1,039); unique workers 315; unique questions 389.

Unnumbered subject overlap table (p. 28, confirmed visually):

| Subject | n (Has-Rec) | GPT-4o lambda-hat | Llama lambda-hat | Pooled lambda-hat |
| --- | --- | --- | --- | --- |
| Math | 1,388 | +0.19 | +0.25 | +0.20 |
| Physics | 497 | +0.04 | +0.07 | +0.04 |
| Moral | 314 | 0.00 | 0.00 | 0.00 |
| Pooled | 2,199 | +0.07 | +0.13 | +0.08 |

## 6. Register of Empirical Results

All values checked against the rendered PDF pages 9, 10, 23, 24, 26, 27, 28, 29.

| Id | Result | Value as printed | Page |
| --- | --- | --- | --- |
| E1 | Pooled accuracy, human alone to team | A_H = 0.612 to A_HA = 0.824; GAP = +0.213, 95% CI [0.191, 0.235], never negative in 1,000 bootstrap samples | 9 |
| E2 | GPT-4o regime | A_AI = 0.884 > A_HA = 0.851, p = 0.002, automation | 9 |
| E3 | Llama-3.1-8b regime | A_HA = 0.795 and A_AI = 0.787, p = 0.55, boundary | 9 |
| E4 | Cross-deployment GAP gap | +0.081, approximately 93% explained by capability composition, 95% CI [68%, 148%] | 9 |
| E5 | Behavioral homogeneity | chi^2(4) = 0.96, p = 0.92 | 9, 27, 30 |
| E6 | Trust, Approach 1 | beta-hat = 0.285, 95% CI [0.246, 0.322] | 9, 26 |
| E7 | Trust, Approach 2 | beta-hat = 0.254 | 9, 26 |
| E8 | Strict correlation neglect rejected | residual sum of squares jumps 141-fold when alpha-hat = 0 is forced; direct lambda-hat positive in 100% of bootstrap samples | 9, 26 |
| E9 | Overlap across AIs | lambda-hat_Llama = 0.127 exceeds lambda-hat_GPT = 0.071 by +0.056, 95% CI [0.015, 0.097], p about 0.009 | 10, 26, 27 |
| E10 | Overlap across subjects | math about 0.20, physics about 0.04, moral reasoning about 0 | 10, 28 |
| E11 | Trust calibration, GPT-4o | follows AI on about 92% of disagreements versus workers' 70%; accuracy from 0.851 to 0.877, against AI-alone 0.884 | 10, 29 |
| E12 | Trust calibration, Llama-3.1-8b | simulated rule does worse, -1.4 percentage points | 10, 29 |
| E13 | Sample construction | 5,871 logs; 10,450 user-answer rows; 792 AI-accuracy records; 2,894 matched pairs; 10 rows dropped; 2,884; No-Rec 685 | 23 |
| E14 | Confidence calibration | p_H = 0.287, 0.569, 0.787 for not, somewhat, very confident | 23 |
| E15 | Saturation | about 62% of Has-Rec rows have p_A in {0, 1}; l_A clipped to plus or minus 5.293 | 24, 29 |
| E16 | Approach 1 minimizer | alpha-hat = 0.315, beta-hat = 0.285, lambda-hat_GPT = 0.478, lambda-hat_Llama = 0.365, SSR = 5.5 x 10^-3; tau-hat_H per deployment 0.374 and 0.411 | 26 |
| E17 | Approach 2 overlap intervals | lambda-hat_GPT = 0.071 in [0.041, 0.100]; lambda-hat_Llama = 0.127 in [0.100, 0.154] | 26 |
| E18 | Awareness discrepancy | Approach 1 alpha-hat = 0.315; Approach 2 alpha-hat = 1 at the upper bound | 26 |
| E19 | Likelihood-ratio test on |l_A| | chi^2(1) = 3.93, p = 0.048 | 26 |
| E20 | Clipping sensitivity | epsilon in {0.001, 0.005, 0.01, 0.02} shifts beta-hat across [0.22, 0.37] | 27 |
| E21 | Worker-cluster bootstrap | beta-hat in [0.241, 0.332] | 27 |
| E22 | McNemar counts | GPT (51, 89); Llama (74, 66) | 27 |
| E23 | Capability share | 92.6%; bootstrap median 93.2%; 95% CI [68%, 148%] | 27 |
| E24 | Overlap difference resamples | 99.7% of 1,000 resamples have lambda-hat_Llama > lambda-hat_GPT | 27 |
| E25 | Closed-form versus empirical AI accuracy | tau-hat_A_Llama = 1.64 gives 0.82 versus 0.787; tau-hat_A_GPT = 2.02 gives 0.84 versus 0.884 | 29 |
| E26 | Reproducibility | bootstrap counts 1,000 direct, 200 structural, 500 welfare; about 4 minutes on a single CPU core | 30 |

INFERENCE: Stage 1 arithmetic checks. 0.824-0.612 = 0.212, printed as +0.213 (p. 9), a rounding difference. 0.251-0.170 = 0.081, matching the printed gap. 1,160 + 1,039 = 2,199. 2,199 + 685 = 2,884. 2,894-10 = 2,884. 1,388 + 497 + 314 = 2,199. 0.127-0.071 = 0.056. 0.877-0.851 = 0.026.

## 7. Argument Structure

INFERENCE, reconstructed from the text without evaluation:
- Premise 1: Human-AI team outcomes vary across studies, and a more capable AI can hurt (p. 1).
- Premise 2: Each agent's evidence is a set of cues; the overlap coefficient lambda measures redundancy of the AI's evidence (pp. 2-3).
- Premise 3: The worker combines the signals with correlation awareness alpha-hat and trust beta-hat, giving a linear rule (pp. 4-5).
- Step 1: Under the Bayes-rational benchmark the team is at least as accurate as either source alone (p. 2). QUOTE: "The impairment and automation outcomes seen in the literature, outside that case, must then come from the worker's behavior rather than from the information structure." (p. 2).
- Step 2: Under correlation neglect, Theorem 3.2 partitions the (tau_A, lambda) space into impairment, complementarity, and automation (p. 6).
- Step 3: Trust moves both boundaries in the same direction, so undertrust can protect against redundant AI but brings automation sooner (pp. 7-8).
- Step 4: The loss against the Bayes-rational benchmark splits exactly into CNC and UTC (pp. 8-9).
- Step 5: Cross-deployment variation in overlap identifies the parameters, sharply for beta-hat and weakly for alpha-hat (pp. 2, 24-26).
- Step 6: On ChatBench, workers undertrust, GPT-4o is in automation, Llama-3.1-8b is at the boundary, and trust calibration helps only the stronger AI (pp. 9-10).
- Conclusion: Two design levers, calibrating trust on the human side and reducing overlap on the AI side, plus a disclosure rule of withhold, assist, or automate (pp. 3, 8).

## 8. Claim Table

| Id | Claim | Verbatim quotation | Page | Evidence | Warrant | Qualifier | Solved or unsolved |
| --- | --- | --- | --- | --- | --- | --- | --- |
| C1 | Assistance depends on overlap and combination, not accuracy alone | "We argue that whether assistance helps turns not on the AI's accuracy alone, but also on how much its evidence overlaps the human's and on how the human combines it with her own." | 1 | Literature of mixed findings | Model and ChatBench | none stated | treated as supported |
| C2 | Correlation neglect can make the team less accurate than the worker alone | "the team can end up less accurate than the worker alone" | 1 | Theorem 3.2 impairment region | Double counting of shared evidence | when overlap is treated as independence | treated as shown in theory |
| C3 | A more capable AI can lower accuracy | "a more capable AI can make the team less accurate" | 2 | Theorem 3.2, Figure 2b | More evidence to double-count | "When overlap is high" | treated as shown in theory |
| C4 | Undertrust is not simply an error | "undertrust is not simply an error to be corrected" | 2 | Corollary 3.3 | Trust moves both boundaries | under correlation neglect | treated as shown |
| C5 | The accuracy-maximizing trust depends on deployment | "the trust level that maximizes team accuracy is not always β̂ = 1 but depends on the deployment parameters" | 2 | Corollary 3.3, Section 4 simulation | Opposing boundary effects | deployment parameters | treated as shown |
| C6 | Overlap is a domain property in expectation | "Overlap is therefore not tunable through AI scale alone." | 4 | Proposition 2.2 | Uniform sampling | "in expectation under uniform random sampling" | treated as shown |
| C7 | Different AI systems can have different realized overlap | "can yield different realized λ even within the same domain" | 4 | Cross-AI estimates in Section 4 | Different sampling distributions | none | treated as consistent with data |
| C8 | Trust is behavioral, not a belief | "we model" beta-hat "as a behavioral discount applied after Bayesian updating" | 5 | Appendix A | Subjective capability leaves the AI weight unchanged | for this classification model | treated as justified |
| C9 | Results need only the joint Gaussian law | "Our results depend only on the joint-Gaussian structure of Lemma 2.1" | 5 | Appendix E | Cue pool is one construction | not a requirement | treated as shown |
| C10 | Linear rule is a simplification | "is a substantial simplification adopted for conceptual clarity" | 5 | Footnote 3 | none | future work | left open |
| C11 | Bayes-rational rule is welfare optimal | "giving maximum SNR" and optimal accuracy | 6 | Lemma 3.1 | Linear direction maximizing SNR | symmetric prior | treated as shown |
| C12 | Weak AI can hurt a neglect worker | "A weak AI can hurt a worker who neglects correlation." | 6 | Theorem 3.2 | Double-counting penalty | overlap above 1-beta-hat/2 | treated as shown |
| C13 | Automation is inevitable as capability grows | "Automation is inevitable as AI capability grows." | 7 | Finite tau_auto for lambda > 0 | Behavioral misspecification | under correlation neglect | treated as shown |
| C14 | Inevitable automation is behavioral | "inevitable automation is a signature of behavioral misspecification, not of the underlying information structure" | 7 | Contrast with BR case | BR team weakly outperforms either | under correlation neglect | treated as shown |
| C15 | Complementarity narrows as overlap grows | "The complementarity region narrows as overlap grows." | 7 | Monotonicity of thresholds | Both ends move inward | fixed beta-hat > 0 | treated as shown |
| C16 | Trust is double edged | "Trust is a double-edged lever under correlation neglect." | 7 | Corollary 3.3 | Opposing effects at the two boundaries | under correlation neglect | treated as shown |
| C17 | Non-monotonicity is the signature of neglect | "The non-monotonicity is the signature of correlation neglect" | 8 | Figure 2b | Weak AI hurts, moderate helps, strong dominates | calibrated trust | treated as shown |
| C18 | Reduce overlap rather than only raise capability | "training AI to predict what humans miss rather than what they already know" | 8 | SNR decreasing in lambda | Team SNR falls with overlap | correlation neglect | design implication |
| C19 | Disclosure rule | "the optimal disclosure rule is to withhold ℓA when τA < τaug" | 8 | Theorem 3.2 | Welfare-optimal regime | correlation neglect | design implication |
| C20 | Undertrust can improve welfare in impairment | "behavioral interventions encouraging undertrust" can improve welfare | 8 | Corollary 3.3 | Dampens double-counting cost | "in the impairment region" | design implication |
| C21 | Welfare split is exact | "we have TWL" equal to "CNC" plus "UTC" | 9 | Proposition 3.4 | Adding and subtracting A(alpha-hat, 1) | cue-pool feasible region | treated as shown |
| C22 | AI assistance raises accuracy | "AI assistance raises accuracy by 21 percentage points" | 2 | GAP = +0.213 | Bootstrap CI | ChatBench Has-Rec sample | treated as shown |
| C23 | GPT-4o is in automation | "GPT is firmly in the framework's automation regime" | 9 | Table 1, p = 0.002 | Paired comparison | this sample | treated as shown |
| C24 | Llama is at the boundary | "placing Llama at the boundary between complementarity and automation" | 9 | Table 1, p = 0.55 | Paired comparison | this sample | treated as shown |
| C25 | Capability drives regime differences | "it is the difference in AI capability between the two deployments that shifts the deployment from one regime to the other" | 2 | Capability share about 93%, LR test | Behavior approximately invariant | cross-deployment | treated as validated |
| C26 | Workers undertrust | "Workers substantially undertrust the AI; strict correlation neglect is rejected." | 9 | beta-hat = 0.285 | Inversion of Lemma 2.4 | weak identification of alpha-hat | treated as shown |
| C27 | Awareness is weakly identified | "awareness α̂ is only weakly identified because the overlap coefficient in our experiment is relatively small" | 2 | Discrepancy 0.315 versus 1 | Small overlap | this experiment | partly open |
| C28 | Overlap differs across AIs | "The smaller model's evidence overlaps more with what humans access; GPT brings more genuinely novel information." | 10 | lambda-hat difference +0.056 | Direct covariance estimate | proxy signal | treated as shown |
| C29 | Cross-AI heterogeneity exceeds the uniform model | "the cross-AI heterogeneity indicates that real AIs' training data is more complicated" | 10 | Proposition 2.2 versus data | Different sampling distributions | none | treated as observed |
| C30 | Calibration pays more for strong AI | "trust calibration pays off more where the AI is strong" | 10 | Table 2 | Simulated rule | coarse signals | treated as shown |
| C31 | Llama loss is informational | "The reason is informational rather than behavioral" | 10 | Appendix K | Worker reads the AI's answer | weaker AI | offered as explanation |
| C32 | Granularity matters | "the granularity of information the worker receives is equally important" | 10 | Appendix K | Coarse predictors | none | design implication |
| C33 | Framework extends beyond ChatBench | "can be applied to other domains such as medicine, law, or programming" | 10 | Required observables listed | Same moments identify parameters | needs validation | open |
| C34 | Risks of stylized model | "need not transfer to high-stakes domains such as medicine or hiring" | 10 | Broader impacts | Crowdsourced setting | modeling-informed starting point | open |
| C35 | Asymmetric priors preserve impairment and automation | "the qualitative structure that AI can impair the human or make automation optimal survives at every prior" | 20 | Proposition F.2, Corollary F.3 | SNR-ray projection | alpha-hat = 0 | treated as shown |
| C36 | Complementarity pinches off under asymmetric priors | "complementarity pinches off at λhigh < 1 rather than at λ = 1" | 22 | Theorem F.4, Figure 3 | Sufficiently balanced priors | prior not 1/2 | treated as shown |
| C37 | Identification uses the same worker population | "if the same worker population is observed paired with two AI systems that differ in their overlap" | 24 | Proposition H.2 | BR weight depends on lambda | within a domain | theoretical |
| C38 | Design is between subjects | "ChatBench randomizes each worker to exactly one AI, so the GPT-4o and Llama-3.1-8b samples are disjoint worker pools." | 30 | Appendix L | Random assignment | none | acknowledged departure |
| C39 | Awareness discrepancy reflects weak identification | "small differences in how" the human signal "is constructed propagate through the nonlinear inversion to large differences" | 26 | Two approaches | Nonlinear inversion | none | interpreted by authors |
| C40 | Overlap estimates are directional | "not as precise structural estimates" | 28 | Population-level proxy | Per-question signal | none | limited |
| C41 | Checklist claims match | "which are delivered respectively in Theorem 3.2, Proposition H.2, and Proposition 3.4" | 31 | Checklist item 1 | none | none | authors' statement |
| C42 | Code pending | "the code will be released publicly with the camera-ready version" | 33 | Checklist item 5 | none | none | open |

## 9. Full Reference List with Verification Status

SOURCE: 21 entries on pp. 11-12. Verification used Crossref, arXiv, PMLR, and the NeurIPS proceedings pages.

| # | Entry as printed (short) | Page | Status | Identifier and notes |
| --- | --- | --- | --- | --- |
| R1 | Agarwal, Moehring, Rajpurkar, and Salz (2023). Combining human expertise with artificial intelligence: Experimental evidence from radiology. NBER Working Paper 31422. | 11 | VERIFIED | DOI 10.3386/w31422, Crossref; authors and year match |
| R2 | Agarwal, Moehring, and Wolitzky (2025). Designing human-ai collaboration: A sufficient-statistic approach. NBER. | 11 | VERIFIED | DOI 10.3386/w33949, Crossref; authors and year match |
| R3 | Alur, Laine, Li, Raghavan, Shah, and Shung (2023). Auditing for human expertise. NeurIPS 37. | 11 | VERIFIED | DOI 10.52202/075280-3477; Crossref container reads Advances in Neural Information Processing Systems 36, pages 79439-79468. Volume number differs from print. |
| R4 | Alur, Raghavan, and Shah (2024). Human expertise in algorithmic prediction. NeurIPS 38. | 11 | VERIFIED | DOI 10.52202/079017-4384; Crossref container reads Advances in Neural Information Processing Systems 37, pages 138088-138129. Volume number differs from print. |
| R5 | Bansal, Nushi, Kamar, Weld, Lasecki, and Horvitz (2019). Updates in human-AI teams. AAAI 33, 2429-2437. | 11 | VERIFIED | DOI 10.1609/aaai.v33i01.33012429 |
| R6 | Bansal, Wu, Zhou, Fok, Nushi, Kamar, Ribeiro, and Weld (2021). Does the whole exceed its parts? CHI. | 11 | VERIFIED | DOI 10.1145/3411764.3445717 |
| R7 | Bucinca, Malaya, and Gajos (2021). To trust or to think. PACM HCI 5(CSCW1), 1-21. | 11 | VERIFIED | DOI 10.1145/3449287; Crossref records the title in title case, while the paper prints it in sentence case |
| R8 | Chang, Anderson, and Hofman (2025). Chatbench: From static benchmarks to human-ai evaluation. ACL, 26009-26038. | 11 | VERIFIED | DOI 10.18653/v1/2025.acl-long.1262 |
| R9 | Donahue, Chouldechova, and Kenthapadi (2022). Human-algorithm collaboration. FAccT, 1639-1656. | 11 | VERIFIED | DOI 10.1145/3531146.3533221 |
| R10 | Enke and Zimmermann (2019). Correlation neglect in belief formation. Review of Economic Studies 86(1), 313-332. | 11 | VERIFIED | DOI 10.1093/restud/rdx081; volume, issue, and pages confirmed through the RePEc record |
| R11 | Eyster and Weizsacker (2010). Correlation neglect in financial decision-making. | 11 | VERIFIED | DIW Berlin Discussion Paper No. 1104, written December 25, 2010; SSRN DOI 10.2139/ssrn.1735339 (SSRN posting 2011) |
| R12 | Guo, Wu, Hartline, and Hullman (2024). A decision theoretic framework for measuring ai reliance. FAccT, 221-236. | 11 | VERIFIED | DOI 10.1145/3630106.3658901 |
| R13 | Hendrycks, Burns, Basart, Zou, Mazeika, Song, and Steinhardt (2020). Measuring massive multitask language understanding. arXiv:2009.03300. | 11 | VERIFIED | arXiv:2009.03300; arXiv comment notes ICLR 2021 |
| R14 | Madras, Pitassi, and Zemel (2018). Predict responsibly. NeurIPS 32. | 11 | VERIFIED | arXiv:1711.06664 (accepted at NeurIPS 2018); NeurIPS 2018 proceedings page |
| R15 | Mozannar and Sontag (2020). Consistent estimators for learning to defer to an expert. ICML, PMLR 119, 7076-7087. | 11 | VERIFIED | PMLR v119 mozannar20b, pages 7076-7087; arXiv:2006.01862 |
| R16 | Peng, Garg, and Kleinberg (2025). A no free lunch theorem for human-ai collaboration. AAAI 39, 14369-14376. | 11 | VERIFIED | DOI 10.1609/aaai.v39i13.33574 |
| R17 | Steyvers, Tejeda, Kerrigan, and Smyth (2022). Bayesian modeling of human-ai complementarity. PNAS 119(11), e2111547119. | 12 | VERIFIED | DOI 10.1073/pnas.2111547119 |
| R18 | Tschandl et al. (2020). Human-computer collaboration for skin cancer recognition. Nature Medicine 26(8), 1229-1234. | 12 | VERIFIED | DOI 10.1038/s41591-020-0942-0 |
| R19 | Vaccaro, Almaatouq, and Malone (2024). When combinations of humans and AI are useful. Nature Human Behaviour 8(12), 2293-2303. | 12 | VERIFIED | DOI 10.1038/s41562-024-02024-1 |
| R20 | Verma, Barrejon, and Nalisnick (2023). Learning to defer to multiple experts. AISTATS, PMLR 206, 11415-11434. | 12 | VERIFIED | PMLR v206 verma23a, pages 11415-11434 |
| R21 | Wilder, Horvitz, and Kamar (2020). Learning to complement humans. IJCAI, 1526-1533. | 12 | VERIFIED | DOI 10.24963/ijcai.2020/212 |

Count: 21 of 21 VERIFIED, 0 UNVERIFIED. Two volume-number differences (R3, R4) are recorded as printed slips.

## 10. Scope Flags

- S1. SOURCE: The model is binary classification with a linear decision rule; footnote 3 calls the rule "a substantial simplification adopted for conceptual clarity" (p. 5).
- S2. SOURCE: The main text assumes a symmetric prior (p. 3, footnote 1); Appendix F extends to asymmetric priors.
- S3. SOURCE: The phase diagram is stated at strict correlation neglect, alpha-hat = 0 (p. 6), while the data reject alpha-hat = 0 (p. 9).
- S4. SOURCE: The cue-pool generative story is "not required for the identification or welfare results" (p. 30).
- S5. SOURCE: ChatBench is a four-way multiple-choice task reduced to binary (p. 29).
- S6. SOURCE: The empirical base rate is 0.612, not 0.5 (p. 29).
- S7. SOURCE: About 62% of rows saturate the AI signal, so it is "a coarse three-level indicator" (p. 24).
- S8. SOURCE: The human signal from confidence takes only 3 values; the per-question proxy takes 94 (p. 24).
- S9. SOURCE: Awareness alpha-hat is weakly identified and differs across approaches (p. 26).
- S10. SOURCE: Overlap estimates rest on a population-level proxy (p. 28).
- S11. SOURCE: The trust-calibration result is a simulation, not an intervention (pp. 10, 28).
- S12. SOURCE: The simulated rule sees only two coarse signals (p. 10).
- S13. SOURCE: The design is between subjects (p. 30).
- S14. SOURCE: One benchmark, ChatBench with MMLU questions (p. 9).
- S15. SOURCE: Code is promised for the camera-ready version (pp. 30, 33).
- S16. SOURCE: The NeurIPS footer and camera-ready wording contrast with preprint status on arXiv (pp. 1, 30).
- S17. SOURCE: Checklist items 9 and 13 answer Yes or N/A with empty justifications (pp. 34, 36).
- S18. SOURCE: Checklist items 14 and 15 are N/A because the data come from the public ChatBench study (pp. 36-37).
- S19. SOURCE: The authors warn that prescriptions "need not transfer to high-stakes domains" (p. 10).
- S20. INFERENCE: The paper models one human and one AI recommendation. Whether this is a dyadic or triadic arrangement in algorithmacy's sense is left to Stage 3.

## 11. Tensions, Passages to Test, and Printed Slips

### 11.1 Tensions and passages to test

- T1. Identification wording. QUOTE: "Empirically, we identify the two model parameters by pairing the same workers with different AIs" (p. 1). QUOTE: "pairing the same workers with different AIs" (p. 2). QUOTE: "the same workers paired with GPT-4o on d and Llama on d′" (p. 24). Against these: QUOTE: "Each worker is randomly assigned to one of two AI assistants (GPT-4o or Llama-3.1-8b)" (p. 9). QUOTE: "ChatBench randomizes each worker to exactly one AI, so the GPT-4o and Llama-3.1-8b samples are disjoint worker pools." (p. 30). Recorded, not resolved.
- T2. Awareness estimates. Approach 1 gives alpha-hat = 0.315 and Approach 2 gives alpha-hat = 1 (p. 26), while the abstract frames awareness as a primitive (p. 1).
- T3. Overlap ordering. Approach 1 gives lambda-hat_GPT = 0.478 and lambda-hat_Llama = 0.365 (p. 26); Approach 2 gives 0.071 and 0.127 (p. 26). The authors note the approaches "differ in their relative ordering across the two AIs" (p. 26).
- T4. Theory at strict neglect versus data rejecting it. Theorem 3.2 fixes alpha-hat = 0 (p. 6); "Strict correlation neglect" is rejected (p. 9).
- T5. Trust calibration and the impairment region. QUOTE: "the conventional calibration target β̂ = 1 is not welfare-optimal there" (p. 8). QUOTE: "trust should be set to the deployment's accuracy-maximizing level, not reflexively to β̂ = 1, since some undertrust is protective in the impairment region" (p. 2). Against: "trust calibration pays off more where the AI is strong" (p. 10).
- T6. Closed-form accuracy versus empirical accuracy. The formula gives 0.82 versus 0.787 and 0.84 versus 0.884 (p. 29).
- T7. Information format. The model assumes AI communication "is informationally equivalent to ℓA" (p. 4); Appendix K says workers read "the AI's actual answer" (p. 29).
- T8. Venue status. NeurIPS 2026 footer (p. 1) and preprint listing on arXiv.

### 11.2 Printed slips and notation points

- P1. SOURCE: p. 8 prints "behavioral primitives" alpha-hat "and" beta without a hat on beta (confirmed visually).
- P2. SOURCE: Footnote 5 reads "When λ = 0, τauto(0; β̂) := +∞ if β̂ > 1/2, and is finite if β̂ < 1/2." (p. 22, confirmed visually); Theorem 3.2 prints "with τauto(0; β̂) = +∞ if β̂ ≥ 1/2 and τH/(1 − 2β̂) otherwise" (p. 6, confirmed visually).
- P3. SOURCE: The low-overlap bullet of Theorem F.4 says "when β̂ < 2" (p. 22).
- P4. SOURCE: R3 and R4 print NeurIPS volumes 37 and 38; Crossref records 36 and 37.
- P5. SOURCE: p. 29 prints "omits these response-specific information".
- P6. SOURCE: p. 30 prints "does not rule out them in any specific sample".
- P7. SOURCE: p. 18 text extraction was garbled at the high-overlap substitution; the rendered page shows the algebra intact.
- P8. SOURCE: The reading-order text swaps the Amin and Bennouna blocks (known issue 2).

## 12. Algorithmacy Leads (Page Pins Only; No Stage 3 Analysis)

Roger's December 19, 2026 definitions, used exactly: oracy is navigating an ostensive, parochial, directly dyadic environment; literacy is navigating a symbolic, representational, moderated dyadic environment; algorithmacy is navigating an opaque, cooptive, irreducible (fully mediated) triadic environment. Algorithmacy is not legibility.

- L1. The worker receives an AI recommendation assumed informationally equivalent to its signal (p. 4). Pin for the question of mediation.
- L2. Overlap as redundancy of the AI's evidence (pp. 2-3).
- L3. Correlation neglect as double counting shared evidence (pp. 1, 7).
- L4. Trust as a behavioral discount (pp. 4-5, 13).
- L5. Impairment region (pp. 6-7).
- L6. Automation region and the disclosure rule (pp. 7-8).
- L7. Undertrust as protective (pp. 2, 8).
- L8. Overlap heterogeneity across AIs and subjects (pp. 10, 28).
- L9. Granularity of information (pp. 10, 29).
- L10. Between-subjects design (p. 30).
- L11. Broader impacts on automation recommendations (p. 10).

## 13. Lab Context (rogerSuperBuilderAlpha/algorithmacy-lab)

LAB: Read through the GitHub connector at contrib 1e41b0c3669844f88dad537db72a54a21f74d71d. Not cloned. dissertation/ not touched. All connections are leads, not verdicts.

| Path | What was read |
| --- | --- |
| MAP.md | Entry index |
| llms.txt | Lab brief; triadic versus dyadic verdicts |
| OVERVIEW.md | Orientation; triadic and dyadic definitions |
| CLAUDE.md | House style and dissertation spine |
| org_frontier/essays/literacy_or_algorithmacy.md | Literacy versus algorithmacy framing |
| org_frontier/essays/studying_algorithmacy.md | Method; surface features underdetermine structure |
| org_frontier/essays/committed_determination_synthesis.md | Committed determination |
| org_frontier/essays/mediated_or_irreducible.md | When a mediator is constitutive |
| org_frontier/STRUCTURAL_FINDINGS.md | Eight structural findings |
| foundations/human_calibration_and_automation_bias/README.md | Wave 160 reliance regimes |
| foundations/human_calibration_and_automation_bias/FINDINGS.md | Wave 160 results |
| foundations/ai_explanation_rationalization_and_human_trust_in_triads/FINDINGS.md | Wave 207 explanation and trust |
| foundations/explainability_disclosures_and_legibility_illusion_in_triads/README.md | Legibility is not algorithmacy |
| foundations/asymmetric_cooption_phase_diagram/README.md | Cooption phase diagram |
| foundations/intent_specification_and_idempotent_integration_in_triads/README.md | Core competencies |
| foundations/dual_ai_competition_and_model_switching/README.md | Two AI systems |
| foundations/dual_ai_competition_and_model_switching/FINDINGS.md | Two AI systems results |
| org_frontier/studies/correlated_errors_n4/FINDINGS.md | Shared errors and Phi |
| org_frontier/studies/clinical_ai_diagnostic_triad_n4/FINDINGS.md | Clinical AI diagnostic triad |
| org_frontier/cognition/README.md | Cognition bridge |
| org_frontier/research/cognition/REVIEW.md | Cognition literature review |
| org_frontier/research/cognition/literature/cards/dietvorst2018overcoming.md | Algorithm aversion card |
| org_frontier/thinkers/simmel/exegesis.md | Triad and the third |
| org_frontier/reviews/collective_intelligence_substrates/FINDINGS.md | Collective intelligence review |
| submissions/organizing-intelligence-review/06_FINAL.md | Prior review citing human-AI combination evidence |

LAB: Directory listings consulted: org_frontier, org_frontier/essays, org_frontier/thinkers, org_frontier/reviews, org_frontier/studies, foundations, submissions, submissions/debate_series, org_frontier/research/cognition/literature/cards. submissions/campagner-complementarity-review/06_FINAL.md returned not found on contrib.

### 13.1 Leads

- LAB: foundations/human_calibration_and_automation_bias models reliance regimes in a triad; a lead for the authors' trust parameter.
- LAB: org_frontier/studies/correlated_errors_n4 studies shared errors across parties; a lead for correlated evidence.
- LAB: foundations/explainability_disclosures_and_legibility_illusion_in_triads bears on the rule that algorithmacy is not legibility, relevant to the paper's disclosure rule (p. 8).
- LAB: The dietvorst2018overcoming card concerns algorithm aversion; a lead for undertrust.
- LAB: submissions/organizing-intelligence-review/06_FINAL.md cites evidence on human-AI combinations performing worse; a lead only.

## 14. Standing Theory Files

SOURCE: Stark and Vanden Broeck (2024) describe a Mobius topology, credited in the text to Watkins and Stark (2018), and treat cooptation as a basic operation. Reyna and Brainerd (2023) treat numeracy as more than mathematical skill. Peters et al. (2006), ABSTRACT ONLY, report that highly numerate individuals retrieve numerical principles and are less susceptible to framing. These ground Roger's definitions; no evaluation is made here.

## 15. Verification Notes

- SOURCE: Quotations were checked by script; the counts are reported in HANDOFF_01.md.
- SOURCE: No consciousness or mind claims about AI are made. The authors' terms trust, awareness, and neglect are attributed to the authors.
