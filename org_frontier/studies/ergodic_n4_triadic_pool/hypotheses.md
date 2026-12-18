# ergodic_n4_triadic_pool — pre-registered hypotheses

Written and committed before any script for this study exists.

## Question

`ergodic_n4_balanced_rep` (PR #1458) found that on independent balanced data the yes/no split carries
most of Φ's link to attractor count and basin entropy (about 85%), but that Φ adds a little inside the
triadic group (seed-89 triadic-only ρ 0.1395 for entropy, 0.1922 for count, below the old 0.20 bar), and
that the fixed 0.80 bar sat inside the uncertainty. This study (a) pools every already-scored triadic form
from the seed-71 and seed-89 streams to pin down the within-triadic ρ(Φ, M), and (b) replaces the fixed
0.80 bar with an estimate of the split's share, ρ(indicator, M) / ρ(Φ, M), with a stratified bootstrap
interval. M is basin entropy or attractor count.

## Data (no new PyPhi scoring planned)

Reuse the committed CSVs, copied unchanged from #1453 and #1458: `results/seed71_stream.csv` (977
forms: 877 triadic, 100 dyadic) and `results/seed89_stream.csv` (2,310 forms: 2,110 triadic, 200
dyadic). Family, Φ and measures are identical to #1432–#1458. Triadic = Φ > 1e-6; dyadic = Φ ≤ 1e-6.
Both streams were scored in order until the 100th / 200th dyadic form, and no spec appears in both
(checked by #1458).

- **Pooled triadic set (part a):** all 877 + 2,110 = **2,987** triadic forms of the two streams.
  Sub-analyses: seed-71 triadic alone (877), seed-89 triadic alone (2,110).
- **Fresh balanced set (part b):** the first 100 dyadic + first 100 triadic of seed 71 and the first 200
  dyadic + first 200 triadic of seed 89: **300 dyadic + 300 triadic**, same set as #1458's descriptive
  "combined fresh 600".

## Disclosure of what was already seen

The 300 balanced triadic forms and the seed-89 balanced 400 were analyzed in #1453/#1458
(fresh-600: ρ(Φ, entropy) 0.1987, ρ(indicator, entropy) 0.1751; ρ(Φ, count) 0.2643, ρ(indicator, count)
0.2357; seed-89 triadic-only 0.1395 and 0.1922). The pooled 2,987-form statistics, the seed-71-only
triadic statistics, and every ratio interval have **not** been computed before this registration; the
predictions below extrapolate from the numbers above. The 2,987 triadic forms overlap the balanced set
(600 forms there include 300 triadic), so part (a) and part (b) are not independent of each other.

## Statistics

- ρ = Spearman. Permutation p: 2,000 permutations of the first variable (numpy seed 7), one-sided,
  p = (1 + #null ≥ obs) / 2,001 (same code as #1458).
- **Part (a) bootstrap:** 2,000 resamples of the triadic forms with replacement (numpy seed 11), percentile
  95% interval for ρ(Φ, entropy), ρ(Φ, count) and the paired difference ρ(Φ, count) − ρ(Φ, entropy)
  (same resample used for all three).
- **Part (b) share:** R_M = ρ(indicator, M) / ρ(Φ, M) on the 300 + 300 set. Bootstrap: 2,000 stratified
  resamples (with replacement within the dyadic and within the triadic group, group sizes fixed; numpy
  seed 11), percentile 95% interval for R_M. (D_M = ρ(indicator, M) − 0.80 ρ(Φ, M) is also reported, as in
  #1458.)

## Controls (must reproduce exactly, else the run stops)

- Gate: memoryless triadic Φ = 2.000000, sticky dyadic Φ = 0.000000.
- Spot recompute from scratch: first triadic and first dyadic rows of each stream (4 rows) match their CSV.
- Counts: 877 / 100 and 2,110 / 200 triadic / dyadic; pooled triadic exactly 2,987; fresh set exactly
  300 + 300; no duplicate specs.
- #1458 reproduced: fresh-600 D_entropy +0.0162 [−0.0151, +0.0499], D_count +0.0242 [−0.0065, +0.0545]
  (ρ(Φ) 0.1987 / 0.2643, ρ(indicator) 0.1751 / 0.2357); seed-89 triadic-only ρ(Φ, entropy) 0.1395 (p 0.0220)
  and ρ(Φ, count) 0.1922 (p 0.0030) on its first 200 triadic forms.

## Predicted values

| quantity | predicted point | predicted 95% interval |
|---|---|---|
| pooled triadic ρ(Φ, entropy) | 0.13 | [0.10, 0.16] |
| pooled triadic ρ(Φ, count) | 0.17 | [0.14, 0.20] |
| paired difference count − entropy | +0.04 | [+0.01, +0.07] |
| share R, entropy | 0.88 | [0.70, 1.05] |
| share R, count | 0.89 | [0.72, 1.05] |

## Hypotheses

- **H1.** Pooled triadic ρ(Φ, entropy) is in [0.10, 0.17] and its 95% interval lower bound is > 0.
- **H2.** Pooled triadic ρ(Φ, count) is in [0.14, 0.22] and its 95% interval lower bound is > 0.
- **H3.** Both pooled intervals are tight: width ≤ 0.08.
- **H4.** Both pooled intervals have upper bound < 0.20 (a weak ladder, below the old bar, not a full ladder).
- **H5.** The paired difference ρ(Φ, count) − ρ(Φ, entropy) is > 0 with its 95% interval excluding 0.
- **H6.** In each stream separately (seed-71 triadic, seed-89 triadic), both ρ(Φ, entropy) and ρ(Φ, count)
  have 95% intervals excluding 0 (four intervals; all must exclude 0).
- **H7.** Share R_entropy point estimate is in [0.80, 0.95].
- **H8.** Share R_count point estimate is in [0.80, 0.95].
- **H9.** Neither share interval has a lower bound ≥ 0.80 (the 0.80 bar cannot be cleared with certainty).
- **H10.** Both share intervals include 1.0 (the split cannot be separated from Φ itself).

## Verdict rules

- Within-triadic call per measure: `LADDER_N4` if the interval lower bound ≥ 0.20; `WEAK_LADDER_N4_PINNED`
  if lower > 0 and upper < 0.20; `NO_LADDER_N4` if the interval includes 0; else `LADDER_AMBIGUOUS`.
- Share call per measure: `BAR_CLEARED` if lower ≥ 0.80; `BAR_FAILED` if upper < 0.80; else
  `BAR_UNRESOLVED`.

## Prediction

H1–H10 all hold. Calls: entropy and count `WEAK_LADDER_N4_PINNED`; share calls `BAR_UNRESOLVED` for both.
The least certain predictions are H10 for count (interval may exclude 1.0 from above) and H6 for seed-71
alone (877 forms give an interval about ±0.07 wide).
