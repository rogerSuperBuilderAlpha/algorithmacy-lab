# Stage 5 Audit and Adversarial Red-Team Review: campagner-complementarity-review

Project: /workspace/campagner-complementarity-review/
Target manuscript: pipeline/04_MANUSCRIPT.md (SHA-256 prefix 2d5203b4; 10,878 words total, 9,987 words before References)
Mode: book-review (full effort, Substack audience; item 1 of 5 in alphaXiv set)
Primary source: Campagner, Cabitza, and Crupi (2026), arXiv:2610.27965v1, PDF prefix 9edbe8f8, reading-order page-marked text prefix 06b97687
Audit date: December 31, 2026 (America/New_York)
Auditor: Manuscript Auditor (Stage 5, independent)

## Executive Verdict and Summary Counts

Verdict: REVISE

Finding counts by severity (hygiene and style reported separately):
- CRITICAL: 0
- MAJOR: 4 (all 4 in Citations and Reference Metadata: M1, M2, M3, M4)
- MINOR: 6 total (4 in Citations, Quotations, Math, and Table Citation Placement: m1, m2, m3, m4; 0 in Prose Hygiene; 2 in Substack Style: s1, s2)

The manuscript is mathematically sharp, fair to Campagner, Cabitza, and Crupi (2026), faithful to Roger Hunt's December 19, 2026 definitions of oracy, literacy, and algorithmacy, and completely clean on automated prose hygiene (clean_prose.py --inspect reports 0 flags; 0 em dashes; 0 en dashes; 0 body bold outside Keywords). All 41 substantive quotations (40 primary-source spans plus 1 Stark and Vanden Broeck 2024 p. 16 quotation, and the 1 corrected label span) are verified verbatim, all Table II cell counts and recomputed accuracies match the printed PDF to the last digit, and all 12 Algorithmacy Lab entries at commit 1e41b0c3 match their raw GitHub JSON/Markdown files to four decimal places.

Revision is required because independent Crossref, arXiv, and publisher-byline verification exposed four MAJOR bibliographic errors in the References list that were inherited from Stage 2: a wrong surname and missing diacritic in Schemmer et al. (2022) (M1), a wrong title and wrong volume number in Peracchio et al. (2025) (M2), a wrong title in Ferrario et al. (2026) (M3), and a wrong author list omitting senior author Andrea Cherubini in Reverberi et al. (2022) (M4). Six MINOR items should be resolved in the same revision pass: four small metadata omissions/slips in References (m1), an APA 7 Section 8.31 normalization note for the printed en dash in Reference [3] (m2), upgrading the Theorem 3 Case 7 counterexample on L61 so it also satisfies Conditional Independence from Section III's default setting (m3), removing the narrative-year citation from the Table 1 header at L137 (m4), shortening two front-loaded Because sentences over 40 words (s1), and tightening mild process/evaluative wording on L17 and L180 (s2).

## Verified Input Hashes (8-Character Prefixes)

| File | Expected Prefix | Observed Prefix | Status |
| --- | --- | --- | --- |
| pipeline/00_BRIEF.md | 0b27cc01 | 0b27cc01 | MATCH |
| pipeline/01_DECONSTRUCTION.md | ea819cd6 | ea819cd6 | MATCH |
| pipeline/02_RESEARCH_SYNTHESIS.md | 646aeb40 | 646aeb40 | MATCH |
| pipeline/03_ALGORITHMACY_ANALYSIS.md | b8be02c0 | b8be02c0 | MATCH |
| pipeline/03b_OUTLINE.md | 4ca1c495 | 4ca1c495 | MATCH |
| pipeline/04_MANUSCRIPT.md | 2d5203b4 | 2d5203b4 | MATCH |
| pipeline/HANDOFF_04.md | a33f9b98 | a33f9b98 | MATCH |
| source/campagner_2026_complementarity.reading-order.page-marked.txt | 06b97687 | 06b97687 | MATCH |
| source/campagner_2026_complementarity.pdf | 9edbe8f8 | 9edbe8f8 | MATCH |

## 1. Citations and Reference Audit

