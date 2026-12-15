# f_half_rules — findings

Exact IIT 4.0 whole-system Φ (`new_big_phi.sia`, state 0…0) and the minimum over all system partitions (`evaluate_partition`), PyPhi `1.2.1.dev1470+gb78d0e342` (pin `b78d0e342`), 2 workers, every PyPhi value cached on disk (cache not committed).
**Disclosure:** the runs used `/workspace/obgs-venv`, where `graphillion` is a one-file stub; system Φ does not use it. Hypotheses committed first (`9a2b6b32b`), before any code or PyPhi run for this study; they were not amended.
Outputs: `results/quick_output.txt`, `results/run_output.txt`, `results/results.json`.

**Scores: H1, H2, H4, H6, H9 SUPPORTED; H3, H5, H7, H8, H10 REFUTED (5 of 10).**

## The answer

**The state crossings are where the formula puts them, but the value of Φ is not.** All 25 predicted state crossings (roots of ii(1) − ii(0)) are inside their PyPhi brackets, and the specified effect state at all 162 grid points is the predicted one. The predicted Φ, which is the Φ of the cut that separates S from all voters, is right only where that cut is the weakest one: at all 18 grid points where the prediction is negative, and at 4 more points. At the other 140 grid points the predicted Φ is positive and the true minimum is smaller, because a cut that isolates one voter (or splits the system into single nodes) is cheaper. So for f ≤ ½ the formula predicts *which state is specified and where it switches*, but not the size of Φ, except on the negative side.

**Class (a), t(0) = 0 and p1 ≤ f (3of4, 4of4, 2of2, 2of3, parity3): no onset.** At all 90 grid points Φ is positive (smallest 9.3e-8, parity3 at p = q = 0.45, η = 0.49) and the specified state is 0…0, for both `sia` and the all-cuts minimum. Nothing replaces the slope law here: there is no η*.

**Class (b), NOR2 and NOR3: a reverse crossing.** The specified state goes from 10…0 to 0…0 at the predicted crossing, Φ is positive before it and negative after it (10 of 10 brackets). The crossings are at the same η as the onsets of the complementary rules 1of2 and 1of3 in #1503 (for example NOR2 at (0, 0): 0.409062235). The slope law survives in value: R measured agrees with the predicted R within 3.4e-4 relative at q = 0.49 and 0.499 for NOR2, and within 1.4e-3 for NOR3. H5 is refuted only by its second clause, the tolerance against K: NOR3 has R/K − 1 = −0.1407 at q = 0.49 and −0.0177 at q = 0.499, outside the pre-registered limits 0.07 and 0.008. Those limits were taken from the f > ½ rules of #1503, where the largest deviation was 3.5% at q = 0.499; NOR3 converges to K = 3 more slowly. This is a badly chosen tolerance, not a failure of the slope law: the measured R follows the formula's own finite-q value.

**Class (c), exactly1of3: two state crossings, and negative Φ before the first one.** Both crossings are inside their brackets in all 10 brackets, with the predicted directions, and the first crossing moves down as q grows (midpoints 0.2574, 0.2563, 0.2187, 0.1978, 0.1917) but stays above 0.190983005625. At (p, q) = (0, 0), (0.1, 0.2) and (0.45, 0.45), Φ is positive at η = 0.180983 and negative at η = 0.200983 while the state is still 0…0, as predicted. At q = 0.49 and 0.499 the first state crossing has already moved below 0.200983 (0.1978 and 0.1917), so at η = 0.200983 the state is 10…0 and the prediction "still 0…0" fails: H7 is refuted in 2 of its 10 probes (the other 8 pass). Also at q = 0.499, η = 0.180983, the measured Φ (+6.6e-4) is below the predicted +1.6e-3.

**Class (d), exactly1of3_or_111 (f = ½): the state switches at 0.292893218813 for every (p, q), but Φ does not stay positive.** The crossing is inside its bracket in all 5 brackets and the state goes 0…0 → 10…0, but Φ at the upper end is negative in all 5 (from −2.5e-3 to −1.4e-1), where I had predicted positive. H8 is refuted. The derivation said predicted Φ is negative exactly where p1 > f, and p1 > ½ after this crossing, so the sign rule of the derivation was right and the sentence "Φ stays positive on both sides" in hypotheses.md was wrong.

**Edges.** At p = ½ and q = ½, all 54 `sia` values are 0 (null SIA), for all nine rules.

**`sia` versus the true minimum.** At 10 of 222 evaluated points (grid points, bracket ends, probes) the all-cuts minimum is below the `sia` Φ; all 10 are negative values, in exactly1of3 and exactly1of3_or_111. The largest gap is `sia` −0.0140 versus minimum −0.0565 (exactly1of3, (0, 0), just above the first crossing). This is reported alongside, not studied here.

## Grid, all 162 points

Predicted Φ is the formula value for the specified state. "cut" is the `sia` cut (the part before the matrix). All-cuts min is the minimum over all partitions.

