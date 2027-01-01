# Stage 5 Audit and Red Team: Kong et al. (2026) Correlation Neglect Review

- Project: `/workspace/kong-correlation-neglect-review/`
- Mode: book-review (open-access review of arXiv:2611.05870v1)
- Target manuscript: `pipeline/04_MANUSCRIPT.md` (SHA-256 prefix `3e90ab12`)
- Upstream baselines checked: `00_BRIEF.md` (`47a08153`), `01_DECONSTRUCTION.md`, `02_RESEARCH_SYNTHESIS.md`, `03_ALGORITHMACY_ANALYSIS.md`, `03b_OUTLINE.md` (`0be44a85`), `HANDOFF_01.md` through `HANDOFF_04.md` (`7dd59fbf`)
- Word count verified: 6,956 raw words before `## References` (8,073 total words; 6,573 body prose words per `score_review.py`)
- References verified: 45:45 in-text to reference parity (0 uncited, 0 orphan, 0 fabricated works)
- Quotations verified: 41 of 41 VERIFIED (39 from Kong et al., 2026 [35 unique + 4 repeated occurrences]; 1 from Stark & Vanden Broeck, 2024, p. 16; 1 from Bansal et al., 2021, p. 1)
- Hygiene screen: `clean_prose.py --inspect` reports 0 flagged characters; 0 em dashes; 0 en dashes; 0 spaced hyphens; 0 body bold (only structural label `**Keywords:**` on L5)

## Verdict: REVISE

- **CRITICAL:** 1 (`C1`)
- **MAJOR:** 1 (`M1`)
- **MINOR:** 4 (`m1` through `m4`)

The manuscript is analytically disciplined, fair to Kong et al., faithful to Roger Hunt's December 19, 2026 definitions, and backed by verified citations, quotations, and commit-pinned lab numbers. One CRITICAL factual error blocks acceptance: Stage 4 misnamed the target paper's first two authors as "Deyu Kong" and "Linxuan Lyu" on L3 and L13 instead of "Dingwen Kong" and "Liang Lyu". One MAJOR style issue (five grading/praise adverbs and adjectives) and four MINOR items (two APA 7 Section 9.45 reference-list ordering swaps, one quotation-integration syntax fix, one AI-tell noun, and one pagination meta-talk phrase) also require revision.

---

## 1. Findings

### CRITICAL

#### C1. Wrong given names for the first two authors of the target paper (L3, L13)
- **Location:** L3 and L13
- **Original text (L3):** `In *AI-Assisted Classification Under Correlation Neglect and Trust*, Deyu Kong, Linxuan Lyu, Saurabh Amin, Amine Bennouna, Daniel Huttenlocher, and Asuman Ozdaglar formalize this overlap hazard in a Gaussian cue-pool model and test its parameters on the ChatBench human-AI dataset (Kong et al., 2026, pp. 1, 9).`
- **Original text (L13):** `Against that empirical backdrop, Deyu Kong, Linxuan Lyu, Saurabh Amin, Amine Bennouna, Daniel Huttenlocher, and Asuman Ozdaglar offer a unified behavioral explanation in *AI-Assisted Classification Under Correlation Neglect and Trust* (Kong et al., 2026, pp. 1-37).`
- **Why CRITICAL:** Primary-source verification against Page 1 of `source/kong_2026_correlation_neglect.pdf`, `source/arxiv_2611.05870_abs.html`, the live arXiv API record for `2611.05870v1`, `00_BRIEF.md`, `01_DECONSTRUCTION.md`, and `02_RESEARCH_SYNTHESIS.md` confirms that the first two authors are **Dingwen Kong** (`dingwenk@mit.edu`) and **Liang Lyu** (`lianglyu@mit.edu`). Misidentifying the first two authors of the reviewed work is a high-visibility factual error.
- **Concrete revision (L3):** `In *AI-Assisted Classification Under Correlation Neglect and Trust*, Dingwen Kong, Liang Lyu, Saurabh Amin, Amine Bennouna, Daniel Huttenlocher, and Asuman Ozdaglar formalize this overlap hazard in a Gaussian cue-pool model and test its parameters on the ChatBench human-AI dataset (Kong et al., 2026, pp. 1, 9).`
- **Concrete revision (L13):** `Against that empirical backdrop, Dingwen Kong, Liang Lyu, Saurabh Amin, Amine Bennouna, Daniel Huttenlocher, and Asuman Ozdaglar offer a unified behavioral explanation in *AI-Assisted Classification Under Correlation Neglect and Trust* (Kong et al., 2026, pp. 1-37).`

