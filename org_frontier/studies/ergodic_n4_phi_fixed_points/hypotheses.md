# ergodic_n4_phi_fixed_points — pre-registered hypotheses

Written and committed before any script for this study exists.

## Question

`ergodic_n4_structure_vs_phi` (PR #1461) found that no simple rule feature beats Φ's rank for basin
entropy or attractor count inside the 2,987 pooled triadic four-node forms, and that the number of fixed points
tracks attractor count at ρ 0.7156 and entropy at 0.5987 (mechanical: a fixed point is an attractor). Two
questions follow. (1) Does Φ's rank predict a form's **number of fixed points** better than rule-level features
do? (2) Do fixed points **mediate** Φ's link to attractor count and basin entropy, i.e. how much of that link
survives once fixed points are held fixed?

## Data (no PyPhi scoring)

The same 2,987 triadic forms (all triadic rows of `results/seed71_stream.csv`, 877, and
`results/seed89_stream.csv`, 2,110, copied unchanged from #1461). Triadic = Φ > 1e-6. Family as in
#1432–#1461 (node j reads the other three in index order; bit 0 = first other node, bit 1 = second, bit 2 =
third; rule = 3-input truth table t_j = the spec). Fixed point = a state x of the 16-state synchronous map with
next(x) = x. Fixed-point count is recomputed from the spec for all 2,987 forms.

## Feature list (fixed here)

Target T = **F6 n_fixed_points**. Features are computed from the four truth tables alone. F1 and F5 are left
out (F1 is 0 for every triadic form; F5 is nearly constant).

**Primary set P** (as in #1461, definitions unchanged): F2 n_canalizing (non-constant nodes with a canalizing
input), F3 mean_bias (mean over nodes of |popcount(t_j)/8 − 0.5|), F4 net_sensitivity (Σ over nodes of
(1/8) Σ_x #{i : f(x) ≠ f(x ⊕ e_i)}).

**Richer features (new, pre-registered):** an edge "node o reads node i" is *essential* if some x has
f(x) ≠ f(x ⊕ e_k) for the input slot k that reads node i. An essential edge is *positive* if flipping that
input from 0 to 1 never lowers the output (and sometimes raises it), *negative* if it never raises it (and
sometimes lowers it), and *mixed* otherwise.
- **F7 n_unate_nodes** — nodes all of whose essential edges are positive or negative (none mixed). 0..4.
- **F8 n_mutual_pairs** — unordered node pairs {i, j} such that i reads j and j reads i, both essential. 0..6.
- **F9 n_negative_mutual_pairs** — mutual pairs whose two edges are both non-mixed and have opposite signs
  (negative 2-cycle; the product of the two signs is −1). 0..6.
- **F10 mean_density** — mean over nodes of popcount(t_j)/8 (signed, unlike F3).

**Extended set R** = P ∪ {F7, F8, F9, F10}, minus any feature whose sd is 0 in the pool (such a feature is
excluded and disclosed, as F1 was in #1461).

## Statistics

- ρ = Spearman (ties averaged). One bootstrap: 2,000 resamples of the 2,987 forms with replacement (numpy
  seed 11); every quantity below is recomputed inside each resample; percentile 95% intervals.
- **Comparison statistic.** Δ_P = ρ(Φ, F6) − max over F in P of |ρ(F, F6)|, and Δ_R = ρ(Φ, F6) − max over F in R
  of |ρ(F, F6)|. The best feature is re-selected inside every resample. **Sign: Δ > 0 means Φ predicts fixed
  points better** (opposite to #1461). Per-feature Δ_F = ρ(Φ, F6) − |ρ(F, F6)| is also reported.
- **Held-out check (descriptive).** Best feature in R chosen on the 877 seed-71 forms, Δ measured on the 2,110
  seed-89 forms.
- **Mediation.** For M in {entropy, count}: partial ρ(Φ, M | F6) = (r_ΦM − r_ΦF r_MF) / √((1 − r_ΦF²)(1 − r_MF²));
  share mediated = 1 − partial / ρ(Φ, M) (point estimate with bootstrap interval).
- **Does Φ add beyond the features for F6?** partial ρ(Φ, F6 | best feature in P), best re-selected per
  resample; and partial ρ(Φ, F6 | all of R) (inverse of the Spearman correlation matrix).

## Controls (must reproduce exactly, else the run stops)

- Gate: memoryless triadic Φ = 2.000000, sticky dyadic Φ = 0.000000. Spot recompute (PyPhi): first triadic row
  of each stream (2 rows).
- 877 + 2,110 = 2,987 triadic forms, no duplicate specs; attractor count, basin entropy and fixed-point count
  recomputed from the spec equal the CSV (count, entropy) and #1461's recomputation (fixed points).
- #1461 values on the pool: ρ(Φ, entropy) 0.1017, ρ(Φ, count) 0.1486, ρ(F4, entropy) 0.1298, ρ(F4, count)
  0.1356, ρ(F6, entropy) 0.5987, ρ(F6, count) 0.7156.

## Predicted values (nothing has been computed on F6 versus Φ or the new features)

| quantity | predicted point | predicted 95% interval |
|---|---|---|
| ρ(Φ, F6) | 0.12 | [0.08, 0.16] |
| max over P of `|ρ(F, F6)|` | 0.12 | [0.08, 0.16] |
| Δ_P | 0.00 | [−0.05, +0.05] |
| max over R of `|ρ(F, F6)|` | 0.20 | [0.14, 0.26] |
| Δ_R | −0.08 | [−0.15, −0.02] |
| partial ρ(Φ, count \| F6) | 0.09 | [0.05, 0.13] |
| partial ρ(Φ, entropy \| F6) | 0.04 | [0.00, 0.08] |
| share mediated, count | 0.40 | [0.15, 0.65] |
| share mediated, entropy | 0.60 | [0.20, 1.00] |

Basis: Φ's rank correlates about 0.10–0.15 with the two outcomes, which are tied to fixed points at 0.6–0.7; if
Φ's link to F6 is of similar size (~0.12), the partial formula leaves most of Φ's raw link to count in place.
Negative two-cycles are the classic structural source of missing fixed points, so I expect F9 (or F8) to be the
best richer feature. These are guesses; the least certain are H3, H8 and H9.

## Hypotheses

- **H1.** ρ(Φ, F6) has a 95% interval lower bound > 0.
- **H2.** Φ ties the primary rule features: Δ_P interval includes 0.
- **H3.** A richer feature beats Φ: Δ_R interval upper bound < 0.
- **H4.** Fixed points do not fully mediate Φ's link to count: partial ρ(Φ, count | F6) has lower bound > 0.
- **H5.** Fixed points do not fully mediate Φ's link to entropy: partial ρ(Φ, entropy | F6) has lower bound > 0.
- **H6.** Share mediated for count is in [0.20, 0.60].
- **H7.** Share mediated for entropy is in [0.40, 0.85].
- **H8.** Φ adds beyond the best primary feature: partial ρ(Φ, F6 | best of P) has lower bound > 0.
- **H9.** Φ adds nothing beyond all of R: partial ρ(Φ, F6 | all of R) has an interval that includes 0.
- **H10.** The best feature in R (full pool) is one of the richer features F7–F10.

## Verdict rules

- Per comparison (P and R): `PHI_BEATS_FEATURES` if Δ lower bound > 0; `FEATURES_BEAT_PHI` if Δ upper bound < 0;
  else `TIE_UNRESOLVED`.
- Per outcome M: `FULL_MEDIATION` if the partial ρ(Φ, M | F6) interval includes 0; `PARTIAL_MEDIATION` if its
  lower bound > 0 and the point estimate is below ρ(Φ, M); `NO_MEDIATION` otherwise.

## Prediction

H1, H2, H3, H4, H6, H10 hold; H5, H7, H8, H9 are coin-flips. Calls: P `TIE_UNRESOLVED`; R
`FEATURES_BEAT_PHI`; count `PARTIAL_MEDIATION`; entropy `PARTIAL_MEDIATION`.
