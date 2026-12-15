# ergodic_n4_f4_level_heterogeneity — pre-registered hypotheses

Written and committed before any script for this study exists. No unit-level statistic and no moderator has been computed on any
data. Before writing this I read two existing outputs: #1469's per-F4-level table (old sample) and #1471's summary lines (fresh
sample: 1,566 common-set forms, 12 F4 strata, none +0.0701, F4-alone +0.0722). Nothing else was looked at.

## Why

#1469 stratified on F4 (net sensitivity, the sum of the four node sensitivities) and found that Φ's link to fixed points rose from
+0.0406 to +0.0877. The link inside single F4 levels ran from −0.076 (F4 = 7.50) to +0.181 (F4 = 5.50). #1471 drew a fresh seed
(107) and the rise did not appear (F4-alone − none = +0.0021 [−0.0340, +0.0405]). So the question is: **what separates F4 levels
where Φ tracks fixed points from levels where it does not — or is the spread just sampling noise?**

## Data (no new scoring, no new PyPhi runs beyond the 3-row spot check)

- **OLD** = triadic forms (Φ > 1e-6) of the seed-71 and seed-89 streams: 2,987 forms. **FRESH** = triadic forms of the seed-107
  stream: 1,800 forms. The three CSVs are copied unchanged from #1469 and #1471. Φ is exact IIT 4.0 (PyPhi pinned at b78d0e342,
  `/workspace/obgs-venv/bin/python`; `graphillion` is an import stub in that venv, disclosed in FINDINGS.md).
- Definitions are those of #1461–#1471: F6 fixed points, C1 cycles (attractors of length ≥ 2), F4 net sensitivity (as the integer
  8·F4), F9 negative two-way pairs, node sensitivities as in #1470. ρ = Spearman.

## Units (fixed here)

