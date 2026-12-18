# ergodic_n4_sixth_seed — findings

**Status: RUN.** A sixth fresh seed, seed 139, is scored to its 1,500-triadic-form target. With six seeds, is seed 71 still an outlier in the high-F4 F6 = 0 share (#1509) and in ρ(F4, F6) (#1505), what happens without seed 71, and does seed 139 look like seed 71 or like the others?
Pre-registered in [`hypotheses.md`](hypotheses.md) (pushed as commit `b98fd012`, before any seed-139 form was scored and before any code of this study existed). 1,669 seed-139 forms were scored with exact IIT 4.0 PyPhi, `--jobs 2` (`results/compute_output.txt`).
No node feature, function class, loop-sign or basin statistic is used, and the sia early stop is not studied.

**Answer: seed 71 is still the one outlier with six seeds, on both outcomes, and without it nothing stands out. High-F4 F6 = 0 share: p = 0.0008 (fixed primary), 0.0010 (stratified), 0.0013 (rebuilt). ρ(F4, F6): p = 0.0061, 0.0050, 0.0064. All six calls are OUTLIER, and seed 71 has the largest deviation in both. Without seed 71 (five seeds) all six calls are NO_OUTLIER (A p 0.5519 / 0.5561 / 0.6284; B p 0.3324 / 0.3297 / 0.3953). Seed 139 looks like the other seeds on both outcomes (LIKE_OTHERS): high-F4 share 0.2896, ρ(F4, F6) −0.0176.**

## Scoring and controls (all PASS, `results/analyze_output.txt`)

- Seed 139: **1,500 triadic forms from 1,669 scored rows**. Generator `random.Random(139)`, same spec rule as #1477/#1519, skipping specs in seeds 23, 37, 53, 71, 89, 107, 131, 137 (none skipped in the run); no duplicate specs across those seeds and 139 (11,378 rows).
- Gate; 6/6 PyPhi spot recomputes (first triadic row of each seed); attractor counts and basin entropy recomputed from spec equal the CSV for all 9,287 triadic forms; count − cycles = fixed points; seed-139 rows replay from the generator in order.
- Seed units for 71 / 89 / 107 / 131 / 137 as in #1519: 671 / 1,840 / 1,566 / 1,173 / 1,142 forms, ρ(F4, F6) −0.1436 / −0.0457 / −0.0112 / −0.0736 / +0.0015. Seed 139's own unit: 1,067 forms, 9 F4 levels, ρ −0.0176. The unit rule rebuilt on the real triadic forms gives [671, 1,840, 1,566, 1,173, 1,142, 1,067].
- #1519 reproduced with the same code path (five seeds 71 to 137): A p 0.0013 / 0.0011, B p 0.0090 / 0.0068.
- #1527 and #1532 reproduced: four seeds without seed 71 (89, 107, 131, 137), fixed primary A p 0.3347, B p 0.3006; units rebuilt with each seed its own sample 1,815 / 1,566 / 1,173 / 1,142.

## Observed values (six seeds)

Bootstrap: 2,000 resamples within seed units, `default_rng(11)`. δ_s compares seed s with the other five seeds pooled.

**(A) High-F4 (F4 ≥ 6.25) share of F6 = 0 forms**

| seed | high-F4 forms | share [95%] | rest | δ = seed − rest [95%] |
|---|---|---|---|---|
| 71 | 320 | 0.3969 [0.3460, 0.4498] | 0.3041 | +0.0928 [+0.0385, +0.1470] |
| 89 | 938 | 0.3166 [0.2854, 0.3454] | 0.3103 | +0.0064 [−0.0292, +0.0407] |
| 107 | 808 | 0.3082 [0.2780, 0.3375] | 0.3128 | −0.0046 [−0.0391, +0.0304] |
| 131 | 593 | 0.3153 [0.2788, 0.3533] | 0.3112 | +0.0042 [−0.0347, +0.0445] |
| 137 | 583 | 0.2813 [0.2455, 0.3158] | 0.3173 | −0.0360 [−0.0739, +0.0029] |
| 139 | 587 | 0.2896 [0.2535, 0.3248] | 0.3159 | −0.0262 [−0.0674, +0.0135] |

**(B) ρ(F4, F6), whole range of each unit**

| seed | unit | ρ [95%] | δ = rest − seed [95%] |
|---|---|---|---|
| 71 | 671 | −0.1436 [−0.2151, −0.0748] | +0.1142 [+0.0410, +0.1903] |
| 89 | 1,840 | −0.0457 [−0.0926, +0.0011] | +0.0096 [−0.0424, +0.0628] |
| 107 | 1,566 | −0.0112 [−0.0644, +0.0368] | −0.0348 [−0.0889, +0.0208] |
| 131 | 1,173 | −0.0736 [−0.1313, −0.0166] | +0.0418 [−0.0203, +0.1085] |
| 137 | 1,142 | +0.0015 [−0.0572, +0.0612] | −0.0470 [−0.1102, +0.0170] |
| 139 | 1,067 | −0.0176 [−0.0773, +0.0407] | −0.0251 [−0.0903, +0.0393] |

T_A = 0.0928 and T_B = 0.1142; seed 71 has the largest |δ| in both. Pooling the ordinary seeds 89, 107, 131, 137 and 139 gives a high-F4 share of 0.3041 and ρ −0.0294.

**Does seed 139 look like seed 71 or like the others?** (rule fixed in hypotheses.md; others = seeds 89 + 107 + 131 + 137 pooled)

- (A) 139 − others −0.0174 [−0.0580, +0.0221]; 139 − 71 −0.1073 [−0.1710, −0.0425] → **LIKE_OTHERS**.
- (B) 139 − others +0.0148 [−0.0515, +0.0785]; 139 − 71 +0.1260 [+0.0346, +0.2250] → **LIKE_OTHERS**.

## Calibration (10,000 splits each, `default_rng(11)`, order: fixed primary, fixed stratified, rebuilt)

**Six seeds (71, 89, 107, 131, 137, 139)**

| null | outcome | p | splits with T ≥ T_obs | null T median | null T 95th percentile | call |
|---|---|---|---|---|---|---|
| fixed units, primary | A | **0.0008** | 7 | 0.0328 | 0.0574 | OUTLIER |
| fixed units, stratified by F4 | A | **0.0010** | 9 | 0.0330 | 0.0572 | OUTLIER |
| rebuilt units | A | **0.0013** | 12 | 0.0338 | 0.0586 | OUTLIER |
| fixed units, primary | B | **0.0061** | 60 | 0.0505 | 0.0879 | OUTLIER |
| fixed units, stratified by F4 | B | **0.0050** | 49 | 0.0505 | 0.0861 | OUTLIER |
| rebuilt units | B | **0.0064** | 63 | 0.0538 | 0.0912 | OUTLIER |

Rebuilt units: 9,287 triadic forms split into 877 / 2,110 / 1,800 / 1,500 / 1,500 / 1,500; none skipped. Rebuilt unit sizes (median, range over splits): pseudo-seed 1 708 (635–771), 2 1,835 (1,751–1,938), 3 1,472 (1,326–1,579), 4 1,145 (1,001–1,271), 5 1,144 (983–1,275), 6 1,145 (1,010–1,272).

**Without seed 71 (89, 107, 131, 137, 139)**

| null | outcome | p | splits with T ≥ T_obs | null T median | null T 95th percentile | call |
|---|---|---|---|---|---|---|
| fixed units, primary | A | **0.5519** | 5,519 | 0.0288 | 0.0511 | NO_OUTLIER |
| fixed units, stratified by F4 | A | **0.5561** | 5,561 | 0.0283 | 0.0503 | NO_OUTLIER |
| rebuilt units | A | **0.6284** | 6,284 | 0.0291 | 0.0517 | NO_OUTLIER |
| fixed units, primary | B | **0.3324** | 3,323 | 0.0455 | 0.0790 | NO_OUTLIER |
| fixed units, stratified by F4 | B | **0.3297** | 3,296 | 0.0450 | 0.0797 | NO_OUTLIER |
| rebuilt units | B | **0.3953** | 3,952 | 0.0484 | 0.0873 | NO_OUTLIER |

Observed T without seed 71: fixed units T_A 0.0273 (largest |δ| seed 137), T_B 0.0533 (seed 131); rebuilt units T_A 0.0255 (seed 137), T_B 0.0537 (seed 131). Fixed-unit A shares 0.3166 / 0.3082 / 0.3153 / 0.2813 / 0.2896 and ρ −0.0457 / −0.0112 / −0.0736 / +0.0015 / −0.0176 (seeds 89 to 139); rebuilt units 1,815 / 1,566 / 1,173 / 1,142 / 1,067 (seed 89's A 0.3111, ρ −0.0447). Rebuilt: 8,410 triadic forms split into 2,110 / 1,800 / 1,500 / 1,500 / 1,500, none skipped, each pseudo-seed its own sample because the set does not contain seed 71.

## Hypothesis tally

**13 of 13 true; no refutation in this study.** H1 (139 share 0.2896 in [0.27, 0.35]), H2 (below 0.352), H3 (A LIKE_OTHERS), H4 (139 ρ −0.0176 in [−0.10, +0.04]), H5 (B not LIKE_71; it is LIKE_OTHERS), H6 (six-seed A primary 0.0008), H7 (71 largest |δ| on A), H8 (B primary 0.0061), H9 (71 largest |δ| on B), H10 (A stratified 0.0010 and rebuilt 0.0013), H11 (without 71, A primary 0.5519 ≥ 0.05), H12 (without 71, B primary 0.3324 ≥ 0.05), H13 (A primary ≤ 0.01).
H4, H9 and H12 were the predictions marked less sure.

## Reading

- The sixth seed did not produce a second seed-71-like batch. On both outcomes it joins seeds 89, 107, 131 and 137; its high-F4 share (0.2896) is the second lowest of the six.
- The seed-71 outlier is sharper again with six seeds: outcome A p 0.0013 (#1519, five seeds) → 0.0008; outcome B p 0.0090 → 0.0061 (fixed primary). Seed 71's deviation on A grew from +0.0899 to +0.0928 because the pooled rest now includes seed 139's lower share.
- Across the five seeds other than 71, the high-F4 share runs from 0.2813 to 0.3166, against 0.3969 for seed 71. One seed out of six stands apart, and without it the largest deviation among the other five (0.0273 on A) is well inside what random batches produce (null 95th percentile 0.0511).
- Nothing here says what produces the seed-71 pattern.

## Deviations

None from the pre-registered procedure. The scoring log records no load pause (load stayed below 20). Two extra controls beyond the pre-registered list were added to `study.py` (the #1527 four-seed fixed primary reproduction and the #1532 unit rebuild without seed 71); both pass and neither changes any call.
The CI quick run takes about 9 to 10 minutes on the box (timeout 1,800 s).

## Caveats

Six seeds, one four-node 3-input family. Seed 71's high-F4 set has 320 forms, and the outlier calls are for the seed's overall difference, not a cause. The without-seed-71 test was chosen because earlier leave-one-out results (#1527, #1532) pointed to seed 71; it is a follow-up on the same data, and a fresh seed 139 now sits on the ordinary side.

PyPhi: exact IIT 4.0, pinned at commit b78d0e342, run with /workspace/obgs-venv/bin/python. **Disclosure:** the environment uses a stub `graphillion` module (PyPhi imports it but the code paths used here never call it); it does not affect any Φ value. The gate (memoryless Φ = 2, sticky Φ = 0) and spot recomputes pass.
