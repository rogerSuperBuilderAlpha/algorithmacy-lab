# Stage 6b Recheck: Mental Capacities and Moral Standing Under Algorithmacy

Project: /workspace/mental-capacities-moral-standing-review/
Mode: book-review (full algorithmacy article review)
Stage: 6b, the single allowed recheck
Revised manuscript: pipeline/04_MANUSCRIPT_REV1.md (SHA-256 prefix aae02fce; 8,727 words before References, 9,528 total)
Recheck date: December 30, 2026 (America/New_York)
Verdict: ACCEPT

## Summary

All six Stage 5 findings (m1-m5, s1) are resolved in pipeline/04_MANUSCRIPT_REV1.md. The new dataset reference, Jaeger and Bosten (2024), is correct in year, title, authors, and APA 7 data set format. No regressions were found. Remaining findings: 0 CRITICAL, 0 MAJOR, 0 MINOR (0 content, 0 hygiene, 0 style).

## Input Verification (8-Character SHA-256 Prefixes)

| File | Expected prefix | Observed prefix | Match |
| --- | --- | --- | --- |
| pipeline/04_MANUSCRIPT.md | ba0e30f0 | ba0e30f0 | PASS |
| pipeline/05_AUDIT_AND_REDTEAM.md | e67645cd | e67645cd | PASS |
| pipeline/HANDOFF_05.md | df685441 | df685441 | PASS |
| pipeline/04_MANUSCRIPT_REV1.md | aae02fce | aae02fce | PASS |
| pipeline/HANDOFF_06A.md | d23e55af | d23e55af | PASS |

## Line-by-Line Diff

A word-level diff of 04_MANUSCRIPT.md against 04_MANUSCRIPT_REV1.md found changes only on L5, L17, L23, L45, L47, L61, L65, L67, L93, L97, L105, L117, L129, L141, L142, L145, L166, L170, and the new reference at L208 with its blank line. No other line changed. All 34 quotations, the title, the lab pins, and the disclosure placeholder are unchanged.

## Status of Each Stage 5 Finding

### m1 (L105, Siri familiarity count): RESOLVED

- Revised text: "Across the six countries in the OSF open dataset, 132 of 1,255 respondents reported not knowing what Siri was, and 8 left the item blank, so 140 respondents (11.16 percent) did not report knowing Siri (Jaeger & Bosten, 2024). Figure 1 places Siri second from the bottom on moral standing, just above a rock (Jaeger & Bosten, 2026, p. 249)."
- Evidence: source/osf/Data/data long clean.csv is long format (52,710 rows, 1,255 respondent ids). Grouped by respondent id for the Siri target, each respondent has exactly one knows_siri value: 1,115 have 1, 132 have 0, and 8 have NA. source/osf/Data/data subject clean.csv gives the same counts (1,115 / 132 / 8 of 1,255). 132 + 8 = 140, and 140 / 1,255 = 11.16 percent. The count is attributed to the dataset citation, and p. 249 now supports only the Figure 1 ranking statement.

### m2 (L129, XOR peak): RESOLVED

- Revised addition: "XOR's macro triadic mass peaks at 1.0000 (100.0 percent) at both (0.50, 1.00) and (1.00, 0.50) (Algorithmacy Lab, 2026c)."
- Evidence: raw.githubusercontent.com foundations/asymmetric_cooption_phase_diagram/results/summary.json at commit 1e41b0c3 returned HTTP 200 (44,619 bytes; repository not cloned). XOR macro_triad_WSC_mass = 1.0000 at (0.50, 1.00) and at (1.00, 0.50). The next highest XOR values are 0.9050 at (1.00, 1.00), 0.7089 at (0.25, 1.00) and (1.00, 0.25), and 0.7089 at (0.50, 0.75) and (0.75, 0.50). The 0.3586 value at (0.75, 1.00) is unchanged. AND still peaks at 0.8529 at (0.75, 1.00).

### m3 (L61, L97, pooled correlation range): RESOLVED

- Revised L61: "Within-entity dimension correlations run from .55 to .69 (Jaeger & Bosten, 2026, p. 247). Pooled inter-dimension correlations recomputed from the OSF open dataset reach .654 to .760, a range that neither p. 247 nor the Supplemental Material prints (Jaeger & Bosten, 2024)."
- Revised L97: "Pooled inter-dimension correlations recomputed from the OSF open dataset run from .654 to .760, a range that neither p. 247 nor the Supplemental Material prints (Jaeger & Bosten, 2024)."
- Evidence: recomputed from data long clean.csv across 17,570 respondent-entity rows: r = .6536 (sentience and sociomoral agency), .7579 (perceptual-cognitive agency and sentience), .7603 (perceptual-cognitive agency and sociomoral agency), which rounds to .654 to .760. Printed p. 247 reports only the within-entity averages .69, .55, and .66. Both sentences now attribute the pooled range to the dataset.

### m4 (L23, L214, Jaworska and Tannenbaum): RESOLVED

- Revised L214: "Jaworska, A., & Tannenbaum, J. (2023). The grounds of moral status. In E. N. Zalta & U. Nodelman (Eds.), *The Stanford Encyclopedia of Philosophy* (Spring 2023 ed.). https://plato.stanford.edu/archives/spr2023/entries/grounds-moral-status/"
- Revised L23 in-text: "(Jaeger & Bosten, 2026, p. 243; Jaworska & Tannenbaum, 2023)".
- Evidence: the Spring 2023 archive URL returned HTTP 200. The year now matches the cited archive edition, and the encyclopedia title is capitalized.

### m5 (repeated Jaeger and Bosten citations): RESOLVED