### Parity, Ordering, and Live URL Checks
- One-to-one parity: 35:35 exact match (35 unique cited keys in body, 35 entries in References; 0 uncited references; 0 missing references).
- Reference list alphabetical order: PASS (all 35 entries sorted alphabetically; Algorithmacy Lab 2026a through 2026l follow strict title alphabetical order under APA 7 Section 9.47).
- Multi-work parenthetical alphabetical order (APA 7 Section 8.12): PASS (0 ordering errors across all multi-work parentheticals).
- End-of-sentence placement: PASS in all prose paragraphs and table cells; 1 exception at L137 in the Table 1 column header (writer-flagged; logged below as m4).
- Live URL check: 0 HTTP 404s across all 35 URLs (all 12 GitHub raw files at commit 1e41b0c3 returned HTTP 200; all 20 DOI entries resolved via Crossref HTTP 200; all 3 arXiv entries resolved via arXiv API HTTP 200; publisher HEAD requests returned 200 on arXiv, Frontiers, AAAI, Nature, and NeurIPS, and standard bot-filter 403s on ACM, Elsevier, APA, Sage, Wiley, Science, and PNAS).
- Source-depth compliance: All 9 ABSTRACT ONLY works (Cabitza et al., 2023; Dawes et al., 1989; Dietvorst et al., 2015; Ghassemi et al., 2021; Grove et al., 2000; Peracchio et al., 2025; Peters et al., 2006; Reverberi et al., 2022; Steyvers et al., 2022) stay strictly within their verified abstracts. Zero METADATA ONLY or UNVERIFIED works appear in References.

### Algorithmacy Lab Verification (Commit 1e41b0c3, 12 of 12 Verified)
All 12 files in rogerSuperBuilderAlpha/algorithmacy-lab at commit 1e41b0c3 were fetched directly from raw.githubusercontent.com without cloning. No unmerged PRs or AI-drafted memos are cited. Every cited path, metric label, wave number, and numeric value matches the raw file:
- 2026a (ai_explanation_rationalization_and_human_trust_in_triads/results/summary.json): 90 systems; post_hoc_persuasive_rationalization alpha_H 0.647866 to 0.449427 (0.6479 to 0.4494) and support_PURE_AI 0.0 to 0.490895 (0.0000 to 0.4909). VERIFIED.
- 2026b (ai_uncertainty_calibration_and_abstain_fallback_in_triads/results/summary.json): 90 systems; calibrated_disagreement_abstention alpha_H 0.7250 and E_pi_phi_s 0.1354; selective_human_escalation alpha_H 0.7192 and E_pi_phi_s 0.1784. VERIFIED.
- 2026c (algorithmic_opacity_and_human_observability_in_triads/results/summary.json): 90 systems; output-noise triad-exit regimes driving whole-triad integration to 0.0000. VERIFIED.
- 2026d (asymmetric_cooption_phase_diagram/results/summary.json): 50 systems; unilateral feedback 0.0000; XOR (0.50, 1.00) macro_triad_WSC_mass 1.0 (100.0%), XOR (0.75, 1.00) 0.358628 (35.9%); AND (0.75, 1.00) pi_TM 0.984266 (98.4%) and macro_triad_WSC_mass 0.852918 (85.3%). VERIFIED.
- 2026e (clinical_ai_diagnostic_triad_n4/results/summary.json): 4 nodes (Pt, Cl, AI, EHR), 75 cells, 15 extreme alert-override cells with phi4_pos_states = 0. VERIFIED.
- 2026f (pyphi2_cooptation_four_modes_mobius/results/summary.json): 6-unit network; pure_reason phi_2026_all1 0.774987 (0.7750); pure_threat and pure_blackmail 0.0000 with macro_controller_only true and ac_asymmetry_index +1.000; mobius_4way_equal 0.0000 with macro_controller_only true and ac_asymmetry_index 0.3086 (+0.309). VERIFIED.
- 2026g (counterfactual_accountability/results/summary.json): Wave 124; 24 systems; Spearman -0.3841; phi_s vs responsibility-gap correlation 0.1562. VERIFIED.
- 2026h (do_intervention_override_power/results/summary.json): Wave 107; hard do-interventions zero micro integration; soft override on AND at 0.25 rises from 0.0148 to 0.0996. VERIFIED.
- 2026i (explainability_disclosures_and_legibility_illusion_in_triads/results/summary.json): 90 systems; PERFORMATIVE_LEGIBILITY actual_share_H 0.6543 to 0.5306 and E_pi_phi_WC 0.0711 to 0.0000; LEGIBILITY_PLUS_DIRECT_COUPLING E_pi_phi_s 0.0000. VERIFIED.
- 2026j (hitl_rubber_stamp/FINDINGS.md): Verdict HUMAN_COMMIT_READ; committed read-write human joins major complex, rubber stamps stay out. VERIFIED.
- 2026k (intent_specification_and_idempotent_integration_in_triads/results/summary.json): 90 systems; INTENT_SPECIFICATION E_pi_phi_WC 0.1807 to 0.0682; IDEMPOTENT_INTEGRATION E_pi_phi_s to 0.0000. VERIFIED.
- 2026l (oracy_literacy_algorithmacy_phase_transition_in_triads/results/summary.json): Wave 191; continuous phase-transition sweep across 90 systems. VERIFIED.

