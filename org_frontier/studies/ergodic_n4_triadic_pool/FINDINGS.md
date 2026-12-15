# ergodic_n4_triadic_pool — findings

**Verdict:** within the triadic group, Φ's link to both measures is real but weak and now pinned:
`WEAK_LADDER_N4_PINNED` on basin entropy and on attractor count. The split's share of Φ's link is about
88–89% on both measures, with intervals that straddle both the 0.80 bar and 1.0: `BAR_UNRESOLVED` for both.
All 10 pre-registered hypotheses supported.

Hypotheses with predicted values and intervals: [`hypotheses.md`](hypotheses.md), commit `4dbd1032`, pushed
before any code. Script: `study.py` (commit `0117f4ad`). Follows #1458.

## Run

- No new PyPhi scoring. Inputs: `results/seed71_stream.csv` (977 forms) and `results/seed89_stream.csv`
  (2,310 forms), copied unchanged from #1453 / #1458.
- Environment: PyPhi `1.2.1.dev1470+gb78d0e342` (pinned b78d0e342; used for the gate and 4 spot recomputes).
  **Disclosure:** `graphillion` is a lightweight import stub in this venv (as in earlier runs); no code path
  used here calls it.
- `study.py --quick` runs everything in about 14 s; log in `results/analyze_output.txt`.

## Controls (all PASS)

- Gate: memoryless triadic Φ = 2.000000; sticky dyadic Φ = 0.000000.
- Spot recompute 4/4 (first triadic and first dyadic row of each stream).
- Counts: seed 71 877 triadic / 100 dyadic; seed 89 2,110 / 200; pooled triadic 2,987; no duplicate specs.
- #1458 reproduced exactly: fresh-600 (ρ(Φ) 0.1987 / 0.2643; ρ(indicator) 0.1751 / 0.2357; D +0.0162
  [−0.0151, +0.0499] and +0.0242 [−0.0065, +0.0545]) and seed-89 first-200-triadic ρ(Φ, entropy) 0.1395
  (p 0.0220), ρ(Φ, count) 0.1922 (p 0.0030).

## (a) Within-triadic ρ(Φ, M)

95% intervals: 2,000 bootstrap resamples of the forms (numpy seed 11); p: one-sided permutation (2,000).

| Triadic set | n | ρ(Φ, entropy) | 95% interval | ρ(Φ, count) | 95% interval | count − entropy (paired) |
|---|---|---|---|---|---|---|
| **pooled seed 71 + 89** | **2,987** | **0.1017** (p 0.0005) | **[+0.0644, +0.1369]** | **0.1486** (p 0.0005) | **[+0.1125, +0.1836]** | **+0.0469 [+0.0347, +0.0603]** |
| seed 71 only | 877 | 0.1093 (p 0.0005) | [+0.0392, +0.1759] | 0.1420 (p 0.0005) | [+0.0756, +0.2094] | +0.0327 [+0.0088, +0.0579] |
| seed 89 only | 2,110 | 0.0983 (p 0.0005) | [+0.0568, +0.1424] | 0.1511 (p 0.0005) | [+0.1100, +0.1948] | +0.0528 [+0.0378, +0.0680] |
| descriptive: pooled minus the 300 balanced triadic | 2,687 | 0.0974 | [+0.0605, +0.1356] | 0.1454 | [+0.1095, +0.1816] | +0.0480 [+0.0349, +0.0614] |

Seed 89's first 200 triadic forms (the #1458 control) gave 0.1395 and 0.1922 with intervals
[−0.0027, +0.2803] and [+0.0515, +0.3318]. The pooled estimates are lower and about four times tighter:
those 200 forms overstated the effect.

## (b) The split's share

R_M = ρ(indicator, M) / ρ(Φ, M) on the fresh balanced 300 dyadic + 300 triadic set (seed 71 first
100 + 100, seed 89 first 200 + 200). 95% interval: 2,000 stratified bootstrap resamples (numpy seed 11).

| Measure | ρ(Φ, M) | ρ(indicator, M) | share R | 95% interval | D = ρ(ind) − 0.80 ρ(Φ) | D 95% interval |
|---|---|---|---|---|---|---|
| basin entropy | 0.1987 | 0.1751 | **0.8815** | **[0.7126, 1.0404]** | +0.0162 | [−0.0151, +0.0499] |
| attractor count | 0.2643 | 0.2357 | **0.8916** | **[0.7715, 1.0101]** | +0.0242 | [−0.0065, +0.0545] |

## Hypothesis verdicts

| | Hypothesis | Result | Verdict |
|---|---|---|---|
| H1 | pooled ρ(Φ, entropy) in [0.10, 0.17], lower bound > 0 | 0.1017, lower +0.0644 | SUPPORTED (0.1017 is just inside the range) |
| H2 | pooled ρ(Φ, count) in [0.14, 0.22], lower bound > 0 | 0.1486, lower +0.1125 | SUPPORTED |
| H3 | both interval widths ≤ 0.08 | 0.0724, 0.0711 | SUPPORTED |
| H4 | both upper bounds < 0.20 | +0.1369, +0.1836 | SUPPORTED |
| H5 | count − entropy > 0, interval excludes 0 | +0.0469 [+0.0347, +0.0603] | SUPPORTED |
| H6 | all four per-stream intervals exclude 0 | lowest lower bound +0.0392 | SUPPORTED |
| H7 | share R_entropy in [0.80, 0.95] | 0.8815 | SUPPORTED |
| H8 | share R_count in [0.80, 0.95] | 0.8916 | SUPPORTED |
| H9 | neither share interval lower bound ≥ 0.80 | 0.7126, 0.7715 | SUPPORTED |
| H10 | both share intervals include 1.0 | [0.7126, 1.0404], [0.7715, 1.0101] | SUPPORTED |

Prediction: 10/10 correct. Predicted point values were 0.13 / 0.17 for the within-triadic ρ (actual 0.1017 /
0.1486: lower than predicted, within the pre-registered ranges) and 0.88 / 0.89 for the shares (actual
0.8815 / 0.8916). The shares were extrapolated from numbers already seen in #1458 (see `hypotheses.md`).

## What this means

1. **Φ adds a small, real amount inside the triadic group.** About 0.10 for basin entropy and 0.15 for
   attractor count, both clearly above 0 and clearly below 0.20. It is a weak ladder, not a full one.
2. **Count is the stronger link.** Count beats entropy by about 0.047 inside the triadic group, with an
   interval that excludes 0, and in each stream separately.
3. **The split carries about 88–89% of Φ's link** on the balanced set. The interval runs from about 0.71–0.77
   to about 1.01–1.04, so it cannot say whether the split clears 80% and cannot rule out that it carries
   all of it. 300 + 300 balanced forms are not enough to pin that ratio; the triadic pool is.
4. Part (a) and part (b) overlap (the 300 balanced triadic forms are in the pool), and the share set
   reuses forms already seen in #1458.

## Reproduce

```
python org_frontier/studies/ergodic_n4_triadic_pool/study.py --quick
```
