# ergodic_n4_maxlen_trend — pre-registered hypotheses

Written and committed before any script for this study exists.

## Why

#1539 found that holding the longest attractor (MAXLEN) fixed as a continuous control (X1 = P1 + MAXLEN) leaves a within-F4 partial of +0.0104 between Φ and L3 (cycles of length ≥ 3), while holding it fixed as exact-length dummies (K3 = P1 + dummies for MAXLEN = 2, …, 12) leaves +0.0413, almost the baseline P1 = +0.0458. Pooling the top bin did not explain the gap.
This study asks why. The design ranks every control within each (seed, F4) cell. The within-cell rank of MAXLEN is a function of MAXLEN alone, so it is constant within each length and lies in the span of the exact-length dummies. The dummies can represent **every** function of MAXLEN, including that rank, so they are the more flexible control.
If that is right, adding the continuous MAXLEN rank on top of the exact-length dummies changes nothing, and a rank control that is constant within each length reproduces the continuous control.
Then the gap cannot come from the continuous control removing "more" MAXLEN information; it must come from how the two controls use the information (one fitted coefficient on a monotone trend versus one fitted level per length), for example overfitting by the many dummy columns in small cells. This study tests the first part directly and looks at the second.

**No new PyPhi scoring.** Only the committed CSVs of seeds 71, 89, 107 and 131 (copied unchanged from #1539, md5 checked); seed 137 is not used. Φ, K and H are CSV columns; everything else is recomputed from each spec by the deterministic transition map.
The environment carries exact IIT 4.0 PyPhi pinned at b78d0e342 and the **stub graphillion (disclosed)**; the gate (two PyPhi calls) is kept as an environment check. Work dir /workspace/ergo-r27, single process (--jobs 2 limit respected).

## Data, design and statistic (same as #1539)

- Triadic forms (Φ > 1e-6): seeds 71 (877), 89 (2,110), 107 (1,800), 131 (993) = 5,780. Outcome L3, x = Φ.
- Within F4: 13 F4 levels with ≥ 100 forms in the pool; (seed, F4) cells with ≥ 30 forms (11 / 13 / 13 / 11 cells; 799 / 2,029 / 1,730 / 917 forms).
- Partial correlation per seed: within every cell rank the variables and controls (average ranks), centre, regress the centred ranks of both variables on the centred ranks of the controls (least squares, minimum-norm for rank-deficient sets), keep residuals; the seed's value is the Pearson correlation of the residuals pooled over the seed's cells.
- Bootstrap: 2,000 within-cell resamples, numpy seed 11, one resample feeding every model and seed (paired); SE = bootstrap SD. Fixed-effects meta over the four seeds, weights 1/SE², CI = estimate ± 1.959964·SE_meta, Cochran Q (df 3). Paired differences are bootstrapped and meta-analysed the same way.
- Baselines: P1 meta +0.0458 [+0.0087, +0.0828]; X1 +0.0104; K3 +0.0413 (from #1539, reproduced as controls).

## Controls built for this study

- **STEP**: the pooled mid-rank of MAXLEN over all 5,780 forms (a fixed monotone map of MAXLEN, constant within each length). Because it is a strictly increasing function of MAXLEN, its within-cell rank equals the within-cell rank of MAXLEN, so P1 + STEP must reproduce X1.
- **Exact-length dummies** LX = indicators of MAXLEN = 2, …, 12 (length 1 is the reference), as in #1539.
- **Placebo dummies**: for a comparison of flexibility, the #1529 matched placebo W0 for MAXLEN (L3 + σ·z, default_rng(2030)) is cut into length bins with the same sizes as the MAXLEN lengths 1, …, 12, giving placebo length dummies PLX (same number of columns as LX, tied to L3 as strongly as MAXLEN is, but not a function of MAXLEN).

## Models

- P1; X1 = P1 + MAXLEN; XS = P1 + STEP; K3 = P1 + LX; K5 = P1 + LX + MAXLEN; K6 = P1 + PLX.
- Flexibility checks without P1: E0 = no controls; E1 = MAXLEN; E2 = LX.
- Overfitting check: for each (seed, F4) cell, the number of forms and the number of control columns of K3 (P1 + LX, after dropping constant columns); printed per seed: median forms, median columns, and the number of cells with columns ≥ forms − 2.

## Call rules (fixed here)

- **REDUNDANT** if the paired meta difference ρ_K5 − ρ_K3 has an interval that contains 0 and |point| < 0.002; otherwise **NOT_REDUNDANT**.
- **SAME_AS_CONTINUOUS** if the paired meta difference ρ_XS − ρ_X1 has |point| < 0.0001; otherwise **DIFFERENT**.
- Gap G = ρ_K3 − ρ_X1 (paired). **GAP_PRESENT** if its lower bound > 0.
- K6 against X1 and K3: descriptive.

## Hypotheses and predicted values (written before the run)

| ID | Item | Predicted | Hypothesis |
|---|---|---|---|
| H1 | K5 vs K3 | difference 0 | REDUNDANT |
| H2 | XS vs X1 | difference 0 | SAME_AS_CONTINUOUS |
| H3 | gap K3 − X1 | about +0.031 | GAP_PRESENT |
| H4 | K5 partial | about +0.041 | within 0.002 of K3 |
| H5 | E2 (dummies only) vs E1 (continuous only), no P1 | dummies leave more | E2 > E1 |
| H6 | K6 placebo length dummies | removes about as much as the MAXLEN placebo, more than K3 | K6 partial below K3 partial |
| H7 | cells with control columns ≥ forms − 2 in K3 | some | at least one such cell |

## Not done

No new stream; no catalog.json, MAP.md or root README change; no wall-clock timing in the CI-checked output. No fixed-point shares, basins, transient length, no seed-71-specific analysis, and no seed 137.
