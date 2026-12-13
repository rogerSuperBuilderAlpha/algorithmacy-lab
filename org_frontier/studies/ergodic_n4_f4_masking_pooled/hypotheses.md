# ergodic_n4_f4_masking_pooled — pre-registered hypotheses

Written and committed before any script for this study exists. No pooled or difference statistic has been computed on any data.
Before writing this I read only published outputs: #1469's and #1471's masking numbers and their intervals, and #1474's unit table.

## Why

#1469 (old forms, seeds 71 + 89) found that holding F4 fixed (the sum of node sensitivities) raises the Spearman link between Φ and
fixed points (F6): none +0.0406, F4-alone +0.0877, paired F4 − none = **+0.0471** [+0.0209, +0.0745]. #1471 (fresh forms, seed 107)
found **+0.0021** [−0.0340, +0.0405] (none +0.0701, F4-alone +0.0722). #1474 showed the F4 levels differ no more than chance. Two
different point estimates are not yet a difference: **do +0.0471 and +0.0021 differ by more than chance, and what does the pooled
sample say about the masking?**

## Data (no new scoring, no new PyPhi runs beyond the 3-row spot check)

- **OLD** = triadic forms (Φ > 1e-6) of the seed-71 and seed-89 streams (2,987); **FRESH** = triadic forms of the seed-107 stream
  (1,800). Copied unchanged from #1469 / #1471 (via #1474). Exact IIT 4.0, PyPhi pinned at b78d0e342, `/workspace/obgs-venv/bin/python`;
  `graphillion` is an import stub (disclosed in FINDINGS.md). Definitions of F4, F9, F6 and ρ (Spearman) as in #1461–#1474.
- **Common sets (the #1469 / #1471 rule, per sample):** forms in (F4, F9) cells with ≥ 30 forms of that sample, then F4 levels with ≥ 30
  forms of that set. Expected OLD 2,629 forms / 13 levels, FRESH 1,566 / 12 levels, **4,195 forms in all**.

## Statistics (fixed here)

For a sample s on its common set: none_s = ρ(Φ, F6); strat_s = pooled within-F4-level ρ(Φ, F6) on within-level centred ranks
(#1469); Δ_s = strat_s − none_s (paired).

1. **Difference of masking.** D = Δ_OLD − Δ_FRESH. 2,000 bootstrap resamples; OLD and FRESH are resampled independently, each from its own
   common set with the original strata labels, each with its own numpy `default_rng(11)` (so Δ_OLD's and Δ_FRESH's intervals are the
   #1469 / #1471 procedure); percentile 95%. Also reported: none_FRESH − none_OLD and strat_FRESH − strat_OLD with the same resamples.
2. **Pooled masking with a sample term.** Δ_pooled = (pooled within-(sample, F4 level) ρ) − (pooled within-sample ρ), on all 4,195 forms.
   The "none" term is within-sample, so sample differences in level cannot create or remove masking. Same stratified-by-sample bootstrap.
3. **Permutation check of D.** Over the same 4,195 forms, the sample label is shuffled within F4 level 2,000 times (numpy `default_rng(11)`),
   D recomputed with all levels (the strata of both samples cover every common-set form, so this equals the observed D);
   p = (1 + #{|D_perm| ≥ |D_obs|}) / 2001.
4. **Where the difference could come from (descriptive plus test).** ρ(F4, Φ) and ρ(F4, F6) on each common set; difference OLD − FRESH
   with the same independent bootstrap.
5. **Seed-term variant.** Strata = (seed, F4 level) with ≥ 30 forms of the three common-set seeds (seed 71, 89, 107 separately, each
   seed's forms taken from its sample's common set), none = within-seed; Δ_seed-term with a bootstrap stratified by seed
   (numpy `default_rng(11)`, seeds in order 71, 89, 107). Also Δ per seed, descriptive.

## Call rules

- D: `DIFFER` if the interval excludes 0; otherwise `NOT_DISTINGUISHABLE`.
- Δ_pooled and Δ_seed-term: `MASKING` if the lower bound > 0; `NONE` if the upper bound < 0; otherwise `UNRESOLVED`.

## Controls (must pass, else the run stops)

- Gate (memoryless triadic Φ = 2.000000, sticky dyadic Φ = 0.000000); PyPhi spot recompute of the first triadic row of seeds 71, 89, 107;
  4,787 triadic forms with attractor count and basin entropy recomputed from spec equal the CSV.
- #1469: common set 2,629, none +0.0406, F4-alone +0.0877, Δ_OLD +0.0471. #1471: common set 1,566, none +0.0701, F4-alone +0.0722,
  Δ_FRESH +0.0021 [−0.0340, +0.0405] (gating, interval to 4 dp). Δ_OLD's interval is compared with #1469's [+0.0209, +0.0745] and reported either way
  (informational, not gating).

## Predictions

My expectation from the published intervals (standard errors about 0.013 and 0.019): D ≈ +0.045 with a standard error near 0.023, so the
interval will sit close to 0; I expect it to include 0 (about 60%). The pooled masking should be small and positive, about +0.03.

| quantity | predicted |
|---|---|
| D = Δ_OLD − Δ_FRESH | +0.045 [−0.00, +0.09], NOT_DISTINGUISHABLE |
| Δ_pooled (sample term) | +0.03 [+0.005, +0.055], MASKING |
| permutation p | about 0.05–0.10 (≥ 0.05) |
| none_FRESH − none_OLD | +0.03, interval includes 0 |
| strat_FRESH − strat_OLD | −0.015, interval includes 0 |
| ρ(F4, Φ), ρ(F4, F6) OLD − FRESH | both intervals include 0 |
| Δ_seed-term | +0.03, MASKING |

## Hypotheses

- **H1.** Δ_pooled has a 95% lower bound > 0 (`MASKING`).
- **H2.** D is `NOT_DISTINGUISHABLE`.
- **H3.** The permutation p ≥ 0.05.
- **H4.** none_FRESH − none_OLD has an interval that includes 0.
- **H5.** strat_FRESH − strat_OLD has an interval that includes 0.
- **H6.** ρ(F4, Φ) OLD − FRESH has an interval that includes 0.
- **H7.** ρ(F4, F6) OLD − FRESH has an interval that includes 0.
- **H8.** Δ_seed-term has a 95% lower bound > 0 (`MASKING`).

My prediction: all eight true; least sure of H1, H2, H3 (borderline).
