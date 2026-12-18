# ergodic_n4_phi_strata — pre-registered hypotheses

Written and committed before any script for this study exists.

## Question

`ergodic_n4_cycles` (PR #1464) found that rule-level net sensitivity (F4) predicts the number of cycles better
than Φ does (ρ(F4, cycles) +0.2197 vs ρ(Φ, cycles) +0.1556), and that Φ adds nothing once all rule features are
held fixed (+0.0266 [−0.0092, +0.0634]). But Φ and F4 are correlated (ρ +0.5130), so F4 could be standing in for
Φ's level. This study holds Φ exactly fixed: it asks whether F4's link to cycles survives **inside** groups of
forms that share one exact Φ value, and, in the reverse direction, whether Φ tracks cycles inside groups that
share one exact F4 value.

## Data (no PyPhi scoring planned)

The same 2,987 triadic forms (all triadic rows of `results/seed71_stream.csv`, 877, and
`results/seed89_stream.csv`, 2,110, copied unchanged from #1464). Triadic = Φ > 1e-6. Family and measures as
in #1432–#1464. All outcomes and F4 are computed from the spec; Φ is read from the CSV (exact PyPhi value,
6 decimals).

- **F4 net_sensitivity** — Σ over nodes of (1/8) Σ_x #{i : f(x) ≠ f(x ⊕ e_i)}; a multiple of 1/8, so exact levels
  are well defined. (Definition unchanged from #1461–#1464.)
- **Targets:** C1 n_cycles (attractors with cycle length ≥ 2), C3 mean cycle length (over a form's cycles; only
  cycle-bearing forms), K attractor count (all forms). Definitions unchanged from #1464.

## Strata (fixed here)

I looked at the *number of forms per Φ level* (not at any outcome) before fixing the threshold: the pool has
43 distinct Φ levels, and 8 of them have at least 100 forms.

- **Φ strata:** the exact Φ levels (6 decimals) that have **≥ 100 forms** in the pool (8 levels expected,
  covering about 2,543 forms). For C3, a Φ stratum is used only if it has **≥ 50 cycle-bearing forms**; others
  are dropped for C3.
- **F4 strata:** the exact F4 levels that have **≥ 100 forms** in the pool (number of levels not looked at
  before registration). For C3, only F4 strata with ≥ 50 cycle-bearing forms.
- Forms outside qualifying strata are excluded from stratified analyses (their number is reported).

## Statistics

- ρ = Spearman. **Within-stratum ρ_s** = Spearman correlation inside stratum s. **Pooled within-stratum ρ** =
  Pearson correlation, over all forms of all qualifying strata, of the *within-stratum centred ranks* (rank x
  and y inside the stratum, ties averaged, subtract the stratum's mean rank).
- **Uncertainty.** 2,000 stratified bootstrap resamples (numpy seed 11): resample the forms of each stratum with
  replacement keeping stratum sizes fixed; every ρ_s and the pooled ρ are recomputed inside each resample;
  percentile 95% intervals.
- **Sign consistency:** the number of strata whose ρ_s has the same sign as the pooled ρ, and the number whose
  own interval excludes 0.
- **Heterogeneity:** Cochran's Q on Fisher z of the ρ_s with weights (n_s − 3)/1.06 (Spearman variance
  approximation), p from χ² with (k − 1) degrees of freedom (observed data only).
- **Survival ratio** = pooled within-stratum ρ / unstratified ρ on the same forms.
- Both directions: (A) x = F4, strata = Φ levels; (B) x = Φ, strata = F4 levels. Targets C1, C3, K in each.
- **Supplement (descriptive, no hypothesis):** (A) with F9 n_negative_mutual_pairs (definition from #1463) as x
  for C3, since F9 was the best predictor of cycle length in #1464.

## Controls (must reproduce exactly, else the run stops)

- Gate: memoryless triadic Φ = 2.000000, sticky dyadic Φ = 0.000000. Spot recompute (PyPhi): first triadic row of
  each stream (2 rows).
- 877 + 2,110 = 2,987 triadic forms, no duplicate specs; attractor count and basin entropy recomputed from the
  spec equal the CSV; fixed points + cycles = attractor count for all.
- #1464 / #1463 unstratified values on the pool (4 dp): ρ(F4, C1) +0.2197, ρ(Φ, C1) +0.1556, ρ(F4, K) +0.1356,
  ρ(Φ, K) +0.1486, ρ(F4, C3) +0.0091 and ρ(Φ, C3) +0.0775 (on the 2,382 cycle-bearing forms), ρ(Φ, F4) +0.5130.

## Predicted values (nothing has been computed within strata)

| quantity | predicted point | predicted 95% interval |
|---|---|---|
| (A) pooled within-Φ-stratum ρ(F4, C1) | 0.19 | [0.14, 0.24] |
| (A) pooled within-Φ-stratum ρ(F4, K) | 0.12 | [0.07, 0.17] |
| (A) pooled within-Φ-stratum ρ(F4, C3) | 0.00 | [−0.05, +0.05] |
| (B) pooled within-F4-stratum ρ(Φ, C1) | 0.05 | [0.01, 0.09] |
| (B) pooled within-F4-stratum ρ(Φ, K) | 0.09 | [0.04, 0.14] |
| (B) pooled within-F4-stratum ρ(Φ, C3) | 0.08 | [0.03, 0.13] |

Basis: the ordinary partial formula on the known unstratified correlations (ρ(Φ, F4) 0.51, ρ(F4, C1) 0.22,
ρ(Φ, C1) 0.16, ρ(F4, C3) 0.01, ρ(Φ, C3) 0.08) predicts that F4's link to cycles mostly survives holding Φ fixed
and that Φ's survives holding F4 fixed only weakly. These are guesses.

## Hypotheses

- **H1.** (A) Pooled within-Φ-stratum ρ(F4, C1) has a 95% interval lower bound > 0.
- **H2.** (A) Its point estimate is ≥ 0.15 (F4's link survives mostly intact).
- **H3.** (A) At least 7 of the (expected) 8 Φ strata have ρ_s(F4, C1) > 0 (consistent sign).
- **H4.** (A) Cochran's Q for ρ_s(F4, C1) has p ≥ 0.05 (no evidence the effect differs across strata).
- **H5.** (A) Pooled within-Φ-stratum ρ(F4, K) has a lower bound > 0.
- **H6.** (A) Pooled within-Φ-stratum ρ(F4, C3) has an interval that includes 0 (F4 does not predict cycle length).
- **H7.** (B) Pooled within-F4-stratum ρ(Φ, C1) has a lower bound > 0 (Φ still tracks cycles at fixed F4).
- **H8.** (B) That pooled ρ(Φ, C1) is ≤ 0.104 (at least a third below the unstratified 0.1556).
- **H9.** (B) Pooled within-F4-stratum ρ(Φ, C3) has a lower bound > 0.
- **H10.** (B) Pooled within-F4-stratum ρ(Φ, K) has a lower bound > 0.

## Verdict rules

Per direction and target: `SURVIVES` if the pooled interval lower bound > 0 and the survival ratio ≥ 0.5;
`SHRINKS` if the lower bound > 0 and the ratio < 0.5; `ABSORBED` if the interval includes 0 (or lies below 0).

## Prediction

H1–H10 all hold, with H7 (lower bound of a ρ of about 0.05) and H8 the least certain. Calls: (A) C1 and K
`SURVIVES`, C3 `ABSORBED`; (B) C1 `SURVIVES` or `SHRINKS`, K `SURVIVES`, C3 `SURVIVES`.
