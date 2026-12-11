# vote_ratio_test — hypotheses (fixed before computing)

**Conjecture (post hoc, from `single_voter_cut`, #1390).** For the all-off state of a k-of-n threshold
hub (1 < k < n) with independent input noise η,

Φ = A0 · log2(2·A0 / (A0 + A1)) / N,  with N = Σ_{j<k} C(n, j),

where A_m = P(fewer than k observed yeses | m parties actually on). In #1390 this held to 3.3e-16 in
the nine cases it was spotted in. This study tests it on cases never computed.

**Predictions (plain Python).**

| n | k | η | N | predicted Φ |
|---|---|---:|---:|---:|
| 3 | 2 | 0.05 | 4 | 0.015760636 |
| 3 | 2 | 0.3 | 4 | 0.032045752 |
| 4 | 2 | 0.3 | 5 | 0.027344339 |
| 4 | 3 | 0.05 | 11 | 0.000421189 |
| 4 | 3 | 0.3 | 11 | 0.005062785 |
| 5 | 2 | 0.05 | 6 | 0.019327337 |
| 5 | 3 | 0.25 | 16 | 0.004900567 |
| 5 | 4 | 0.3 | 26 | 0.000845596 |
| 6 | 3 | 0.1 | 22 | 0.001941128 |

**Control.** C1: 2-of-3 at η = 0.1 gives Φ = 0.026980609 (#1389, #1390).

## H1 — n ≤ 5

All eight n ≤ 5 cases match the prediction within 1e-9.

## H2 — n = 6

3-of-6 at η = 0.1 matches within 1e-9 (seven nodes, first exact check at this size).

## H3 — same mechanism

In every case the reported cut is the single-voter cut {P1} / rest, and Φ is the cause-side φ.

## Prediction

H1–H3 hold. The η = 0.3 points are the riskiest, because a state switch like #1384 could occur.
