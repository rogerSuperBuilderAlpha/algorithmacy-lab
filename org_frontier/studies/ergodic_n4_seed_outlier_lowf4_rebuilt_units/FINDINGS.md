# ergodic_n4_seed_outlier_lowf4_rebuilt_units — findings

**Status: RUN.** (1) Is any seed an outlier on the low-F4 side (F4 ≤ 5.75)? (2) Does #1505's calibration survive when the seed-unit rule is rebuilt inside each null split?
Pre-registered in [`hypotheses.md`](hypotheses.md) (commit `1885741d`, before any code). No new scoring: streams copied unchanged from #1469 (seeds 71, 89), #1471 (seed 107) and #1477 (seed 131).
No node-level, loop-sign or basin statistic is used.

**Answer: (1) no seed is an outlier on the low-F4 side: max-deviation p = 0.0986 (primary) and 0.1053 (stratified), NO_OUTLIER. Seed 71 is the most extreme there too, with fewer F6 = 0 forms (δ = −0.0564 [−0.1152, +0.0057]), but not beyond chance. (2) yes: rebuilding the unit rule inside each split gives p = 0.0073, against #1505's 0.0074, so #1505's NOT_CHANCE stands.**

## Units and controls (all PASS, `results/analyze_output.txt`)

- Seed units as in #1482–#1505: seed 71 671, seed 89 1,840, seed 107 1,566 forms; pool 4,077.
- Gate; 4/4 PyPhi spot recomputes; 5,780 triadic forms recomputed from spec; count − cycles = fixed points; no duplicate specs across the four seeds.
- #1494–#1505 reproduced: ρ(F4, F6) −0.1436 / −0.0457 / −0.0112; others −0.0296; G +0.1141; F6 = 0 counts 214 and 997.
- The unit rule rebuilt on the real triadic forms gives the real seed units (671 / 1,840 / 1,566).
- #1505 null reproduced with the same generator: primary p_max 0.0074, stratified 0.0056; T_obs 0.1141.

## (1) Low-F4 calibration

Outcome q_s = share of F6 = 0 forms in the seed's low-F4 set; δ_s = q_s − q_rest(s); T_low = max |δ_s|. Bootstrap: 2,000 resamples within seed units, `default_rng(11)`.

| seed | low-F4 forms | share F6 = 0 [95%] | rest | δ = seed − rest [95%] |
|---|---|---|---|---|
| 71 | 231 | 0.2165 [0.1632, 0.2724] | 0.2729 | −0.0564 [−0.1152, +0.0057] |
| 89 | 658 | 0.2660 [0.2302, 0.3002] | 0.2618 | +0.0042 [−0.0436, +0.0509] |
| 107 | 533 | 0.2814 [0.2450, 0.3192] | 0.2531 | +0.0283 [−0.0208, +0.0775] |

T_low = 0.0564; seed 71 has the largest |δ|.

| null (10,000 partitions) | p_low | partitions with T ≥ T_low | null T median | null T 95th percentile | uncorrected p (size-671 pseudo-seed) |
|---|---|---|---|---|---|
| primary, unstratified | **0.0986** | 985 | 0.0301 | 0.0643 | 0.0744 |
| sensitivity, stratified by F4 | **0.1053** | 1,052 | 0.0306 | 0.0637 | 0.0824 |

Call: **NO_OUTLIER**.

Secondary outcome, ρ(F4, F6) within the low-F4 sets: seed 71 +0.0046, seed 89 −0.0257, seed 107 −0.0004; deviations −0.0192, +0.0281, −0.0167; T = 0.0281;
max-deviation p = 0.8915 (primary), 0.8903 (stratified). No seed stands out.
Seed 131 (descriptive): low-F4 set 159 forms, share F6 = 0 0.1950.

## (2) Rebuilt-unit robustness of #1505

Pool: all 4,787 triadic forms of seeds 71, 89 and 107, split into pseudo-seeds of 877, 2,110 and 1,800 triadic forms. Inside each split the unit rule is rebuilt:
OLD = pseudo-seeds 1 + 2, FRESH = pseudo-seed 3; (F4, F9) cells with ≥ 30 forms, then F4 levels with ≥ 30; split by pseudo-seed and keep levels with ≥ 30 forms of it.
10,000 splits, `default_rng(11)`; none skipped.

Rebuilt unit sizes: pseudo-seed 1 (real 671) median 705, range 646–786; pseudo-seed 2 (real 1,840) median 1,842, range 1,774–1,902; pseudo-seed 3 (real 1,566) median 1,487, range 1,347–1,589.

| check | T_obs | p | call |
|---|---|---|---|
| ρ(F4, F6) max-deviation, rebuilt units | 0.1141 | **0.0073** (72 of 10,000) | NOT_CHANCE |
| #1505 fixed units, primary | 0.1141 | 0.0074 | NOT_CHANCE |
| low-F4 share max-deviation, rebuilt units | 0.0564 | 0.1008 (1,007 of 10,000) | NO_OUTLIER |

|p_rebuilt − 0.0074| = 0.0001. Null T median 0.0408, 95th percentile 0.0864. The most extreme pseudo-seed is the first (size 877) in 0.485 of splits.

## Hypothesis tally

True: H1 (p_low 0.0986), H2 (seed 71 largest |δ| at low F4), H3 (δ_71 −0.0564 < 0), H4 (stratified p_low 0.1053), H5 (p_rebuilt 0.0073), H6 (difference 0.0001),
H7 (both low-F4 calls NO_OUTLIER), H8 (secondary p 0.8915). **8 of 8 true.**

## Reading

- On the low-F4 side seed 71 does have fewer F6 = 0 forms than the other two seeds (−0.0564), but the max-deviation calibration does not separate it from chance (p about 0.10),
  and its bootstrap interval includes 0. So seed 71's distinctiveness is not established on the low-F4 side; the calibrated difference in #1505 is the whole-range ρ(F4, F6).
- Holding the unit rule fixed inside the null splits did not matter: rebuilding it gives essentially the same p (0.0073 vs 0.0074).
- The low-F4 NO_OUTLIER call is also unchanged by rebuilding the units (0.1008).

## Deviations

None from the pre-registered procedure.

## Caveats

Three seeds, one four-node 3-input family. The low-F4 sets are small (seed 71: 231 forms). Seed 131 is partial and descriptive only.
In the rebuilt-unit null the observed T_obs comes from the real units, while simulated units vary in size.

PyPhi: exact IIT 4.0, pinned at commit b78d0e342, run with /workspace/obgs-venv/bin/python. **Disclosure:** the environment uses a stub `graphillion` module (PyPhi imports it but the code paths used here never call it); it does not affect any Φ value. The gate (memoryless Φ = 2, sticky Φ = 0) and spot recomputes pass.
