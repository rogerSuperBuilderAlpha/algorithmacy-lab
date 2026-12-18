# ergodic_n4_phi_fixed_masks — pre-registered hypotheses

Written and committed before any script for this study exists.

## Question

`ergodic_n4_phi_fixed_cells` (PR #1468) found that Φ's link to the number of fixed points is +0.0406 on the 2,629
forms in the 27 (F4, F9) cells, but +0.0853 [+0.0421, +0.1294] inside those cells (paired rise +0.0448), and only
+0.0282 over all 2,987 forms. It did not say **which** of F4 (net sensitivity) and F9 (negative mutual pairs) does the
masking. This study stratifies on F4 alone and on F9 alone, and compares each with the other and with the joint cells.
Secondary: does adding F2, F3 or F7 to the cell definition raise it further?

## Data (no PyPhi scoring planned)

The same 2,987 triadic forms (877 from `seed71_stream.csv`, 2,110 from `seed89_stream.csv`, copied unchanged from
#1468). Φ is the exact PyPhi value in the CSV. Target **F6** = number of fixed points. Features computed from the
spec with the same definitions as #1461–#1468: F4 net sensitivity (a multiple of 1/8; exact levels), F9
n_negative_mutual_pairs, **F2** n_canalizing (non-constant nodes with at least one canalizing input), **F3**
mean_bias (mean over nodes of |fraction of ones − 0.5|; used as the exactly equivalent integer 32 × F3 = Σ over nodes of |#ones − 4|), **F7** n_unate_nodes.

## The common set and the strata (fixed here)

- **Common set** = the 2,629 forms in the 27 (F4, F9) cells with at least 30 forms (#1467/#1468 rule). All primary
  comparisons use this one set, so every pooled ρ below is computed on the same forms and differences are paired.
- **F4-only strata**: exact F4 levels with **≥ 30 forms in the common set**. **F9-only strata**: exact F9 values with
  **≥ 30 forms in the common set**. **Joint cells**: the 27 cells of #1468.
- I counted forms per stratum, not outcomes, before fixing this: the common set has 13 F4 levels (31 to 364 forms
  each, all ≥ 30) and only **3 F9 values (0, 1, 2)** because F9 = 3, 4, 5 occur only in cells below 30 forms. So F9-only
  has 3 strata. Sign-consistency and heterogeneity for F9 therefore rest on 3 strata and are weak by design.
- **Secondary cells** (descriptive of the same ≥ 30 rule): S1 = (F4, F9, F2), S2 = (F4, F9, F3), S3 = (F4, F9, F7),
  S4 = (F4, F9, F2, F3, F7); a cell is used if it has **≥ 30 forms of the common set**. Counted before fixing: S1 34
  cells / 1,942 forms, S2 35 / 1,914, S3 33 / 1,983, S4 7 / 279. S4 covers only 279 forms, so it is descriptive only
  (no hypothesis). Each secondary scheme is compared on **its own covered forms** with the (F4, F9)-cell pooled ρ
  computed on the same forms (cells as defined, no further size rule) and with the unstratified ρ.
- **Supplement (descriptive, no hypothesis):** F4-only and F9-only on the full 2,987-form pool with the same ≥ 30 rule,
  each against the unstratified ρ on the forms it covers.

## Statistics

- ρ = Spearman. **Pooled within-stratum ρ** = Pearson correlation, over all forms of all used strata, of the
  within-stratum centred ranks (ties averaged, subtract the stratum mean rank). Same as #1466–#1468.
- **Uncertainty.** 2,000 simple bootstrap resamples of the forms in the set under analysis (numpy seed 11), with the
  strata labels of the original data; one resample is shared by every statistic of that set, so all differences are
  paired. Percentile 95% intervals.
- **Sign consistency:** among strata with a defined ρ_s, the share with ρ_s > 0. **Heterogeneity:** Cochran's Q on
  Fisher z of the defined ρ_s, weights (n_s − 3)/1.06, χ² p with (k − 1) degrees of freedom (observed data only).
- **Masking calls.** A feature **masks** Φ's link to fixed points if stratifying on it alone raises the pooled ρ
  above the unstratified ρ on the common set with a paired interval lower bound > 0. Overall call: `F4_ONLY`,
  `F9_ONLY`, `BOTH` or `NEITHER_ALONE`; and `JOINT_NEEDED` if the joint cells beat both single-feature schemes
  with lower bounds > 0 in both paired differences.

## Controls (must reproduce exactly, else the run stops)

- Gate: memoryless triadic Φ = 2.000000, sticky dyadic Φ = 0.000000. Spot recompute (PyPhi): first triadic row of
  each stream (2 rows).
- 877 + 2,110 = 2,987 forms, no duplicates; attractor count and basin entropy recomputed from the spec equal the
  CSV; attractor count − cycles = fixed points for all.
- Unstratified ρ(Φ, F6) over all forms +0.0282 (#1463).
- #1468 reproduced: 27 cells, 2,629 forms; pooled joint-cell ρ(Φ, F6) +0.0853; unstratified on the same forms +0.0406.

## Predicted values (nothing has been computed with F4-only or F9-only strata)

| quantity (common set, 2,629 forms) | predicted point | predicted 95% interval |
|---|---|---|
| pooled F4-only ρ(Φ, F6) | 0.07 | [0.03, 0.11] |
| pooled F9-only ρ(Φ, F6) | 0.04 | [0.00, 0.08] |
| joint cells ρ(Φ, F6) (control) | 0.0853 | (as #1468) |
| F4-only − unstratified | 0.03 | [0.00, 0.06] |
| F9-only − unstratified | 0.00 | [−0.03, 0.03] |
| F4-only − F9-only | 0.03 | [−0.01, 0.07] |
| joint − F4-only | 0.01 | [−0.01, 0.04] |
| joint − F9-only | 0.04 | [0.00, 0.09] |
| secondary: each of S1–S3 minus the (F4, F9)-cell ρ on the same forms | 0.00 | [−0.04, 0.04] |

Basis: the partial-correlation formula on the unstratified numbers (ρ(Φ, F4) 0.51, ρ(F4, F6) −0.05, ρ(F9, F6) −0.17,
ρ(Φ, F6) 0.04) points to F4 as the larger masker; I did not look up ρ(Φ, F9), so the F9 numbers are weaker guesses.
#1464's "all features held fixed" partial for fixed points was +0.0579, so extra features are not expected to raise
it further.

## Hypotheses

- **H1.** Pooled F4-only ρ(Φ, F6) has a 95% interval lower bound > 0.
- **H2.** Its point estimate is ≥ 0.06.
- **H3.** F4-only minus unstratified (paired): lower bound > 0 (F4 masks).
- **H4.** F9-only minus unstratified (paired): lower bound > 0 (F9 masks). Predicted NOT to hold.
- **H5.** F4-only minus F9-only (paired): lower bound > 0. Predicted NOT to hold (interval predicted to include 0).
- **H6.** Joint minus F4-only (paired): lower bound > 0. Predicted NOT to hold.
- **H7.** Joint minus F9-only (paired): lower bound > 0.
- **H8.** At least 70% of the F4-only strata with a defined ρ_s have ρ_s > 0.
- **H9.** Cochran p ≥ 0.05 for the F4-only strata.
- **H10.** At least 70% of the F9-only strata (3 strata) have ρ_s > 0 (i.e. all 3). Predicted NOT to hold.
- **H11.** Cochran p ≥ 0.05 for the F9-only strata (df 2).
- **H12.** (secondary) For each of S1, S2, S3, the paired difference (secondary scheme − (F4, F9) cells on the same
  forms) has an interval that includes 0.

## Prediction

H1, H2, H3, H7, H8, H9, H11, H12 true; H4, H5, H6, H10 false. Overall call `F4_ONLY`, not `JOINT_NEEDED`.
