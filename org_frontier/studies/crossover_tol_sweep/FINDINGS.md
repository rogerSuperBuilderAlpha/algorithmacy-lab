# crossover_tol_sweep — findings

Exact IIT 4.0, PyPhi pin `b78d0e342` (`1.2.1.dev1470+gb78d0e342`, built with a **stub `graphillion` module**; the `SET_UNI/BI` partitions and every quantity used here do not call it).
Hypotheses committed first (`57d184d0`, before any code ran on these pairs); not amended. Full-run output: `results/run_output.txt`, `results/results.json`. --jobs 2, no other run of this study at the same time; the CI output (`--quick`) has no timings.

**Short answer.** Widening the cancel rule's cutoff repairs more crossovers and **harms none**: on the 502 new-value crossovers the [5/5] is within 0.002 at 481 (plain, τ = 0), 495 (τ = 1e-5), 495 (1e-4), 497 (3e-4) and 498 (1e-3) with harm 0 at every τ; the [4/4] goes 468, 476, 476, 478, 478, harm 0. On all 4466 crossovers (seen values included) harm is 0 at every τ for both Padés. Of the 9 hypotheses, **7 are supported (H1, H2, H3, H6, H7, H8, H9) and 2 are refuted (H4, H5)**: even τ = 1e-3 harms nothing (no upper limit found), and the [5/5] with τ = 1e-4 reaches 98.61% of the new crossovers, below the 99% bar (τ = 3e-4 reaches 99.00%).

## Test set