### Citation Findings

Finding M1 (MAJOR) - Wrong surname and missing diacritic in Schemmer et al. (2022)
- Location: L244
- Original text: Schemmer, M., Hemmer, P., Nitsche, M., Kuhl, N., & Vossler, M. (2022). A meta-analysis of the utility of explainable artificial intelligence in human-AI decision-making. In *Proceedings of the 2022 AAAI/ACM Conference on AI, Ethics, and Society* (pp. 617-626). ACM. https://doi.org/10.1145/3514094.3534128
- Evidence: Crossref metadata for DOI 10.1145/3514094.3534128 lists the five authors as Max Schemmer, Patrick Hemmer, Maximilian Nitsche, Niklas Kühl, and Michael Vössing. The fifth author surname is Vössing (not Vossler), and the fourth author surname is Kühl. (Error was inherited from Stage 2.)
- Concrete revision: Schemmer, M., Hemmer, P., Nitsche, M., Kühl, N., & Vössing, M. (2022). A meta-analysis of the utility of explainable artificial intelligence in human-AI decision-making. In *Proceedings of the 2022 AAAI/ACM Conference on AI, Ethics, and Society* (pp. 617-626). ACM. https://doi.org/10.1145/3514094.3534128

Finding M2 (MAJOR) - Wrong title and wrong volume number in Peracchio et al. (2025)
- Location: L236
- Original text: Peracchio, L., Nicora, G., Parimbelli, E., Buonocore, T. M., Tavazzi, E., Bergamaschi, R., Dagliati, A., & Bellazzi, R. (2025). RelAI: Pointwise reliability assessment of machine learning predictions. *International Journal of Medical Informatics*, 199, 105857. https://doi.org/10.1016/j.ijmedinf.2025.105857
- Evidence: Crossref metadata for DOI 10.1016/j.ijmedinf.2025.105857 gives the title as 'RelAI: an automated approach to judge pointwise ML prediction reliability' and the volume as 197 (not 199). (Inherited from Stage 2.)
- Concrete revision: Peracchio, L., Nicora, G., Parimbelli, E., Buonocore, T. M., Tavazzi, E., Bergamaschi, R., Dagliati, A., & Bellazzi, R. (2025). RelAI: An automated approach to judge pointwise ML prediction reliability. *International Journal of Medical Informatics*, 197, 105857. https://doi.org/10.1016/j.ijmedinf.2025.105857

Finding M3 (MAJOR) - Wrong title in Ferrario et al. (2026)
- Location: L224
- Original text: Ferrario, A., Facchini, A., & Durán, J. M. (2026). *Human-AI complementarity: An epistemological approach* (arXiv:2601.09871). arXiv. https://arxiv.org/abs/2601.09871
- Evidence: arXiv API for 2601.09871 (submitted 2026-01-14, updated 2026-04-22) gives the exact title 'Epistemology gives a Future to Complementarity in Human-AI Interactions'. (Inherited from Stage 2.)
- Concrete revision: Ferrario, A., Facchini, A., & Durán, J. M. (2026). *Epistemology gives a future to complementarity in human-AI interactions* (arXiv:2601.09871). arXiv. https://arxiv.org/abs/2601.09871

Finding M4 (MAJOR) - Wrong author list omitting senior author Andrea Cherubini in Reverberi et al. (2022)
- Location: L240
- Original text: Reverberi, C., Rigon, T., Solari, A., Hassan, C., Cherubini, P., Antonelli, G., & the GI Genius CADx Study Group. (2022). Experimental evidence of effective human-AI collaboration in medical decision-making. *Scientific Reports*, 12, 14952. https://doi.org/10.1038/s41598-022-18751-2
- Evidence: Both Crossref (10.1038/s41598-022-18751-2) and the published Scientific Reports HTML byline list the main byline authors as Carlo Reverberi, Tommaso Rigon, Aldo Solari, Cesare Hassan, Paolo Cherubini, GI Genius CADx Study Group, and Andrea Cherubini (issue 12(1), article 14952). Giulio Antonelli is the first consortium member listed inside the GI Genius CADx Study Group rather than a standalone main byline author, and senior author Andrea Cherubini was omitted. (Inherited from Stage 2.)
- Concrete revision: Reverberi, C., Rigon, T., Solari, A., Hassan, C., Cherubini, P., GI Genius CADx Study Group, & Cherubini, A. (2022). Experimental evidence of effective human-AI collaboration in medical decision-making. *Scientific Reports*, 12(1), 14952. https://doi.org/10.1038/s41598-022-18751-2

