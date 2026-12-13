# slope_law_edge — pre-registered hypotheses

Written and committed before any code or PyPhi run for this study. Predicted values come from the #1498 formula evaluated in 60-digit decimal arithmetic (no PyPhi) by scratch scripts outside the repo that `study.py` reproduces and checks against the tables here. State 0…0 only.

## Questions

(A) #1498 derived the slope law (½ − η*)/(½ − q) → K = n(2f − 1)/p1′(½) and checked it against the formula only. Does exact PyPhi, at q = 0.499 and 0.4999 and at p = 0.4999, reproduce the formula's onsets and the slope law?
(B) #1498 found PyPhi's null (reducible) result at the edges p = ½ and q = ½. Which cut gives φ = 0 there, with the strong-connectivity short circuit bypassed as in #1493?

## Model (as in #1492 and #1498)

`dummy_party_noise.run.noisy_tpm(w, quota, η, q)` (input noise η, voter columns flipped with q), then S's column flipped with p. Onset η*(p, q) = first η in (0, ½) with ii(1) > ii(0);
ii(1) = (1 − q)^n·P1·[log2(P1/F) + c], ii(0) = (1 − q)^n·(1 − P1)·[log2((1 − P1)/(1 − F)) + c], P1 = p1(1 − p) + (1 − p1)p, F = f(1 − p) + (1 − f)p, c = log2(2/(1 + (q/(1 − q))^n)); Φ just above the onset = (1 − q)^n·P1·log2(P1/F).
g := ½ − η* and R := g/(½ − q).

## Precision (pre-registered)

Near ½ the quantities that matter are small differences: P1 − F = (p1 − f)(1 − 2p) is about 1e-8 at p = 0.4999, and g is about 6e-5 at q = 0.4999. Float64 resolves about 1e-16.

- **Reference values** are computed with 60-digit decimal arithmetic (root by scan then 190 bisection steps), printed to 12 decimals below. The study also computes the float64 root exactly as #1498 did; **precision check (HA2): float root and decimal root agree to 1e-12 in all 54 cells.**
- **Smallest signals.** The formula Φ just above the onset has magnitude between 2.7e-9 (p = q = 0.4999, the worst cell) and 0.2 (all 54 values are in the table, column "formula Φ"); the sign threshold for PyPhi's Φ is **TOL = 1e-12** (about 2700× below the smallest signal, 1e4× above float noise of about 1e-16), instead of #1498's 1e-9.
  A cell would be "below the floor" if its formula |Φ| at η* + g/1000 were under 1e-9; none is (the (0.4999, 0.4999) cells are the closest, 2.7e-9 to 8.1e-9).
