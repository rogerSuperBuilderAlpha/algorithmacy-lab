# Only one earlier verdict changes under PyPhi's tie rule, and no published Φ value does

*Experiment cut_tie_audit, algorithmacy-lab, 2026-12-13.*

#1516 found that a plain-float comparison of cuts can pick a different minimum from PyPhi, which treats normalized values within 1e-13 as tied and then prefers the larger Φ. This happens for OR rules below the onset. This audit asks which earlier scored results used the plain comparison, and which published numbers would change under PyPhi's rule. It re-reads stored results only; nothing was recomputed.

Two earlier studies picked the minimum over cuts by plain comparison: #1510, in its scored run, and #1500, in two post-hoc scripts.

**#1510.** The tie issue is in 7 of its 198 evaluations, all 1-of-n (OR) tables below the onset. There the plain scan returned the smallest Φ among the tied cuts, while PyPhi returns the largest, which equals what `sia` reports. Re-scored with PyPhi's rule, H1 goes from 59 of 66 (refuted) to 66 of 66 (supported), and H6 goes from 7 divergences (refuted) to none. H2, H3 and H5 keep their scores, and the overall verdict of #1510 stays refuted because H2 fails on a count clause that does not depend on the comparison. In 6 more evaluations the two rules pick different cuts with the same Φ, so no value changes.

**#1500.** Its post-hoc all-cuts scan of set E agrees with PyPhi's rule in all 96 systems. The one OR reduced table in set E has tied cuts, but with the same Φ. Sets R and F had no published all-cuts scan, so the 5 tie issues found there by #1516 affect no published number. The dummy-table relation min_T = min(0, min_R) holds under both rules.

All 5 pre-registered hypotheses held.

Study: [`org_frontier/studies/cut_tie_audit/`](../../org_frontier/studies/cut_tie_audit/)

