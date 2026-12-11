# switch_point_formula — hypotheses (fixed before computing)

**Derivation (done on paper and in plain Python before this file).** For the all-off state of a
k-of-n hub with independent input noise η, the parties copy the hub, so from all-off the only
possible next states are all-off (probability A0) and hub-on with parties off (probability 1 − A0),
where A_m = P(fewer than k observed yeses | m parties actually on). Averaging over all current
states with equal weight gives the unconstrained probabilities p(all-off) = Ā/2 and
p(hub-on) = (1 − Ā)/2, with Ā = Σ_m C(n, m) A_m / 2^n. The effect-side intrinsic information of
each candidate state is then

ii(all-off) = A0 · log2(2·A0 / Ā),   ii(hub-on) = (1 − A0) · log2(2·(1 − A0) / (1 − Ā)).

The specified effect state switches from all-off to hub-on where these are equal. For OR hubs
(k = 1, Ā = 2^−n) this is exactly the η* equation of #1386.

**Already-known checks (not counted as tests).** The formula gives OR η* = 0.409062, 0.357989,
0.320830, 0.291648 for n = 2–5 (#1386) and 2-of-n switch points 0.451808, 0.416773, 0.387807 for
n = 4–6, matching the bisection of #1393 to 6 digits. These were seen before writing this file.

**New predictions (never computed with PyPhi).**

| hub | predicted switch η_s |
|---|---:|
| 2-of-7 | 0.362718 |
| 3-of-6 | 0.467229 |
| 3-of-7 | 0.440962 |
| 2-of-3, 3-of-4, 3-of-5, 4-of-6, 4-of-7 | no switch for η < 0.5 |

**Control.** C1: 2-of-4 at η = 0.451808 ± 1e-5 has effect state all-off below and hub-on above (#1393).

## H1 — predicted switch points

For 2-of-7, 3-of-6 and 3-of-7, the PyPhi specified effect state is all-off at η_s − 1e-5 and hub-on
at η_s + 1e-5.

## H2 — predicted non-switchers

For 2-of-3, 3-of-4, 3-of-5, 4-of-6 and 4-of-7, the effect state is all-off at every η in
0.30, 0.31, …, 0.49 and at 0.499.

## H3 — the intrinsic information itself

At η_s − 1e-5 for the three switching hubs, PyPhi's effect-side intrinsic information equals
ii(all-off) above within 1e-9.

## H4 — negative jump

For 3-of-6, exact Φ is positive at η_s − 1e-4 and negative at η_s + 1e-4.
