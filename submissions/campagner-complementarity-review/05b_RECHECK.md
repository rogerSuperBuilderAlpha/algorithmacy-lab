# Stage 6b Recheck: campagner-complementarity-review

Project: /workspace/campagner-complementarity-review/
Target: pipeline/04_MANUSCRIPT_REV1.md (SHA-256 prefix 7b1a13d7; 10,949 words)
Fix log: pipeline/HANDOFF_06A.md (prefix 2cf9dc60)
Baseline: pipeline/04_MANUSCRIPT.md (prefix 2d5203b4)
Stage 5 audit: pipeline/05_AUDIT_AND_REDTEAM.md (prefix 0a431862)
Mode: book-review, full effort, Substack audience
Recheck date: December 31, 2026 (America/New_York)
Auditor: Manuscript Auditor (Stage 6b, independent)

## Verdict

Verdict: ACCEPT

Finding counts remaining: CRITICAL 0, MAJOR 0, MINOR 0.

All 10 Stage 5 findings are resolved. The line diff changes only L17, L33, L61, L69, L103, L137, L180, L214, L216, L224, L232, L236, L240, L244, L252, and L256. No new defect was introduced. The disclosure placeholder, length, and the other Stage 5 sign-off items stay logged and are not counted.

## Input Hash Checks

| File | Expected prefix | Observed prefix | Status |
| --- | --- | --- | --- |
| pipeline/04_MANUSCRIPT_REV1.md | 7b1a13d7 | 7b1a13d7 | MATCH (full hash matches the supplied SHA-256) |
| pipeline/HANDOFF_06A.md | 2cf9dc60 | 2cf9dc60 | MATCH |
| pipeline/04_MANUSCRIPT.md | 2d5203b4 | 2d5203b4 | MATCH |
| pipeline/05_AUDIT_AND_REDTEAM.md | 0a431862 | 0a431862 | MATCH |

## 1. Status of Each Stage 5 Finding

| ID | Location | Status | Evidence |
| --- | --- | --- | --- |
| M1 | L244 | RESOLVED | Reference now reads "Kühl, N., & Vössing, M." Crossref 10.1145/3514094.3534128 lists Niklas Kühl and Michael Vössing. |
| M2 | L236 | RESOLVED | Title is now "RelAI: An automated approach to judge pointwise ML prediction reliability" and the volume is 197. Crossref 10.1016/j.ijmedinf.2025.105857 matches both. |
| M3 | L224 | RESOLVED | Title is now "Epistemology gives a future to complementarity in human-AI interactions". arXiv 2601.09871 gives "Epistemology gives a Future to Complementarity in Human-AI Interactions". APA 7 sentence case lowercases "Future", "Complementarity", and "Interactions" and keeps "human-AI". The revision follows that rule. |
| M4 | L240 | RESOLVED | Author list is now "Reverberi, C., Rigon, T., Solari, A., Hassan, C., Cherubini, P., GI Genius CADx Study Group, & Cherubini, A." and the locator is "12(1), Article 14952". See the Reverberi ruling below. |
| m1 | L214, L216, L232, L252, L256, and in-text L103 | RESOLVED | Cabitza et al. (2023) now ends "in medical diagnosis." Campagner et al. (2026) now includes the subtitle "Formal conditions and empirical evidence for human-AI synergy". Gu et al. is 2025 in the reference and in text. Szymanski et al. (2025) now has "(pp. 952-966)". Zheng et al. (2023) now has "36, 46595-46623". |
| m2 | L69 | RESOLVED | A separate sentence notes the en-dash normalization. See the L69 ruling below. |
| m3 | L61 | RESOLVED | The counterexample now uses the verified CI-compliant values. See the L61 ruling below. |
| m4 | L137 | RESOLVED | Header is now "Reliance-Pattern Framing". No narrative-year citation remains in the table header. |
| s1 | L33, L69 | RESOLVED | L33 now reads "Real users sometimes overturn shared human-AI consensus. The authors therefore relax Agreement to Beneficial Aversion (BA)..." L69 now reads "The authors cite [3] on page 1 as a recent review showing that human-AI synergy is difficult to achieve. On that basis, the intended source is almost certainly..." Neither sentence is a front-loaded Because sentence over 40 words. Claim strength is unchanged. |
| s2 | L17, L180 | RESOLVED | L17 drops "in order" and now reads "This review reconstructs the entire ten-page preprint,". L180 changes "a decisive empirical demonstration" to "a direct empirical demonstration". |

## 2. Writer's Own Choices

### Gu et al. (2025)

Ruling: ACCEPT the writer's choice.