### MAJOR

#### M1. Praise and grading adverbs/adjectives about the source and lab study (L25, L55, L59, L105, L129) [STYLE]
- **Location:** L25, L55, L59, L105, L129
- **Why MAJOR:** `SUBSTACK_PROSE_MODEL.md` (L265) and `/workspace/review-style-corpus/STYLE_GUIDE.md` classify grading and praise modifiers about the reviewed source as MAJOR style violations. Five instances appear in the body prose:
  1. **L25 Original:** `Footnote 3 candidly describes this linear rule as "a substantial simplification adopted for conceptual clarity" (Kong et al., 2026, p. 5).`
     **L25 Revision:** `Footnote 3 describes this linear rule as "a substantial simplification adopted for conceptual clarity" (Kong et al., 2026, p. 5).`
  2. **L55 Original:** `Appendix H notes honestly that the two approaches "differ in their relative ordering across the two AIs" (Kong et al., 2026, p. 26).`
     **L55 Revision:** `Appendix H notes that the two approaches "differ in their relative ordering across the two AIs" (Kong et al., 2026, p. 26).`
  3. **L59 Original:** `Nothing in the preprint suggests fabrication, and Broader impacts appropriately warns that its prescriptions "need not transfer to high-stakes domains such as medicine or hiring" (Kong et al., 2026, p. 10).`
     **L59 Revision:** `Nothing in the preprint suggests fabrication, and Broader impacts warns that its prescriptions "need not transfer to high-stakes domains such as medicine or hiring" (Kong et al., 2026, p. 10).`
  4. **L105 Original:** `The authors diagnose the reversal accurately: "The reason is informational rather than behavioral" because live workers do not merely see a clipped scalar score; they read "the AI's actual answer" and conclude that "the granularity of information the worker receives is equally important" (Kong et al., 2026, pp. 10, 29).`
     **L105 Revision:** `The authors diagnose the reversal as informational: "The reason is informational rather than behavioral" because live workers do not merely see a clipped scalar score; they read "the AI's actual answer" and conclude that "the granularity of information the worker receives is equally important" (Kong et al., 2026, pp. 10, 29).`
  5. **L129 Original:** `Finally, Wave 124 (24 systems) reports honest negative and null correlations between singleton actual causation and Pearl or Shapley counterfactual attribution (Spearman -0.3841) and between system integration or strict macro emergence and the Relational Governance Index (0.1562 and -0.1321), confirming that formal causal irreducibility does not map automatically onto legal blame assignment (Algorithmacy Lab, 2026f).`
     **L129 Revision:** `Finally, Wave 124 (24 systems) reports negative and null correlations between singleton actual causation and Pearl or Shapley counterfactual attribution (Spearman -0.3841) and between system integration or strict macro emergence and the Relational Governance Index (0.1562 and -0.1321), confirming that formal causal irreducibility does not map automatically onto legal blame assignment (Algorithmacy Lab, 2026f).`

### MINOR

#### m1. APA 7 Section 9.45 reference-list alphabetical order errors (L171/L173 and L235/L237)
- **Location:** L171 and L173; L235 and L237
- **Original:** `Agarwal, N., Moehring, A., & Wolitzky, A. (2025)` precedes `Agarwal, N., Moehring, A., Rajpurkar, P., & Salz, T. (2023)`; `Levy, G., & Razin, R. (2015)` precedes `Levy, G., Moreno de Barreda, I., & Razin, R. (2022)`.
- **Why MINOR:** Under APA 7 Section 9.45, multi-author works sharing the same first author are ordered alphabetically by the surname of the next differing author (`Rajpurkar` before `Wolitzky`; `Moreno de Barreda` before `Razin`), not by author count or year.
- **Concrete revision:** Move L173 (`Agarwal, N., Moehring, A., Rajpurkar, P., & Salz, T. (2023)...`) above L171 (`Agarwal, N., Moehring, A., & Wolitzky, A. (2025)...`), and move L237 (`Levy, G., Moreno de Barreda, I., & Razin, R. (2022)...`) above L235 (`Levy, G., & Razin, R. (2015)...`).

