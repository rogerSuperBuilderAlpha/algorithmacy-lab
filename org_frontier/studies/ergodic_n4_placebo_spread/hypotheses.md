# ergodic_n4_placebo_spread — pre-registered hypotheses

Written and committed before any script for this study exists.

## Why

#1529 measured how much of the #1521 length-feature drop is shared definition (the length features and the outcome L3 come from the same attractors). For each feature f in {MAXLEN, MLEN, NDLC, NDL} it built **one** matched placebo
W_f = L3 + σ_f · z_f (z standard normal, numpy default_rng(2030), σ_f set so that the pooled within-cell Spearman correlation of W_f with L3 equals that of the real feature). Its bootstrap held that one draw fixed.
At nearly the same target correlation the MAXLEN and MLEN placebos (targets +0.8283 and +0.8249) removed +0.0247 and −0.0066 of the baseline P1 = +0.0458, so a single draw moves the placebo drop by roughly ±0.02, and the draw-to-draw spread was not measured.
NDL's "beyond mechanical" call had a lower bound of only +0.0002. This study repeats the matched placebo over 200 draws per feature, point estimates only, to get the spread of the mechanical drop, and re-scores #1529's calls against it.
It also checks whether the gap between the longest-attractor-bin model K2 (+0.0421) and the continuous MAXLEN control X1 (+0.0104) comes from pooling lengths 7 to 12 into one top bin.

**No new PyPhi scoring.** Only the committed CSVs of seeds 71, 89, 107 and 131 (copied unchanged from #1529, md5 checked); seed 137 is not used. Φ, K and H are CSV columns; everything else is recomputed from each spec by the deterministic transition map.
The environment carries exact IIT 4.0 PyPhi pinned at b78d0e342 and the **stub graphillion (disclosed)**; the gate (two PyPhi calls) is kept as an environment check. Work dir /workspace/ergo-r26, single process (--jobs 2 limit respected).

## Data, design and statistic (fixed here; same as #1529)

- Triadic forms (Φ > 1e-6): seeds 71 (877), 89 (2,110), 107 (1,800), 131 (993) = 5,780. L3 = cycles of length ≥ 3. Outcome L3, x = Φ.
- Within F4: 13 F4 levels with ≥ 100 forms in the pool; (seed, F4) cells with ≥ 30 forms (11 / 13 / 13 / 11 cells; 799 / 2,029 / 1,730 / 917 forms).
- **Partial correlation per seed:** within every cell rank the variables and controls (average ranks), centre, regress the centred ranks of both variables on the centred ranks of the controls (least squares, cell-specific; rank-deficient control sets handled by the minimum-norm solution), keep residuals;
  the seed's value is the Pearson correlation of the residuals pooled over the seed's cells.
- **Point estimates only** for the draws: no bootstrap per draw. **Fixed meta weights:** the seed weights are the inverse squared bootstrap SEs of the baseline P1 (2,000 within-cell resamples, numpy seed 11, as #1529), the same four weights for every model and every draw, so that draw-to-draw differences are not caused by changing weights.
  The meta point estimate is Σ w_s ρ_s / Σ w_s. Drop vs P1 = meta ρ_P1 − meta ρ_model.
- **Baselines:** P1 (B5 + 15 node-level + coarse class profile + NPN profile) meta +0.0458 [+0.0087, +0.0828] (with the #1529 bootstrap weights; reproduced as a control). Real-feature drops vs P1 (#1521, #1529): MAXLEN +0.0355, MLEN +0.0300, NDLC +0.0308, NDL +0.0192.
- **Controls reproduced:** CSV counts; attractor recomputation; P1 meta +0.0458; real-feature point estimates; #1529's own single draw (default_rng(2030)) rebuilt and its four placebo drops compared with #1529's (+0.0247, −0.0066, +0.0121, +0.0021) under both the #1529 bootstrap weights and the fixed weights.

## Draws

200 draws per feature. numpy default_rng(2040) draws one (5,780 × 200) standard-normal matrix for all four features; draw j uses column j, for all four features. Each draw is calibrated exactly as in #1529: 60 steps of bisection on log σ over [0.01, 20], target = the real feature's pooled within-cell Spearman correlation with L3.
A draw whose achieved correlation misses its target by 0.005 or more is counted and reported. For every draw and feature, the model P1 + W is fitted and its meta drop vs P1 recorded. Printed per feature: mean, SD, median, 2.5th and 97.5th percentiles, minimum and maximum of the 200 drops, and the number of draws that failed calibration.

## Re-scoring rule (fixed here)

For each feature, the **placebo percentile** of the real drop is the share of the 200 placebo drops that are **strictly below** the real drop (the real drop is the point estimate with the fixed weights).
- **BEYOND_SPREAD** if the percentile ≥ 0.975 (the real drop is above all but at most 2.5% of the draws);
- **BELOW_SPREAD** if the percentile ≤ 0.025;
- otherwise **WITHIN_SPREAD**.
Also printed: the **tail count** = number of draws with placebo drop ≥ real drop, and the Monte-Carlo p = (1 + tail count) / 201.
#1529's calls, for comparison: MAXLEN, MLEN, NDLC MECHANICAL_ONLY; NDL BEYOND_MECHANICAL. A #1529 call is **CONFIRMED** if BEYOND_MECHANICAL ↔ BEYOND_SPREAD and MECHANICAL_ONLY ↔ WITHIN_SPREAD, otherwise **CHANGED**.

## Top-bin check

#1529's K2 = P1 + dummies for MAXLEN bins 2, 3, 4, 5, 6, 7+ (bin 1 the reference). Two finer versions, same dummies construction:
- K3 = P1 + dummies for MAXLEN = 2, 3, …, 12 (every length that occurs; bin 1 the reference);
- K4 = P1 + dummies for MAXLEN bins 2, 3, 4, 5, 6, 7, 8+ (splits the top bin once).
Point estimates and (for the record) the #1529-style bootstrap interval for K3 and K4, with the same 2,000 resamples. **POOLING** if the K3 partial is at most halfway from X1 (+0.0104) to K2 (+0.0421), i.e. ≤ +0.0263; **NOT_POOLING** if K3 is above that midpoint; the rule uses point estimates.

## Hypotheses and predicted values (written before the run)

| ID | Item | Predicted | Hypothesis |
|---|---|---|---|
| H1 | SD of the placebo drop, MAXLEN | about 0.015 | between 0.008 and 0.030 |
| H2 | SD of the placebo drop, MLEN | about 0.015 | between 0.008 and 0.030 |
| H3 | SD of the placebo drop, NDLC | smaller than MAXLEN's | SD_NDLC < SD_MAXLEN |
| H4 | SD of the placebo drop, NDL | smaller than NDLC's | SD_NDL < SD_NDLC |
| H5 | mean placebo drop, MAXLEN and MLEN | about +0.020 and +0.020 | both between +0.010 and +0.030 |
| H6 | MAXLEN re-score | real +0.0355 inside the spread | WITHIN_SPREAD |
| H7 | MLEN re-score | real +0.0300 | WITHIN_SPREAD |
| H8 | NDLC re-score | real +0.0308 | WITHIN_SPREAD |
| H9 | NDL re-score | real +0.0192 above the spread | BEYOND_SPREAD |
| H10 | #1529's four calls | all four reproduced by the spread rule | all CONFIRMED |
| H11 | K3 partial (exact lengths) | closer to X1 | POOLING |

## Not done

No new stream; no catalog.json, MAP.md or root README change; no wall-clock timing in the CI-checked output. No fixed-point shares, basins, transient length, no seed-71-specific analysis, and no seed 137. No outcome that does not count cycles.
