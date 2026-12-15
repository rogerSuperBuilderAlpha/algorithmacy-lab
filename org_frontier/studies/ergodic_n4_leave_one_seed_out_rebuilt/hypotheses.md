# ergodic_n4_leave_one_seed_out_rebuilt — pre-registered hypotheses

Written and committed before any analysis code of this study exists and before any rebuilt-unit leave-one-seed-out statistic is computed.

## What I already know (disclosed)

From #1527, leave-one-seed-out with the #1519 units held fixed (fixed primary / stratified p):

| left out | A p | B p | call |
|---|---|---|---|
| 71 | 0.3347 / 0.3331 | 0.3006 / 0.3089 | NO_OUTLIER |
| 89 | 0.0013 / 0.0007 | 0.0069 / 0.0039 | OUTLIER |
| 107 | 0.0009 / 0.0018 | 0.0168 / 0.0154 | OUTLIER |
| 131 | 0.0006 / 0.0009 | 0.0028 / 0.0026 | OUTLIER |
| 137 | 0.0029 / 0.0025 | 0.0134 / 0.0153 | OUTLIER |

#1519 five seeds, rebuilt-unit null: A p 0.0020, B p 0.0089. No rebuilt-unit leave-one-out statistic has been computed.

## Question

Does the leave-one-seed-out result of #1527 hold when the units are rebuilt for each set of four seeds instead of held fixed?

Reanalysis of committed scores only; no new PyPhi scoring of forms. No node feature, function class, loop-sign or basin statistic is used, and the sia early stop is not studied.

## Definitions

- **Set of four seeds:** for each left-out seed L in (71, 89, 107, 131, 137), the other four seeds, kept in the #1519 order (71, 89, 107, 131, 137).
- **Rebuilt units for a set:** the unit rule is applied to the triadic forms of the set only.
  - Samples: if both seeds 71 and 89 are in the set, they form the OLD sample (their common set is built on 71 + 89 together); every other seed in the set, and seed 71 or 89 if its partner is left out, is its own sample.
  - Common set = (F4, F9) cells with >= 30 forms of the sample, then F4 levels with >= 30 forms. Then split by seed and keep F4 levels with >= 30 forms of that seed.
- **Outcomes** as in #1519/#1527. A: q_s = share of F6 = 0 forms among unit forms with F4 >= 6.25 (8*F4 >= 50); delta_s = q_s - q_rest(s). B: b_s = rho(F4, F6) on the whole unit; delta_s = b_rest(s) - b_s. Rest = the other seeds of the set, pooled. T = max |delta_s| over the four seeds of the set.
- **Null, rebuilt units:** the triadic forms of the set are randomly partitioned into four pseudo-seeds with the real triadic counts of the set's seeds; the rebuilt unit rule above is applied inside each split (the first two pseudo-seeds form the OLD sample only if the set contains both 71 and 89; otherwise each pseudo-seed is its own sample). A split with a rebuilt unit of fewer than 3 forms, or with no forms at F4 >= 6.25, is skipped and counted.
  10,000 splits, numpy `default_rng(11)`, a fresh generator for each set, both outcomes on every split.
- p = (1 + #{T_sim >= T_obs}) / (N_completed + 1). Call: **OUTLIER** if p < 0.05, else NO_OUTLIER.
- **Five-seed rebuilt control:** the same rebuilt null on all five seeds, fresh `default_rng(11)`, expected A p 0.0020 and B p 0.0089 (#1519).
- Reported, not used for calls: rebuilt unit sizes, T, the seed with the largest |delta| in each set, per-seed values, skipped splits, |p_rebuilt - p_fixed primary of #1527|.

## Controls (must pass, else the run stops)

- Gate (memoryless triadic Phi = 2.000000, sticky dyadic Phi = 0.000000); PyPhi spot recompute of the first triadic row of each of the five seeds; attractor count and basin entropy recomputed from spec equal the CSV for every triadic form; count - cycles = fixed points; no duplicate specs across seeds 23, 37, 53, 71, 89, 107, 131, 137.
- Triadic counts 877 / 2,110 / 1,800 / 1,500 / 1,500; #1519 fixed seed units 671 / 1,840 / 1,566 / 1,173 / 1,142.
- Five-seed rebuilt null reproduces #1519: A p 0.0020, B p 0.0089.

## Hypotheses

- **H1.** Outcome A, leaving out seed 71, rebuilt units: p >= 0.05 (NO_OUTLIER).
- **H2.** Outcome A, leaving out each of seeds 89, 107, 131 and 137, rebuilt units: p < 0.05 in all four sets.
- **H3.** Outcome A: in each of the four rebuilt sets that keep seed 71, seed 71 has the largest |delta_s|.
- **H4.** Outcome B, leaving out seed 71, rebuilt units: p >= 0.05 (NO_OUTLIER).
- **H5.** Outcome B, leaving out each of seeds 89, 107, 131 and 137, rebuilt units: p < 0.05 in all four sets.
- **H6.** Outcome B: in each of the four rebuilt sets that keep seed 71, seed 71 has the largest |delta_s|.
- **H7.** Outcome A: for every left-out seed, |p_rebuilt - p_fixed primary (#1527)| < 0.05.
- **H8.** Outcome B: for every left-out seed, |p_rebuilt - p_fixed primary (#1527)| < 0.05.

## Predictions

Rebuilding units changed little in #1519 (A 0.0013 fixed against 0.0020 rebuilt), so I expect the #1527 pattern to hold and all of H1-H8 true. H5 and H8 are the least sure, because outcome B is noisier and leaving out seed 71 or 89 changes which seeds form the OLD sample.