#### m2. Awkward quotation-integration syntax (L33)
- **Location:** L33
- **Original:** `Figure 2b illustrates the resulting non-monotonic accuracy curve, which Section 3.2 calls "The non-monotonicity is the signature of correlation neglect" (Kong et al., 2026, p. 8).`
- **Why MINOR:** `calls` expects a noun phrase rather than a full declarative sentence.
- **Concrete revision:** `Figure 2b illustrates the resulting non-monotonic accuracy curve; Section 3.2 summarizes it: "The non-monotonicity is the signature of correlation neglect" (Kong et al., 2026, p. 8).`

#### m3. AI-tell noun "leverage" instead of the exact lab metric (L155) [HYGIENE]
- **Location:** L155
- **Original:** `Splitting mediation across genuinely independent AI vendors with separate training pipelines preserves more human causal leverage than coupling models that crosscheck or share training corpora (Algorithmacy Lab, 2026g).`
- **Why MINOR:** `leverage` is a watched corporate/AI-tell term in `/home/box/writing-shared/ai-prose-hygiene.md`, and Wave 184 directly measures human actual-causation share (`actual_share_H`).
- **Concrete revision:** `Splitting mediation across genuinely independent AI vendors with separate training pipelines preserves a higher human causal share than coupling models that crosscheck or share training corpora (Algorithmacy Lab, 2026g).`

#### m4. Internal pagination meta-talk in edition note (L13) [STYLE]
- **Location:** L13
- **Original:** `The manuscript carries a NeurIPS 2026 poster listing (poster 152625), while the NeurIPS 2026 proceedings remain unpublished, so this review cites the November 4, 2026 arXiv preprint (arXiv:2611.05870v1) using plain printed page numbers that match PDF pages 1 through 37 (Kong et al., 2026, pp. 1-37).`
- **Why MINOR:** `using plain printed page numbers that match PDF pages 1 through 37` narrates pipeline formatting conventions rather than reader-facing bibliographic context.
- **Concrete revision:** `The manuscript carries a NeurIPS 2026 poster listing (poster 152625), while the NeurIPS 2026 proceedings remain unpublished, so this review cites the November 4, 2026 arXiv preprint (arXiv:2611.05870v1) (Kong et al., 2026, pp. 1-37).`

---

## 2. Citation Audit (APA 7, 45:45 Parity, Zero Fabrication)

- **1:1 Parity:** All 45 entries in `## References` are cited in-text, and every in-text citation resolves to a reference entry (0 uncited, 0 orphan).
- **APA 7 Section 9.8 Author Lists:** All 45 entries have 8 or fewer authors (maximum is 8: Bansal et al., 2021) and list every author in full with verified initials and surnames.
- **Crossref / DataCite / arXiv / Publisher Resolution:**
  - 27 non-arXiv DOIs resolved HTTP 200 via Crossref API (`Agarwal et al., 2023, 2025`; `Alur et al., 2023, 2024`; `Bansal et al., 2021`; `Buçinca et al., 2021`; `Chang et al., 2025`; `DeMarzo et al., 2003`; `Dietvorst et al., 2015, 2018`; `Donahue et al., 2022`; `Enke, 2020`; `Enke & Zimmermann, 2019`; `Eyster & Weizsäcker, 2010`; `Guo et al., 2024`; `Lai et al., 2023`; `Lee & See, 2004`; `Levy & Razin, 2015`; `Levy et al., 2022`; `Ortoleva & Snowberg, 2015`; `Peng et al., 2025`; `Peters et al., 2006`; `Reyna & Brainerd, 2023`; `Schemmer et al., 2023`; `Stark & Vanden Broeck, 2024`; `Steyvers et al., 2022`; `Vaccaro et al., 2024`). All titles, author lists, venues, volumes, issues, and page ranges match.
  - 2 Sociologica DOIs resolved HTTP 200 via DataCite API (`Stark & Pais, 2020`, `10.6092/issn.1971-8853/12221`, Vol. 14 No. 3; `Watkins & Stark, 2018`, `10.6092/issn.1971-8853/8364`, Vol. 12 No. 1).
  - 3 arXiv preprints resolved HTTP 200 via arXiv API (`Campagner et al., 2026`, `2610.27965v1`; `Hendrycks et al., 2020`, `2009.03300`; `Kong et al., 2026`, `2611.05870v1`). Checking `2611.05870v1` caught `C1`.
  - 12 Algorithmacy Lab entries (`2026a` through `2026l`) resolved HTTP 200 against `rogerSuperBuilderAlpha/algorithmacy-lab` at commit `1e41b0c3`. Per coordinator ruling, the `Algorithmacy Lab (2026a-l)` form with commit and repo paths is retained and not raised as a finding.