arXiv 2411.15594v6 is dated October 19, 2025 (submission history: v1 November 23, 2024; v6 October 19, 2025). The arXiv API entry for v6 lists 16 authors: Jiawei Gu, Xuhui Jiang, Zhichao Shi, Hexiang Tan, Xuehao Zhai, Chengjin Xu, Wei Li, Yinghan Shen, Shengjie Ma, Honghao Liu, Saizhuo Wang, Kun Zhang, Yuanzhuo Wang, Wen Gao, Lionel Ni, and Jian Guo. The reference at L232 lists those 16 authors with matching initials: Gu, J., Jiang, X., Shi, Z., Tan, H., Zhai, X., Xu, C., Li, W., Shen, Y., Ma, S., Liu, H., Wang, S., Zhang, K., Wang, Y., Gao, W., Ni, L., & Guo, J. APA 7 Section 9.8 lists up to 20 authors before using an ellipsis, so 16 names is allowed.

The only in-text citation is L103, which now reads "(Gu et al., 2025; Zheng et al., 2023)". No "Gu et al., 2024" remains. Gu sits between Grove et al. (2000) and Peng et al. (2025) in References, so alphabetical order holds. There is only one Gu work, so no a/b suffix is required. Keeping v6 with the 2025 year matches the cited version and its 16-author list.

### Reverberi et al. (2022)

Ruling: ACCEPT.

The Nature HTML byline reads: Carlo Reverberi, Tommaso Rigon, Aldo Solari, Cesare Hassan, Paolo Cherubini, GI Genius CADx Study Group, and Andrea Cherubini. REV1 follows that seven-part byline, places the consortium between Paolo Cherubini and Andrea Cherubini, and uses the consortium name without a leading "the", matching the publisher byline. Crossref 10.1038/s41598-022-18751-2 also places "GI Genius CADx Study Group" after Paolo Cherubini, then lists consortium members, then Andrea Cherubini. Following the publisher's main byline is the right choice for the reference.

Crossref gives volume 12, issue 1, article number 14952. APA 7 Section 9.27 includes the word "Article" before an article number, so "12(1), Article 14952" is the correct APA 7 form. The Stage 5 suggested entry omitted "Article"; the revision improves that locator without changing the identifier.

### L69 en-dash note

Ruling: ACCEPT.

REV1 L69 adds: "In that quotation, I changed the en dash printed between human and ai to a hyphen."

Printed page 9 of the reading-order source has "Synergistic human" followed by U+2013 and then "ai interaction". The note is accurate. The note itself contains no em dash or en dash; it names the character in words. It is a separate sentence after the citation, and it reads naturally. The quotation itself is unchanged from the baseline, including the hyphen that replaces the printed en dash. This satisfies the Stage 5 request for a note under APA 7 Section 8.31 while keeping the zero-dash house rule.

### L61 counterexample

Ruling: ACCEPT.

REV1 L61 sets p000 = 0.0525, p010 = 0.03, p011 = 0.0675, p100 = 0.12, p101 = 0.1775, p111 = 0.5525, and p001 = p110 = 0. These match the Stage 5 verified values.

Bits are the correctness of (UJ, AI, SD), that is (H, A, F), as stated on source page 3.

Sum: 0.0525 + 0 + 0.03 + 0.0675 + 0.12 + 0.1775 + 0 + 0.5525 = 1.

Human accuracy: patterns with first bit 1 are 100, 101, 110, and 111, so 0.12 + 0.1775 + 0 + 0.5525 = 0.85.
AI accuracy: patterns with second bit 1 are 010, 011, 110, and 111, so 0.03 + 0.0675 + 0 + 0.5525 = 0.65.
Final accuracy: patterns with third bit 1 are 001, 011, 101, and 111, so 0 + 0.0675 + 0.1775 + 0.5525 = 0.7975.
The gap is 0.85 - 0.7975 = 0.0525, which is 5.25 percentage points, as printed.

Joint correctness of H and A:
- both wrong: p000 + p001 = 0.0525 = 0.15 x 0.35
- H wrong, A correct: p010 + p011 = 0.0975 = 0.15 x 0.65
- H correct, A wrong: p100 + p101 = 0.2975 = 0.85 x 0.35
- both correct: p110 + p111 = 0.5525 = 0.85 x 0.65

So conditional independence of H and A given X holds when each agent's sensitivity equals its specificity. Human Reliability and Algorithmic Reliability hold because 0.85 and 0.65 lie strictly between 0.5 and 1. Agreement holds because p001 = p110 = 0.

