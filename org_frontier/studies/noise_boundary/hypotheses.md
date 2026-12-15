# noise_boundary — pre-registered hypotheses

Written and committed before any code or PyPhi run for this study. Predicted values come from the #1492 formula (no PyPhi), computed with scratch scripts outside the repo that `study.py` reproduces and checks against the tables here. State 0…0 only (the other-states onset study runs separately).

## Question

#1492: the onset η* of the whole system at state 0…0 follows P1 and F (hub output noise p, #1484) and c(q, n) (voter-copy noise q, #1488). Push p to 0.45–0.499 and q to 0.40–0.49 together: where does the onset disappear, and where does the effect state or the cut change? And does the cancellation p*(q) also exist at q = 0.20 for 1of4, 2of4 and (2,1,1,1) q2?

## Model (as in #1492)

`dummy_party_noise.run.noisy_tpm(w, quota, η, q)` (input noise η, voter columns flipped with q), then S's column flipped with p. The onset η*(p, q) is the first η in (0, ½) with ii(1) > ii(0), where
ii(1) = (1 − q)^n·P1·[log2(P1/F) + c(q, n)], ii(0) = (1 − q)^n·(1 − P1)·[log2((1 − P1)/(1 − F)) + c(q, n)], P1 = p1(1 − p) + (1 − p1)p, F = f(1 − p) + (1 − f)p, c(q, n) = log2(2/(1 + (q/(1 − q))^n)).
"Onset" means the specified effect state switches from 0…0 to 10…0 and Φ(0…0) goes negative; "disappears" means no such η in (0, ½).

## Derivation (pre-registered)

Let gap(η) = ii(1) − ii(0) (the common factor (1 − q)^n drops out of its sign).

1. **No interior boundary.** For all six rules, f > ½. At η → 0, P1 → p and the formula gives gap < 0 for every p, q < ½ (checked at η = 1e-6 on all 90 cells below: gap < 0). At η = ½, p1 = f so P1 = F and
   gap(½) = c·(2F − 1) = c·(2f − 1)(1 − 2p) > 0 for p, q < ½. By continuity gap changes sign in (0, ½) for every (p, q) in [0, ½)²: **the onset exists everywhere strictly inside the square; it cannot disappear at p, q < ½ however close to ½.**
2. **The boundary is the two edges.** At p = ½: P1 = F = ½, gap ≡ 0, and S's column is constant ½ (S reads nothing), so a cut that severs the voters → S connections changes nothing: Φ = 0. At q = ½: c = 0, every voter column is constant ½, so the cut that severs S → voters changes nothing: Φ = 0.
   **Prediction: at p = 0.5 exactly (any η) and at q = 0.5 exactly (any η), |Φ(0…0)| < 1e-9, so there is no sign change at all.**
3. **p → ½ (q fixed): the onset stays finite.** gap and Φ both scale with (1 − 2p) (P1 − F = (p1 − f)(1 − 2p), 2F − 1 = (2f − 1)(1 − 2p)), so the root has a finite limit η*(½⁻, q) while |Φ| at the onset shrinks like (1 − 2p). Limits are in the table below.
4. **q → ½ (p fixed): the onset runs to ½ linearly, with a slope that does not depend on p.** With ε = ½ − q, c ≈ 2nε/ln 2 and, near η = ½ (a = p1 = f + s), the log terms give gap ∝ 2s/ln 2 + c(2f − 1) (times 1 − 2p, which cancels). So s = p1 − f = −nε(2f − 1), and
   **(½ − η*)/(½ − q) → K = n(2f − 1)/p1′(½)**, p1′(½) = 2^(2 − n)·Σₓ t(x)(|x| − n/2). K = **1 (1of2), 3 (1of3), 7 (1of4), 1 (2of4), 0.6 ((2,1,1) q2), 1.6 ((2,1,1,1) q2)**; for 1-of-n rules K = 2^(n − 1) − 1.