Finding m1 (MINOR) - Five small bibliographic omissions or version-year mismatches in References
- Location: L214, L216, L232, L252, L256
- Original text and verified fixes:
  1. L214 (Cabitza et al., 2023): Title ends 'in medicine.' Crossref (10.1016/j.artmed.2023.102506) gives 'in medical diagnosis.' Revise to: '...Investigating human-AI collaboration protocols in medical diagnosis.'
  2. L216 (Campagner et al., 2026): Omits the printed PDF p. 1 and arXiv subtitle 'Formal conditions and empirical evidence for human-AI synergy'. Revise L216 to: 'Campagner, A., Cabitza, F., & Crupi, V. (2026). *When do humans and machines truly complement each other? Formal conditions and empirical evidence for human-AI synergy* (arXiv:2610.27965v1). arXiv. https://doi.org/10.48550/arXiv.2610.27965'
  3. L232 (Gu et al., 2024): Cites '(2024)' while pinning 'arXiv:2411.15594v6' and 'https://arxiv.org/abs/2411.15594v6'. arXiv API confirms v1 was posted 2024-11-23 and v6 was updated 2025-10-19. Under APA 7, either drop 'v6' to cite the 2024 base preprint ('(arXiv:2411.15594). arXiv. https://arxiv.org/abs/2411.15594') or update the year to '(2025)' across L103 and L232 if pinning v6. Dropping 'v6' preserves all in-text citations cleanly.
  4. L252 (Szymanski et al., 2025): Omits Crossref-verified page range '(pp. 952-966)'. Revise to: '...*Proceedings of the 30th International Conference on Intelligent User Interfaces* (pp. 952-966). ACM. https://doi.org/10.1145/3708359.3712091'
  5. L256 (Zheng et al., 2023): Omits Crossref-verified page range '46595-46623'. Revise to: '...*Advances in Neural Information Processing Systems*, 36, 46595-46623. https://doi.org/10.52202/075280-2020'

## 2. Quotations Audit

