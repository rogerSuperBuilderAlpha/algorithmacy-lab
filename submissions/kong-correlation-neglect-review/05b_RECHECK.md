# Stage 6b Final Recheck: Kong et al. (2026) Correlation Neglect Review

- Project: `/workspace/kong-correlation-neglect-review/`
- Mode: book-review (open-access review of arXiv:2611.05870v1)
- Target: `pipeline/04_MANUSCRIPT_REV1.md` (SHA-256 prefix `1631392a`, matches the stated hash)
- Baseline: `pipeline/04_MANUSCRIPT.md` (`3e90ab12`)
- Stage 5 audit: `pipeline/05_AUDIT_AND_REDTEAM.md` (`0a437aae`)
- Fix log: `pipeline/HANDOFF_06A.md` (`6491c73a`)
- Words before References: 6,940 (baseline 6,956). Total words: 8,057.

## Verdict: ACCEPT

- CRITICAL: 0
- MAJOR: 0
- MINOR: 0

All six Stage 5 findings are resolved. The four extra grading-word edits introduce no new problem, change no claim's strength, and drop no concession, citation, or quotation. The diff touches only the fix sites and those four extra sites. Sign-off items remain logged and are not counted.

## 1. Finding status

### C1. Author given names. RESOLVED

- L3 now reads: "In *AI-Assisted Classification Under Correlation Neglect and Trust*, Dingwen Kong, Liang Lyu, Saurabh Amin, Amine Bennouna, Daniel Huttenlocher, and Asuman Ozdaglar formalize this overlap hazard in a Gaussian cue-pool model and test its parameters on the ChatBench human-AI dataset (Kong et al., 2026, pp. 1, 9)."
- L13 now reads: "Against that empirical backdrop, Dingwen Kong, Liang Lyu, Saurabh Amin, Amine Bennouna, Daniel Huttenlocher, and Asuman Ozdaglar offer a unified behavioral explanation in *AI-Assisted Classification Under Correlation Neglect and Trust* (Kong et al., 2026, pp. 1-37)."
- A case-insensitive search of REV1 finds 0 occurrences of "Deyu" and 0 of "Linxuan". "Dingwen" and "Liang" each appear twice, on L3 and L13.
- Re-verified against page 1 of `source/kong_2026_correlation_neglect.pdf`, which prints Dingwen Kong and Liang Lyu.
- L229 is unchanged: "Kong, D., Lyu, L., Amin, S., Bennouna, A., Huttenlocher, D., & Ozdaglar, A. (2026). *AI-assisted classification under correlation neglect and trust* (arXiv:2611.05870v1). arXiv. https://doi.org/10.48550/arXiv.2611.05870". The initials match the corrected given names.
- L163 uses surnames only and is unchanged.

### M1. Praise and grading modifiers. RESOLVED

- L25: "Footnote 3 describes this linear rule as \"a substantial simplification adopted for conceptual clarity\" (Kong et al., 2026, p. 5)." Removed "candidly".
- L55: "Appendix H notes that the two approaches \"differ in their relative ordering across the two AIs\" (Kong et al., 2026, p. 26)." Removed "honestly".
- L59: "Nothing in the preprint suggests fabrication, and Broader impacts warns that its prescriptions \"need not transfer to high-stakes domains such as medicine or hiring\" (Kong et al., 2026, p. 10)." Removed "appropriately".
- L105: "The authors diagnose the reversal as informational: \"The reason is informational rather than behavioral\" because live workers do not merely see a clipped scalar score; they read \"the AI's actual answer\" and conclude that \"the granularity of information the worker receives is equally important\" (Kong et al., 2026, pp. 10, 29)." Replaced "accurately:" with "as informational:", which restates the quoted diagnosis and does not strengthen it.
- L129: "Finally, Wave 124 (24 systems) reports negative and null correlations between singleton actual causation and Pearl or Shapley counterfactual attribution (Spearman -0.3841) and between system integration or strict macro emergence and the Relational Governance Index (0.1562 and -0.1321), confirming that formal causal irreducibility does not map automatically onto legal blame assignment (Algorithmacy Lab, 2026f)." Removed "honest".

