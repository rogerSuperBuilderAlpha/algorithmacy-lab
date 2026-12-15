# ergodic_n4_f4_f6_seed_heterogeneity — pre-registered hypotheses

Written and committed before any script for this study exists. No heterogeneity statistic, permutation or mix statistic has been computed
on any data. Before writing this I read only published numbers: ρ(F4, F6) per seed in #1485 (seed 71 −0.1436, seed 89 −0.0457, seed 107
−0.0112, on 671 / 1,840 / 1,566 forms) and the #1477 note that seed 131 has 993 triadic forms.

## Why

#1485 found that seed 107's small F4 masking (Δ +0.0021) goes with F4 barely running against fixed points: ρ(F4, F6) is −0.011 there,
against −0.144 in seed 71 and −0.046 in seed 89, while F4 tracks Φ about equally everywhere. **Do these three values really differ across
seeds, or are they one common value seen with noise? And does the mix of F4 levels differ between seeds enough to explain any difference?**

## Data and units (no new scoring, no new PyPhi runs beyond spot checks)

- Streams copied unchanged: seeds 71, 89 (#1469), 107 (#1471), and seed 131 (#1477, partial sample, 993 triadic). Exact IIT 4.0, PyPhi pinned at
  b78d0e342, `/workspace/obgs-venv/bin/python`; `graphillion` is an import stub (disclosed in FINDINGS.md). Definitions of F4, F9, F6 and ρ (Spearman) as in #1461–#1485.
- **Units (the #1482 / #1485 seed units):** within each sample (OLD = seeds 71 + 89; FRESH = seed 107), the common set = forms in (F4, F9) cells
  with ≥ 30 forms; forms of the common set split by seed, keeping F4 levels with ≥ 30 such forms of that seed. Expected: seed 71 671, seed 89 1,840,
  seed 107 1,566 forms (controls).
- **Seed 131 (descriptive only, no hypothesis):** triadic forms of the partial stream, its own common set by the same rule (cells with ≥ 30, F4 levels
  with ≥ 30 of that set).
- b_s = ρ(F4, F6) on the unit of seed s; z_s = atanh b_s; weight w_s = (n_s − 3) / 1.06. ρ is Spearman.

## Tests (fixed here)

1. **Heterogeneity.** Cochran Q = Σ w_s (z_s − z̄)² over seeds 71, 89, 107 (z̄ the weighted mean), df 2, p from χ²; I² = max(0, (Q − df)/Q).
   Call `HETEROGENEOUS` if p < 0.05, else `NOT_HETEROGENEOUS`.
2. **Permutation.** The seed label of the 4,077 forms (671 + 1,840 + 1,566) is shuffled within F4 level 2,000 times (numpy `default_rng(11)`),
   keeping each seed's number of forms in each level; statistic Q as above on the shuffled labels; p = (1 + #{Q_perm ≥ Q_obs}) / 2001.
   Call `DIFFER` if p < 0.05, else `NOT_DIFFERENT`. (A shuffle within F4 level holds the F4-level mix fixed, so it tests whether the seeds differ beyond their F4 mix.)
3. **F4-level mix (standardisation to a common F4 distribution).** Let q_k be the share of the pooled 4,077 forms at F4 level k. For each seed and level,
   the level mean of the rank of F6 (midranks over the seed) and the level mean of the rank of F4 are computed; the seed's **standardised** F6 rank
   mean and F4 rank mean weighted by q (rather than by the seed's own level sizes) are used in the Pearson formula with the q-weighted
   variances/covariances. **b_mix_s** = that standardised correlation (it equals b_s when the seed's level sizes are proportional to q, apart from the
   rank scale). The mix test statistic is V_mix = max b_s − min b_s over the three seeds, minus the same range of b_mix_s.
   Bootstrap: 2,000 resamples with forms resampled within (seed, F4 level) with the observed sizes, one numpy `default_rng(11)`, seeds in order 71, 89, 107;
   percentile 95%. Call `MIX_EXPLAINS` if the interval of V_mix has lower bound > 0; `MIX_CONTRIBUTES` if the point > 0 and the interval includes 0; `MIX_NO` otherwise.
   Descriptive: each seed's F4 level shares, and the total variation distance between each seed's level distribution and q.
4. **Descriptive:** bootstrap 95% intervals of b_s (simple resampling within seed, numpy `default_rng(11)` per seed) and the pairwise
   differences b_71 − b_89, b_71 − b_107, b_89 − b_107 with independent resamples; seed 131's b, n, and where it falls among the three.

## Controls (must pass, else the run stops)

- Gate (memoryless triadic Φ = 2.000000, sticky dyadic Φ = 0.000000); PyPhi spot recompute of the first triadic row of seeds 71, 89, 107 and 131;
  attractor count and basin entropy recomputed from spec equal the CSV for all triadic forms of the four seeds; count − cycles = fixed points.
- #1485 controls: seed units 671 / 1,840 / 1,566 forms, ρ(F4, F6) = −0.1436 / −0.0457 / −0.0112 (4 dp).

## Predictions

The three values differ by up to 0.13, but each has a standard error of about 0.03 (0.04 for seed 71), so I expect the heterogeneity test and the
permutation to come out borderline. My expectation is that the seeds do not differ beyond noise (`NOT_HETEROGENEOUS`, permutation not
different: about 60%), and that the F4 mix does not explain the differences (the seeds are drawn from the same generator, so their level mixes
should be close).

## Hypotheses

- **H1.** The heterogeneity test is `NOT_HETEROGENEOUS`.
- **H2.** The permutation test is `NOT_DIFFERENT`.
- **H3.** The mix test is `MIX_NO` or `MIX_CONTRIBUTES` (not `MIX_EXPLAINS`).
- **H4.** b_71 is the most negative of the three, and its interval excludes 0.
- **H5.** b_107 has an interval that includes 0.
- **H6.** b_71 − b_107 has an interval that excludes 0.
- **H7.** b_71 − b_89 has an interval that includes 0.

My prediction: H1–H5 and H7 true; H6 false (interval includes 0), least sure of H1, H2, H6.
