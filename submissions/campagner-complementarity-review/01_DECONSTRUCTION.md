# Stage 1 Deconstruction: Campagner, Cabitza, and Crupi (2026)

Project: /workspace/campagner-complementarity-review/
Mode: book-review (a single paper reviewed for a Substack audience), full effort
Stage: 1 (Deep Reader)
Prepared: December 31, 2026 (ET)

Label key: QUOTE marks verbatim source wording with its page. SOURCE marks a statement drawn from the source or its metadata. LAB marks material read from rogerSuperBuilderAlpha/algorithmacy-lab. INFERENCE marks a reading or computation by Stage 1. PROPOSAL marks a suggestion for later stages.

Formatting note: The paper prints en dashes inside compounds such as "human" and "AI" joined by a dash, and spaced em dashes in a few sentences. To keep this file free of dashes, every quotation below is taken from a span that contains no dash, and printed dashes elsewhere are rendered as plain hyphens. Quotations are checked by script against the reading-order text with whitespace and line-break hyphenation normalized.

## 1. Bibliographic Record

SOURCE:
- Authors: Andrea Campagner (Department of Informatics, Systems and Communication, University of Milano-Bicocca, Milan, and IRCCS Ospedale Galeazzi Sant'Ambrogio, Milan), Federico Cabitza (Department of Informatics, Systems and Communication, University of Milano-Bicocca, Milan, and Digital Health and Wellbeing Center, Fondazione Bruno Kessler, Trento), and Vincenzo Crupi (Department of Philosophy and Education Sciences, University of Turin) (p. 1).
- Full title: When Do Humans and Machines Truly Complement Each Other? Formal Conditions and Empirical Evidence for Human-AI Synergy (p. 1).
- Title with subtitle dropped, for the review: When Do Humans and Machines Truly Complement Each Other?
- APA 7 reference, subtitle dropped: Campagner, A., Cabitza, F., & Crupi, V. (2026). *When do humans and machines truly complement each other?* (arXiv:2610.27965v1). arXiv. https://doi.org/10.48550/arXiv.2610.27965
- Version: arXiv:2610.27965v1 [cs.AI], stamped 20 Oct 2026 (p. 1). The arXiv API gives submission at 2026-10-20T10:09:59Z, which is 6:09 AM ET on October 20, 2026.
- DOI: 10.48550/arXiv.2610.27965, confirmed through DataCite, which lists the three authors, 2026, and the arXiv non-exclusive license.
- Status: preprint. The arXiv comment reads: "This work has been submitted to, and is currently under review at, IEEE Transactions on Human-Machine Systems for possible publication. Copyright may be transferred without notice". The running header reads "IEEE TRANSACTIONS ON HUMAN-MACHINE SYSTEMS, VOL. X, NO. X, MARCH 2026" (pp. 1-10). SOURCE: cite as the October 2026 arXiv preprint, not as a journal article.
- License: arXiv.org perpetual, non-exclusive license, http://arxiv.org/licenses/nonexclusive-distrib/1.0/ (saved abstract page and DataCite). Keep source/ local.
- Length: 10 PDF pages; printed page numbers equal PDF page numbers.
- Index terms: "Human-AI Synergy, Human-AI Complementarity, Human-AI Interaction, Reliance Patterns, Metacognition, Dominance Trap" (p. 1).

### Source File Hash Checks

| File | Expected prefix | Computed SHA-256 | Result |
| --- | --- | --- | --- |
| source/campagner_2026_complementarity.pdf | 9edbe8f8 | 9edbe8f8d4f9e81abbb049baa0a47ac41534a1dc7b0743141ca809381e9917c8 | MATCH |
| source/campagner_2026_complementarity.page-marked.txt (layout) | 1509011d | 1509011dd12b05a2939b021e7ed3fa9db586171b2702bf9a9dc113ce2e75393a | MATCH |
| source/campagner_2026_complementarity.reading-order.page-marked.txt | 06b97687 | 06b9768796a7f6d600b5aa85c533a03176e76b831add38de72c4830581af5f5d | MATCH |
| source/arxiv_2610.27965_abs.html | none given | df0d8b2d04b39ed000ca0f1d953d5f924e6b50021090f621ad7d5979cfe1c0ec | recorded |
| source/campagner2026complement.md (context card, not evidence) | none given | 8e72e9061f7f94d4b840b985e592ca2ea198db1e4c34a8cb89d37a34138f6e07 | recorded |
| pipeline/00_BRIEF.md | 0b27cc01 | 0b27cc011b9e7bdcd912ed8151653d1a6e16125d739bbc7668b2b1210359ca29 | MATCH |

SOURCE: Theory files read for grounding: stark_vanden_broeck_2024_unimore.pdf (07f909bd...) and its text extract (96ed578f...), reyna_brainerd_2023_europepmc.xml (abc78429...), peters_2006_pubmed_abstract.xml (27a42136..., ABSTRACT ONLY).

## 2. Coverage Log

SOURCE: 10 of 10 pages read cover to cover from the reading-order text, with every page also rendered from the PDF and inspected as an image to confirm formulas, table cells, and footnotes that the text extraction displaced.

| Unit | Pages | Read |
| --- | --- | --- |
| Title, authors, arXiv stamp, running header | 1 | yes |
| Abstract and Index Terms | 1 | yes |
| Author affiliations | 1 | yes |
| I. Introduction | 1-2 | yes |
| II. The Formal Framework | 2-3 | yes |
| II.A Reliance Patterns | 3 | yes |
| III. The Default Setting | 3-4 | yes |
| III.A Combination rules and baseline performance | 4 | yes |
| IV. Beyond Automation: A Condition for Synergistic Interaction | 4-5 | yes |
| IV.A Appropriate Reliance and Synergy: an Alternative Characterization | 5-6 | yes |
| V. Cognitive and Metacognitive Correlates of Human Correction | 6 | yes |
| VI. Empirical Illustration: Clinical Case Studies | 6-7 | yes |
| VI.A Results | 7 | yes |
| VII. Discussion and Implications for the Design of AI-Based Decision Support | 8-9 | yes |
| VIII. Conclusion | 9 | yes |
| References [1]-[44] | 9-10 | yes |
| Table I (reliance patterns) | 4 | yes |
| Table II (pattern counts and accuracies) | 8 | yes |
| Footnotes 1-5 | 3, 4, 7, 8 | yes |

Counts:
- Pages: 10 of 10.
- Sections and subsections: 8 numbered sections and 4 subsections, 12 of 12 read; with front matter, tables, footnotes, and references, 19 of 19 units read.
- Tables: 2 of 2 (Table I, p. 4; Table II, p. 8). Figures: none in the paper.
- Footnotes: 5 of 5 (note 1 on p. 3, note 2 on p. 4, notes 3 and 4 on p. 7, note 5 on p. 8).
- Formal items: 26 registered in Section 5 (19 definitions or assumptions, 3 propositions, 4 theorems).
- Empirical results: 7 case studies, with 8 pattern counts and 3 accuracies each in Table II.
- References: 44 of 44 listed; all 44 are cited in the text.
- Appendix: none. Proofs: none printed; the paper says "we now prove our main results concerning Synergy" (p. 5) but prints no proofs.

## 3. Structural Reading and Outline

### 3.1 Classification

SOURCE: A formal and empirical research paper in human-machine systems. It builds a non-parametric probabilistic framework for binary human-AI decisions, states conditions for synergy, and illustrates them with seven clinical datasets drawn from earlier studies.

### 3.2 What the work is about as a whole

SOURCE: The paper asks when a human and an AI, whose judgments are both available and combined into a final decision, reach a final decision more accurate than either alone (p. 1). It answers with reliance patterns, the eight joint correctness configurations of the unsupported human judgment, the AI support, and the supported final decision (p. 3). Its central claim is that synergy depends on how disagreements are resolved: on Human Correction and Algorithmic Correction (pp. 4-5). It then relates these conditions to appropriate reliance (pp. 5-6), to metacognition (p. 6), and to seven clinical case studies, three of which show synergy (pp. 6-7), and draws design implications (pp. 8-9).

### 3.3 Outline in order

1. Abstract (p. 1). SOURCE: States the question, the reliance-pattern framework, necessary and sufficient conditions based on Human and Algorithmic Correction, seven clinical case studies, the "dominance trap," and the persistence of synergy under cognitive biases given functional de-correlation of errors.
2. I. Introduction (pp. 1-2). SOURCE: Two longstanding inquiries, how human judgment compares with algorithmic outcomes and when combining them yields superior accuracy; the second is less understood (p. 1). Three strands: deferral or learning to defer [7]-[10], Bayesian combination models [11]-[13], and model-free probabilistic analyses [14], [15] (pp. 1-2). The paper contrasts delegation, where one agent produces the final judgment, with judgment integration or co-agency (p. 2). It states two contributions: a framework based on reliance patterns, and sets of formal conditions with empirical illustrations (p. 2).
3. II. The Formal Framework (pp. 2-3). SOURCE: Binary variables X (ground truth), H (human judgment), A (AI output), and F (final decision), with F produced by a situation-dependent combination function cS : H x A -> F (p. 2). These give 16 elementary possibilities (p. 3).
4. II.A Reliance Patterns (p. 3). SOURCE: Correctness variables UJ, AI, and SD define 8 reliance patterns, with the wildcard notation (for example, two wildcards followed by 1).
5. III. The Default Setting (pp. 3-4). SOURCE: Defines Algorithmic Advantage, Human Advantage, and Synergy (S1 and S2), and assumes Conditional Independence, Human Reliability, and Algorithmic Reliability. Adds Meehl's Postulate and Broken Leg (p. 4).
6. III.A Combination rules and baseline performance (p. 4). SOURCE: Agreement, Algorithmic Aversion, Full Automation, Diagnostic Skepticism, Diagnostic Alertness, and Proposition 1.
7. IV. Beyond Automation (pp. 4-5). SOURCE: Defines Human Correction and Algorithmic Correction, states Theorem 1, defines Beneficial Aversion, states Theorem 2, and states Propositions 2 and 3.
8. IV.A Appropriate Reliance and Synergy (pp. 5-6). SOURCE: Formalizes Appropriate Reliance (AR1, AR2) and states Theorem 3 with eight cases.
9. V. Cognitive and Metacognitive Correlates of Human Correction (p. 6). SOURCE: Interprets HC as a behavioral manifestation of metacognitive sensitivity, links it to confidence calibration, teaming intelligence, and theory of machine, and proposes measures for detecting synergy.
10. VI. Empirical Illustration (pp. 6-7). SOURCE: Seven clinical case studies under a human-first protocol; VI.A Results reports synergy in three of seven and introduces Theorem 4.
11. VII. Discussion (pp. 8-9). SOURCE: Synergy as a property of the interaction policy; the dominance trap; explanations as reliability metadata; functional de-correlation; training and computational combination rules; inhibition protocols; governance monitoring.
12. VIII. Conclusion (p. 9). SOURCE: Restates the tie between synergy and HC and AC, the dominance trap, and the design priority of calibrating interaction.
13. References (pp. 9-10). SOURCE: 44 entries.

### 3.4 Problems the work tries to solve

SOURCE:
- The conditions under which human-AI systems show synergy "are yet to be fully elucidated" (p. 1).
- Deferral work "focuses on a logic of delegation, where the final judgment is produced by only one of the two agents" (p. 1), while this paper addresses judgment integration (p. 2).
- Bayesian approaches focus on joint performance, so "the requirements for synergy emerge only as indirect byproducts of their parametric fits" (p. 2).
- Linear combination rules "assume fixed weights for each agent" and may miss case-by-case evaluation (p. 2).
- The no-free-lunch result in [15] shows synergy is generally impossible when the combination rule uses only overall accuracies (p. 2; note 1, p. 3).

## 4. Interpretive Reading: Key Terms in the Authors' Own Definitions

- Synergy or complementarity (p. 1): QUOTE: "their combination yields greater accuracy than either agent alone" (p. 1). Formal definition (p. 3): S1) Pr(F = X) > Pr(A = X) and S2) Pr(F = X) > Pr(H = X). SOURCE: S2 is called Human Augmentation and S1 AI Augmentation (p. 3).
- Reliance patterns (p. 3): SOURCE: defined "Based on the agreement between X and H, A, F", enumerating "the 8 possible truth outcomes" through the correctness variables UJ (Unsupported human Judgment), AI (AI judgement), and SD (Supported final Decision).
- Combination function (p. 2): SOURCE: cS : H x A -> F, "some (situation-dependent) combination function". Note 1 (p. 3) treats it as "a policy that is conditioned on S" that may be stochastic.
- Algorithmic Advantage (A-Adv) (p. 3): SOURCE: Pr(A = X) > Pr(H = X).
- Human Advantage (H-Adv) (p. 3): SOURCE: Pr(H = X) > Pr(A = X).
- Conditional Independence (CI) (p. 3): SOURCE: H and A independent given X; "an idealized setting in which neither the human nor the algorithm has access to the other's output at the time of producing H and A".
- Human Reliability (HR) and Algorithmic Reliability (AR) (pp. 3-4): SOURCE: sensitivity and specificity each strictly between 0.5 and 1.
- Meehl's Postulate (MP) (p. 4): QUOTE: "the algorithm outperforms the human in both detecting and rejecting the disease" (p. 4).
- Broken Leg (BL) (p. 4): QUOTE: "human judgment correctly identifies algorithmic errors" (p. 4).
- Agreement (Agr) (p. 4): SOURCE: If A = H, then F = A = H; equivalently Pr(001) = Pr(110) = 0.
- Human Correction (HC) (p. 4): SOURCE: Pr(A differs from X | F = H differs from A) > 1/2; equivalently Pr(101) > Pr(010) (p. 5). QUOTE: "the human is able to identify “broken leg” cases more often than fabricating exceptions" (p. 5).
- Algorithmic Correction (AC) (pp. 4-5): QUOTE: "when the final decision F follows the algorithm, it is able to correct human errors" (p. 5); equivalently Pr(011) > Pr(100).
- Beneficial Aversion (BA) (p. 5): SOURCE: Pr(F = X | H = A differs from F) >= 1/2; equivalently Pr(001) >= Pr(110). It relaxes Agreement by requiring that "cases of negative algorithmic aversion (i.e., cases of the form 110) are rarer than positive ones (i.e., cases of the form 001)" (p. 5).
- Appropriate Reliance (AR) (p. 5): QUOTE: "the extent to which users follow AI recommendations when they are correct and disregard them when they are incorrect" (p. 5). Formalized as AR1) Pr(011) > Pr(010) and AR2) Pr(101) > Pr(100).
- Dominance trap (pp. 1, 7): QUOTE: "a strong algorithmic advantage can paradoxically inhibit synergy by eroding human corrective intervention" (p. 1).
- Functional de-correlation (pp. 1, 7, 8): SOURCE: synergy can persist with cognitive biases "provided there is functional de-correlation between human and AI errors" (p. 1); in the X-rays case, "the human and AI outputs are effectively de-correlated on their respective errors" (p. 7).
- Metacognitive sensitivity (p. 6): QUOTE: "the capacity to monitor and evaluate one’s own confidence and the reliability of external sources" (p. 6). SOURCE: the printed sentence sets this phrase off with spaced dashes.
- Theory of machine (p. 6): QUOTE: "a practical understanding of how the AI system behaves, including its strengths, limitations, and typical failure modes" (p. 6).
- Inhibition protocols (p. 8): SOURCE: protocols that deliberately introduce cognitive friction, such as requiring users to judge before seeing the machine's advice, or AI abstention when broken leg cases are likely.