| rule | p | q | η | predicted Φ | predicted state | sia Φ | all-cuts min | state | cut |
|---|---:|---:|---:|---:|---|---:|---:|---|---|
| 3of4 | 0 | 0 | 0.05 | +5.396e-01 | 0…0 | +4.212e-04 | +4.212e-04 | 00000 | {n1,n0n2n3n4} |
| 3of4 | 0 | 0 | 0.15 | +5.169e-01 | 0…0 | +2.661e-03 | +2.661e-03 | 00000 | {n1,n0n2n3n4} |
| 3of4 | 0 | 0 | 0.25 | +4.417e-01 | 0…0 | +4.698e-03 | +4.698e-03 | 00000 | {n1,n0n2n3n4} |
| 3of4 | 0 | 0 | 0.35 | +3.018e-01 | 0…0 | +4.799e-03 | +4.799e-03 | 00000 | {n1,n0n2n3n4} |
| 3of4 | 0 | 0 | 0.45 | +1.076e-01 | 0…0 | +2.216e-03 | +2.216e-03 | 00000 | {n1,n0n2n3n4} |
| 3of4 | 0 | 0 | 0.49 | +2.165e-02 | 0…0 | +4.831e-04 | +4.831e-04 | 00000 | {n1,n0n2n3n4} |
| 3of4 | 0.1 | 0.2 | 0.05 | +1.728e-01 | 0…0 | +3.549e-04 | +3.549e-04 | 00000 | {n1,n0n2n3n4} |
| 3of4 | 0.1 | 0.2 | 0.15 | +1.656e-01 | 0…0 | +2.240e-03 | +2.240e-03 | 00000 | {n1,n0n2n3n4} |
| 3of4 | 0.1 | 0.2 | 0.25 | +1.418e-01 | 0…0 | +3.951e-03 | +3.951e-03 | 00000 | {n1,n0n2n3n4} |
| 3of4 | 0.1 | 0.2 | 0.35 | +9.731e-02 | 0…0 | +4.034e-03 | +4.034e-03 | 00000 | {n1,n0n2n3n4} |
| 3of4 | 0.1 | 0.2 | 0.45 | +3.500e-02 | 0…0 | +1.864e-03 | +1.864e-03 | 00000 | {n1,n0n2n3n4} |
| 3of4 | 0.1 | 0.2 | 0.49 | +7.083e-03 | 0…0 | +4.070e-04 | +4.070e-04 | 00000 | {n1,n0n2n3n4} |
| 3of4 | 0.45 | 0.45 | 0.05 | +4.241e-03 | 0…0 | +3.850e-05 | +3.850e-05 | 00000 | {n1,n0n2n3n4} |
| 3of4 | 0.45 | 0.45 | 0.15 | +4.080e-03 | 0…0 | +2.415e-04 | +2.415e-04 | 00000 | {n1,n0n2n3n4} |
| 3of4 | 0.45 | 0.45 | 0.25 | +3.541e-03 | 0…0 | +4.233e-04 | +4.233e-04 | 00000 | {n1,n0n2n3n4} |
| 3of4 | 0.45 | 0.45 | 0.35 | +2.499e-03 | 0…0 | +4.315e-04 | +4.315e-04 | 00000 | {n2,n0n1n3n4} |
| 3of4 | 0.45 | 0.45 | 0.45 | +9.439e-04 | 0…0 | +2.008e-04 | +2.008e-04 | 00000 | {n1,n0n2n3n4} |
| 3of4 | 0.45 | 0.45 | 0.49 | +1.963e-04 | 0…0 | +4.411e-05 | +4.411e-05 | 00000 | {n1,n0n2n3n4} |
| 4of4 | 0 | 0 | 0.05 | +9.310e-02 | 0…0 | +5.410e-06 | +5.410e-06 | 00000 | {n1,n0n2n3n4} |
| 4of4 | 0 | 0 | 0.15 | +9.233e-02 | 0…0 | +1.137e-04 | +1.137e-04 | 00000 | {n1,n0n2n3n4} |
| 4of4 | 0 | 0 | 0.25 | +8.712e-02 | 0…0 | +3.764e-04 | +3.764e-04 | 00000 | {n1,n0n2n3n4} |
| 4of4 | 0 | 0 | 0.35 | +7.023e-02 | 0…0 | +6.206e-04 | +6.206e-04 | 00000 | {n1,n0n2n3n4} |
| 4of4 | 0 | 0 | 0.45 | +3.136e-02 | 0…0 | +4.393e-04 | +4.393e-04 | 00000 | {n1,n0n2n3n4} |
| 4of4 | 0 | 0 | 0.49 | +7.018e-03 | 0…0 | +1.132e-04 | +1.132e-04 | 00000 | {n1,n0n2n3n4} |
| 4of4 | 0.1 | 0.2 | 0.05 | +3.040e-02 | 0…0 | +4.755e-06 | +4.755e-06 | 00000 | {n1,n0n2n3n4} |
| 4of4 | 0.1 | 0.2 | 0.15 | +3.015e-02 | 0…0 | +9.991e-05 | +9.991e-05 | 00000 | {n1,n0n2n3n4} |
| 4of4 | 0.1 | 0.2 | 0.25 | +2.845e-02 | 0…0 | +3.308e-04 | +3.308e-04 | 00000 | {n1,n0n2n3n4} |
| 4of4 | 0.1 | 0.2 | 0.35 | +2.295e-02 | 0…0 | +5.452e-04 | +5.452e-04 | 00000 | {n1,n0n2n3n4} |
| 4of4 | 0.1 | 0.2 | 0.45 | +1.026e-02 | 0…0 | +3.860e-04 | +3.860e-04 | 00000 | {n1,n0n2n3n4} |
| 4of4 | 0.1 | 0.2 | 0.49 | +2.299e-03 | 0…0 | +9.951e-05 | +9.951e-05 | 00000 | {n1,n0n2n3n4} |
| 4of4 | 0.45 | 0.45 | 0.05 | +8.297e-04 | 0…0 | +6.441e-07 | +6.441e-07 | 00000 | {n1,n0n2n3n4} |
| 4of4 | 0.45 | 0.45 | 0.15 | +8.231e-04 | 0…0 | +1.353e-05 | +1.353e-05 | 00000 | {n1,n0n2n3n4} |
| 4of4 | 0.45 | 0.45 | 0.25 | +7.777e-04 | 0…0 | +4.475e-05 | +4.475e-05 | 00000 | {n1,n0n2n3n4} |
| 4of4 | 0.45 | 0.45 | 0.35 | +6.297e-04 | 0…0 | +7.369e-05 | +7.369e-05 | 00000 | {n1,n0n2n3n4} |
| 4of4 | 0.45 | 0.45 | 0.45 | +2.843e-04 | 0…0 | +5.220e-05 | +5.220e-05 | 00000 | {n1,n0n2n3n4} |
| 4of4 | 0.45 | 0.45 | 0.49 | +6.408e-05 | 0…0 | +1.347e-05 | +1.347e-05 | 00000 | {n1,n0n2n3n4} |
| 2of2 | 0 | 0 | 0.05 | +4.104e-01 | 0…0 | +1.094e-02 | +1.094e-02 | 000 | {n0n1,n2} |
| 2of2 | 0 | 0 | 0.15 | +3.736e-01 | 0…0 | +2.595e-02 | +2.595e-02 | 000 | {n0n1,n2} |
| 2of2 | 0 | 0 | 0.25 | +3.018e-01 | 0…0 | +3.110e-02 | +3.110e-02 | 000 | {n0n1,n2} |
| 2of2 | 0 | 0 | 0.35 | +1.988e-01 | 0…0 | +2.603e-02 | +2.603e-02 | 000 | {n0n1,n2} |
| 2of2 | 0 | 0 | 0.45 | +7.065e-02 | 0…0 | +1.098e-02 | +1.098e-02 | 000 | {n0n1,n2} |
| 2of2 | 0 | 0 | 0.49 | +1.438e-02 | 0…0 | +2.364e-03 | +2.364e-03 | 000 | {n0n1,n2} |
| 2of2 | 0.1 | 0.2 | 0.05 | +2.065e-01 | 0…0 | +8.818e-03 | +8.818e-03 | 000 | {n0n1,n2} |
| 2of2 | 0.1 | 0.2 | 0.15 | +1.882e-01 | 0…0 | +2.087e-02 | +2.087e-02 | 000 | {n0n1,n2} |
| 2of2 | 0.1 | 0.2 | 0.25 | +1.524e-01 | 0…0 | +2.499e-02 | +2.499e-02 | 000 | {n0n1,n2} |
| 2of2 | 0.1 | 0.2 | 0.35 | +1.007e-01 | 0…0 | +2.092e-02 | +2.092e-02 | 000 | {n0n1,n2} |
| 2of2 | 0.1 | 0.2 | 0.45 | +3.602e-02 | 0…0 | +8.837e-03 | +8.837e-03 | 000 | {n0n1,n2} |
| 2of2 | 0.1 | 0.2 | 0.49 | +7.354e-03 | 0…0 | +1.906e-03 | +1.906e-03 | 000 | {n0n1,n2} |
| 2of2 | 0.45 | 0.45 | 0.05 | +1.105e-02 | 0…0 | +9.278e-04 | +9.278e-04 | 000 | {n0n1,n2} |
| 2of2 | 0.45 | 0.45 | 0.15 | +1.014e-02 | 0…0 | +2.171e-03 | +2.171e-03 | 000 | {n0n1,n2} |
| 2of2 | 0.45 | 0.45 | 0.25 | +8.327e-03 | 0…0 | +2.587e-03 | +2.587e-03 | 000 | {n0n1,n2} |
| 2of2 | 0.45 | 0.45 | 0.35 | +5.631e-03 | 0…0 | +2.171e-03 | +2.171e-03 | 000 | {n0n1,n2} |
| 2of2 | 0.45 | 0.45 | 0.45 | +2.082e-03 | 0…0 | +9.279e-04 | +9.279e-04 | 000 | {n0n1,n2} |
| 2of2 | 0.45 | 0.45 | 0.49 | +4.325e-04 | 0…0 | +2.017e-04 | +2.017e-04 | 000 | {n0n1,n2} |
| 2of3 | 0 | 0 | 0.05 | +9.823e-01 | 0…0 | +1.576e-02 | +1.576e-02 | 0000 | {n1,n0n2n3} |
| 2of3 | 0 | 0 | 0.15 | +8.543e-01 | 0…0 | +3.382e-02 | +3.382e-02 | 0000 | {n1,n0n2n3} |
| 2of3 | 0 | 0 | 0.25 | +6.369e-01 | 0…0 | +3.584e-02 | +3.584e-02 | 0000 | {n1,n0n2n3} |
| 2of3 | 0 | 0 | 0.35 | +3.753e-01 | 0…0 | +2.587e-02 | +2.587e-02 | 0000 | {n1,n0n2n3} |
| 2of3 | 0 | 0 | 0.45 | +1.155e-01 | 0…0 | +9.125e-03 | +9.125e-03 | 0000 | {n1,n0n2n3} |
| 2of3 | 0 | 0 | 0.49 | +2.196e-02 | 0…0 | +1.811e-03 | +1.811e-03 | 0000 | {n1,n0n2n3} |
| 2of3 | 0.1 | 0.2 | 0.05 | +3.840e-01 | 0…0 | +1.238e-02 | +1.238e-02 | 0000 | {n1,n0n2n3} |
| 2of3 | 0.1 | 0.2 | 0.15 | +3.347e-01 | 0…0 | +2.648e-02 | +2.648e-02 | 0000 | {n1,n0n2n3} |
| 2of3 | 0.1 | 0.2 | 0.25 | +2.509e-01 | 0…0 | +2.801e-02 | +2.801e-02 | 0000 | {n1,n0n2n3} |
| 2of3 | 0.1 | 0.2 | 0.35 | +1.492e-01 | 0…0 | +2.022e-02 | +2.022e-02 | 0000 | {n1,n0n2n3} |
| 2of3 | 0.1 | 0.2 | 0.45 | +4.671e-02 | 0…0 | +7.159e-03 | +7.159e-03 | 0000 | {n1,n0n2n3} |
| 2of3 | 0.1 | 0.2 | 0.49 | +8.968e-03 | 0…0 | +1.426e-03 | +1.426e-03 | 0000 | {n1,n0n2n3} |
| 2of3 | 0.45 | 0.45 | 0.05 | +1.239e-02 | 0…0 | +1.000e-03 | +1.000e-03 | 0000 | {n1,n0n2n3} |
| 2of3 | 0.45 | 0.45 | 0.15 | +1.099e-02 | 0…0 | +2.097e-03 | +2.097e-03 | 0000 | {n0n1n2,n3} |
| 2of3 | 0.45 | 0.45 | 0.25 | +8.528e-03 | 0…0 | +2.204e-03 | +2.204e-03 | 0000 | {n1,n0n2n3} |
| 2of3 | 0.45 | 0.45 | 0.35 | +5.351e-03 | 0…0 | +1.601e-03 | +1.601e-03 | 0000 | {n1,n0n2n3} |
| 2of3 | 0.45 | 0.45 | 0.45 | +1.808e-03 | 0…0 | +5.782e-04 | +5.782e-04 | 0000 | {n1,n0n2n3} |
| 2of3 | 0.45 | 0.45 | 0.49 | +3.605e-04 | 0…0 | +1.165e-04 | +1.165e-04 | 0000 | {n1,n0n2n3} |
| parity3 | 0 | 0 | 0.05 | +6.829e-01 | 0…0 | +1.707e-01 | +1.707e-01 | 0000 | 4p {n0,n1,n2,n3} |
| parity3 | 0 | 0 | 0.15 | +2.857e-01 | 0…0 | +7.142e-02 | +7.142e-02 | 0000 | 4p {n0,n1,n2,n3} |
| parity3 | 0 | 0 | 0.25 | +9.558e-02 | 0…0 | +2.390e-02 | +2.390e-02 | 0000 | 4p {n0,n1,n2,n3} |
| parity3 | 0 | 0 | 0.35 | +1.974e-02 | 0…0 | +4.934e-03 | +4.934e-03 | 0000 | 4p {n0,n1,n2,n3} |
| parity3 | 0 | 0 | 0.45 | +7.217e-04 | 0…0 | +1.804e-04 | +1.804e-04 | 0000 | 4p {n0,n1,n2,n3} |
| parity3 | 0 | 0 | 0.49 | +5.771e-06 | 0…0 | +1.443e-06 | +1.443e-06 | 0000 | 4p {n0,n1,n2,n3} |
| parity3 | 0.1 | 0.2 | 0.05 | +2.686e-01 | 0…0 | +1.292e-01 | +1.292e-01 | 0000 | 4p {n0,n1,n2,n3} |
| parity3 | 0.1 | 0.2 | 0.15 | +1.141e-01 | 0…0 | +5.487e-02 | +5.487e-02 | 0000 | 4p {n0,n1,n2,n3} |
| parity3 | 0.1 | 0.2 | 0.25 | +3.872e-02 | 0…0 | +1.862e-02 | +1.862e-02 | 0000 | 4p {n0,n1,n2,n3} |
| parity3 | 0.1 | 0.2 | 0.35 | +8.063e-03 | 0…0 | +3.876e-03 | +3.876e-03 | 0000 | 4p {n0,n1,n2,n3} |
| parity3 | 0.1 | 0.2 | 0.45 | +2.956e-04 | 0…0 | +1.421e-04 | +1.421e-04 | 0000 | 4p {n0,n1,n2,n3} |
| parity3 | 0.1 | 0.2 | 0.49 | +2.364e-06 | 0…0 | +1.136e-06 | +1.136e-06 | 0000 | 4p {n0,n1,n2,n3} |
| parity3 | 0.45 | 0.45 | 0.05 | +9.060e-03 | 0…0 | +8.797e-03 | +8.797e-03 | 0000 | 4p {n0,n1,n2,n3} |
| parity3 | 0.45 | 0.45 | 0.15 | +4.186e-03 | 0…0 | +4.064e-03 | +4.064e-03 | 0000 | 4p {n0,n1,n2,n3} |
| parity3 | 0.45 | 0.45 | 0.25 | +1.510e-03 | 0…0 | +1.466e-03 | +1.466e-03 | 0000 | 4p {n0,n1,n2,n3} |
| parity3 | 0.45 | 0.45 | 0.35 | +3.245e-04 | 0…0 | +3.150e-04 | +3.150e-04 | 0000 | 4p {n0,n1,n2,n3} |
| parity3 | 0.45 | 0.45 | 0.45 | +1.200e-05 | 0…0 | +1.165e-05 | +1.165e-05 | 0000 | 4p {n0,n1,n2,n3} |
| parity3 | 0.45 | 0.45 | 0.49 | +9.601e-08 | 0…0 | +9.321e-08 | +9.321e-08 | 0000 | 4p {n0,n1,n2,n3} |
| NOR2 | 0 | 0 | 0.05 | +1.671e+00 | 10…0 | +1.094e-02 | +1.094e-02 | 100 | {n0n1,n2} |
| NOR2 | 0 | 0 | 0.15 | +1.106e+00 | 10…0 | +2.595e-02 | +2.595e-02 | 100 | {n0n1,n2} |
| NOR2 | 0 | 0 | 0.25 | +6.581e-01 | 10…0 | +3.110e-02 | +3.110e-02 | 100 | {n0n1,n2} |
| NOR2 | 0 | 0 | 0.35 | +3.198e-01 | 10…0 | +2.603e-02 | +2.603e-02 | 100 | {n0n1,n2} |
| NOR2 | 0 | 0 | 0.45 | -7.303e-02 | 0…0 | -7.303e-02 | -7.303e-02 | 000 | {n0,n1n2} |
| NOR2 | 0 | 0 | 0.49 | -1.447e-02 | 0…0 | -1.447e-02 | -1.447e-02 | 000 | {n0,n1n2} |
| NOR2 | 0.1 | 0.2 | 0.05 | +7.650e-01 | 10…0 | +8.818e-03 | +8.818e-03 | 100 | {n0n1,n2} |
| NOR2 | 0.1 | 0.2 | 0.15 | +5.104e-01 | 10…0 | +2.087e-02 | +2.087e-02 | 100 | {n0n1,n2} |
| NOR2 | 0.1 | 0.2 | 0.25 | +3.078e-01 | 10…0 | +2.499e-02 | +2.499e-02 | 100 | {n0n1,n2} |
| NOR2 | 0.1 | 0.2 | 0.35 | +1.530e-01 | 10…0 | +2.092e-02 | +2.092e-02 | 100 | {n0n1,n2} |
| NOR2 | 0.1 | 0.2 | 0.45 | -3.759e-02 | 0…0 | -3.759e-02 | -3.759e-02 | 000 | {n0,n1n2} |
| NOR2 | 0.1 | 0.2 | 0.49 | -7.417e-03 | 0…0 | -7.417e-03 | -7.417e-03 | 000 | {n0,n1n2} |
| NOR2 | 0.45 | 0.45 | 0.05 | +3.035e-02 | 10…0 | +9.278e-04 | +9.278e-04 | 100 | {n0n1,n2} |
| NOR2 | 0.45 | 0.45 | 0.15 | +2.161e-02 | 10…0 | +2.171e-03 | +2.171e-03 | 100 | {n0n1,n2} |
| NOR2 | 0.45 | 0.45 | 0.25 | +1.408e-02 | 10…0 | +2.587e-03 | +2.587e-03 | 100 | {n0n1,n2} |
| NOR2 | 0.45 | 0.45 | 0.35 | +7.663e-03 | 10…0 | +2.171e-03 | +2.171e-03 | 100 | {n0n1,n2} |
| NOR2 | 0.45 | 0.45 | 0.45 | +2.304e-03 | 10…0 | +9.279e-04 | +9.279e-04 | 100 | {n0n1,n2} |
| NOR2 | 0.45 | 0.45 | 0.49 | -4.404e-04 | 0…0 | -4.404e-04 | -4.404e-04 | 000 | {n0,n1n2} |
| NOR3 | 0 | 0 | 0.05 | +2.382e+00 | 10…0 | +2.320e-04 | +2.320e-04 | 1000 | {n1,n0n2n3} |
| NOR3 | 0 | 0 | 0.15 | +1.410e+00 | 10…0 | +1.629e-03 | +1.629e-03 | 1000 | {n1,n0n2n3} |
| NOR3 | 0 | 0 | 0.25 | +7.403e-01 | 10…0 | +3.246e-03 | +3.246e-03 | 1000 | {n1,n0n2n3} |
| NOR3 | 0 | 0 | 0.35 | +3.118e-01 | 10…0 | +3.824e-03 | +3.824e-03 | 1000 | {n1,n0n2n3} |
| NOR3 | 0 | 0 | 0.45 | -5.826e-02 | 0…0 | -5.826e-02 | -5.826e-02 | 0000 | {n0,n1n2n3} |
| NOR3 | 0 | 0 | 0.49 | -1.099e-02 | 0…0 | -1.099e-02 | -1.099e-02 | 0000 | {n0,n1n2n3} |
| NOR3 | 0.1 | 0.2 | 0.05 | +7.944e-01 | 10…0 | +1.999e-04 | +1.999e-04 | 1000 | {n1,n0n2n3} |
| NOR3 | 0.1 | 0.2 | 0.15 | +4.735e-01 | 10…0 | +1.403e-03 | +1.403e-03 | 1000 | {n1,n0n2n3} |
| NOR3 | 0.1 | 0.2 | 0.25 | +2.530e-01 | 10…0 | +2.794e-03 | +2.794e-03 | 1000 | {n1,n0n2n3} |
| NOR3 | 0.1 | 0.2 | 0.35 | +1.108e-01 | 10…0 | +3.291e-03 | +3.291e-03 | 1000 | {n1,n0n2n3} |
| NOR3 | 0.1 | 0.2 | 0.45 | -2.394e-02 | 0…0 | -2.394e-02 | -2.394e-02 | 0000 | {n0,n1n2n3} |
| NOR3 | 0.1 | 0.2 | 0.49 | -4.504e-03 | 0…0 | -4.504e-03 | -4.504e-03 | 0000 | {n0,n1n2n3} |
| NOR3 | 0.45 | 0.45 | 0.05 | +1.890e-02 | 10…0 | +2.439e-05 | +2.439e-05 | 1000 | {n1,n0n2n3} |
| NOR3 | 0.45 | 0.45 | 0.15 | +1.234e-02 | 10…0 | +1.708e-04 | +1.708e-04 | 1000 | {n1,n0n2n3} |
| NOR3 | 0.45 | 0.45 | 0.25 | +7.350e-03 | 10…0 | +3.392e-04 | +3.392e-04 | 1000 | {n1,n0n2n3} |
| NOR3 | 0.45 | 0.45 | 0.35 | +3.649e-03 | 10…0 | +3.990e-04 | +3.990e-04 | 1000 | {n1,n0n2n3} |
| NOR3 | 0.45 | 0.45 | 0.45 | -9.893e-04 | 0…0 | -9.893e-04 | -9.893e-04 | 0000 | {n0,n1n2n3} |
| NOR3 | 0.45 | 0.45 | 0.49 | -1.835e-04 | 0…0 | -1.835e-04 | -1.835e-04 | 0000 | {n0,n1n2n3} |
| exactly1of3 | 0 | 0 | 0.05 | +4.048e-01 | 0…0 | +1.227e-02 | +1.227e-02 | 0000 | {n1,n0n2n3} |
| exactly1of3 | 0 | 0 | 0.15 | +7.475e-02 | 0…0 | +2.456e-02 | +2.456e-02 | 0000 | {n1,n0n2n3} |
| exactly1of3 | 0 | 0 | 0.25 | -6.502e-02 | 0…0 | -6.502e-02 | -6.502e-02 | 0000 | {n0,n1n2n3} |
| exactly1of3 | 0 | 0 | 0.35 | +1.076e-01 | 10…0 | +7.072e-03 | +7.072e-03 | 1000 | {n1,n0n2n3} |
| exactly1of3 | 0 | 0 | 0.45 | -4.684e-02 | 0…0 | -4.684e-02 | -4.684e-02 | 0000 | {n0,n1n2n3} |
| exactly1of3 | 0 | 0 | 0.49 | -1.054e-02 | 0…0 | -1.054e-02 | -1.054e-02 | 0000 | {n0,n1n2n3} |
| exactly1of3 | 0.1 | 0.2 | 0.05 | +1.621e-01 | 0…0 | +1.004e-02 | +1.004e-02 | 0000 | {n1,n0n2n3} |
| exactly1of3 | 0.1 | 0.2 | 0.15 | +3.043e-02 | 0…0 | +3.043e-02 | +3.043e-02 | 0000 | 4p {n0,n1,n2,n3} |
| exactly1of3 | 0.1 | 0.2 | 0.25 | -2.682e-02 | 0…0 | -2.682e-02 | -2.682e-02 | 0000 | {n0,n1n2n3} |
| exactly1of3 | 0.1 | 0.2 | 0.35 | +4.322e-02 | 10…0 | +2.893e-03 | +2.893e-03 | 1000 | {n1,n0n2n3} |
| exactly1of3 | 0.1 | 0.2 | 0.45 | -1.928e-02 | 0…0 | -1.928e-02 | -1.928e-02 | 0000 | {n0,n1n2n3} |
| exactly1of3 | 0.1 | 0.2 | 0.49 | -4.320e-03 | 0…0 | -4.320e-03 | -4.320e-03 | 0000 | {n0,n1n2n3} |
| exactly1of3 | 0.45 | 0.45 | 0.05 | +5.884e-03 | 0…0 | +9.500e-04 | +9.500e-04 | 0000 | {n1,n0n2n3} |
| exactly1of3 | 0.45 | 0.45 | 0.15 | +1.203e-03 | 0…0 | +1.203e-03 | +1.203e-03 | 0000 | 4p {n0,n1,n2,n3} |
| exactly1of3 | 0.45 | 0.45 | 0.25 | +1.131e-03 | 10…0 | -3.745e-04 | -1.120e-03 | 1000 | {n0n1,n2n3} |
| exactly1of3 | 0.45 | 0.45 | 0.35 | +1.659e-03 | 10…0 | +1.171e-04 | +1.171e-04 | 1000 | {n1,n0n2n3} |
| exactly1of3 | 0.45 | 0.45 | 0.45 | +8.038e-04 | 10…0 | +2.313e-04 | +2.313e-04 | 1000 | {n1,n0n2n3} |
| exactly1of3 | 0.45 | 0.45 | 0.49 | -1.762e-04 | 0…0 | -1.762e-04 | -1.762e-04 | 0000 | {n0,n1n2n3} |
| exactly1of3_or_111 | 0 | 0 | 0.05 | +6.779e-01 | 0…0 | +7.383e-03 | +7.383e-03 | 0000 | {n0n1n2,n3} |
| exactly1of3_or_111 | 0 | 0 | 0.15 | +2.565e-01 | 0…0 | +1.356e-02 | +1.356e-02 | 0000 | {n0n1n2,n3} |
| exactly1of3_or_111 | 0 | 0 | 0.25 | +4.646e-02 | 0…0 | +1.152e-02 | +1.152e-02 | 0000 | {n0n1n2,n3} |
| exactly1of3_or_111 | 0 | 0 | 0.35 | +3.431e-02 | 10…0 | -7.119e-02 | -7.119e-02 | 1000 | {n0n1,n2n3} |
| exactly1of3_or_111 | 0 | 0 | 0.45 | +2.905e-02 | 10…0 | -7.536e-03 | -7.536e-03 | 1000 | {n0n1,n2n3} |
| exactly1of3_or_111 | 0 | 0 | 0.49 | +6.955e-03 | 10…0 | -2.914e-04 | -2.914e-04 | 1000 | {n0n1,n2n3} |
| exactly1of3_or_111 | 0.1 | 0.2 | 0.05 | +2.667e-01 | 0…0 | +5.808e-03 | +5.808e-03 | 0000 | {n0n1n2,n3} |
| exactly1of3_or_111 | 0.1 | 0.2 | 0.15 | +1.027e-01 | 0…0 | +1.065e-02 | +1.065e-02 | 0000 | {n0n1n2,n3} |
| exactly1of3_or_111 | 0.1 | 0.2 | 0.25 | +1.892e-02 | 0…0 | +1.892e-02 | +1.892e-02 | 0000 | 4p {n0,n1,n2,n3} |
| exactly1of3_or_111 | 0.1 | 0.2 | 0.35 | +1.399e-02 | 10…0 | -2.942e-02 | -2.942e-02 | 1000 | {n0n1,n2n3} |
| exactly1of3_or_111 | 0.1 | 0.2 | 0.45 | +1.185e-02 | 10…0 | -3.090e-03 | -3.090e-03 | 1000 | {n0n1,n2n3} |
| exactly1of3_or_111 | 0.1 | 0.2 | 0.49 | +2.846e-03 | 10…0 | -1.193e-04 | -1.193e-04 | 1000 | {n0n1,n2n3} |
| exactly1of3_or_111 | 0.45 | 0.45 | 0.05 | +9.003e-03 | 0…0 | +4.728e-04 | +4.728e-04 | 0000 | {n0n1n2,n3} |
| exactly1of3_or_111 | 0.45 | 0.45 | 0.15 | +3.796e-03 | 0…0 | +8.594e-04 | +8.594e-04 | 0000 | {n0n1n2,n3} |
| exactly1of3_or_111 | 0.45 | 0.45 | 0.25 | +7.524e-04 | 0…0 | +7.524e-04 | +7.524e-04 | 0000 | 4p {n0,n1,n2,n3} |
| exactly1of3_or_111 | 0.45 | 0.45 | 0.35 | +5.594e-04 | 10…0 | -1.236e-03 | -1.236e-03 | 1000 | {n0n1,n2n3} |
| exactly1of3_or_111 | 0.45 | 0.45 | 0.45 | +4.750e-04 | 10…0 | -1.259e-04 | -1.259e-04 | 1000 | {n0n1,n2n3} |
| exactly1of3_or_111 | 0.45 | 0.45 | 0.49 | +1.152e-04 | 10…0 | -4.848e-06 | -4.848e-06 | 1000 | {n0n1,n2n3} |

