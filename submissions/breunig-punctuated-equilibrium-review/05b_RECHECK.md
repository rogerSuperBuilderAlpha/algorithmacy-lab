# Stage 6b Recheck: "Punctuated Equilibrium Under Algorithmacy"

- Project: /workspace/breunig-punctuated-equilibrium-review/
- Target: pipeline/04_MANUSCRIPT_REV1.md (def3bb6e)
- Baseline: pipeline/04_MANUSCRIPT.md (76217e91)
- Previous audit: pipeline/05_AUDIT_AND_REDTEAM.md (af05bdce), including the appended correction to Ruling 1
- Change log: pipeline/HANDOFF_06A.md (800ab4cf)
- Date: December 31, 2026 (America/New_York)

## Verdict

REVISE

- CRITICAL: 0
- MAJOR: 2
- MINOR: 0

All eight Stage 5 findings (M1-M4, m1-m4) are resolved. The ACA date on L10 is a factual error, and two lines retain traces of the cut @twittwoods post. Both are new counted findings.

## 1. Status of Stage 5 Findings

- **M1, RESOLVED.** L56: "In oracy, people navigate an ostensive, parochial, directly dyadic environment; its competencies are speaking and hearing, its interpretive move is sensemaking, and its record of thought is memory."
- **M2, RESOLVED.** L72 matches the corrected replacement exactly: "A basic theoretical tension sits at the core of the Element's claim to stand as a general theory of politics. Breunig, Koski, and Workman describe error accumulation, disproportionate information processing, and institutional friction in detail, yet their generator of punctuations remains largely exogenous and passive (Breunig et al., 2026, pp. 8-14, 34)." L72 itself is fixed; remaining traces on L134 and L145 are counted separately as n2.
- **M3, RESOLVED.** L143: "## Propositions, Scope Limits, and Null Findings". L78: "Small-model in-silico experiments again supply an analogical baseline, alongside refutations that guard against overclaiming."
- **M4, RESOLVED.** L18: "Reconstructing the book on its own terms means crediting its distributional toolkit, its cross-national empirical replications, and its emphasis on organizational analytical capacity (Breunig et al., 2026, pp. 28-31, 44, 51-55, 71)." L38: "That arc traces how policy scholars measure and interpret documented political attention across national settings." L48: "That statistical apparatus gives policy science a standardized way to compare institutional friction across countries and decades." L165: "Breunig, Koski, and Workman consolidate three decades of comparative agenda-setting research into an account of how boundedly rational institutions process documented political information (Breunig et al., 2026, pp. 1-73). Their Element holds where legislative archives, annual budgets, and mutually exclusive topic codes record how public attention moves." The closing sentence, unchanged, still states the boundary.
- **m1, RESOLVED.** L10 now reads "Germany put into force a citizenship law rewriting rules that had endured since 1914 (Breunig et al., 2026, pp. 1-2)."
- **m2, RESOLVED.** L203: "Breunig, C., Koski, C., & Workman, S. (2026). *Punctuated equilibrium theory: A policy theory of politics*. Cambridge University Press. https://doi.org/10.1017/9781009666244". The year remains 2026.
- **m3, RESOLVED.** L151: "Computational null findings from the same lab repository guard directly against overclaiming."
- **m4, RESOLVED.** L106: "In Chapter 1, the authors contend that open democratic systems process information more effectively than authoritarian regimes (Breunig et al., 2026, p. 4). In Chapter 5, however, they acknowledge recent skepticism and quote Annemieke van den Dool and Jialin Li's review concluding that empirical studies "confirm a punctuated equilibrium pattern of policymaking in China but provide only limited evidence for more intense punctuations compared with democracies" (Breunig et al., 2026, p. 62; van den Dool & Li, 2023, p. 283)."

## 2. Required Rulings and Open Findings

### Ruling 1: ACA date (n1, MAJOR)