## 5. Register of Formal Conditions, Definitions, Propositions, and Theorems

SOURCE: Statements are transcribed from the rendered PDF pages, with printed dashes rendered as hyphens. No proofs are printed.

| ID | Item | Statement as printed | Page |
| --- | --- | --- | --- |
| F1 | Combination function | cS : H x A -> F | 2 |
| F2 | Reliance patterns and wildcard | 8 configurations of UJ, AI, SD; the wildcard symbol is "a shorthand for enumeration of patterns", with two wildcards followed by 1 corresponding to 001, 011, 101, 111 | 3 |
| F3 | Algorithmic Advantage (A-Adv) | Pr(A = X) > Pr(H = X) (i.e., Pr(∗1∗) > Pr(1 ∗ ∗)) | 3 |
| F4 | Human Advantage (H-Adv) | Pr(H = X) > Pr(A = X) (i.e., Pr(1 ∗ ∗) > Pr(∗1∗)) | 3 |
| F5 | Synergy | S1) Pr(F = X) > Pr(A = X) (i.e., Pr(∗ ∗ 1) > Pr(∗1∗)); S2) Pr(F = X) > Pr(H = X) (i.e., Pr(∗∗1) > Pr(1∗∗)) | 3 |
| F6 | Conditional Independence (CI) | H ⊥Pr A given X | 3 |
| F7 | Human Reliability (HR) | 0.5 < Pr(h given x), Pr(¬h given ¬x) < 1; implies 0.5 < Pr(H = X) = Pr(1 ∗ ∗) < 1 | 3 |
| F8 | Algorithmic Reliability (AR) | 0.5 < Pr(a given x), Pr(¬a given ¬x) < 1; implies 0.5 < Pr(A = X) = Pr(∗1∗) < 1 | 4 |
| F9 | Meehl's Postulate (MP) | Pr(x ∧ a) > Pr(x ∧ h), Pr(¬x ∧ ¬a) > Pr(¬x ∧ ¬h) | 4 |
| F10 | Broken Leg (BL) | Pr(x∧¬a∧h) > 0, Pr(¬x∧a∧¬h) > 0; equivalently Pr(10∗) > 0, Pr(01∗) > 0 | 4 |
| F11 | Agreement (Agr) | If A = H, then F = A = H; equivalently Pr(001) = Pr(110) = 0 | 4 |
| F12 | Proposition 1 | "Assume the default setting. If c satisfies Agr then Pr(F = X) > 0.25." | 4 |
| F13 | Algorithmic Aversion (AA) | F = f iff H = h | 4 |
| F14 | Full Automation (FA) | F = f iff A = a | 4 |
| F15 | Diagnostic Skepticism (DS) | F = f iff H = h ∧ A = a | 4 |
| F16 | Diagnostic Alertness (DA) | F = f iff H = h ∨ A = a | 4 |
| F17 | Human Correction (HC) | Pr(A ≠ X given F = H ≠ A) > 1/2; equivalently Pr(101) > Pr(010) [HC] | 4-5 |
| F18 | Algorithmic Correction (AC) | Pr(H ≠ X given F = A ≠ H) > 1/2; equivalently Pr(011) > Pr(100) [AC] | 4-5 |
| F19 | Theorem 1 | "Assuming Human and Algorithmic Correction, the Agreement property becomes a sufficient condition for Synergy. Similarly, assuming Agreement, Human and Algorithmic Correction are sufficient for Synergy. Conversely, Synergy and Agreement imply Human and Algorithmic Correction" | 5 |
| F20 | Beneficial Aversion (BA) | Pr(F = X given H = A ≠ F) ≥ 1/2; equivalently Pr(001) ≥ Pr(110) | 5 |
| F21 | Theorem 2 | "Assume Human Correction and Algorithmic Correction. Then Beneficial Aversion is sufficient for Synergy. The converse part of Theorem 1, however, does not hold." | 5 |
| F22 | Proposition 2 | "Assuming Algorithmic Advantage and Agreement, Human Correction is necessary and sufficient for Synergy. It is sufficient also if Agreement is replaced by Beneficial Aversion." | 5 |
| F23 | Proposition 3 | "Assuming Human Advantage and Agreement, Algorithmic Correction is necessary and sufficient for Synergy. It is sufficient also if Agreement is replaced by Beneficial Aversion." | 5 |
| F24 | Appropriate Reliance (AR) | AR1) Pr(011) > Pr(010); AR2) Pr(101) > Pr(100) | 5 |
| F25 | Theorem 3 | "AR, BA imply Synergy under one of the following: 1) Pr(100) = Pr(010); 2) Pr(101) = Pr(011); 3) Pr(100) > Pr(010) and Algorithmic Advantage; 4) Pr(010) > Pr(100) and Human Advantage; 5) Pr(011) > Pr(101) and Human Advantage; 6) Pr(101) > Pr(011) and Algorithmic Advantage; 7) Pr(100) > Pr(010) and Pr(101) > Pr(011); 8) Pr(010) > Pr(100) and Pr(011) > Pr(101)". Also: in results 3 and 5 (resp., 4 and 6), AR can be weakened to AR2 (resp., AR1). Under Agreement and one of conditions 1, 2, 7, or 8, Synergy implies AR. Under condition 7, Synergy can be relaxed to S2; under condition 8, to S1. | 5-6 |
| F26 | Theorem 4 | "Synergy is equivalent to the following conditions: Pr(101) − Pr(010) > Pr(110) − Pr(001), Pr(011) − Pr(100) > Pr(110) − Pr(001)" | 7 |