### m1. APA 7 reference order. RESOLVED

- L171: "Agarwal, N., Moehring, A., Rajpurkar, P., & Salz, T. (2023). *Combining human expertise with artificial intelligence: Experimental evidence from radiology* (NBER Working Paper No. 31422). National Bureau of Economic Research. https://doi.org/10.3386/w31422"
- L173: "Agarwal, N., Moehring, A., & Wolitzky, A. (2025). *Designing human-AI collaboration: A sufficient-statistic approach* (NBER Working Paper No. 33949). National Bureau of Economic Research. https://doi.org/10.3386/w33949"
- L235: "Levy, G., Moreno de Barreda, I., & Razin, R. (2022). Persuasion with correlation neglect: A full manipulation result. *American Economic Review: Insights*, 4(1), 123-138. https://doi.org/10.1257/aeri.20210007"
- L237: "Levy, G., & Razin, R. (2015). Correlation neglect, voting behavior, and information aggregation. *American Economic Review*, 105(4), 1634-1645. https://doi.org/10.1257/aer.20140134"
- The four entries are the same entries as in the baseline, only reordered. Rajpurkar now precedes Wolitzky, and Moreno de Barreda now precedes Razin. A full alphabetical scan of all 45 entries finds no remaining order error.

### m2. Quotation integration on L33. RESOLVED

- L33 now reads: "Figure 2b illustrates the resulting non-monotonic accuracy curve; Section 3.2 summarizes it: \"The non-monotonicity is the signature of correlation neglect\" (Kong et al., 2026, p. 8)."
- The quotation is unchanged and still sits on p. 8.

### m3. "leverage" on L155. RESOLVED

- L155 now reads: "Splitting mediation across genuinely independent AI vendors with separate training pipelines preserves a higher human causal share than coupling models that crosscheck or share training corpora (Algorithmacy Lab, 2026g)."
- The comparative "preserves more" became "preserves a higher human causal share". The comparison is the same, and the noun now names the Wave 184 metric.

### m4. Pagination meta-talk on L13. RESOLVED

- L13 now reads: "The manuscript carries a NeurIPS 2026 poster listing (poster 152625), while the NeurIPS 2026 proceedings remain unpublished, so this review cites the November 4, 2026 arXiv preprint (arXiv:2611.05870v1) (Kong et al., 2026, pp. 1-37)."
- The phrase "using plain printed page numbers that match PDF pages 1 through 37" is gone. The edition note, the poster listing, and the citation remain.

## 2. Four extra grading-word edits

Ruling: none of the four introduces a new problem, changes the strength of a claim, or drops a concession, citation, or quotation.

- L15, extra edit 1. Old: "Section 1 sharpens that point:". New: "Section 1 further specifies that point:". The verb no longer grades the section. The following quotation is unchanged and remains on p. 1, Section 1.
- L17, extra edit 2. Old: "contribute three durable formal tools". New: "Kong and his coauthors contribute three formal tools to the complementarity literature." The coordinator accepts this change. Removing "durable" drops an evaluative adjective and leaves the claim that the authors contribute three formal tools. The next sentence still names the three tools and keeps the citation (Kong et al., 2026, pp. 2, 7-9). "Those analytical moves deserve direct reconstruction" is unchanged and stays a sign-off item.
- L29, extra edit 3. Old: "derives the paper's signature three-region phase diagram". New: "Section 3.2 derives the paper's three-region phase diagram under strict correlation neglect (alpha-hat = 0) in Theorem 3.2 and Figures 1 and 2 (Kong et al., 2026, pp. 6-8)." Removing "signature" removes a prominence label. The description of the phase diagram, the strict-neglect condition, and the citation are unchanged.
- L29, extra edit 4. Old: "Section 1 previews this impairment outcome plainly:". New: "Section 1 previews this impairment outcome: \"the team can end up less accurate than the worker alone\" and \"a more capable AI can make the team less accurate\" (Kong et al., 2026, pp. 1-2)." Removing "plainly" removes an evaluative adverb. Both quotations and the page pin are unchanged.

## 3. Regression checks

