# three_noise_onset — pre-registered hypotheses

Written and committed before any code or PyPhi run for this study. Predicted values come from the formula below (no PyPhi), computed with a scratch script outside the repo that is reproduced by `study.py` and checked against the tables here.

## Question

#1476/#1480: under input noise η the onset η* is where the specified effect state of the whole system switches from 0…0 to 10…0 (Φ(0…0) goes negative).
#1484: hub output noise p moves it earlier (P1, F). #1488: voter-copy noise q moves it later (the "+1" becomes c(q, n)). All three together: do p and q simply compose, and can they cancel?

## Model (repo code, composed)

`dummy_party_noise.run.noisy_tpm(w, quota, η, q)` (input noise η on S's reads, every voter column flipped with probability q), then S's column flipped with probability p, as in #1484.
At p = q = 0 this is `input_tpm` (#1476).

## Derivation (pre-registered)

The voters' next values depend only on S's current value, and S' depends only on the voters' current values and on p. Given the current state the next-state nodes are independent, and the two factors
use different inputs, so p enters only the S' factor and q only the voters' factor:

- S' = 1 with probability **P1 = p1(η)(1 − p) + (1 − p1(η))p** and, under the unconstrained repertoire, **F = f(1 − p) + (1 − f)p** (p1, f as in #1476); neither contains q.
- The voters' pattern v = 0…0 has probability (1 − q)^n and unconstrained probability ½[(1 − q)^n + q^n]; neither contains p. So the "+1" is **c(q, n) = log2(2 / (1 + (q/(1 − q))^n))** as in #1488.
- **ii(1) = (1 − q)^n·P1·[log2(P1/F) + c(q, n)],  ii(0) = (1 − q)^n·(1 − P1)·[log2((1 − P1)/(1 − F)) + c(q, n)].**
- **Combined onset η\*(p, q) solves P1·[log2(P1/F) + c] = (1 − P1)·[log2((1 − P1)/(1 − F)) + c].**
- Effect state 0…0 below and 10…0 above (checked with the formula over all 2^(n+1) next states at η\* ± 0.001 in all 63 cells), same weakest cut as at p = q = 0, and
  **Φ just above the onset = (1 − q)^n·P1·log2(P1/F)** (effect side; cause φ > 0).

**No new interaction term is needed, but the shifts do not add.** p and q enter different factors, yet c multiplies the log-ratio's partner inside the same bracket as P1 and F, so the onset equation couples them:
the joint shift differs from (p-only shift + q-only shift). The difference is positive in all 24 grid cells and at least 2e-5 in 7 of them (table below).
Competing prediction (null): shifts add, η\*(p, q) = η\*(0, 0) + [η\*(p, 0) − η\*(0, 0)] + [η\*(0, q) − η\*(0, 0)].

## Rules and cells

Rules: 1of2, 1of3, 1of4, 2of4, (2,1,1) q2, (2,1,1,1) q2. Per rule, cell index k (the order below fixes the window offset):
k = 0 control (0, 0); 1–4 grid (p, q) = (0.05, 0.10), (0.05, 0.30), (0.10, 0.10), (0.10, 0.30); 5–6 p only (0.05, 0), (0.10, 0); 7–8 q only (0, 0.10), (0, 0.30); then k = 9, 10:
for each q ∈ {0.10, 0.30} whose q-only shift is resolvable (≥ 2e-5; skipped for 1of4, 2of4, (2,1,1,1) q2 at q = 0.10), either the **cancelling p\*(q)**, defined as the p in (0, 0.49] where η\*(p, q) = η\*(0, 0)
(solved by bisection, rounded to 6 decimals; scan at p = 0.01 steps shows exactly one sign change), or, where there is none (η\*(p, q) > η\*(0, 0) for every p ≤ 0.49, zero sign changes in the scan), the cell (p, q) = (0.45, q) to test that it stays one-sided.
63 cells in all.

## Predicted onsets, all 63 cells (formula, 9 decimals)

Columns: rule, k, p, q, kind, offset index u, predicted η\*.

| rule | k | p | q | kind | u | predicted η\* |
|---|---:|---:|---:|---|---:|---:|
| 1of2 | 0 | 0 | 0 | control | 0 | 0.409062235 |
| 1of2 | 1 | 0.05 | 0.1 | grid | 5 | 0.409374596 |
| 1of2 | 2 | 0.05 | 0.3 | grid | 10 | 0.422053866 |
| 1of2 | 3 | 0.1 | 0.1 | grid | 4 | 0.408896968 |
| 1of2 | 4 | 0.1 | 0.3 | grid | 9 | 0.421651368 |
| 1of2 | 5 | 0.05 | 0 | p only | 3 | 0.408487207 |
| 1of2 | 6 | 0.1 | 0 | p only | 8 | 0.408004795 |
| 1of2 | 7 | 0 | 0.1 | q only | 2 | 0.409944031 |
| 1of2 | 8 | 0 | 0.3 | q only | 7 | 0.422535285 |
| 1of2 | 9 | 0.081679 | 0.1 | cancel p* | 1 | 0.409062231 |
| 1of2 | 10 | 0.45 | 0.3 | no cancel | 6 | 0.420351034 |
| 1of3 | 0 | 0 | 0 | control | 7 | 0.357989281 |
| 1of3 | 1 | 0.05 | 0.1 | grid | 1 | 0.355091831 |
| 1of3 | 2 | 0.05 | 0.3 | grid | 6 | 0.362770895 |
| 1of3 | 3 | 0.1 | 0.1 | grid | 0 | 0.352892008 |
| 1of3 | 4 | 0.1 | 0.3 | grid | 5 | 0.360669736 |
| 1of3 | 5 | 0.05 | 0 | p only | 10 | 0.354957954 |
| 1of3 | 6 | 0.1 | 0 | p only | 4 | 0.352756530 |
| 1of3 | 7 | 0 | 0.1 | q only | 9 | 0.358121110 |
| 1of3 | 8 | 0 | 0.3 | q only | 3 | 0.365673603 |
| 1of3 | 9 | 0.001845 | 0.1 | cancel p* | 8 | 0.357989294 |
| 1of3 | 10 | 0.195511 | 0.3 | cancel p* | 2 | 0.357989283 |
| 1of4 | 0 | 0 | 0 | control | 3 | 0.320830270 |
| 1of4 | 1 | 0.05 | 0.1 | grid | 8 | 0.313186050 |
| 1of4 | 2 | 0.05 | 0.3 | grid | 2 | 0.316753749 |
| 1of4 | 3 | 0.1 | 0.1 | grid | 7 | 0.308643635 |
| 1of4 | 4 | 0.1 | 0.3 | grid | 1 | 0.312261805 |
| 1of4 | 5 | 0.05 | 0 | p only | 6 | 0.313170004 |
| 1of4 | 6 | 0.1 | 0 | p only | 0 | 0.308627374 |
| 1of4 | 7 | 0 | 0.1 | q only | 5 | 0.320846019 |
| 1of4 | 8 | 0 | 0.3 | q only | 10 | 0.324343810 |
| 1of4 | 9 | 0.019387 | 0.3 | cancel p* | 4 | 0.320830275 |
| 2of4 | 0 | 0 | 0 | control | 10 | 0.451808471 |
| 2of4 | 1 | 0.05 | 0.1 | grid | 4 | 0.451660836 |
| 2of4 | 2 | 0.05 | 0.3 | grid | 9 | 0.452994564 |
| 2of4 | 3 | 0.1 | 0.1 | grid | 3 | 0.451527804 |
| 2of4 | 4 | 0.1 | 0.3 | grid | 8 | 0.452865583 |
| 2of4 | 5 | 0.05 | 0 | p only | 2 | 0.451654807 |
| 2of4 | 6 | 0.1 | 0 | p only | 7 | 0.451521757 |
| 2of4 | 7 | 0 | 0.1 | q only | 1 | 0.451814480 |
| 2of4 | 8 | 0 | 0.3 | q only | 6 | 0.453143571 |
| 2of4 | 9 | 0.45 | 0.3 | no cancel | 0 | 0.452419925 |
| (2,1,1) q2 | 0 | 0 | 0 | control | 6 | 0.459929629 |
| (2,1,1) q2 | 1 | 0.05 | 0.1 | grid | 0 | 0.459923086 |
| (2,1,1) q2 | 2 | 0.05 | 0.3 | grid | 5 | 0.462552727 |
| (2,1,1) q2 | 3 | 0.1 | 0.1 | grid | 10 | 0.459876549 |
| (2,1,1) q2 | 4 | 0.1 | 0.3 | grid | 4 | 0.462509742 |
| (2,1,1) q2 | 5 | 0.05 | 0 | p only | 9 | 0.459876832 |
| (2,1,1) q2 | 6 | 0.1 | 0 | p only | 3 | 0.459830235 |
| (2,1,1) q2 | 7 | 0 | 0.1 | q only | 8 | 0.459975815 |
| (2,1,1) q2 | 8 | 0 | 0.3 | q only | 2 | 0.462601447 |
| (2,1,1) q2 | 9 | 0.043456 | 0.1 | cancel p* | 7 | 0.459929629 |
| (2,1,1) q2 | 10 | 0.45 | 0.3 | no cancel | 1 | 0.462355226 |
| (2,1,1,1) q2 | 0 | 0 | 0 | control | 2 | 0.426717458 |
| (2,1,1,1) q2 | 1 | 0.05 | 0.1 | grid | 7 | 0.426257818 |
| (2,1,1,1) q2 | 2 | 0.05 | 0.3 | grid | 1 | 0.428230265 |
| (2,1,1,1) q2 | 3 | 0.1 | 0.1 | grid | 6 | 0.425864714 |
| (2,1,1,1) q2 | 4 | 0.1 | 0.3 | grid | 0 | 0.427848237 |
| (2,1,1,1) q2 | 5 | 0.05 | 0 | p only | 5 | 0.426248906 |
| (2,1,1,1) q2 | 6 | 0.1 | 0 | p only | 10 | 0.425855753 |
| (2,1,1,1) q2 | 7 | 0 | 0.1 | q only | 4 | 0.426726313 |
| (2,1,1,1) q2 | 8 | 0 | 0.3 | q only | 9 | 0.428685806 |
| (2,1,1,1) q2 | 9 | 0.366054 | 0.3 | cancel p* | 3 | 0.426717458 |

### Grid: joint shift vs additive null (formula)

| rule | p | q | η\*(p, q) | joint shift | additive shift | joint − additive |
|---|---:|---:|---:|---:|---:|---:|
| 1of2 | 0.05 | 0.1 | 0.409374596 | +3.124e-04 | +3.068e-04 | +5.59e-06 |
| 1of2 | 0.05 | 0.3 | 0.422053866 | +1.299e-02 | +1.290e-02 | +9.36e-05 |
| 1of2 | 0.1 | 0.1 | 0.408896968 | -1.653e-04 | -1.756e-04 | +1.04e-05 |
| 1of2 | 0.1 | 0.3 | 0.421651368 | +1.259e-02 | +1.242e-02 | +1.74e-04 |
| 1of3 | 0.05 | 0.1 | 0.355091831 | -2.897e-03 | -2.899e-03 | +2.05e-06 |
| 1of3 | 0.05 | 0.3 | 0.362770895 | +4.782e-03 | +4.653e-03 | +1.29e-04 |
| 1of3 | 0.1 | 0.1 | 0.352892008 | -5.097e-03 | -5.101e-03 | +3.65e-06 |
| 1of3 | 0.1 | 0.3 | 0.360669736 | +2.680e-03 | +2.452e-03 | +2.29e-04 |
| 1of4 | 0.05 | 0.1 | 0.313186050 | -7.644e-03 | -7.645e-03 | +2.97e-07 |
| 1of4 | 0.05 | 0.3 | 0.316753749 | -4.077e-03 | -4.147e-03 | +7.02e-05 |
| 1of4 | 0.1 | 0.1 | 0.308643635 | -1.219e-02 | -1.219e-02 | +5.13e-07 |
| 1of4 | 0.1 | 0.3 | 0.312261805 | -8.568e-03 | -8.689e-03 | +1.21e-04 |
| 2of4 | 0.05 | 0.1 | 0.451660836 | -1.476e-04 | -1.477e-04 | +2.06e-08 |
| 2of4 | 0.05 | 0.3 | 0.452994564 | +1.186e-03 | +1.181e-03 | +4.66e-06 |
| 2of4 | 0.1 | 0.1 | 0.451527804 | -2.807e-04 | -2.807e-04 | +3.86e-08 |
| 2of4 | 0.1 | 0.3 | 0.452865583 | +1.057e-03 | +1.048e-03 | +8.73e-06 |
| (2,1,1) q2 | 0.05 | 0.1 | 0.459923086 | -6.543e-06 | -6.612e-06 | +6.82e-08 |
| (2,1,1) q2 | 0.05 | 0.3 | 0.462552727 | +2.623e-03 | +2.619e-03 | +4.08e-06 |
| (2,1,1) q2 | 0.1 | 0.1 | 0.459876549 | -5.308e-05 | -5.321e-05 | +1.29e-07 |
| (2,1,1) q2 | 0.1 | 0.3 | 0.462509742 | +2.580e-03 | +2.572e-03 | +7.69e-06 |
| (2,1,1,1) q2 | 0.05 | 0.1 | 0.426257818 | -4.596e-04 | -4.597e-04 | +5.74e-08 |
| (2,1,1,1) q2 | 0.05 | 0.3 | 0.428230265 | +1.513e-03 | +1.500e-03 | +1.30e-05 |
| (2,1,1,1) q2 | 0.1 | 0.1 | 0.425864714 | -8.527e-04 | -8.528e-04 | +1.07e-07 |
| (2,1,1,1) q2 | 0.1 | 0.3 | 0.427848237 | +1.131e-03 | +1.107e-03 | +2.41e-05 |

23 of 24 grid cells have |joint shift| ≥ 2e-5 (all except (2,1,1) q2 at p = 0.05, q = 0.10: −6.5e-6); 7 have |joint − additive| ≥ 2e-5: 1of2, 1of3, 1of4 at q = 0.30 (both p), and (2,1,1,1) q2 at p = 0.10, q = 0.30.

### Cancellation (formula)

Where the p-driven earlier shift exactly offsets the q-driven later shift, η\*(p\*, q) = η\*(0, 0): **p\*(0.10) = 0.081679 (1of2), 0.001845 (1of3), 0.043456 ((2,1,1) q2); p\*(0.30) = 0.195511 (1of3), 0.019387 (1of4), 0.366054 ((2,1,1,1) q2).**
**No cancellation for p ≤ 0.49:** 1of2, 2of4, (2,1,1) q2 at q = 0.30 (predicted shift at p = 0.45: +1.13e-2, +6.1e-4, +2.4e-3). Not tested (q-only shift under 2e-5): 1of4, 2of4, (2,1,1,1) q2 at q = 0.10.
Cancellation exists only where the q-only later shift is smaller than the largest p-only earlier shift (p-only shift saturates as p → ½: for 1of2 about −1.7e-3, far below q = 0.30's +1.35e-2).

## Protocol

For each cell: window [η\*(p, q) − a, η\*(p, q) + b], a = 0.0103 + 0.00137·u, b = 0.0069 + 0.00113·u, u = (7·r + 5·k) mod 11 (r the rule index 0…5 in the order above, k the cell index above; values in the table).
The code checks that every prediction is at least 1e-7 from every depth-12 bisection grid point of its window (formula check before this commit: smallest distance 3.3e-7). Evaluate exact Φ(0…0) at both ends; if Φ(lower) ≥ −1e-9 and Φ(upper) < −1e-9,
bisect to width ≤ 1e-5 (Φ < −1e-9 counts as negative); otherwise widen by 0.01 per side, at most 5 times, and record it. Bracket = (lo, hi]. At most 2 workers, every value cached.

## Hypotheses

- **H1.** The predicted η\*(p, q) lies inside the PyPhi bracket in all 24 grid cells.
- **H2.** Controls: the 6 (0, 0) cells contain #1476's η\*; the tpm is `input_tpm` at p = q = 0; and in the composed tpm the hub column does not depend on q and the voter columns do not depend on p (checked by building tpms at (p, q) ∈ {(0.1, 0), (0, 0.3), (0.1, 0.3)} for every rule).
- **H3.** The additive null is wrong where it is resolvable: in the 7 cells with |joint − additive| ≥ 2e-5, the additive prediction lies outside the bracket.
- **H4.** Shifts have the predicted side: in the 23 grid cells with |joint shift| ≥ 2e-5, the bracket lies entirely on the predicted side of the same rule's (0, 0) bracket (above for later, below for earlier).
- **H5.** p-only and q-only cells (24: 12 + 12) have the predicted η\* inside the bracket (replicating #1484 and #1488 with varying windows).
- **H6.** Cancellation: at each of the 6 p\*(q) cells the bracket contains η\*(0, 0) (the formula's value at the (0, 0) control, to 1e-7).
- **H7.** No cancellation: at the 3 (0.45, 0.30) cells the predicted η\* is inside the bracket and the bracket lies entirely above the same rule's (0, 0) bracket.
- **H8.** The specified effect state is 0…0 at the lower end and 10…0 at the upper end in all 63 cells.
- **H9.** At the upper end, in all 63 cells: Φ < −1e-9, Φ equals the effect φ, and Φ equals (1 − q)^n·P1·log2(P1/F) to within 1e-6.
- **H10.** The partition at the upper end equals the (0, 0) partition string of the same rule in all 63 cells (weakest cut unchanged).
- **H11.** The cause φ at the upper end is > 1e-9 in all 63 cells.

## Prediction

All of H1–H11 predicted true. Riskiest: H8–H11 at large p (p\* = 0.366 and p = 0.45, where P1 is close to F and the effect-state margin is thin) and H3/H4, which need the formula to separate shifts of order 2e-5 inside a 1e-5 bracket.