SOURCE: Note 2 (p. 4): "AA and FA always ensure that Pr(F = X) > 0.5, DS and DA only do so under a technical condition on the prevalence."

### Table I: Reliance Patterns (p. 4)

SOURCE: Columns are Human judgment (UJ), AI support (AI), Final decision (SD), Reliance pattern, Other formulations, and Facilitating Biases.

| UJ | AI | SD | Reliance pattern | Other formulations | Facilitating Biases |
| --- | --- | --- | --- | --- | --- |
| wrong (0) | wrong (0) | wrong (0) | detrimental reliance | / | automation complacency |
| wrong (0) | wrong (0) | right (1) | beneficial under-reliance | / | extreme algorithmic aversion |
| wrong (0) | right (1) | wrong (0) | detrimental self-reliance | Detrimental overriding | self-anchoring bias |
| wrong (0) | right (1) | right (1) | beneficial over-reliance | Correct adherence | algorithm appreciation |
| right (1) | wrong (0) | wrong (0) | detrimental over-reliance | Detrimental adherence | automation bias |
| right (1) | wrong (0) | right (1) | beneficial self-reliance | Corrective overriding | algorithmic aversion |
| right (1) | right (1) | wrong (0) | detrimental under-reliance | / | extreme algorithmic aversion |
| right (1) | right (1) | right (1) | beneficial reliance | / | confirmation bias (in later cases) |