- **Pairs:** the S55 pairs (5 vs 5 voters, monotone, f > ½, no dummy voter, 39802 in the list) with list index ≡ 2 or 3 (mod 4): **19900 pairs**, both hubs, dissenter at 0, η from 0.495 to 0.20. 360 (pair, hub) rows have G_B = G_A to rounding error (rule from #1546) and are not scored. **4466 crossovers** (855 below 0.25).
- **New (hub, η_c) values:** a crossover is new if its (hub, η_c to 4 digits) is in neither #1546's nor #1551's values (1417 in `seen_1546_1551.json`). **502 crossovers are new (317 distinct values; 100 below 0.25; η_c from 0.2001 to 0.4742); 3964 are seen.** Harm and repair are scored on the 502 only; the 3964 are shown as a descriptive line.
- **N** = the 502 new crossovers. The [4/4] and the [5/5] had a root at all of them.

## Results (harm(τ): plain hit and τ miss; repair(τ): plain miss and τ hit)

| | plain | τ 1e-5 | τ 1e-4 | τ 3e-4 | τ 1e-3 |
|---|---|---|---|---|---|
| [5/5] hits on N (502) | 481 | 495 | 495 | 497 | 498 |
| [5/5] harm / repair on N | | 0 / 14 | 0 / 14 | 0 / 16 | 0 / 17 |
| [4/4] hits on N | 468 | 476 | 476 | 478 | 478 |
| [4/4] harm / repair on N | | 0 / 8 | 0 / 8 | 0 / 10 | 0 / 10 |
| [5/5] hits on all 4466 | 4359 | 4427 | 4432 | 4434 | 4435 |
| [4/4] hits on all 4466 | 4082 | 4158 | 4177 | 4180 | 4180 |

- **H1 SUPPORTED.** [5/5] hits on N: 495, 495, 497 for τ = 1e-5, 1e-4, 3e-4 (non-decreasing; plain 481).
- **H2 SUPPORTED.** [5/5] harm on N is 0, 0, 0 at τ = 1e-5, 1e-4, 3e-4. **Power is small:** only 27 of the 502 new crossovers have a [5/5] zero–pole pair within 1e-3 (the cancel rule changes nothing at the others).
- **H3 SUPPORTED.** [4/4] harm on N is 0, 0, 0. 20 new crossovers have a [4/4] zero–pole pair within 1e-3.
- **H4 REFUTED.** harm(1e-3) is 0 for both Padés on N (and on all 4466). The upper limit of the cutoff is above 1e-3 or does not exist for these pairs; I did not test larger values.
- **H5 REFUTED.** [5/5] hits 495 of 502 (98.61%) at τ = 1e-4 and 497 (99.00%) at τ = 3e-4; the bar was 99% at both.
- **H6 SUPPORTED.** [5/5] repair is 16 at 3e-4 against 14 at 1e-4: two rows with a zero–pole gap of 1.4e-4 and 1.9e-4 (η_c 0.2269 and 0.2511). At 1e-3 one more row (gap 7.6e-4, η_c 0.2701) is repaired.
- **H7 SUPPORTED.** log-[2/2] within 0.002 at 502 of 502 (largest error 0.000180).
- **H8 SUPPORTED (PyPhi).** At 8 of 8 roots (2 crossovers of N, η_c 0.22–0.30; η = round(η^{R22}, 2) ∓ 0.01) the weakest cut is branch A just below e* and out({1}) just above, both at e*; per-partition φ as derived (max abs error 8.9e-15, 189,504 partitions); e* equals ε_∞(G) within 1e-4; sign(e*_B − e*_A) = −sign(G_B − G_A) and it flips across the predicted crossover at 2 of 2 pairs.
- **H9 SUPPORTED (descriptive).** `sia` equals the list-order scan that stops at the first non-positive partition at 24 of 24 points; it equals the true minimum at **8 of 24**; sia − true minimum ranges over [+0.000000, +0.005098]. Not studied.
- **C1–C5 PASS.**

## Descriptive

- **Zero–pole gaps** in (0, 1e-5], (1e-5, 1e-4], (1e-4, 3e-4], (3e-4, 1e-3]: [4/4] all crossovers [106, 32, 45, 37], new [10, 1, 6, 3]; [5/5] all [107, 18, 13, 14], new [19, 0, 4, 4]. Most of the repair comes from gaps under 1e-5 (the cutoff 1e-5 alone repairs 14 of the 17 [5/5] repairs on N).
- **What remains.** At τ = 1e-3 the [5/5] misses 4 rows of N: 2 function pairs (hub 0, η_c 0.2171, [5/5] 0.2107; hub 1, η_c 0.2001, [5/5] 0.2347), each twice (same functions under other labels). None has a zero–pole pair within 1e-3, so no cutoff can fix them. On all 4466 crossovers the [5/5] misses 31 at τ = 1e-3 (107 plain) and the [4/4] 286 (384 plain).
- Seen values include the data the 1e-4 cutoff was fitted to (#1541, #1546); only N is a clean test.

## Disclosures and deviations

- **Deviation 1.** The first quick run stopped at control C5: the check that τ = 1e-4 equals the plain prediction without a zero–pole pair compared both Padés wherever the [4/4] had no pair (too strict as coded). I changed it to compare each Padé only where that Padé has no pair within 1e-3, before any other run. No hypothesis or number was changed.
- The quick subset (249 pairs, 5 new crossovers) prints H1 S, H2 S, H3 N, H4 R, H5 S, H6 R, H7–H9 S; the full run H4 and H5 refuted. CI pins the quick output.
- I wrote #1518 … #1551 (all unmerged, not edited here); the code is a copy of #1551's modules with the module path renamed and a new study.py. I knew #1546's and #1551's results when choosing the cutoffs, and that 3e-4 would drop the zero–pole pair of the one #1551 harm (a seen value, not scored). A smoke test in #1551's study (20 rows of index ≡ 2 pairs, condition numbers only) touched some of these pairs.
- The sets are monotone 5-voter rules, dissenter at 0, η in [0.20, 0.495]; the new crossovers share function pairs under other labels (502 rows, 317 distinct values). Six voters, dummy tables, f ≤ ½ slopes, the sign change at agreeing states, the hub's next output and voter-set tables are not touched. `sia` is reported next to the true minimum, not studied. PyPhi was built with a stub `graphillion`.
