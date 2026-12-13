# ergodic_n4_seed71_f4_f6 — pre-registered hypotheses

Written and committed before any script for this study exists. No level-by-level or fixed-point-count statistic has been computed on any
data. Before writing this I read only published numbers: the #1494 seed values ρ(F4, F6) = −0.1436 (seed 71, 671 forms), −0.0457 (seed 89,
1,840), −0.0112 (seed 107, 1,566), the #1494 heterogeneity and permutation p-values, and the note that seed 71's unit has 8 F4 levels of 12.

## Why

#1494 found that ρ(F4, F6) differs across seeds (Cochran Q p 0.0193; permutation p 0.0155), with seed 71 more negative than seed 89 and
seed 107, and that the mix of F4 levels does not explain it. **Is seed 71's difference spread across F4 levels and fixed-point counts, or
concentrated in a few?**

## Data and units (no new scoring, no new PyPhi runs beyond spot checks)

- Streams copied unchanged: seeds 71, 89 (#1469) and 107 (#1471). Exact IIT 4.0, PyPhi pinned at b78d0e342, `/workspace/obgs-venv/bin/python`;
  `graphillion` is an import stub (disclosed in FINDINGS.md). Definitions of F4, F9, F6 and ρ (Spearman) as in #1461–#1494.
- **Units (as in #1482 / #1485 / #1494):** within each sample (OLD = seeds 71 + 89; FRESH = seed 107) the common set of (F4, F9) cells with ≥ 30 forms;
  split by seed, keeping F4 levels with ≥ 30 forms of that seed. Expected seed 71 671, seed 89 1,840, seed 107 1,566 forms (controls).
- **Reference "others"** = the units of seeds 89 and 107 pooled (3,406 forms). The target is the gap **G = b_others − b_71** (positive when seed 71
  is more negative). b = ρ(F4, F6).

## Decomposition (fixed here)

Ranks are those of the whole unit (midranks); the Spearman correlation is the Pearson correlation of the ranks.

1. **Leave-one-level-out (primary).** For the seed-71 unit, and separately for the others, recompute b with all forms of one F4 level k removed:
   b_(−k). **Influence I_k = b_(−k) − b** (positive = removing the level makes the correlation less negative, so the level pulls it down).
   The level's share of the gap is **S_k = (I_k^71 − I_k^others) / Σ_j (I_j^71 − I_j^others)**, summing over the F4 levels present in seed 71's unit.
   (Descriptive: this is not an exact additive decomposition of G; it measures which levels carry the difference.)
   Calls: `CONCENTRATED` if the largest S_k is ≥ 0.50; `SPREAD` if no S_k is ≥ 0.25; `MIXED` otherwise.
2. **Leave-one-fixed-point-count-out.** The same, with the groups being the values of F6 (fixed-point count) present in seed 71's unit; same share
   definition and same call rule.
3. **Level profile (descriptive plus test).** For each F4 level in seed 71's unit: n, mean F6, and the level's contribution to the rank covariance
   Σ (rank F4 − mean)(rank F6 − mean). The mean F6 per level for seed 71 and for the others, and their difference, with bootstrap intervals.
4. **Permutation check of the gap by level.** Shuffle the seed-71 / others label within F4 level 2,000 times (numpy `default_rng(11)`) and count how often
   |G_perm| ≥ |G_obs| (the #1494 check, repeated for reference).

**Bootstrap:** 2,000 resamples, forms resampled within each seed unit (seed 71, 89, 107 each resampled separately, one numpy `default_rng(11)`, seeds in
order 71, 89, 107), percentile 95%. Intervals are reported for G, for each I_k and S_k, and for the largest share.

## Controls (must pass, else the run stops)

- Gate (memoryless triadic Φ = 2.000000, sticky dyadic Φ = 0.000000); PyPhi spot recompute of the first triadic row of seeds 71, 89 and 107;
  attractor count and basin entropy recomputed from spec equal the CSV for all 4,787 triadic forms; count − cycles = fixed points.
- #1494 controls: seed units 671 / 1,840 / 1,566 forms; ρ(F4, F6) = −0.1436 / −0.0457 / −0.0112 (4 dp).

## Predictions

Seed 71 has only 671 forms and 8 F4 levels, and its level mix is a little different from the pool (distance 0.1075 in #1494) but was shown not to explain
the ρ difference. I expect no single level to dominate: the difference should be spread across levels (SPREAD or MIXED), and likewise across fixed-point counts.

## Hypotheses

- **H1.** The level-wise decomposition is `SPREAD` or `MIXED` (largest share < 0.50).
- **H2.** The fixed-point-count decomposition is `SPREAD` or `MIXED` (largest share < 0.50).
- **H3.** G = b_others − b_71 is positive with a 95% interval whose lower bound is > 0.
- **H4.** The level with the largest share has a share whose interval includes values below 0.50.
- **H5.** In at least 6 of seed 71's F4 levels, the level's mean F6 differs from the others' in the direction that makes seed 71's slope steeper is **not** required; instead: the sign of the level mean-F6 difference (seed 71 − others) changes across levels at least once (descriptive check that no uniform shift explains it).
- **H6.** The within-level permutation check of G has p < 0.05.

My prediction: all six true; least sure of H1 and H2 (about 60%).
