# ergodic_phi_ladder — pre-registered hypotheses

Written and committed before any script for this study exists.

## Question

PR #1362 (`ergodic_richness_full_family`) found that on the complete three-node family
(4,096 forms, each node reading the other two, no self-input) whole-form Φ_MIP rank-correlates
with basin entropy (ρ = 0.3521) and attractor count (ρ = 0.3750). Its backlog item 3 asks which
Φ levels carry that link.

Two readings are possible:

- **Split only.** The link is just the triadic/dyadic split (Φ > 0 vs Φ = 0). Among triadic
  forms, a higher Φ does not mean more ways to settle.
- **Ladder.** The link climbs with Φ: among triadic forms, higher Φ still goes with more
  attractors and higher basin entropy.

## Family and measures

The same 4,096 forms as #1362, recomputed from scratch by this study's own script: node j's rule
is a 2-input truth table (0..15) over the other two nodes. Whole-form Φ = `classify_rules(...).max_phi`;
attractors and basins from `_boolean_ergo.find_attractors` on the synchronous map; basin entropy in bits.
Gate: memoryless triadic Φ = 2, sticky dyadic Φ = 0. Permutation p uses 2,000 permutations of Φ
(seed 7), one-sided (greater).

## Hypotheses

- **H1.** Among triadic forms only (Φ > 1e-6), Spearman ρ(Φ, basin entropy) ≥ 0.20 with
  permutation p < 0.05.
- **H2.** Among triadic forms only, Spearman ρ(Φ, attractor count) ≥ 0.20 with permutation p < 0.05.
- **H3.** Ordering Φ levels that hold at least 30 forms from low to high, mean basin entropy at each
  level is at least the mean at the level before it (non-decreasing, no tolerance).
- **H4.** The triadic/dyadic indicator alone carries most of the link: Spearman ρ(1[Φ>0], basin
  entropy) is at least 0.80 × ρ(Φ, basin entropy) on the whole family.

## Verdict rule

- `PHI_LADDER` if H1 and H3 hold.
- `SPLIT_ONLY` if H1 and H3 both fail and H4 holds.
- `MIXED_LADDER` otherwise.

## Prediction

`SPLIT_ONLY`: H1 and H2 fail, H3 fails, H4 holds.
