# Stage 5 Independent Audit and Red Team: Guo, Wu, Hartline, and Hullman (2024) Review

- Project: `/workspace/guo-ai-reliance-review`
- Mode: `book-review` (open-access review, full effort)
- Target manuscript: `pipeline/04_MANUSCRIPT.md` (SHA-256 prefix `71feeaba`)
- Audit date: December 31, 2026 (America/New_York)
- Auditor: Manuscript Auditor (Stage 5, independent of Stages 0-4)

## Verdict and Finding Counts

- **Verdict: REVISE**
- **CRITICAL: 0**
- **MAJOR: 2** (M1, M2)
- **MINOR: 4** (m1, m2, m3, m4)
- **Sign-off items for Roger (logged, not counted):** 5 (SO1-SO5)

Target verification: `pipeline/04_MANUSCRIPT.md` matched expected SHA-256 prefix `71feeaba`. Exact word counts: **6,554 words before References** (writer claimed ~6,555), **791 words in References**, **7,345 words total**; `score_review.py` measures **6,227 body words** (excluding title, keywords, Disclosure, and References), squarely inside the corpus reference band of 6,190 to 7,171 body words (median 6,573). Reference parity is **31:31** in both directions in exact APA 7 Section 9.45 alphabetical order. True quotation count is **21 double-quoted spans** (19 from Guo et al., 2024 arXiv v5, including 1 repeated phrase across L41/L49, 1 two-word defined term on L23, and 2 literal typo citations on L53; plus 1 from Bansal et al., 2021 and 1 from Stark & Vanden Broeck, 2024). All **21 of 21** quotations are **VERIFIED** verbatim, including the rendered p. 10 Figure 2 annotation. All **9 of 9** Algorithmacy Lab entries and every reported numeric value match `rogerSuperBuilderAlpha/algorithmacy-lab` at commit `1e41b0c3`.

---

## Findings

### MAJOR Findings (2)

#### M1. Reference Entry L189 Combines FAccT 2024 and arXiv v5 Instead of Citing the Version Used (APA 7 Ruling)
- **Location:** `pipeline/04_MANUSCRIPT.md`, L189 (and L13 prose cross-reference)
- **Original text (L189):**
  > Guo, Z., Wu, Y., Hartline, J. D., & Hullman, J. (2024). A decision theoretic framework for measuring AI reliance. In *The 2024 ACM Conference on Fairness, Accountability, and Transparency* (pp. 221-236). Association for Computing Machinery. https://doi.org/10.1145/3630106.3658901 (Extended preprint version reviewed: arXiv:2401.15356v5, https://doi.org/10.48550/arXiv.2401.15356)
- **Ruling and evidence:** Under APA 7, the reference list entry must cite the version actually used for quotations and page pins. Both `00_BRIEF.md` (`1614bc8f`) and `01_DECONSTRUCTION.md` (`488ff843`) explicitly directed citing the reviewed arXiv v5 preprint. Live verification confirms:
  - **arXiv v5** (`arXiv:2401.15356v5`, verified via arXiv API and rendered PDF p. 1): stamped `25 Sep 2025` (updated `2025-09-25T02:06:11Z`, first submitted `2024-01-27`), 27 pages (printed page = PDF page 1-27), authors `Ziyang Guo, Yifan Wu, Jason Hartline, Jessica Hullman` (no middle initial `D.` on PDF p. 1 or arXiv metadata), title `A Decision Theoretic Framework for Measuring AI Reliance`, DataCite DOI `https://doi.org/10.48550/arXiv.2401.15356`.
  - **FAccT 2024** (verified via Crossref `10.1145/3630106.3658901` and `facctconference.org/static/papers24/facct24-16.pdf`): 16 typeset ACM pages (`pp. 221-236`; 17 pages in the conference website PDF), authors `Ziyang Guo, Yifan Wu, Jason D. Hartline, Jessica Hullman`, same title.
  - **Pagination conflict:** Every single in-text page pin in the manuscript (`pp. 1, 2, 3, 4, 5-6, 9-10, 12-13, 14-15, 16, 17, 20-22, 23-24, 25-27`) is an arXiv v5 page number. Every single one of those pins would be wrong under FAccT 2024 pagination (`pp. 221-236`), and v5 Footnote 1 (the Blackwell garbling remark on p. 4) does not exist in `facct24-16.pdf` at all.
