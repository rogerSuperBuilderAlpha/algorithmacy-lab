# crossover_tol_high — findings

Exact IIT 4.0, PyPhi pin `b78d0e342` (`1.2.1.dev1470+gb78d0e342`, built with a **stub `graphillion` module**; the `SET_UNI/BI` partitions and every quantity used here do not call it).
Hypotheses committed first (`48717e99`, before any code ran on these pairs); not amended. Full-run output: `results/run_output.txt`, `results/results.json`, `results/new_crossovers.csv`, `results/harm_gaps.txt`. --jobs 2, no other run of this study at the same time; the CI output (`--quick`) has no timings.
The sweep below 1e-3 (`crossover_tol_sweep`, branch `study/dec14-cancel-tol-sweep`) is **unpublished (no PR)**; its numbers are quoted from that branch's local run.

**Short answer.** The cancel rule starts to harm between τ = 1e-2 and 3e-2 for the [5/5] and at 1e-1 for the [4/4]. On the 737 crossovers with new (hub, η_c) values, the [5/5] is within 0.002 at 715 with no rule (τ = 0), at 734 for every τ from 1e-3 to 1e-2 (harm 0, repair 19), at 730 at τ = 3e-2 (harm 4) and at 718 at τ = 1e-1 (harm 14, repair 17). The [4/4] goes 694, 712 (1e-3 to 3e-2, harm 0), 698 (1e-1, harm 2, repair 6). A wider cutoff than 1e-3 repairs nothing more on [5/5]. Of the 9 hypotheses, **7 are supported (H1, H2, H4, H6, H7, H8, H9) and 2 are refuted (H3, H5)**.

## Test set

- **Pairs:** the unnested pairs with A on fewer voters than B: 4 vs 5 voters (4579 pairs), 3 vs 5 (765) and 4 vs 4 (324), 5668 in all, both hubs, dissenter at 0, η from 0.495 to 0.20. 48 (pair, hub) rows have G_B = G_A to rounding error and are not scored. **1303 crossovers** (365 below 0.25).
- **New (hub, η_c) values:** a crossover is new if its (hub, η_c to 4 digits) is in none of #1546's, #1551's or the unpublished sweep's values (1734 in `seen_prior.json`). **737 crossovers are new (257 distinct values; 222 below 0.25); 566 are seen.** All 737 are 4-vs-5 pairs. Harm and repair are scored on the 737 only.
- **N** = the 737 new crossovers. Both Padés had a root at all of them.
- **Power.** Only a crossover with a zero–pole pair in reach can be changed by the rule. In N, [5/5] pairs with a gap in (0, 1e-3], (1e-3, 3e-3], (3e-3, 1e-2], (1e-2, 3e-2], (3e-2, 1e-1]: 43, 6, 1, 7, 0; [4/4]: 27, 4, 3, 0, 1 (smallest gap over all pairs of that crossover).

## Results (harm(τ): plain hit and τ miss; repair(τ): plain miss and τ hit)

| | plain | τ 1e-3 | τ 3e-3 | τ 1e-2 | τ 3e-2 | τ 1e-1 |
|---|---|---|---|---|---|---|
| [5/5] hits on N (737) | 715 | 734 | 734 | 734 | 730 | 718 |
| [5/5] harm / repair on N | | 0 / 19 | 0 / 19 | 0 / 19 | 4 / 19 | 14 / 17 |
| [4/4] hits on N | 694 | 712 | 712 | 712 | 712 | 698 |
| [4/4] harm / repair on N | | 0 / 18 | 0 / 18 | 0 / 18 | 0 / 18 | 2 / 6 |
| [5/5] hits on all 1303 | 1267 | 1298 | 1298 | 1298 | 1294 | 1282 |
| [5/5] harm / repair on all | | 0 / 31 | 0 / 31 | 0 / 31 | 4 / 31 | 14 / 29 |
| [4/4] hits on all 1303 | 1224 | 1250 | 1254 | 1250 | 1250 | 1220 |
| [4/4] harm / repair on all | | 0 / 26 | 0 / 30 | 0 / 26 | 0 / 26 | 11 / 7 |