- Within each sample separately: the **common set** = forms in (F4, F9) cells with ≥ 30 forms of that sample; **units** = F4 levels
  with ≥ 30 forms of that sample's common set (the #1469 / #1471 rule). Expected: OLD 13 units, 2,629 forms; FRESH 12 units,
  1,566 forms (both as in #1469 and #1471; these are controls). A unit is (sample, F4 level); there are about 25 units in all.
- Per unit: n_u, ρ_u = ρ(Φ, F6) on the unit's forms, z_u = atanh ρ_u, weight w_u = (n_u − 3) / 1.06 (as the Cochran Q of #1469).
  A unit whose F6 is constant has no ρ_u and is dropped (counted and reported).

## Candidate explanations (moderators, one per unit) and their predicted direction

| id | moderator (computed on the unit's forms) | predicted sign of its slope on ρ_u | why |
|---|---|---|---|
| M1 | standard deviation of Φ | + | where Φ varies more, any link shows up more |
| M2 | share of forms with at least one cycle (C1 ≥ 1) | − | Φ's strong link is to cycles; in cycle-heavy levels it may crowd out the fixed-point link |
| M3 | share of forms with F9 ≥ 1 (a negative two-way pair) | + | the F9 = 2 stratum of #1469 had the highest link (+0.101) |
| M4 | mean third-largest node sensitivity | + | #1470: the third-largest sensitivity reproduced much of F4's masking |
| M5 | standard deviation of F6 (simple range restriction on the outcome) | + | a level with little spread in fixed points leaves little to correlate |
| M6 | the F4 level itself (linear trend; descriptive) | − | #1469's highest links sit at mid-low F4 and the lowest at F4 = 7.5 |

## Tests and statistics

- **Meta-regression (primary).** For each moderator separately: weighted least squares of z_u on the moderator, centred and
  divided by its across-unit standard deviation in the observed pooled units (a fixed scale), weights w_u. The slope b is the change
  in z (≈ ρ at these sizes) per one across-unit SD of the moderator. 95% interval from 2,000 **stratified bootstrap** resamples
  (forms resampled with replacement within each unit, numpy `default_rng(11)`, percentile interval), recomputing the moderator,
  ρ_u and the slope in each resample; a unit with constant F6 in a resample is dropped for that resample. The old-only slope and
  the fresh-only slope are computed from the same resamples.
- **Call rule per moderator.** `SUPPORTED` if the pooled interval excludes 0 with the predicted sign **and** the old-only and the
  fresh-only slopes both have the predicted sign (point estimates); `SPLIT` if the pooled interval excludes 0 with the predicted
  sign but one sample's slope has the opposite sign; `OPPOSITE` if the pooled interval excludes 0 with the other sign;
  `NOT_SUPPORTED` if the interval includes 0. No joint model is fitted (about 25 units are too few for several terms).
- **Heterogeneity.** Cochran Q on z_u with weights w_u (as #1469) over all pooled units, and within OLD and within FRESH;
  I² = max(0, (Q − df)/Q); DerSimonian–Laird τ². Plus a **permutation check**: Φ is shuffled within each unit 2,000 times
  (numpy `default_rng(11)`), and the across-unit SD of ρ_u is compared with its shuffled distribution
  (p = (1 + #{shuffled ≥ observed}) / 2001). Note that the shuffled null has ρ = 0 in every unit, while the real pooled link is
  about +0.05–0.09, so this check is slightly generous to calling heterogeneity; it is a second look, not the main one.
- **Sample difference.** Weighted mean of z_u in FRESH minus in OLD, with the same stratified bootstrap.
- **Secondary (seed-level units).** Units = (seed, F4 level) with ≥ 30 triadic forms of that seed (seeds 71, 89, 107 apart; no
  common-set restriction). Same meta-regression, same bootstrap (new `default_rng(11)`), reported with the number of units. It
  checks whether the pooled-level result survives finer units.

## Controls (must pass, else the run stops)

- Gate: memoryless triadic Φ = 2.000000, sticky dyadic Φ = 0.000000. PyPhi spot recompute of the first triadic row of each of the
  seed-71, seed-89 and seed-107 streams.
- Counts: seed 71 has 877, seed 89 has 2,110, seed 107 has 1,800 triadic forms; attractor count and basin entropy recomputed from the
  spec equal the CSV for all 4,787; attractor count − cycles = fixed points.
- **#1469 controls (OLD):** common set 2,629 forms; 13 units with the #1469 sizes and ρ_u (3 dp: F4 = 4.75 n 31 −0.018; 5.00 n 108
  +0.147; 5.25 n 204 −0.064; 5.50 n 260 +0.181; 5.75 n 344 +0.055; 6.00 n 364 +0.130; 6.25 n 347 +0.132; 6.50 n 313 −0.003; 6.75 n 266
  +0.098; 7.00 n 191 +0.037; 7.25 n 82 +0.039; 7.50 n 73 −0.076; 7.75 n 46 +0.004); none +0.0406, F4-alone +0.0877; Cochran Q = 13.5235,
  df 12, p = 0.3322.
- **#1471 controls (FRESH):** common set 1,566 forms; 12 units; none +0.0701, F4-alone +0.0722.

## Predictions (my honest expectation: the spread is mostly sampling noise)

#1469's own Cochran Q was 13.5 on 12 df (p 0.33), so the spread was already within chance for the old sample. I expect that to hold
when the fresh levels are added, and no single explanation to survive the interval and the two-sample check. The one I give the best
chance (about one in three) is M5, because of how correlations behave when one variable has little spread.

| test | predicted outcome |
|---|---|
| Q over all pooled units | p ≥ 0.05 (noise-compatible), I² under 25% |
| permutation SD check | p ≥ 0.05 |
| M1, M2, M3, M4 | NOT_SUPPORTED each |
| M5 | NOT_SUPPORTED (slope +, interval touching 0) |
| M6 | NOT_SUPPORTED |
| fresh − old weighted mean z | interval includes 0 |
| seed-level units | no moderator with an interval excluding 0 in its predicted direction |

## Hypotheses (each counted true or false against the call rules)

- **H1.** Q over all pooled units has p ≥ 0.05.
- **H2.** The permutation check has p ≥ 0.05.
- **H3.** M1 (SD of Φ) is `SUPPORTED`.
- **H4.** M2 (cycle share) is `SUPPORTED`.
- **H5.** M3 (F9 share) is `SUPPORTED`.
- **H6.** M4 (third-largest node sensitivity) is `SUPPORTED`.
- **H7.** M5 (SD of F6) is `SUPPORTED`.
- **H8.** M6 (F4 level) is `SUPPORTED`.
- **H9.** The fresh − old weighted mean of z has a 95% interval that includes 0.
- **H10.** In the seed-level units, no moderator has an interval that excludes 0 in its predicted direction.
- **H11.** Fewer than two of M1–M5 are `SUPPORTED`.

My prediction: H1, H2, H9, H10, H11 true; H3–H8 false.
