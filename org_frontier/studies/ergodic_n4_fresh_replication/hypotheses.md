# ergodic_n4_fresh_replication — pre-registered hypotheses

Written and committed before any script for this study exists.

## Why

Rounds 7–13 (#1461–#1470) all re-sliced the same 2,987 triadic forms from the seed-71 and seed-89 streams, and #1458 showed
that a decisive call from #1453 did not survive a new seed. This study draws a **fresh** stream with a new seed and tests
seven headline findings out of sample, with the same definitions, cell rules and bootstrap as the originals.

## Fresh sample (fixed here)

- **Generator, family, pipeline:** identical to the streams of #1453/#1458 used in #1461–#1470:
  `random.Random(SEED)`, each form = four 3-input truth tables drawn as `randrange(256)`; node j reads the other three
  nodes in index order; Φ = `classify_rules(...).max_phi` (exact IIT 4.0, PyPhi pinned at b78d0e342, run with
  `/workspace/obgs-venv/bin/python`; `graphillion` is an import stub in that venv, disclosed); attractors and basin entropy
  from `find_attractors(next_map(...))` over all 16 states. Triadic = Φ > 1e-6.
- **Seed: 107** (not used by any study in `org_frontier`; the four-node streams used 23, 37, 53, 71, 89).
- **Exclusions:** any spec already in the seed-23/37/53/71/89 files, and duplicates within the stream, are skipped.
- **Target n: 1,800 triadic forms.** Scoring runs in chunks with `--jobs 2` and stops at the draw that brings the triadic
  count to 1,800; every scored form (triadic or dyadic) up to that draw is kept in `results/seed107_stream.csv`
  (columns idx, spec, phi, n_attractors, basin_entropy). Timing: a timing-only batch of 80 forms (seed 424242, not used
  for anything else) took 53.5 s at --jobs 2 (0.67 s per form; 71 of 80 triadic), so 1,800 triadic forms should take about
  2,030 draws, roughly 23 minutes. **Guard:** if scoring passes 45 minutes, it stops at the last completed chunk and the
  analysis uses whatever was scored, disclosed.

## Definitions (unchanged from the originals)

F6 fixed points, C1 cycles (attractors of length ≥ 2), K attractor count, from the spec (#1463/#1464). F4 net sensitivity and
F9 negative mutual pairs as in #1461–#1470. ρ = Spearman.

## Tests and statistics (each on the fresh triadic forms only)

- **(a)** ρ(Φ, C1). Original #1464: +0.1556 [+0.1214, +0.1902].
- **(b)** ρ(Φ, F6). Original #1463: +0.0282 [−0.0080, +0.0627].
- **(c)** Raw ρ(Φ, K) minus the Spearman partial ρ(Φ, K | C1) (partial from the 3×3 Spearman matrix, as in #1464).
  Original: +0.1486 → +0.0913.
- **(d)** D = |ρ(F4, C1)| − ρ(Φ, C1). Original #1464: |ρ(F4, C1)| 0.2197 vs 0.1556 (reported there as Φ − |ρ| = −0.0641
  [−0.0980, −0.0297]).
- For (a)–(d): 2,000 simple bootstrap resamples of the forms (numpy seed 11), percentile 95% intervals; differences paired.
- **(e)** #1469's rule on the fresh forms: common set = forms in (F4, F9) cells with ≥ 30 fresh forms; F4-only strata = F4 levels
  with ≥ 30 forms of that set; pooled within-stratum ρ(Φ, F6) on within-stratum centred ranks; statistic = F4-alone − none
  (paired; 2,000 simple bootstrap resamples of the common set, seed 11, original strata labels). Original: +0.0877 vs +0.0406,
  paired +0.0471 [+0.0209, +0.0745].
- **(f)** Same set and method with F9-only strata (F9 values with ≥ 30 forms): statistic = F9-alone − none. Original:
  +0.0037 vs +0.0406, paired −0.0368 [−0.0562, −0.0177].
- **(g)** #1466's rule: F4 levels with ≥ 100 fresh forms; pooled within-F4-stratum ρ(Φ, C1); 2,000 stratified bootstrap
  resamples within strata (seed 11); survival ratio = pooled / unstratified ρ on the same forms. Original: +0.0380
  [−0.0022, +0.0810], ratio 0.344, `ABSORBED`.
- **Supplement (descriptive):** a combined view of the old 2,987 plus fresh forms is **not** made; the fresh sample stands alone.

## Replication call rules (fixed here)

- **(a), (c), (d), (e)** (claims of a positive quantity): `REPLICATES` if the 95% lower bound > 0; `FAILS` if the point
  estimate ≤ 0; otherwise `UNRESOLVED`.
- **(b)** (claim of ≈ 0): `REPLICATES` if |point| < 0.05 and the interval lies inside (−0.10, +0.10); `FAILS` if the interval
  lies entirely outside [−0.05, +0.05] (lower bound > 0.05 or upper bound < −0.05); otherwise `UNRESOLVED`.
- **(f)** (claim that F9 does not raise it): `REPLICATES` if the point ≤ 0 and the upper bound < +0.02; `FAILS` if the lower
  bound > 0; otherwise `UNRESOLVED`.
- **(g)** (claim of absorption): `REPLICATES` if the interval includes 0 or lies below it; `FAILS` if the lower bound > 0 and the
  survival ratio ≥ 0.5; `UNRESOLVED` if the lower bound > 0 and the ratio < 0.5.

## Controls (must pass, else the run stops)

- Gate: memoryless triadic Φ = 2.000000, sticky dyadic Φ = 0.000000. Spot recompute (PyPhi) of the first triadic and first
  dyadic fresh row, and of the first row of the seed-89 stream.
- Generator identity: `random.Random(89)` reproduces the first 5 specs of the seed-89 stream.
- Fresh stream: no spec overlaps seeds 23/37/53/71/89; no duplicates; triadic count as reported; attractor count and basin
  entropy recomputed from the spec equal the CSV; attractor count − cycles = fixed points.
- Same code on the **old** 2,987 forms reproduces the original points (4 dp): (a) +0.1556; (b) +0.0282; (c) raw +0.1486,
  partial +0.0913; (d) |ρ(F4, C1)| 0.2197; (e) common set 2,629, none +0.0406, F4-alone +0.0877; (f) F9-alone +0.0037;
  (g) pooled +0.0380, unstratified +0.1106.

## Predictions

| test | predicted fresh point | predicted 95% interval | predicted call |
|---|---|---|---|
| (a) ρ(Φ, C1) | +0.14 | [+0.10, +0.19] | REPLICATES |
| (b) ρ(Φ, F6) | +0.02 | [−0.03, +0.07] | REPLICATES |
| (c) raw − partial | +0.05 | [+0.03, +0.08] | REPLICATES |
| (d) D | +0.06 | [+0.02, +0.10] | REPLICATES |
| (e) F4-alone − none | +0.03 | [−0.01, +0.07] | UNRESOLVED (the effect was found after much slicing, so I expect it to shrink) |
| (f) F9-alone − none | −0.02 | [−0.05, +0.01] | REPLICATES |
| (g) pooled within-F4 ρ(Φ, C1) | +0.04 | [−0.01, +0.09] | REPLICATES |

## Hypotheses

- **H1–H7.** Tests (a)–(g) each come out `REPLICATES`. (Prediction: all but H5 / test (e), which I expect to be `UNRESOLVED`.)