## Brackets of the state crossings, all 25

| rule | p | q | crossing | predicted | bracket (lo, hi] | | state lo→hi | sia Φ lo / hi | all-cuts min lo / hi | R measured / predicted |
|---|---:|---:|---:|---:|---|---|---|---|---|---|
| NOR2 | 0 | 0 | 0 | 0.409062235 | (0.409057147, 0.409062567] | inside | 1→0 | +1.830e-02 / -1.332e-01 | +1.830e-02 / -1.332e-01 |  |
| NOR2 | 0.1 | 0.2 | 0 | 0.412555466 | (0.412553483, 0.412563103] | inside | 1→0 | +1.427e-02 / -6.627e-02 | +1.427e-02 / -6.627e-02 | 0.29147 / 0.29148 |
| NOR2 | 0.45 | 0.45 | 0 | 0.463110875 | (0.463107359, 0.463115758] | inside | 1→0 | +7.042e-04 / -1.663e-03 | +7.042e-04 / -1.663e-03 | 0.73777 / 0.73778 |
| NOR2 | 0.1 | 0.49 | 0 | 0.490687000 | (0.490680473, 0.490688582] | inside | 1→0 | +9.827e-04 / -2.806e-03 | +9.827e-04 / -2.806e-03 | 0.93155 / 0.93130 |
| NOR2 | 0.1 | 0.499 | 0 | 0.499007326 | (0.499004117, 0.499009860] | inside | 1→0 | +1.029e-04 / -2.870e-04 | +1.029e-04 / -2.870e-04 | 0.99301 / 0.99267 |
| NOR3 | 0 | 0 | 0 | 0.357989281 | (0.357981303, 0.357990995] | inside | 1→0 | +3.787e-03 / -1.844e-01 | +3.787e-03 / -1.844e-01 |  |
| NOR3 | 0.1 | 0.2 | 0 | 0.354304558 | (0.354296512, 0.354305594] | inside | 1→0 | +3.275e-03 / -7.875e-02 | +3.275e-03 / -7.875e-02 | 0.48566 / 0.48565 |
| NOR3 | 0.45 | 0.45 | 0 | 0.413748994 | (0.413742027, 0.413750498] | inside | 1→0 | +3.205e-04 / -1.823e-03 | +3.205e-04 / -1.823e-03 | 1.72507 / 1.72502 |
| NOR3 | 0.1 | 0.49 | 0 | 0.474224841 | (0.474218269, 0.474226131] | inside | 1→0 | +5.557e-04 / -3.083e-03 | +5.557e-04 / -3.083e-03 | 2.57778 / 2.57752 |
| NOR3 | 0.1 | 0.499 | 0 | 0.497049137 | (0.497048314, 0.497058081] | inside | 1→0 | +6.617e-05 / -3.218e-04 | +6.617e-05 / -3.218e-04 | 2.94680 / 2.95086 |
| exactly1of3 | 0 | 0 | 0 | 0.257386359 | (0.257384919, 0.257392170] | inside | 0→1 | -7.026e-02 / -1.401e-02 | -7.026e-02 / -5.653e-02 |  |
| exactly1of3 | 0 | 0 | 1 | 0.415565056 | (0.415560124, 0.415565276] | inside | 1→0 | +2.200e-02 / -7.026e-02 | +2.200e-02 / -7.026e-02 |  |
| exactly1of3 | 0.1 | 0.2 | 0 | 0.256308920 | (0.256307045, 0.256313686] | inside | 0→1 | -2.869e-02 / -6.230e-03 | -2.869e-02 / -2.385e-02 | 0.81230 / 0.81230 |
| exactly1of3 | 0.1 | 0.2 | 1 | 0.416831009 | (0.416823031, 0.416832723] | inside | 1→0 | +1.759e-02 / -2.869e-02 | +1.759e-02 / -2.869e-02 | 0.27724 / 0.27723 |
| exactly1of3 | 0.45 | 0.45 | 0 | 0.218703755 | (0.218700079, 0.218706109] | inside | 0→1 | -6.106e-04 / -1.071e-03 | -6.106e-04 / -1.800e-03 | 5.62594 / 5.62592 |
| exactly1of3 | 0.45 | 0.45 | 1 | 0.463061574 | (0.463053527, 0.463062610] | inside | 1→0 | +1.855e-04 / -6.107e-04 | +1.855e-04 / -6.107e-04 | 0.73884 / 0.73877 |
| exactly1of3 | 0.1 | 0.49 | 0 | 0.197800939 | (0.197795851, 0.197801271] | inside | 0→1 | -1.046e-03 / -6.788e-03 | -1.046e-03 / -1.379e-02 | 30.22014 / 30.21991 |
| exactly1of3 | 0.1 | 0.49 | 1 | 0.490664359 | (0.490663133, 0.490670244] | inside | 1→0 | +9.130e-04 / -1.046e-03 | +9.130e-04 / -1.046e-03 | 0.93333 / 0.93356 |
| exactly1of3 | 0.1 | 0.499 | 0 | 0.191702200 | (0.191700217, 0.191709837] | inside | 0→1 | -1.075e-04 / -1.002e-02 | -1.075e-04 / -1.394e-02 | 308.29497 / 308.29780 |
| exactly1of3 | 0.1 | 0.499 | 1 | 0.499007073 | (0.498999498, 0.499008977] | inside | 1→0 | +9.098e-05 / -1.076e-04 | +9.098e-05 / -1.076e-04 | 0.99576 / 0.99293 |
| exactly1of3_or_111 | 0 | 0 | 0 | 0.292893219 | (0.292891236, 0.292900856] | inside | 0→1 | +1.675e-06 / -1.358e-01 | +1.675e-06 / -1.358e-01 |  |
| exactly1of3_or_111 | 0.1 | 0.2 | 0 | 0.292893219 | (0.292889703, 0.292898102] | inside | 0→1 | +1.217e-06 / -5.662e-02 | +1.217e-06 / -5.662e-02 | 0.69035 / 0.69036 |
| exactly1of3_or_111 | 0.45 | 0.45 | 0 | 0.292893219 | (0.292888287, 0.292893439] | inside | 0→1 | +6.934e-08 / -2.460e-03 | +6.934e-08 / -2.460e-03 | 4.14218 / 4.14214 |
| exactly1of3_or_111 | 0.1 | 0.49 | 0 | 0.292893219 | (0.292885240, 0.292894933] | inside | 0→1 | +7.156e-07 / -1.088e-02 | +7.156e-07 / -1.467e-02 | 20.71099 / 20.71068 |
| exactly1of3_or_111 | 0.1 | 0.499 | 0 | 0.292893219 | (0.292885172, 0.292894254] | inside | 0→1 | +6.842e-07 / -1.354e-02 | +6.842e-07 / -1.391e-02 | 207.11029 / 207.10678 |