## 6. Register of Empirical Results

### 6.1 Case studies (pp. 6-7)

SOURCE:
- Knee MRI Diagnosis (MRI): 12 radiologists, 120 knee lesions from the MRNet dataset, simulated AI; details in [30] (p. 7).
- Cardiologic ECG Evaluation (ECG): 21 medical professionals, 20 ECGs from ECG Wave-Maven, simulated AI; details in [30] (p. 7).
- Spinal X-Ray Diagnosis (X-Rays): 7 orthopedists, "detect traumatic thoraco-lumbar fractures 12 X-ray images", real AI; details in [31] (p. 7).
- Gastrointestinal Endoscopy Assessment: 274 medical professionals in three sub-studies, 30 cases each (HP, IL, UCEIS), simulated AI; details in [32] (p. 7).
- Colorectal Endoscopy Diagnosis: 21 endoscopists, 504 video clips, real-world AI tool; details in [33] (p. 7).
- Protocol: human-first; humans diagnose without support, then receive AI support, then make a final decision (pp. 6-7).
- Status: QUOTE: "the following analysis is not designed as a controlled experimental validation" (p. 6).

### 6.2 Table II: counts of reliance patterns (p. 8)

| Row | MRI | ECG | X-Rays | Endoscopy (HP) | Endoscopy (IL) | Endoscopy (UCEIS) | Endoscopy (Colorectal) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 000 | 82 | 168 | 4 | 363 | 460 | 182 | 1126 |
| 001 | 1 | 1 | 10 | 4 | 3 | 52 | 245 |
| 010 | 238 | 102 | 9 | 649 | 350 | 345 | 251 |
| 011 | 46 | 71 | 38 | 376 | 184 | 174 | 827 |
| 100 | 21 | 12 | 5 | 75 | 61 | 141 | 540 |
| 101 | 202 | 71 | 45 | 410 | 336 | 494 | 954 |
| 110 | 11 | 0 | 16 | 53 | 10 | 15 | 173 |
| 111 | 947 | 415 | 161 | 3219 | 3076 | 2933 | 6464 |
| UJ | 0.76 | 0.59 | 0.79 | 0.73 | 0.78 | 0.83 | 0.77 |
| AI | 0.80 | 0.70 | 0.78 | 0.83 | 0.81 | 0.80 | 0.73 |
| SD | 0.77 | 0.66 | 0.88 | 0.78 | 0.80 | 0.84 | 0.80 |

### 6.3 Reported findings (p. 7)

SOURCE:
- QUOTE: "Synergy emerged in only three out of seven studies: X-Rays, Endoscopy (UCEIS), and Endoscopy (Colorectal)." (p. 7)
- In the four failures (MRI, ECG, Endoscopy (HP), Endoscopy (IL)), Algorithmic Advantage held and Human Correction failed (p. 7).
- QUOTE: "while Algorithmic Correction (AC) held in every study, its presence alone was insufficient to guarantee synergy in the absence of HC" (p. 7).
- Endoscopy (UCEIS): synergy "(approx. 1.5% improvement)" with Human Advantage, HC, AC, and BA; a significant self-anchoring bias persisted (p. 7).
- Endoscopy (Colorectal): "a robust synergistic effect (approx. 3%)", with BA, Human Advantage, HC, AC, and full appropriate reliance, "aligning with Case 7 of Theorem 3" (p. 7).
- X-Rays: HC and AC satisfied, Agreement and BA violated, "a substantial 9% accuracy gain", read as an illustration of Theorem 4 (p. 7).

### 6.4 Stage 1 recomputation from Table II (INFERENCE, not printed)

INFERENCE: Summing the eight counts gives totals of 1548 (MRI), 840 (ECG), 288 (X-Rays), 5149 (HP), 4480 (IL), 4336 (UCEIS), and 10580 (Colorectal). Recomputed accuracies round to every printed UJ, AI, and SD value. The pattern inequalities reproduce the text's statements: synergy holds only in X-Rays, UCEIS, and Colorectal; Algorithmic Advantage holds in the four failures; HC fails in the four failures and holds in the three successes; AC holds in all seven. Gains over the better single agent are about 9.4 points (X-Rays), 1.6 points (UCEIS), and 3.4 points (Colorectal). Agreement (001 and 110 both zero) holds in none of the seven studies; BA holds in ECG, UCEIS, and Colorectal. AR1 fails in UCEIS and AR2 holds in all seven.

## 7. Claim Table

