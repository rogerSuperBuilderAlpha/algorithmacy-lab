# ergodic_n4_sixth_seed — pre-registered hypotheses

Written and committed before any seed-139 form is scored, before any code of this study exists, and before any six-seed statistic exists. No seed-139 score exists anywhere in the lab.

## What I already know (disclosed)

From #1519, #1522, #1527 and #1536 (five seeds, seed units):

| seed | unit forms | high-F4 forms | high-F4 F6 = 0 share (A) | rho(F4, F6) (B) |
|---|---|---|---|---|
| 71 | 671 | 320 | 0.3969 | -0.1436 |
| 89 | 1,840 | 938 | 0.3166 | -0.0457 |
| 107 | 1,566 | 808 | 0.3082 | -0.0112 |
| 131 | 1,173 | 593 | 0.3153 | -0.0736 |
| 137 | 1,142 | 583 | 0.2813 | +0.0015 |

The pooled "ordinary" share over seeds 89, 107, 131 and 137 is 0.3070 [0.2902, 0.3235] (#1522); seeds 89 + 107 + 131 + 137 pooled rho is -0.0325 (#1536). "Seed-71-like" means near 0.397 on A and near -0.144 on B.
Five-seed outlier tests (#1519): A p 0.0013 (fixed primary) / 0.0011 (stratified) / 0.0020 (rebuilt); B p 0.0090 / 0.0068 / 0.0089. Four seeds without seed 71 (89, 107, 131, 137): A p 0.3347 (fixed primary, #1527) and 0.4244 (rebuilt, #1532); B p 0.3006 (fixed primary) and 0.3541 (rebuilt). In the rebuilt set without seed 71, seed 89's unit is 1,815 forms (A 0.3111, rho -0.0447); fixed-unit values are in the table.

## Questions

1. Score a sixth fresh seed, **seed 139** (the next prime after 137; never used for this family), to 1,500 triadic forms with the generator and rules of #1471/#1477/#1519.
2. Does seed 139 look like seed 71 or like the others, on A and B? Redo both outlier calibrations with six seeds, and also without seed 71 (the other five).

No node feature, function class, loop-sign or basin statistic is used, and the sia early stop is not studied.

## (1) Scoring (the only step that runs PyPhi on forms)

- `python org_frontier/studies/ergodic_n4_sixth_seed/study.py --compute --jobs 2`, one process with a 2-worker pool, `/workspace/obgs-venv/bin/python`, exact IIT 4.0, PyPhi pinned at b78d0e342; `graphillion` is an import stub (disclosed in FINDINGS.md).
- Generator: `random.Random(139)`, four tables drawn uniformly from 0..255 per form, skipping specs already present in seeds 23, 37, 53, 71, 89, 107, 131, 137 or already drawn (the #1519 rule with seed 137 added to the exclusion list). Chunks of 120 draws.
- Resume: if `results/seed139_stream.csv` exists, the generator is replayed from the start and the rows must equal the non-skipped draws (idx and spec) or the run stops; existing rows are not rescored.
- Stop when the seed has 1,500 triadic forms (Phi > 1e-6), at the first row that reaches it. If the 1-minute load average is above 20 between chunks, wait 60 seconds and re-check; 3-hour wall limit (if hit, the partial result is reported and the target marked not reached).
- The CI check runs only `--quick`, which reanalyses the committed CSVs and scores nothing; its output carries no timing.

## (2) Units, statistics and nulls (as #1519, extended to six seeds)

- **Seed units.** Seeds 71 and 89: common set of the OLD sample (71 + 89); seeds 107, 131, 137 and 139 each the common set of its own sample. Common set = (F4, F9) cells with >= 30 forms of the sample, then F4 levels with >= 30 forms; then split by seed and keep F4 levels with >= 30 forms of that seed. Expected 671 / 1,840 / 1,566 / 1,173 / 1,142 for seeds 71 / 89 / 107 / 131 / 137; the seed-139 unit size is reported.
- **Outcome A:** q_s = share of F6 = 0 among unit forms with F4 >= 6.25 (8*F4 >= 50); delta_s = q_s - q_rest(s), rest = the other seeds of the set pooled; T_A = max |delta_s|.
- **Outcome B:** b_s = rho(F4, F6) (Spearman) on the whole unit; delta_s = b_rest(s) - b_s; T_B = max |delta_s|.
- **Two sets:** (i) six seeds (71, 89, 107, 131, 137, 139); (ii) without seed 71: the five seeds (89, 107, 131, 137, 139).
- **Nulls, 10,000 splits each, numpy `default_rng(11)`, one generator per null per set, both outcomes on every split, order fixed primary, fixed stratified, rebuilt:**
  1. fixed units, primary: the pooled unit forms of the set randomly partitioned into pseudo-seeds with the real unit sizes;
  2. fixed units, stratified by F4 level, in the counts each real seed has at that level (the generator continues from the primary run);
  3. rebuilt units: all triadic forms of the set partitioned into pseudo-seeds of the real triadic counts, with the unit rule rebuilt inside each split (the first two pseudo-seeds form the OLD sample only if the set contains both 71 and 89; otherwise each pseudo-seed is its own sample). A split with a rebuilt unit of fewer than 3 forms or with no forms at F4 >= 6.25 is skipped and counted.
  For set (ii) the "fixed" units are the #1519 fixed units of seeds 89, 107, 131, 137 plus seed 139's unit, held as in the six-seed set.
- p = (1 + #{T_sim >= T_obs}) / (N_completed + 1). Call: **OUTLIER** if p < 0.05, else NO_OUTLIER.
- **Seed-139 resemblance (per outcome):** x_71, x_oth (seeds 89 + 107 + 131 + 137 pooled) and x_139 are the seed values (A: share; B: rho). Bootstrap: 2,000 resamples within seed units, `default_rng(11)`, order 71, 89, 107, 131, 137, 139, percentile 95%. **LIKE_OTHERS** if |x_139 - x_oth| < |x_139 - x_71| and the interval of x_139 - x_oth includes 0 and the interval of x_139 - x_71 excludes 0; **LIKE_71** is the mirror image; otherwise **INDETERMINATE**.

## Controls (must pass, else the run stops)

- Gate (memoryless triadic Phi = 2.000000, sticky dyadic Phi = 0.000000); PyPhi spot recompute of the first triadic row of each of the six seeds; attractor count and basin entropy recomputed from spec equal the CSV for every triadic form; count - cycles = fixed points; no duplicate specs across seeds 23, 37, 53, 71, 89, 107, 131, 137, 139; the seed-139 rows replay from the generator in order.
- Triadic counts 877 / 2,110 / 1,800 / 1,500 / 1,500 / 1,500; seed units of the first five equal 671 / 1,840 / 1,566 / 1,173 / 1,142, and ρ(F4, F6) -0.1436 / -0.0457 / -0.0112 / -0.0736 / +0.0015; the unit rule rebuilt on the real triadic forms gives the real units of all six seeds.
- Five-seed reproduction (seeds 71, 89, 107, 131, 137, same code path): fixed primary and stratified p equal #1519's 0.0013 / 0.0011 for A and 0.0090 / 0.0068 for B.

## Hypotheses

- **H1.** Seed 139's high-F4 share (A) is between 0.27 and 0.35.
- **H2.** Seed 139's A share is closer to 0.307 than to 0.397 (below 0.352).
- **H3.** Seed 139's A resemblance is LIKE_OTHERS.
- **H4.** Seed 139's rho(F4, F6) (B) is between -0.10 and +0.04.
- **H5.** Seed 139's B resemblance is not LIKE_71.
- **H6.** Six seeds, A fixed primary p < 0.05 (OUTLIER).
- **H7.** Six seeds, A: seed 71 has the largest |delta_s|.
- **H8.** Six seeds, B fixed primary p < 0.05 (OUTLIER).
- **H9.** Six seeds, B: seed 71 has the largest |delta_s|.
- **H10.** Six seeds, A stratified and rebuilt p are both < 0.05.
- **H11.** Without seed 71 (five seeds), A fixed primary p >= 0.05 (NO_OUTLIER).
- **H12.** Without seed 71 (five seeds), B fixed primary p >= 0.05 (NO_OUTLIER).
- **H13.** Six seeds, A fixed primary p <= 0.01.

## Predictions

Seed 139 is an ordinary seed: I expect its high-F4 share near 0.31 (about 550 high-F4 forms, so a standard error of about 0.02) and its rho near -0.03, with seed 71 still the single outlier among six. I expect H1-H6, H7, H8, H10, H11 and H13 true. Less sure: H4 (rho is noisy, standard error about 0.03), H9 (seed 131 and 137 move rho around), and H12 (outcome B without seed 71 had p of 0.30 to 0.35 with four seeds and a sixth seed could push it down by chance). If seed 139 turned out seed-71-like, H1-H3, H11 and H12 would be the ones to fail.