- Diff: 16 lines differ, and no line was added or removed. Body lines: L3, L13, L15, L17, L25, L29, L33, L55, L59, L105, L129, L155. Reference lines: L171, L173, L235, L237. Every changed span is a Stage 5 fix site or one of the four logged extra edits. No unrelated change.
- Word count: 6,940 before References, matching the stated count. The drop of 16 words is the deleted modifiers and the deleted pagination phrase.
- Reference parity: 45 entries, all cited in text, and no in-text citation lacks an entry. The reference set is identical to the baseline. Alphabetical order is now correct. PASS.
- Quotations: 41 straight-quoted spans in the body, identical in text and line to the baseline. 39 are from Kong et al. (2026) and were rechecked against the page-marked reading-order text at the cited pages. The Stark and Vanden Broeck (2024) quotation on L73 is on p. 16 of the theory text, read in the right-hand column. The Bansal et al. (2021) quotation on L109 matches the arXiv abstract of 2006.14779. 41 of 41 intact and verbatim. PASS.
- Theory fidelity: L67 keeps the December 19 definitions of oracy, literacy, and algorithmacy. L71 keeps the numeracy model instead of Ong, and "Algorithmacy is not legibility." L73 keeps the Möbius form credited to Stark and Vanden Broeck (2024, p. 16), with Stark and Pais (2020) and Watkins and Stark (2018), and keeps the statement that no minds, beliefs, consciousness, or intentions are attributed to AI systems. L93 still frames the four modalities as the author's own proposal. L115 and L161 keep the no-AI-mind statements. The authorial "I" remains, and there is no editorial "we". None of these lines changed. PASS.
- T1 fairness: L47 and L49 are unchanged. The review still records the front-matter "same workers" wording, the disjoint ChatBench pools, and the ruling that Proposition H.2 holds under population homogeneity. PASS.
- Style: STYLE_GUIDE.md overrides the prose model for these reviews. No "Below, I", no ordinal labels on objections, no process narration added. The ending on L163 is unchanged and states what the work does and where its boundary lies. score_review.py reports the same band score as the baseline, 77.8 percent, with body words 6,557, inside the 6,190 to 7,171 band. Citations per 1,000 words and "rather than" remain outside the core band, as at Stage 5; these are prompts to look, not defects, and neither changed in kind.
- New praise or grading words: none. Remaining hits are non-grading: L17 "deserve direct reconstruction" (sign-off), L27 "discounts shared cues accurately" (describes the modeled Bayes-rational worker), L89 "sharper institutional hazard" (comparative, not a grade of the source), L147 "sharpens this synthesis" (describes the review's comparison). The quoted word "signature" inside L33 is part of the source quotation.
- Dashes: 0 em dashes, 0 en dashes, 0 spaced hyphens. PASS.
- Body bold: 0. The only bold is the structural label "**Keywords:**" on L5. PASS.
- Formulaic "not X, but Y": 0 outside quotations. PASS.
- Plain page numbers: 0 backslashes and no star pagination. The only "*" plus digit matches are italicized years in reference titles, "*2022" and "*2023". PASS.
- clean_prose.py --inspect on REV1: total_flagged 0. PASS.

## 4. Unverified items

1. Independent re-estimation of Kong et al. on ChatBench. The code is pending camera-ready release (pp. 30, 33).
2. The NeurIPS 2026 proceedings remain unpublished. Checks rely on arXiv:2611.05870v1.
3. Full text of the abstract-only and metadata-only references was not re-read. Those entries and their uses are unchanged from the baseline.

## 5. Sign-off items for Roger (logged, not counted)

1. Disclosure placeholder on L167: "This review was drafted with AI assistance. [Roger to state his own review and changes]"
2. Figures 1-3 and Table 1 are left for Review Desk. score_review.py flags the missing captions or placeholders, as it did at Stage 5.
3. Four cooptation modalities, framed as Roger's proposal on L93-L99.
4. Working-reading caveat on L69.
5. Credit wording on L17: "Those analytical moves deserve direct reconstruction".
6. Length: 6,940 words before References, inside the late published band.
7. Access-level mix: abstract-only and metadata-only references, unchanged.
