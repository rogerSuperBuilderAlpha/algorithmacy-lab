# ergodic_n4_fifth_seed — pre-registered hypotheses

Written and committed before any seed-137 form is scored, before any code of this study exists, and before any five-seed statistic exists.
No seed-137 score exists anywhere in the lab.

## What I already know (disclosed)

From #1505, #1509 and #1514, four seeds, seed units:

| seed | unit forms | rho(F4, F6) | high-F4 (F4 >= 6.25) forms | high-F4 F6 = 0 share |
|---|---|---|---|---|
| 71 | 671 | -0.1436 | 320 | 0.3969 |
| 89 | 1,840 | -0.0457 | 938 | 0.3166 |
| 107 | 1,566 | -0.0112 | 808 | 0.3082 |
| 131 | 1,173 | -0.0736 | 593 | 0.3153 |

Four-seed max-deviation p (#1514): outcome A 0.0029 fixed primary, 0.0025 stratified, 0.0027 rebuilt; outcome B 0.0134, 0.0153, 0.0173.
Seed 131 was LIKE_OTHERS on A and INDETERMINATE on B.

## Questions

1. Score a fifth fresh seed, seed 137, to 1,500 triadic forms with the generator and rules of #1471/#1477/#1514.
2. Pre-register whether seed 137 looks like seed 71 or like the others, then redo both outlier calibrations (A: high-F4 F6 = 0 share; B: whole-range rho(F4, F6)) with five seeds.

No node feature, function class, loop-sign or basin statistic is used.

## (1) Scoring (the only step that runs PyPhi on forms)

- `python org_frontier/studies/ergodic_n4_fifth_seed/study.py --compute --jobs 2`, one process with a 2-worker pool, `/workspace/obgs-venv/bin/python`, exact IIT 4.0, PyPhi pinned at b78d0e342;
  `graphillion` is an import stub (disclosed in FINDINGS.md).
- Seed 137 is the next prime after 131 and has not been used for this family.
- Generator: `random.Random(137)`, four tables drawn uniformly from 0..255 per form, skipping specs already present in seeds 23, 37, 53, 71, 89, 107, 131 or already drawn (the #1477 rule with seed 131 added to the exclusion list). Chunks of 120 draws.
- **Resume:** if `results/seed137_stream.csv` exists, the generator is replayed from the start and the rows must equal the non-skipped draws (idx and spec) or the run stops; new rows continue from the next draw. Existing rows are not rescored.
- Stop when the seed has 1,500 triadic forms (Phi > 1e-6), at the first row that reaches it.
- If the 1-minute load average is above 20 between chunks, wait 60 seconds and re-check; no other guard except a 3-hour wall limit. If the limit is hit, the partial result is reported and the target is marked not reached.
- The CI check runs only `--quick`, which reanalyses the committed CSVs and scores nothing; its output carries no timing.

## (2) Units, statistics and nulls

- **Seed units (five seeds).** Seeds 71 and 89: common set of the OLD sample (71 + 89); seeds 107, 131 and 137: each the common set of its own sample.
  Common set = (F4, F9) cells with >= 30 forms of the sample, then F4 levels with >= 30 forms. Then split by seed and keep F4 levels with >= 30 forms of that seed.
  Expected 671 / 1,840 / 1,566 / 1,173 for seeds 71 / 89 / 107 / 131; the seed-137 unit size is reported.
- **Outcome A (high-F4 share, #1509):** q_s = share of F6 = 0 forms among unit forms with F4 >= 6.25 (8*F4 >= 50). delta_s = q_s - q_rest(s), rest = the other four seeds' high-F4 sets pooled; T_A = max_s |delta_s|.
- **Outcome B (#1505 headline):** b_s = rho(F4, F6) (Spearman) on the whole unit; delta_s = b_rest(s) - b_s (rest = the other four units pooled); T_B = max_s |delta_s|.
- **Nulls, 10,000 splits each, numpy `default_rng(11)`, one generator per null, both outcomes computed on each split, in this order:**
  1. **fixed units, primary:** the pooled unit forms are randomly partitioned into five pseudo-seeds with the real unit sizes;
  2. **fixed units, stratified sensitivity:** the same, within F4 level, in the counts each real seed has at that level (the generator continues from the primary run);
  3. **rebuilt units:** all triadic forms of the five seeds (877 + 2,110 + 1,800 + 1,500 + 1,500 expected) are partitioned into pseudo-seeds of the real triadic counts, and the unit rule is rebuilt inside each split
     (OLD = pseudo-seeds 1 + 2; pseudo-seeds 3, 4, 5 each its own common set). A split with a rebuilt unit of fewer than 3 forms, or with no forms at F4 >= 6.25, is skipped and counted.
- p = (1 + #{T_sim >= T_obs}) / (N + 1) for each outcome and null. Call: **OUTLIER** if p < 0.05, else NO_OUTLIER.
- **Seed-137 resemblance (per outcome):** x_71, x_oth (seeds 89 + 107 + 131 pooled) and x_137 are the seed values of the outcome (A: share; B: rho). Bootstrap: 2,000 resamples within seed units, `default_rng(11)`, order 71, 89, 107, 131, 137, percentile 95%.
  **LIKE_OTHERS** if |x_137 - x_oth| < |x_137 - x_71| and the interval of x_137 - x_oth includes 0 and the interval of x_137 - x_71 excludes 0;
  **LIKE_71** if |x_137 - x_71| < |x_137 - x_oth| and the interval of x_137 - x_71 includes 0 and the interval of x_137 - x_oth excludes 0; otherwise **INDETERMINATE**.
- Reported, not used for calls: unit sizes and high-F4 set sizes, per-seed shares and deviations with bootstrap intervals, the uncorrected p for seed 71's size, rebuilt unit sizes.

## Controls (must pass, else the run stops)

- Gate (memoryless triadic Phi = 2.000000, sticky dyadic Phi = 0.000000); PyPhi spot recompute of the first triadic row of seeds 71, 89, 107, 131 and 137; attractor count and basin entropy recomputed from spec equal the CSV for every triadic form; count - cycles = fixed points.
- No duplicate specs across seeds 23, 37, 53, 71, 89, 107, 131 and 137; the seed-137 rows replay from the generator in order.
- Seed units of 71 / 89 / 107 / 131 = 671 / 1,840 / 1,566 / 1,173; rho(F4, F6) -0.1436 / -0.0457 / -0.0112 / -0.0736; the unit rule rebuilt on the real triadic forms gives the real units of all five seeds.
- Four-seed reproduction (seeds 71, 89, 107, 131 only, same code path): fixed primary and stratified p for outcome A equal #1514's 0.0029 and 0.0025, and for outcome B equal #1514's 0.0134 and 0.0153; #1501's Gap_hi +0.0842 with sets 320 and 1,746.

## Hypotheses

- **H1.** Seed 137's high-F4 share (outcome A) is LIKE_OTHERS.
- **H2.** Seed 137's rho(F4, F6) (outcome B) is not LIKE_71 (LIKE_OTHERS or INDETERMINATE).
- **H3.** Five-seed outcome A, fixed primary: p < 0.05.
- **H4.** Five-seed outcome A: seed 71 has the largest |delta_s|.
- **H5.** Five-seed outcome A, fixed stratified: p < 0.05.
- **H6.** Five-seed outcome A, rebuilt units: p < 0.05.
- **H7.** Five-seed outcome B, fixed primary: p < 0.05.
- **H8.** Five-seed outcome B: seed 71 has the largest |delta_s|.
- **H9.** Five-seed outcome B: both the stratified and the rebuilt-unit p are < 0.05.
- **H10.** Five-seed outcome A, fixed primary: p <= 0.01.

## Predictions

Seed 137 is a fresh draw like 89, 107 and 131, which all sit near 0.31 on the high-F4 share, so I expect it to look like the others there; on rho the fourth seed was already between the groups, so I only predict that 137 is not like seed 71.
I expect H1, H2, H3, H4, H5, H6, H8 and H10 true, and H7 and H9 less sure (adding a fifth seed makes the maximum over seeds easier to reach by chance, and outcome B was already at p about 0.013-0.017).
