# Stage 3 Algorithmacy Analysis: Guo, Wu, Hartline, and Hullman (2024)

- Project: guo-ai-reliance-review
- Mode: book-review
- Effort: full
- Date: December 31, 2026 (America/New_York)
- Primary source quoted: Guo, Z., Wu, Y., Hartline, J., and Hullman, J. (2024), A Decision Theoretic Framework for Measuring AI Reliance, arXiv:2401.15356v5 (27 pages; printed pages equal PDF pages; first submitted January 27, 2024; v5 posted September 25, 2025 UTC)
- Published conference record: ACM FAccT 2024, pp. 221 to 236, DOI 10.1145/3630106.3658901 (verified via Crossref and the 17-page official conference website PDF facct24-16.pdf; ACM Digital Library typeset PDF returned HTTP 403)
- Lab pin: rogerSuperBuilderAlpha/algorithmacy-lab at contrib commit 1e41b0c3669844f88dad537db72a54a21f74d71d (read through the GitHub connector; not cloned; dissertation/ untouched; AI-drafted memos and unmerged PRs excluded)

## 1. Definitions Used

SOURCE. Roger Hunt's December 19, 2026 definitions govern this review (/workspace/academia-research-pipeline/ARCHITECTURE.md, lines 423 to 429). Each line appears verbatim below.

QUOTE. "Oracy is navigating an ostensive, parochial, directly dyadic environment. Its competencies are speaking and hearing, its interpretive move is sensemaking, and its record of thought is memory." (/workspace/academia-research-pipeline/ARCHITECTURE.md, line 423)

QUOTE. "Literacy is navigating a symbolic, representational, moderated dyadic environment. Its competencies are reading and writing, its interpretive move is deconstruction, and its record of thought is text." (/workspace/academia-research-pipeline/ARCHITECTURE.md, line 424)

QUOTE. "Algorithmacy is navigating an opaque, cooptive, irreducible (fully mediated) triadic environment. Its competencies are intent specification and idempotent interpretation, its analytic stance is governance tracking, and its record of thought is the platform." (/workspace/academia-research-pipeline/ARCHITECTURE.md, line 425)

QUOTE. "The three modes run across three parallel conditions: phenomenological, cognitive, and coordinative." (/workspace/academia-research-pipeline/ARCHITECTURE.md, line 426)

QUOTE. "Earlier modes are not lost or stacked. They refactor. The move from literacy to algorithmacy follows the numeracy model (Peters et al., 2006; Reyna and Brainerd, 2023), not Ong's media theory." (/workspace/academia-research-pipeline/ARCHITECTURE.md, line 427)

QUOTE. "Platform coordination has a Möbius form (Stark and Vanden Broeck, 2024), and cooptation is its basic coordinative operation." (/workspace/academia-research-pipeline/ARCHITECTURE.md, line 428)

QUOTE. "Algorithmacy is not legibility. More transparency, explanation, or clarity does not solve an opaque, cooptive, triadic problem." (/workspace/academia-research-pipeline/ARCHITECTURE.md, line 429)

SOURCE. The three parallel conditions are phenomenological, cognitive, and coordinative (/workspace/academia-research-pipeline/ARCHITECTURE.md, line 426). Any one-to-one mapping from the three environmental adjectives in lines 423 to 425 onto those three conditions remains unconfirmed in this review.

SOURCE. Stark and Vanden Broeck (2024, p. 16) credit the phrase Möbius-like topology with no inside or outside to Stark and Pais (2020) and Watkins and Stark (2018). Watkins and Stark (2018, p. 65) define the Möbius organizational form as an alternative to make, buy, or cooperate in which firms co-opt resources without formal or informal alliances. Stark and Pais (2020, pp. 48 to 49) describe platform algorithmic management as a triangular geometry in which platform owners co-opt providers and users while deflecting accountability across cybernetic feedback loops. The phrase coordinative co-optation does not appear in Stark and Vanden Broeck (2024) and is never attributed to them.

PROPOSAL. Roger Hunt proposes refining cooptation beyond its standard organizational sense into four modalities: threat, blackmail, inspiration, and reason. This four-mode taxonomy is Roger Hunt's proposal building on Stark rather than an established literature claim, and each modality is tested conditionally below.

## 2. Lab Grounding and Scope

LAB. All computational grounding comes from rogerSuperBuilderAlpha/algorithmacy-lab at contrib commit 1e41b0c3669844f88dad537db72a54a21f74d71d, read via the GitHub connector without cloning and without accessing dissertation/. AI-drafted memos and unmerged pull requests are excluded. Per CLAUDE.md, the dissertation spine makes an affirmative case for algorithmacy and for integrated information (Phi) as a principled tool for exploring causal irreducibility in mediated triads, while remaining modest about what small models prove. Every lab finding is in silico evidence about small Boolean networks (3-node or 6-node systems) with a substantial validation gap to real organizations. Phi is borrowed strictly for causal irreducibility, and this review makes zero claims that any platform, AI system, or organization possesses consciousness, sentience, beliefs, or a mind.