5. **Effect state.** Checked with the formula over all 2^(n + 1) next states at η* ± 0.001 in all 90 cells: the argmax is 0…0 below and 10…0 above in every cell (no state change anywhere in the square).
6. **Φ just above the onset** = (1 − q)^n·P1·log2(P1/F) (as #1492). Smallest predicted |Φ| at the bracket upper ends is about 2.6e-6 (p = 0.499, q = 0.49), far above the 1e-9 tolerance.
7. **Cut.** I have no formula-level derivation of the weakest cut under p, q ≥ 0.4; the claim that it stays the S-against-all-voters bipartition is an empirical hypothesis (H7), not derived.
8. **Cancellation at q = 0.20:** p*(0.20) solves η*(p*, 0.20) = η*(0, 0), by bisection over p ≤ 0.49 rounded to 6 decimals: **1of3 0.022889, 1of4 0.001959, 2of4 0.050326, (2,1,1,1) q2 0.023217**. **No cancellation** for 1of2 and (2,1,1) q2 (η*(p, 0.20) > η*(0, 0) for every p ≤ 0.49: scans at p steps of 0.01 show 0 sign changes; the four cancelling rules show exactly 1). The q-only shifts at q = 0.20 are all ≥ 2e-5 (4.5e-3, 1.5e-3, 4.0e-4, 1.5e-4, 5.3e-4, 2.3e-4).

## Rules and cells

Rules: 1of2, 1of3, 1of4, 2of4, (2,1,1) q2, (2,1,1,1) q2. Per rule, cell index k:
k = 0 control (0, 0); k = 1 q only (0, 0.20); k = 2–13 grid p ∈ {0.45, 0.47, 0.49, 0.499} × q ∈ {0.40, 0.45, 0.49} (p varies slowest); k = 14 the cancelling (p*, 0.20) or, for 1of2 and (2,1,1) q2, the no-cancel test (0.45, 0.20). 90 cells.
Edge probes (no bracketing): Φ(0…0) at p = 0.5, q = 0.20 and at q = 0.5, p = 0.10, at η ∈ {0.1, 0.3, 0.45}, for the six rules: 36 values.

## Predicted onsets, all 90 cells (formula, 9 decimals)

Columns: rule, k, p, q, kind, offset index u, predicted η*.

| rule | k | p | q | kind | u | predicted η* |
|---|---:|---:|---:|---|---:|---:|
| 1of2 | 0 | 0 | 0 | control | 0 | 0.409062235 |
| 1of2 | 1 | 0 | 0.2 | q only | 5 | 0.413558424 |
| 1of2 | 2 | 0.45 | 0.4 | grid | 10 | 0.441996583 |
| 1of2 | 3 | 0.45 | 0.45 | grid | 4 | 0.463110875 |
| 1of2 | 4 | 0.45 | 0.49 | grid | 9 | 0.490656165 |
| 1of2 | 5 | 0.47 | 0.4 | grid | 3 | 0.441989082 |
| 1of2 | 6 | 0.47 | 0.45 | grid | 8 | 0.463107360 |
| 1of2 | 7 | 0.47 | 0.49 | grid | 2 | 0.490655899 |
| 1of2 | 8 | 0.49 | 0.4 | grid | 7 | 0.441985338 |
| 1of2 | 9 | 0.49 | 0.45 | grid | 1 | 0.463105606 |
| 1of2 | 10 | 0.49 | 0.49 | grid | 6 | 0.490655766 |
| 1of2 | 11 | 0.499 | 0.4 | grid | 0 | 0.441984875 |
| 1of2 | 12 | 0.499 | 0.45 | grid | 5 | 0.463105389 |
| 1of2 | 13 | 0.499 | 0.49 | grid | 10 | 0.490655749 |
| 1of2 | 14 | 0.45 | 0.2 | no cancel | 4 | 0.411070719 |
| 1of3 | 0 | 0 | 0 | control | 7 | 0.357989281 |
| 1of3 | 1 | 0 | 0.2 | q only | 1 | 0.359495038 |
| 1of3 | 2 | 0.45 | 0.4 | grid | 6 | 0.379966544 |
| 1of3 | 3 | 0.45 | 0.45 | grid | 0 | 0.413748994 |
| 1of3 | 4 | 0.45 | 0.49 | grid | 5 | 0.473888010 |
| 1of3 | 5 | 0.47 | 0.4 | grid | 10 | 0.379932795 |
| 1of3 | 6 | 0.47 | 0.45 | grid | 4 | 0.413728660 |
| 1of3 | 7 | 0.47 | 0.49 | grid | 9 | 0.473885713 |
| 1of3 | 8 | 0.49 | 0.4 | grid | 3 | 0.379915981 |
| 1of3 | 9 | 0.49 | 0.45 | grid | 8 | 0.413718534 |
| 1of3 | 10 | 0.49 | 0.49 | grid | 2 | 0.473884569 |
| 1of3 | 11 | 0.499 | 0.4 | grid | 7 | 0.379913903 |
| 1of3 | 12 | 0.499 | 0.45 | grid | 1 | 0.413717283 |
| 1of3 | 13 | 0.499 | 0.49 | grid | 6 | 0.473884428 |
| 1of3 | 14 | 0.022889 | 0.2 | cancel p* | 0 | 0.357989281 |
| 1of4 | 0 | 0 | 0 | control | 3 | 0.320830270 |
| 1of4 | 1 | 0 | 0.2 | q only | 8 | 0.321234248 |
| 1of4 | 2 | 0.45 | 0.4 | grid | 2 | 0.322486050 |
| 1of4 | 3 | 0.45 | 0.45 | grid | 7 | 0.358631364 |
| 1of4 | 4 | 0.45 | 0.49 | grid | 1 | 0.446731687 |
| 1of4 | 5 | 0.47 | 0.4 | grid | 6 | 0.322427622 |
| 1of4 | 6 | 0.47 | 0.45 | grid | 0 | 0.358589047 |
| 1of4 | 7 | 0.47 | 0.49 | grid | 5 | 0.446724320 |
| 1of4 | 8 | 0.49 | 0.4 | grid | 10 | 0.322398546 |
| 1of4 | 9 | 0.49 | 0.45 | grid | 4 | 0.358567999 |
| 1of4 | 10 | 0.49 | 0.49 | grid | 9 | 0.446720660 |
| 1of4 | 11 | 0.499 | 0.4 | grid | 3 | 0.322394954 |
| 1of4 | 12 | 0.499 | 0.45 | grid | 8 | 0.358565399 |
| 1of4 | 13 | 0.499 | 0.49 | grid | 2 | 0.446720208 |
| 1of4 | 14 | 0.001959 | 0.2 | cancel p* | 7 | 0.320830246 |
| 2of4 | 0 | 0 | 0 | control | 10 | 0.451808471 |
| 2of4 | 1 | 0 | 0.2 | q only | 4 | 0.451962535 |
| 2of4 | 2 | 0.45 | 0.4 | grid | 9 | 0.459198181 |
| 2of4 | 3 | 0.45 | 0.45 | grid | 3 | 0.470338111 |
| 2of4 | 4 | 0.45 | 0.49 | grid | 8 | 0.491160873 |
| 2of4 | 5 | 0.47 | 0.4 | grid | 2 | 0.459194649 |
| 2of4 | 6 | 0.47 | 0.45 | grid | 7 | 0.470335903 |
| 2of4 | 7 | 0.47 | 0.49 | grid | 1 | 0.491160617 |
| 2of4 | 8 | 0.49 | 0.4 | grid | 6 | 0.459192885 |
| 2of4 | 9 | 0.49 | 0.45 | grid | 0 | 0.470334801 |
| 2of4 | 10 | 0.49 | 0.49 | grid | 5 | 0.491160490 |
| 2of4 | 11 | 0.499 | 0.4 | grid | 10 | 0.459192667 |
| 2of4 | 12 | 0.499 | 0.45 | grid | 4 | 0.470334664 |
| 2of4 | 13 | 0.499 | 0.49 | grid | 9 | 0.491160474 |
| 2of4 | 14 | 0.050326 | 0.2 | cancel p* | 3 | 0.451808471 |
| (2,1,1) q2 | 0 | 0 | 0 | control | 6 | 0.459929629 |
| (2,1,1) q2 | 1 | 0 | 0.2 | q only | 0 | 0.460456452 |
| (2,1,1) q2 | 2 | 0.45 | 0.4 | grid | 5 | 0.470090924 |
| (2,1,1) q2 | 3 | 0.45 | 0.45 | grid | 10 | 0.479752585 |
| (2,1,1) q2 | 4 | 0.45 | 0.49 | grid | 4 | 0.494511332 |
| (2,1,1) q2 | 5 | 0.47 | 0.4 | grid | 9 | 0.470089800 |
| (2,1,1) q2 | 6 | 0.47 | 0.45 | grid | 3 | 0.479751976 |
| (2,1,1) q2 | 7 | 0.47 | 0.49 | grid | 8 | 0.494511276 |
| (2,1,1) q2 | 8 | 0.49 | 0.4 | grid | 2 | 0.470089239 |
| (2,1,1) q2 | 9 | 0.49 | 0.45 | grid | 7 | 0.479751672 |
| (2,1,1) q2 | 10 | 0.49 | 0.49 | grid | 1 | 0.494511248 |
| (2,1,1) q2 | 11 | 0.499 | 0.4 | grid | 6 | 0.470089169 |
| (2,1,1) q2 | 12 | 0.499 | 0.45 | grid | 0 | 0.479751634 |
| (2,1,1) q2 | 13 | 0.499 | 0.49 | grid | 5 | 0.494511245 |
| (2,1,1) q2 | 14 | 0.45 | 0.2 | no cancel | 10 | 0.460193433 |
| (2,1,1,1) q2 | 0 | 0 | 0 | control | 2 | 0.426717458 |
| (2,1,1,1) q2 | 1 | 0 | 0.2 | q only | 7 | 0.426944507 |
| (2,1,1,1) q2 | 2 | 0.45 | 0.4 | grid | 1 | 0.436782646 |
| (2,1,1,1) q2 | 3 | 0.45 | 0.45 | grid | 6 | 0.453683367 |
| (2,1,1,1) q2 | 4 | 0.45 | 0.49 | grid | 0 | 0.485968379 |
| (2,1,1,1) q2 | 5 | 0.47 | 0.4 | grid | 5 | 0.436773173 |
| (2,1,1,1) q2 | 6 | 0.47 | 0.45 | grid | 10 | 0.453677365 |
| (2,1,1,1) q2 | 7 | 0.47 | 0.49 | grid | 4 | 0.485967662 |
| (2,1,1,1) q2 | 8 | 0.49 | 0.4 | grid | 9 | 0.436768444 |
| (2,1,1,1) q2 | 9 | 0.49 | 0.45 | grid | 3 | 0.453674369 |
| (2,1,1,1) q2 | 10 | 0.49 | 0.49 | grid | 8 | 0.485967305 |
| (2,1,1,1) q2 | 11 | 0.499 | 0.4 | grid | 2 | 0.436767859 |
| (2,1,1,1) q2 | 12 | 0.499 | 0.45 | grid | 7 | 0.453673998 |
| (2,1,1,1) q2 | 13 | 0.499 | 0.49 | grid | 1 | 0.485967261 |
| (2,1,1,1) q2 | 14 | 0.023217 | 0.2 | cancel p* | 6 | 0.426717462 |

Predicted spread of η* across p ∈ {0.45, 0.47, 0.49, 0.499} at each q (max − min):

| rule | q | spread |
|---|---:|---:|
| 1of2 | 0.4 | 1.17e-05 |
| 1of2 | 0.45 | 5.49e-06 |
| 1of2 | 0.49 | 4.16e-07 |
| 1of3 | 0.4 | 5.26e-05 |
| 1of3 | 0.45 | 3.17e-05 |
| 1of3 | 0.49 | 3.58e-06 |
| 1of4 | 0.4 | 9.11e-05 |
| 1of4 | 0.45 | 6.60e-05 |
| 1of4 | 0.49 | 1.15e-05 |
| 2of4 | 0.4 | 5.51e-06 |
| 2of4 | 0.45 | 3.45e-06 |
| 2of4 | 0.49 | 3.99e-07 |
| (2,1,1) q2 | 0.4 | 1.76e-06 |
| (2,1,1) q2 | 0.45 | 9.51e-07 |
| (2,1,1) q2 | 0.49 | 8.70e-08 |
| (2,1,1,1) q2 | 0.4 | 1.48e-05 |
| (2,1,1,1) q2 | 0.45 | 9.37e-06 |
| (2,1,1,1) q2 | 0.49 | 1.12e-06 |

## Protocol

For each cell: window [η* − a, min(η* + b, 0.4999)], a = 0.0103 + 0.00137·u, b = 0.0069 + 0.00113·u, u = (7·r + 5·k) mod 11 (r the rule index 0…5 in the order above). The window's upper end is clipped at 0.4999 (cells with η* near ½).
The code checks that every prediction is at least 1e-7 from every depth-12 bisection grid point of its (clipped) window (formula check before this commit: smallest distance 1.8e-7). Evaluate exact Φ(0…0) at both ends; if Φ(lower) ≥ −1e-9 and Φ(upper) < −1e-9, bisect to width ≤ 1e-5
(Φ < −1e-9 counts as negative); otherwise widen the lower end by 0.01 and the upper end by 0.01 (not past 0.4999), at most 5 times, and record it. Bracket = (lo, hi]. At most 2 workers, every value cached.

## Hypotheses

- **H1.** The predicted η*(p, q) is inside the PyPhi bracket in all 72 grid cells.
- **H2.** Controls and replication: the 6 (0, 0) cells and the 6 (0, 0.20) cells have the predicted η* inside the bracket; the p = q = 0 tpm equals `input_tpm`; at p = 0.5 the hub column is constant ½ and at q = 0.5 every voter column is constant ½ in the composed tpm.
- **H3.** The onset keeps running toward ½ with q: for each rule and each of the four p, the bracket at q = 0.45 lies entirely above the bracket at q = 0.40, and the bracket at q = 0.49 entirely above q = 0.45 (48 pairs).
- **H4.** The onset is nearly independent of p: for each of the 18 (rule, q) pairs, the measured spread of bracket midpoints across the four p differs from the predicted spread (table above) by at most 1.5e-5.
- **H5.** The specified effect state is 0…0 at the lower end and 10…0 at the upper end in all 90 cells (no state change anywhere in the square).
- **H6.** At the upper end, in all 90 cells: Φ < −1e-9, Φ equals the effect φ, and Φ equals (1 − q)^n·P1·log2(P1/F) to within 1e-8.
- **H7.** The partition at the upper end equals the (0, 0) partition string of the same rule in all 90 cells (weakest cut unchanged). Empirical, not derived.
- **H8.** The cause φ at the upper end is > 1e-9 in all 90 cells.
- **H9.** (Formula only, no PyPhi.) The slope law: for each rule, (½ − η*(0.45, q))/(½ − q) at q = 0.4999 is within 1% of K (1, 3, 7, 1, 0.6, 1.6).
- **H10.** Edges: |Φ(0…0)| < 1e-9 at all 36 edge values (p = 0.5 and q = 0.5, six rules, three η).
- **H11.** Cancellation at q = 0.20: at the 4 cancelling cells (1of3, 1of4, 2of4, (2,1,1,1) q2) the bracket contains η*(0, 0).
- **H12.** No cancellation at q = 0.20: at the 2 cells (0.45, 0.20) for 1of2 and (2,1,1) q2 the prediction is inside the bracket and the bracket lies entirely above the same rule's (0, 0) bracket.

## Prediction

All of H1–H12 predicted true. Riskiest: H7 and H8 (the cut and the cause side are not derived for p, q ≥ 0.4), H10 at q = 0.5 (specified-state ties among the 2^n voter patterns), H6 at p = 0.499 where Φ is about 1e-5 or smaller, and H3 for (2,1,1) q2 where the onset is within 0.006 of ½ at q = 0.49.
