# ergodic_n4_sorted_sensitivity — pre-registered hypotheses

Written and committed before any script for this study exists.

## Question

In #1469 (`ergodic_n4_phi_fixed_masks`), holding F4 (net sensitivity, the sum of the four node sensitivities) fixed raised
the pooled within-stratum ρ(Φ, fixed points) from +0.0406 to +0.0877 on the 2,629-form common set of seeds 71 + 89.
In #1470 (`ergodic_n4_f4_parts`) no single part of F4 reproduced that fully: the third-largest node sensitivity
gave +0.0779 (78% of the gain) and the number of sensitive nodes at s > 1.5 gave +0.0700 (62%). In #1471
(`ergodic_n4_fresh_replication`, 1,800 fresh triadic forms from seed 107) the F4 masking did **not** replicate: none
+0.0701, F4-alone +0.0722. This study asks whether any stratifier built from the **sorted sensitivity vector** masks
Φ's link to fixed points in **both** samples, or whether the old-sample masking was a feature of that sample.

## Data (no new PyPhi scoring planned)

- **OLD** = the 2,987 triadic forms of `results/seed71_stream.csv` (877) and `results/seed89_stream.csv` (2,110), copied unchanged
  from #1469/#1470 (md5 equal).
- **FRESH** = the 1,800 triadic forms of `results/seed107_stream.csv` (1,953 scored forms, 153 dyadic dropped), copied
  unchanged from #1471 (branch `study/dec13-ergo-n4-fresh-replication`; md5 checked against the raw file on that branch).
- Φ is the exact PyPhi value in the CSV. Fixed points F6 = attractor count − number of cycles, computed from the spec as in
  #1463–#1471. Triadic means Φ > 1e-6.

## Stratifiers (fixed here)

For node j with truth table f on its three inputs, the integer node sensitivity is 8·s_j = the number of pairs (x, i) with
f(x) ≠ f(x ⊕ e_i), x over the 8 input patterns, i over the 3 inputs (0 to 24). Sort the four values in descending order:
v1 ≥ v2 ≥ v3 ≥ v4. Then 8·F4 = v1 + v2 + v3 + v4.

Pair stratifiers (top and bottom of the sorted vector):

- **B1** (v1 + v2, v3 + v4): sum of the two largest and sum of the two smallest node sensitivities. This is a refinement of F4
  (F4 is the total of the two coordinates).
- **B2** v1 + v2 alone (sum of the two largest).
- **B3** v3 + v4 alone (sum of the two smallest).

Other coarsenings of the sorted vector:

