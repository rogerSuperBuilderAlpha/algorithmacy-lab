# Stage 4 Outline: Mental Capacities and Moral Standing Under Algorithmacy

- Project: mental-capacities-moral-standing-review
- Mode: book-review (full cover-to-cover algorithmacy article review)
- Target manuscript: pipeline/04_MANUSCRIPT.md
- Target title: Mental Capacities and Moral Standing Under Algorithmacy (no subtitle)
- Primary source: Jaeger, B., & Bosten, M. (2026). The relation between attributions of mental capacities and moral standing across six diverse cultures. Psychological Science, 37(4), 243-254. https://doi.org/10.1177/09567976261425576
- Citation rule: APA 7 end-of-sentence parenthetical citations only (zero narrative-year citations, zero mid-sentence citations, including tables); 100 percent one-to-one parity; alphabetical order inside multi-work parentheticals and in References; printed pages 243-254 for the article and "Supplemental Material, p. N" for supplement locators.
- Lab commit pin: rogerSuperBuilderAlpha/algorithmacy-lab, branch contrib, commit 1e41b0c3669844f88dad537db72a54a21f74d71d (strictly analogical; AI-drafted memos and unmerged PRs excluded).

## Section Plan and Upstream Claim Mapping

### Front Matter (Title, Author Block, Abstract, Keywords)
- Job: State the review title without subtitle, Roger B. Hunt III author block, a compact abstract summarizing Jaeger and Bosten's cross-cultural study, its empirical fragilities, and the algorithmacy reframing, followed by bolded Keywords label only.
- Upstream links: C1-C7, C25, C26, T1, T3, T5, HANDOFF_03 Open Problems 1, 3, and 5.

### 1. Introduction
- Job: Open with a concrete scene contrasting everyday interaction with a fluent commercial AI assistant against rating a static text label ("Siri") beside a tree and a rock. Introduce Jaeger and Bosten (2026) in Psychological Science (pp. 243-254, CC BY 4.0), note its cross-cultural contribution, state the central tension between dyadic mind attribution and triadic platform mediation, and close with a roadmap starting "Below, I ...".
- Upstream links: C1, C3, C4, C5, C6, C7, S1, S2, S3, S4, S10.

### 2. Reconstructing Jaeger and Bosten's Cross-Cultural Study
- Job: Reconstruct the entire 12-page published article and 29-page Supplement fairly before critiquing it: normative philosophical framing (utilitarian sentience versus deontological and contractualist agency), the three reasons prior claims were premature, the four research questions (a) through (d), maximum-variation Toloka recruitment across Brazil, India, Italy, Nigeria, the Philippines, and Saudi Arabia (N = 1,255; Table 1), the 14 target entities, the 9-item mind scale and two moral-standing measures, cross-classified multilevel modeling (Table 2), main findings across Figures 1, 2, and 3 (country and religious ANOVAs, paired t-tests, rank-order consistency rho = .958, pooled and per-country regressions, z-tests), and open-science strengths (OSF data, STAR computational reproducibility for the main article, low self-citation).
- Upstream links: C1-C24, S1-S6, S12.

### 3. Empirical Fragility, Construct Collapse, and Bibliographic Hygiene
- Job: Audit five internal and methodological strains verified in Stage 2:
  1. Robustness fragility and anticonservative z-tests: contrast the p. 251 "generally similar" summary against 37 of 175 flipped verdicts (21.1 percent) across Supplemental Material Tables S7-S10 (plus 21 omitted comparison cells in Table S9), highlighting Table S10 where Sentience greater than Sociomoral Agency fails in 0 of 7 columns, and note the independent-SE Paternoster/Clogg z-tests.
  2. Harm-item circularity: explain how "It is morally wrong to harm [entity]" mirrors the sentience items (pain, fear, pleasure) and omits non-mind attributes such as target harmfulness (Piazza et al., 2014).
  3. Construct validity of the 9-item scale: report the Supplement Table S4 EFA result (1 factor for 5 entities, 2 factors for 9 entities, never 3; pooled correlations .654 to .760), the misreading of Weisman et al. (2017) and Malle (2019), and the missing item-level EFA loading matrices.
  4. Platform-mediated sampling and demographic artifacts: English-proficient Toloka AI data-labeling workers, the Saudi nationality composition (49 of 194, or 25.26 percent Saudi nationals, contradicting Table S1 footnote "ca. 30 percent"), the two-step religiosity gate (65.40 percent atheist or agnostic in Italy, 42.18 percent in the Philippines), and contrast with Weisman et al. (2021) multilingual field sampling.
  5. Printed and bibliographic slips: summarize the 12 Crossref reference discrepancies and 7 printed or supplement slips cleanly without reproducing any broken DOIs or errors.
- Upstream links: C24, C26, S7-S9, S12-S15, T1, T2, T4, T5, T7, T8, T9, P1-P8, HANDOFF_03 Open Problems 1, 2, 4, and 6.

