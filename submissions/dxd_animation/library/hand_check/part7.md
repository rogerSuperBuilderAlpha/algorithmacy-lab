# S7 hand-check, run 7 (`dxda-lib-2026-12e`), lead (Opus 5.5), 2026-12-04

Method, every card: `tools/quote_check.py KEY` against the held text layers (after adding pdftotext reading-order layers, `.ro.txt`, for the two-column PDFs: hur, zhou, xiao, sun, ploetzner, and the Spaces-store ACM PDF for zhu, copied in with sha256 and a provenance note); every remaining miss read by eye; the decisive loci for each direction call checked by hand with whitespace and hyphenation joined; the "What the paper uses it for" section read in full against PAPER_v3 §1, §6 (P0, P4b, P5) and §7.

## Batch 1 (S5 writer batch 1; S6 verifier: 7 corrected, 1 yes)

Quote check after reading-order layers: 218 found, 4 found-partial, 24 not-found. All 24 misses read by eye: 20 are the card's own notes in quotation marks or section headings (xiao loci note, zhu text-layer note, zacks section heading), not quotations of the source; the Hur miss ("We define choice commitment … decision over time", p. 950) is split by footnote marker "1" across the column and is verbatim; zhu's earlier misses were the two-column layout layer and all resolve against the PDF reading-order layer (3 found-nospace).

| key | read_depth | decisive loci hand-checked | verdict | note for the review |
|---|---|---|---|---|
| hur2026converting | full_text | F(1, 1198) = 0.05, p =.820 (Study 5b secondhand); d range; p. 950 definition | index | order moves commitment (behaviour) not liking; null when the search is someone else's; outcome is commitment, not choice |
| zhu2026just | full_text | "maintain correctness across all conditions"; no statistics in §5 | index | ratings/workload only; clause-boundary pauses are themselves welcomed → PAPER §7.4 clause-break control is an active treatment |
| sun2026when | full_text (arXiv v1) | "Presentation format showed no reliable effect" (p. 18, line-joined); "over-interpreted" (p. 43) | index | timing null, underpowered; content wording moves adoption not accuracy; CHI EA ≡ arXiv study [unverified] — cite the arXiv text |
| xiao2025streaming | full_text (arXiv v2) | "(Unaware of Change)"; "does not enhance" | index | operator sets stream rate for compute; untested assumption that pace above reading speed does not matter cuts against a strong R23 |
| epstein2015search | full_text (PMC HTML) | "only the order of the search results was varied"; 45.0% vs 36.3% | index | order moves stated vote preference; the bias-aware shifted more — against label-only remedies |
| zacks2009segmentation | full_text (NIH author manuscript, PMC) | "cuts, by themselves, do not cause"; 92.8; F = 42.43 | index | content changes, not cuts, make boundaries; display medium modulates segmentation; no page numbers (section loci) |
| zhou2025thoughtful | full_text (arXiv) | "We did not find statistical evidence supporting our hypothesized effects" (line-joined) | index | display style moves ratings; no acceptance outcome; speed-specific hypotheses unsupported |
| ploetzner2021when | full_text | d = 2.33; "rather limited" (attributed to earlier meta-analyses) | index | animation wins for motion, static for arrangement: display choice depends on what must be seen |

Verdicts: 8 index, 0 hold. No card text changed at S7.
