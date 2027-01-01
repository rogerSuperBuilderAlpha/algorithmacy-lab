# Stage 4 Outline: Kernohan (2026), Reasoning about risk and the Sure-thing Postulate

- Project: kernohan-surething-review
- Mode: book-review (full effort)
- Title (no subtitle): Risk and the Sure-thing Postulate Under Algorithmacy
- Target length: about 6,600 body words (excluding References) across 7 main sections and 12 total headings (including 5 subsections), inside the STYLE_GUIDE.md band (6,190 to 7,171 body words; 9 to 17 headings)
- Primary source: Kernohan, A. (2026). Reasoning about risk and the Sure-thing Postulate. *Economics & Philosophy*, 1-19. Advance online publication. https://doi.org/10.1017/S0266267126100868
- Lab commit pin: 1e41b0c3669844f88dad537db72a54a21f74d71d

## Section-by-Section Plan and Upstream Claim Mapping

### Front Matter (about 160 words)
- Title: Risk and the Sure-thing Postulate Under Algorithmacy
- Byline: Roger B. Hunt III, Bentley University (regorhunt02052@gmail.com)
- Four-part opening paragraph: field generalization on decision theory and the Sure-thing Postulate; summary of Kernohan's 2026 argument; scope of the review; what transfers to algorithmacy and where the static literacy frame stops.
- Plain Keywords line (no bold).
- Upstream links: C1, C2, C3, C8, C27, C31, C32, C34.

### Section 1: Static Lotteries in a Mediated World (about 650 words)
- Concrete opening scene: a retail investor or courier reading summary metrics on an automated platform dashboard whose rules shift between interactions.
- Introduce Kernohan's paper and central thesis: Savage's Sure-thing Postulate (P2) undercuts holistic summary statistics as defeasible reasons in rational choice.
- Define oracy, literacy, and algorithmacy using Roger Hunt's December 19, 2026 definitions with people as subjects in parallel frames across phenomenological, cognitive, and coordinative conditions (marking adjective-to-condition alignment as interpretive).
- State the numeracy refactoring model (Peters et al., 2006; Reyna & Brainerd, 2023) against Ong-style media determinism, credit the Möbius organizational form with the three-way citation (Stark & Pais, 2020, p. 49; Stark & Vanden Broeck, 2024, p. 16; Watkins & Stark, 2018, p. 65), state that algorithmacy is not legibility, and block any attribution of minds or intent to AI systems.
- Upstream links: C1, C2, C3, C4; Stage 3 Section 1.

### Section 2: Reconstructing Kernohan's Case Against the Sure-thing Postulate (about 1,150 words)
- Overview of Kernohan's six-section structure and 15 tables, verified visually against rendered PDF pages.
- Subsection 2.1: From Financial Analysts to Ordinal Ranks
  - Reconstruct the Allais gambles (Table 1, p. 3), Savage's normative reading of independence (pp. 3-4), and the distinction between outweighing reasons and undercutting reasons (p. 4).
  - Reconstruct the financial-analyst scenario using expected value, standard deviation, and coefficient of variation (Table 2, p. 5) and Carnap's Principle of Total Evidence (pp. 6-7; Carnap, 1947, pp. 138-139).
  - Trace the shift from ratio-scale dollars to ordinal preference ranks (Table 3, p. 8), second-order preferences over distributions of relative frequencies (Tables 4-5, pp. 9-11), and defeasible tradeoffs between modes and medians (Tables 6-8, pp. 12-13).
