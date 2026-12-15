# ergodic_n4_seed2 — pre-registered hypotheses

Written and committed before any script for this study exists.

## Question

`ergodic_n4_ladder` (PR #1432, seed 23, 400 four-node forms) gave `RICHNESS_TRACKS_PHI_N4 /
UNRESOLVED`. Three of its numbers sat within 0.03 of the 0.20 bar: ρ(Φ, entropy) 0.2032,
ρ(Φ, count) 0.2258, triadic-only ρ(Φ, entropy) 0.1854. This study draws a second, independent
sample and pools it with the first to settle those three numbers.

## Family and measures

Identical to #1432: four nodes, each reads the other three (no self-input), rule a 3-input truth
table (0..255). **New sample:** 400 specs from `random.Random(37)`. **Pooled sample:** these 400
plus #1432's 400 (seed 23; its `results/forms.csv` is copied into `results/seed23_forms.csv` and
spot-recomputed by `--ci`). Whole-form Φ = `classify_rules(rules, labels=("W","S","C","D")).max_phi`
(exact PyPhi, IIT 4.0); attractors and basin entropy from `_boolean_ergo` on the 16-state
synchronous map. Gate: memoryless triadic Φ = 2, sticky dyadic Φ = 0. Permutation p: 2,000
permutations of Φ (seed 7), one-sided. Triadic = Φ > 1e-6. Duplicate specs across the two
samples are kept once in the pool.

## Hypotheses (new sample, seed 37)

- **H1.** ρ(Φ, basin entropy) ≥ 0.20, permutation p < 0.05.
- **H2.** ρ(Φ, attractor count) ≥ 0.20, permutation p < 0.05.
- **H3.** Among triadic forms only, ρ(Φ, basin entropy) ≥ 0.20, permutation p < 0.05.

## Hypotheses (pooled, ~800 forms)

- **H4.** Pooled ρ(Φ, basin entropy) ≥ 0.20, permutation p < 0.05.
- **H5.** Pooled ρ(Φ, attractor count) ≥ 0.20, permutation p < 0.05.
- **H6.** Pooled triadic-only ρ(Φ, basin entropy) ≥ 0.20, permutation p < 0.05.
- **H7.** Pooled ρ(1[Φ > 0], basin entropy) ≥ 0.80 × pooled ρ(Φ, basin entropy) (split-only test).

## Verdict rule (pooled)

- Link: `N4_LINK_CONFIRMED` if H4 and H5 hold; `N4_LINK_PARTIAL` if one holds; `N4_LINK_FAILS` if neither.
- Carrier: `LADDER_N4` if H6 holds; `SPLIT_ONLY_N4` if H6 fails and H7 holds; `WEAK_LADDER_N4` if both fail.

## Prediction

H1 fails, H2 holds, H3 fails; pooled `N4_LINK_PARTIAL` (H4 fails, H5 holds) and `WEAK_LADDER_N4`.
