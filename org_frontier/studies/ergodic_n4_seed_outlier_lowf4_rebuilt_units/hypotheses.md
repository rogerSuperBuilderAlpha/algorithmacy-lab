# ergodic_n4_seed_outlier_lowf4_rebuilt_units — pre-registered hypotheses

Written and committed before any script for this study exists. No low-F4 statistic and no rebuilt-unit null of this study has been computed on any data.
Before writing this I read only published numbers: #1505 (primary max-deviation p_max 0.0074, stratified 0.0056; deviations δ_71 +0.1141, δ_89 −0.0005,
δ_107 −0.0579; seed units 671 / 1,840 / 1,566) and #1499 (share of F6 = 0 forms by F4 level: seed 71 0.1724 / 0.1786 / 0.2809 at F4 = 5.25 / 5.50 / 5.75,
others 0.2289 / 0.2789 / 0.2873; overall difference +0.0262 [−0.0123, +0.0645]).

## Questions

1. **Low-F4 side.** #1499 found that seed 71 has fewer F6 = 0 forms than seeds 89 and 107 at F4 ≤ 5.75 and more at high F4. Is any seed an outlier on the low-F4 side,
   by the same max-deviation calibration as #1505?
2. **Rebuilt units.** #1505 applied the seed-unit rule once to the real seeds and held unit membership fixed inside each null split. Does its conclusion survive
   when the unit rule is rebuilt inside each split?

No node-level feature, loop-sign pattern or basin statistic is used.

## Data (no new scoring)

- Streams copied unchanged: seeds 71, 89 (#1469), 107 (#1471), 131 (#1477, partial, descriptive only). Exact IIT 4.0, PyPhi pinned at b78d0e342,
  `/workspace/obgs-venv/bin/python`; `graphillion` is an import stub (disclosed in FINDINGS.md).
- **Seed units** as in #1482–#1505: within each sample (OLD = seeds 71 + 89; FRESH = seed 107) the common set of (F4, F9) cells with ≥ 30 forms, split by seed,
  keeping F4 levels with ≥ 30 forms of that seed. Expected 671 / 1,840 / 1,566.
- **Low F4** = F4 ≤ 5.75 (8·F4 ≤ 46). **Low-F4 set of a seed** = its unit forms with low F4.

## (1) Low-F4 calibration

- Outcome: q_s = share of F6 = 0 forms in the low-F4 set of seed s.
- Deviation: δ_s = q_s − q_{rest(s)}, where rest(s) is the low-F4 sets of the other two seeds pooled. **T_low = max_s |δ_s|.**
- **Null:** the #1505 primary null. The 4,077 pooled unit forms are randomly partitioned into pseudo-seeds of 671, 1,840 and 1,566 forms; each pseudo-seed's
  low-F4 set is its forms with F4 ≤ 5.75. 10,000 partitions, numpy `default_rng(11)`.
- **Sensitivity:** the same, partitioned within F4 level in the counts the real seeds have there (as #1505's stratified null).
- p_low = (1 + #{T_sim ≥ T_low,obs}) / 10,001. Call: **OUTLIER** if p_low < 0.05, else **NO_OUTLIER**.
- Also reported, not used for calls: the low-F4 shares and deviations per seed with bootstrap intervals (2,000 resamples within seed units, `default_rng(11)`,
  order 71, 89, 107), the uncorrected p for the size-671 pseudo-seed, and the same calibration on ρ(F4, F6) computed within the low-F4 sets (secondary outcome).
- Seed 131: its low-F4 share on its own common set, descriptive.

## (2) Rebuilt-unit robustness of #1505

- **Pool:** all triadic forms of seeds 71, 89 and 107 (expected 877 + 2,110 + 1,800 = 4,787), before any unit rule.
- **Split:** randomly partition the pool into pseudo-seeds of 877, 2,110 and 1,800 triadic forms (the real triadic counts), unstratified.
- **Rebuild the unit rule** inside the split: OLD = pseudo-seeds 1 and 2 together (as seeds 71 + 89), FRESH = pseudo-seed 3. Within each sample, keep forms in
  (F4, F9) cells with ≥ 30 forms, then F4 levels with ≥ 30 forms of that sample; split by pseudo-seed and keep F4 levels with ≥ 30 forms of that pseudo-seed.
- On the rebuilt units compute b_s = ρ(F4, F6) and δ_s = b_{rest(s)} − b_s; **T = max_s |δ_s|**, as in #1505.
- Observed T is the real-seed T_obs of #1505 (0.1141), computed on the real units.
- 10,000 splits, numpy `default_rng(11)`. p_rebuilt = (1 + #{T_sim ≥ T_obs}) / 10,001. Call: NOT_CHANCE if p_rebuilt < 0.05, else CHANCE_PLAUSIBLE.
- A split in which a rebuilt unit is empty or has fewer than 3 forms is skipped and counted; p uses the completed splits.
- Reported: the distribution of rebuilt unit sizes, and the share of splits in which the most extreme pseudo-seed is the size-877 one.
- Also, the same rebuilt-unit null for the low-F4 outcome of (1): rebuild units, then take low-F4 sets, T_low as above, compared with the observed T_low.
- Control: #1505's fixed-unit primary p_max 0.0074 and stratified 0.0056 are reproduced by re-running #1505's null with the same generator.

## Hypotheses

- **H1.** On the low-F4 side, the primary p_low is ≥ 0.05 (NO_OUTLIER).
- **H2.** Seed 71 has the largest |δ_s| on the low-F4 side.
- **H3.** Seed 71's low-F4 deviation δ_71 is negative (seed 71 has fewer F6 = 0 forms at low F4 than the other two).
- **H4.** The stratified low-F4 p_low is ≥ 0.05.
- **H5.** The rebuilt-unit p_rebuilt for ρ(F4, F6) is < 0.05 (NOT_CHANCE).
- **H6.** The rebuilt-unit p_rebuilt differs from #1505's fixed-unit primary p_max (0.0074) by less than 0.01.
- **H7.** The rebuilt-unit low-F4 p_low gives the same call as the fixed-unit low-F4 p_low.
- **H8.** On the secondary outcome ρ(F4, F6) within the low-F4 sets, the max-deviation p is ≥ 0.05.

My prediction: H2, H3, H5, H6 true; H1, H4, H7, H8 uncertain. I lean toward NO_OUTLIER on the low-F4 side, because #1499's level differences there had intervals that included or nearly included 0.
