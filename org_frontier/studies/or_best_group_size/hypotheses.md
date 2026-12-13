# or_best_group_size — hypotheses (fixed before computing)

**Question.** `or_size_crossing` (#1379) and `or_size_fraction` found that symmetric OR hubs with n
and n + 1 parties have equal whole Φ at η = 1/(n + 1) (n = 2, 3, 4), with the larger group ahead
below that noise level and behind above it. If that holds pairwise, it implies a size law: at input
noise η, the group size with the most Φ is n* = floor(1/η). This study tests the law directly, by
scoring every size n = 2..5 at noise levels that sit inside the predicted intervals, not on the
crossing points.

**Setup.** Symmetric OR hubs (quota 1), independent input noise (Probe 464 `input_tpm`). Whole Φ is
the max over reachable states of `new_big_phi.sia`. PyPhi pin `b78d0e342`, default
`SYSTEM_PARTITION_TYPE`.

**Cases (fixed).** n ∈ {2, 3, 4, 5} at η ∈ {0.18, 0.23, 0.29, 0.40}. Predicted n* = floor(1/η):
5, 4, 3, 2. At η = 0.18 the predicted best size (5) is the largest scored; six parties (7 nodes,
about 5 min per state on this box) were left out for runtime. None of these 16 points has been
computed before.

**Control.** C1: OR3 and OR4 at η = 0.25 both give 0.740343 (±5e-7), as in #1379 and
`or_size_fraction`.

## H1 — best size is floor(1/η)

At each η, the n with the largest whole Φ is floor(1/η): 2 at 0.40, 3 at 0.29, 4 at 0.23, and 5 at
0.18. It must beat every other size by more than 1e-6.

## H2 — one peak

At each η, whole Φ rises strictly (by more than 1e-6 per step) from n = 2 up to n*, and falls
strictly from n* to n = 5.

## H3 — the best group loses Φ as noise rises

The best score at each η falls as η rises: max Φ at 0.18 > at 0.23 > at 0.29 > at 0.40.

## Prediction

H1–H3 hold. The weakest point is η = 0.40: above η = 1/3, OR3's max-φ state switched away from
all-off (`or_size_fraction`, η = 0.36), so large groups may collapse faster than the pairwise law
suggests, which would still support H1 but might break the monotone fall in H2 only if a larger group
recovers.
