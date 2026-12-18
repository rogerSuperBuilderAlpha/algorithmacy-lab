# ergodic_n4_ladder — pre-registered hypotheses

Written and committed before any script for this study exists.

## Question

Two results on the complete three-node family (4,096 forms, each node reading the other two):

- `ergodic_richness_full_family` (#1362): whole-form Φ_MIP rank-correlates with basin entropy
  (ρ = 0.3521) and attractor count (ρ = 0.3750).
- `ergodic_phi_ladder` (#1402, `SPLIT_ONLY`): that link is only the triadic/dyadic split. Among
  triadic forms ρ(Φ, entropy) = 0.0477 and ρ(Φ, count) = 0.0908, and a yes/no triadic indicator
  correlates with entropy (0.3610) more than Φ does (0.3521).

Both are three-node results. This study asks whether each holds on a fresh four-node sample
(#1362 backlog 2; #1402 backlog 1).

## Family and measures

400 four-node forms. Each node reads the other three (no self-input); its rule is a 3-input truth
table (0..255). Specs drawn from `random.Random(23)` (not seed 11, used by `ergodic_core_components`).
Whole-form Φ = `classify_rules(rules, labels=("W","S","C","D")).max_phi` (exact PyPhi, IIT 4.0);
attractors and basins from `_boolean_ergo.find_attractors` on the 16-state synchronous map; basin
entropy in bits. Gate: memoryless triadic Φ = 2, sticky dyadic Φ = 0 (three-node controls).
Permutation p: 2,000 permutations of Φ (seed 7), one-sided (greater). Triadic means Φ > 1e-6.

This design was first written on 7 Dec 2026 (600 forms, commit `1fe82689` on a branch that was
later deleted, never run to completion). It is re-registered here with 400 forms and H5–H6 added.

## Hypotheses

- **H1.** Spearman ρ(Φ, basin entropy) ≥ 0.20, permutation p < 0.05.
- **H2.** Spearman ρ(Φ, attractor count) ≥ 0.20, permutation p < 0.05.
- **H3.** Mean basin entropy of triadic forms is at least 0.1 bits above dyadic forms (≥ 30 forms per class).
- **H4.** Mean attractor count of triadic forms is at least 0.5 above dyadic forms (≥ 30 per class).
- **H5 (ladder).** Among triadic forms only, ρ(Φ, basin entropy) ≥ 0.20, permutation p < 0.05.
- **H6 (split).** ρ(1[Φ > 0], basin entropy) ≥ 0.80 × ρ(Φ, basin entropy), on the whole sample,
  with ρ(Φ, basin entropy) > 0.

## Verdict rule

Primary: `RICHNESS_TRACKS_PHI_N4` if H1 and H2 hold; `PARTIAL_N4_LINK` if exactly one holds;
`NO_N4_LINK` if neither. Secondary: `SPLIT_ONLY_N4` if H5 fails and H6 holds; `LADDER_N4` if H5
holds; `UNRESOLVED` otherwise.

## Prediction

`PARTIAL_N4_LINK` with H1 failing and H2 holding; H3 holds, H4 fails; secondary `SPLIT_ONLY_N4`.