## Sign probes for exactly1of3 around 0.190983005625

| p | q | η | side | predicted Φ | predicted state | sia Φ | all-cuts min | state |
|---:|---:|---:|---|---:|---|---:|---:|---|
| 0 | 0 | 0.180983 | below | +1.571e-02 | 0…0 | +1.571e-02 | +1.571e-02 | 0000 |
| 0 | 0 | 0.200983 | above | -1.423e-02 | 0…0 | -1.423e-02 | -1.423e-02 | 0000 |
| 0.1 | 0.2 | 0.180983 | below | +6.425e-03 | 0…0 | +6.425e-03 | +6.425e-03 | 0000 |
| 0.1 | 0.2 | 0.200983 | above | -5.835e-03 | 0…0 | -5.835e-03 | -5.835e-03 | 0000 |
| 0.45 | 0.45 | 0.180983 | below | +2.594e-04 | 0…0 | +2.594e-04 | +2.594e-04 | 0000 |
| 0.45 | 0.45 | 0.200983 | above | -2.383e-04 | 0…0 | -2.383e-04 | -2.383e-04 | 0000 |
| 0.1 | 0.49 | 0.180983 | below | +1.665e-03 | 0…0 | +1.665e-03 | +1.665e-03 | 0000 |
| 0.1 | 0.49 | 0.200983 | above | +1.537e-03 | 10…0 | -6.249e-03 | -1.332e-02 | 1000 |
| 0.1 | 0.499 | 0.180983 | below | +1.578e-03 | 0…0 | +6.619e-04 | +6.619e-04 | 0000 |
| 0.1 | 0.499 | 0.200983 | above | +1.457e-03 | 10…0 | -8.560e-03 | -1.263e-02 | 1000 |