- **B4** (v1, v4): largest and smallest.
- **B5** (v2, v3): the two middle values.
- **B6** (v1 + v4, v2 + v3): outer pair sum and inner pair sum.
- **B7** (v3, number of nodes with 8·s_j > 12): the third-largest value together with the count of sensitive nodes at s > 1.5
  (the two parts that came closest in #1470).

Counts of sensitive nodes as sole stratifiers:

- **N1** number of nodes with s_j > 1.0 (8·s_j > 8).
- **N2** number of nodes with s_j > 2.0 (8·s_j > 16).

Reference stratifiers (not new; they carry the controls): **N3** number of nodes with s_j > 1.5 and **A5** v3 alone, both from #1470,
and **F4** (13 levels in OLD, 12 in FRESH) from #1469/#1471.

## Common set and the ≥ 30 rule (fixed here, as in #1469–#1471)

- **Common set** of a sample = the forms in an exact (F4, F9) cell (F9 = number of negative mutual pairs) that holds ≥ 30 forms of that
  sample: **2,629 forms** in OLD (27 cells, #1467–#1470) and **1,566 forms** in FRESH (25 cells, #1471).
- For stratifier X, strata are the exact levels of X that hold ≥ 30 forms of the common set. Forms in other levels are not used for X.
  Everything for X in that sample is computed on **X's covered forms**: the no-strata ρ, the F4-alone ρ (F4 levels, no further size
  rule) and the X-strata ρ, so every difference is paired and on the same forms.
- I counted forms per level (never Φ or outcomes) before fixing the stratifier list. Coverage = levels used of levels present,
  covered forms. OLD: B1 30/75, 2,246; B2 8/12, 2,586; B3 8/10, 2,610; B4 15/25, 2,514; B5 12/25, 2,501; B6 25/64, 2,285; B7 11/15, 2,585;
  N1 3/4, 2,622; N2 3/3, 2,629; N3 5/5, 2,629; A5 5/6, 2,613. FRESH: B1 20/70, 1,105; B2 7/12, 1,513; B3 8/10, 1,553; B4 14/24, 1,465;
  B5 9/24, 1,403; B6 19/61, 1,215; B7 10/15, 1,526; N1 3/4, 1,562; N2 3/3, 1,566; N3 4/5, 1,541; A5 5/6, 1,554.
  The pair stratifiers B1, B4–B7 are coverage-limited, especially in FRESH; B1 and B6 cover under 80% of FRESH.

## Statistics (same as #1469–#1471)

- ρ = Spearman. **Pooled within-stratum ρ** = Pearson correlation, over all forms of all used strata, of the within-stratum
  centred ranks (ties averaged). Outcome: ρ(Φ, fixed points).
- **Uncertainty.** 2,000 simple bootstrap resamples of the covered forms (numpy `default_rng(11)`, started afresh for each stratifier
  and sample) with the original strata labels; one resample is shared by every statistic of that stratifier and sample, so differences are
  paired; percentile 95% intervals.
- **Gain ratio** = (ρ_X − ρ_none) / (ρ_F4 − ρ_none) on the same forms (descriptive; undefined-looking when the F4 gain is near zero, as it is in FRESH).
- **Cross-sample difference** D_X = (X − none)_OLD − (X − none)_FRESH. OLD and FRESH are independent samples, so the draws of the two
  bootstraps are subtracted index by index; percentile 95% interval.
- Sign consistency and Cochran's Q (Fisher z, weights (n_s − 3)/1.06) are reported per stratifier and sample, descriptive only.
- No correction for the number of stratifiers is applied; 9 new stratifiers × 2 samples are read as exploratory, which is why the call
  needs both samples.

## Call rules (fixed here)

Per sample, per stratifier (the #1470 rule): `EXCEEDS_F4` if X − F4 has lower bound > 0; else `REPRODUCES` if X − none has lower bound
> 0 and the X − F4 interval includes 0; `PARTIAL` if X − none has lower bound > 0 and X − F4 has upper bound < 0; `NOT_MASKING`
otherwise. A stratifier **masks in a sample** when its X − none lower bound > 0.

Across samples: **CONSISTENT** if it masks in both OLD and FRESH; **OLD_ONLY** / **FRESH_ONLY** if in one; **NEITHER** if in none.
**SAME_DIRECTION** (descriptive) if the X − none point estimate is > 0 in both.

## Controls (must reproduce exactly, else the run stops)

- Gate: memoryless triadic Φ = 2.000000, sticky dyadic Φ = 0.000000. Spot recompute with PyPhi of the first triadic row of seed 71 and of seed 107 (2 rows).
- OLD: 877 + 2,110 = 2,987 forms, no duplicates; FRESH: 1,800 triadic forms, no duplicates, no overlap with OLD; attractor count and
  basin entropy recomputed from the spec equal the CSV; attractor count − cycles = fixed points; Σ 8·s_j = 8·F4.
- OLD all-forms ρ(Φ, F6) +0.0282; FRESH all-forms ρ(Φ, F6) +0.0509.
- #1469 on OLD: 2,629 forms, none +0.0406, F4-alone +0.0877. #1470 on OLD: A5 +0.0779 on 2,613 forms and N3 +0.0700 on 2,629 forms.
- #1471 on FRESH: 1,566 forms, none +0.0701, F4-alone +0.0722.

## Predicted values (nothing has been computed with any new stratifier)

| quantity | predicted point | predicted 95% interval |
|---|---|---|
| B1 pooled ρ, OLD | 0.08 | [0.04, 0.12] |
| B1 − none, OLD | +0.04 | [+0.00, +0.08] |
| B1 − none, FRESH | 0.00 | [−0.04, +0.04] |
| B2 − none, OLD | +0.02 | [−0.01, +0.05] |
| B3 − none, OLD | +0.03 | [+0.00, +0.06] |
| N1 − none, OLD | +0.01 | [−0.01, +0.03] |
| N2 − none, OLD | +0.02 | [0.00, +0.04] |
| any new stratifier X − none, FRESH | 0.00 | [−0.05, +0.05] |
| B1 − F4, OLD | 0.00 | [−0.03, +0.03] |

Basis: F4 and its parts gained in OLD and not in FRESH (#1469–#1471), and the stratifiers are all recombinations of the same four
numbers, so I expect OLD gains of the size already seen and FRESH gains near zero.

## Hypotheses

- **H1.** B1 masks in OLD (B1 − none lower bound > 0).
- **H2.** B1 masks in FRESH. Predicted NOT to hold.
- **H3.** B2 masks in OLD. Predicted NOT to hold.
- **H4.** B3 masks in OLD.
- **H5.** N1 masks in OLD. Predicted NOT to hold.
- **H6.** N2 masks in OLD.
- **H7.** At least one of the nine new stratifiers (B1–B7, N1, N2) is CONSISTENT (masks in both samples). Predicted NOT to hold.
- **H8.** N3 (s > 1.5) masks in FRESH. Predicted NOT to hold.
- **H9.** A5 (third-largest) masks in FRESH. Predicted NOT to hold.
- **H10.** For at least 9 of the 11 non-F4 stratifiers (B1–B7, N1–N3, A5 — 11 in all), the FRESH X − none point estimate is below the OLD one.
- **H11.** No new stratifier (B1–B7, N1, N2) has X − F4 lower bound > 0 in either sample (none exceeds F4).
- **H12.** B1 − F4 in OLD includes 0 (the top/bottom split adds nothing beyond F4).
- **H13.** D_F4 = (F4 − none)_OLD − (F4 − none)_FRESH has lower bound > 0 (F4's OLD gain is distinguishable from its FRESH gain). Predicted NOT to hold:
  both intervals are wide.

## Prediction

H1, H4, H6, H10, H11, H12 true; H2, H3, H5, H7, H8, H9, H13 false (no stratifier masks in both samples).
