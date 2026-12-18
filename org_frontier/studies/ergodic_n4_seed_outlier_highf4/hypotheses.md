# ergodic_n4_seed_outlier_highf4 — pre-registered hypotheses

Written and committed before any script for this study exists. No high-F4 calibration statistic of this study has been computed on any data.
Before writing this I read only published numbers: #1501 (target set F4 ≥ 6.25: seed 71 320 forms, others 1,746; share F6 = 0 seed 71 0.3969, others 0.3127;
Gap_hi = +0.0842 [+0.0252, +0.1431]), #1505 (whole-range ρ(F4, F6) max-deviation p 0.0074 primary, 0.0056 stratified) and #1507 (low-F4 share max-deviation
p 0.0986 primary, 0.1053 stratified; rebuilt-unit p 0.0073 for ρ(F4, F6) and 0.1008 for the low-F4 share).

## Question

#1501 found that seed 71 has a higher share of no-fixed-point (F6 = 0) forms at high F4 than seeds 89 and 107, but that gap compares seed 71 with the others
and was not corrected for picking seed 71 after seeing the data. **Is any seed an outlier in the high-F4 F6 = 0 share, by the max-deviation calibration of #1505 and #1507?**
No node feature, function class, loop-sign pattern or basin statistic is used.

## Data (no new scoring)

- Streams copied unchanged: seeds 71, 89 (#1469), 107 (#1471), 131 (#1477, partial, descriptive only). Exact IIT 4.0, PyPhi pinned at b78d0e342,
  `/workspace/obgs-venv/bin/python`; `graphillion` is an import stub (disclosed in FINDINGS.md).
- **Seed units** as in #1482–#1507: within each sample (OLD = seeds 71 + 89; FRESH = seed 107) the common set of (F4, F9) cells with ≥ 30 forms, split by seed,
  keeping F4 levels with ≥ 30 forms of that seed. Expected 671 / 1,840 / 1,566.
- **High F4** = F4 ≥ 6.25 (8·F4 ≥ 50). **High-F4 set of a seed** = its unit forms with high F4.

## Statistic

- Outcome q_s = share of F6 = 0 forms in the high-F4 set of seed s.
- Deviation δ_s = q_s − q_{rest(s)}, rest(s) = the high-F4 sets of the other two seeds pooled. **T_high = max_s |δ_s|.**
- p = (1 + #{T_sim ≥ T_high,obs}) / (N + 1). Call: **OUTLIER** if p < 0.05, else **NO_OUTLIER**.

## Nulls (10,000 splits each, numpy `default_rng(11)`, in this order)

1. **Fixed units, primary:** the 4,077 pooled unit forms are randomly partitioned into pseudo-seeds of 671, 1,840 and 1,566; each pseudo-seed's high-F4 set is its forms with F4 ≥ 6.25.
2. **Fixed units, stratified sensitivity:** the same, partitioned within F4 level in the counts the real seeds have there.
3. **Rebuilt units:** all 4,787 triadic forms of seeds 71, 89 and 107 are partitioned into pseudo-seeds of 877, 2,110 and 1,800; the unit rule is rebuilt inside the split
   (OLD = pseudo-seeds 1 + 2, FRESH = pseudo-seed 3; (F4, F9) cells with ≥ 30 forms, then F4 levels with ≥ 30; split by pseudo-seed, keep levels with ≥ 30 forms of it),
   then high-F4 sets are taken. A split with a rebuilt unit of fewer than 3 forms is skipped and counted.

Also reported, not used for calls: high-F4 shares and deviations per seed with bootstrap intervals (2,000 resamples within seed units, `default_rng(11)`, order 71, 89, 107),
the uncorrected p for the size-671 pseudo-seed, the same calibration for ρ(F4, F6) within the high-F4 sets (secondary outcome), rebuilt unit sizes, and seed 131's high-F4 share (descriptive).

Controls: seed units and ρ(F4, F6) of #1494–#1507; #1501 target-set sizes 320 and 1,746 and Gap_hi +0.0842; the unit rule rebuilt on the real triadic forms gives the real units;
#1507's low-F4 primary p 0.0986 reproduced by the same code path with the low-F4 condition.

## Hypotheses

- **H1.** Fixed-unit primary p < 0.05 (OUTLIER).
- **H2.** Seed 71 has the largest |δ_s|.
- **H3.** Seed 71's deviation δ_71 is positive.
- **H4.** Fixed-unit stratified p < 0.05.
- **H5.** Rebuilt-unit p < 0.05.
- **H6.** The rebuilt-unit p differs from the fixed-unit primary p by less than 0.01.
- **H7.** The stratified p differs from the primary p by less than 0.02.
- **H8.** On the secondary outcome ρ(F4, F6) within the high-F4 sets, the fixed-unit primary max-deviation p is < 0.05.

My prediction: H2, H3, H6, H7 true; H1, H4, H5, H8 uncertain. The #1501 interval excludes 0, but that comparison was not corrected for the choice of seed, and the high-F4 sets are smaller than the full units.
