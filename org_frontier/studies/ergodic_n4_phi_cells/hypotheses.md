# ergodic_n4_phi_cells — pre-registered hypotheses

Written and committed before any script for this study exists.

## Question

`ergodic_n4_phi_strata` (PR #1466) found that inside groups of forms sharing one exact F4, Φ still tracks the
attractor count (pooled ρ +0.1003 [+0.0607, +0.1404]) and the mean cycle length (+0.0658 [+0.0210, +0.1114]),
though not the number of cycles (+0.0380 [−0.0022, +0.0810]). F4 and F9 (number of negative mutual pairs, the best
single predictor of cycle length) are the two rule features that predicted cycles best. This study asks what Φ
carries about attractor count and mean cycle length **beyond both F4 and F9 together**, by working inside cells
that share one exact F4 value **and** one exact F9 value. Secondary: does Φ's link to cycles differ between
period-2 cycles and cycles of length ≥ 3?

## Data (no PyPhi scoring planned)

The same 2,987 triadic forms (all triadic rows of `results/seed71_stream.csv`, 877, and
`results/seed89_stream.csv`, 2,110, copied unchanged from #1466). Φ is the exact PyPhi value in the CSV. F4 and
F9 are computed from the spec exactly as in #1466 and #1463. Targets are computed from the spec:

- **K** attractor count (all forms) — primary.
- **C3** mean cycle length over a form's cycles (cycle-bearing forms only) — primary.
- **P2** number of cycles of length exactly 2 (all forms) — secondary.
- **L3** number of cycles of length ≥ 3 (all forms) — secondary. (P2 + L3 = the number of cycles C1.)
- **C1** number of cycles (all forms) — tertiary, descriptive only (no hypothesis).

## Cell-size rule (fixed here)

I counted forms per (F4, F9) cell, and no outcomes, before fixing the threshold: the pool occupies 73 cells
(F9 takes the values 0 to 5, F4 is a multiple of 1/8); a threshold of 30 gives 27 cells covering 2,629 forms.

- **Cell** = one exact (F4, F9) pair. A cell is **used if it has ≥ 30 forms** in the pool (K, P2, L3, C1).
- For C3, a used cell must also have **≥ 30 cycle-bearing forms**; other cells are dropped for C3.
- Forms in cells below the threshold are excluded from the cell analyses (their number is reported).
- A cell whose Φ or target is constant has an undefined within-cell ρ: it stays in the pooled statistic (its
  centred ranks are zero) and is left out of the sign counts and the heterogeneity test.

## Statistics

- ρ = Spearman. **Within-cell ρ_s** = Spearman correlation of Φ with the target inside cell s. **Pooled
  within-cell ρ** = Pearson correlation, over all forms of all used cells, of the within-cell centred ranks
  (rank Φ and the target inside the cell, ties averaged, subtract the cell's mean rank). Same definition as #1466.
- **Uncertainty.** 2,000 stratified bootstrap resamples (numpy seed 11): resample the forms of each cell with
  replacement keeping cell sizes fixed; one resample is shared by all targets, so differences between targets are
  paired; percentile 95% intervals.
- **Sign consistency:** among cells with a defined ρ_s, the share with ρ_s > 0.
- **Heterogeneity:** Cochran's Q on Fisher z of the defined ρ_s with weights (n_s − 3)/1.06, p from χ² with
  (k − 1) degrees of freedom (observed data only).
- **Survival ratio** = pooled within-cell ρ / unstratified ρ(Φ, target) on the same forms.
- **Verdict per target:** `SURVIVES` if the pooled interval lower bound > 0 and the ratio ≥ 0.5; `SHRINKS` if the
  lower bound > 0 and the ratio < 0.5; `ABSORBED` if the interval includes 0 (or lies below 0).

## Controls (must reproduce exactly, else the run stops)

- Gate: memoryless triadic Φ = 2.000000, sticky dyadic Φ = 0.000000. Spot recompute (PyPhi): first triadic row of
  each stream (2 rows).
- 877 + 2,110 = 2,987 triadic forms, no duplicate specs; attractor count and basin entropy recomputed from the spec
  equal the CSV; P2 + L3 = cycles and fixed points + cycles = attractor count for all forms.
- Unstratified (4 dp): ρ(Φ, K) +0.1486, ρ(Φ, C1) +0.1556, ρ(Φ, C3) +0.0775 (2,382 cycle-bearing forms).
- #1466 within-F4 results reproduced with its own rule (F4 levels with ≥ 100 forms; ≥ 50 cycle-bearing for C3):
  pooled ρ(Φ, K) +0.1003, ρ(Φ, C1) +0.0380, ρ(Φ, C3) +0.0658.

## Predicted values (nothing has been computed inside cells)

| quantity | predicted point | predicted 95% interval |
|---|---|---|
| pooled within-cell ρ(Φ, K) | 0.09 | [0.04, 0.14] |
| pooled within-cell ρ(Φ, C3) | 0.05 | [0.00, 0.10] |
| pooled within-cell ρ(Φ, L3) (secondary) | 0.06 | [0.01, 0.11] |
| pooled within-cell ρ(Φ, P2) (secondary) | 0.03 | [−0.02, 0.08] |
| pooled within-cell ρ(Φ, L3) − ρ(Φ, P2) | 0.03 | [−0.03, 0.09] |

Basis: #1466's within-F4 numbers (K 0.10, C3 0.066, C1 0.038) and the overall ρ(Φ, C3) = 0.0775, which says Φ
leans toward longer cycles. Guesses; the L3 and P2 numbers have no earlier run behind them.

## Hypotheses

- **H1.** Pooled within-cell ρ(Φ, K) has a 95% interval lower bound > 0.
- **H2.** Its point estimate is ≥ 0.07 (at least 70% of #1466's within-F4 value survives adding F9).
- **H3.** Pooled within-cell ρ(Φ, C3) has a lower bound > 0.
- **H4.** Its point estimate is ≥ 0.04.
- **H5.** At least 70% of the cells with a defined ρ_s have ρ_s(Φ, K) > 0.
- **H6.** More than 50% of the cells with a defined ρ_s have ρ_s(Φ, C3) > 0.
- **H7.** Cochran's Q for ρ_s(Φ, K) has p ≥ 0.05 (no evidence the effect differs across cells).
- **H8.** Cochran's Q for ρ_s(Φ, C3) has p ≥ 0.05.
- **H9.** (secondary) Pooled within-cell ρ(Φ, L3) has a lower bound > 0 (Φ tracks cycles of length ≥ 3).
- **H10.** (secondary) Pooled within-cell ρ(Φ, P2) has an interval that includes 0.
- **H11.** (secondary) The paired difference ρ(Φ, L3) − ρ(Φ, P2) has an interval that excludes 0. Predicted NOT to hold.

## Prediction

H1–H10 hold, H11 does not (10 of 11 supported if H11 fails as predicted… counted as a supported prediction of
failure; the scored result below is the plain truth value of each statement). Calls: K `SURVIVES`, C3 `SURVIVES`
or `SHRINKS`, L3 `SURVIVES` or `SHRINKS`, P2 `ABSORBED`.
