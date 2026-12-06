# Findings: cut_level_cause_law

Hypotheses and predictions were committed first (commit `7f8d0791`: `hypotheses.md`, `laws.py`, `predictions.json`). All 40 cells were then run with PyPhi pin `b78d0e342` (the system analysis, plus the cause and effect value at two fixed cuts). Numbers are in `results/results.json`.

**Result: the explanation is supported; one sub-prediction (H5, "any yes" effect value) is refuted.**

| | Hypothesis | Held |
|---|---|---|
| H1 | cause at person 1's cut = g(p)·a/D | 40/40 (spare 20/20, all-yes 12/12, any-yes 8/8; largest difference 1.7e-16) |
| H2a | all-yes: reported cause differs from cause at person 1's cut | 12/12 |
| H2b | all-yes: reported cut is not person 1's cut | 12/12 |
| H3 | Cut P cause below the formula for r > ½, above it for r < ½ | 16/16 (8/8 and 8/8) |
| H4 | smaller of cause and effect at Cut P is above 0 (spare cells) | 20/20 |
| H5 | effect at person 1's cut: 0 for spare, above 0 for all-yes and any-yes | **32/40**: spare 20/20, all-yes 12/12, **any-yes 0/8 (refuted)** |

Here g(p) = (1 − p)(1 + log2(1 − p)), a = (1 − q)^m, D = 2^m·h·(a + q^m), h = r(1 − 2p) + p, r = share of people-states with at least k on.

## Numbers

Cause at person 1's cut, equal to the prediction in every cell: (3,2) p = 0.06, q = 0.12: 0.213481; (4,2) 0.06/0.12: 0.080432; (5,4) 0.06/0.30: 0.117207; (3,3) 0.06/0.12: 0.627885; (4,4) 0.18/0.30: 0.160833; (5,5) 0.06/0.30: 0.301388; (3,1) 0.06/0.12: 0.128603; (5,1) 0.18/0.30: 0.022535.

- Spare cells: the reported cause equals the cause at person 1's cut (20/20) and the reported cut is person 1's (20/20), as in `spare_cause_law`.
- All-yes cells: the reported cause is higher than the cause at person 1's cut in all 12, by a factor of 1.60 to 3.76. For (3,3) at p = 0.06, q = 0.12: reported 1.686842 versus 0.627885 at person 1's cut. This is the "k = m inconsistency" of `spare_cause_law`: the formula was always the value at person 1's cut, and for k = m that cut is not the system's minimum.
- Cut P (all people's links), cause value versus the formula: (4,2) p = 0.06, q = 0.12: 0.044096 against 0.080432 (lower; r = 0.6875); (5,2) 0.18/0.30: 0.008237 against 0.025754 (lower); (5,4) 0.06/0.30: 0.265463 against 0.117207 (higher; r = 0.1875). In the 20 spare cells the effect value at Cut P is positive (for example 0.281466 for (4,2) at p = 0.06, q = 0.12), so Cut P is not a zero-φ partition and is never the reported one.
- "Any yes": the cause at person 1's cut follows the formula (8/8, e.g. 0.128603 for (3,1) at p = 0.06, q = 0.12) although the reported cause is 0 in all 8, because the reported cut is another partition (the effect value at person 1's cut is also 0 there, so it is a zero-φ tie; the reported one is the first tie, which is not person 1's cut).

## Refuted

H5, any-yes part (0/8): I predicted the effect value at person 1's cut would be above 0 for "any yes"; it is exactly 0 in all 8 cells. So for "any yes" person 1's cut is also a zero-φ cut, tied with the reported one, which explains the reported cause of 0 without a contradiction (cause values differ between tied zero-φ cuts, as `tied_cut_check` showed), but my guess about the effect value was wrong.

## Limits

- 40 cells, up to 5 people, all-ones state, four noise combinations, one specified hub rule family.
- The formula g(p)·a/D is still a fitted law (from `spare_cause_law`) and has not been derived from the repertoires; this study shows which quantity it describes (the cause value at one cut) and that it holds for all-yes and any-yes hubs too.
- Not tested: why the reported cut in the "any yes" cells is not person 1's (enumeration order, per `tied_cut_check`).
- The quick check ran two cells (3-of-2 and 3-of-3 at p = 0.06, q = 0.12) before the full run; nothing was changed afterwards.
