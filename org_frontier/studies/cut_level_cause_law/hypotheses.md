# The spare-voter cause formula is about one cut, not about the reported value: a test on spare, all-yes and "any yes" hubs

Fixed before any computation for this study. `predictions.json` (from `laws.py`) holds every predicted value. Nothing here has been run or probed.

## Gap

`spare_cause_law` confirmed cause φ = g(p)·a/D for k-of-m threshold hubs with spare voters, and recorded two puzzles: (1) the same calculation at k = m would give a lower value than the stored cause, and (2) for r > ½ (r = share of people-states with at least k on) the all-yes Cut P value is lower than the formula while PyPhi reports the formula's value. `tied_cut_check` then found that PyPhi's system minimum is decided by a normalised score whose ties are resolved by enumeration order, and that the reported cause is the cause value at the reported system partition.

## The explanation, and how it was reached (disclosed)

Reading those two results together, I think the formula is simply the cause value at one specific partition: the cut of person 1's outgoing links. Whether the reported cause equals it depends on whether that partition is the system minimum. For spare hubs it is (effect value 0 at that cut, so a zero-φ tie, first in order). For k = m the system minimum is another partition, so the reported cause differs and the "inconsistency" disappears. For r > ½ Cut P (all people's links) has a lower cause value, but it also has a positive effect value, so it is not a zero-φ partition and is never the reported one. This was not computed in PyPhi; it is an inference from the two earlier studies and from the hand calculation in `spare_cause_law/hypotheses.md`.

## Setup

k-of-m threshold hub as in `threshold_hub_laws`, all-ones present state, PyPhi pin `b78d0e342`. For each cell I call `new_big_phi.sia` and also evaluate `integration_value` for the CAUSE and EFFECT directions at two fixed partitions, using the system state PyPhi returned: the cut of person 1's outgoing links, and Cut P (all people's outgoing links). Tolerance 1e-6 for equality; 1e-9 for zero and for strict differences.

Cells (40, none previously run: p in {0.06, 0.18}, q in {0.12, 0.30}):

- Spare, r > ½ (8 cells): (m, k) = (4,2), (5,2). Spare, r < ½ (8 cells): (4,3), (5,4). Spare, r = ½ (4 cells): (3,2). Total spare 20.
- All-yes, k = m (12 cells): (3,3), (4,4), (5,5).
- "Any yes", k = 1 (8 cells): (3,1), (5,1).

Example predictions (cause at person 1's cut): (3,2) p = 0.06, q = 0.12: 0.213481; (4,2) 0.18/0.30: 0.057070; (5,4) 0.06/0.30: 0.117207; (3,3) 0.06/0.12: 0.627885; (5,5) 0.18/0.30: 0.090139; (3,1) 0.06/0.12: 0.128603; (5,1) 0.18/0.30: 0.022535.

## Predictions

- **H1 (the formula at one cut).** The cause value at person 1's cut equals g(p)·a/D (with D = 2^m·h·(a + q^m), h = r(1 − 2p) + p) in the spare cells (20 of 20), the all-yes cells (12 of 12) and the "any yes" cells (8 of 8).
- **H2 (all-yes: the reported cause is a different cut).** In at least 10 of the 12 all-yes cells the reported cause differs from the cause at person 1's cut by more than 1e-9, and in at least 10 of 12 the reported system cut is not person 1's cut.
- **H3 (Cut P versus the formula).** Cause at Cut P is lower than the cause at person 1's cut by more than 1e-9 in all 8 spare cells with r > ½, and higher by more than 1e-9 in all 8 spare cells with r < ½.
- **H4 (Cut P is never a zero partition).** In the 20 spare cells the smaller of cause and effect at Cut P is above 1e-9 (20 of 20).
- **H5 (effect at person 1's cut).** The effect value at person 1's cut is at most 1e-9 in the 20 spare cells (20 of 20) and above 1e-9 in the 12 all-yes cells (12 of 12) and in the 8 "any yes" cells (8 of 8).

## What would count as refutation

Any miss refutes that part; I report the count by group (spare r > ½, r = ½, r < ½, all-yes, any-yes). If H1 failed for all-yes or any-yes, the formula would be specific to spare voters. If H2 failed, the "k = m inconsistency" would not be explained by which cut is reported. Anything worked out afterwards is post-hoc and labelled.

## Exploration disclosed

Before this file: the findings of `tied_cut_check` (including all-yes controls at p = 0.07, q = 0.25 and 0.10), `spare_cause_law` and `threshold_hub_laws`, and a hand calculation in `spare_cause_law/hypotheses.md`. No cell of this study has been run.
