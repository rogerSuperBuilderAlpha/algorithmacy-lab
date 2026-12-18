# ergodic_n4_pooled_highf4_no71 — pre-registered hypotheses

Written and committed before any analysis code of this study exists and before any pooled value over seeds 89, 107, 131 and 137 is computed.

## What I already know (disclosed)

From #1519 (five seeds, seed units), high-F4 (F4 >= 6.25) sets and their F6 = 0 shares:

| seed | high-F4 forms | share F6 = 0 |
|---|---|---|
| 71 | 320 | 0.3969 |
| 89 | 938 | 0.3166 |
| 107 | 808 | 0.3082 |
| 131 | 593 | 0.3153 |
| 137 | 583 | 0.2813 |

The pooled share over the four seeds other than 71 has not been computed. #1501's Gap_hi compared seed 71 with seeds 89 + 107 only (+0.0842, sets 320 and 1,746).

## Question

What is the ordinary high-F4 F6 = 0 share, pooled over seeds 89, 107, 131 and 137, with an interval, and how far does seed 71 depart from it?

Reanalysis of committed scores only; no new PyPhi scoring of forms. No node feature, function class, loop-sign or basin statistic is used, and the sia early stop is not studied.

## Definitions

- **Seed units** as in #1519: seeds 71 and 89 from the common set of the OLD sample (71 + 89); seeds 107, 131 and 137 each from the common set of its own sample. Common set = (F4, F9) cells with >= 30 forms of the sample, then F4 levels with >= 30 forms; then split by seed and keep F4 levels with >= 30 forms of that seed.
  Expected units 671 / 1,840 / 1,566 / 1,173 / 1,142.
- **High-F4 set** of a seed: its unit forms with F4 >= 6.25 (8*F4 >= 50). Share = fraction with F6 = 0.
- **Pooled ordinary share** q_o = share of F6 = 0 forms in the high-F4 sets of seeds 89, 107, 131 and 137 taken together (form-weighted).
- **Unweighted ordinary share** q_u = mean of the four seed shares (reported, not used for calls).
- **Departure** G = q_71 - q_o.
- **Intervals:** bootstrap, 2,000 resamples within each seed unit, numpy `default_rng(11)`, order 71, 89, 107, 131, 137, percentile 95%.
- **Heterogeneity among the four ordinary seeds:** Cochran's Q on the four shares with binomial variances q(1 - q)/n (a seed with q in {0, 1} is not expected); p_Q from chi-square with 3 degrees of freedom. HOMOGENEOUS if p_Q >= 0.05, else HETEROGENEOUS.

## Controls (must pass, else the run stops)

- Gate (memoryless triadic Phi = 2.000000, sticky dyadic Phi = 0.000000); PyPhi spot recompute of the first triadic row of each of the five seeds; attractor count and basin entropy recomputed from spec equal the CSV for every triadic form; count - cycles = fixed points; no duplicate specs across seeds 23, 37, 53, 71, 89, 107, 131, 137.
- Triadic counts 877 / 2,110 / 1,800 / 1,500 / 1,500; seed units 671 / 1,840 / 1,566 / 1,173 / 1,142.
- #1519 per-seed high-F4 sets and shares reproduced: 320 / 938 / 808 / 593 / 583 and 0.3969 / 0.3166 / 0.3082 / 0.3153 / 0.2813.
- #1501 reproduced: Gap_hi (seed 71 against seeds 89 + 107) +0.0842 with sets 320 and 1,746.

## Hypotheses

- **H1.** The pooled ordinary share q_o lies between 0.28 and 0.33.
- **H2.** The departure G is positive and its 95% bootstrap interval excludes 0.
- **H3.** G is larger than #1501's Gap_hi of +0.0842.
- **H4.** The four ordinary seeds are HOMOGENEOUS (p_Q >= 0.05).
- **H5.** Seed 71's share is above the upper end of the 95% interval of q_o, and seed 71's own 95% interval does not overlap the 95% interval of q_o.
- **H6.** The unweighted share q_u is within 0.01 of q_o.
- **H7.** Each of the four ordinary seeds has a share below seed 71's share.
- **H8.** The width of the 95% interval of q_o is below 0.05.

## Predictions

The four ordinary shares sit between 0.2813 and 0.3166, so the pooled value should be near 0.31 and seed 71 about 0.09 above it. I expect all of H1-H8 true; H4 is the least sure, because seed 137 (0.2813) is a little below the other three.
