# Stage 6b Final Recheck: AI Personhood Under Algorithmacy

- Project: /workspace/leibo-ai-personhood-review/
- Mode: book-review (Substack alphaXiv set, item 2 of 5), effort full
- Date: December 31, 2026 (America/New_York)
- Verdict: ACCEPT
- Counts: 0 CRITICAL, 0 MAJOR, 0 MINOR. Substance: 0. Hygiene: 0. Style: 0.

## 1. Input Verification

| File | Expected SHA-256 prefix | Computed prefix | Status |
| --- | --- | --- | --- |
| pipeline/04_MANUSCRIPT_REV1.md | da5ffda5 | da5ffda5 | MATCH |
| pipeline/HANDOFF_06A.md | 1316d0cc | 1316d0cc | MATCH |
| pipeline/04_MANUSCRIPT.md | 51db6271 | 51db6271 | MATCH |
| pipeline/05_AUDIT_AND_REDTEAM.md | 93494741 | 93494741 | MATCH |
| source/leibo_2025_pragmatic.reading-order.page-marked.txt | e4d741eb | e4d741eb | MATCH |
| source/leibo_2025_pragmatic.pdf | 3812e92d | 3812e92d | MATCH |

The full target hash matches the value supplied for this recheck. REV1 has 7,191 words before References (L168), up from 7,173, and 8,026 words in total.

## 2. Diff and Resolution of Stage 5 Findings

Both manuscripts have the same number of lines, and every line remains in the same position. Only L3, L51, L61, L81, and L162 changed. Every change corresponds to a Stage 5 finding or to an accurate clarification of Wave 92.

- m1 (L61): RESOLVED. "Elizabeth Ann Watkins" now reads "Elizabeth Anne Watkins", matching the publisher record for Watkins and Stark (2018). The reference entry at L242 ("Watkins, E.") remains correct.
- m2 (L51): RESOLVED. The sentence now reads "The unrefereed v1 text also contains 13 minor typographical slips, including doubled words on page 28, that do not affect its claims (Leibo et al., 2025, pp. 7, 12, 15, 18, 20, 23, 28-32)." These are P1 through P13 in 01_DECONSTRUCTION.md Section 9.2, on the cited pages. Page 28 still contains the doubled words "a a". The preceding sentences on L51 separately describe the earlier Eyal and Broyde title, which was P14, so that bibliographic difference is no longer counted as a typographical slip. No other line repeats the old count.
- m3 (L81): RESOLVED. L81 now reads: "Under asymmetric bidirectional feedback in Wave 92, XOR gates yield a 35.9 percent true-macro rate at the (0.75, 1.00) cell in the summary data, whereas the XOR (0.50, 1.00) cell reaches 100 percent, and AND gates at the (0.25, 1.00) cell concentrate 48.2 percent of actual causation in the mediator against 19.9 percent in the worker (Algorithmacy Lab, 2026c)." The three original figures remain exact and are now tied to specific cells. The added comparison shows that the XOR rate varies across cells. No original claim was strengthened or weakened.
- s1 (L3, L162): RESOLVED. L3 changes only "sharp" to "specific", giving "a specific vocabulary". L162 deletes only "clear", giving "a pragmatic vocabulary".

## 3. Wave 92 Verification

I fetched foundations/asymmetric_cooption_phase_diagram/results/summary.json raw with curl from rogerSuperBuilderAlpha/algorithmacy-lab at commit 1e41b0c3 (HTTP 200), without cloning. The same directory's README.md and FINDINGS.md also returned HTTP 200. The README defines each coordinate as (alpha_W, alpha_C) and the nodes as W (worker), S (mediator), and C.

| Revised text | summary.json record | Result |
| --- | --- | --- |
| XOR (0.75, 1.00), 35.9 percent true-macro rate | gate XOR, alpha_W 0.75, alpha_C 1.0, pi_TM 0.358628 | Exact |
| XOR (0.50, 1.00), reaches 100 percent | gate XOR, alpha_W 0.50, alpha_C 1.0, pi_TM 1.0 | Exact |
| AND (0.25, 1.00), 48.2 percent mediator against 19.9 percent worker | gate AND, alpha_W 0.25, alpha_C 1.0, actual_S_pct 48.2, actual_W_pct 19.9 | Exact |

In the mirrored AND cell (1.00, 0.25), S also has 48.2 percent, but W has 31.9 percent. The revised manuscript uses the coordinate at which the worker has 19.9 percent. All three cited cells have nonzero, unequal feedback weights, consistent with the opening phrase "Under asymmetric bidirectional feedback".

The manuscript does not spell out that each pair lists the worker's and the controller's feedback weights. This limits how much a Substack reader can infer from the pairs themselves, but the pairs identify exact cells and the surrounding labels name each gate and metric correctly. It is not a factual or style defect.

## 4. Ruling on the L81 Sentence Length

Acceptable; not a finding. The sentence contains 59 whitespace-separated words including its citation, up from 40 in the baseline. The threshold supplied for this recheck treats sentences of 65 words or more as MINOR, and this sentence is six words below that threshold. It is a compound declarative sentence reporting lab results. It opens with a seven-word prepositional phrase, "Under asymmetric bidirectional feedback in Wave 92,", and the first main verb, "yield", arrives immediately after a two-word subject. It is not a front-loaded Because or When sentence.

