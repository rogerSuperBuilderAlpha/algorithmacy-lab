# ergodic_n4_dummy_ladder — pre-registered hypotheses

Written and committed before any script for this study exists.

## Why

#1548 showed that the exact-length dummies (K3 = P1 + indicators of MAXLEN = 2, ..., 12) contain every function of MAXLEN, including the continuous MAXLEN rank, yet leave more of the within-F4 partial between Φ and L3 than the continuous control does: P1 +0.0458, X1 (P1 + continuous MAXLEN) +0.0104, K3 +0.0413 (gap K3 − X1 = +0.0289 [−0.0129, +0.0707], not significant once P1 is in). Placebo length dummies (K6, cut from the #1529 placebo W0 into bins of the same sizes) gave +0.0248. #1548 did not say why K3 leaves more; it only saw that 5 cells have as many control columns as forms. This study tests three explanations: (a) the number of dummy columns, (b) the few forms with very long attractors, (c) which lengths are split.

**No new PyPhi scoring.** Only the committed CSVs of seeds 71, 89, 107 and 131 (copied unchanged from #1548, md5 checked). Φ, K and H are CSV columns; everything else is recomputed from each spec by the deterministic transition map. The environment carries exact IIT 4.0 PyPhi pinned at b78d0e342 and the **stub graphillion (disclosed)**; the gate (two PyPhi calls) is kept as an environment check. Work dir /workspace/ergo-r28; at most 2 worker processes (--jobs 2 limit respected).

## Data, design and statistic (same as #1548)

- Triadic forms (Φ > 1e-6): seeds 71 (877), 89 (2,110), 107 (1,800), 131 (993) = 5,780. Outcome L3 (cycles of length ≥ 3), x = Φ. Within F4: 13 F4 levels with ≥ 100 forms; (seed, F4) cells with ≥ 30 forms (11 / 13 / 13 / 11 cells).
- Partial correlation per seed: within every cell rank the variables and controls (average ranks), centre, regress the centred ranks of both on the centred ranks of the controls (least squares, minimum-norm), keep residuals; the seed value is the Pearson correlation of the pooled residuals.
- Bootstrap: 2,000 within-cell resamples, numpy seed 11, one resample feeding every model and seed (paired); SE = bootstrap SD. Fixed-effects meta over the four seeds, weights 1/SE², CI = estimate ± 1.959964·SE_meta, Cochran Q (df 3). Paired differences are bootstrapped and meta-analysed the same way.
- Controls reproduced from #1548 (must match or the run stops): P1 +0.0458 [+0.0087, +0.0828], X1 +0.0104, K3 +0.0413, K6 +0.0248.

## Control sets built for this study

MAXLEN (1 to 12) is cut into bins (columns = bins − 1, the lowest bin is the reference):

| Scheme | Bins of MAXLEN | Columns |
|---|---|---|
| C2 | {1, 2}, {3 to 12} | 1 |
| C3 | {1}, {2}, {3 to 12} | 2 |
| C4 | {1}, {2}, {3, 4}, {5 to 12} | 3 |
| C6 | {1}, {2}, {3}, {4}, {5, 6}, {7 to 12} | 5 |
| C12 | each length | 11 (this is K3) |

For each scheme there are three versions on top of P1:
- **real** bins (R2, R3, R4, R6, K3);
- **placebo** bins (the #1529 placebo W0 for MAXLEN, i.e. L3 + σ·z with numpy default_rng(2030), ordered and cut into groups of the same sizes as the real bins: PL2, PL3, PL4, PL6, K6);
- **noise** bins (the real bin labels randomly permuted over all 5,780 forms with numpy default_rng(2031), so the columns have the right sizes but are unrelated to anything: NZ2, NZ6, NZ12).

Rare lengths: **LP** = P1 + indicators of MAXLEN = 2, ..., 8 and one indicator for MAXLEN ≥ 9 (8 columns; K3 with the four rarest lengths pooled). **Drop** models: the 47 forms with MAXLEN ≥ 9 are removed from every cell (and from every resample) and the models P1, X1, K3 are refitted (P1D, X1D, K3D).
Sanity fact: MAXLEN ≥ 3 holds exactly when L3 ≥ 1, so the C2 column is the indicator L3 ≥ 1.

## Hypotheses and predicted values (written before the run)

Values are meta partial correlations ρ(Φ, L3 | controls).

| ID | Item | Predicted | Rule for TRUE |
|---|---|---|---|
| H1 | C2 column versus L3 ≥ 1 | identical for all 5,780 forms | equal for all forms |
| H2 | noise dummies leave the baseline: NZ2, NZ6, NZ12 | each close to P1 (+0.0458) | all three within 0.010 of P1 |
| H3 | ladder of real bins | R2 close to X1 (+0.0104); R6 close to K3 (+0.0413) | |R2 − X1| < 0.015 and |R6 − K3| < 0.015 |
| H4 | placebo bins remove more than real bins of the same size | PL below real | PL_c < real_c for at least 3 of the 4 schemes C3, C4, C6, C12 |
| H5 | the four rarest lengths do not matter | LP about K3 | |LP − K3| < 0.005 |
| H6 | the gap survives dropping the 47 longest-attractor forms | gap about +0.029 | |(K3D − X1D) − (K3 − X1)| < 0.010 |
| H7 | dropping them barely moves the baseline | P1D about P1 | |P1D − P1| < 0.005 |

Descriptive (no call): paired differences K3 − NZ12, K3 − PL12, R6 − R2, R4 − R2, and the per-scheme table.

## Not done

No new stream; no catalog.json, MAP.md or root README change; no wall-clock timing in the CI-checked output. No fixed-point shares, basins, transient length, no seed-71-specific analysis, and no seed 137.