| ID | Claim | Verbatim quotation | Page | Evidence | Warrant | Qualifier | Solved or unsolved |
| --- | --- | --- | --- | --- | --- | --- | --- |
| C1 | Synergy is hard to achieve even when both agents are accurate alone. | "is notoriously difficult to achieve, even when both agents possess significant independent accuracy" | 1 | Framing in abstract; literature cited [3], [5] | SOURCE: prior reviews | none stated | unsolved at the outset |
| C2 | Understanding of when integration yields superior accuracy is still limited. | "Current theoretical understanding appears to be rather strong for the first issue, but still limited for the second" | 1 | Cited literature [1], [2], [3] | SOURCE: review [3] | "appears to be" | unsolved |
| C3 | Synergy is partly a conceptual gap and serves as defeasible evidence of a reliable epistemic process. | "a form of defeasible evidence that a given human" | 1 | Attribution to [6] | SOURCE: philosophy of technology [6] | attributed to [6] | not the authors' own claim |
| C4 | Differences in information, capabilities, and error structures are the primary sources of complementarity. | "constitute the primary sources of complementarity and must be explicitly leveraged through appropriate interaction mechanisms" | 1 | Attribution to [5] | SOURCE: human-machine systems literature | attributed to [5] | background |
| C5 | Deferral work leaves interactional dimensions relatively unexplored and rests on delegation. | "these studies emphasize the algorithmic perspective, leaving the more interactional dimensions of the collaboration relatively unexplored" | 1 | [7]-[10] | SOURCE: scope of deferral paradigm | "largely inapplicable to traditional AI systems" | gap claimed |
| C6 | Bayesian approaches yield synergy requirements only indirectly and rest on strong assumptions. | "the requirements for synergy emerge only as indirect byproducts of their parametric fits, rather than as explicit theoretical constraints" | 2 | [11]-[13] | SOURCE: parametric modeling | "often" | gap claimed |
| C7 | Linear combination rules may miss case-by-case evaluation. | "Such models may fail to capture the non-linear and context-dependent interactions typical of work practices" | 2 | [14] | SOURCE: fixed weights | "may" | gap claimed |
| C8 | Reliance on case-by-case correction makes synergy possible and predictable. | "we demonstrate that synergy is not only theoretically possible but also empirically predictable when the interaction logic exploits and fosters the mutual reduction of errors on a case-by-case basis" | 2 | Theorems 1-4; seven case studies | INFERENCE: formal derivation plus illustration | none stated | treated as solved |
| C9 | The framework is non-parametric and model-free. | "adopts a non-parametric and model-free approach" | 2 | Framework in Section II | SOURCE: no assumptions on decision formation or combination | none stated | treated as solved |
| C10 | The situation dependence of the combination rule is necessary, given the no-free-lunch result. | "synergy is generally impossible to achieve for uniform combination rules that only depend on the agents’ accuracies" | 3 | Note 1, citing [15] | SOURCE: [15] | "generally" | premise |
| C11 | Reliance patterns are measurable in experiments or deployments. | "all the introduced variables and reliance patterns correspond to measurable quantities in human" | 3 | Section VI data | SOURCE: observability of H, A, F and ground truth X | ground truth "obtained through validation or expert consensus" | treated as solved |
| C12 | Under the default setting and Agreement, the combined decision beats 0.25. | "Assume the default setting. If c satisfies Agr then Pr(F = X) > 0.25." | 4 | Proposition 1 | SOURCE: proof not printed | default setting | treated as solved |
| C13 | Simple combination rules do not in general guarantee outperformance. | "they do not, in general, guarantee that the resulting human" | 4 | Section III.A | SOURCE: comparison of AA, FA, DS, DA | "in general" | motivates Section IV |
| C14 | Synergy is not a direct consequence of individual accuracy. | "synergy is not a direct consequence of individual accuracy, but rather an emergent property of how conflicting judgments" | 4 | Section IV | SOURCE: disagreement structure | none stated | treated as solved |
| C15 | Synergy emerges only when disagreements are resolved in favor of the correct actor. | "The core premise is that synergy emerges only when disagreements are predominantly resolved in favor of the correct actor, regardless of which source it is." | 4 | Theorem 1 | SOURCE: HC and AC | premise | treated as solved |
| C16 | Agreement with HC and AC is sufficient for synergy, and synergy with Agreement implies HC and AC. | "Conversely, Synergy and Agreement imply Human and Algorithmic Correction" | 5 | Theorem 1 | SOURCE: proof not printed | under Agreement | treated as solved |
| C17 | Under HC and AC, Beneficial Aversion suffices for synergy, but the converse fails. | "Then Beneficial Aversion is sufficient for Synergy." | 5 | Theorem 2 | SOURCE: proof not printed | converse does not hold | treated as solved |
| C18 | Under Algorithmic Advantage and Agreement, HC is necessary and sufficient for synergy. | "Assuming Algorithmic Advantage and Agreement, Human Correction is necessary and sufficient for Synergy." | 5 | Proposition 2 | SOURCE: proof not printed | also sufficient under BA | treated as solved |
| C19 | Under Human Advantage and Agreement, AC is necessary and sufficient for synergy. | "Assuming Human Advantage and Agreement, Algorithmic Correction is necessary and sufficient for Synergy." | 5 | Proposition 3 | SOURCE: proof not printed | also sufficient under BA | treated as solved |
| C20 | Synergy and appropriate reliance are not equivalent without further conditions. | "they are not equivalent unless other conditions are satisfied" | 6 | Theorem 3 | SOURCE: eight cases | none stated | treated as solved |
| C21 | Securing the conditions for HC or AC through interventions is an open problem. | "understanding which algorithmical or socio-technical interventions can be implemented to ensure such a guarantee is not trivial, and it represents a relevant direction for future research" | 6 | none | SOURCE: authors' statement | "not trivial" | unsolved |
| C22 | HC is a behavioral manifestation of metacognitive sensitivity. | "HC can be viewed as the behavioral manifestation of a second-order competence, namely metacognitive sensitivity" | 6 | Section V | SOURCE: metacognition literature [24] | "can be viewed as" | interpretive |
| C23 | HC cannot be reduced to confidence discrimination alone. | "HC is a behavioral property of the interaction protocol and cannot be reduced to confidence discrimination alone" | 6 | Section V | SOURCE: HC defined over the interaction | none stated | interpretive |
| C24 | AC depends on the model's statistical superiority, HC on the human's ability to track reliability. | "Human Correction (HC) depends on the human’s ability to track and regulate the reliability of both agents in interaction" | 6 | Section V | SOURCE: authors' interpretation | none stated | interpretive |
| C25 | Synergy appeared in three of seven studies. | "Synergy emerged in only three out of seven studies: X-Rays, Endoscopy (UCEIS), and Endoscopy (Colorectal)." | 7 | Table II | INFERENCE: recomputation agrees | illustrative data | treated as shown |
| C26 | A strong Algorithmic Advantage can inhibit synergy when humans fail to find broken leg cases. | "a strong Algorithmic Advantage can inhibit synergy if the human expert fails to identify the specific “broken leg” cases where the AI errs" | 7 | Four failing studies | SOURCE: dominance trap | "can" | treated as shown |
| C27 | AC alone did not guarantee synergy without HC. | "its presence alone was insufficient to guarantee synergy in the absence of HC" | 7 | Table II | INFERENCE: AC holds in all seven | none stated | treated as shown |
| C28 | Appropriate reliance is neither sufficient nor necessary for synergy. | "AR is neither a sufficient nor necessary path to synergy" | 7 | UCEIS case | SOURCE: UCEIS synergy with self-anchoring bias | "a high rate of HC can compensate" | treated as shown |
| C29 | The magnitude of correction matters, not only its presence. | "the quality of humanAI interaction is not solely about the presence of (human or algorithmic) correction but rather about their “magnitude”" | 7 | X-Rays case | SOURCE: Theorem 4 | "suggests" | treated as shown |
| C30 | Synergy is equivalent to the trade-off in Theorem 4. | "In turn, this provides inspiration for a generalization of our results, which gives a sufficient and necessary condition for Synergy" | 7 | Theorem 4 | SOURCE: proof not printed | "inspiration" | treated as solved |
| C31 | Synergy is an emergent property of the interaction policy. | "synergy is not primarily determined by the standalone accuracy of human or AI agents, but is instead an emergent property of the interaction policy that governs how their judgments are combined" | 8 | Theory and case studies | SOURCE: authors' synthesis | "not primarily" | treated as solved |
| C32 | Improving the AI alone does not guarantee better system outcomes. | "increasing the performance of an AI system alone is not sufficient to guarantee improved system-level outcomes" | 8 | Dominance trap cases | SOURCE: Section VI | none stated | treated as shown |
| C33 | Explanations should be treated as reliability metadata or alternative hypotheses. | "our framework suggests treating explanations as reliability metadata that inform users at the level of individual classifications and local predictions" | 8 | [34]-[39] | SOURCE: warnings about explanations increasing deference | "suggests" | proposal, untested here |
| C34 | Enforcing agreement is trivial from a systems-design view. | "enforcing the agreement condition is trivial from a systems-design perspective" | 8 | Note 5 | SOURCE: activate the rule only on disagreement | none stated | design claim |
| C35 | The goal should be functional de-correlation. | "the goal of a hybrid system should be “functional de-correlation”" | 8 | X-Rays case | SOURCE: Theorem 4 | none stated | proposal |
| C36 | Users should develop a calibrated theory of machine. | "users of AI-based decision support systems should develop a properly calibrated theory of machine" | 8 | Section V | SOURCE: training proposal | proposal | untested here |
| C37 | AI systems should develop a distinct perspective rather than simulate human reasoning. | "our results imply that AI systems should be optimized not to simulate human reasoning" | 8 | [41] | SOURCE: de-correlation | "whatever this may mean" | proposal |
| C38 | Inhibition protocols can make engagement more deliberative. | "protocols that deliberately introduce a form of cognitive friction" | 8 | [32], [42]-[44] | SOURCE: cited studies | proposal | untested here |
| C39 | Monitoring should track reliance patterns, disagreement rates, and correction frequencies. | "Monitoring system performance should include metrics derived from reliance patterns, disagreement rates, and correction frequencies." | 8 | Framework | SOURCE: governance proposal | proposal | untested here |
| C40 | Synergy is a stricter condition than Algorithmic Advantage or Human Augmentation. | "true Synergy is a more rigorous condition, mathematically tied to the existence of effective Human Correction (HC) and Algorithmic Correction (AC) mechanisms" | 9 | Theorems | SOURCE: conclusion | none stated | treated as solved |
| C41 | The path to synergy is mediated by metacognitive sensitivity and functional de-correlation. | "the path to Synergy is mediated by the human’s metacognitive sensitivity and the team’s ability to functionally de-correlate errors" | 9 | Sections V and VI | SOURCE: conclusion | none stated | treated as shown |
| C42 | Synergy is mathematically sound and empirically attainable. | "is shown to be a mathematically sound and empirically attainable goal" | 9 | Theorems and three synergistic studies | SOURCE: conclusion | "although more challenging than plain automation" | treated as solved |

