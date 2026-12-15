# ergodic_n4_seed71_unit_rules — pre-registered hypotheses

Written and committed before any analysis code of this study exists and before any interval for seed 71 under a rebuilt unit rule is computed.

## What I already know (disclosed)

- #1519 fixed units: seed 71 unit 671 forms; A (high-F4 F6 = 0 share) 0.3969 [0.3471, 0.4520]; B (rho(F4, F6)) -0.1436 [-0.2140, -0.0754].
- #1522: pooled A share of seeds 89, 107, 131, 137 = 0.3070 [0.2902, 0.3235].
- #1532 rebuilt units: leaving out seed 89, seed 71's rebuilt unit has 511 forms, A share 0.3815, B rho -0.1671. Leaving out seed 107, 131 or 137 leaves seed 71's unit unchanged (671 forms; A 0.3969; B -0.1436).
- No bootstrap interval for seed 71 under the rebuilt rule without seed 89 has been computed.

## Question

How do seed 71's A share and B correlation, with intervals, compare under each unit rule: fixed units, and rebuilt units for all five seeds and for each leave-one-out set that keeps seed 71?

Reanalysis of committed scores only; no new PyPhi scoring of forms. No node feature, function class, loop-sign or basin statistic is used, and the sia early stop is not studied.

## Definitions

- **Fixed units** as in #1519: seeds 71 and 89 from the common set of the OLD sample (71 + 89); seeds 107, 131, 137 each from its own sample's common set. Held fixed in every set.
- **Rebuilt units for a set** as in #1532: the unit rule applied to the triadic forms of the set only; seeds 71 and 89 form the OLD sample only if both are in the set, otherwise each seed is its own sample. Common set = (F4, F9) cells with >= 30 forms, then F4 levels with >= 30 forms; then keep F4 levels with >= 30 forms of that seed.
- **Sets that keep seed 71:** all five seeds; leave out 89; leave out 107; leave out 131; leave out 137. That gives 5 fixed-unit rows and 5 rebuilt-unit rows (10 rows). The set without seed 71 is not used.
- **Seed 71 values:** A = share of F6 = 0 forms among seed 71's unit forms with F4 >= 6.25 (8*F4 >= 50); B = rho(F4, F6) on seed 71's whole unit.
- **Intervals:** bootstrap, 2,000 resamples of seed 71's unit forms in that row, numpy `default_rng(11)`, a fresh generator for each row, percentile 95%. Rows with the same unit give the same interval.
- **Comparison with the ordinary seeds:** for each row, seed 71's A interval is compared with #1522's pooled ordinary interval [0.2902, 0.3235]; ABOVE if seed 71's lower end is above 0.3235.
- Reported, not used for calls: unit sizes, high-F4 set sizes, the difference between the rebuilt-without-89 value and the fixed value, with a bootstrap interval from resampling seed 71's triadic forms (2,000 resamples, fresh `default_rng(11)`), rebuilding both units inside each resample.

## Controls (must pass, else the run stops)

- Gate (memoryless triadic Phi = 2.000000, sticky dyadic Phi = 0.000000); PyPhi spot recompute of the first triadic row of each of the five seeds; attractor count and basin entropy recomputed from spec equal the CSV for every triadic form; count - cycles = fixed points; no duplicate specs across seeds 23, 37, 53, 71, 89, 107, 131, 137.
- Triadic counts 877 / 2,110 / 1,800 / 1,500 / 1,500; fixed seed units 671 / 1,840 / 1,566 / 1,173 / 1,142.
- Fixed seed 71: A 0.3969 [0.3471, 0.4520], B -0.1436 [-0.2140, -0.0754] (#1519).
- Rebuilt without seed 89: seed 71 unit 511, A 0.3815, B -0.1671 (#1532).

## Hypotheses

- **H1.** Seed 71's unit is the same (same forms) in all fixed-unit rows and in the rebuilt rows for all five seeds and for leaving out 107, 131 and 137.
- **H2.** Rebuilt without seed 89, seed 71's unit has 511 forms and is a subset of its fixed unit.
- **H3.** In every one of the 10 rows, seed 71's A share is above 0.35.
- **H4.** In every one of the 10 rows, seed 71's A interval is ABOVE #1522's pooled ordinary interval (lower end above 0.3235).
- **H5.** In every one of the 10 rows, seed 71's B is below -0.10.
- **H6.** In every one of the 10 rows, seed 71's B interval excludes 0.
- **H7.** Rebuilt without seed 89, seed 71's A share is within 0.03 of its fixed value 0.3969.
- **H8.** Rebuilt without seed 89, seed 71's B is within 0.03 of its fixed value -0.1436.

## Predictions

Seed 71's pattern should not depend much on the unit rule; the rebuilt unit without seed 89 is smaller but its values (0.3815, -0.1671) are close to the fixed ones. I expect all of H1-H8 true; H4 is the least sure, because the smaller unit gives a wider interval.