- **Window and width scale with g.** With u = (7·r + 5·k) mod 11 and A = 0.0103 + 0.00137·u, B = 0.0069 + 0.00113·u: λ = min(1, 0.9·g/0.01820), window [η* − λA, η* + λB] (the upper end stays below ½; for g ≥ 0.0202 this is #1498's window). Bisect until width ≤ min(1e-5, 1e-3·g); widen by 0.01·λ per side at most 5 times (upper end capped at ½ − 1e-9) otherwise.
  The bracket's midpoint therefore fixes R to a relative error of at most 5e-4.
- **Alignment.** The prediction is at least 2% of a grid step away from every bisection grid point of its window at depths 12, 13, 14 and 15 (formula check before this commit: smallest 4.3%).
- **Tolerances** (all relative to the quantity compared): R measured vs predicted 1.5e-3 (3× the 5e-4 midpoint error, covering float noise); Φ(hi) PyPhi vs decimal formula 1e-6 relative plus 1e-14 absolute (float64 error in log2(1 + 1e-8) is about 1e-8 relative).

## Predictions, Part A: slope law

K = 1 (1of2), 3 (1of3), 7 (1of4), 1 (2of4), 0.6 ((2,1,1) q2), 1.6 ((2,1,1,1) q2). Cells per rule, k = 0…8: (0, 0) control; (0.10, 0.40), (0.10, 0.49) and (0.4999, 0.40), (0.4999, 0.49) mid-noise cells; and the slope cells (0.10, 0.499), (0.10, 0.4999), (0.4999, 0.499), (0.4999, 0.4999). 54 cells.
Columns: rule, k, p, q, kind, offset index u, predicted η* (12 decimals), g, predicted R (q > 0), formula Φ at η* + g/1000.

| rule | k | p | q | kind | u | predicted η* | g | R (pred) | formula Φ |
|---|---:|---:|---:|---|---:|---:|---:|---:|---:|
| 1of2 | 0 | 0 | 0 | control | 0 | 0.409062234927 | 9.0938e-02 | None | -1.33e-01 |
| 1of2 | 1 | 0.1 | 0.4 | mid | 5 | 0.442827542660 | 5.7172e-02 | 0.571725 | -2.42e-02 |
| 1of2 | 2 | 0.1 | 0.49 | mid | 10 | 0.490687000030 | 9.3130e-03 | 0.9313 | -2.80e-03 |
| 1of2 | 3 | 0.1 | 0.499 | slope | 4 | 0.499007326210 | 9.9267e-04 | 0.992674 | -2.87e-04 |
| 1of2 | 4 | 0.1 | 0.4999 | slope | 9 | 0.499900073754 | 9.9926e-05 | 0.999262 | -2.88e-05 |
| 1of2 | 5 | 0.4999 | 0.4 | mid | 3 | 0.441984870208 | 5.8015e-02 | 0.580151 | -6.37e-06 |
| 1of2 | 6 | 0.4999 | 0.49 | mid | 8 | 0.490655749083 | 9.3443e-03 | 0.934425 | -7.07e-07 |
| 1of2 | 7 | 0.4999 | 0.499 | slope | 2 | 0.499006952995 | 9.9305e-04 | 0.993047 | -7.19e-08 |
| 1of2 | 8 | 0.4999 | 0.4999 | slope | 7 | 0.499900069953 | 9.9930e-05 | 0.9993 | -7.20e-09 |
| 1of3 | 0 | 0 | 0 | control | 7 | 0.357989281023 | 1.4201e-01 | None | -1.84e-01 |
| 1of3 | 1 | 0.1 | 0.4 | mid | 1 | 0.384353145516 | 1.1565e-01 | 1.156469 | -2.55e-02 |
| 1of3 | 2 | 0.1 | 0.49 | mid | 6 | 0.474224841466 | 2.5775e-02 | 2.577516 | -3.08e-03 |
| 1of3 | 3 | 0.1 | 0.499 | slope | 0 | 0.497049137242 | 2.9509e-03 | 2.950863 | -3.22e-04 |
| 1of3 | 4 | 0.1 | 0.4999 | slope | 5 | 0.499700499682 | 2.9950e-04 | 2.995003 | -3.24e-05 |
| 1of3 | 5 | 0.4999 | 0.4 | mid | 10 | 0.379913882519 | 1.2009e-01 | 1.200861 | -7.06e-06 |
| 1of3 | 6 | 0.4999 | 0.49 | mid | 4 | 0.473884426837 | 2.6116e-02 | 2.611557 | -7.89e-07 |
| 1of3 | 7 | 0.4999 | 0.499 | slope | 9 | 0.497044288673 | 2.9557e-03 | 2.955711 | -8.08e-08 |
| 1of3 | 8 | 0.4999 | 0.4999 | slope | 3 | 0.499700449277 | 2.9955e-04 | 2.995507 | -8.10e-09 |
| 1of4 | 0 | 0 | 0 | control | 3 | 0.320830269773 | 1.7917e-01 | None | -1.98e-01 |
| 1of4 | 1 | 0.1 | 0.4 | mid | 8 | 0.331071563299 | 1.6893e-01 | 1.689284 | -1.92e-02 |
| 1of4 | 2 | 0.1 | 0.49 | mid | 2 | 0.448022523170 | 5.1977e-02 | 5.197748 | -2.33e-03 |
| 1of4 | 3 | 0.1 | 0.499 | slope | 7 | 0.493246826135 | 6.7532e-03 | 6.753174 | -2.50e-04 |
| 1of4 | 4 | 0.1 | 0.4999 | slope | 1 | 0.499302567437 | 6.9743e-04 | 6.974326 | -2.52e-05 |
| 1of4 | 5 | 0.4999 | 0.4 | mid | 6 | 0.322394918546 | 1.7761e-01 | 1.776051 | -5.54e-06 |
| 1of4 | 6 | 0.4999 | 0.49 | mid | 0 | 0.446720203979 | 5.3280e-02 | 5.32798 | -6.08e-07 |
| 1of4 | 7 | 0.4999 | 0.499 | slope | 5 | 0.493222170931 | 6.7778e-03 | 6.777829 | -6.28e-08 |
| 1of4 | 8 | 0.4999 | 0.4999 | slope | 10 | 0.499302300807 | 6.9770e-04 | 6.976992 | -6.30e-09 |
| 2of4 | 0 | 0 | 0 | control | 10 | 0.451808471053 | 4.8192e-02 | None | -1.03e-01 |
| 2of4 | 1 | 0.1 | 0.4 | mid | 4 | 0.459566516670 | 4.0433e-02 | 0.404335 | -9.03e-03 |
| 2of4 | 2 | 0.1 | 0.49 | mid | 9 | 0.491188202575 | 8.8118e-03 | 0.88118 | -1.03e-03 |
| 2of4 | 3 | 0.1 | 0.499 | slope | 3 | 0.499013226199 | 9.8677e-04 | 0.986774 | -1.08e-04 |
| 2of4 | 4 | 0.1 | 0.4999 | slope | 8 | 0.499900133785 | 9.9866e-05 | 0.998662 | -1.08e-05 |
| 2of4 | 5 | 0.4999 | 0.4 | mid | 2 | 0.459192664502 | 4.0807e-02 | 0.408073 | -2.37e-06 |
| 2of4 | 6 | 0.4999 | 0.49 | mid | 7 | 0.491160473777 | 8.8395e-03 | 0.883953 | -2.61e-07 |
| 2of4 | 7 | 0.4999 | 0.499 | slope | 1 | 0.499012845239 | 9.8715e-04 | 0.987155 | -2.69e-08 |
| 2of4 | 8 | 0.4999 | 0.4999 | slope | 6 | 0.499900129844 | 9.9870e-05 | 0.998702 | -2.70e-09 |
| (2,1,1) q2 | 0 | 0 | 0 | control | 6 | 0.459929629202 | 4.0070e-02 | None | -7.02e-02 |
| (2,1,1) q2 | 1 | 0.1 | 0.4 | mid | 0 | 0.470204470220 | 2.9796e-02 | 0.297955 | -9.14e-03 |
| (2,1,1) q2 | 2 | 0.1 | 0.49 | mid | 5 | 0.494517046344 | 5.4830e-03 | 0.548295 | -1.05e-03 |
| (2,1,1) q2 | 3 | 0.1 | 0.499 | slope | 10 | 0.499405570581 | 5.9443e-04 | 0.594429 | -1.08e-04 |
| (2,1,1) q2 | 4 | 0.1 | 0.4999 | slope | 4 | 0.499940056141 | 5.9944e-05 | 0.599439 | -1.08e-05 |
| (2,1,1) q2 | 5 | 0.4999 | 0.4 | mid | 9 | 0.470089168583 | 2.9911e-02 | 0.299108 | -2.35e-06 |
| (2,1,1) q2 | 6 | 0.4999 | 0.49 | mid | 3 | 0.494511244675 | 5.4888e-03 | 0.548876 | -2.63e-07 |
| (2,1,1) q2 | 7 | 0.4999 | 0.499 | slope | 8 | 0.499405497562 | 5.9450e-04 | 0.594502 | -2.69e-08 |
| (2,1,1) q2 | 8 | 0.4999 | 0.4999 | slope | 2 | 0.499940055393 | 5.9945e-05 | 0.599446 | -2.70e-09 |
| (2,1,1,1) q2 | 0 | 0 | 0 | control | 2 | 0.426717457545 | 7.3283e-02 | None | -1.33e-01 |
| (2,1,1,1) q2 | 1 | 0.1 | 0.4 | mid | 7 | 0.437819481204 | 6.2181e-02 | 0.621805 | -1.18e-02 |
| (2,1,1,1) q2 | 2 | 0.1 | 0.49 | mid | 1 | 0.486050579657 | 1.3949e-02 | 1.394942 | -1.37e-03 |
| (2,1,1,1) q2 | 3 | 0.1 | 0.499 | slope | 6 | 0.498423150708 | 1.5768e-03 | 1.576849 | -1.43e-04 |
| (2,1,1,1) q2 | 4 | 0.1 | 0.4999 | slope | 0 | 0.499840234565 | 1.5977e-04 | 1.597654 | -1.44e-05 |
| (2,1,1,1) q2 | 5 | 0.4999 | 0.4 | mid | 5 | 0.436767853364 | 6.3232e-02 | 0.632321 | -3.17e-06 |
| (2,1,1,1) q2 | 6 | 0.4999 | 0.49 | mid | 10 | 0.485967260174 | 1.4033e-02 | 1.403274 | -3.48e-07 |
| (2,1,1,1) q2 | 7 | 0.4999 | 0.499 | slope | 4 | 0.498421980300 | 1.5780e-03 | 1.57802 | -3.59e-08 |
| (2,1,1,1) q2 | 8 | 0.4999 | 0.4999 | slope | 9 | 0.499840222425 | 1.5978e-04 | 1.597776 | -3.60e-09 |

Predicted p-dependence of the slope: R(p = 0.4999)/R(p = 0.10) at the same q:

| rule | q | ratio (pred) |
|---|---:|---:|
| 1of2 | 0.499 | 1.000376 |
| 1of2 | 0.4999 | 1.000038 |
| 1of3 | 0.499 | 1.001643 |
| 1of3 | 0.4999 | 1.000168 |
| 1of4 | 0.499 | 1.003651 |
| 1of4 | 0.4999 | 1.000382 |
| 2of4 | 0.499 | 1.000386 |
| 2of4 | 0.4999 | 1.000039 |
| w211q2 | 0.499 | 1.000123 |
| w211q2 | 0.4999 | 1.000012 |
| w2111q2 | 0.499 | 1.000742 |
| w2111q2 | 0.4999 | 1.000076 |

## Predictions, Part B: which cut gives φ = 0 at the edges

At p = ½ (tested with q = 0.20) S's column is constant ½, so the connections voter → S do not exist in the connectivity matrix; at q = ½ (tested with p = 0.10) every voter column is constant ½, so the connections S → voter do not exist.
PyPhi's strong-connectivity short circuit therefore returns a null SIA (reason NO_STRONG_CONNECTIVITY). Bypassing it as in #1493 (`connectivity.is_strong` patched to return True for the duration of the call) leaves the full cut list.

Let Z be the set of system partitions (PyPhi's `SET_UNI/BI` scheme) whose cut matrix has no 1 in any entry where the network's connectivity matrix has a 1: cuts that sever only non-existent connections.
- A cut in Z changes neither the cause nor the effect repertoire of the whole system, so its φ is exactly 0 and so is its normalized φ.
- A cut outside Z severs at least one existing connection. At p = ½ those are S → voter connections: the voters' probability of the pattern 0…0 goes from (1 − q)^n-type values to the marginal over S (½ per voter), a loss in the specified state's probability, so effect φ > 0; the cause side is positive for the same reason (S' has no inputs and voters' causes are S). At q = ½ they are voter → S connections: S's probability of the specified s' = 0 moves from 1 − P1 to 1 − F, and P1 < F (p1 < f for η < ½), so effect φ > 0; the cause side is positive because the cause repertoire is more concentrated than the cut one. I have not proved the cause side for every cut; it is part of the test.
- So the minimum normalized φ is 0, attained exactly on Z, and Φ = 0 without the short circuit.

Structural counts (cuts and |Z| from the cut matrices and the connectivity matrix only, no φ; same at both edges): **n = 2: 22 cuts, |Z| = 4; n = 3: 150 cuts, |Z| = 14; n = 4: 1061 cuts, |Z| = 51** (1of2: 22/4; 1of3 and (2,1,1) q2: 150/14; 1of4, 2of4, (2,1,1,1) q2: 1061/51).

## Hypotheses

Part A (54 PyPhi-bracketed cells):
- **HA1.** The decimal-arithmetic prediction is inside the PyPhi bracket in all 54 cells, including the 6 (0.4999, 0.4999) cells whose Φ is about 3e-9.
- **HA2.** Precision check: the float64 root equals the decimal root to 1e-12 in all 54 cells; the alignment check (≥ 2% of a grid step at depths 12–15) passes; the formula Φ at η* + g/1000 is at least 1e-9 in magnitude in all cells.
- **HA3.** The slope: measured R = (½ − midpoint)/(½ − q) agrees with the predicted R to within 1.5e-3 (relative) in all 24 slope cells (q = 0.499, 0.4999; p = 0.10, 0.4999; six rules).
- **HA4.** The law: |R_measured/K − 1| ≤ 0.04 at q = 0.499 and ≤ 0.006 at q = 0.4999 in all 24 slope cells.
- **HA5.** Convergence: for each rule and each p, |R/K − 1| at q = 0.4999 is at most one third of its value at q = 0.499 (12 pairs; the formula predicts about one tenth).
- **HA6.** p-independence: the measured ratio R(p = 0.4999)/R(p = 0.10) at the same q differs from the predicted ratio in the table by at most 3e-3 (12 ratios).
- **HA7.** The specified effect state is 0…0 at the lower end and 10…0 at the upper end in all 54 cells.
- **HA8.** At the upper end: Φ < −1e-12, Φ equals the effect φ, and Φ equals the decimal-precision formula Φ at the upper end to 1e-6 relative + 1e-14, in all 54 cells.
- **HA9.** The partition at the upper end equals the (0, 0) partition string of the same rule in all 54 cells; the cause φ is > 1e-12 in all 54 cells.

Part B:
- **HB1.** Structural: cut counts and |Z| are as above in all 12 (rule, edge) systems.
- **HB2.** With the short circuit on, the SIA is null with reason NO_STRONG_CONNECTIVITY at all 36 (rule, edge, η ∈ {0.1, 0.3, 0.45}) evaluations.
- **HB3.** Cut census at η = 0.3, short circuit bypassed, all cuts of the 12 systems evaluated with `evaluate_partition`: every cut in Z has |φ| < 1e-12 and both repertoires unchanged to 1e-12; every cut outside Z has φ > 1e-9; the minimum normalized φ is 0.
- **HB4.** With the short circuit bypassed, `sia` returns |Φ| < 1e-9 in all 36 evaluations and its partition is in Z.

## Prediction

All of HA1–HA9 and HB1–HB4 predicted true. Riskiest: HA1 and HA8 in the (0.4999, 0.4999) cells (signal about 3e-9, float noise 1e-16, so a margin of 1e7 in absolute terms but a ratio log2(1 + 1e-8) in relative terms), HA3 (PyPhi's float root against a 1.5e-3 tolerance on g about 6e-5 means absolute agreement of 1e-7), and HB3 (the cause side of every cut outside Z is argued, not proved).