Premises of Case 7, from the PDF: "7) Pr(100) > Pr(010) and Pr(101) > Pr(011)". Check: 0.12 > 0.03 and 0.1775 > 0.0675. AR1: 0.0675 > 0.03. AR2: 0.1775 > 0.12. Beneficial Aversion: 0 >= 0. All hold, yet F = 0.7975 < H = 0.85, so Synergy fails. The added sentence that the distribution arises under conditional independence with those sensitivities and specificities is consistent with the joint correctness products above. It does not claim that conditional independence forces Agreement; Agreement is stated separately and holds by the zero cells.

### Case 8 swap

Ruling: ACCEPT.

The PDF states Case 8 as "8) Pr(010) > Pr(100) and Pr(011) > Pr(101)".

L61 says Case 8 fails symmetrically when the 01x and 10x probabilities are swapped. Swapping the first and second correctness bits maps 010 to 100, 011 to 101, 100 to 010, and 101 to 011, and leaves 000, 001, 110, and 111 unchanged. That is the swap of the 01x and 10x probabilities.

After the swap:
- p000 = 0.0525, p001 = 0, p010 = 0.12, p011 = 0.1775, p100 = 0.03, p101 = 0.0675, p110 = 0, p111 = 0.5525
- Sum remains 1.
- Case 8: 0.12 > 0.03 and 0.1775 > 0.0675. Holds.
- AR1: Pr(011) > Pr(010): 0.1775 > 0.12. Holds.
- AR2: Pr(101) > Pr(100): 0.0675 > 0.03. Holds.
- Agreement and Beneficial Aversion hold.
- H = 0.03 + 0.0675 + 0 + 0.5525 = 0.65
- A = 0.12 + 0.1775 + 0 + 0.5525 = 0.85
- F = 0 + 0.1775 + 0.0675 + 0.5525 = 0.7975

F is below A, so Synergy fails. The parenthetical "(AI = 0.85, Human = 0.65, Final = 0.7975)" is exact. Conditional independence is preserved because swapping the roles of H and A swaps the two accuracies and preserves the product structure. The Case 8 swap claim is valid.

## 3. Regression Checks

- Diff scope: only the 16 lines listed above changed. No other sentence, quotation, citation, or table cell changed.
- Parity: 35 reference entries and 35 cited keys. 0 uncited references and 0 missing references.
- Alphabetical order: References are alphabetical. Algorithmacy Lab 2026a through 2026l remain in title order. Multi-work parentheticals have 0 ordering errors. Parenthetical citations remain at the end of sentences, including after the L137 header fix.
- URLs: all 12 lab URLs at commit 1e41b0c3 returned HTTP 200. No reference URL returned HTTP 404. Some publisher DOI resolvers returned HTTP 403, which is a bot filter rather than a missing record; those DOIs were already resolved through Crossref in Stage 5 and the URLs are unchanged except for the Gu year, whose arXiv URL still resolves with HTTP 200.
- Quotations: 42 double-quoted spans, identical to the baseline. The 41 quotations remain verbatim. The span "Section IV" is the corrected label, as in Stage 5. The Reference [3] quotation still uses a hyphen where page 9 prints an en dash, and L69 now notes that change.
- Theory fidelity: L73 through L81 and L107 are unchanged. The December 19 definitions, numeracy rather than Ong, the Möbius credit to Stark and Vanden Broeck (2024, p. 16), cooptation framed as Roger's proposal, the statement of zero consciousness claims, and lab use as analogy all remain.
- Style guide: no "Below, I", no "In what follows", no First/Second/Third labels, no dashes.
- Substack prose model, including Section 8: natural "rather than" remains allowed; zero dashes; bold only on Keywords.
- Hygiene: 0 em dashes, 0 en dashes, 0 spaced hyphens, 0 double periods, bold only on L7 Keywords. clean_prose.py --inspect on REV1 reports total_flagged 0.
- Style screen: score_review.py reports no new hard-rule failure beyond the disclosure placeholder and the figure placeholders, both already logged as sign-off or Review Desk items.

## 4. New Findings

None.

## 5. Sign-Off Items for Roger Hunt (logged, not counted)

- Replace the AI disclosure placeholder on L184.
- Confirm the length: 10,040 words before References and 10,949 words total, above the late published Substack band.
- Decide whether L79 keeps the general attribution to Stark and Pais and Watkins and Stark without years, or adds those works to References.
- Confirm keeping the four-modality cooptation account framed as your own proposal, and the interpretive-reading caveat on L75.
- Confirm keeping the 12 Algorithmacy Lab analogical references and their scope caveats.
- Accept or replace the 9 ABSTRACT ONLY secondary sources, and confirm the six open questions on L178.
- Confirm that figure placeholders or captions will be added at Review Desk.

## 6. Output Hygiene

Both this file and HANDOFF_06B.md use 8-character hash prefixes only. Neither file contains an em dash, an en dash, or bold.
