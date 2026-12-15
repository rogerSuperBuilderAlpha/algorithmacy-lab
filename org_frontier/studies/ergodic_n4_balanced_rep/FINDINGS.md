# ergodic_n4_balanced_rep — findings

**Verdict (independent replication set, 200 dyadic + 200 triadic, seed 89):** `N4_LINK_PARTIAL`; basin entropy
`SPLIT_ONLY_N4 (MARGIN_UNRESOLVED)`; attractor count `SPLIT_ONLY_N4 (MARGIN_UNRESOLVED)`.
**#1453's pooled `SPLIT_ONLY_N4 (DECISIVE)` call does not replicate on independent data.** The sign of D
holds (positive on both measures), but the intervals include 0.

Hypotheses and sampling rule: [`hypotheses.md`](hypotheses.md), commit `ae546e45`, pushed before any code.
Script: `study.py` (commit `73c0d24c`).

## Run

- Environment: PyPhi `1.2.1.dev1470+gb78d0e342` (pinned b78d0e342). **Disclosure:** `graphillion` is a
  lightweight import stub in this venv (as in earlier runs); no code path used here calls it.
- `--compute --jobs 2`: seed-89 stream scored in order to the 200th dyadic form: 2,310 forms (indices
  0–2309), 2,110 triadic / 200 dyadic, 0 draws skipped (no overlap with seeds 23/37/53/71), 1,499.61 s.
- `--quick`: log in `results/analyze_output.txt`.

## Controls (all PASS)

- Gate: memoryless triadic Φ = 2.000000; sticky dyadic Φ = 0.000000.
- Spot recompute 4/4 (first seed-89 dyadic and triadic; seed-71 row 0 and first seed-71 dyadic).
- #1453 fresh 200 reproduced exactly from `seed71_stream.csv` (entropy 0.2190 / 0.1996 / D +0.0244 /
  [−0.0316, +0.0782]; count 0.3138 / 0.3007 / D +0.0497 / [−0.0068, +0.1022]).
- Independence: no seed-89 spec in seeds 23/37/53/71; replication set exactly 200 + 200, no duplicates.

## Results

D = ρ(indicator, M) − 0.80 × ρ(Φ, M); 95% stratified bootstrap (2,000 resamples within group, numpy seed 11);
one-sided permutation p (2,000, numpy seed 7).

| Set | Measure | ρ(Φ, M) | p | ρ(indicator, M) | D | 95% interval | triadic-only ρ(Φ, M) | p |
|---|---|---|---|---|---|---|---|---|
| **rep 400 (seed 89)** | entropy | 0.1878 | 0.0005 | 0.1618 | +0.0115 | [−0.0284, +0.0490] | 0.1395 | 0.0220 |
| **rep 400 (seed 89)** | count | 0.2412 | 0.0005 | 0.2051 | +0.0121 | [−0.0267, +0.0528] | 0.1922 | 0.0030 |

### Descriptive only (no hypotheses; clearly not the tested set)

| Set | Measure | ρ(Φ, M) | ρ(indicator, M) | D | 95% interval | triadic-only ρ (p) |
|---|---|---|---|---|---|---|
| fresh-71 (#1453, 100 + 100) | entropy | 0.2190 | 0.1996 | +0.0244 | [−0.0316, +0.0782] | 0.1304 (0.0965) |
| fresh-71 (#1453, 100 + 100) | count | 0.3138 | 0.3007 | +0.0497 | [−0.0068, +0.1022] | 0.1334 (0.0815) |
| fresh-89 (this study, 200 + 200) | entropy | 0.1878 | 0.1618 | +0.0115 | [−0.0284, +0.0490] | 0.1395 (0.0220) |
| fresh-89 (this study, 200 + 200) | count | 0.2412 | 0.2051 | +0.0121 | [−0.0267, +0.0528] | 0.1922 (0.0030) |
| combined independent fresh 600 (300 + 300) | entropy | 0.1987 | 0.1751 | +0.0162 | [−0.0151, +0.0499] | 0.1359 (0.0080) |
| combined independent fresh 600 (300 + 300) | count | 0.2643 | 0.2357 | +0.0242 | [−0.0065, +0.0545] | 0.1726 (0.0020) |

Combined fresh 600 calls (descriptive): entropy `SPLIT_ONLY_N4 (MARGIN_UNRESOLVED)`; count
`SPLIT_ONLY_N4 (MARGIN_UNRESOLVED)`.

## Hypothesis verdicts

| | Hypothesis | Result | Verdict |
|---|---|---|---|
| H1 | ρ(Φ, entropy) ≥ 0.20, p < 0.05 | 0.1878, p 0.0005 | REFUTED |
| H2 | ρ(Φ, count) ≥ 0.20, p < 0.05 | 0.2412, p 0.0005 | SUPPORTED |
| H3 | D_entropy ≥ 0 | +0.0115 | SUPPORTED |
| H4 | D_count ≥ 0 | +0.0121 | SUPPORTED |
| H5 | entropy interval excludes 0 | [−0.0284, +0.0490] | REFUTED |
| H6 | count interval excludes 0 | [−0.0267, +0.0528] | REFUTED |
| H7 | triadic-only ρ(Φ, entropy) ≥ 0.20, p < 0.05 | 0.1395, p 0.0220 | REFUTED |
| H8 | triadic-only ρ(Φ, count) ≥ 0.20, p < 0.05 | 0.1922, p 0.0030 | REFUTED |
| H9 | both measures `SPLIT_ONLY_N4 (DECISIVE)` | both MARGIN_UNRESOLVED | REFUTED |

Prediction: 7/9 correct (wrong on H1 and H6).

## What this means

1. **#1453's decisive call was helped by pooling.** On fully independent data, twice the fresh size of
   #1453, D stays positive on both measures but shrinks (+0.0115, +0.0121) and both intervals include 0.
   Even all 600 independent balanced forms leave both intervals touching 0 (count lower end −0.0065).
2. **A small ladder inside the triadic group appears.** Among seed-89 triadic forms, Φ's rank tracks
   attractor count (0.1922, p 0.0030) and basin entropy (0.1395, p 0.0220): significant, but below the
   0.20 bar. In #1453 these were not significant. So "only the yes/no matters" is not quite right either.
3. **Best current reading:** the yes/no split carries most of the link (about 85–90% of Φ's ρ here), Φ adds
   a little beyond it, and the 0.80 bar sits inside the uncertainty. The four-node data cannot cleanly
   choose between split-only and weak ladder at this bar.
4. Attractor count remains the stronger link on every set.

## Reproduce

```
python org_frontier/studies/ergodic_n4_balanced_rep/study.py --quick
python org_frontier/studies/ergodic_n4_balanced_rep/study.py --compute --jobs 2   # ~25 min
```
