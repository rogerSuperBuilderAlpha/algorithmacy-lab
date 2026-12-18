# ergodic_n4_leave_one_seed_out — pre-registered hypotheses

Written and committed before any analysis code of this study exists and before any leave-one-seed-out statistic is computed.

## What I already know (disclosed)

From #1519, five seeds, fixed-unit max-deviation calibration:

| outcome | fixed primary p | stratified p | rebuilt p |
|---|---|---|---|
| A: high-F4 (F4 >= 6.25) F6 = 0 share | 0.0013 | 0.0011 | 0.0020 |
| B: whole-range rho(F4, F6) | 0.0090 | 0.0068 | 0.0089 |

Seed 71 had the largest |delta| on both outcomes. Per-seed values (#1519): A shares 0.3969 (71), 0.3166 (89), 0.3082 (107), 0.3153 (131), 0.2813 (137);
B rho -0.1436 (71), -0.0457 (89), -0.0112 (107), -0.0736 (131), +0.0015 (137). From #1522: pooled A share without seed 71 is 0.3070 [0.2902, 0.3235].
No leave-one-seed-out p has been computed.

## Question

How much does each seed contribute to #1519's five-seed outlier result? Leave each seed out in turn and redo the calibration on the other four.

Reanalysis of committed scores only; no new PyPhi scoring of forms. No node feature, function class, loop-sign or basin statistic is used, and the sia early stop is not studied.

## Definitions

- **Seed units** as in #1519: seeds 71 and 89 from the common set of the OLD sample (71 + 89); seeds 107, 131 and 137 each from the common set of its own sample.
  Expected units 671 / 1,840 / 1,566 / 1,173 / 1,142. The units are held fixed when a seed is left out (the OLD common set is not rebuilt).
- **Outcomes** as in #1519. A: q_s = share of F6 = 0 forms among unit forms with F4 >= 6.25; delta_s = q_s - q_rest(s). B: b_s = rho(F4, F6) on the whole unit; delta_s = b_rest(s) - b_s.
  Rest = the other seeds of the set being tested, pooled. T = max |delta_s| over the seeds in the set.
- **Leave-one-seed-out:** for each left-out seed L in (71, 89, 107, 131, 137), the set is the other four seeds, in their #1519 order.
- **Nulls, 10,000 splits each, numpy `default_rng(11)`, a fresh generator for each set, both outcomes on every split:**
  1. **fixed units, primary:** the pooled unit forms of the set are randomly partitioned into pseudo-seeds with the real unit sizes;
  2. **fixed units, stratified by F4:** the same, within F4 level, in the counts each real seed has at that level (the generator continues from the primary run).
  The rebuilt-unit null is not run.
- p = (1 + #{T_sim >= T_obs}) / (N + 1). Call: **OUTLIER** if p < 0.05, else NO_OUTLIER.
- Reported, not used for calls: T, the seed with the largest |delta| in each set, per-seed values.

## Controls (must pass, else the run stops)

- Gate (memoryless triadic Phi = 2.000000, sticky dyadic Phi = 0.000000); PyPhi spot recompute of the first triadic row of each of the five seeds; attractor count and basin entropy recomputed from spec equal the CSV for every triadic form; count - cycles = fixed points; no duplicate specs across seeds 23, 37, 53, 71, 89, 107, 131, 137.
- Seed units 671 / 1,840 / 1,566 / 1,173 / 1,142; #1519 per-seed A shares 0.3969 / 0.3166 / 0.3082 / 0.3153 / 0.2813 and B rho -0.1436 / -0.0457 / -0.0112 / -0.0736 / +0.0015.
- Five-seed reproduction (#1519): fixed primary and stratified p equal 0.0013 / 0.0011 for A and 0.0090 / 0.0068 for B.
- #1522 reproduced: pooled A share without seed 71 = 0.3070.

## Hypotheses

- **H1.** Outcome A, leaving out seed 71: fixed primary p >= 0.05 (NO_OUTLIER).
- **H2.** Outcome A, leaving out each of seeds 89, 107, 131 and 137: fixed primary p < 0.05 in all four sets.
- **H3.** Outcome A: in each of the four sets that keep seed 71, seed 71 has the largest |delta_s|.
- **H4.** Outcome B, leaving out seed 71: fixed primary p >= 0.05 (NO_OUTLIER).
- **H5.** Outcome B, leaving out each of seeds 89, 107, 131 and 137: fixed primary p < 0.05 in all four sets.
- **H6.** Outcome B: in each of the four sets that keep seed 71, seed 71 has the largest |delta_s|.
- **H7.** Outcome A, leaving out seed 71: stratified p >= 0.05.
- **H8.** Outcome A, leaving out each of seeds 89, 107, 131 and 137: stratified p < 0.05 in all four sets.

## Predictions

Seed 71 carries the outlier result: without it the remaining seeds agree with each other (#1522), and without any other seed the gap stays. I expect all of H1-H8 true; H5 is the least sure, because outcome B's five-seed p (0.0090) is larger and seed 131's rho lies between seed 71 and the others.