## Hypotheses

| | statement | result |
|---|---|---|
| H1 | decimal roots and grid predictions equal hypotheses.md; alignment | PASS — SUPPORTED |
| H2 | class (a): Φ > 1e-9 and state 0…0 at 90 grid points, sia and all-cuts | 90/90 — SUPPORTED |
| H3 | sia Φ and all-cuts minimum equal predicted Φ, and state as predicted, 162 points | 22/162 — REFUTED (state 162/162; the 22 matches are the 18 points with negative predicted Φ plus 4 others) |
| H4 | NOR2, NOR3 reverse crossing inside bracket, state 10…0 → 0…0, Φ + then − | 10/10 — SUPPORTED |
| H5 | slope: R within 1.5e-3 of predicted (6), and \|R/K − 1\| limits for NOR2, NOR3 | 5/6 within 1.5e-3 (exactly1of3 second crossing at q = 0.499: +2.9e-3); NOR3 misses the K limits — REFUTED |
| H6 | exactly1of3: both crossings inside brackets, directions, first crossing moves down but stays above 0.190983005625 | 10/10 — SUPPORTED |
| H7 | exactly1of3: Φ changes sign at 0.190983 while state stays 0…0 | 8/10 probes — REFUTED (fails at q = 0.49 and 0.499, where the first state crossing is below 0.200983) |
| H8 | exactly1of3_or_111: crossing inside bracket, state 0…0 → 10…0, Φ > 0 at both ends | crossing and state 5/5, Φ at upper end negative 5/5 — REFUTED |
| H9 | edges: \|Φ\| < 1e-9 | 54/54 — SUPPORTED |
| H10 | all-cuts minimum equals sia Φ | 212/222 — REFUTED (10 negative points differ) |

## Limits and disclosures

- State 0…0 only, n ≤ 4, nine rules chosen as examples of the four classes; the classes are not a census of all tables with f ≤ ½.
- The formula for Φ assumes the weakest cut is S against all voters. For f ≤ ½ that is usually not so when Φ is positive, so H3 failed. The negative-Φ points are the exception, where the formula matched.
- Code changes after the pre-registration, both disclosed: (1) the bisection in `crossings` (the formula check of H1) had its two branches swapped, so it returned the scan point instead of the root; it was fixed before the scored run, and the check then passed. (2) `--quick` originally failed unless the predicted Φ matched PyPhi, which is the content of H3; it was changed to a smoke test (formula checks, brackets, state sides), so the reproduce check does not depend on a hypothesis that the full run refutes.
- The early-stop behaviour of `sia` is reported through H10 only.

Reproduce: `python -m org_frontier.studies.f_half_rules.study --quick` (formula checks, four grid points, two brackets);
`--compute --jobs 2` for all 162 grid points, 25 brackets, 10 probes and 54 edge values (cached).