The sentence remains readable because it consists of three parallel clauses of 24, 9, and 26 words (the last including the citation), separated by commas and joined by "whereas" and "and". Each clause names its own gate, cell, and result. STYLE_GUIDE.md Section 5 says long sentences over 40 words are acceptable when they carry a citation and a qualification, and that sentences should be declarative and specific and name the source of a claim. This sentence meets those conditions. Its paragraph is 112 words, within the guide's usual 90 to 125. An optional split before the AND clause is unnecessary.

## 5. Regression Checks

- Citations: 37 distinct in-text cited works and 37 reference entries, 37:37 in both directions. Across 181 parenthetical citations, none sits mid-sentence; all 34 multi-work parentheticals are in APA 7 alphabetical order. The reference list is alphabetical and identical to the baseline, so the earlier metadata and URL checks still apply. All lab references remain pinned to commit 1e41b0c3.
- Quotations: 22 of 22 are identical to the baseline and VERIFIED verbatim at their cited pages. Nineteen match the reading-order text (FULL TEXT), two on L39 and L41 match the right column of PDF p. 28 (FULL TEXT), and the Stark and Vanden Broeck quotation on L61 matches p. 16 (FULL TEXT). Correction to the Stage 5 audit: its quotation 9 list entry gave p. 22 for "collapse entirely in scenarios where no identifiable human sponsor exists"; the phrase is on p. 23. The manuscript cites pp. 22-23 on L25, which is correct. The single-word mention of "legible" on L85 is also unchanged.
- Table 1: all 18 rows (L121-L138), plus the header, are identical to the baseline.
- Theory fidelity: L55 keeps Roger's December 19 definitions of oracy, literacy, and algorithmacy. L57 and L59 use the numeracy model (Peters et al., 2006; Reyna & Brainerd, 2023) and distinguish it from Ong. L61 distinguishes algorithmacy from legibility and credits Stark and Vanden Broeck (2024, p. 16), who cite Stark and Pais (2020) and Watkins and Stark (2018). L101 presents the four cooptation modalities as Roger's proposal, with conversion, joinder, and retained-terms bounds. L63 states that the review makes no claims about consciousness, inner experience, or intent in software; the revised lines add no such claims. L73 and L81 keep the lab results as in-silico analogies and reject zero-integration triad exits as remedies. All of these theory passages are unchanged apart from the Watkins spelling.
- Diff scope: no citation, quotation, concession, or content was dropped.

## 6. Hygiene (0 Findings)

- 0 em dashes, 0 en dashes, 0 spaced hyphens used as dashes.
- Bold appears only on the Keywords label at L5.
- 0 double periods; the three-dot ellipses in the two 21-or-more-author references are correct APA punctuation.
- clean_prose.py --inspect: 0 flags on pipeline/04_MANUSCRIPT_REV1.md.
- No formulaic "not X, but Y" outside verbatim quotations.

## 7. Style (0 Findings)

REV1 follows /workspace/review-style-corpus/STYLE_GUIDE.md and /workspace/academia-research-pipeline/SUBSTACK_PROSE_MODEL.md, including Section 8, and remains consistent with the book-review exemplars epistemic-ecology-under-algorithmacy.md and causation-under-algorithmacy.md. The title has no subtitle. There are no "Below, I" or "Next, I" roadmaps, no ordinal chains, no editorial "we", no new process narration, and no ending that grades the source. There is no sentence of 65 words or more and no front-loaded Because or When sentence over 40 words. The four open research questions on L158 and L160 remain in the closing open-questions passage and are retained as genuine research questions.

The automated style screen again reports 83.3 percent. Its two hard-rule flags are the expected disclosure placeholder and the figures and captions that Review Desk adds later; both are sign-off items.

## 8. Unverified Items

As at Stage 5, the SSRN page for Eyal and Broyde (2025) was not read directly, and its metadata came from Crossref and the indexed SSRN record. Eleven secondary references remain verified only at abstract level, and Stark and Pais (2020) and Watkins and Stark (2018) are cited for the Möbius form through Stark and Vanden Broeck (2024, p. 16). None of these passages changed in REV1.

## 9. Sign-Off Items for Roger Hunt (Not Counted)

- Disclosure: replace the placeholder on L166, [Roger to state his own review and changes], and confirm the final disclosure with Review Desk.
- Cooptation framing: confirm that the four modalities on L101-L111 and L156 remain Roger's own theoretical proposal, bounded by conversion, joinder, and retained terms.
- L57 caveat: confirm keeping the note that mapping the environment adjectives onto the three conditions is an interpretive working reading.
- Open questions: confirm keeping the four interrogative research questions on L158 and L160, which remain compliant.
- Adler versioning: keep the unversioned arXiv:2408.07892 (2024) reference on L170 or pin arXiv:2408.07892v3. The arXiv v4 of this work is dated January 17, 2025.
- ABSTRACT ONLY references: accept or replace the 11 secondary references available only as abstracts (Peters et al., 2006; Naffine, 2003; Kurki, 2019, 2023; Chesterman, 2020; Eyal & Broyde, 2025; Alexander et al., 2025; Schwitzgebel & Garza, 2015; Gunkel, 2020; Shevlin, 2021).
- Length: confirm 7,191 words before References, within the 6,200 to 7,200 target.
- Figures: confirm that Review Desk will add Figures 1 to 3 and the captions during its final pass.

## 10. Remaining Findings

Verdict: ACCEPT. 0 CRITICAL, 0 MAJOR, 0 MINOR.
