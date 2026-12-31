# Stage 6b Final Recheck: Guo, Wu, Hartline, and Hullman (2024) Review

- Project: `/workspace/guo-ai-reliance-review`
- Mode: book-review, open-access review
- Target: `pipeline/04_MANUSCRIPT_REV1.md` (SHA-256 prefix `c7affbb4`, confirmed)
- Fix log: `pipeline/HANDOFF_06A.md` (prefix `2d403203`)
- Baseline: `pipeline/04_MANUSCRIPT.md` (prefix `71feeaba`)
- Stage 5 audit: `pipeline/05_AUDIT_AND_REDTEAM.md` (prefix `d0aabb70`)
- Date: December 31, 2026 (America/New_York)
- Auditor: Manuscript Auditor (Stage 6b)

## Verdict

- **Verdict: REVISE**
- **CRITICAL: 0**
- **MAJOR: 1** (M2, residual on L145 only)
- **MINOR: 0**
- Sign-off items remain logged and are not counted.

M1, m1, m2, m3, and m4 are resolved. M2 is resolved on L45 and still open on L145, which still names Crossref and the file `facct24-16.pdf`. The year change is consistent. No unrelated change appears in the diff.

## 1. Finding Status

### M1. Reference entry and version note. RESOLVED.

L189 now reads:

> Guo, Z., Wu, Y., Hartline, J., & Hullman, J. (2025). *A decision theoretic framework for measuring AI reliance* (arXiv:2401.15356v5). arXiv. https://doi.org/10.48550/arXiv.2401.15356

This is the arXiv v5 preprint entry required by the Stage 5 ruling, with the year set to 2025 under the coordinator's year ruling. The arXiv API, checked live in this recheck, lists v5 as updated 2025-09-25T02:06:11Z (September 24, 2025, 10:06 PM ET), first submitted 2024-01-27, title "A Decision Theoretic Framework for Measuring AI Reliance", authors Ziyang Guo, Yifan Wu, Jason Hartline, and Jessica Hullman. The PDF stamp on p. 1 reads "arXiv:2401.15356v5 [cs.AI] 25 Sep 2025". The entry matches that record, including the absence of the middle initial "D.", which appears only in the Crossref record for the FAccT version.

L13 now reads:

