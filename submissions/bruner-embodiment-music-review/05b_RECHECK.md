# Stage 6b Final Recheck: Bruner (2026)

## Verdict

ACCEPT. CRITICAL: 0. MAJOR: 0. MINOR: 0. No remaining swaps.

| File | Confirmed prefix | Status |
| --- | --- | --- |
| `pipeline/04_MANUSCRIPT_REV1.md` | `a62466ff` | MATCH |
| `pipeline/HANDOFF_06A.md` | `9634aec2` | MATCH |
| `pipeline/04_MANUSCRIPT.md` | `b8172d5e` | MATCH |
| `pipeline/05_AUDIT_AND_REDTEAM.md` | `9baba40c` | MATCH |

## 1. Previous Findings

| Finding | Lines | Status | Evidence |
| --- | --- | --- | --- |
| M1 | L198, L214 | RESOLVED | Both author lists match live Crossref records. |
| m1 | L142 | RESOLVED | Now reads "Bruner's article lays out a somatic account". The closing evaluative adjective is removed. |
| m2 | L61 | RESOLVED | Now reads "Dor Shilton offers a direct comparison". The Shilton (2022) citation remains. |
| m3 | L23, L33, L136 | RESOLVED | All three sentences state the cause first. Citations and causal relations are unchanged. |
| m4 | L202, L242 | RESOLVED | Huron issue and Shilton article number match live Crossref records. |

All nine lines use exactly the revisions given in 05.

### Live verification

- Harmand et al. (2015), L198, DOI 10.1038/nature14464: Crossref lists 21 authors. The entry gives authors 1 through 19 in order, from Harmand, S. to Kirwa, C., then `, ... `, then the final author, Roche, H. Author 20, Dennis V. Kent, is omitted, and there is no ampersand. All surnames and initials match, including Boës, Clément, and Brugal, J.-P. APA's published example uses the same comma and ellipsis placement (https://apastyle.apa.org/blog/more-than-20-authors). That example prints spaced dots (`. . .`), whereas L198 uses `...`, exactly as proposed in 05. The form is clear and is not a defect.
- Mehr et al. (2019), L214, DOI 10.1126/science.aax0868: Crossref lists 19 authors. The entry gives all 19 in order, with matching initials, and `&` before the final author, Glowacki, L. O'Donnell uses a straight apostrophe where Crossref prints a curly one, consistent with the rest of the manuscript.
- Huron (2001), L202, DOI 10.1111/j.1749-6632.2001.tb05724.x: Crossref confirms volume 930, issue 1, pages 43-61. L202 now reads `930(1), 43-61`.
- Shilton (2022), L242, DOI 10.1177/20592043221084710: Crossref confirms volume 5 and article number 20592043221084710. L242 now reads `5, Article 20592043221084710`.

### Reordered sentences

- L23: The causal link is now marked by "so". The sentence retains "strictly depend", "cyborgs", "about 2 million years ago", and (Bruner, 2026a, "Parietal Cortex, Body Cognition, and Prosthetic Ability" section).
- L33: The causal link is now marked by "so". The sentence retains "disproportionate cortex", "most instruments evolved", and "even when legs and feet join through pedals or shakers", with the citation (Bruner, 2026a, "Extended Cognition and Embodied Instruments" section).
- L136: The causal link is now marked by "; ... therefore". The sentence retains "readily shifts" and the modal "platform firms can deploy", with the citations (Algorithmacy Lab, 2026i; Bruner, 2026a, "Extended Cognition and Embodied Instruments" section).

No claim changed in strength.

## 2. Diff

Base 04 and REV1 each have 248 lines. Exactly nine lines changed: L23, L33, L61, L136, L142, L198, L202, L214, and L242. No lines were added or removed. Every other line is identical. The L63 heading retains its colon, consistent with the ruling in 05 that the no-subtitle rule applies to the title.

## 3. Regression

| Check | Result |
| --- | --- |
| APA 7 parity | 50 in-text works and 50 references. No missing references and no uncited references. All 183 citation occurrences are unchanged. No reference uses `et al.` |
| Disambiguation | Bruner 2026a and 2026b are unchanged and consistent. Gaser & Schlaug (2003) remains corrected. "2018b" remains only the unresolved mention at L19. |
| Quotations | 38 of 38 VERIFIED and intact, with the same locators. The two mentions of printed slips are also unchanged. Morley (2014): p. 152, p. 152, and p. 151, cited as pp. 151-152; rechecked against the publisher PDF retrieved during the first audit. Stark & Vanden Broeck (2024): p. 16. |
| Theory | The three December 19 definitions are verbatim at L65-67. Numeracy rests on Peters et al. (2006) and Reyna & Brainerd (2023), with Ong rejected. Algorithmacy remains distinct from legibility. No claims attribute minds to AI or organizations. Cooptation remains Roger's proposal at L103. Lab results remain labeled in-silico on small Boolean models, with no wave labels. |
| Möbius credit | L67, L81, and L103 use exactly (Stark & Pais, 2020; Stark & Vanden Broeck, 2024, p. 16; Watkins & Stark, 2018). No page pins on Stark & Pais or Watkins & Stark. All three reference entries are present. |
| Length and first person | `score_review.py`: 6,537 body words (base 6,538), within 6,190-7,171. Authorial "I": 1.99 per 1,000 words, within 0.14-2.75. All nine band metrics pass. |
| Dashes and bold | 0 em dashes, 0 en dashes, 0 body bold. |
| `clean_prose.py --inspect` | 0 flags. |
| Disclosure | Byte-identical to `/workspace/schwitzgebel-corpus-review/pipeline/06_FINAL.md`: 312 bytes, prefix `619be834`, with no AI-assistance prefix. |
| Figures | No Bruner figures are reproduced. |

## 4. Proofreading

Hygiene: the revision adds no dashes, bold, formulaic "not X, but Y" constructions, or hidden Unicode.

Style and proofreading: all nine changed lines were read in full. They contain no new grading or praise words, redundant wording, lowercase sentence starts, doubled phrases, or broken citations. The only `score_review.py` praise warnings, "beautiful" and "rewarding", remain inside verbatim Bruner quotations. No new defects were introduced.

## Sign-Off Items for Roger

These are not defects.

1. Confirm the disclosure statement at L146 before publishing.
2. Decide whether to add original Figures 1-3 and a captioned image for Table 1. The brief does not require them; `score_review.py` reports their absence as its only hard-rule failure.
3. Confirm the framing of the four cooptation modalities as Roger's proposal (L103-111).
4. Confirm the scope note at L140 covering 21 secondary references read through their abstracts.

## Unverified Items

The 21 abstract-level secondary sources were not read in full during this recheck. Unchanged lab data were not fetched again; the lab passages and lab references are identical to the base checked in 05.