- The repeated author-year was merged on L5, L17, L45 (twice), L65, L67, L141, L142, L145, L166, and L170, plus the extra merge on L117. Example, L117: "(Jaeger & Bosten, 2026, p. 245, Supplemental Material, p. 2)".
- Evidence: a scan of every parenthetical in L1-L175 found zero parentheticals that repeat "Jaeger & Bosten, 2026". Each merged citation keeps both locators and stays at the end of its sentence.

### s1 (L47, L93, grading wording): RESOLVED

- Revised L47: "The authors collected 1,255 responses across six culturally distant countries, tested fourteen varied entities per participant, released raw and cleaned Open Science Framework datasets with R scripts, cited themselves in one of thirty-nine main references, and invited independent reproducibility verification for the main text (Jaeger & Bosten, 2026, pp. 245, 253-254)."
- Revised L93: "...shows why this cross-cultural survey still misses what happens when people interact with algorithmic systems."
- Evidence: "set a high procedural bar for moral psychology" and "rigorous" are gone. The L47 sentence is grammatical, keeps every listed open-science fact, and adds no grading. "this" on L93 is neutral.

## Ruling on the New Dataset Reference

Reference as printed (L208): "Jaeger, B., & Bosten, M. (2024). *The relation between attributions of mental capacities and moral standing across six diverse cultures* [Data set]. OSF. https://osf.io/gnbve/"

- Year: 2024 is correct. The OSF API (https://api.osf.io/v2/nodes/gnbve/, HTTP 200) reports date_created 2023-12-09, date_modified 2026-01-21, and public true. The project log records made_public on 2024-05-20. APA 7 Section 10.9 dates a data set by its publication or release date. The creation date marks when the private project was opened, before any public release, so 2023 would date a release that had not happened. The release date is May 20, 2024, so the year is 2024. The project node gnbve carries no identifier or DOI. A linked registration, amgs5, was registered on 2026-01-21 and carries DOI 10.17605/OSF.IO/AMGS5, but the reference cites the project URL https://osf.io/gnbve/, not the registration, so the 2026 registration date does not govern. The license metadata year 2025 is a copyright field, not a release date.
- Title: exact. The OSF node title and the OSF citation record both read "The relation between attributions of mental capacities and moral standing across six diverse cultures".
- Authors: exact. OSF contributors are Bastian Jaeger and Maarten Bosten, matching the article byline, so "Jaeger, B., & Bosten, M." is correct.
- Format: correct. It follows Author, A. A. (Year). *Title* [Data set]. Publisher. URL. The title is italicized, the bracketed description is [Data set], the publisher is OSF (matching the OSF citation record), and the URL https://osf.io/gnbve/ returned HTTP 200. No version is stated on OSF, so none is needed.
- Citations and placement: cited on L61, L97, and L105, exactly where m1 and m3 need it. In the reference list it sits at L208, before Jaeger and Bosten (2026) at L210 and before Jaeger and Wilks (2023) at L212. This matches APA 7 Section 9.47: identical authors are ordered by year, and Bosten precedes Wilks as the second author.

## Regression Checks

- Parity: 33 unique in-text works and 33 reference entries, one to one, with no uncited entry and no missing entry. PASS.
- Order: References are alphabetical. All multi-work parentheticals are alphabetical, including the Gray disambiguation on L101. PASS.
- Placement: zero mid-sentence parenthetical citations. PASS.
- Quotations: 34 of 34 verbatim against the published text (pp. 243-254) and the supplement. The L37 quotation differs from the source only by converting the inner double quotation marks to single marks, as in the original manuscript. Zero preprint wording. PASS.
- Statistics: the Siri counts and pooled correlations were recomputed as above. No other statistic changed in the revision. The Table S7-S10 flip counts (37 of 175) and other figures stand as verified at Stage 5. PASS.
- Lab: every lab reference and pin remains at commit 1e41b0c3. Lab studies remain framed as analogies, with zero-integration regimes flagged as triad exit on L127, L150, and L170. PASS.
- Theory and attribution boundary: no changed line introduces a consciousness, sentience, or mind claim about AI, algorithms, platforms, or organizations, and none slides from respondent attributions to system properties. PASS.
- Disclosure: "This review was drafted with AI assistance. [Roger to state his own review and changes]" is intact on L174. PASS.
- Hygiene: clean_prose.py --inspect on 04_MANUSCRIPT_REV1.md returned 0 flags. Zero em dashes, zero en dashes, bold only on 'Keywords:' (L7), zero double periods, zero trailing whitespace, title without subtitle. PASS.
- Style: the changed lines contain no First/Second/Third chain, no editorial "we", no praise or grading adjective, no process narration, and no sentence of 65 words or more (longest changed-line sentence is 62 words on L129). The L19 roadmap still opens "Below, I", which the prose model permits. PASS.

## Residual Observation (Not a Finding)

L47 and L166 still say "deserve real credit". Stage 5 recorded this phrase in its scan and did not raise it as a finding, and the revision did not change it. It is noted for Roger's awareness only.

## Unverified Items

- Full texts of the 11 ABSTRACT ONLY secondary references remain unchecked beyond their abstracts, as at Stage 5.
- The three open methodological items on L170 remain future work.

## Roger Hunt Sign-Off Items

1. Replace the disclosure placeholder on L174.
2. Confirm the dataset year 2024, which this recheck finds correct as the May 20, 2024 public release year.
3. Confirm keeping the L83 working-reading caveat on mode-adjective alignment.
4. Confirm whether L87 keeps the general reference to Stark and Pais and Watkins and Stark through Stark and Vanden Broeck (2024, p. 16) or adds them as standalone references.
5. Confirm retaining the lab caveats on L121, L127, L131, and L150.
6. Confirm accepting the 11 ABSTRACT ONLY secondary references as abstract-bounded citations.
7. Confirm whether 8,727 words before References (9,528 total) and the three open questions on L168-L170 fit the target Substack post.