All 42 double-quoted spans in the body were extracted and checked programmatically against source/campagner_2026_complementarity.reading-order.page-marked.txt (FULL TEXT READ, prefix 06b97687) and /workspace/conceptualising-concepts-review/source/theory/stark_vanden_broeck_2024.txt (FULL TEXT READ):
- 34 substantive primary-source quotations from Campagner et al. (2026) (Q1-Q33, Q42): ALL 34 VERIFIED word-for-word at their exact cited page numbers (Q7 p. 3, Q11 p. 5, Q16 p. 6, Q25 p. 8 have only standard curly-to-straight apostrophe/quote normalization).
- 5 verbatim printed-slip spans from Campagner et al. (2026) (Q35 'enhables' p. 3, Q36 'Section 4' p. 6, Q38 'can relaxed' p. 6, Q39 'TFurther' p. 7, Q40 'agreement can achieved' p. 8): ALL 5 VERIFIED verbatim at exact cited pages. (Q37 'Section IV' is the manuscript's corrected Roman-numeral label, not a source quote.)
- 1 quotation from Stark and Vanden Broeck (2024, p. 16) (Q41 'Möbius-like topology with no inside or outside', L79): VERIFIED verbatim against stark_vanden_broeck_2024.txt p. 16.
- 1 verbatim bibliographic audit quotation of printed Reference [3] (Q34, L69, p. 9): VERIFIED except for an unnoted typographic normalization of the printed en dash in 'human[U+2013]ai' (U+2013) to a plain hyphen ('human-ai').

### Ruling on the En Dash in the Reference [3] Quotation (APA 7 Section 8.31)

Finding m2 (MINOR) - Unnoted en-dash normalization inside verbatim bibliographic audit quotation of Reference [3]
- Location: L69
- Original text: Printed Reference [3] on page 9 cites "A. Vaccaro, A. Almaatouq, and T. W. Malone, 'Synergistic human-ai interaction,' Proceedings of the National Academy of Sciences, vol. 121, no. 34, p. e2402287121, 2024" (Campagner et al., 2026, p. 9).
- Evidence and APA 7 Section 8.31 reasoning: Printed page 9 of the PDF and reading-order text reads 'Synergistic human[U+2013]ai interaction,' with an en dash (U+2013). Under APA 7 Section 8.31, silent alterations to quotations are limited to initial capitalization, terminal punctuation to fit syntax, and double-to-single inner quotation marks; changing internal punctuation generally requires indicating the alteration. Here, the project enforces a strict zero-en-dash house rule (SUBSTACK_PROSE_MODEL.md Section 8, Rule 2), so printing U+2013 is prohibited, yet L69 is conducting a character-level audit of a corrupted citation. Replacing the en dash with a hyphen is therefore required by house style, and adding a short parenthetical or prose note makes the normalization transparent under APA 7 Section 8.31.
- Concrete revision: Printed Reference [3] on page 9 cites "A. Vaccaro, A. Almaatouq, and T. W. Malone, 'Synergistic human-ai interaction,' Proceedings of the National Academy of Sciences, vol. 121, no. 34, p. e2402287121, 2024" (with the printed en dash in 'human-ai' normalized to a hyphen per house style) (Campagner et al., 2026, p. 9).

## 3. Mathematical and Empirical Data Audit

### Ruling 1: Theorem 3 Cases 7 and 8 Counterexample (L59-L61)
- Verdict: The manuscript's core mathematical finding is CORRECT (Theorem 3 Cases 7 and 8 are genuinely mathematically FALSE in the forward direction, even under Section III's full default setting). However, the specific counterexample printed on L61 sets p000 = 0, which violates Conditional Independence (CI) + HR + AR from Section III's default setting. Logged as m3 (MINOR).
- Independent algebraic check against PDF pp. 5-6: Theorem 3 states 'AR, BA imply Synergy under one of the following: ... 7) Pr(100) > Pr(010) and Pr(101) > Pr(011); 8) Pr(010) > Pr(100) and Pr(011) > Pr(101).' Under Case 7, AR2 (p101 > p100) combined with p100 > p010 gives p101 > p010 (HC, hence S1 under BA). Nothing in AR1 (p011 > p010), AR2 (p101 > p100), BA (p001 >= p110), p100 > p010, or p101 > p011 forces p011 > p100 (AC, needed for S2). Symmetrically, Case 8 guarantees AC (S2) but does not force HC (S1). Thus the authors' page 7 claim that Colorectal Endoscopy achieves synergy by 'aligning with Case 7 of Theorem 3' is indeed mathematically invalid.
- Why L61 needs a CI-compliant upgrade: In Section III (pp. 3-4), the default setting assumes Conditional Independence (CI), Human Reliability (HR: 0.5 < sens, spec < 1), and Algorithmic Reliability (AR: 0.5 < sens, spec < 1). Under CI + HR + AR, Pr(H != X, A != X) = p000 + p001 must be strictly positive. Setting p000 = p001 = 0 on L61 leaves a loophole for a referee to object that the counterexample falls outside the default setting. A CI-compliant counterexample closes that loophole completely.

Finding m3 (MINOR) - Theorem 3 Case 7 counterexample sets p000 = 0, violating CI + HR + AR
- Location: L61
- Original text: Set p010 = 0.05, p011 = 0.10, p100 = 0.15, p101 = 0.20, p111 = 0.50, and p000 = p001 = p110 = 0. Every single premise of Theorem 3 Case 7 holds: AR1 holds (0.10 > 0.05), AR2 holds (0.20 > 0.15), both Agreement and Beneficial Aversion hold (0 = 0), and Case 7 holds (0.15 > 0.05 and 0.20 > 0.10). Yet human accuracy is Pr(H = X) = 0.15 + 0.20 + 0.50 = 0.85, AI accuracy is Pr(A = X) = 0.05 + 0.10 + 0.50 = 0.65, and final team accuracy is Pr(F = X) = 0.10 + 0.20 + 0.50 = 0.80, which falls 5 percentage points below the human alone. Case 8 fails symmetrically when the 01x and 10x probabilities are swapped (AI = 0.85, Human = 0.65, Final = 0.80).
- Concrete revision: Set p000 = 0.0525, p010 = 0.03, p011 = 0.0675, p100 = 0.12, p101 = 0.1775, p111 = 0.5525, and p001 = p110 = 0 (realized by conditionally independent agents with sensitivity and specificity 0.85 for H and 0.65 for A). Every default-setting assumption (CI, HR, AR, and BL) and every premise of Theorem 3 Case 7 holds: AR1 holds (0.0675 > 0.03), AR2 holds (0.1775 > 0.12), both Agreement and Beneficial Aversion hold (0 = 0), and Case 7 holds (0.12 > 0.03 and 0.1775 > 0.0675). Yet human accuracy is Pr(H = X) = 0.85, AI accuracy is Pr(A = X) = 0.65, and final team accuracy is Pr(F = X) = 0.0675 + 0.1775 + 0.5525 = 0.7975, which falls 5.25 percentage points below the human alone. Case 8 fails symmetrically when the 01x and 10x probabilities are swapped (AI = 0.85, Human = 0.65, Final = 0.7975).