- **Corrected NeurIPS Volumes (Verified against `proceedings.neurips.cc` and Crossref):**
  - `Alur et al. (2023)`: Confirmed **Volume 36 (NeurIPS 2023)**, pp. 79439-79468 (Crossref `10.52202/075280-3477` and `proceedings.neurips.cc/paper_files/paper/2023`). Kong et al. p. 11 printed Volume 37 (off by one).
  - `Alur et al. (2024)`: Confirmed **Volume 37 (NeurIPS 2024)**, pp. 138088-138129 (Crossref `10.52202/079017-4384` and `proceedings.neurips.cc/paper_files/paper/2024`). Kong et al. p. 11 printed Volume 38 (off by one).
  - `Madras et al. (2018)`: Confirmed **Volume 31 (NeurIPS 2018)** directly on the `proceedings.neurips.cc` 2018 abstract page. Kong et al. p. 12 printed Volume 32 (off by one).
- **ChatBench Verification (`Chang, Anderson, & Hofman, 2025`):** Confirmed HTTP 200 via ACL Anthology (`https://aclanthology.org/2025.acl-long.1262/`) and Crossref (`10.18653/v1/2025.acl-long.1262`), *Proceedings of the 63rd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)*, pp. 26009-26038. Direct PDF extraction of pp. 26013-26015 confirms both between-subjects randomization (each user assigned to one model: GPT-4o or Llama-3.1-8b, p. 26013) and multi-turn interactive prompting eliciting different answers across turns (p. 26015).
- **Access-Level Discipline (Metadata-Only and Abstract-Only Sources):**
  - Metadata-only (3): `Alur et al. (2023, 2024)` and `Madras et al. (2018)` are cited only on L61 and L161 to document Kong et al.'s off-by-one NeurIPS volume numbers; zero substantive findings are attributed to them. PASS.
  - Abstract-only (19): `Agarwal et al. (2023, 2025)`, `Buçinca et al. (2021)`, `DeMarzo et al. (2003)`, `Dietvorst et al. (2015, 2018)`, `Donahue et al. (2022)`, `Enke (2020)`, `Enke & Zimmermann (2019)`, `Eyster & Weizsäcker (2010)`, `Guo et al. (2024)`, `Hendrycks et al. (2020)`, `Lai et al. (2023)`, `Lee & See (2004)`, `Levy & Razin (2015)`, `Levy et al. (2022)`, `Peng et al. (2025)`, `Peters et al. (2006)`, `Schemmer et al. (2023)`, `Steyvers et al. (2022)` are all framed explicitly at abstract level and carry no page pins or beyond-abstract claims. PASS.
  - Full-text theory and empirical sources: `Kong et al. (2026)`, `Chang et al. (2025)`, `Bansal et al. (2021)`, `Campagner et al. (2026)`, `Ortoleva & Snowberg (2015)`, `Reyna & Brainerd (2023)`, `Stark & Pais (2020)`, `Stark & Vanden Broeck (2024)`, `Vaccaro et al. (2024)`, `Watkins & Stark (2018)` all support the sentences citing them. PASS.

---

## 3. Quotation Verification Table (41 of 41 VERIFIED)

