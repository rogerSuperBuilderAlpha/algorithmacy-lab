# weighted_ratio_law — hypotheses (fixed before computing)

**Conjecture (a guess, not derived).** For symmetric k-of-n hubs below the switch point, #1391 found
Φ(all-off) = A0·log2(2A0/(A0 + A1))/N, with N = the number of input patterns that fall short of the
quota, and the weakest cut a single voter. The cause of the 1/N factor is still unexplained (#1391).
The naive weighted version: compute the same expression with A1 taken for each voter i in turn
(A1_i = P(hub stays off | only voter i on)), N = the number of input patterns whose weighted sum is
below the quota, and take the smallest:

Φ = min_i A0·log2(2A0/(A0 + A1_i)) / N.

The minimum always falls on a light (weight-1) voter in the cases below. Predictions are from
`formulas.py` (plain Python, no PyPhi), run before this file was committed.

| weights | quota | η | N | predicted Φ |
|---|---:|---:|---:|---:|
| (2,1,1) | 2 | 0.1 | 3 | 0.017671800 |
| (2,1,1) | 2 | 0.2 | 3 | 0.023836008 |
| (2,1,1) | 3 | 0.1 | 5 | 0.010582794 |
| (2,1,1) | 3 | 0.2 | 5 | 0.014220910 |
| (2,1,1,1) | 2 | 0.1 | 4 | 0.024282548 |
| (2,1,1,1) | 2 | 0.2 | 4 | 0.029298973 |
| (2,1,1,1) | 3 | 0.1 | 8 | 0.006615406 |
| (2,1,1,1) | 3 | 0.2 | 8 | 0.008896660 |
| (3,1,1,1) | 3 | 0.1 | 7 | 0.000743447 |
| (3,1,1,1) | 3 | 0.2 | 7 | 0.001990618 |

**Control.** C1: (2,2,1) with quota 3 is the same rule as 2-of-3; at η = 0.1 it gives
Φ = 0.026980609 (#1389).

## H1 — the value

All ten exact Φ values match the prediction within 1e-9.

## H2 — the cut

In all ten, the reported cut separates one light (weight-1) voter from the rest.

## H3 — the side

In all ten, Φ equals the cause-side φ, as for symmetric hubs.

## Prediction

Uncertain. Because the 1/N factor is not understood, the weighted version could easily be wrong;
H1 is the riskiest. A partial failure (some quotas right, others wrong) would itself help locate the
explanation.