### Ruling 2: Agreement Holds in 0 of 7 Studies (L65)
- Verdict: VERIFIED against PDF Table II (p. 8).
- Evidence: Agreement requires Pr(001) = Pr(110) = 0. Independent recomputation of Table II shows nonzero non-agreement (001 + 110) counts in all 7 studies: MRI 1 + 11 = 12 of 1,548 (0.78%); ECG 1 + 0 = 1 of 840 (0.12%); X-Rays 10 + 16 = 26 of 288 (9.03%); HP 4 + 53 = 57 of 5,149 (1.11%); IL 3 + 10 = 13 of 4,480 (0.29%); UCEIS 52 + 15 = 67 of 4,336 (1.55%); Colorectal 245 + 173 = 418 of 10,580 (3.95%). Grand total N = 27,221; all 21 rounded accuracies (UJ, AI, SD) match Table II exactly.

### Ruling 3: UCEIS Cell Counts (L43, L47, L63, L65)
- Verdict: VERIFIED against PDF Table II (p. 8).
- Evidence: Printed UCEIS column is 000 = 182, 001 = 52, 010 = 345, 011 = 174, 100 = 141, 101 = 494, 110 = 15, 111 = 2,933 (sum = 4,336). Exact accuracies: UJ = 3,583/4,336 = 0.8263, AI = 3,467/4,336 = 0.7996, SD = 3,653/4,336 = 0.8425 (+1.61 pp over UJ). Non-agreement = 52 + 15 = 67 (1.55%), violating Theorem 1's Agreement requirement; BA = 52 - 15 = +37; HC = 494 - 345 = +149; AC = 174 - 141 = +33; AR1 violated (174 < 345). Every number in the manuscript is exact.

### Ruling 4: Two Different Meanings of AR (L67)
- Verdict: VERIFIED against PDF and reading-order text (pp. 4-7).
- Evidence: Programmatic scan of the full 10-page source finds exactly 14 occurrences of AR, AR1, or AR2: 1 use of AR on p. 4 defining 'Algorithmic Reliability (AR)', followed by 13 uses across pp. 5-7 for 'Appropriate Reliance' (6 uses of AR: 3 on p. 5, 2 on p. 6, 1 on p. 7; 4 uses of AR1: 2 on p. 5, 1 on p. 6, 1 on p. 7; 3 uses of AR2: 2 on p. 5, 1 on p. 6). The manuscript's description on L67 is completely accurate.

## 4. Coverage, Upstream Fidelity, and Theory Fidelity

- Coverage: All 8 sections, 2 tables, and 5 footnotes of Campagner et al. (2026) are reconstructed in order, with all 4 Stage 2 empirical rivals and 5 neighbor constructs preserved cleanly.
- Upstream fidelity: Claims match Stages 1, 2, and 3 without strength inflation or dropped caveats. The four MAJOR reference errors originated in Stage 2 and passed into Stage 4.
- December 19, 2026 definitions (L73): Exact match to ARCHITECTURE.md lines 423-429, stated with people as subjects (oracy, literacy, algorithmacy; competencies, interpretive moves, records of thought; refactoring rather than stacking; interpretive-reading caveat on L75).
- Algorithmacy vs legibility (L81, L93-L97, L154, L176): Kept strictly distinct throughout.
- Numeracy model (L77, L99, L158): Follows Peters et al. (2006, strictly within abstract) and Reyna and Brainerd (2023), explicitly rejecting Walter Ong's media-history model.
- Möbius form attribution (L79): Accurately quotes Stark and Vanden Broeck (2024, p. 16) ('Möbius-like topology with no inside or outside') and notes their credit to Stark and Pais and to Watkins and Stark. (The years 2020 and 2018 are omitted in prose to preserve 35:35 reference parity without adding unread references; logged as a sign-off choice for Roger.)
- Four-modality cooptation proposal (L107-L115, L170): Explicitly framed as Roger's own theoretical proposal building on Stark and Vanden Broeck (2024), bounded by conversion, joinder, and retained terms, with active discrimination (reason direct, threat and blackmail conditional on deployed hospital workflows, inspiration rejected for Table II).
- Zero consciousness, mind, or intent claims (L81, L107): Strict compliance; intent belongs solely to human parties and institutions as groups of people.
- Lab grounding (L81, L91, L97, L101, L117, L172): Pinned to commit 1e41b0c3, framed strictly as in-silico structural analogies across an explicit validation gap, with zero-integration endpoints explicitly rejected as triad exits rather than governance remedies.