True count of double-quoted spans in the body (L1-L168): **41** (matching the writer's claim of 41; no nested-quote inflation). Thirty-nine are from Kong et al. (2026) (35 unique quotations plus 4 repeated verbatim occurrences: Q12=Q36, Q29=Q40, Q30=Q37, Q31=Q38), 1 is from Stark & Vanden Broeck (2024), and 1 is from Bansal et al. (2021). All 56 numerical values from Kong et al. (2026) cited in L41-L59 were also cross-checked against `source/kong_2026_correlation_neglect.reading-order.page-marked.txt` (56 of 56 verified).

| # | Line | Source | Cited Page & Section | Exact Match | Status | Access |
| --- | --- | --- | --- | --- | --- | --- |
| Q1 | L15 | Kong et al. (2026) | p. 1, Abstract | "We argue that the answer depends not just on AI accuracy..." | VERIFIED | FULL TEXT |
| Q2 | L15 | Kong et al. (2026) | p. 1, Section 1 | "We argue that whether assistance helps turns not on..." | VERIFIED | FULL TEXT |
| Q3 | L23 | Kong et al. (2026) | p. 4, Section 2 | "Overlap is therefore not tunable through AI scale alone" | VERIFIED | FULL TEXT |
| Q4 | L23 | Kong et al. (2026) | p. 4, Section 2 (Remark) | "can yield different realized" | VERIFIED | FULL TEXT |
| Q5 | L23 | Kong et al. (2026) | p. 30, Appendix L | "not required for the identification or welfare results" | VERIFIED | FULL TEXT |
| Q6 | L25 | Kong et al. (2026) | p. 5, Section 2.1 (Fn. 3) | "a substantial simplification adopted for conceptual clarity" | VERIFIED | FULL TEXT |
| Q7 | L29 | Kong et al. (2026) | p. 6, Section 3.2 | "A weak AI can hurt a worker who neglects correlation" | VERIFIED | FULL TEXT |
| Q8 | L29 | Kong et al. (2026) | p. 1, Section 1 | "the team can end up less accurate than the worker alone" | VERIFIED | FULL TEXT |
| Q9 | L29 | Kong et al. (2026) | p. 2, Section 1 | "a more capable AI can make the team less accurate" | VERIFIED | FULL TEXT |
| Q10 | L31 | Kong et al. (2026) | p. 7, Section 3.2 | "The complementarity region narrows as overlap grows" | VERIFIED | FULL TEXT |
| Q11 | L31 | Kong et al. (2026) | p. 7, Section 3.2 | "Automation is inevitable as AI capability grows" | VERIFIED | FULL TEXT |
| Q12 | L31 | Kong et al. (2026) | p. 7, Section 3.2 | "inevitable automation is a signature of behavioral misspecification..." | VERIFIED | FULL TEXT |
| Q13 | L33 | Kong et al. (2026) | p. 7, Section 3.2 | "Trust is a double-edged lever under correlation neglect" | VERIFIED | FULL TEXT |
| Q14 | L33 | Kong et al. (2026) | p. 2, Section 1 | "undertrust is not simply an error to be corrected" | VERIFIED | FULL TEXT |
| Q15 | L33 | Kong et al. (2026) | p. 8, Section 3.2 | "The non-monotonicity is the signature of correlation neglect" | VERIFIED | FULL TEXT |
| Q16 | L35 | Kong et al. (2026) | p. 8, Section 3.2 | "training AI to predict what humans miss rather than..." | VERIFIED | FULL TEXT |
| Q17 | L37 | Kong et al. (2026) | p. 20, Appendix F | "the qualitative structure that AI can impair the human..." | VERIFIED | FULL TEXT |
| Q18 | L43 | Kong et al. (2026) | p. 2, Section 1 | "AI assistance raises accuracy by 21 percentage points" | VERIFIED | FULL TEXT |
| Q19 | L43 | Kong et al. (2026) | p. 9, Section 4 | "GPT is firmly in the framework's automation regime" | VERIFIED | FULL TEXT |
| Q20 | L43 | Kong et al. (2026) | p. 9, Section 4 | "placing Llama at the boundary between complementarity and automation" | VERIFIED | FULL TEXT |
| Q21 | L45 | Kong et al. (2026) | p. 2, Section 1 | "it is the difference in AI capability between the two deployments..." | VERIFIED | FULL TEXT |
| Q22 | L47 | Kong et al. (2026) | p. 1, Abstract | "Empirically, we identify the two model parameters by pairing..." | VERIFIED | FULL TEXT |
| Q23 | L47 | Kong et al. (2026) | pp. 2, 24, Sec. 1 & App. H | "same workers" | VERIFIED | FULL TEXT |
| Q24 | L47 | Kong et al. (2026) | p. 30, Appendix L | "ChatBench randomizes each worker to exactly one AI..." | VERIFIED | FULL TEXT |
| Q25 | L49 | Kong et al. (2026) | p. 24, Appendix H (Prop. H.2) | "if the same worker population is observed paired with..." | VERIFIED | FULL TEXT |
| Q26 | L51 | Kong et al. (2026) | p. 9, Section 4 | "Workers substantially undertrust the AI; strict correlation neglect is rejected" | VERIFIED | FULL TEXT |
| Q27 | L55 | Kong et al. (2026) | p. 26, Appendix H | "differ in their relative ordering across the two AIs" | VERIFIED | FULL TEXT |
| Q28 | L55 | Kong et al. (2026) | p. 10, Section 4 | "The smaller model's evidence overlaps more with what humans access..." | VERIFIED | FULL TEXT |
| Q29 | L57 | Kong et al. (2026) | p. 24, Appendix G | "a coarse three-level indicator" | VERIFIED | FULL TEXT |
| Q30 | L59 | Kong et al. (2026) | p. 10, Section 4 | "The reason is informational rather than behavioral" | VERIFIED | FULL TEXT |
| Q31 | L59 | Kong et al. (2026) | p. 29, Appendix K | "the AI's actual answer" | VERIFIED | FULL TEXT |
| Q32 | L59 | Kong et al. (2026) | p. 33, NeurIPS Checklist | "the code will be released publicly with the camera-ready version" | VERIFIED | FULL TEXT |
| Q33 | L59 | Kong et al. (2026) | p. 10, Broader impacts | "need not transfer to high-stakes domains such as medicine or hiring" | VERIFIED | FULL TEXT |
| Q34 | L73 | Stark & Vanden Broeck (2024) | p. 16 | "a Möbius-like topology with no inside or outside" | VERIFIED | FULL TEXT |
| Q35 | L81 | Kong et al. (2026) | p. 10, Section 4 | "the cross-AI heterogeneity indicates that real AIs' training data..." | VERIFIED | FULL TEXT |
| Q36 | L85 | Kong et al. (2026) | p. 7, Section 3.2 (repeat of Q12) | "inevitable automation is a signature of behavioral misspecification..." | VERIFIED | FULL TEXT |
| Q37 | L105 | Kong et al. (2026) | p. 10, Section 4 (repeat of Q30) | "The reason is informational rather than behavioral" | VERIFIED | FULL TEXT |
| Q38 | L105 | Kong et al. (2026) | p. 29, Appendix K (repeat of Q31) | "the AI's actual answer" | VERIFIED | FULL TEXT |
| Q39 | L105 | Kong et al. (2026) | p. 10, Section 4 | "the granularity of information the worker receives is equally important" | VERIFIED | FULL TEXT |
| Q40 | L105 | Kong et al. (2026) | p. 24, Appendix G (repeat of Q29) | "a coarse three-level indicator" | VERIFIED | FULL TEXT |
| Q41 | L109 | Bansal et al. (2021) | p. 1, Abstract | "explanations increased the chance that humans will accept..." | VERIFIED | FULL TEXT / ABSTRACT |

---

## 4. T1 Fairness Ruling (ChatBench Design vs. Proposition H.2)

- **Ruling: PASS (FAIR AND ACCURATE).**
- Primary verification of ChatBench (`Chang, Anderson, & Hofman, 2025`, p. 26013) confirms that each participant is randomly assigned to one subject, one question batch, one user-AI condition, and **one of the two models** (GPT-4o or Llama-3.1-8b). The GPT-4o and Llama-3.1-8b worker pools are disjoint.
- Kong et al. (2026) accurately state this in Section 4 (p. 9) and Appendix L (p. 30), while overstating the design in the Abstract (p. 1), Section 1 (p. 2), and Appendix H narrative (p. 24) as pairing "the same workers" with different AIs.
- L47-L49 of `04_MANUSCRIPT.md` handle T1 with full fairness: L47 documents the front-matter wording mismatch and confirms the disjoint pools via Appendix L and ChatBench p. 26013, and L49 explicitly credits Proposition H.2 (p. 24) as valid under population homogeneity because random assignment draws from the same worker population and the likelihood-ratio invariance test does not reject equal behavior (`chi-squared(4) = 0.96, p = 0.92`), while noting the absence of within-person counterfactuals. Neither ChatBench's design nor Kong et al.'s theorem is misstated.

---

## 5. Coverage, Upstream Fidelity, and Lab Grounding

- **Coverage vs. Stage 1 Log:** Covers all 5 main sections (Sections 1-5), Broader impacts, Figures 1-2, Table 1, Footnotes 3 and 5, Appendices A, F, G, H, I, J, K, L, M, and the NeurIPS checklist (p. 33), plus Kong et al.'s three NeurIPS volume slips (pp. 11-12) and p. 8 bare-beta slip. PASS.
- **Upstream Fidelity (Stages 1-3 and `03b_OUTLINE.md`):** Preserves all 10 planned sections, Table 1's 9 comparative dimensions, the integrate/revise/reject triad (L149), six working propositions (L153-L155), and five open formal/empirical questions (L157-L159). No claims were inflated or dropped without justification. The sole upstream fidelity failure is `C1` (Stage 4 replaced `Dingwen Kong, Liang Lyu` from Stages 0-2 with `Deyu Kong, Linxuan Lyu`).
- **Lab Grounding (`rogerSuperBuilderAlpha/algorithmacy-lab`, commit `1e41b0c3`):** All 12 cited files (`Algorithmacy Lab, 2026a` through `2026l`) were fetched live from commit `1e41b0c3` and verified. Every path exists and every cited numerical value (Wave 207, Wave 216, uncertainty calibration, Wave 92, `correlated_errors_n4`, Wave 124, Wave 184, Wave 183, Wave 160, Wave 190, four-mode Möbius, and epistemic diversity) matches the repository's `README.md`, `FINDINGS.md`, and `results/summary.json`. Every `E_pi_phi_s = 0.0000` regime is explicitly flagged as a possible triad exit and never recommended, and all lab evidence is framed strictly as in-silico analogy. PASS.

---

## 6. Theory Fidelity (Roger Hunt's December 19, 2026 Definitions)

- **Oracy, literacy, algorithmacy (L67):** Exact people-as-subject definitions matching `ARCHITECTURE.md` L423-L429 (ostensive/parochial/directly dyadic via speaking and hearing; symbolic/representational/moderated dyadic via reading and writing; opaque/cooptive/irreducible fully mediated triadic via intent specification and idempotent interpretation). PASS.
- **Numeracy refactoring model vs. Ong (L71):** Explicitly follows numeracy refactoring (`Reyna & Brainerd, 2023`; `Peters et al., 2006`) instead of a media-evolution narrative in the style of Walter Ong. PASS.
- **Algorithmacy distinct from legibility (L71, L109-L111):** Explicitly states `Algorithmacy is not legibility` and critiques scalar disclosures as a legibility trap. PASS.
- **Möbius attribution (L73):** Credits `Stark & Vanden Broeck (2024, p. 16)` verbatim alongside `Stark & Pais (2020, p. 49)` and `Watkins & Stark (2018, pp. 65-68)`. PASS.
- **No AI-mind claims (L73, L115, L161):** Explicitly rejects minds, beliefs, consciousness, or intentions in AI systems; intent belongs solely to human principals, managers, deploying firms, and vendors. PASS.
- **Four cooptation modalities (L93-L99):** Explicitly framed as Roger's own theoretical proposal (`I propose extending Stark's account of cooptation across four distinct modalities: threat, blackmail, inspiration, and reason. This four-modality taxonomy is my own theoretical proposal...`), with disciplined assignment (reason primary, threat conditional on `tau_auto`, blackmail and inspiration ruled out). PASS.
- **Authorial voice:** Uses Roger's authorial `I` sparingly (`0.76` per 1,000 words, inside the `0.14-2.75` band) with zero editorial `we`. PASS.

---

## 7. Adversarial Red-Team Read (Ranked by Damage)

1. **[High] Misnaming the paper's first two authors (`C1`):** An adversarial reader or the authors themselves checking the first paragraph would immediately spot "Deyu Kong" and "Linxuan Lyu" instead of "Dingwen Kong" and "Liang Lyu", undermining credibility before the substantive critique begins. **Answer:** Fix L3 and L13 immediately (`C1`).
2. **[Medium-High] "You critique a Gaussian stylized model for lacking institutional actors it never claimed to model."** Kong et al.'s Broader impacts (p. 10) already warns that prescriptions need not transfer to medicine or hiring, and Footnote 3 (p. 5) calls the linear rule a simplification. **Answer:** The review already quotes both caveats (L25, L59) and directs its critique at the paper's unqualified normative claims ("Automation is inevitable", "signature of behavioral misspecification", and policy levers on p. 8) when those theorems are exported into organizational deployment.
3. **[Medium] "Approach 2's overlap ordering is the better-justified estimator, so Section 4 was right to foreground it."** A defender could argue that 94-level population question accuracy captures finer item difficulty than 3-level self-reported confidence. **Answer:** L53-L55 report both approaches accurately and do not claim Approach 1 is superior; the critique is that reversing the ordering of `lambda_GPT` and `lambda_Llama` across the two identification proxies shows structural fragility that should temper Section 4's headline claim on p. 10.
4. **[Medium-Low] "Small 3-to-6-node Boolean networks cannot validate organizational governance claims."** **Answer:** L115 explicitly states the wide validation gap and restricts all 12 lab studies to formal in-silico analogies, never empirical proof about workers or ChatBench.

---

## 8. Prose Audit: Hygiene and Style Reported Separately

### 8.1 Hygiene (PASS, with 1 MINOR word-choice item `m3`)
- `clean_prose.py --inspect`: `total_flagged: 0` (length 58,584 chars; zero hidden Unicode, zero smart-punctuation residue).
- Em dashes: 0. En dashes: 0. Spaced hyphens used as dashes: 0. Double hyphens in prose: 0 (the 3 `--` matches are the Markdown table rule on L136).
- Bold in body prose: 0 (`**Keywords:**` on L5 is an allowed structural label; `score_review.py` passes).
- Formulaic `not X, but Y` / `Not only X, but also Y`: 0 outside verbatim quotes.
- `rather than`: 0 outside verbatim quotes (prose uses `instead of`, matching `STYLE_GUIDE.md`).
- Plain page numbers only: PASS (no star pagination, no backslash escapes).
- No subtitle in title: PASS (`# Correlation Neglect Under Algorithmacy`).
- AI tells: 1 minor instance (`leverage` on L155 -> `m3`).

### 8.2 Substack Style Match (REVISE due to `M1`; 1 MINOR item `m4`)
- Evaluated against `/workspace/review-style-corpus/STYLE_GUIDE.md` (which overrides `SUBSTACK_PROSE_MODEL.md` where they differ) and `SUBSTACK_PROSE_MODEL.md` Section 8:
- **MAJOR style violations:** 1 grouped finding (`M1`: five praise/grading modifiers at L25 `candidly`, L55 `honestly`, L59 `appropriately`, L105 `accurately`, L129 `honest`).
- **Clean on all other MAJOR style checks:** 0 ordinal chains (`First,/Second,/Third,`), 0 editorial `we`, 0 `Below, I` / `In what follows, I` roadmaps, 0 cover-to-cover process narration, 0 imperative/staccato openings, 0 negation setups denying unmade claims, and L163 ends on what the work does and where its boundary lies rather than on a grade.
- **MINOR style checks:** 0 front-loaded `Because` sentences over 40 words (longest is L49 at 37 words), 0 rhetorical questions, no repeated section skeletons; 1 minor pagination meta-talk phrase (`m4` on L13) and 1 minor quotation-integration syntax slip (`m2` on L33).
- **Content preservation:** All concessions, citations, and 41 quotations are intact.

---

## 9. Length Ruling

- **Ruling: ACCEPTABLE (NO CUTS REQUIRED).**
- Measured length: **6,956 raw words before References** (8,073 total words including References). `score_review.py` measures body prose (excluding table and headings) at **6,573 words**.
- Corpus band (`/workspace/review-style-corpus/STYLE_GUIDE.md` Section 3): Late published reviews run **6,153 to 7,812 body words** (typical ~6,600); `score_review.py` core band is **6,190 to 7,171** with median **6,573**.
- Being ~356 raw words above the 6,600 working target sits squarely inside the corpus band (and directly on the `score_review.py` median). Trimming is unnecessary and would risk dropping technical precision.

---

## 10. Unverified Items

1. **Empirical re-estimation of Kong et al. (2026) on ChatBench:** Reproducibility code is not yet public (scheduled for camera-ready release, pp. 30, 33).
2. **NeurIPS 2026 proceedings record:** Proceedings remain unpublished; all checks rely on `arXiv:2611.05870v1`.
3. **Full-text contents of abstract-only (19) and metadata-only (3) references:** Verified at abstract/metadata level only, matching how the manuscript uses them.

---

## 11. Sign-Off Items for Roger (Logged, Not Counted)

1. **Disclosure placeholder (L167):** `This review was drafted with AI assistance. [Roger to state his own review and changes]` awaits Roger's completion before publication.
2. **Figures 1-3 placeholders:** Omitted from `04_MANUSCRIPT.md` by design (Review Desk handles figures during final staging; flagged by `score_review.py`).
3. **Four cooptation modalities framing (L93-L99):** Confirm the explicit first-person proposal framing and the mapping (reason primary, threat conditional on `tau_auto`, blackmail and inspiration ruled out).
4. **Working-reading caveat (L69):** Confirm the explicit caveat that mapping the three environment adjectives (`opaque`, `cooptive`, `irreducible`) onto the three organizational conditions is an interpretive working reading.
5. **Credit wording on L17:** `three durable formal tools` / `deserve direct reconstruction` (mild credit phrasing analogous to `deserve plain credit` in prior reviews); left to Roger's editorial preference.
6. **Length (6,956 raw words before References; 6,573 prose words per `score_review.py`):** Confirm comfort within the 6,153-7,812 late published band.
7. **Access-level mix:** Confirm comfort with 19 abstract-only and 3 metadata-only references strictly bounded to their access levels.
