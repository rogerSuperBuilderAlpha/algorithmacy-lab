# ergodic_n4_fifth_seed — findings

**Status: RUN.** A fifth fresh seed, seed 137, is scored to its 1,500-triadic-form target. With five seeds, is seed 71 still an outlier in the high-F4 F6 = 0 share (#1509) and in ρ(F4, F6) (#1505), and does seed 137 look like seed 71 or like the others?
Pre-registered in [`hypotheses.md`](hypotheses.md) (pushed as commit `1a15c698`, before any seed-137 form was scored and before any code of this study existed). 1,644 seed-137 forms were scored with exact IIT 4.0 PyPhi, `--jobs 2` (`results/compute_output.txt`).
No node feature, function class, loop-sign or basin statistic is used.

**Answer: yes. Seed 71 stays an outlier with five seeds, on both outcomes. High-F4 F6 = 0 share: p = 0.0013 (fixed primary), 0.0011 (stratified), 0.0020 (rebuilt). ρ(F4, F6): p = 0.0090, 0.0068, 0.0089. All six calls are OUTLIER, and seed 71 has the largest deviation in both. Seed 137 looks like the other seeds on both outcomes (LIKE_OTHERS): high-F4 share 0.2813, ρ(F4, F6) +0.0015.**

## Scoring and controls (all PASS, `results/analyze_output.txt`)

- Seed 137: **1,500 triadic forms from 1,644 scored rows**. Generator `random.Random(137)`, same spec rule as #1477/#1514, skipping specs in seeds 23, 37, 53, 71, 89, 107, 131; no duplicate specs across those seeds and 137 (9,709 rows).
- Gate; 5/5 PyPhi spot recomputes (first triadic row of each seed); attractor counts and basin entropy recomputed from spec equal the CSV for all 7,787 triadic forms; count − cycles = fixed points.
- Seed units for 71 / 89 / 107 / 131 as in #1514: 671 / 1,840 / 1,566 / 1,173 forms, ρ(F4, F6) −0.1436 / −0.0457 / −0.0112 / −0.0736. Seed 137's own unit: 1,142 forms, 10 F4 levels, ρ +0.0015. The unit rule rebuilt on the real triadic forms gives [671, 1,840, 1,566, 1,173, 1,142].
- #1501 reproduced: high-F4 sets seed 71 320, others 1,746; Gap_hi +0.0842.
- Four-seed reproduction (#1514): A p 0.0029 / 0.0025; B p 0.0134 / 0.0153.

## Observed values

Bootstrap: 2,000 resamples within seed units, `default_rng(11)`. δ_s compares seed s with the other four seeds pooled.

**(A) High-F4 (F4 ≥ 6.25) share of F6 = 0 forms**

| seed | high-F4 forms | share [95%] | rest | δ = seed − rest [95%] |
|---|---|---|---|---|
| 71 | 320 | 0.3969 [0.3471, 0.4520] | 0.3070 | +0.0899 [+0.0382, +0.1455] |
| 89 | 938 | 0.3166 [0.2862, 0.3466] | 0.3155 | +0.0011 [−0.0344, +0.0371] |
| 107 | 808 | 0.3082 [0.2785, 0.3383] | 0.3184 | −0.0102 [−0.0467, +0.0259] |
| 131 | 593 | 0.3153 [0.2803, 0.3542] | 0.3160 | −0.0006 [−0.0410, +0.0407] |
| 137 | 583 | 0.2813 [0.2452, 0.3180] | 0.3234 | −0.0421 [−0.0827, +0.0001] |

**(B) ρ(F4, F6), whole range of each unit**

| seed | unit | ρ [95%] | δ = rest − seed [95%] |
|---|---|---|---|
| 71 | 671 | −0.1436 [−0.2140, −0.0754] | +0.1112 [+0.0382, +0.1849] |
| 89 | 1,840 | −0.0457 [−0.0888, +0.0012] | +0.0042 [−0.0485, +0.0557] |
| 107 | 1,566 | −0.0112 [−0.0631, +0.0356] | −0.0425 [−0.0969, +0.0126] |
| 131 | 1,173 | −0.0736 [−0.1303, −0.0169] | +0.0379 [−0.0237, +0.1002] |
| 137 | 1,142 | +0.0015 [−0.0560, +0.0600] | −0.0536 [−0.1178, +0.0091] |

T_A = 0.0899 and T_B = 0.1112; seed 71 has the largest |δ| in both.

**Does seed 137 look like seed 71 or like the others?** (rule fixed in hypotheses.md; others = seeds 89 + 107 + 131 pooled)

- (A) 137 − others −0.0321 [−0.0725, +0.0102]; 137 − 71 −0.1156 [−0.1794, −0.0519] → **LIKE_OTHERS**.
- (B) 137 − others +0.0421 [−0.0209, +0.1079]; 137 − 71 +0.1451 [+0.0550, +0.2334] → **LIKE_OTHERS**.

## Calibration (10,000 splits each, `default_rng(11)`, order: fixed primary, fixed stratified, rebuilt)

| null | outcome | p | splits with T ≥ T_obs | null T median | null T 95th percentile | call |
|---|---|---|---|---|---|---|
| fixed units, primary | A | **0.0013** | 12 | 0.0311 | 0.0571 | OUTLIER |
| fixed units, stratified by F4 | A | **0.0011** | 10 | 0.0315 | 0.0572 | OUTLIER |
| rebuilt units | A | **0.0020** | 19 | 0.0330 | 0.0586 | OUTLIER |
| fixed units, primary | B | **0.0090** | 89 | 0.0478 | 0.0875 | OUTLIER |
| fixed units, stratified by F4 | B | **0.0068** | 67 | 0.0479 | 0.0869 | OUTLIER |
| rebuilt units | B | **0.0089** | 88 | 0.0499 | 0.0897 | OUTLIER |

Rebuilt units: 7,787 triadic forms split into 877 / 2,110 / 1,800 / 1,500 / 1,500; none skipped. Rebuilt unit sizes (median, range over splits): pseudo-seed 1 706 (630–779), 2 1,838 (1,744–1,922), 3 1,482 (1,348–1,585), 4 1,152 (1,028–1,277), 5 1,152 (1,025–1,282).
Uncorrected p for seed 71's size (outcome A): 0.0012 primary, 0.0011 stratified.

## Hypothesis tally

**10 of 10 true:** H1 (137 LIKE_OTHERS on A), H2 (137 not LIKE_71 on B; it is LIKE_OTHERS), H3 (A primary p 0.0013 < 0.05), H4 (71 largest |δ| on A), H5 (A stratified 0.0011), H6 (A rebuilt 0.0020), H7 (B primary 0.0090), H8 (71 largest |δ| on B), H9 (B stratified 0.0068 and rebuilt 0.0089 both < 0.05), H10 (A primary p ≤ 0.01).
H7 and H9 were the two predictions marked less sure.

## Reading

- The fifth seed did not produce a second seed-71-like batch. On both outcomes it joins seeds 89, 107 and 131, and on ρ it is the weakest of the five (+0.0015).
- With five seeds the seed-71 outlier is, if anything, sharper: outcome A p 0.0029 (#1514, four seeds) → 0.0013; outcome B p 0.0134 → 0.0090 (fixed primary). Seed 71's deviation on A grew from +0.0835 to +0.0899 because the pooled rest now includes seed 137's lower share.
- Across the four seeds other than 71, the high-F4 share runs from 0.2813 to 0.3166, against 0.3969 for seed 71. One seed out of five stands apart.
- Nothing here says what produces the seed-71 pattern.

## Deviations

None from the pre-registered procedure. The scoring log records no load pause (load stayed below 20).

## Caveats

Five seeds, one four-node 3-input family. Seed 71's high-F4 set has 320 forms, and the outlier calls are for the seed's overall difference, not a cause.

PyPhi: exact IIT 4.0, pinned at commit b78d0e342, run with /workspace/obgs-venv/bin/python. **Disclosure:** the environment uses a stub `graphillion` module (PyPhi imports it but the code paths used here never call it); it does not affect any Φ value. The gate (memoryless Φ = 2, sticky Φ = 0) and spot recomputes pass.