## 5. Adversarial Red-Team Review (Ranked by Damage)

1. High Damage - Decision Theorist Pushback on the L61 Counterexample and Binary 0-1 Scope: A mathematical decision theorist will immediately notice that the L61 counterexample sets p000 = 0, which violates Conditional Independence + HR + AR from Section III's default setting. Fixing L61 per m3 eliminates this technical vulnerability completely. A decision theorist will also note that Campagner et al. explicitly scope their formalism to binary 0-1 accuracy as a tractable baseline; the manuscript handles this fairly on L125 and L174 by crediting Theorem 4 as an exact identity while marking asymmetric clinical loss as an open rival rather than a formal flaw.
2. Medium-High Damage - Authors' Pushback (Campagner, Cabitza, and Crupi) on Lab vs. Hospital Scope: The authors could object that Section VI explicitly disclaims controlled validation and uses retrospective experimental datasets without EHR logging or malpractice liability, so criticizing the model for omitting hospital cooptation (threat and blackmail) faults them for a context they did not study. The manuscript already anticipates this well on L87, L111-L115, and L168-L174 by keeping threat and blackmail strictly conditional on deployed workflows and targeting Section VII's governance recommendations.
3. Medium Damage - Philosopher of Science Pushback on In-Silico Boolean Analogies and Concept Stretching: A philosopher of science could question whether 3-to-6-node Boolean Phi models (Algorithmacy Lab, 2026a-l) do real explanatory work when clinical workflows are continuous, stochastic, and institutional, especially given Wave 124's negative correlation (-0.3841) with counterfactual attribution and Wave 191's tension with refactoring. The manuscript earns credibility by reporting those exact tensions openly on L81 and L172, though Roger should confirm he is comfortable with the density of 12 lab references in a single review.
4. Low-Medium Damage - Authors' Pushback on Printed Reference [3] and Preprint Status: Because arXiv:2610.27965v1 is an unrefereed preprint under review at IEEE THMS, the authors could note that missing proofs, copy-editing slips, and Reference [3] are draft artifacts likely to be fixed before publication. The manuscript already handles this appropriately by explicitly citing version 1 of the October 20, 2026 arXiv posting throughout (L13).

## 6. Prose Hygiene and Substack Style Audit (Reported Separately)

### Prose Hygiene (0 Findings - PASS)
- clean_prose.py --inspect on pipeline/04_MANUSCRIPT.md: total_flagged = 0 (exit code 0).
- Em dashes: 0. En dashes: 0. Spaced hyphens: 0. Double periods: 0.
- Bold in body prose: 0 (only Keywords: on L7).
- Formulaic 'not X, but Y': 0. Natural 'rather than' used cleanly (2.98 per 1,000 words, within late published band 1.62 to 3.72).
- Banned AI tells, hidden Unicode, subtitle in title: 0.

### Substack Style Match (3 MINOR Findings: m4, s1, s2)
Checked against /workspace/review-style-corpus/STYLE_GUIDE.md (controlling for this project), /workspace/academia-research-pipeline/SUBSTACK_PROSE_MODEL.md (including Section 8), and two book-review exemplars (causation-under-algorithmacy.md and epistemic-ecology-under-algorithmacy.md). Zero MAJOR style violations: no 'Below, I' roadmaps, no First/Second/Third objection labels, no editorial 'we', no staccato scene openings, no straw negations, no endings that grade the source, and opening follows the four-part late-review shape followed by a concrete hospital scene in Introduction.