The date is wrong. Congress.gov, read live, records for H.R. 3590, the Patient Protection and Affordable Care Act: "Latest Action: 03/23/2010 Became Public Law No: 111-148" (https://www.congress.gov/bill/111th-congress/house-bill/3590). The GovInfo text of Public Law 111-148 likewise opens with "Mar. 23, 2010". The newly rendered image of printed p. 1 (PDF p. 7) reads "On March 10, 2010, President Obama signed the Patient Protection and Affordable Care Act". The review repeats that date in Roger's own voice. This is a finding and is removed from the sign-off list. Naming the book's slip adds nothing to the opening, so change the date only.

- Original L10 sentence: "On March 10, 2010, the United States enacted the Affordable Care Act after decades of stalled healthcare reform, and on June 27, 2024, Germany put into force a citizenship law rewriting rules that had endured since 1914 (Breunig et al., 2026, pp. 1-2)."
- Exact replacement: "On March 23, 2010, the United States enacted the Affordable Care Act after decades of stalled healthcare reform, and on June 27, 2024, Germany put into force a citizenship law rewriting rules that had endured since 1914 (Breunig et al., 2026, pp. 1-2)."

### Ruling 2: Traces of Woods's post (n2, MAJOR, grouped)

Both phrases are traces. Neither repeats the phrase "what generates the punctuations and sustains the equilibria", but both carry Woods's framing.

- **L134:** "dynamics conjecture" condenses Woods's "a conjecture about the dynamics of a system". It is the only use of "conjecture" in REV1. 02_RESEARCH_SYNTHESIS.md L115 attributes this characterization to reviewers, 03b_OUTLINE.md L30 uses the identical phrase "dynamics conjecture" for the @twittwoods critique, and the Stage 3 table cites this cell to "p. 34; @twittwoods critique" (03_ALGORITHMACY_ANALYSIS.md L157).
  - Original L134: "| Generator of Punctuations | Under-specified dynamics conjecture relying on exogenous shocks, error accumulation, and friction release (p. 34) | Candidate endogenous generator: active triadic cooptation and curation parameter shifts reshaping collective salience |"
  - Exact replacement: "| Generator of Punctuations | Under-specified account relying on exogenous shocks, error accumulation, and friction release (p. 34) | Candidate endogenous generator: active triadic cooptation and curation parameter shifts reshaping collective salience |"
  - The cell keeps "Under-specified" and the same list of mechanisms and page. Those mechanisms are consistent with printed p. 34, which discusses new actors and events that mobilize attention, error accumulation, and over-correction.
- **L145:** "the dynamics-generator critique" refers to an unnamed critique that no longer appears in the text. Stage 3's Proposition 2 calls it "the @twittwoods generator critique" (03_ALGORITHMACY_ANALYSIS.md L164).
  - Original phrase at L145: "offering a testable answer to the dynamics-generator critique (Algorithmacy Lab, 2026g)."
  - Exact replacement: "offering a testable answer to the critique that the Element's generator of punctuations is largely exogenous and passive (Algorithmacy Lab, 2026g)."
- **Whole-file search:** REV1 contains no mention of Woods, @twittwoods, or early social media reception. Every shared two-to-four-word sequence with the post was checked; all are ordinary phrases such as "punctuated equilibrium" and "a theory of", plus "what generates" in the L70 heading "What Generates Punctuations in a Platform Triad". That heading, the L134 row label "Generator of Punctuations", and "generator of punctuations" on L72 and L76 use the review's own exogenous-versus-endogenous argument and are not traces. L78 "sustains positive five-node integration" concerns a lab result. The remaining uses of "equilibria" are in the titles of references at L209 and L217. No other trace was found.

### Ruling 3: L72 paragraph length and flow

Acceptable as written. L72 is 52 words in two complete sentences. STYLE_GUIDE.md describes usual paragraphs of about 90 to 125 words, and score_review.py measures the average, which is 105.6 words, inside its band of 91.2 to 125.6. The book-review exemplars also use shorter paragraphs to open a line of argument; adaptationism-under-algorithmacy.md opens paragraphs of 32 and 60 words with sentences such as "Orzack organizes his Element around three anchors". Merging L72 with L74 would produce a 150-word paragraph.

L68 ends by saying that cleaner taxonomies cannot substitute for tracking how platforms mediate attention, and the L70 heading starts a new section on the causes of punctuations. L72 names the tension under that heading. L74 opens "In the Element's account, signals arrive from an external environment", which spells out the exogenous and passive account named at the end of L72. L76 then offers the endogenous alternative. No change is needed.

## 3. Regression Checks

- **Diff:** Both files have 241 lines of content. Twelve lines changed: L10, L18, L38, L48, L56, L72, L78, L106, L143, L151, L165, and L203. Every change is at a fix site and matches HANDOFF_06A.md. No lines were added or removed.
- **Parity:** 35 distinct in-text works and 35 reference entries, with none missing and none uncited. Individual citation occurrences rose from 177 to 178 because m4 split one citation across p. 4 and p. 62. No proposed fix changes any citation.
- **Quotations:** 16 of 16 intact and identical to the baseline, including the two occurrences of the p. 40 phrase and the Stark and Vanden Broeck quotation at L104.
- **Figures:** L28, L30, L34, L36, and L46, describing Figures 1-4, are unchanged.
- **Theory fidelity:** PASS. Oracy on L56 now matches the December 19 definition. Literacy (L56), algorithmacy and the three parallel conditions (L58), the numeracy model over Ong (L60), algorithmacy as distinct from legibility (L64), and the three-way Möbius citations with entries (L90, L104, L159) are unchanged. Cooptation remains Roger's proposal (L90), lab work remains labeled in-silico, and L149 still disclaims claims about AI minds.
- **Disclosure:** L169 is byte-identical to /workspace/kernohan-surething-review/pipeline/06_FINAL.md by cmp.
- **Length and voice:** 6,683 score words, inside 6,190-7,171. Authorial "I" is 2.09 per 1,000 words, inside 0.14-2.75. The open fixes leave the word count essentially unchanged. No editorial "we" outside quotations and no third-person self-reference.
- **Hygiene:** 0 em dashes, 0 en dashes, 0 spaced hyphens used as dashes, 0 body bold, 0 "not X, but Y" outside quotations, no subtitle. clean_prose.py --inspect reports 0 flags on REV1.
- **Style:** The grading words and grading ending flagged at Stage 5 are gone, and the revisions add none. The body contains no tool, file, or access-label talk. The single scope note at L153 is unchanged. No new style defect was introduced. The remaining problems are the factual error in n1 and the attribution traces in n2.

Once n1 and n2 are applied exactly as written, no counted finding remains.

## 4. Unverified Items

- The 17 secondary studies listed on L153 remain verified only from their abstracts, and Eldredge & Gould (1972) and Ostrom (1990) only for bibliographic context. None of these citations changed.
- The Cambridge Core page returned HTTP 429 at Stage 5; it was not rechecked because the 2026 citation did not change.

## 5. Sign-Off Items for Roger (Not Counted)

1. L169 Disclosure, byte-identical to Kernohan 06_FINAL.md.
2. Whether to add Figures 1-3; score_review.py still notes their absence, and Table 1 is present.
3. The four cooptation modalities as Roger's proposal (L90-L98).
4. The 17 abstract-based and 2 bibliographic-context secondary references on L153.