- **H1 SUPPORTED.** harm(1e-3) is 0 for both Padés on N (27 and 43 new crossovers have a [4/4] and a [5/5] zero–pole pair within 1e-3).
- **H2 SUPPORTED.** Harm appears: [5/5] 4 rows at τ = 3e-2 and 14 at 1e-1; [4/4] 2 rows at 1e-1.
- **H3 REFUTED.** [5/5] harm at τ = 1e-2 is 0 (I expected at least 1). The first [5/5] harm is at 3e-2.
- **H4 SUPPORTED.** Harm is non-decreasing in τ for both Padés: [4/4] 0, 0, 0, 0, 2; [5/5] 0, 0, 0, 4, 14.
- **H5 REFUTED.** [5/5] harm at τ = 1e-1 is 14 of 737 (1.90%); the bar was 2%.
- **H6 SUPPORTED.** [5/5] hits are 730 at 3e-2 and 718 at 1e-1, both below the 734 reached at 1e-3, 3e-3 and 1e-2. Even at 1e-1 the [5/5] is above the plain 715.
- **H7 SUPPORTED.** log-[2/2] within 0.002 at 737 of 737 (largest error 0.000826).
- **H8 SUPPORTED (PyPhi).** At 8 of 8 roots (2 crossovers of N, η_c 0.22–0.30; η = round(η^{R22}, 2) ∓ 0.01) the weakest cut is branch A just below e* and out({1}) just above, both at e*; per-partition φ as derived (max abs error 7.1e-15, 107,484 partitions); e* equals ε_∞(G) within 1e-4; sign(e*_B − e*_A) = −sign(G_B − G_A) and it flips across the predicted crossover at 2 of 2 pairs.
- **H9 SUPPORTED (descriptive).** `sia` equals the list-order scan that stops at the first non-positive partition at 24 of 24 points; it equals the true minimum at **0 of 24**; sia − true minimum ranges over [+0.000760, +0.004913]. Not studied.
- **C1–C5 PASS.**

## Why the harm starts where it does (`results/harm_gaps.txt`, descriptive)

A harm happens when the true root has a pole closer than τ. For the harmed crossovers the true numerator root and its nearest real pole are: [5/5] 1.70e-2 (hub 1, η_c 0.2851; harmed at 3e-2 and 1e-1), 4.38e-2 (hub 0, η_c 0.3224) and 4.66e-2 (hub 0, η_c 0.2566); [4/4] 3.20e-2 (η_c 0.3269), 3.31e-2 (η_c 0.3154) and 8.23e-2 (η_c 0.2802). Of these, 0.3224, 0.2851, 0.2566 ([5/5]) and 0.2802 ([4/4]) are values of N; 0.3269 and 0.3154 are seen values. The 14 harmed [5/5] rows of N hold only 3 values because the same pair of functions appears under many labels (0.2566: 8 rows; 0.2851: 4; 0.3224: 2). Each harm leaves no remaining root (prediction: none). The harm lines in `run_output.txt` print the smallest zero–pole gap over all pairs of the crossover, which is not the true root's gap (for example 9.05e-05 at η_c 0.3224, where the true root is 4.38e-2 from its pole).

## Descriptive

- Zero–pole gaps on all 1303 crossovers in (0, 1e-3], (1e-3, 3e-3], (3e-3, 1e-2], (1e-2, 3e-2], (3e-2, 1e-1]: [4/4] 43, 17, 6, 8, 4; [5/5] 69, 8, 9, 10, 1.
- Repairs stop at 1e-3 for [5/5] on N (19 at every τ from 1e-3 to 3e-2): the 3 remaining [5/5] misses have no pair within 1e-2. On all crossovers the [4/4] gains 4 more at τ = 3e-3 (repair 30 against 26), on seen values only.
- Seen values include data the earlier cutoffs were fitted to; only N is a clean test.

## Disclosures and deviations

- **Deviation 1.** `harm_gaps.py` (output `results/harm_gaps.txt`) was added after the full run, because the harm lines print the smallest zero–pole gap of the crossover, not the true root's. It reads `results.json` and changes no number or verdict.
- The quick subset (227 pairs, 26 new crossovers) prints H1 S, H2 R, H3 R, H4 S, H5 R, H6 R, H7–H9 S (no harm in the subset); the full run gives H2 and H6 supported. CI pins the quick output.
- I wrote #1518 … #1551 and the unpublished sweep (none edited here); the code is a copy of the sweep's modules with the module path renamed and a new study.py. I knew the sweep's results (harm 0 up to 1e-3, its gap bins) when choosing the τ values and hypotheses.
- Only 4-vs-5 pairs produced new crossovers (the 3-vs-5 and 4-vs-4 sets none). Pairs share function pairs under other labels (737 rows, 257 distinct values), so the number of independent harms is smaller than the row counts: [5/5] 3 distinct values at 1e-1, 1 at 3e-2; [4/4] 1 at 1e-1.
- The sets are monotone rules on 3 to 5 voters, dissenter at 0, η in [0.20, 0.495]. Six voters, dummy tables, f ≤ ½ slopes, the sign change at agreeing states, the hub's next output and voter-set tables are not touched. `sia` is reported next to the true minimum, not studied. PyPhi was built with a stub `graphillion`.
