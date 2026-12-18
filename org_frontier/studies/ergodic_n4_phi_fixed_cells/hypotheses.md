# ergodic_n4_phi_fixed_cells — pre-registered hypotheses

Written and committed before any script for this study exists.

## Question

`ergodic_n4_phi_cells` (PR #1467) found that inside cells sharing one exact (F4, F9) pair, Φ still tracks the
attractor count (pooled within-cell ρ +0.1070 [+0.0616, +0.1543]) but not the number of cycles (+0.0389
[−0.0080, +0.0847]). Attractor count = fixed points + cycles, so the remaining link should sit with **fixed
points**. That is puzzling, because over all 2,987 forms ρ(Φ, fixed points) is only +0.0282 (#1463), and #1464
found that F9 predicts fixed points (−0.1667) while Φ adds only +0.0579 [+0.0218, +0.0923] once all rule
features are held fixed. This study tests Φ against fixed points inside the same cells, with the same cell rule.

**Note on "attractor count minus cycles".** Because every attractor is a fixed point or a cycle,
attractor count − number of cycles equals the number of fixed points **exactly** (checked as a control, as in
#1464). So "fixed points" and "count minus cycles" are one target here, F6. The distinct second question,
"what is left of Φ's link to attractor count once cycles are taken out", is answered with a **within-cell partial
correlation** ρ(Φ, K | C1) (and, descriptively, ρ(Φ, K | F6)).

## Data (no PyPhi scoring planned)

The same 2,987 triadic forms (877 from `seed71_stream.csv`, 2,110 from `seed89_stream.csv`, copied unchanged
from #1467). Φ is the exact PyPhi value in the CSV; F4 and F9 as in #1467; targets from the spec:

- **F6** number of fixed points (all forms).
- **C1** number of cycles (attractors of length ≥ 2), **K** attractor count (all forms).

## Cell rule (identical to #1467, fixed there before any outcome was seen)

Cell = one exact (F4, F9) pair; used if it has **≥ 30 forms** in the pool: 27 cells covering 2,629 forms (as in
#1467; this is re-checked as a control). Forms in other cells are excluded. A cell with a constant Φ or target
has an undefined ρ_s: it stays in the pooled statistics and is left out of the sign counts and the heterogeneity test.

## Statistics

- ρ = Spearman. **Pooled within-cell ρ** = Pearson correlation, over all forms of all used cells, of the
  within-cell centred ranks (ties averaged, subtract the cell's mean rank). Same as #1466 and #1467.
- **Pooled within-cell partial ρ(Φ, K | Z)** (Z = C1 or F6) = the partial correlation computed from the three
  pooled within-cell centred-rank vectors: (r_ΦK − r_ΦZ r_KZ) / √((1 − r_ΦZ²)(1 − r_KZ²)).
- **Uncertainty.** 2,000 stratified bootstrap resamples (numpy seed 11): resample the forms of each cell with
  replacement keeping cell sizes fixed; one resample is shared by all statistics, so every difference is paired;
  percentile 95% intervals.
- **Sign consistency:** among cells with a defined ρ_s, the share with ρ_s > 0. **Heterogeneity:** Cochran's Q on
  Fisher z of the defined ρ_s, weights (n_s − 3)/1.06, p from χ² with (k − 1) degrees of freedom.
- **Survival ratio** = pooled within-cell ρ / unstratified ρ(Φ, target) on the same forms, reported only if the
  unstratified value is above 0.01. Verdict per target: `SURVIVES` if the interval lower bound > 0 and ratio
  ≥ 0.5 (or ratio not reported); `SHRINKS` if lower bound > 0 and ratio < 0.5; `ABSORBED` if the interval includes 0.
- **Paired comparisons (same resamples):** (i) ρ_cell(Φ, F6) − ρ_unstratified(Φ, F6) on the same forms (does
  holding F4 and F9 fixed *raise* the link?); (ii) ρ_cell(Φ, F6) − ρ_cell(Φ, C1) (do fixed points carry more of
  Φ's link than cycles do?).

## Controls (must reproduce exactly, else the run stops)

- Gate: memoryless triadic Φ = 2.000000, sticky dyadic Φ = 0.000000. Spot recompute (PyPhi): first triadic row of
  each stream (2 rows).
- 877 + 2,110 = 2,987 forms, no duplicates; attractor count and basin entropy recomputed from the spec equal the CSV;
  K − C1 = F6 for all forms.
- Unstratified on all forms (4 dp): ρ(Φ, K) +0.1486, ρ(Φ, C1) +0.1556, **ρ(Φ, F6) +0.0282**.
- #1467 reproduced: 27 cells covering 2,629 forms; pooled within-cell ρ(Φ, K) +0.1070 and ρ(Φ, C1) +0.0389.

## Predicted values (nothing has been computed within cells for F6)

| quantity | predicted point | predicted 95% interval |
|---|---|---|
| pooled within-cell ρ(Φ, F6) | 0.07 | [0.03, 0.11] |
| unstratified ρ(Φ, F6) on the cell forms | 0.03 | [−0.01, 0.07] |
| ρ_cell(Φ, F6) − ρ_unstratified(Φ, F6) | 0.04 | [0.00, 0.08] |
| ρ_cell(Φ, F6) − ρ_cell(Φ, C1) | 0.03 | [−0.03, 0.09] |
| pooled within-cell partial ρ(Φ, K \| C1) | 0.10 | [0.06, 0.14] |
| pooled within-cell partial ρ(Φ, K \| F6) (descriptive) | 0.07 | [0.02, 0.12] |

Basis: K = F6 + C1, so ρ_cell(Φ, K) +0.107 with ρ_cell(Φ, C1) +0.039 leaves room for about +0.07 in F6; #1464's
"all features held fixed" partial for F6 was +0.0579. The puzzle predicts a **suppression** story: F4 and F9 are
related to both Φ and F6 with opposite signs, so conditioning on them raises Φ's link to fixed points. Guesses.

## Hypotheses

- **H1.** Pooled within-cell ρ(Φ, F6) has a 95% interval lower bound > 0.
- **H2.** Its point estimate is ≥ 0.05.
- **H3.** At least 70% of the cells with a defined ρ_s have ρ_s(Φ, F6) > 0.
- **H4.** Cochran's Q for ρ_s(Φ, F6) has p ≥ 0.05.
- **H5.** The paired difference ρ_cell(Φ, F6) − ρ_unstratified(Φ, F6) has an interval lower bound > 0 (conditioning
  on F4 and F9 raises the link).
- **H6.** The paired difference ρ_cell(Φ, F6) − ρ_cell(Φ, C1) has an interval lower bound > 0. Predicted NOT to hold
  (interval predicted to include 0).
- **H7.** Pooled within-cell partial ρ(Φ, K | C1) has a lower bound > 0 and a point estimate ≥ 0.07.

## Prediction

H1, H2, H3, H4, H5, H7 true; H6 false. Calls: F6 `SURVIVES` (or ratio not reported if the unstratified value is
≤ 0.01 on these forms).