- **Concrete verified replacement (L189):**
  > Guo, Z., Wu, Y., Hartline, J., & Hullman, J. (2024). *A decision theoretic framework for measuring AI reliance* (arXiv:2401.15356v5). arXiv. https://doi.org/10.48550/arXiv.2401.15356
- **Companion prose note (L13, coordinated with m4):**
  > Against that empirical record, Ziyang Guo, Yifan Wu, Jason D. Hartline, and Jessica Hullman propose a formal statistical framework in *A Decision Theoretic Framework for Measuring AI Reliance* (Guo et al., 2024, pp. 1-27). An earlier version appeared in *The 2024 ACM Conference on Fairness, Accountability, and Transparency* (pp. 221-236, https://doi.org/10.1145/3630106.3658901), and the authors posted an extended 27-page preprint, arXiv:2401.15356v5, on September 25, 2025 (Guo et al., 2024, p. 1). All quotations and page citations come from the v5 preprint unless explicitly attributed to arXiv v4 or the official FAccT 2024 conference website PDF.

#### M2. Style MAJOR: Process Narration, Self-Grading Adjective, and Internal Pipeline-Audit Jargon (L45 and L145)
- **Location:** `pipeline/04_MANUSCRIPT.md`, L45 and L145
- **Original text (L45):**
  > A thorough audit of arXiv v5 alongside the official FAccT 2024 conference website PDF (facct24-16.pdf, 17 pages, 35 references; note that the ACM Digital Library typeset 16-page PDF returned HTTP 403 and was not directly inspected) and arXiv v4 reveals several textual slips, estimation caveats, and version shifts.
- **Original text (L145):**
  > Residual scope limits bound this review. Because the ACM Digital Library typeset 16-page PDF returned HTTP 403, all FAccT 2024 comparisons rest on Crossref metadata and the official FAccT conference website PDF (facct24-16.pdf), while all quotations come strictly from arXiv:2401.15356v5. Because Guo et al.'s OSF code was not executed and Section 5 prints bootstrap density plots without numeric tables, no point estimates were invented from visual plots. Every abstract-only source in the reference list supports only abstract-level claims, and no findings are drawn from metadata-only works. Neither algorithmacy nor this review attributes consciousness, sentience, beliefs, or intent to AI systems; intent belongs solely to human designers, deployers, and institutions.
- **Why:** Under `SUBSTACK_PROSE_MODEL.md` Section 8 (L265) and `/workspace/review-style-corpus/STYLE_GUIDE.md`, `"A thorough audit"` combines process narration with a self-grading adjective, and reporting `"returned HTTP 403"`, `"abstract-only source"`, and `"metadata-only works"` leaks internal pipeline-stage audit terminology into published review prose. The substantive scope bounds (relying on the conference website PDF rather than the ACM Digital Library PDF, not executing the OSF repository code, and not inventing point estimates from density plots) are honest and should stay, stated in plain reader-facing prose.
- **Concrete revision (L45):**
  > Comparing arXiv v5 against arXiv v4 and the official FAccT 2024 conference website PDF (facct24-16.pdf, 17 pages, 35 references) surfaces several textual slips, estimation caveats, and version shifts.
- **Concrete revision (L145):**
  > Three scope limits bound this analysis. FAccT 2024 comparisons rest on Crossref metadata and the official FAccT conference website PDF (facct24-16.pdf) instead of the ACM Digital Library typeset file, while all quotations come from arXiv:2401.15356v5. Guo et al.'s OSF code was not executed, and because Section 5 prints bootstrap density plots without numeric tables, no point estimates were inferred from visual plots. Neither algorithmacy nor this review attributes consciousness, sentience, beliefs, or intent to AI systems; intent belongs solely to human designers, deployers, and institutions.

---

### MINOR Findings (4)

#### m1. Wrong DOI and Transliterated Coauthor Surnames in Schoeffer et al. (2025)
- **Location:** `pipeline/04_MANUSCRIPT.md`, L205
- **Original text:**
  > Schoeffer, J., Jakubik, J., Voessing, M., Kuehl, N., & Satzger, G. (2025). AI reliance and decision quality: Fundamentals, interdependence, and the effects of interventions. *Journal of Artificial Intelligence Research*, 82, 471-501. https://doi.org/10.48550/arXiv.2304.08804
- **Why:** The entry cites the published *Journal of Artificial Intelligence Research* article (Vol. 82, pp. 471-501) but attaches the arXiv preprint DOI instead of the JAIR DOI. Live verification on both Crossref (`10.1613/jair.1.15873`) and the official JAIR landing page (`https://www.jair.org/index.php/jair/article/view/15873`) confirms the JAIR DOI `https://doi.org/10.1613/jair.1.15873` and the published author spellings `Jakob Schoeffer, Johannes Jakubik, Michael Vössing, Niklas Kühl, Gerhard Satzger`. (In-text `Schoeffer et al., 2025` matches the JAIR page.)
- **Concrete verified replacement:**
  > Schoeffer, J., Jakubik, J., Vössing, M., Kühl, N., & Satzger, G. (2025). AI reliance and decision quality: Fundamentals, interdependence, and the effects of interventions. *Journal of Artificial Intelligence Research*, 82, 471-501. https://doi.org/10.1613/jair.1.15873

#### m2. Mixed Preprint and Proceedings Pagination for Lai & Tan (2019)
- **Location:** `pipeline/04_MANUSCRIPT.md`, L37 and L107 (against L195)
- **Original text (L37):**
  > Section 5.1 reanalyzes deception detection in hotel reviews from Vivian Lai and Chenhao Tan, analyzing five conditions that include AI information (Guo et al., 2024, p. 9; Lai & Tan, 2019, p. 5). The original study reported that showing AI predictions and explanations increased adoption and accuracy relative to human-only baselines (Lai & Tan, 2019, pp. 29-35).
- **Original text (L107):**
  > Lai and Tan's deception-detection paper, the first experiment Guo et al. reanalyze, explicitly draws on this numeracy literature when discussing why human participants struggle to interpret machine-learning accuracy displays and feature weights (Lai & Tan, 2019, pp. 2, 8; Peters et al., 2006).
- **Why:** L195 cites the FAT* 2019 proceedings version (`pp. 29-38`, DOI `10.1145/3287560.3287590`), whereas Stage 2 read `arXiv:1811.07901v4` (pp. 1-10). Citing `p. 5` and `pp. 29-35` in consecutive sentences on L37, and `pp. 2, 8` on L107, mixes arXiv preprint page numbers with FAT* proceedings page numbers under a single proceedings reference entry. Because the ACM DL FAT* PDF was not directly read, drop the unverified/mixed page pins rather than guessing proceedings page offsets.
- **Concrete revision (L37):**
  > Section 5.1 reanalyzes deception detection in hotel reviews from Vivian Lai and Chenhao Tan, analyzing five conditions that include AI information (Guo et al., 2024, p. 9; Lai & Tan, 2019). The original study reported that showing AI predictions and explanations increased adoption and accuracy relative to human-only baselines (Lai & Tan, 2019).
- **Concrete revision (L107):**
  > Lai and Tan's deception-detection paper, the first experiment Guo et al. reanalyze, explicitly draws on this numeracy literature when discussing why human participants struggle to interpret machine-learning accuracy displays and feature weights (Lai & Tan, 2019; Peters et al., 2006).

#### m3. Quotation Page-Pin Precision on L39
- **Location:** `pipeline/04_MANUSCRIPT.md`, L39
- **Original text:**
  > Guo et al.'s reanalysis confirms that behavioral reliance levels in the explanation conditions "are higher than the optimal reliance level", yet finds that "despite the over-reliance shown by the original paper", discrimination loss accounts for a substantial share of the gap between behavioral performance and the rational benchmark (Guo et al., 2024, pp. 12-13).
- **Why:** Both quoted strings (`"are higher than the optimal reliance level"` and `"despite the over-reliance shown by the original paper"`) appear on **p. 12** of arXiv v5; p. 13 contains Figure 5 and the final clause of Section 5.2. Tightening the citation to `p. 12` pins both quotations to their exact page.
- **Concrete revision:**
  > Guo et al.'s reanalysis confirms that behavioral reliance levels in the explanation conditions "are higher than the optimal reliance level", yet finds that "despite the over-reliance shown by the original paper", discrimination loss accounts for a substantial share of the gap between behavioral performance and the rational benchmark (Guo et al., 2024, p. 12).

#### m4. Minor Roadmap Word "below" in Edition Note (L13)
- **Location:** `pipeline/04_MANUSCRIPT.md`, L13
- **Original text:**
  > All quotations and page citations below come from the v5 preprint unless explicitly attributed to arXiv v4 or the official FAccT 2024 conference website PDF.
- **Why:** Removing `"below"` keeps the edition note clean under `STYLE_GUIDE.md` while folding in the FAccT 2024 DOI per M1.
- **Concrete revision:** See companion prose note under M1 above.

---

## Check-by-Check Audit Record

### 1. Citations and APA 7 Audit (31:31 Parity, Zero Fabrication)
- **Parity:** 31 in-text author-year citation sets match 31 reference entries 1:1 in both directions. Zero uncited references, zero missing entries.
- **APA 7 Section 9.45 alphabetical order:** Verified exact from Agarwal (2023) through Wu et al. (2024), including Algorithmacy Lab (2026a-i) alphabetized by title.
- **APA 7 Section 9.8 author lists & full given names:** Every author's full name was checked against the primary PDF, Crossref, arXiv API, or publisher page:
  - Target paper: `Ziyang Guo, Yifan Wu, Jason Hartline [Crossref FAccT: Jason D. Hartline], Jessica Hullman`: verified.
  - All 21 non-target external references resolved live via Crossref, OpenAlex, arXiv API, Sociologica, or JAIR. Zero fabricated references.
  - Specific fixes identified: **M1** (L189 combined FAccT/v5 entry), **m1** (L205 Schoeffer et al. JAIR DOI `10.1613/jair.1.15873` and `Vössing, M., Kühl, N.`), **m2** (L37/L107 Lai & Tan mixed pagination).
  - Verified clean on spot-check: Stark & Pais (2020) confirmed `14(3), 47-72` directly on Sociologica (`article/view/12221`); Watkins & Stark (2018) confirmed `12(1), 65-80`, `Elizabeth Anne Watkins`; Schemmer et al. (2023) confirmed `Kuehl, Niklas` on Crossref `10.1145/3581641.3584066`; Vaccaro et al. (2024) confirmed `Nature Human Behaviour, 8(12), 2293-2303`; Bansal et al. (2021), Blackwell (1953), Buçinca et al. (2021), Campagner et al. (2026), Fogliato et al. (2021), Fok & Weld (2024), Gneiting & Raftery (2007), Howard (1966), Kong et al. (2026), Lee & See (2004), Peters et al. (2006), Reyna & Brainerd (2023), Stark & Vanden Broeck (2024), Wu et al. (2024) all verified.
- **Abstract-only & metadata-only bounds:** All 11 abstract-only sources (Agarwal et al., 2023; Blackwell, 1953; Buçinca et al., 2021; Fok & Weld, 2024; Gneiting & Raftery, 2007; Howard, 1966; Lee & See, 2004; Peters et al., 2006; Schemmer et al., 2023; Schoeffer et al., 2025; Wu et al., 2024) are cited strictly at abstract level without invented page numbers or internal details. Zero metadata-only sources (Blackwell, 1951; Raiffa & Schlaifer, 1961; Li et al., 2022) are cited.

### 2. Quotation Audit (21 of 21 VERIFIED; Rendered Figure Check Complete)
True count: **21 double-quoted spans** (no nested-quote inflation; Q12 and Q13 repeat the same 7-word phrase; Q4 is a 2-word defined term; Q17 and Q18 are literal typo citations).

| # | Line | Quoted Text (abbreviated) | Cited Source & Page | Access Level | Status |
|---|---|---|---|---|---|
| Q1 | L15 | "the current definition of appropriate reliance..." | Guo v5, p. 1 (Abstract) | FULL TEXT + PNG | VERIFIED |
| Q2 | L15 | "We propose a formal definition of reliance..." | Guo v5, p. 1 (Abstract) | FULL TEXT + PNG | VERIFIED |
| Q3 | L21 | "confounds two challenges a human may face..." | Guo v5, p. 2 (Sec. 1) | FULL TEXT | VERIFIED |
| Q4 | L23 | "human recommendation" | Guo v5, p. 3 (Sec. 2) | FULL TEXT | VERIFIED |
| Q5 | L31 | "Our framework enables evaluating reliance..." | Guo v5, p. 16 (Sec. 6) | FULL TEXT | VERIFIED |
| Q6 | L31 | "may not be suitable for every real world case" | Guo v5, p. 17 (Sec. 6.1) | FULL TEXT | VERIFIED |
| Q7 | L31 | "discrimination loss can be caused by two..." | Guo v5, p. 17 (Sec. 6.1) | FULL TEXT | VERIFIED |
| Q8 | L37 | "The reliance loss between the explanation conditions is not significantly different due to large uncertainty" | Guo v5, p. 10 (Fig. 2C) | RENDERED PNG (`p10-10.png`) | VERIFIED |
| Q9 | L39 | "explanations increased the chance that humans will accept..." | Bansal et al. (2021), p. 1 | FULL TEXT / arXiv | VERIFIED |
| Q10 | L39 | "are higher than the optimal reliance level" | Guo v5, pp. 12-13 (exact: p. 12, Sec. 5.2.2) | FULL TEXT | VERIFIED (see m3) |
| Q11 | L39 | "despite the over-reliance shown by the original paper" | Guo v5, pp. 12-13 (exact: p. 12, Sec. 5.2.2) | FULL TEXT | VERIFIED (see m3) |
| Q12 | L41 | "is lower for the no anchoring condition" | Guo v5, p. 15 (Sec. 5.3.2) | FULL TEXT | VERIFIED |
| Q13 | L49 | "is lower for the no anchoring condition" | Guo v5, p. 15 (Sec. 5.3.2) | FULL TEXT | VERIFIED |
| Q14 | L49 | "the anchoring effect condition can improve the reliance loss..." | Guo v5, p. 26 (App. C.3) | RENDERED PNG (`p25_27-26.png`) | VERIFIED |
| Q15 | L51 | "The human has an inner model of the data-generating process..." | Guo v5, p. 3 (Sec. 2) | FULL TEXT | VERIFIED |
| Q16 | L53 | "the explanations can improve the behavioral performance..." | Guo v5, p. 25 (App. C.2) | FULL TEXT + PNG | VERIFIED |
| Q17 | L53 | "Northwestern Univerisity" | Guo v5, p. 1 | RENDERED PNG (`p1-01.png`) | VERIFIED |
| Q18 | L53 | "Yifan wu" | Guo v5, p. 1 (ACM ref block) | RENDERED PNG (`p1-01.png`) | VERIFIED |
| Q19 | L65 | "a Möbius-like topology with no inside or outside" | Stark & Vanden Broeck (2024), p. 16 | FULL TEXT | VERIFIED |
| Q20 | L69 | "Our framework can be applied to situations..." | Guo v5, p. 17 (Sec. 6.1) | FULL TEXT | VERIFIED |
| Q21 | L95 | "in practice actions taken to improve one form of loss..." | Guo v5, p. 16 (Sec. 6) | FULL TEXT | VERIFIED |

**Rendered-page figure check:** Page 1, Page 10 (Figure 2), Page 25 (Figure 8), Page 26 (Figure 9 & Appendix C.3), and Page 27 (Figure 10) were rendered at 150 DPI via `pdftoppm` and visually inspected. Figure 2 annotation C on p. 10 reads verbatim: `"C) The reliance loss between the explanation conditions is not significantly different due to large uncertainty."` Figure 10 annotation C on p. 27 reads verbatim: `"C) The non-anchoring condition has less reliance loss than the anchoring condition."`

### 3. Errata Audit and FAccT 2024 Applicability Ruling
All three errata raised in Section 4 ("Version Drift, Identification Limits, and Appendix Errata") are **accurate, verified against both arXiv v5 and `facct24-16.pdf`, and framed proportionately** (explicitly bounded as editorial/estimation caveats that do not overturn the core payoff-space decomposition):
1. **T1 (Appendix C figure cross-reference slip, L47):** Verified in arXiv v5 pp. 25-27 (App. C.2 and C.3 cite Figure 8A/8B/8C, which is Bansal et al., instead of Figure 9 for Lai & Tan and Figure 10 for Fogliato et al.). **Applies to FAccT 2024 too:** in `facct24-16.pdf` p. 17, App. C.2 (Lai & Tan, Fig. 6) and App. C.3 (Fogliato et al., Fig. 7) commit the exact same copy-paste slip, citing `Figure 5A/5B/5C/5D` (Bansal et al.).
2. **p. 26 anchoring inversion (L49):** Verified in arXiv v5 p. 26 (App. C.3 claims `"the anchoring effect condition can improve the reliance loss over the non-anchoring effect condition"`, inverting Section 5.3 p. 15 and Figure 10C p. 27). **Applies to FAccT 2024 too:** `facct24-16.pdf` p. 17 contains the exact same inverted sentence contradicting its own Figure 7C and Section 5.3.
3. **Assumption (1) version drift (L51):** Verified directly by comparing `facct24-16.pdf` p. 2 (`"(1) The human makes their own prediction about each instance prior to seeing the AI recommendation for that instance."`) against arXiv v5 p. 3 (`"The human has an inner model of the data-generating process that enables them to make their own prediction about each instance."` ). Because FAccT 2024 retains the strict pre-exposure timing clause, the drift occurs specifically in the post-FAccT update to arXiv v5.
4. **Algorithm 6 indexing slip and minor typos (L53):** Algorithm 6 and the typos (`"Yifan wu"`, `"Northwestern Univerisity"`, and `"Received 20 February 2007; revised 12 March 2009; accepted 5 June 2009"`) are all confirmed in both arXiv v5 and `facct24-16.pdf`.

### 4. Coverage, Upstream Fidelity, and Lab Grounding
- **Coverage:** Every section of Guo et al. (2024) logged in Stage 1 (`01_DECONSTRUCTION.md`, 27/27 pages: Abstract, Sec. 1-6.1, Appendices A-C, Tables 1-5, Figures 1-10, Footnotes 1-4) is represented accurately.
- **Upstream fidelity:** All six Stage 3 propositions (P1-P6), Table 1's seven comparative dimensions, and the four open questions are preserved without inflating claim strength or dropping concessions.
- **Lab grounding:** All 9 `Algorithmacy Lab (2026a-i)` paths resolve at commit `1e41b0c3` via the GitHub API, and every reported statistic in L115 and L117 was independently recomputed from `results/summary.json` and verified to the fourth decimal place (including Wave 183 `0.6543, 0.5306, 0.0711, 0.6666, 0.8520`; Wave 207 `0.6479, 0.4494, 0.6978, 0.6683`; Wave 216 `0.6479, 0.5226, 0.4961, 0.7829`; uncertainty calibration `0.1074, 0.0360, 0.1354, 0.7250, 0.1784, 0.7192`; Wave 160 `0.5306, 0.6779, 0.0931`; Wave 190 `0.0768, 0.1072, 0.1807, 0.0682, 0.6654, 0.6459`; Wave 92 XOR `0.358628` -> `35.9%`; four-mode Möbius `0.0000, 0.0703, 0.1489, 0.7750`; Wave 124 Spearman `-0.3841, 0.1562, -0.1321`). Every zero-integration regime is explicitly flagged as a possible triad exit and never recommended.

### 5. Theory Fidelity to Roger's December 19, 2026 Definitions
- **Oracy, literacy, algorithmacy (L59):** Exact verbatim match with people as grammatical subjects (`ostensive, parochial, directly dyadic` / `speaking and hearing`; `symbolic, representational, moderated dyadic` / `reading and writing`; `opaque, cooptive, irreducible (fully mediated) triadic` / `intent specification and idempotent interpretation`).
- **Möbius credits (L65):** Credits Stark & Vanden Broeck (2024), Stark & Pais (2020), and Watkins & Stark (2018) with verified page pins.
- **Numeracy model rather than Ong (L63, L105-L109):** Explicitly grounded in Reyna & Brainerd (2023) and Peters et al. (2006), explicitly rejecting an Ong-style media-evolution narrative.
- **Algorithmacy distinct from legibility (L63, L99):** Explicitly stated and argued against Blackwell-garbling/explanation remedies.
- **No AI-mind claims (L65, L113, L145):** Explicitly disavowed three times; zero anthropomorphic slip.
- **Four cooptation modalities (L75-L79):** Explicitly framed as Roger's own theoretical proposal building on Stark (`"I propose organizing platform cooptation across four modalities: threat, blackmail, inspiration, and reason. This four-modality framework is my own theoretical proposal building on Stark"`), with blackmail and inspiration explicitly excluded from standard decision-support workflows.
- **Authorial "I" (L57, L65, L75, L113):** Sparing solo `"I"` (0.8 per 1,000 words, inside the 0.14-2.75 band); zero editorial `"we"`.

### 6. Fairness and Adversarial Red-Team Objections (Ranked by Damage)
The review is fair to Guo et al. (2024): it reconstructs their payoff-space contribution before critiquing it, credits what algorithmacy integrates (L137), and treats the appendix errata proportionately. Strongest objections a critical reviewer or the authors themselves would raise:

1. **Objection 1 (Highest damage): Exogenous scoring rules are a modular design input, not a hidden ideological assumption.** Guo et al. could reply that statistical decision theory intentionally treats `S(a, theta)` as an explicit parameter so any stakeholder: judge, defense counsel, or regulator: can plug in their own loss matrix and recompute `R`, `R^m`, reliance loss, and discrimination loss. *What answers it:* Acknowledge in one sentence (or keep clear in Section 7) that while `S(a, theta)` is formally plug-in, deployed platforms institutionalize a *single* scoring rule in dashboards, audit logs, and model training, so multi-stakeholder disagreement is not resolved merely by formal modularity. (Already substantially addressed in L89 and Open Question 1 on L143.)
2. **Objection 2 (High damage): The Blackwell garbling tension in Footnote 1 vs. Section 5.2 is not a contradiction because humans are boundedly rational.** Guo et al. explicitly state that explanations are a Blackwell garbling *for a rational Bayesian agent* (so `R` does not move), while *behavioral* humans fail to extract all information from `(x, y^AI)` and may therefore benefit from explanations that reduce discrimination loss (`R^m - B`). *What answers it:* The manuscript already distinguishes `R` from behavioral loss on L93-L95, and counters with empirical HCI evidence (Bansal et al., 2021; Buçinca et al., 2021; Fok & Weld, 2024) showing that explanations in practice often raise blind acceptance rather than signal discrimination.
3. **Objection 3 (Moderate damage): Boolean-network micro-foundations have a wide gap to human reliance experiments.** A skeptical FAccT/HCI reviewer will ask why 3-node and 6-node Boolean transition systems (L113-L117) add weight to an empirical HCI critique. *What answers it:* L113 already states the wide validation gap and frames the 9 studies strictly as modest formal analogies rather than empirical proof; no change required.
4. **Objection 4 (Low-moderate damage): Non-execution of the OSF repository code limits the Algorithm 6 critique.** Without running the authors' OSF scripts, one cannot know whether Algorithm 6's indexing slip is only a LaTeX pseudocode typo or a live implementation bug. *What answers it:* L53 and L143 already state this boundary candidly and call for independent execution.

### 7. Prose Audit (HYGIENE and STYLE Reported Separately)

#### A. Hygiene (PASS)
- `python3 /home/box/writing-shared/clean_prose.py pipeline/04_MANUSCRIPT.md --inspect`: **0 flags** (53,665 chars).
- Em dashes: **0**. En dashes: **0**. Spaced hyphens used as dashes: **0**.
- Body bold: **0** (only structural label `**Keywords:**` on L5).
- Formulaic `"not X, but Y"`: **0**.
- Subtitle in title: **None** (`# Decision-Theoretic AI Reliance Under Algorithmacy`).
- Plain page numbers: **PASS** (all standard numerals; `428:14-428:15` is standard ACM PACMHCI article:page format, with zero star pagination or backslash escapes).
- Banned AI tells: **0** outside the style items flagged below.

#### B. Style Match Against `STYLE_GUIDE.md` and `SUBSTACK_PROSE_MODEL.md` Section 8 (REVISE: 1 MAJOR, 1 MINOR)
- **MAJOR (M2):** Process narration and self-grading (`"A thorough audit"`, `"returned HTTP 403"`, `"abstract-only source"`, `"metadata-only works"`) on L45 and L145.
- **MINOR (m4):** `"below"` in L13 edition note.
- **Clean checks:** Zero `"First, / Second, / Third,"` ordinal chains; zero `"Below, I"` roadmaps; zero editorial `"we"`; zero praise/grading adjectives about Guo et al. or their paper; zero rhetorical questions; zero front-loaded `"Because"` sentences over 40 words; closing paragraph (L147) ends cleanly on what the paper accomplishes and where its boundary lies without grading it.
- **Length ruling:** **ACCEPTABLE / IN BAND.** 6,554 words before References (6,227 body words in `score_review.py`) sits squarely inside the corpus reference band of 6,190 to 7,171 body words (median 6,573).
- **Note on `score_review.py` metrics:** Band score is 77.8% (7 of 9 metrics in band; `citations_per_1000w` at 21.2 and `rather_than_per_1000w` at 0.0 because the draft consistently uses `"instead of"` per Roger's Gemini final preference: acceptable). The two script hard-rule flags (`no placeholders left: 1` for L151 Disclosure, and missing Figure 1-3 placeholders) are logged as sign-off/downstream items, not defects.

---

## Unverified Items
1. **ACM Digital Library typeset 16-page PDF** (`https://doi.org/10.1145/3630106.3658901`, pp. 221-236): ACM DL returned HTTP 403; verified via Crossref metadata and the official 17-page FAccT conference website PDF (`facct24-16.pdf`).
2. **Guo et al. OSF repository code:** Not executed; Algorithm 6's indexing slip is verified in the v5 and FAccT pseudocode only, not in live code.
3. **11 abstract-only references:** Verified via Crossref/arXiv/publisher metadata and abstracts only; bounded strictly to abstract-level claims in the manuscript.

## Sign-Off Items for Roger (Logged, Not Counted)
- **SO1 (L151):** Complete the AI-use Disclosure placeholder (`[Roger to state his own review and changes]`).
- **SO2 (L75-L79):** Confirm the framing of the four cooptation modalities (`threat, blackmail, inspiration, reason`) as Roger's proposal building on Stark, and the exclusion of blackmail and inspiration for decision-support workflows.
- **SO3 (L3, L13, L147 vs. L189):** Confirm keeping `Jason D. Hartline` (Crossref FAccT) in prose while using `Hartline, J.` (arXiv v5 PDF) in L189, or standardize prose to `Jason Hartline` to match v5.
- **SO4 (Figures 1-3):** Confirm that Figures 1-3 will be added downstream at Review Desk (Table 1 is already present in the manuscript).
- **SO5 (11 abstract-only sources):** Confirm acceptance of the 11 abstract-only background references (all strictly bounded to abstract-level claims).