## 8. Verification Status of Cited Works

SOURCE: Checked on December 31, 2026, through the Crossref API, with OpenAlex, the arXiv API, and DataCite used where Crossref had no record. VERIFIED means the title, authors, venue, and year match a registry record. All 44 references are cited in the text.

| Ref | Work as printed | Status | DOI or record | Note |
| --- | --- | --- | --- | --- |
| [1] | Bansal et al. (2019), HCOMP | VERIFIED | 10.1609/hcomp.v7i1.5285 | Printed venue has "hHman" |
| [2] | Hemmer et al. (2025), EJIS | VERIFIED | 10.1080/0960085x.2025.2475962 | Registry gives vol. 34(6), 979-1002; printed "pp. 1-24" |
| [3] | Vaccaro, Almaatouq, and Malone (2024), Synergistic human-ai interaction, PNAS 121(34), e2402287121 | UNVERIFIED | none found | 10.1073/pnas.2402287121 returns 404; no registry record of this title. A 2024 Vaccaro, Almaatouq, and Malone review exists in Nature Human Behaviour, 10.1038/s41562-024-02024-1, but it is not confirmed as the cited work |
| [4] | Bao, Gong, and Yang (2023), Systems | VERIFIED | 10.3390/systems11090442 | |
| [5] | Rieger et al. (2025), IEEE THMS | VERIFIED | 10.1109/thms.2025.3584662 | vol. 55(5), 736-745 |
| [6] | Ferrario, Facchini, and Durán (2026), arXiv:2601.09871 | VERIFIED | arXiv:2601.09871 (v2) | Also published in AIES 2026, 10.1609/aies.v9i2.43196 |
| [7] | Madras, Pitassi, and Zemel (2018), NeurIPS | VERIFIED | arXiv:1711.06664 (OpenAlex) | |
| [8] | Charusaie et al. (2022), ICML | VERIFIED | arXiv:2207.09584 (OpenAlex) | |
| [9] | Straitouri et al. (2023), ICML | VERIFIED | arXiv:2201.12006 (OpenAlex) | |
| [10] | De Toni et al. (2024), NeurIPS | VERIFIED | 10.52202/079017-0986 | |
| [11] | Chater, Tenenbaum, and Yuille (2006), TICS | VERIFIED | 10.1016/j.tics.2006.05.007 | |
| [12] | Steyvers et al. (2022), PNAS | VERIFIED | 10.1073/pnas.2111547119 | |
| [13] | Westby and Riedl (2023), AAAI | VERIFIED | 10.1609/aaai.v37i5.25755 | |
| [14] | Donahue, Chouldechova, and Kenthapadi (2022), FAccT | VERIFIED | 10.1145/3531146.3533221 | |
| [15] | Peng, Garg, and Kleinberg (2025), AAAI | VERIFIED | 10.1609/aaai.v39i13.33574 | |
| [16] | Cabitza et al. (2023), CHI | VERIFIED | 10.1145/3544548.3581095 | |
| [17] | Meehl (1954), University of Minnesota Press | VERIFIED | 10.1037/11281-000 | |
| [18] | Chen and Barnes (2014), IEEE THMS | VERIFIED | 10.1109/thms.2013.2293535 | |
| [19] | Lee and See (2004), Human Factors | VERIFIED | 10.1518/hfes.46.1.50.30392 | |
| [20] | Schemmer et al. (2023), IUI | VERIFIED | 10.1145/3581641.3584066 | |
| [21] | Campagner et al. (2026), IJHCS | VERIFIED | 10.1016/j.ijhcs.2026.103763 | vol. 210 |
| [22] | Yaniv and Kleinberger (2000), OBHDP | VERIFIED | 10.1006/obhd.2000.2909 | |
| [23] | Parasuraman and Riley (1997), Human Factors | VERIFIED | 10.1518/001872097778543886 | |
| [24] | Fleming and Lau (2014), Frontiers in Human Neuroscience | VERIFIED | 10.3389/fnhum.2014.00443 | |
| [25] | Burton, Stein, and Jensen (2020), JBDM | VERIFIED | 10.1002/bdm.2155 | Online 2019, print issue April 2020 |
| [26] | Johnson and Vera (2019), AI Magazine | VERIFIED | 10.1609/aimag.v40i1.2842 | |
| [27] | Logg, Minson, and Moore (2019), OBHDP | VERIFIED | 10.1016/j.obhdp.2018.12.005 | |
| [28] | Dietvorst, Simmons, and Massey (2015), JEP: General | VERIFIED | 10.1037/xge0000033 | |
| [29] | Introzzi et al. (2024), Digestive and Liver Disease | VERIFIED | 10.1016/j.dld.2023.10.018 | |
| [30] | Cabitza et al. (2023), AI in Medicine | VERIFIED | 10.1016/j.artmed.2023.102506 | Source of MRI and ECG data |
| [31] | Cabitza et al. (2022), CD-MAKE, LNCS 13480 | VERIFIED | 10.1007/978-3-031-14463-9_3 | Source of X-rays data |
| [32] | Cabitza et al. (2025), PACM HCI | VERIFIED | 10.1145/3757601 | Printed title has "apter AI support"; source of endoscopy data |
| [33] | Reverberi et al. (2022), Scientific Reports | VERIFIED | 10.1038/s41598-022-18751-2 | Registry lists a consortium after the sixth author; source of colorectal data |
| [34] | Cabitza et al. (2024), xAI conference | VERIFIED | 10.1007/978-3-031-63803-9_14 | Registry series is Communications in Computer and Information Science |
| [35] | Ehsan and Riedl (2024), Patterns | VERIFIED | 10.1016/j.patter.2024.100971 | |
| [36] | Ghassemi, Oakden-Rayner, and Beam (2021), Lancet Digital Health | VERIFIED | 10.1016/s2589-7500(21)00208-9 | |
| [37] | Peracchio et al. (2025), IJMI | VERIFIED | 10.1016/j.ijmedinf.2025.105857 | |
| [38] | Miller (2023), FAccT | VERIFIED | 10.1145/3593013.3594001 | |
| [39] | Blom et al. (2025), IEEE THMS | VERIFIED | 10.1109/thms.2025.3591163 | |
| [40] | Lee et al. (2025), PNAS Nexus | VERIFIED | 10.1093/pnasnexus/pgaf133 | |
| [41] | Wilder, Horvitz, and Kamar (2021), IJCAI | VERIFIED | 10.24963/ijcai.2020/212 | Registry year is 2020; printed 2021 |
| [42] | Booch et al. (2021), AAAI | VERIFIED | 10.1609/aaai.v35i17.17765 | |
| [43] | Cabitza et al. (2023), CD-MAKE | VERIFIED | 10.1007/978-3-031-40837-3_10 | |
| [44] | Mozannar et al. (2023), AISTATS | VERIFIED | arXiv:2301.06197 (OpenAlex) | |

