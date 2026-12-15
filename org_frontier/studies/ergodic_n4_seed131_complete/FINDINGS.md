# ergodic_n4_seed131_complete — findings

**Status: RUN.** Seed 131 is now scored to its 1,500-triadic-form target. With four seeds, is seed 71 still an outlier in the high-F4 F6 = 0 share (#1509) and in ρ(F4, F6) (#1505), and does seed 131 look like seed 71 or like the others?
Pre-registered in [`hypotheses.md`](hypotheses.md) (pushed as commit `7db0d8ec`, before any new form was scored and before `study.py` was run). Seed 131 was resumed from the 1,080 rows committed in #1477 (not rescored); 545 new forms were scored with exact IIT 4.0 PyPhi, `--jobs 2`.
No node feature, function class, loop-sign or basin statistic is used.

**Answer: yes. Seed 71 stays an outlier with seed 131 added, on both outcomes. High-F4 F6 = 0 share: p = 0.0029 (fixed primary), 0.0025 (stratified), 0.0027 (rebuilt). ρ(F4, F6): p = 0.0134, 0.0153, 0.0173. All six calls are OUTLIER, and seed 71 has the largest deviation in both. On the high-F4 share seed 131 looks like the other seeds (LIKE_OTHERS). On ρ(F4, F6) it sits between (−0.0736) and the data cannot say which group it resembles (INDETERMINATE).**

## New scoring and controls (all PASS, `results/analyze_output.txt`)

- Seed 131 reached **1,500 triadic forms from 1,625 scored rows** (1,080 old rows replayed from the generator and equal to the #1477 rows; 545 new). Generator `random.Random(131)`, same spec rule as #1471/#1477; no duplicate specs across seeds 23, 37, 53, 71, 89, 107, 131 (8,065 rows).
- Gate; 4/4 PyPhi spot recomputes (first triadic row of seeds 71, 89, 107, 131); attractor counts and basin entropy recomputed from spec equal the CSV for all 6,287 triadic forms; count − cycles = fixed points.
- Seed units for 71 / 89 / 107 as in #1482–#1509: 671 / 1,840 / 1,566 forms, ρ(F4, F6) −0.1436 / −0.0457 / −0.0112. Seed 131's own unit: 1,173 forms, 10 F4 levels, ρ −0.0736. The unit rule rebuilt on the real triadic forms gives [671, 1,840, 1,566, 1,173].
- #1501 reproduced: high-F4 sets seed 71 320, others 1,746; Gap_hi +0.0842.
- Three-seed reproduction: #1505 p 0.0074 / 0.0056; #1509 p 0.0020 / 0.0035.

## Observed values

Bootstrap: 2,000 resamples within seed units, `default_rng(11)`. δ_s compares seed s with the other three seeds pooled.

**(A) High-F4 (F4 ≥ 6.25) share of F6 = 0 forms**

| seed | high-F4 forms | share [95%] | rest | δ = seed − rest [95%] |
|---|---|---|---|---|
| 71 | 320 | 0.3969 [0.3445, 0.4522] | 0.3134 | +0.0835 [+0.0273, +0.1447] |
| 89 | 938 | 0.3166 [0.2876, 0.3461] | 0.3271 | −0.0105 [−0.0463, +0.0262] |
| 107 | 808 | 0.3082 [0.2756, 0.3388] | 0.3301 | −0.0219 [−0.0586, +0.0169] |
| 131 | 593 | 0.3153 [0.2784, 0.3534] | 0.3258 | −0.0104 [−0.0508, +0.0321] |

**(B) ρ(F4, F6), whole range of each unit**

| seed | unit | ρ [95%] | δ = rest − seed [95%] |
|---|---|---|---|
| 71 | 671 | −0.1436 [−0.2169, −0.0707] | +0.1030 [+0.0277, +0.1838] |
| 89 | 1,840 | −0.0457 [−0.0907, +0.0014] | −0.0101 [−0.0669, +0.0436] |
| 107 | 1,566 | −0.0112 [−0.0596, +0.0388] | −0.0594 [−0.1177, −0.0011] |
| 131 | 1,173 | −0.0736 [−0.1316, −0.0148] | +0.0277 [−0.0371, +0.0948] |

T_A = 0.0835 and T_B = 0.1030; seed 71 has the largest |δ| in both.

**Does seed 131 look like seed 71 or like the others?** (rule fixed in hypotheses.md)

- (A) 131 − others (89 + 107) +0.0026 [−0.0382, +0.0466]; 131 − 71 −0.0815 [−0.1456, −0.0154] → **LIKE_OTHERS**.
- (B) 131 − others −0.0441 [−0.1122, +0.0210]; 131 − 71 +0.0700 [−0.0190, +0.1628] → **INDETERMINATE**. The point estimate (−0.0736) lies between seed 71 (−0.1436) and seeds 89 + 107 (−0.0296), and both intervals include or nearly include the other side.

## Calibration (10,000 splits each, `default_rng(11)`, order: fixed primary, fixed stratified, rebuilt)

| null | outcome | p | splits with T ≥ T_obs | null T median | null T 95th percentile | call |
|---|---|---|---|---|---|---|
| fixed units, primary | A | **0.0029** | 28 | 0.0292 | 0.0562 | OUTLIER |
| fixed units, stratified by F4 | A | **0.0025** | 24 | 0.0302 | 0.0569 | OUTLIER |
| rebuilt units | A | **0.0027** | 26 | 0.0307 | 0.0583 | OUTLIER |
| fixed units, primary | B | **0.0134** | 133 | 0.0443 | 0.0857 | OUTLIER |
| fixed units, stratified by F4 | B | **0.0153** | 152 | 0.0449 | 0.0865 | OUTLIER |
| rebuilt units | B | **0.0173** | 172 | 0.0466 | 0.0885 | OUTLIER |

Rebuilt units: 6,287 triadic forms split into 877 / 2,110 / 1,800 / 1,500; none skipped. Rebuilt unit sizes (median, range over splits): pseudo-seed 1 707 (641–773), 2 1,842 (1,762–1,917), 3 1,490 (1,351–1,604), 4 1,149 (1,011–1,274).
Uncorrected p for seed 71's size (outcome A): 0.0027 primary, 0.0023 stratified.

## Hypothesis tally

**10 of 10 true:** H1 (131 LIKE_OTHERS on A), H2 (131 not LIKE_71 on B; it is INDETERMINATE), H3 (A primary p 0.0029 < 0.05), H4 (71 largest |δ| on A), H5 (A stratified 0.0025), H6 (A rebuilt 0.0027), H7 (B primary 0.0134), H8 (71 largest |δ| on B), H9 (B stratified 0.0153 and rebuilt 0.0173 both < 0.05), H10 (A primary p ≤ 0.01).
H7 and H9 were the two predictions marked less sure.

## Reading

- Adding a fourth seed did not dilute the seed-71 result. On the high-F4 share, seed 131 matches seeds 89 and 107 (0.3153 against 0.3127) and the outlier p stays near 0.003 (#1509: 0.0020).
- On ρ(F4, F6), the outlier p loosened from 0.0074 (#1505) to 0.0134, still under 0.05. Seed 131's ρ (−0.0736) is weaker than seed 71's but more negative than seeds 89 and 107, so this outcome is less sharply seed-71-only than the share.
- The earlier descriptive seed-131 share (0.3081 on a 357-form partial set) was close to its final value (0.3153 on 593).
- Nothing here says what produces the seed-71 pattern.

## Deviations

None from the pre-registered procedure. The scoring pauses for load above 20 happened as specified (the compute log records them). One text fix: the commit named in the `study.py` docstring was the local hash of the hypotheses commit (`6e45ab1d`); it now names the hash on the pushed branch (`7db0d8ec`). It does not change any output.

## Caveats

Four seeds, one four-node 3-input family. Seed 71's high-F4 set has 320 forms, and the outlier calls are for the seed's overall difference, not a cause.

PyPhi: exact IIT 4.0, pinned at commit b78d0e342, run with /workspace/obgs-venv/bin/python. **Disclosure:** the environment uses a stub `graphillion` module (PyPhi imports it but the code paths used here never call it); it does not affect any Φ value. The gate (memoryless Φ = 2, sticky Φ = 0) and spot recomputes pass.
