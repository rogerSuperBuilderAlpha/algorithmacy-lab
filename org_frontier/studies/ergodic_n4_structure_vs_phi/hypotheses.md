# ergodic_n4_structure_vs_phi — pre-registered hypotheses

Written and committed before any script for this study exists.

## Question

`ergodic_n4_triadic_pool` (PR #1459) found that, inside the 2,987 pooled triadic four-node forms, Φ's rank
tracks basin entropy and attractor count only weakly: ρ(Φ, entropy) 0.1017 [+0.0644, +0.1369] and
ρ(Φ, count) 0.1486 [+0.1125, +0.1836]. Does a simple structural feature of each form explain the two
measures better than Φ's rank does? And does Φ add anything once the best feature is held fixed?

## Data (no PyPhi scoring planned)

The same 2,987 triadic forms: all triadic rows of `results/seed71_stream.csv` (877) and
`results/seed89_stream.csv` (2,110), copied unchanged from #1459. Triadic = Φ > 1e-6. Family as in
#1432–#1459: four nodes; node j reads the other three in index order (bit 0 = first other node, bit 1 =
second, bit 2 = third); rule = 3-input truth table t_j (0..255) = the form's spec. Every feature below is
computed from the spec alone. Φ, attractor count and basin entropy are read from the CSV; the study also
recomputes attractor count and basin entropy from the spec for all 2,987 forms as a control.

## Feature list (fixed here)

Static features (from the four truth tables only), the **candidate set S**:
- **F1 n_constant** — number of nodes whose rule is constant (t_j ∈ {0, 255}). The count of nodes that
  actually depend on their inputs is 4 − F1; Spearman |ρ| is identical, so it is not a separate feature.
- **F2 n_canalizing** — number of non-constant nodes with at least one canalizing input (some input i and
  value v such that fixing input i = v makes the output constant, whatever the other two inputs are).
- **F3 mean_bias** — mean over the four nodes of |popcount(t_j)/8 − 0.5| (0 = balanced rule, 0.5 = constant).
- **F4 net_sensitivity** — Σ over nodes of the average sensitivity of the rule: (1/8) Σ_x #{i : f(x) ≠
  f(x ⊕ e_i)} (range 0..12).
- **F5 n_essential_edges** — Σ over nodes of the number of inputs the rule really depends on (input i is
  essential if some x has f(x) ≠ f(x ⊕ e_i)) (range 0..12).

Dynamic benchmark (**not** in S): **F6 n_fixed_points** — number of states x of the 16-state synchronous map
with next(x) = x. Fixed points are themselves attractors, so F6 is mechanically tied to attractor count; it
is reported as a benchmark only and never enters the best-feature selection.

## Statistics

- ρ = Spearman (ranks with ties averaged). All uncertainty by one bootstrap: 2,000 resamples of the 2,987
  forms with replacement (numpy seed 11); every quantity below is recomputed inside each resample; percentile
  95% intervals.
- **Comparison statistic.** For measure M (entropy or count): best_M = the feature in S with the largest
  |ρ(F, M)|, **re-selected inside every bootstrap resample** (so the interval includes selection noise).
  Δ_M = |ρ(best_M, M)| − ρ(Φ, M). A feature "explains M better than Φ" if the 95% interval for Δ_M lies
  above 0. Per-feature Δ_F,M (no selection) are also reported.
- **Held-out check.** best_M is chosen on the 877 seed-71 triadic forms only; Δ_M is then measured on the
  2,110 seed-89 triadic forms (feature fixed; bootstrap over those 2,110 forms; same seed).
- **Partial ρ.** Spearman partial correlation of Φ and M given the best feature: (r_ΦM − r_ΦF r_MF) /
  √((1 − r_ΦF²)(1 − r_MF²)) on Spearman ρ's, best feature re-selected in each resample. Also the partial
  given **all five** features of S (from the inverse of the Spearman correlation matrix of Φ, M, F1–F5).

## Controls (must reproduce exactly, else the run stops)

- Gate: memoryless triadic Φ = 2.000000, sticky dyadic Φ = 0.000000.
- Spot recompute (PyPhi): first triadic row of each stream (2 rows) matches its CSV.
- 877 + 2,110 = 2,987 triadic forms, no duplicate specs; attractor count and basin entropy recomputed from
  the spec equal the CSV for all 2,987.
- #1459 point values: ρ(Φ, entropy) 0.1017, ρ(Φ, count) 0.1486 on the pool.

## Predicted values (nothing has been computed on these features)

| quantity | predicted point | predicted 95% interval |
|---|---|---|
| `|ρ(best_S, count)|` | 0.25 | [0.19, 0.31] |
| `|ρ(best_S, entropy)|` | 0.20 | [0.14, 0.26] |
| Δ_count | +0.10 | [+0.03, +0.17] |
| Δ_entropy | +0.10 | [+0.02, +0.18] |
| partial ρ(Φ, count \| best) | 0.07 | [0.03, 0.12] |
| partial ρ(Φ, entropy \| best) | 0.05 | [0.01, 0.09] |
| ρ(F6, count) | 0.55 | [0.45, 0.65] |

Basis: only Φ's own weak ρ (about 0.10–0.15) is known; I expect a rule-level feature (bias or sensitivity)
to be a better summary of how many attractors a four-node map has than a tiny rank correlation. This is a
guess about features I have not looked at; the least certain predictions are H5–H7.

## Hypotheses

- **H1.** For count: |ρ(best_S, count)| ≥ 0.20 and the Δ_count interval lower bound > 0.
- **H2.** For entropy: Δ_entropy interval lower bound > 0.
- **H3 (held-out).** The feature chosen on seed-71 triadic forms beats Φ on seed-89 triadic forms for both
  measures (Δ point estimate > 0 for count and for entropy).
- **H4.** Partial ρ(Φ, count | best_S) has a 95% interval lower bound > 0 and a point estimate below the raw
  ρ(Φ, count) = 0.1486.
- **H5.** Partial ρ(Φ, entropy | best_S) has a 95% interval lower bound > 0.
- **H6.** Partial ρ(Φ, count | all five of S) has a 95% interval lower bound > 0.
- **H7.** Partial ρ(Φ, entropy | all five of S) has a 95% interval that includes 0.
- **H8.** Benchmark: ρ(F6, count) ≥ 0.40.
- **H9.** The same feature is best_S for entropy and for count (in the full pool).

## Verdict rules

- Per measure: `FEATURE_BEATS_PHI` if Δ_M lower bound > 0; `PHI_BEATS_FEATURE` if Δ_M upper bound < 0; else
  `TIE_UNRESOLVED`.
- Per measure: `PHI_ADDS_BEYOND_FEATURE` if the partial ρ(Φ, M | best_S) lower bound > 0, else
  `PHI_ABSORBED_BY_FEATURE`.

## Prediction

H1–H4 and H6 hold; H5, H7, H8, H9 hold too, with H5–H7 the least certain. Calls: count and entropy
`FEATURE_BEATS_PHI` and `PHI_ADDS_BEYOND_FEATURE`.