> Against that empirical record, Ziyang Guo, Yifan Wu, Jason Hartline, and Jessica Hullman propose a formal statistical framework in *A Decision Theoretic Framework for Measuring AI Reliance* (Guo et al., 2025, pp. 1-27). An earlier version appeared in *The 2024 ACM Conference on Fairness, Accountability, and Transparency* (pp. 221-236, https://doi.org/10.1145/3630106.3658901), and I review the September 2025 v5. All quotations and page citations come from the v5 preprint unless explicitly attributed to arXiv v4 or the official FAccT 2024 conference website PDF.

The FAccT publication and its DOI now sit in prose, as M1 asked. "below" is gone (m4).

### M2. Process narration and pipeline jargon. PARTLY RESOLVED.

L45 now reads:

> I compared v5 with v4 and the FAccT conference version; the ACM Digital Library copy was not available to me. The comparison shows several textual slips, estimation caveats, and version shifts. None of these errata overturns the core mathematical insight of separating reliance loss from discrimination loss in payoff space, yet each narrows how much weight readers should place on Section 5's empirical claims.

L145 now reads:

> Residual scope limits bound this review. The ACM Digital Library copy was not available to me, so my FAccT 2024 comparisons rest on Crossref metadata and the official FAccT conference website PDF (facct24-16.pdf), while all quotations come strictly from arXiv:2401.15356v5. I did not run Guo et al.'s OSF code, and because Section 5 prints bootstrap density plots without numeric tables, I took no point estimates from the visual plots. For several cited studies I worked from their published abstracts, so I draw only on what those abstracts report, and I drew no findings from works for which I had only bibliographic details. Neither algorithmacy nor this review attributes consciousness, sentience, beliefs, or intent to AI systems; intent belongs solely to human designers, deployers, and institutions.

See the M2 ruling below. L45 passes. L145 still fails.

### m1. Schoeffer et al. (2025). RESOLVED.

L205 now reads:

> Schoeffer, J., Jakubik, J., Vössing, M., Kühl, N., & Satzger, G. (2025). AI reliance and decision quality: Fundamentals, interdependence, and the effects of interventions. *Journal of Artificial Intelligence Research*, 82, 471-501. https://doi.org/10.1613/jair.1.15873

This matches the Stage 5 verification against Crossref and the JAIR page (DOI 10.1613/jair.1.15873, volume 82, pp. 471-501, authors Jakob Schoeffer, Johannes Jakubik, Michael Vössing, Niklas Kühl, Gerhard Satzger).

### m2. Lai & Tan (2019) mixed pagination. RESOLVED.

L37 now reads, in the relevant citations: "(Guo et al., 2025, p. 9; Lai & Tan, 2019)" and "(Lai & Tan, 2019)". L107 now reads "(Lai & Tan, 2019; Peters et al., 2006)". The mixed pins "p. 5", "pp. 29-35", and "pp. 2, 8" are gone. The Lai & Tan reference entry at L195 is unchanged and still gives the FAT* 2019 proceedings, pp. 29-38.

### m3. Quotation pin on L39. RESOLVED.

L39 now ends the relevant sentence with "(Guo et al., 2025, p. 12)". Both quoted strings, "are higher than the optimal reliance level" and "despite the over-reliance shown by the original paper", are on v5 p. 12. Rechecked against the page-marked text.

### m4. "below" on L13. RESOLVED.

L13 now says "All quotations and page citations come from the v5 preprint". See the L13 quotation under M1.

## 2. M2 Ruling

Standard applied: `/workspace/review-style-corpus/STYLE_GUIDE.md` L206 bans process talk, including "pipeline or tool talk". `SUBSTACK_PROSE_MODEL.md` Section 8, L253, bans sentences about the reviewer's diligence, and L265 lists process narration as MAJOR. The published book-review texts in the style corpus do not name Crossref, a PDF file name, or a metadata service in the body. A version note written for readers is acceptable. A file name and a metadata-tool name are not.

**L45: passes.** "I compared v5 with v4 and the FAccT conference version; the ACM Digital Library copy was not available to me." This tells the reader which versions were set side by side and that the publisher's typeset copy was not used. It names no file and no tool. "The comparison shows" reports a result rather than grading the reviewer's work. The dropped parenthetical details (17 pages, 35 references, 16-page typeset file, HTTP 403) were pipeline notes, and dropping them does not remove a claim about Guo et al. The sentence is accurate: Stage 5 compared arXiv v5, arXiv v4, and the official FAccT 2024 conference website PDF, and the ACM Digital Library copy was not inspected. No replacement is required.

**L145: still fails.** "Crossref metadata" names a metadata service, and "facct24-16.pdf" is a local file name. Both are tool or file talk of the kind the style guide excludes. The rest of L145 is now plain and keeps its scope limits. The residual is still M2, so it stays MAJOR, limited to that one sentence.

Exact replacement for the second sentence of L145. The first sentence, "Residual scope limits bound this review.", and the last three sentences stay as they are.

Current second sentence:

> The ACM Digital Library copy was not available to me, so my FAccT 2024 comparisons rest on Crossref metadata and the official FAccT conference website PDF (facct24-16.pdf), while all quotations come strictly from arXiv:2401.15356v5.

Replacement:

> The ACM Digital Library copy was not available to me, so my FAccT 2024 comparisons rest on the publisher's bibliographic record and the official FAccT 2024 conference website PDF, while all quotations come strictly from arXiv:2401.15356v5.

Re-verification: the bibliographic record used for the FAccT version is the Crossref record for DOI 10.1145/3630106.3658901, which is the publisher's registered metadata, so "the publisher's bibliographic record" keeps the same scope without naming the tool. The conference PDF is the official FAccT 2024 conference website file, confirmed here as a 17-page PDF whose first page carries the same title and authors. Adding "2024" restores the year that L45 dropped and matches the rest of the review. The ACM Digital Library limit, the conference-website source, and the statement that all quotations come from arXiv v5 are unchanged in strength. The replacement contains no dash.

Full L145 after the replacement:

> Residual scope limits bound this review. The ACM Digital Library copy was not available to me, so my FAccT 2024 comparisons rest on the publisher's bibliographic record and the official FAccT 2024 conference website PDF, while all quotations come strictly from arXiv:2401.15356v5. I did not run Guo et al.'s OSF code, and because Section 5 prints bootstrap density plots without numeric tables, I took no point estimates from the visual plots. For several cited studies I worked from their published abstracts, so I draw only on what those abstracts report, and I drew no findings from works for which I had only bibliographic details. Neither algorithmacy nor this review attributes consciousness, sentience, beliefs, or intent to AI systems; intent belongs solely to human designers, deployers, and institutions.

## 3. Year-Change Check

- "Guo et al., 2025": exactly 64 occurrences.
- "Guo et al., 2024": 0 occurrences. The baseline had 65. One of those, "(Guo et al., 2024, p. 1)" on L13, was removed when the version sentence was rewritten, which accounts for 65 becoming 64.
- L189 reference entry: "(2025)". Confirmed.
- Alphabetical order: still correct. Guo sits between Gneiting (2007) and Howard (1966). APA orders by author, not year, and no entry moved.
- L13: "An earlier version appeared in *The 2024 ACM Conference on Fairness, Accountability, and Transparency* (pp. 221-236, https://doi.org/10.1145/3630106.3658901), and I review the September 2025 v5." Accurate. FAccT 2024 is the earlier published version, and v5 is stamped 25 Sep 2025. The sentence no longer gives the day or the arXiv identifier, but "September 2025" is correct and does not conflict with L3, L145, or L189. Internally consistent.
- No other source's year changed. Every remaining "2024" in REV1 belongs to FAccT 2024 as a venue name, Fok & Weld (2024), Stark & Vanden Broeck (2024), Vaccaro et al. (2024), or Wu et al. (2024). Stark & Vanden Broeck stays 2024 on L123 beside the changed Guo year. The only other 2024 tokens that disappeared were the Guo reference year, "The 2024 ACM Conference" inside the old L189 entry, and "FAccT 2024" inside the old L45 parenthetical. None of those is a change to another cited source's year.
- Prose names: L3, L13, and L147 now say "Jason Hartline", matching arXiv v5. This was sign-off SO3, and the writer chose the v5 form. Not a defect.

## 4. Regression Checks

- **Diff:** 44 lines changed, none added or removed: L3, L9, L13, L15, L17, L21, L23, L25, L27, L29, L31, L35, L37, L39, L41, L45, L47, L49, L51, L53, L69, L73, L77, L83, L85, L93, L95, L103, L107, L123-L129, L133, L137, L141, L143, L145, L147, L189, L205. Every change is a Guo year change, the Hartline initial on L3, L13, and L147, or one of the fix sites (L13, L37, L39, L45, L107, L145, L189, L205). No unrelated change.
- **Word count:** 6,531 words before References, matching the stated count. 7,301 words total. `score_review.py` body words: 6,207, inside the corpus band of 6,190 to 7,171.
- **Parity:** 31 distinct in-text author-year keys and 31 reference entries. 31:31.
- **Quotations:** 21 double-quoted spans, identical in text and order to the baseline. 19 match the v5 page-marked text, including the p. 10 Figure 2 annotation. The Bansal quotation on L39 matches the Bansal abstract. The Stark and Vanden Broeck quotation on L65 matches the full text, where the phrase is split across a column line. Page pins are unchanged except m3 (L39, pp. 12-13 to p. 12), the m2 removal of Lai & Tan pins, and the L13 removal of "(Guo et al., 2024, p. 1)" with the rewritten version sentence.
- **Theory fidelity:** unchanged. The December 19 definitions of oracy, literacy, and algorithmacy remain on L59. The Möbius phrase and its credits remain on L65. Numeracy rather than Ong remains. "algorithmacy is not legibility" remains. The four modalities remain framed as Roger's proposal on L75. No AI-mind claim. No editorial "we".
- **Style:** no new praise or grading words. No ordinal chain, no "Below, I", no rhetorical question. Authorial "I" rose from 5 to 16 instances before References because L45 and L145 were recast in the first person. The rate is 2.58 per 1,000 words, still inside the band of 0.14 to 2.75, near the top. Not a defect. The open style issue is the L145 residual under M2.
- **Hygiene:** 0 em dashes, 0 en dashes, 0 spaced hyphens used as dashes. Body bold: only `**Keywords:**` on L5. No "not X, but Y". No backslash escapes and no star pagination. Plain page numbers only.
- **clean_prose.py --inspect:** 0 flags on REV1.
- **score_review.py:** band score 77.8%. Hard-rule failures are the L151 disclosure placeholder and the absence of Figure 1-3 captions. Both are sign-off or downstream items, as in Stage 5. Citation density (21.11) and "rather than" (0.0, with "instead of" used 11 times) sit outside the band, as in the baseline.

## 5. Sign-Off Items for Roger (logged, not counted)

- **SO1 (L151):** Disclosure placeholder "[Roger to state his own review and changes]".
- **SO2 (L75-L79):** Framing of threat, blackmail, inspiration, and reason as Roger's proposal.
- **SO3:** Prose now uses "Jason Hartline", the v5 form, on L3, L13, and L147. Roger may still prefer "Jason D. Hartline".
- **SO4:** Figures 1-3 to be added downstream at Review Desk.
- **SO5:** Eleven abstract-only background sources, bounded to abstract-level claims. L145 now states that limit in reader-facing words.

## 6. Unverified Items

- The ACM Digital Library typeset PDF was not inspected. FAccT comparisons rest on Crossref and the conference website PDF.
- Guo et al.'s OSF code was not run.