Count: 43 of 44 VERIFIED, 1 of 44 UNVERIFIED ([3]).

## 9. Scope Flags

- S1. SOURCE: The work is an arXiv preprint under review at IEEE Transactions on Human-Machine Systems; cite it as a preprint (p. 1; arXiv comment).
- S2. SOURCE: The empirical part "is not designed as a controlled experimental validation" and offers "an ecological validation" (p. 6).
- S3. SOURCE: The seven datasets are reused from earlier studies by overlapping authors, [30]-[33] (p. 7).
- S4. SOURCE: Several studies used a simulated AI system; X-Rays and Colorectal used real AI systems (p. 7).
- S5. SOURCE: All studies used a human-first protocol in which the human judged before seeing AI support (pp. 6-7).
- S6. SOURCE: The framework is binary: X, H, A, and F each take two values (p. 2).
- S7. SOURCE: Conditional Independence is "an idealized setting" that "may not hold in many real deployments" (p. 3).
- S8. SOURCE: No proofs are printed for Propositions 1-3 or Theorems 1-4.
- S9. SOURCE: The design proposals in Section VII (training, reliability metadata, inhibition protocols, monitoring) are proposals, not tested interventions (pp. 8-9).
- S10. SOURCE: The authors leave open which interventions secure HC or AC (p. 6).
- S11. SOURCE: The setting is one human and one AI whose judgments are combined into one final decision (p. 2). INFERENCE: no third party serving two human parties is modeled.
- S12. SOURCE: Ground truth X may come from "validation or expert consensus" (p. 3).
- S13. SOURCE: Note 1 says S "may not admit a systematic, complete, or computational description" (p. 3).
- S14. SOURCE: Theorem 4 is introduced as inspired by the X-rays case (p. 7).
- S15. SOURCE: The context card is context only and was not used as evidence.
- S16. SOURCE: The license is the arXiv non-exclusive license; source files stay local.
- S17. INFERENCE: Table II reports counts of decisions, not participants; totals are recomputed, not printed.
- S18. SOURCE: Reference [3] could not be verified as printed.

## 10. Tensions, Passages to Test, and Printed Slips

### 10.1 Tensions and passages to test

- T1. Theorem 1 and the UCEIS case (pp. 5, 7). SOURCE: Theorem 1 is stated with Agreement. The UCEIS result is described as synergy "through the simultaneous fulfillment of Human Advantage, HC, AC, and BA, thus providing empirical validation for Theorem 1" (p. 7). INFERENCE: BA belongs to Theorem 2, and the recomputation finds Agreement violated in UCEIS (001 = 52, 110 = 15). Later stages should test which theorem the UCEIS case illustrates.
- T2. Agreement in the data (pp. 4, 7-8). INFERENCE: Every study has nonzero 001 or 110 counts, so Agreement holds in none. The synergistic cases rest on BA or on Theorem 4.
- T3. Two meanings of AR (pp. 4-5). SOURCE: AR abbreviates Algorithmic Reliability (p. 4) and Appropriate Reliance (p. 5).
- T4. Converse claims (p. 5). SOURCE: Theorem 2 says the converse part of Theorem 1 does not hold when Agreement is relaxed to BA. Theorem 4 later gives an equivalence (p. 7).
- T5. Automation bias (pp. 1, 5). SOURCE: The abstract says synergy can persist "even in the presence of cognitive biases, such as automation bias" (p. 1), while AR2 is glossed as "the lack of automation bias" (p. 5).
- T6. Pair versus triad (pp. 2, 7). SOURCE: The model has one human, one AI, and a final decision made by the humans (pp. 6-7). INFERENCE: Later stages should test how this pairing maps onto algorithmacy's triadic environment.
- T7. Explanation and understanding (p. 8). SOURCE: The authors recommend tools that "enhance users’ understanding of their outputs" while declining to align "uncritically with XAI research" (p. 8). INFERENCE: Pin for the rule that algorithmacy is not legibility.
- T8. Section numbering (p. 6). SOURCE: Section V refers to HC as "introduced in Section 4" (p. 6), while the heading is IV.
- T9. Dominance trap wording (pp. 1, 7, 8). SOURCE: The abstract ties the trap to erosion of "human corrective intervention" (p. 1); p. 7 ties it to failure to identify broken leg cases; p. 8 says it arises "in particular when the human user owns the final process of decision combination".

