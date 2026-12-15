# ergodic_n4_seed_outlier_highf4 — findings

**Status: RUN.** Is any seed an outlier in the high-F4 F6 = 0 share (F4 ≥ 6.25), by the max-deviation calibration of #1505 and #1507?
Pre-registered in [`hypotheses.md`](hypotheses.md) (commit `8faa527a`, before any code). No new scoring: streams copied unchanged from #1469 (seeds 71, 89), #1471 (seed 107) and #1477 (seed 131).
No node feature, function class, loop-sign or basin statistic is used.

**Answer: yes. Seed 71 is an outlier in the high-F4 F6 = 0 share: max-deviation p = 0.0020 with fixed units, 0.0035 stratified by F4, and 0.0020 with rebuilt units, all OUTLIER. The secondary outcome, ρ(F4, F6) within the high-F4 sets, is not an outlier (p = 0.5649).**

## Units and controls (all PASS, `results/analyze_output.txt`)

- Seed units as in #1482–#1507: seed 71 671, seed 89 1,840, seed 107 1,566 forms; pool 4,077.
- Gate; 4/4 PyPhi spot recomputes; 5,780 triadic forms recomputed from spec; count − cycles = fixed points; no duplicate specs across the four seeds.
- #1494–#1507 reproduced: ρ(F4, F6) −0.1436 / −0.0457 / −0.0112; G +0.1141; F6 = 0 counts 214 and 997.
- The unit rule rebuilt on the real triadic forms gives the real seed units.
- #1505 null reproduced: 0.0074 and 0.0056. #1507 low-F4 primary p reproduced: 0.0986.
- #1501 reproduced: high-F4 sets seed 71 320, others 1,746; Gap_hi +0.0842.

## Observed high-F4 shares

q_s = share of F6 = 0 forms in the seed's high-F4 set; δ_s = q_s − q_rest(s). Bootstrap: 2,000 resamples within seed units, `default_rng(11)`.

| seed | high-F4 forms | share F6 = 0 [95%] | rest | δ = seed − rest [95%] |
|---|---|---|---|---|
| 71 | 320 | 0.3969 [0.3418, 0.4495] | 0.3127 | +0.0842 [+0.0252, +0.1431] |
| 89 | 938 | 0.3166 [0.2857, 0.3468] | 0.3333 | −0.0167 [−0.0554, +0.0252] |
| 107 | 808 | 0.3082 [0.2758, 0.3402] | 0.3370 | −0.0289 [−0.0703, +0.0125] |

T_high = 0.0842; seed 71 has the largest |δ|.

## Calibration (10,000 splits each, `default_rng(11)`, order: fixed primary, fixed stratified, rebuilt)

| null | p_high | splits with T ≥ T_high | null T median | null T 95th percentile | uncorrected p (size-671 pseudo-seed) | call |
|---|---|---|---|---|---|---|
| fixed units, primary | **0.0020** | 19 | 0.0261 | 0.0572 | 0.0019 | OUTLIER |
| fixed units, stratified by F4 | **0.0035** | 34 | 0.0268 | 0.0577 | 0.0035 | OUTLIER |
| rebuilt units | **0.0020** | 19 | 0.0273 | 0.0577 | | OUTLIER |

Rebuilt units: 4,787 triadic forms split into 877 / 2,110 / 1,800, unit rule rebuilt inside each split; none skipped. Rebuilt unit sizes as in #1507:
pseudo-seed 1 median 705 (646–786), pseudo-seed 2 median 1,842 (1,774–1,902), pseudo-seed 3 median 1,487 (1,347–1,589).
The most extreme pseudo-seed is the first (size 877) in 0.480 of rebuilt splits. |p_rebuilt − fixed primary| = 0.0000; |p_stratified − primary| = 0.0015.

**Secondary outcome**, ρ(F4, F6) within the high-F4 sets: seed 71 −0.0701, seed 89 −0.0283, seed 107 −0.0073; deviations (rest − seed) +0.0525, +0.0159, −0.0250; T = 0.0525;
max-deviation p = 0.5649 (primary), 0.5596 (stratified). No seed stands out on this outcome.
Seed 131 (descriptive): high-F4 set 357 forms, share F6 = 0 0.3081.

## Hypothesis tally

True: H1 (p 0.0020), H2 (seed 71 largest |δ|), H3 (δ_71 +0.0842 > 0), H4 (stratified p 0.0035), H5 (rebuilt p 0.0020), H6 (difference 0.0000), H7 (difference 0.0015).
False: **H8** (secondary p 0.5649, not < 0.05). **7 of 8 true.**

## Reading

- Seed 71's higher share of F6 = 0 forms at high F4 survives the correction for picking the outlier afterwards, in all three nulls (p 0.0020–0.0035).
- Together with #1507, the seed-71 difference is on the high-F4 side: the low-F4 share was not an outlier (p 0.0986), the high-F4 share is.
- Within the high-F4 sets, the correlation ρ(F4, F6) itself does not single out any seed; the difference is in how many high-F4 forms have no fixed point.
- What produces it is still open (#1501 ruled out pair types and edge counts).

## Deviations

None from the pre-registered procedure. Two implementation fixes were made before the affected results existed: the #1507 control initially continued #1505's generator
instead of starting a fresh `default_rng(11)` as #1507 did (it failed the control and was corrected), and a return-value unpacking error stopped the first rebuilt-unit run.

## Caveats

Three seeds, one four-node 3-input family. Seed 71's high-F4 set has 320 forms. Seed 131 is partial and descriptive only.

PyPhi: exact IIT 4.0, pinned at commit b78d0e342, run with /workspace/obgs-venv/bin/python. **Disclosure:** the environment uses a stub `graphillion` module (PyPhi imports it but the code paths used here never call it); it does not affect any Φ value. The gate (memoryless Φ = 2, sticky Φ = 0) and spot recomputes pass.
