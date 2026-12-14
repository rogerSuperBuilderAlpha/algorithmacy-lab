# ergodic_n4_seed131_complete — pre-registered hypotheses

Written and committed before any new seed-131 form is scored and before any four-seed statistic exists. Nothing in this file uses a score that does not already
sit in #1477's committed `seed131_stream.csv` (1,080 scored forms, 993 triadic).

## What I already know about seed 131 (disclosed)

From #1494, #1507 and #1509, on the **partial** seed 131 (993 triadic forms): own common set 612 forms, ρ(F4, F6) = −0.0638 [−0.1386, +0.0161] (−0.0897 on all 993 triadic forms);
high-F4 set (F4 ≥ 6.25) 357 forms with F6 = 0 share 0.3081; low-F4 set 159 forms with share 0.1950. The other seeds: ρ(F4, F6) −0.1436 (71), −0.0457 (89), −0.0112 (107);
high-F4 F6 = 0 share 0.3969 (71), 0.3166 (89), 0.3082 (107). The 507 or so new triadic forms scored here have not been seen.

## Questions

1. Finish seed 131 to its 1,500-triadic-form target with the generator and rules of #1471/#1477, resuming from the existing 1,080 scored forms.
2. With four seeds, does the high-F4 max-deviation calibration (#1509) and the #1505 headline (whole-range ρ(F4, F6)) still single out seed 71, and does seed 131 look like seed 71 or like the others?

No node feature, function class, loop-sign or basin statistic is used.

## (1) Scoring (the only step that runs PyPhi on forms)

- `python org_frontier/studies/ergodic_n4_seed131_complete/study.py --compute --jobs 2`, one process with a 2-worker pool, `/workspace/obgs-venv/bin/python`, exact IIT 4.0, PyPhi pinned at b78d0e342;
  `graphillion` is an import stub (disclosed in FINDINGS.md).
- Generator: `random.Random(131)`, four tables drawn uniformly from 0..255 per form, skipping specs already present in seeds 23, 37, 53, 71, 89, 107 or already drawn (as #1477). Chunks of 120 draws.
- **Resume:** the generator is replayed from the start; the first 1,080 non-skipped draws must equal the 1,080 committed rows (idx and spec) or the run stops. New rows continue from the next draw.
  The committed 1,080 rows are not rescored.
- Stop when the seed has 1,500 triadic forms (Φ > 1e-6), at the first row that reaches it, as #1477's code.
- If the 1-minute load average is above 20 between chunks, wait 60 seconds and re-check; no other guard except a 3-hour wall limit. If the limit is hit the partial result is reported and the target is marked not reached.
- The CI check runs only `--quick`, which reanalyses the committed CSVs and scores nothing; its output carries no timing.

## (2) Units, statistics and nulls

- **Seed units (four seeds).** Seeds 71 and 89: common set of the OLD sample (71 + 89); seed 107: common set of its own sample; seed 131: common set of its own sample (the rule of #1494 and #1507).
  Common set = (F4, F9) cells with ≥ 30 forms of the sample, then F4 levels with ≥ 30 forms. Then split by seed and keep F4 levels with ≥ 30 forms of that seed.
  Expected 671 / 1,840 / 1,566 for seeds 71 / 89 / 107; the seed-131 unit size is reported.
- **Outcome A (high-F4 share, #1509):** q_s = share of F6 = 0 forms among unit forms with F4 ≥ 6.25 (8·F4 ≥ 50). δ_s = q_s − q_rest(s), rest = the other three seeds' high-F4 sets pooled; T_A = max_s |δ_s|.
- **Outcome B (#1505 headline):** b_s = ρ(F4, F6) (Spearman) on the whole unit; δ_s = b_rest(s) − b_s (rest = the other three units pooled); T_B = max_s |δ_s|.
- **Nulls, 10,000 splits each, numpy `default_rng(11)`, one generator per null, both outcomes computed on each split, in this order:**
  1. **fixed units, primary:** the pooled unit forms are randomly partitioned into four pseudo-seeds with the real unit sizes;
  2. **fixed units, stratified sensitivity:** the same, within F4 level, in the counts each real seed has at that level (the generator continues from the primary run, as #1505/#1509);
  3. **rebuilt units:** all triadic forms of the four seeds (877 + 2,110 + 1,800 + 1,500 expected) are partitioned into pseudo-seeds of the real triadic counts, and the unit rule is rebuilt inside each split
     (OLD = pseudo-seeds 1 + 2, FRESH = pseudo-seed 3, FRESH2 = pseudo-seed 4, each its own common set). A split with a rebuilt unit of fewer than 3 forms, or with no forms at F4 ≥ 6.25, is skipped and counted.
- p = (1 + #{T_sim ≥ T_obs}) / (N + 1) for each outcome and null. Call: **OUTLIER** if p < 0.05, else NO_OUTLIER.
- **Seed-131 resemblance (per outcome):** x_71, x_oth (seeds 89 + 107 pooled) and x_131 are the seed values of the outcome (A: share; B: ρ). Bootstrap: 2,000 resamples within seed units, `default_rng(11)`, order 71, 89, 107, 131, percentile 95%.
  **LIKE_OTHERS** if |x_131 − x_oth| < |x_131 − x_71| and the interval of x_131 − x_oth includes 0 and the interval of x_131 − x_71 excludes 0;
  **LIKE_71** if |x_131 − x_71| < |x_131 − x_oth| and the interval of x_131 − x_71 includes 0 and the interval of x_131 − x_oth excludes 0; otherwise **INDETERMINATE**.
- Reported, not used for calls: unit sizes and high-F4 set sizes, per-seed shares and deviations with bootstrap intervals, the uncorrected p for seed 71's size, rebuilt unit sizes.

## Controls (must pass, else the run stops)

- Gate (memoryless triadic Φ = 2.000000, sticky dyadic Φ = 0.000000); PyPhi spot recompute of the first triadic row of seeds 71, 89, 107 and 131; attractor count and basin entropy recomputed from spec equal the CSV for every triadic form; count − cycles = fixed points.
- No duplicate specs across seeds 23, 37, 53, 71, 89, 107 and 131.
- Seed units of 71 / 89 / 107 = 671 / 1,840 / 1,566; ρ(F4, F6) −0.1436 / −0.0457 / −0.0112; the unit rule rebuilt on the real triadic forms gives the real units of all four seeds.
- Three-seed reproduction (seeds 71, 89, 107 only, same code path): fixed primary and stratified p for outcome B equal #1505's 0.0074 and 0.0056, and for outcome A equal #1509's 0.0020 and 0.0035; #1501's Gap_hi +0.0842 with sets 320 and 1,746.

## Hypotheses

- **H1.** Seed 131's high-F4 share (outcome A) is LIKE_OTHERS.
- **H2.** Seed 131's ρ(F4, F6) (outcome B) is not LIKE_71 (LIKE_OTHERS or INDETERMINATE).
- **H3.** Four-seed outcome A, fixed primary: p < 0.05.
- **H4.** Four-seed outcome A: seed 71 has the largest |δ_s|.
- **H5.** Four-seed outcome A, fixed stratified: p < 0.05.
- **H6.** Four-seed outcome A, rebuilt units: p < 0.05.
- **H7.** Four-seed outcome B, fixed primary: p < 0.05.
- **H8.** Four-seed outcome B: seed 71 has the largest |δ_s|.
- **H9.** Four-seed outcome B: both the stratified and the rebuilt-unit p are < 0.05.
- **H10.** Four-seed outcome A, fixed primary: p ≤ 0.01.

## Predictions

Seed 131 looks like the others: its partial high-F4 share (0.308) sits with seeds 89 and 107, and its partial ρ(F4, F6) (−0.064) lies between seed 71 and the others but nearer the others.
I expect H1, H2, H3, H4, H5, H6, H8 and H10 true, and H7 and H9 less sure (the whole-range correlation is noisier; adding a fourth seed makes the max over seeds easier to reach by chance).
