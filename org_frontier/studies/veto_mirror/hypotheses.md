# The mirror of a veto vote at five parties

Fixed before any computation in this study (committed before `run.py` existed).

## Gap

`weighted_ratio_law` (H3) showed at four parties that a weighted vote and its mirror, the complement-quota vote
(w, W − q + 1), give identical numbers: saying "yes" and "no" is the same game with the labels swapped. `veto_hybrids`
ran six veto and double-veto votes at five parties but not their mirrors (its BACKLOG item 1). Five parties is six
nodes, three times as many states as four parties, and the identity has never been checked there.

## Cases

The mirror of each `veto_hybrids` rule, at the same two input noises η = 0.05 and 0.2 (12 cases):

| veto rule | weights, quota | mirror (weights, quota) | meaning of the mirror |
|---|---|---|---|
| V1 | 4,1,1,1,1 q5 | 4,1,1,1,1 q4 | P1 OR all four others |
| V2 | 3,1,1,1,1 q5 | 3,1,1,1,1 q3 | P1 OR at least 3 of the 4 others |
| V3 | 2,1,1,1,1 q5 | 2,1,1,1,1 q2 | P1 OR at least 2 of the 4 others |
| AND5 | 1,1,1,1,1 q5 | 1,1,1,1,1 q1 | any one of five |
| D1 | 3,3,1,1,1 q7 | 3,3,1,1,1 q3 | P1 OR P2 OR all three others |
| D2 | 2,2,1,1,1 q6 | 2,2,1,1,1 q2 | P1 OR P2 OR at least 2 of the 3 others |

Model, whole Φ, top φ, ratio, tie set and R exactly as in `veto_hybrids` (same function). The comparison values are the
12 stored rows of `veto_hybrids/results/results.json`; none of the mirror cases has been computed. Tolerance: relative
1e-6 for φ values, exact equality for tie sets.

## Outcomes

- **H1.** Whole Φ of the mirror equals the original's in all 12 cases.
- **H2.** Top φ of the mirror equals the original's in all 12 cases.
- **H3.** The tie set (as a set of node subsets) of the mirror equals the original's in all 12 cases.
- **H4.** The generalized R of the mirror equals the original's for all six rules (a counting identity, checked without
  PyPhi).
- **H5.** The mirror of AND5, "any one of five", has ratio 1 and the full group in its top tie set at both η.
- **H6 (an upper bound on the effort).** No case needs more than 15 minutes of computing time on one core. (If the mirror
  needed a much longer run it would tell us the states are not equivalent in size.) Time per case is stored in the
  results.

If H1–H3 fail, the failing cases and the size of the difference will be reported and no explanation claimed.