### 10.2 Printed slips

- P1. "enhables" (p. 3).
- P2. "TFurther information is available in [31]" (p. 7).
- P3. "agreement can achieved by merely activating" (note 5, p. 8).
- P4. "to be used to to tailor a policy" (p. 8).
- P5. "hHman Computation" in [1] (p. 9).
- P6. "apter AI support" in [32] (p. 10).
- P7. "fractures 12 X-ray images" lacks a preposition (p. 7).
- P8. [3] PNAS reference not found in registries; [41] printed 2021, registry 2020; [2] printed pages 1-24, registry 979-1002.
- P9. Quadruple hyphen glyphs in "AI" compounds on p. 1 (around "rather than overall accuracy alone"), visible in the text extraction.

## 11. Algorithmacy Leads (Page Pins Only; No Stage 3 Analysis)

Roger's December 19, 2026 definitions, used exactly: oracy is navigating an ostensive, parochial, directly dyadic environment; literacy is navigating a symbolic, representational, moderated dyadic environment; algorithmacy is navigating an opaque, cooptive, irreducible (fully mediated) triadic environment. Algorithmacy is not legibility.

- L1. Judgment integration or co-agency, p. 2.
- L2. Situation-dependent combination function and note 1, pp. 2-3.
- L3. Reliance patterns and Table I, pp. 3-4.
- L4. Human Correction and Algorithmic Correction, pp. 4-5.
- L5. Appropriate reliance, automation bias, and self-anchoring bias, pp. 5-6.
- L6. Metacognitive sensitivity and theory of machine, p. 6.
- L7. Dominance trap, p. 7.
- L8. Theorem 4 trade-off and functional de-correlation, p. 7.
- L9. Explanations as reliability metadata, p. 8.
- L10. Inhibition protocols and cognitive friction, p. 8.
- L11. Governance monitoring of reliance patterns, p. 8.

## 12. Lab Context (rogerSuperBuilderAlpha/algorithmacy-lab)

LAB: Read only through the GitHub MCP connector at contrib ref 1e41b0c3669844f88dad537db72a54a21f74d71d. The recursive tree at that ref was not truncated (21,560 blobs). No clone, no local copy, and dissertation/ was not touched. All connections are leads, not verdicts.

| Path | What it bears on |
| --- | --- |
| MAP.md | Entry index |
| llms.txt | Lab thesis and scope: results are in-silico |
| OVERVIEW.md | Triadic versus dyadic verdict by exact Phi |
| CLAUDE.md | House style and dissertation spine |
| org_frontier/essays/literacy_or_algorithmacy.md | Surface party counts do not decide dyadic versus triadic |
| org_frontier/essays/studying_algorithmacy.md | Irreducibility as the structural test |
| org_frontier/essays/committed_determination_synthesis.md | Commit versus convey; rediscovery caveats |
| org_frontier/STRUCTURAL_FINDINGS.md | Triadic rate 9.4 percent at n = 3; substitutability collapses the triad |
| foundations/human_calibration_and_automation_bias/FINDINGS.md | Automation bias regimes in a triad |
| foundations/error_correction_and_human_verification_loops_in_triads/FINDINGS.md | Human-side checking protocols and whole-triad integration |
| foundations/hitl_veto_governance/FINDINGS.md | Veto, override, rubber-stamping |
| foundations/explainability_disclosures_and_legibility_illusion_in_triads/FINDINGS.md | Performative legibility and human agency |
| foundations/human_training_and_algorithmic_literacy_skill_decay/FINDINGS.md | Training and skill decay |
| foundations/ai_uncertainty_calibration_and_abstain_fallback_in_triads/FINDINGS.md | Abstention on disagreement, override, escalation |
| foundations/intent_specification_and_idempotent_integration_in_triads/README.md | Core algorithmacy competencies |
| foundations/asymmetric_cooption_phase_diagram/README.md | Bilateral feedback and cooption |
| foundations/counterfactual_accountability/README.md | Accountability and co-option |
| foundations/delegated_autonomy_and_human_override_budget/FINDINGS.md | Override budget |
| foundations/human_override_and_kill_switch_governance_in_triads/FINDINGS.md | Human veto |
| org_frontier/studies/clinical_ai_diagnostic_triad_n4/FINDINGS.md | Clinical AI diagnostic setting; alert fatigue |
| org_frontier/studies/hitl_rubber_stamp/FINDINGS.md | Rubber stamps stay outside the major complex |
| org_frontier/studies/oversight_hitl_triad_capture/FINDINGS.md | Oversight and triad capture |
| org_frontier/studies/pyphi2_healthcare_clinical_ai_triage/README.md | Clinical AI triage governance |
| org_frontier/qualitative/clinical_handoff/STUDY.md | Clinical record as a third party |
| org_frontier/thinkers/peirce/exegesis.md | Genuine triad not a complex of dyads |
| org_frontier/thinkers/simmel/exegesis.md | Dyad and triad |
| submissions/cooptation-and-algorithmacy/06_FINAL.md | Moral side of cooptation (merged) |
| submissions/organizing-intelligence-review/06_FINAL.md | Prior review of human and AI combination in firms |
| submissions/hospitality_phygital/library/cards/hemmer2025complementarity.md | Lab card for the paper's reference [2] |

LAB: 29 paths consulted, plus the repository tree listing. Unmerged PRs #1915-#1919 are consistency leads only and were not read as sources.

### 12.1 Leads

- LAB: The lab models a worker, a mediating system, and a counterpart (OVERVIEW.md). INFERENCE: The paper's human, AI, and final decision form a three-variable correctness structure, which the context card proposes translating into a Boolean system. Lead only.
- LAB: foundations/hitl_veto_governance and org_frontier/studies/hitl_rubber_stamp study override and rubber-stamping. Lead for the dominance trap (p. 7).
- LAB: foundations/explainability_disclosures_and_legibility_illusion_in_triads reports that performative legibility lowers human agency. Lead for p. 8 on explanations.
- LAB: foundations/ai_uncertainty_calibration_and_abstain_fallback_in_triads studies abstention on disagreement. Lead for AI abstention in broken leg cases (p. 8).

## 13. Standing Theory Files

- SOURCE: Stark and Vanden Broeck (2024), Principles of Algorithmic Management. The text credits Watkins and Stark (2018) and Stark and Pais (2020) for the Möbius-like topology and describes co-optation of actors, assets, and activities. Lead for cooptation in the definition of algorithmacy.
- SOURCE: Reyna and Brainerd (2023), on numeracy, gist, and verbatim representations. Lead for the numeracy model of the move from literacy to algorithmacy.
- SOURCE: Peters et al. (2006), ABSTRACT ONLY. The abstract reports that highly numerate individuals retrieve numerical principles and are less susceptible to framing. Do not treat it as the full article.

## 14. Verification Notes

- SOURCE: Quotations were checked by Python script against source/campagner_2026_complementarity.reading-order.page-marked.txt, normalizing whitespace and line-break hyphenation. Counts are reported in HANDOFF_01.md.
- SOURCE: Formulas and table cells were checked against rendered PDF page images.