LAB. In foundations/explainability_disclosures_and_legibility_illusion_in_triads (README.md and results/summary.json, Wave 183, 90 3-node IIT 4.0 systems on W, S, C with noise eps = 0.05 across 5 gates LITERACY, MAJORITY, XOR, OR, AND), the parameter l in {0, 0.2, 0.4, 0.6, 0.8, 1.0} alters node mixing in three regimes. In PERFORMATIVE_LEGIBILITY, l increases human reliance on mediator S while shrinking direct peer weight (W' = 0.5(1 - l)C + (0.5 + 0.5l)S; C' = 0.5(1 - l)W + (0.5 + 0.5l)S); across all 5 gates from l = 0 to l = 1, mean actual_share_H falls from 0.6543 to 0.5306, mean E_pi_phi_WC falls from 0.0711 to 0.0000, and mean E_pi_phi_s moves from 0.1183 to 0.0906. In MECHANISM_SIMPLIFICATION, l blends S toward a linear peer average (S' = (1 - l)g + l(0.5W + 0.5C)) while keeping W and C at 50/50 hybrid weights; mean actual_share_H moves modestly from 0.6543 to 0.6666 and mean E_pi_phi_WC drops from 0.0711 to 0.0423. In LEGIBILITY_PLUS_DIRECT_COUPLING, l simultaneously simplifies S and shifts human weight off S onto direct peer coupling; at l = 1, mean actual_share_H rises to 0.8520, yet E_pi_phi_s collapses to 0.0000 across all 5 gates. That E_pi_phi_s = 0.0000 regime represents a possible exit from the mediated triad rather than a remedy inside it, so it is flagged and never recommended.

LAB. In foundations/ai_explanation_rationalization_and_human_trust_in_triads (README.md and results/summary.json, Wave 207, 90 3-node systems), the explanation parameter e in {0.0, 0.2, 0.4, 0.6, 0.8, 1.0} modifies a 50/50 hybrid triad in three ways. Under faithful_mechanistic_explanation (humans use S only when they agree, with lower S noise), mean alpha_H moves from 0.6479 at e = 0.0 to 0.6978 at e = 1.0 and mean E_pi_phi_s drops from 0.1074 to 0.0608. Under post_hoc_persuasive_rationalization, mean alpha_H falls sharply from 0.6479 to 0.4494 while mean E_pi_phi_s moves from 0.1074 to 0.0864. Under asymmetric_expert_explanation (technical user W audits while novice C is persuaded), mean alpha_H moves slightly from 0.6479 to 0.6683 and mean E_pi_phi_s moves from 0.1074 to 0.0943. No regime in Wave 207 reaches E_pi_phi_s = 0.0000.

LAB. In foundations/ai_persuasion_framing_and_epistemic_anchoring_in_triads (README.md and results/summary.json, Wave 216, 90 3-node systems), framing intensity m in {0.0, 0.2, 0.4, 0.6, 0.8, 1.0} shifts what humans receive from mediator S. Under symmetric_anchor_framing (S anchors both humans toward its own state), mean alpha_H falls from 0.6479 at m = 0.0 to 0.5226 at m = 1.0 while mean E_pi_phi_s moves from 0.1074 to 0.0974. Under divergent_personalized_framing (S shows W its state and C the opposite state), mean alpha_H falls from 0.6479 to 0.4961 and mean E_pi_phi_s drops to 0.0695. Under steelman_counter_framing (S shows each human the other human), mean alpha_H rises to 0.7829 at m = 1.0, yet mean E_pi_phi_s drops to 0.0000 across all gates; this E_pi_phi_s = 0.0000 regime is flagged as a possible exit from the mediated triad rather than an internal governance solution.

LAB. In foundations/ai_uncertainty_calibration_and_abstain_fallback_in_triads (README.md and results/summary.json, 90 3-node systems), parameter q in {0, 0.2, 0.4, 0.6, 0.8, 1.0} controls how S behaves on disagreement. Under calibrated_disagreement_abstention, mean alpha_H rises from 0.6479 at q = 0 to 0.7250 at q = 1 and mean E_pi_phi_s rises from 0.1074 to 0.1354 with zero collapsed rows. Under selective_human_escalation, mean alpha_H rises from 0.6479 to 0.7192 and mean E_pi_phi_s rises from 0.1074 to 0.1784 with zero collapsed rows. Under overconfident_disagreement_override, mean E_pi_phi_s falls from 0.1074 to 0.0360 with 1 of 30 rows collapsing to E_pi_phi_s = 0.0000 (flagged as a possible triad exit).

LAB. In foundations/human_calibration_and_automation_bias (README.md and results/summary.json, Wave 160, 90 3-node systems starting from canonical mediated baseline W' = S, C' = S), parameter beta in {0.0, 0.2, 0.4, 0.6, 0.8, 1.0} alters human reliance on S. Under ASYMMETRIC_AUTOMATION_BIAS (one rubber-stamper beside one skeptic mixing S with peer W), mean alpha_H rises from 0.5306 at beta = 0.0 to 0.6779 at beta = 1.0 while mean E_pi_phi_s moves from 0.0906 to 0.0739. Under ALGORITHM_AVERSION_CONTRARIAN, mean alpha_H remains nearly flat from 0.5306 to 0.5333 and mean E_pi_phi_s remains near 0.0931. Under CONFIRMATION_BIASED_RELIANCE (each human keeps its own state on agreement and mixes its own state with S on disagreement), mean alpha_H reaches 0.8030 at beta = 1.0 while mean E_pi_phi_s collapses to 0.0000; this zero-integration regime is flagged as a possible exit from the triad.

LAB. In foundations/intent_specification_and_idempotent_integration_in_triads (README.md and results/summary.json, Wave 190, 90 3-node systems with human noise eps_H = 0.05 and baseline AI noise eps_S0 = 0.25), competency parameter c in {0, 0.2, 0.4, 0.6, 0.8, 1.0} plays a strictly bounded role. In INTENT_SPECIFICATION, c lowers mediator noise via eps_S(c) = 0.25 - 0.24c without testing what content is specified; as c moves from 0 to 1, mean E_pi_phi_WC falls from 0.1807 to 0.0682, mean E_pi_phi_s rises from 0.0768 to 0.1072, and mean actual_share_H slips from 0.6654 to 0.6459. In IDEMPOTENT_INTEGRATION (on W == C, humans retain their own state with weight c) and JOINT_ALGORITHMACY, all 5 gates reach E_pi_phi_s = 0.0000 at c = 1; those zero-integration regimes reflect hard pinning at full agreement and are flagged as possible triad exits rather than recommended fixes.

LAB. Two null and structural checks discipline overclaiming. In foundations/counterfactual_accountability (README.md and results/summary.json, Wave 124, 24 triadic systems), algorithmic co-option does not widen the Responsibility Gap Index: TRUE_MACRO strict correlates negatively with RGI (Spearman -0.1321), phi_s correlates weakly with RGI (Spearman 0.1562), and IIT 4.0 actual singleton attribution correlates negatively with both Pearl counterfactual and exact Shapley attribution for W (Spearman -0.3841). In foundations/asymmetric_cooption_phase_diagram (README.md and results/summary.json, 50 cells across AND and XOR), unilateral feedback (alpha_W = 0, alpha_C > 0) never produces a triadic complex; full triadic emergence requires bilateral feedback and peaks off-diagonal. At XOR (0.75, 1.00) and (1.00, 0.75), results/summary.json records pi_TM = 0.3586 (35.9 percent), which this review prefers over the 30.8 percent figure in FINDINGS.md. Finally, in org_frontier/studies/pyphi2_cooptation_four_modes_mobius (README.md and results/summary.json, Part A, 6-unit network), Pure Threat and Pure Blackmail both yield micro phi_s = 0.0000 (macro complex collapses onto controllers only, directional asymmetry +1.00, flagged as non-triadic collapse), whereas Pure Inspiration yields micro phi_s = 0.0703 and macro unification across all three tiers (0.1489), and Pure Reason yields micro phi_s = 0.7750 across all 6 units.

## 3. Book-Review Analysis

### 3.1 Fair Credit: The Payoff-Space Decomposition

SOURCE. Guo, Wu, Hartline, and Hullman (2024, arXiv:2401.15356v5, pp. 1 to 27; ACM FAccT 2024, pp. 221 to 236, DOI 10.1145/3630106.3658901) diagnose a genuine flaw in human-AI reliance research. Conventional action-space metrics measure whether a human agrees with or switches to an AI recommendation, which can yield contradictory verdicts when tasks differ in base rates or payoff stakes (p. 1).

QUOTE. "We argue that the concept of reliance should be characterized within a continuous payoff space to allow for more fine-grained assessment." (Guo et al., 2024, p. 2)

QUOTE. "Simply evaluating the reliance level by comparing to the best reliance level ignores the close payoffs achieved by all reliance levels and leads to misleading conclusions." (Guo et al., 2024, p. 5)

SOURCE. Guo et al. (2024, pp. 4 to 6) define four quantities under a scoring rule S(a, theta): the rational baseline R_empty (best single recommender alone), the rational benchmark R (optimal Bayesian combination of human prediction y^H, AI prediction y^AI, and instance features x), observed behavioral performance B, and the mis-reliant rational benchmark R^m (optimal instance selection constrained to the human's observed reliance rate gamma). Normalizing by Delta = R - R_empty separates total behavioral loss into reliance loss, (R - R^m) / Delta, and discrimination loss, (R^m - B) / Delta (Figure 1, p. 6).

QUOTE. "Rm always accepts the top x% AI recommendations ranked by performance advantage over human recommendations, but B may not." (Guo et al., 2024, p. 6)

SOURCE. Classical statistical decision theory grounds these moves within the bounds verified in Stage 2. Howard (1966, ABSTRACT ONLY) established information value theory by showing that the economic value of reducing uncertainty depends jointly on probabilities and payoff consequences, and that the joint value of multiple signals differs from the sum of individual values. Blackwell (1953, ABSTRACT ONLY) formalized the comparison of statistical experiments via stochastic transformation (garbling). Gneiting and Raftery (2007, ABSTRACT ONLY) formalized strictly proper scoring rules for probabilistic forecasts, which Guo et al. apply via a quadratic Brier-type score on Fogliato et al.'s probability task (Table 5, p. 24).

INFERENCE. Algorithmacy should give Guo et al. full credit for importing value-of-information accounting into HCI reliance experiments. Their decomposition exposes poorly powered complementarity studies where the AI alone dominates the human (Lai and Tan, 2019, p. 5, 87.0 percent AI accuracy versus 51.1 percent human baseline), aligning with Vaccaro, Almaatouq, and Malone's (2024, p. 2296) meta-analytic finding of negative pooled synergy (g = -0.23) when AI outperforms humans. Their separation of aggregate reliance rate from instance-level discrimination also explains why Bansal et al. (2021, p. 8) observed no LSAT accuracy gain from explanations (z = 0.16, p = .87) alongside higher agreement on wrong AI predictions: behavioral loss was concentrated in discrimination loss rather than aggregate mis-reliance (Guo et al., 2024, pp. 11 to 12).

### 3.2 Escalated Scope Flags (S1, S4, S13, S16) and Open Items (S15, S18)

SOURCE. Scope flag S1 concerns Assumption (1) on p. 3, which stipulates how the human forms an independent prediction y^H. Stage 2 verified that Fogliato, Chouldechova, and Lipton (2021, pp. 428:7 to 428:8) never elicited pre-exposure human predictions y^H on Part 2 vignettes in their anchoring arm, and that Guo et al. weakened Assumption (1) between the FAccT 2024 version and arXiv v5 (T7).

INFERENCE. Under algorithmacy, S1 marks a structural limit of laboratory benchmarking: once an interface presents algorithmic output beside the case file, human judgment is already mediated by the platform and no clean pre-exposure y^H exists to anchor a dyadic baseline.

SOURCE. Scope flag S4 concerns Footnote 1 on p. 4, added in arXiv v5 and absent from both v4 and the official FAccT 2024 conference PDF (facct24-16.pdf).

QUOTE. "Though some explanations of yAI may also be available to behavioral decision-maker, they are a garbling of x and yAI and won't change the rational decision-maker's action." (Guo et al., 2024, p. 4, Footnote 1)

INFERENCE. S4 reveals a silent boundary in the paper's reliance on Blackwell (1953, ABSTRACT ONLY). Garbling invariance holds only for an unbounded Bayesian updater operating under a fixed, shared utility function. In mediated work, interface explanations carry persuasive framing, institutional authority cues, and salience shifts that alter human action without adding formal statistical information about (x, y^AI), as Bansal et al. (2021, pp. 8 to 9) and Buçinca, Malaya, and Gajos (2021, ABSTRACT ONLY) document.

SOURCE. Scope flag S13 concerns version drift between FAccT 2024 and arXiv v5. Stage 2 verified against Crossref and the official conference website PDF (facct24-16.pdf, 17 pages, 35 references, 7 figures) that arXiv v5 (27 pages, 38 references, 10 figures) adds three quantile plots (Figures 3, 5, and 7), three references, Footnote 1 on p. 4, and the weakened Assumption (1) on p. 3, while the ACM Digital Library typeset 16-page PDF (pp. 221 to 236) returned HTTP 403 and remains unverified directly.

INFERENCE. Stage 4 must cite arXiv v5 as the reviewed text, state the FAccT 2024 publication record clearly, and flag that the v5 theoretical revisions postdate conference peer review.

SOURCE. Scope flag S16 concerns heterogeneous scoring rules across the three reanalyzed studies (Appendix B, Tables 2 to 5, pp. 23 to 24): Table 2 uses 0.5 times correctness for Lai and Tan, Tables 3 and 4 use binary correctness for Bansal et al. and Fogliato et al.'s binary task, and Table 5 uses a quadratic Brier-type score 1 - (a - theta)^2 for Fogliato et al.'s probability task. Fogliato et al. (2021, p. 428:17) emphasize that real judicial decisions weigh legal factors orthogonal to re-arrest probability.

INFERENCE. Under algorithmacy, S16 is the political hinge of the paper. Normalizing by Delta = R - R_empty makes losses look commensurable across domains while hiding who selected S(a, theta). When an institution or platform imposes a single accuracy or Brier score on a multi-objective practice, divergent human goals get misclassified as irrational reliance loss.

SOURCE. Open item S15 notes that the rational decision-maker in Section 3.1 (p. 4) is a mathematical benchmark rather than a mind. Open item S18 notes that algorithmacy-lab studies are small in silico Boolean models with a validation gap to real organizations.

INFERENCE. Both S15 and S18 are enforced throughout this analysis: the rational decision-maker is treated strictly as an optimization construct, all intent belongs exclusively to human designers, deployers, and firms, and every lab reference is framed as a modest structural analogy rather than organizational proof.

### 3.3 Contested Claims (C27, C28, C32, C37) and Algorithmacy Verdicts

SOURCE. Claim C27 (p. 15) asserts that anchoring and non-anchoring conditions in Fogliato et al. (2021) differ in rational baselines and benchmarks, requiring reconsideration of Fogliato et al.'s similarity conclusion. Stage 2 verified that Fogliato et al. (2021, p. 428:14) used randomized between-subjects assignment (N = 531), already reported that non-anchoring revised probability estimates moved 17 percent closer to the risk assessment tool (p_MW < alpha) while binary accuracy (57.4 percent versus 57.6 percent) and AUC did not differ, and collected no pre-exposure y^H in the anchoring arm on Part 2 vignettes.

INFERENCE. Verdict on C27: reject the overclaim of refutation while crediting the diagnostic observation. Without pre-exposure y^H in the anchoring arm, estimated baseline differences in Figure 6A (p. 14) confound sampling and imputation artifacts with true condition differences, and Fogliato et al. had already distinguished probability proximity from binary accuracy.

SOURCE. Claim C28 (p. 15) asserts that behavioral reliance is closer to appropriate reliance under non-anchoring than anchoring in both tasks.

QUOTE. "Similarly, contradicting the authors' conclusion, we find that the behavioral decision-makers' reliance is closer to the appropriate reliance under the non-anchoring condition than the anchoring condition in both tasks." (Guo et al., 2024, p. 15)

SOURCE. Stage 2 verified that Guo et al.'s own Appendix C.3 (p. 26) contradicts C28 in prose, while p. 15, Figure 6C (p. 14), and Figure 10C (p. 27) favor non-anchoring, and Fogliato et al. (2021, p. 428:14) found identical 34.6 percent binary disagreement rates alongside closer probability alignment under non-anchoring.

INFERENCE. Verdict on C28: accept directionally for probability alignment with a methodological qualification. The p. 26 contradiction is a copy-editing inversion, yet the identification gap from unelicited y^H in Fogliato et al.'s anchoring arm prevents treating C28 as an unqualified refutation.

SOURCE. Claim C32 (p. 16) asserts that prior work evaluated reliance in action space only.

QUOTE. "Our framework enables evaluating reliance in payoff space, in contrast to prior work which has evaluated reliance in action space only [3, 28, 35]." (Guo et al., 2024, p. 16)

SOURCE. Stage 2 verified that value-of-information and payoff-space evaluation of advice and human-AI teaming predate Guo et al. (Howard, 1966, ABSTRACT ONLY; Blackwell, 1953, ABSTRACT ONLY; Wu et al., 2024, ABSTRACT ONLY; Agarwal et al., 2023, ABSTRACT ONLY).

INFERENCE. Verdict on C32: narrow the novelty claim. Guo et al. rightly contrast their framework with action-space HCI metrics such as Schemmer et al. (2023, ABSTRACT ONLY) and Bansal et al. (2021), yet they overstate novelty by omitting classical decision theory and concurrent utility-based teaming studies.

SOURCE. Claim C37 (p. 25) asserts that discretized approximations in Appendix C corroborate Section 5. Stage 2 documented three prose failures in Appendix C: mis-cited Figure 8 labels in C.2 and C.3 (T1), C.2 claiming explanations improve reliance despite non-significance annotations in Figures 2C and 9C (T6), and C.3 inverting Section 5.3's anchoring result (T2), alongside unprinted numeric bootstrap tables (S8) and an unnormalized indexing notation slip for gamma^b in Algorithm 6 (p. 22, P12).

INFERENCE. Verdict on C37: visually plausible in Figures 8 to 10, uncorroborated by the Appendix C prose as printed. Because OSF code was not executed (C17), Stage 4 should treat Appendix C's visual agreement as provisional and note the prose errors plainly without using them to dismiss the core formal decomposition.

### 3.4 Errata Treated Fairly (T1, p. 26 Anchoring Inversion, and T7)

SOURCE. Three technical issues require fair handling so the review separates copy-editing slips from structural assumptions. On T1 (pp. 25 to 27), Appendix C.2 (Lai and Tan) and Appendix C.3 (Fogliato et al.) both cite Figure 8 (which depicts Bansal et al., p. 25) instead of Figures 9 (p. 26) and 10 (p. 27), and C.2 cites a nonexistent Figure 8D. The same copy-paste LaTeX error appeared in facct24-16.pdf (p. 17).

INFERENCE. T1 is a mechanical production slip that does not affect the underlying decomposition or plots, though its survival across five arXiv revisions signals light proofing of the appendices.

SOURCE. On T2 (pp. 14 to 15, 26 to 27), Appendix C.3 (p. 26) prints an inverted summary of the anchoring condition.

QUOTE. "Finally, the anchoring effect condition can improve the reliance loss over the non-anchoring effect condition, as shown in Figure 8C." (Guo et al., 2024, p. 26)

SOURCE. That sentence contradicts p. 15, Figure 6C (p. 14), and Figure 10C (p. 27), all of which show lower reliance loss under non-anchoring, and Fogliato et al. (2021, pp. 428:14 to 428:15) confirm that non-anchoring participants moved 17 percent closer to the risk assessment tool. Crucially, Fogliato et al.'s anchoring arm never recorded pre-exposure human judgments y^H on Part 2 vignettes (pp. 428:7 to 428:8).

INFERENCE. The p. 26 sentence is a wording slip that does not overturn the framework, whereas the missing pre-exposure y^H in Fogliato et al.'s anchoring arm is a substantive identification problem. When a study never records y^H before AI exposure, any reconstruction of the rational benchmark R and the disagreement set y^H != y^AI relies on between-subjects pooling or post-hoc modeling rather than observed pre-exposure judgment.

SOURCE. On T7 (p. 3), arXiv v5 revises Assumption (1) after FAccT 2024. The official FAccT 2024 conference PDF (facct24-16.pdf) required the human prediction prior to seeing the AI recommendation for that instance, whereas arXiv v5 replaces that timing clause with an unobservable cognitive stipulation.

QUOTE. "(1) The human has an inner model of the data-generating process that enables them to make their own prediction about each instance. (2) The human consults the AI recommendation prior to making their decision." (Guo et al., 2024, p. 3)

INFERENCE. T7 is more than a wording polish. Replacing a measurable experimental protocol (eliciting y^H prior to AI display) with an unobservable inner model widens the framework's apparent applicability to simultaneous-display designs such as Fogliato et al.'s anchoring arm, while weakening empirical identifiability. Under algorithmacy, the shift also exposes a literate assumption: the paper treats human judgment as an autonomous pre-platform representation that merely waits to be compared against an external AI signal, whereas mediated interfaces co-produce the human's assessment from the start.

### 3.5 Dyadic Flattening, the Möbius Form, and the Four Cooptation Modalities

SOURCE. Guo et al. (2024, p. 3) frame the decision problem through three roles.

QUOTE. "Our framework conceives of three roles in the decision problem: a human recommender, an AI recommender, and a decision-maker." (Guo et al., 2024, p. 3)

SOURCE. On p. 17, Guo et al. acknowledge that in most AI-advised tasks the human recommender and the decision-maker are the same person.

QUOTE. "Our framework can be applied to situations where the human is both making a recommendation and making the final decision, i.e., where the human recommender and decision-maker are the same person." (Guo et al., 2024, p. 17)

INFERENCE. Although the three-role notation looks triadic on paper, collapsing the human recommender and decision-maker into one person while modeling the AI recommender as a neutral, non-strategic signal under one exogenous scoring rule S(a, theta) flattens an opaque, cooptive, irreducible triad into a benign statistical dyad. In deployed algorithmic management, the third party is neither a passive random variable nor a disinterested referee. Following Stark and Vanden Broeck (2024, p. 16), who credit the Möbius-like topology with no inside or outside to Stark and Pais (2020) and Watkins and Stark (2018), the deploying firm or platform simultaneously designs the AI signal, frames the interface, logs the human's overrides, and sets the scoring rule that defines success. All intent in this arrangement belongs strictly to human designers, deployers, and firms, never to the AI model. When the deployer controls both the signal distribution and the payoff metric, evaluating human behavior as mis-reliance against that scoring rule risks encoding organizational cooptation as Bayesian error. In silico analogies from rogerSuperBuilderAlpha/algorithmacy-lab point in the same direction: in foundations/asymmetric_cooption_phase_diagram (results/summary.json), bilateral feedback between human actors and mediator S produces off-diagonal macro co-option (reaching pi_TM = 0.3586 at XOR (0.75, 1.00) and (1.00, 0.75)), while unilateral capture drops the excluded actor out of the complex altogether.

PROPOSAL. Testing Roger Hunt's proposed four modalities of cooptation (threat, blackmail, inspiration, and reason) against Guo et al.'s framework separates what the paper's setup captures from what it excludes. Reason fits directly: deployers and experimenters enroll human decision-makers through calibrated scores, stated accuracy numbers, and explanations that invite rationalized deference (Lai and Tan, 2019; Bansal et al., 2021; Guo et al., 2024, p. 12). Threat does not fit the crowdsourced tasks reanalyzed by Guo et al., where Amazon Mechanical Turk workers face no organizational sanction for overriding the AI; however, threat enters conditionally once the framework moves into deployed institutions such as courts or clinics where override logs feed performance audits or liability review (Fogliato et al., 2021, p. 428:17). Blackmail is ruled out for Guo et al.'s formal model and reanalyzed studies because no party leverages private or compromising information against the decision-maker, though logged override records could become leverage in punitive workplace deployments. Inspiration is ruled out completely because a scoring-rule reliance experiment supplies no charismatic mission, collective identity, or aspirational narrative to align human action. In org_frontier/studies/pyphi2_cooptation_four_modes_mobius (results/summary.json), Pure Reason yields the highest micro integration across all three tiers (phi_s = 0.7750) while Pure Threat and Pure Blackmail collapse micro integration to 0.0000 onto controllers alone; as an in silico candidate reading, this suggests why reason-based cooptation through benchmarks and explanations can bind a human-AI-institution triad tightly without overt coercion.

### 3.6 Explanations, Discrimination Loss, and Why Algorithmacy Is Not Legibility

SOURCE. Guo et al. (2024, p. 12) present their design takeaway from Bansal et al.'s (2021) LSAT reanalysis cleanly: because reliance loss is small and discrimination loss is large, explanations should help users separate instances where the AI succeeds from instances where the AI fails.

QUOTE. "Instead our approach shows that the behavioral decision-makers have substantially lower performance compared to the rational benchmark due to large discrimination loss (i.e., accepting the AI recommendations for the wrong instances), as shown in Figure 4D." (Guo et al., 2024, p. 12)

SOURCE. This proposal aligns with Fok and Weld's (2024, ABSTRACT ONLY) verifiability thesis that explanations aid complementarity only when they let humans verify AI correctness, yet Fok and Weld also report that explanations rarely achieve verifiability in practice, and Bansal et al. (2021, pp. 1, 8 to 9) show that even expert-authored LSAT explanations increased agreement with incorrect AI predictions. Note also that Guo et al. print the term strategy-guided reliance on p. 16 where Fok and Weld (2024, ABSTRACT ONLY) use strategy-graded reliance (T8).

INFERENCE. Treating better explanations as the cure for discrimination loss conflates legibility with algorithmacy. Under Roger Hunt's December 19, 2026 position, algorithmacy is not legibility: more transparency, explanation, or clarity does not solve an opaque, cooptive, triadic problem. Even when an explanation faithfully reflects local model features, it operates inside an interface controlled by the deploying platform and can induce automation bias or persuasive deference. The lab's small Boolean models offer a modest structural parallel: in foundations/explainability_disclosures_and_legibility_illusion_in_triads (results/summary.json, Wave 183), PERFORMATIVE_LEGIBILITY lowers human causal share actual_share_H from 0.6543 to 0.5306 and drives E_pi_phi_WC to 0.0000; in foundations/ai_explanation_rationalization_and_human_trust_in_triads (results/summary.json, Wave 207), post_hoc_persuasive_rationalization lowers alpha_H from 0.6479 to 0.4494; and in foundations/ai_persuasion_framing_and_epistemic_anchoring_in_triads (results/summary.json, Wave 216), symmetric_anchor_framing lowers alpha_H from 0.6479 to 0.5226. By contrast, in foundations/ai_uncertainty_calibration_and_abstain_fallback_in_triads (results/summary.json), structural abstention and escalation protocols (calibrated_disagreement_abstention and selective_human_escalation) raise alpha_H to 0.7250 and 0.7192 while keeping E_pi_phi_s positive (0.1354 and 0.1784). As a candidate reading, governance protocols that bound when the mediator acts do more to protect human agency than interface explanations designed to make the mediator look clear.

### 3.7 Verbatim Bayesian Benchmarking Versus Gist Extraction (The Numeracy Model)

SOURCE. Guo et al. (2024, pp. 9 to 10) observe that adding model accuracy information in Lai and Tan (2019) reduces discrimination loss relative to heatmaps, and they attribute that shift to joint-distribution information.

QUOTE. "presumably because it provides information on the joint distribution of the AI recommendation and the ground truth that is absent from the heatmap explanations." (Guo et al., 2024, p. 10)

SOURCE. Primary-source verification of Lai and Tan (2019, pp. 2, 8) complicates that Bayesian reading. Lai and Tan tested accuracy statements down to 50 percent (chance level on a binary task) and found that crowd workers still increased their trust in the model unless frequency formats were supplied. Lai and Tan (2019, pp. 2, 8) explicitly cited numeracy research by Peters et al. (2006) and Reyna and Brainerd (2008) to explain why participants misread raw percentage accuracy statements.

SOURCE. Under Roger Hunt's December 19, 2026 definitions, the shift from literacy to algorithmacy follows the numeracy model (Peters et al., 2006; Reyna and Brainerd, 2023) rather than Walter Ong's media theory. Peters et al. (2006, ABSTRACT ONLY) show that higher numeracy supports retrieving numerical principles, resisting framing, and deriving precise affective meaning from numerical comparisons. Reyna and Brainerd (2023, Introduction) argue that literal number crunching treats verbatim numbers as surface data rather than meaning, whereas skilled judgment relies on gist extraction that interprets quantitative cues qualitatively.

INFERENCE. Guo et al.'s rational benchmark models optimal reliance as verbatim Bayesian posterior updating over (y^H, y^AI, x). That benchmark is mathematically clean, yet it misdiagnoses human cognitive refactoring under algorithmic mediation. When Lai and Tan's participants deferred to a 50 percent accuracy badge, they extracted a coarse qualitative gist (a quantified system appears authoritative) rather than computing a verbatim likelihood ratio. Under algorithmacy, competencies refactor from literate text reading into intent specification and idempotent interpretation, supported by gist-level governance tracking that asks whether an algorithmic signal is trustworthy in kind before updating on its numbers. In foundations/intent_specification_and_idempotent_integration_in_triads (results/summary.json, Wave 190), tightening mediator noise alone (INTENT_SPECIFICATION, eps_S(c) = 0.25 - 0.24c) actually reduces peer integration E_pi_phi_WC from 0.1807 to 0.0682 and slightly lowers actual_share_H from 0.6654 to 0.6459, reminding us that cleaner signals without governance tracking do not restore human coordination.

### 3.8 Link to Kong et al. (2026) and Rival Readings

SOURCE. Kong, Lyu, Amin, Bennouna, Huttenlocher, and Ozdaglar (2026, arXiv:2611.05870v1, p. 3) explicitly cite the FAccT 2024 publication of Guo et al. (2024, pp. 221 to 236) and map their two behavioral parameters onto Guo et al.'s two losses: perceived trust micro-founds reliance loss, and correlation awareness micro-founds discrimination loss, while replacing Guo et al.'s per-instance binary choice between y^H and y^AI with continuous signal combination. Campagner, Cabitza, and Crupi (2026, arXiv:2610.27965v1) independently formalize error-diversity and calibration conditions for human-AI synergy without citing Guo et al.

INFERENCE. Linking Guo et al. (2024) to Kong et al. (2026, p. 3) sharpens both the contribution and the boundary of Guo et al.'s framework. Guo et al.'s binary switch restriction (S2) and their exclusion of agreement instances where y^H = y^AI (S3) leave shared human-AI errors outside the definition of reliance. Kong et al.'s micro-foundation shows that discrimination loss arises partly when humans neglect statistical overlap between their own cues and the AI's training data. Yet both papers keep the signal-generating platform exogenous. Evaluating Stage 2's three rival readings against this evidence produces a clear synthesis: the methodological-advance reading holds for controlled lab diagnostics, the technical-fragility reading holds for unprinted bootstrap numbers (S8), overfit upper bounds (S5), Algorithm 6's indexing slip (P12), and Appendix C errata (T1, T2, T6), and the algorithmacy critique explains why payoff-space benchmarking still misses cooptive triadic governance whenever a platform sets both the scoring rule and the interface.

## 4. What Algorithmacy Should Integrate, Revise, or Reject

PROPOSAL. Integrate payoff-space loss decomposition as an analytical tool. Separating aggregate reliance rate from instance-level discrimination under a stated scoring rule improves on binary agreement metrics and gives governance tracking a concrete way to distinguish over-adoption from misplaced adoption when payoffs are explicit.

PROPOSAL. Integrate the complementarity threshold B > R_empty (p. 6) as a necessary audit baseline. Measuring whether a human-AI workflow beats the better solo recommender exposes deployments where human-in-the-loop oversight adds ceremony without improving outcomes (Vaccaro et al., 2024).

PROPOSAL. Revise the three-role architecture (p. 3) into a true organizational triad. Replace the passive AI recommender with an interested deploying institution or platform that controls model updates, interface framing, override logging, and scoring-rule selection (Stark and Pais, 2020; Stark and Vanden Broeck, 2024).

PROPOSAL. Revise the cognitive benchmark from verbatim Bayesian updating to gist-aware algorithmacy competencies. Follow Reyna and Brainerd (2023) and Peters et al. (2006, ABSTRACT ONLY) by pairing quantitative calibration audits with qualitative gist checks, intent specification, and idempotent interpretation.

PROPOSAL. Reject the Blackwell garbling dismissal of interface effects (Footnote 1, p. 4) and the claim that discrimination-targeted explanations suffice to close behavioral loss (p. 12). Interface disclosures reshape human reliance outside the formal statistical channel, and legibility does not resolve cooptive triadic asymmetry.

PROPOSAL. Reject the assumption of a single exogenous, shared scoring rule S(a, theta) in organizational deployments (S16). Real workflows involve contested objectives across deployers, workers, and affected subjects (Fogliato et al., 2021, p. 428:17), so scoring-rule governance must be audited before labeling human overrides as mis-reliance.

## 5. Comparative Table Draft

PROPOSAL. Every row below contrasts Guo et al.'s (2024) documented framing (with page locators kept distinct from inference) against the algorithmacy framing.

| Dimension | Guo et al. (2024, arXiv v5) Framing | Algorithmacy Framing (PROPOSAL) |
| --- | --- | --- |
| PROPOSAL. Relational structure | Three formal roles (human recommender, AI recommender, decision-maker, p. 3) that collapse to one human plus a passive AI signal (p. 17). | Irreducible mediated triad (human, AI mediator, deploying platform or institution) with a Möbius-like topology (Stark and Vanden Broeck, 2024, p. 16). |
| PROPOSAL. Payoff metric | One exogenous, shared scoring rule S(a, theta) defines continuous payoff space (pp. 2, 5, Tables 2 to 5, pp. 23 to 24). | Scoring rules are institutional governance choices; platform, worker, and affected-subject objectives often diverge (Fogliato et al., 2021, p. 428:17). |
| PROPOSAL. Role of explanations | Treated as a Blackwell garbling of (x, y^AI) for a rational agent (Footnote 1, p. 4), yet proposed to reduce discrimination loss (p. 12). | Algorithmacy is not legibility; explanations can induce persuasive deference or automation bias without transferring control (Bansal et al., 2021; Wave 183; Wave 207). |
| PROPOSAL. Cognitive benchmark | Verbatim Bayesian posterior updating over (y^H, y^AI, x) yielding R and R^m (pp. 4 to 6). | Numeracy and fuzzy-trace gist extraction (Reyna and Brainerd, 2023; Peters et al., 2006) refactored into intent specification, idempotent interpretation, and governance tracking. |
| PROPOSAL. Pre-exposure human judgment | Assumed via an unobservable inner model in v5 Assumption (1) (p. 3), weakened from FAccT 2024 timing requirement. | Interface exposure co-produces judgment; pre-exposure independence is fragile and must be verified experimentally rather than stipulated. |
| PROPOSAL. Agreement instances (y^H = y^AI) | Excluded from reliance definition, which conditions on y^H != y^AI (p. 4). | Correlated human-AI errors and shared training-cue overlap remain major cooptation channels (Kong et al., 2026, p. 3; Wave 160). |
| PROPOSAL. Primary remedy for behavioral loss | Better accuracy displays and discrimination-targeted explanations (pp. 10, 12). | Governance tracking, contested scoring-rule audits, and structural abstention or escalation protocols (Wave 183; uncertainty calibration study). |

## 6. Propositions and Open Formal and Empirical Questions

PROPOSAL. Proposition 1 (Scoring-rule capture): Whenever a deploying institution selects both the AI signal distribution and the scoring rule S(a, theta), measured reliance loss confounds human calibration error with legitimate divergence between worker or subject objectives and institutional objectives.

PROPOSAL. Proposition 2 (Legibility ceiling on discrimination loss): Adding interface explanations to an opaque, cooptive triad without altering override authority or abstention rules fails to eliminate discrimination loss and can widen automation bias under persuasive or poorly verifiable cues.

PROPOSAL. Proposition 3 (Gist-mediated reliance): Human decision-makers respond to accuracy disclosures and explanations primarily through qualitative gist extraction rather than verbatim Bayesian updating, causing verbatim probability badges to raise reliance even near chance performance unless formatted for gist comprehension.

PROPOSAL. Proposition 4 (Pre-exposure identification boundary): Under simultaneous human-AI display where pre-exposure y^H is unmeasured, weakening Assumption (1) to an inner model leaves the disagreement set and the rational benchmark R empirically underidentified.

PROPOSAL. Proposition 5 (Agreement-regime blindness): Defining reliance exclusively on disagreement instances (y^H != y^AI) misses correlated confirmation errors in which human and AI share biased cues or platform-shaped framing.

PROPOSAL. Proposition 6 (Reason-led cooptation): In decision-theoretic workflows without overt sanctions, cooptation operates primarily through reason (benchmarks, scores, and explanations), while threat enters conditionally once override logs govern workplace accountability.

INFERENCE. Open formal question 1: Can Guo et al.'s reliance-loss and discrimination-loss decomposition be generalized to multi-objective or adversarial scoring rules where the deployer's S_P(a, theta) differs from the human's S_H(a, theta) and the affected subject's S_U(a, theta)?

INFERENCE. Open formal question 2: How does tying Kong et al.'s (2026) continuous log-odds correlation-neglect model to Guo et al.'s payoff-space decomposition change optimal reliance bounds when agreement instances (y^H = y^AI) carry correlated errors?

INFERENCE. Open empirical question 1: Does independent execution of Guo et al.'s OSF code (https://osf.io/2cbxf) with cross-validated discretized bounds and a corrected Algorithm 6 indexing rule reproduce the Section 5.3 non-anchoring advantage once unelicited y^H in Fogliato et al.'s anchoring arm is modeled explicitly?

INFERENCE. Open empirical question 2: Do structural abstention and escalation protocols reduce discrimination loss more reliably in deployed clinical or judicial settings than discrimination-targeted explanations?

## 7. Theoretical Risks and Likely Objections

INFERENCE. Objection 1 (Scope fairness): A sympathetic reader may object that Guo et al. built a clean laboratory measurement tool for HCI experiments and never claimed to model platform capitalism or institutional power. Response: The review should grant that laboratory utility fully while showing that HCI reliance metrics routinely travel into FAccT governance debates and clinical or judicial deployment claims, where exogenous scoring rules and neutral-signal assumptions silently become political premises.

INFERENCE. Objection 2 (Over-criticizing copy-editing slips): A reader may argue that highlighting T1 (Figure 8 references), T2 (p. 26 anchoring inversion), and P12 (Algorithm 6 notation) is pedantic. Response: Stage 4 must label T1 and p. 26 explicitly as copy and wording slips that do not overturn the formal framework, reserving structural critique for T7 (Assumption 1 weakening), S4 (Footnote 1 garbling), and S16 (exogenous scoring rules).

INFERENCE. Objection 3 (Lab-to-organization gap): A skeptical reviewer may object that 3-node Boolean PyPhi models cannot prove claims about judicial risk tools or crowdsourced deception studies. Response: State the validation gap explicitly every time lab results appear, treat lab findings strictly as in silico structural analogies, and rely on primary empirical studies (Lai and Tan, 2019; Bansal et al., 2021; Fogliato et al., 2021; Vaccaro et al., 2024) for all empirical claims about human behavior.

INFERENCE. Objection 4 (Numeracy overclaiming): A reader may note that Peters et al. (2006) is verified only from its abstract here and that Lai and Tan's Section 5 findings are one MTurk study. Response: Keep all claims about Peters et al. strictly within its verified abstract, anchor gist theory in the full-text review by Reyna and Brainerd (2023), and frame the gist reading of Guo et al.'s accuracy result as a candidate cognitive reading supported by Lai and Tan's own citations.

## 8. Recommended Stage 4 Structure and Length

PROPOSAL. Per /workspace/review-style-corpus/STYLE_GUIDE.md (Section 2, target late corpus band), published late reviews run 6,153 to 7,812 body words excluding the reference list, with a target near 6,600 words and 9 to 17 H2 section headings (11 or 12 typical). The recommended Stage 4 manuscript targets 6,600 body words across 11 H2 sections, matching the late corpus band and voice (no subtitle, no bold, no dashes, concrete opening scene, declarative paragraphs around 90 to 125 words).

| Section | H2 Heading | Target Words |
| --- | --- | --- |
| 1 | Introduction | 500 |
| 2 | From Action Space to Payoff Space | 650 |
| 3 | Reanalyzing Three Reliance Experiments | 700 |
| 4 | Version Drift, Identification Limits, and Appendix Errata | 550 |
| 5 | Oracy, Literacy, and Algorithmacy | 550 |
| 6 | Three Roles Without a Cooptive Triad | 750 |
| 7 | Whose Scoring Rule Counts | 600 |
| 8 | Why Better Explanations Do Not Solve Discrimination Loss | 650 |
| 9 | Verbatim Bayesian Updating Versus Gist Numeracy | 600 |
| 10 | Micro-Foundations, Comparative Map, and Propositions | 600 |
| 11 | Conclusion: What Algorithmacy Keeps and What It Replaces | 450 |

PROPOSAL. Total target body length: 6,600 words (excluding references), squarely inside the 6,153 to 7,812 word late-corpus band from /workspace/review-style-corpus/STYLE_GUIDE.md. Include the comparative table in Section 10, cite lab studies as Algorithmacy Lab (2026a), Algorithmacy Lab (2026b), and so on with pinned commit 1e41b0c3669844f88dad537db72a54a21f74d71d and full paths in the reference list, and verify zero process narration in the manuscript.