Finding m4 (MINOR, writer-flagged) - Narrative-year citation in Table 1 column header
- Location: L137
- Original text: | Dimension | Campagner et al. (2026) Framing | Algorithmacy Framing | Discriminator or Evidence |
- Ruling: Under general APA 7 (Sections 7.12 and 8.11), a narrative author-year phrase in a column heading is grammatically permissible as a modifier, but under this project's house rule (end-of-sentence parenthetical citations only), L137 is the sole non-end-of-sentence citation in the manuscript. Every cell in that column already carries an end-of-sentence citation to Campagner et al. (2026).
- Concrete revision: | Dimension | Reliance-Pattern Framing | Algorithmacy Framing | Discriminator or Evidence |

Finding s1 (MINOR) - Two front-loaded 'Because' sentences exceeding 40 words
- Location: L33 (51 words) and L69 (46 words)
- Original text (L33): Because real users sometimes overturn shared human-AI consensus, the authors relax Agreement to Beneficial Aversion (BA), defined as Pr(001) >= Pr(110), requiring that "cases of negative algorithmic aversion (i.e., cases of the form 110) are rarer than positive ones (i.e., cases of the form 001)" (Campagner et al., 2026, p. 5).
- Concrete revision (L33): Real users sometimes overturn shared human-AI consensus, so the authors relax Agreement to Beneficial Aversion (BA), defined as Pr(001) >= Pr(110). That condition requires that "cases of negative algorithmic aversion (i.e., cases of the form 110) are rarer than positive ones (i.e., cases of the form 001)" (Campagner et al., 2026, p. 5).
- Original text (L69): Because the authors cite [3] on page 1 as a recent review showing that human-AI synergy is difficult to achieve, the intended source is almost certainly Michelle Vaccaro, Abdullah Almaatouq, and Thomas Malone's 2024 systematic review and meta-analysis in *Nature Human Behaviour* (Vaccaro et al., 2024).
- Concrete revision (L69): The authors cite [3] on page 1 as a recent review showing that human-AI synergy is difficult to achieve, which makes the intended source almost certainly Michelle Vaccaro, Abdullah Almaatouq, and Thomas Malone's 2024 systematic review and meta-analysis in *Nature Human Behaviour* (Vaccaro et al., 2024).

Finding s2 (MINOR) - Mild process-order phrasing on L17 and mild evaluative adjective on L180
- Location: L17 ('in order') and L180 ('a decisive empirical demonstration')
- Evidence: STYLE_GUIDE.md and SUBSTACK_PROSE_MODEL.md discourage process narration and evaluative grading adjectives about the source.
- Concrete revision (L17): Replace 'reconstructs the entire ten-page preprint in order' with 'reconstructs the ten-page preprint section by section' or 'reconstructs the ten-page preprint'.
- Concrete revision (L180): Replace 'a decisive empirical demonstration' with 'a direct empirical demonstration'.

## 7. Unverified Items and Scope Gaps

- Author-supplied proofs for Propositions 1-3 and Theorems 1-4 are not printed in arXiv:2610.27965v1 (verified only by independent algebra).
- Participant-level and case-level microdata behind Table II's 27,221 pooled decisions are not printed in the preprint.
- Nine cited secondary references were checked at ABSTRACT ONLY depth (Cabitza et al., 2023; Dawes et al., 1989; Dietvorst et al., 2015; Ghassemi et al., 2021; Grove et al., 2000; Peracchio et al., 2025; Peters et al., 2006; Reverberi et al., 2022; Steyvers et al., 2022) and are used strictly within their abstracts.
- Printed Reference [3] in Campagner et al. (2026, p. 9) remains unverified/non-existent on Crossref (HTTP 404); the manuscript properly cites the verified Vaccaro et al. (2024) *Nature Human Behaviour* article instead.

## 8. Sign-Off Items for Roger Hunt

- Replace the AI disclosure placeholder on L184 ('This review was drafted with AI assistance. [Roger to state his own review and changes]') before publication (logged here, not counted as a writer defect).
- Confirm the length: 9,987 words before References (10,878 total), which sits above the late published Substack band of 6,190 to 7,171 body words (Mental Capacities was 7,812).
- Decide whether L79 keeps the general attribution to Stark and Pais and Watkins and Stark without years (preserving 35:35 parity) or adds Stark and Pais (2020) and Watkins and Stark (2018) to References.
- Confirm keeping the four-modality cooptation account framed as your own proposal (L107-L115, L170) and the interpretive-reading caveat on L75.
- Confirm keeping all 12 Algorithmacy Lab analogical references and their scope caveats (L81, L91, L97, L101, L117, L172).
- Accept or replace the 9 ABSTRACT ONLY secondary sources and confirm the six open questions on L178.
- Confirm figure placeholders/captions will be added at Review Desk per 00_BRIEF.md.