- Subsection 2.2: The Mode and Median Counterexamples
  - Reconstruct Kernohan's formal statement of P2 (p. 14), rewritten Allais Table 9 (p. 15), and the two static counterexamples verified directly against the rendered PDF pages: Table 10 (p. 16, 12 tickets, Mode(f) = 4th, Mode(g) = 1st, Mode(f') = 2nd, Mode(g') = 3rd) and Table 13 with Tables 14-15 (pp. 17-18, 15 tickets, Median(f) = 4th, Median(g) = 3rd, Median(f') = 4th, Median(g') = 5th).
  - State Kernohan's closing dilemma (pp. 18-19) and Footnote 3 conjecture on extreme outcomes (p. 17, fn. 3).
- Upstream links: C1-C15, C17-C39.

### Section 3: Technical Audit: What Holds and What Fails (about 900 words)
- Fair credit: Tables 10 and 13 stand as valid static counterexamples on finite one-shot lotteries, and the outweighing-versus-undercutting distinction (p. 4) is analytically productive.
- Three refuted technical claims:
  - C16 (p. 7, fn. 2): the candy-bowl example subtracts identical counts from unequal bowl sizes (10 vs 5) instead of normalizing on a common 10-ticket state space (B1 = 7G/3R vs B3 = 8G/2R), where sure-thing cancellation selects B3.
  - C40 (p. 18, fn. 4): the general median-violation recipe preserves Median(f) < Median(g) rather than producing equality, reverses the required inequality on f' and g', and omits the cumulative-distribution crossing condition.
  - N1 (p. 14): Kernohan counts six postulates in Savage, whereas Savage (1954, p. vii and endpapers) presents seven postulates (P1 through P7, with P7 governing infinite-consequence acts).
- Additional formal slips: omitting Savage's constant-act definition of consequence preference (N2; Savage, 1954, p. 25), adding a pointwise state quantifier to P2 on p. 14 (N4), conflating P2 with the broader Sure-Thing Principle that motivates both P2 and P3 (Baccelli & Hartmann, 2023), and minor editorial slips (p. 17 'highest Mode' misprint for Median; p. 15 'Table 5' for Table 9; p. 8 'G4 over G2' for G4 over G3).
- Strict epistemic boundaries: no quotation or claim drawn from Hausman (2011, p. 8) and no endorsement of unchecked 1952 Paris colloquium participant counts.
- Upstream links: C16, C30, C31, C32, C40; Stage 2 N1-N4, T1-T13.

### Section 4: Beyond Static Tables: Ambiguity, Sequential Choice, and Gist (about 1,350 words)
- Subsection 4.1: Known Tickets Versus Ellsberg Ambiguity
  - Contrast Kernohan's completely enumerated ticket tables (Tables 1, 10, 13) and Carnap's Principle of Total Evidence with Ellsberg's distinction between risk and ambiguity (Ellsberg, 1961) and Wakker's synthesis of risk and ambiguity models (Wakker, 2010).
- Subsection 4.2: Dynamic Dominance Costs
  - Present the sequential-choice defense of independence and the Sure-Thing Principle: consequentialist decision-tree foundations (Hammond, 1988), dynamic-choice tensions (McClennen, 1990), diachronic Dutch-book arguments (Steele, 2010), ordering versus independence relaxations (Seidenfeld, 1988), and Briggs's proof that violating the Sure-Thing Principle under Buchak's Risk-Weighted Expected Utility exposes decision-makers to strictly dominated strategies in sequential choice (Briggs, 2015; Buchak, 2013), alongside Pettigrew's expected-utility defense (Pettigrew, 2015) and Thoma's dynamic-choice critique (Thoma, 2019).
- Subsection 4.3: Fuzzy-Trace Gist and the Allais Hinge
  - Use Reyna and Brainerd (2023, Box 3) and Peters et al. (2006) to show that human Allais choices track categorical gist (some versus none) and ordinal gist interacting with objective numeracy rather than literal mode or median counting, alongside Mongin (2019) on Allais's normative framing and Dietrich, Staras, and Sugden (2020) on Savage's error-correcting reasoning.
  - Establish why statistical literacy over static tables is not algorithmacy.
- Upstream links: C9-C15, C17-C20, C33-C38; Stage 2 Leads 1, 2, 4; Stage 3 Sections 3.3, 3.4, 3.6.

### Section 5: Risk Reasoning Inside an Algorithmic Triad (about 1,250 words)
- Infrastructural undercutting in a Möbius topology (Stark & Pais, 2020, p. 49; Stark & Vanden Broeck, 2024, p. 16; Watkins & Stark, 2018, p. 65): platforms exclude rival criteria from the interface before deliberation starts.
- Endogenous preference shaping: collapse of Kernohan's boundary between exogenous first-order outcome rankings and second-order distribution choices (pp. 10-11) when preference-learning feedback loops co-evolve both rankings and offered lotteries.
- Test Roger Hunt's four proposed cooptation modalities (reason primary; threat and blackmail conditional on exit penalties or logged choice history; inspiration ruled out for narrow lottery mechanics).
- Modest in-silico analogies on small 3-node and 6-unit Boolean models from Algorithmacy Lab (2026a through 2026h, commit 1e41b0c3669844f88dad537db72a54a21f74d71d): performative legibility (Wave 183), noise-only intent specification (Wave 190), phase-transition versus refactoring tension (Wave 191), unilateral versus asymmetric bilateral feedback (Wave 92), RLHF preference feedback (Wave 212), calibrated abstention versus overconfident override (Wave 214), counterfactual accountability nulls (Wave 124), and four-modes Möbius separation (6-unit study). Explicitly label every lab result as an in-silico analogy with an open empirical gap, and mark every 0.0000 endpoint as a possible triad exit rather than a remedy.
- Upstream links: C8, C22, C23, C27; Stage 2 Leads 3 and 5; Stage 3 Sections 2, 3.4, 3.5, 3.7.

### Section 6: Comparing the Literacy and Algorithmacy Framings (about 600 words)
- Synthesize what algorithmacy integrates (3 items), revises (2 items), and rejects (4 items) from Kernohan (2026).
- Present Table 1 with APA caption above the table and end-of-sentence citations only.
- Upstream links: Stage 3 Sections 4 and 5.

### Section 7: Open Questions and Conclusion (about 700 words)
- State five propositions and five open formal and empirical questions from Stage 3 Section 6.
- Answer two main objections (normative-versus-descriptive defense; defeasible-P2 rescue) directly.
- Include one plain first-person scope note (several secondary studies consulted through published abstracts with claims bounded strictly to those abstracts; no claims drawn from unread texts or unchecked 1952 counts; small Boolean models are analogies with an open empirical validation gap).
- Close on what Kernohan's article does (valid static ordinal counterexamples to P2 and an undercutting-reason distinction) and where its boundary lies (transparent fixed ticket spaces, one-shot static evaluation, and exogenous outcome rankings inside opaque, cooptive platform triads).
- Upstream links: Stage 3 Sections 6 and 7.

### Disclosure and References
- Disclosure copied byte-for-byte from /workspace/macomber-anatomy-of-disillusion-review/pipeline/06_FINAL.md.
- APA 7 References list in APA 9.45 order with 1:1 parity.
