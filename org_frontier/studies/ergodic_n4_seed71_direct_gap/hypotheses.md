# ergodic_n4_seed71_direct_gap — pre-registered hypotheses

Written and committed before any analysis code of this study exists and before any direct gap interval is computed.

## What I already know (disclosed)

- #1519 fixed units, five seeds: seed 71 A share 0.3969, delta (seed 71 - rest) +0.0899 [+0.0382, +0.1455]; B rho -0.1436, delta (rest - seed 71) +0.1112 [+0.0382, +0.1849].
- #1522: pooled A share of seeds 89, 107, 131, 137 = 0.3070 [0.2902, 0.3235]; G = +0.0899 [+0.0382, +0.1455].
- #1535: seed 71 under rebuilt units without seed 89: unit 511, A 0.3815 [0.3234, 0.4427], B -0.1671 [-0.2575, -0.0838]; H4 failed because 0.3234 is not above 0.3235. All other rows: unit 671, A 0.3969, B -0.1436.
- No direct gap interval between seed 71 and the other seeds of the same set under rebuilt units has been computed.

## Question

What is the direct bootstrap interval for seed 71's A share minus the pooled A share of the other seeds in the same set, for each unit rule (fixed, rebuilt) and each set that keeps seed 71? And the same for B (pooled rho of the other seeds minus seed 71's rho). Focus: rebuilt units with seed 89 left out.

Reanalysis of committed scores only; no new PyPhi scoring of forms. No node feature, function class, loop-sign or basin statistic is used, and the sia early stop is not studied.

## Definitions

- **Fixed units** as in #1519: seeds 71 and 89 from the common set of the OLD sample (71 + 89); seeds 107, 131, 137 each from its own sample's common set. Held fixed in every set.
- **Rebuilt units for a set** as in #1532/#1535: the unit rule applied to the triadic forms of the set only; seeds 71 and 89 form the OLD sample only if both are in the set, otherwise each seed is its own sample. Common set = (F4, F9) cells with >= 30 forms, then F4 levels with >= 30 forms; then keep F4 levels with >= 30 forms of that seed.
- **Sets that keep seed 71:** all five seeds; leave out 89; leave out 107; leave out 131; leave out 137. Each under fixed and rebuilt units: 10 rows.
- **A gap:** G_A = q_71 - q_oth, where q is the share of F6 = 0 forms among unit forms with F4 >= 6.25 (8*F4 >= 50), and q_oth pools the high-F4 unit forms of the other seeds in the set.
- **B gap:** G_B = b_oth - b_71, where b is rho(F4, F6) on the unit, and b_oth is rho on the pooled units of the other seeds in the set.
- **Intervals:** bootstrap, 2,000 resamples, numpy `default_rng(11)`, a fresh generator for each row; in each resample every seed unit of the set is resampled within itself, in the set's seed order; percentile 95%. Units are held as built for the row (not rebuilt inside resamples).
- Call for a row: **GAP** if the interval of G excludes 0, else NO_GAP.

## Controls (must pass, else the run stops)

- Gate (memoryless triadic Phi = 2.000000, sticky dyadic Phi = 0.000000); PyPhi spot recompute of the first triadic row of each of the five seeds; attractor count and basin entropy recomputed from spec equal the CSV for every triadic form; count - cycles = fixed points; no duplicate specs across seeds 23, 37, 53, 71, 89, 107, 131, 137.
- Fixed seed units 671 / 1,840 / 1,566 / 1,173 / 1,142; seed 71 fixed A 0.3969, B -0.1436; rebuilt without seed 89: seed 71 unit 511, A 0.3815, B -0.1671.
- Fixed units, all five seeds: G_A +0.0899 [+0.0382, +0.1455] and G_B +0.1112 [+0.0382, +0.1849] (#1519, same bootstrap scheme).

## Hypotheses

- **H1.** Rebuilt units, leave out 89: G_A > 0 and its interval excludes 0 (GAP).
- **H2.** Rebuilt units, leave out 89: G_B > 0 and its interval excludes 0 (GAP).
- **H3.** G_A > 0 with interval excluding 0 in every one of the 10 rows.
- **H4.** G_B > 0 with interval excluding 0 in every one of the 10 rows.
- **H5.** Rebuilt units, leave out 89: G_A is at least +0.05.
- **H6.** Fixed units, all five seeds: G_A +0.0899 [+0.0382, +0.1455] (same as the control).
- **H7.** In every set, the rebuilt G_A is within 0.03 of the fixed G_A.
- **H8.** In every row, the lower end of the G_A interval is above 0.02.

## Predictions

The direct gap compares seed 71 with the other seeds of the same set and accounts for the uncertainty of both, so I expect it to exclude 0 even where #1535's separate intervals touched. I expect all of H1-H8 true; H8 is the least sure, because the smaller rebuilt unit without seed 89 widens the interval.