### 4. The Algorithmacy Framework
- Job: Introduce Roger Hunt's December 19, 2026 definitions of oracy, literacy, and algorithmacy in parallel frames with people as subjects; state the three parallel conditions (phenomenological, cognitive, coordinative) while explicitly flagging that mapping the three opening adjectives one-to-one onto those conditions is an unconfirmed interpretive reading; explain refactoring on the numeracy model (Peters et al., 2006; Reyna & Brainerd, 2023) rather than Ong's media theory; introduce the Mobius-like platform topology (Stark & Vanden Broeck, 2024, p. 16, attributing to Stark and Pais, 2020 and Watkins and Stark, 2018) and coordinative cooptation (conversion, joinder, retained terms); explain why algorithmacy is not legibility; enforce the strict boundary of zero consciousness, sentience, or mind claims about AI, platforms, or organizations.
- Upstream links: Stage 3 Section 1, HANDOFF_03 Open Problems 5 and 6.

### 5. Diagnosing Moral Standing Through the Three Parallel Conditions
- Job: Apply the phenomenological, cognitive, and coordinative conditions directly to Jaeger and Bosten (2026). Show how the survey operates in a representational literate register (discrete verbal labels on screen), how fuzzy-trace categorical gist explains the reversal between harm-avoidance Likert ratings and zero-sum life-saving triage (Reyna & Brainerd, 2023; Peters et al., 2006), and how the Theory of Dyadic Morality and contractualism both omit interested third-party platform mediation (H. M. Gray et al., 2007; K. Gray & Wegner, 2009; K. Gray et al., 2012; Schein & Gray, 2018).
- Upstream links: C1, C2, C6, C26, T1, T2, T5, Stage 3 Sections 3.2 and 3.3, HANDOFF_03 Open Problems 1, 2, and 6.

### 6. Siri, Contemporary AI Interfaces, and Conditional Triadic Scope
- Job: Examine Siri as the study's sole AI target (11.16 percent unfamiliarity; pooled with tree and rock; high PCA mean 5.25 versus low sentience 2.83 and sociomoral agency 1.75; negative partial PCA slope -0.181 reflecting suppression against bivariate r = +0.034 and PCA-sentience r = .494, alongside negative bivariate life-saving correlation r = -0.161). Contrast Siri with verified multi-AI evidence (Colombatto & Fleming, 2024; Ladak et al., 2024; Pauketat & Anthis, 2022; Bigman & Gray, 2018; Shank et al., 2019; Harris-Watson et al., 2026; plus contextual moral-circle studies by Jaeger & Wilks, 2023; Jaworska & Tannenbaum, 2021; Potocka & Bielecki, 2023; Waytz et al., 2010, 2019). Apply the conditional triadic test of conversion, joinder, and retained terms: absent inside the static survey item itself, active in live commercial AI deployment and in Toloka's crowd-work recruitment.
- Upstream links: C25, S10, S11, T3, T4, Stage 3 Sections 3.4 and 3.5, HANDOFF_03 Open Problems 3, 4, and 5.

### 7. Analogical Lab Grounding and the Legibility Boundary
- Job: Present the commit-pinned Algorithmacy Lab evidence strictly as in silico structural analogies over small 3-node Boolean systems, with an explicit validation gap and zero consciousness claims. Cover the systematic review of IIT beyond consciousness (Algorithmacy Lab, 2026f) and the Lean 4 Mind and World formalization (Algorithmacy Lab, 2026h); legibility illusion, persuasive rationalization, and framing effects (Algorithmacy Lab, 2026a, 2026b, 2026e) with triad-exit zero-integration regimes explicitly flagged as non-remedies; asymmetric cooption (Algorithmacy Lab, 2026c, using summary.json 35.9 percent for XOR at (0.75, 1.00) and separating Boolean exclusion from essay cooptation); intent specification and idempotent integration (Algorithmacy Lab, 2026g); counterfactual accountability divergence (Algorithmacy Lab, 2026d); and the continuous slider tension in Wave 191 against numeracy-based refactoring (Algorithmacy Lab, 2026i).
- Upstream links: Stage 3 Sections 2 and 3.5, HANDOFF_03 Open Problem 5.

### 8. Comparative Synthesis: Dyadic Attribution Versus Triadic Governance
- Job: Present the eight-row comparative table contrasting Jaeger and Bosten's documented and inferred framing against the proposed algorithmacy framing (with end-of-sentence parenthetical citations only). Follow with plain-prose recommendations on what algorithmacy should integrate, revise, and reject.
- Upstream links: Stage 3 Sections 4 and 5, HANDOFF_03 Open Problems 1-5.

### 9. Propositions, Objections, and Open Questions
- Job: State four testable propositions; answer four likely objections plainly in first person (anthropomorphism/consciousness drift, collapse into legibility, media determinism, lab overreach and methodological fairness); pose three open empirical and formal questions incorporating Stage 2's three unresolved technical items (OpenAlex 9 citing works under HTTP 429, item-level EFA loading matrices, and covariance-adjusted slope z-test matrices); end on what Jaeger and Bosten's work accomplishes and where its boundary lies (without a grade); include the verbatim AI-assistance disclosure placeholder.
- Upstream links: Stage 3 Sections 6 and 7, HANDOFF_03 Open Problems 5 and 6.

### 10. References
- Job: Strictly alphabetical APA 7 reference list with 100 percent one-to-one parity against in-text citations, using only Stage 2 VERIFIED FULL TEXT READ and ABSTRACT ONLY sources (23 external sources) plus 9 commit-pinned Algorithmacy Lab entries (32 references total).
- Upstream links: Stage 2 Section 9.1 and 9.2, Stage 3 Section 2.
