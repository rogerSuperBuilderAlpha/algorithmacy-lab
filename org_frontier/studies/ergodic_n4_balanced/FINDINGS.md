# ergodic_n4_balanced — findings

**Verdict (fresh balanced set, 100 dyadic + 100 triadic, seed 71):** `N4_LINK_CONFIRMED`; basin entropy
`SPLIT_ONLY_N4 (MARGIN_UNRESOLVED)`; attractor count `SPLIT_ONLY_N4 (MARGIN_UNRESOLVED)`.
**Pooled balanced set (201 + 201):** both measures `SPLIT_ONLY_N4 (DECISIVE)`.

Hypotheses and the exact sampling rule: [`hypotheses.md`](hypotheses.md), commit `0d4d42b5`, pushed before
any code. Script: `study.py` (commit `e19798cf`). Resolves the `MARGIN_UNRESOLVED` call of #1450.

## Run

- Environment: PyPhi `1.2.1.dev1470+gb78d0e342` (pinned b78d0e342). **Disclosure:** `graphillion` is a
  lightweight import stub in this venv (as in earlier runs); no code path used here calls it.
- `study.py --compute --jobs 2`: scored the seed-71 stream in order until the 100th dyadic form —
  977 forms (stream indices 0–976), 877 triadic / 100 dyadic, 0 duplicate draws skipped, 670.01 s.
  Output: `results/seed71_stream.csv`, log `results/compute_output.txt`.
- `study.py --quick` (~8.6 s): log `results/analyze_output.txt`.

## Controls (all PASS)

- Gate: memoryless triadic Φ = 2.000000; sticky dyadic Φ = 0.000000.
- Spot recompute: 5/5 rows match (seed 23 row 0, seed 37 row 100, seed 53 row 200, first seed-71 dyadic,
  first seed-71 triadic).
- #1450 pooled 1,200 reproduced: 1,099 triadic / 101 dyadic; ρ(Φ, entropy) 0.1593; ρ(Φ, count) 0.2163;
  triadic-only ρ(Φ, entropy) 0.1235; ρ(indicator, entropy) 0.1155.
- Stream integrity (ordered, no overlap with the 1,200, ends on the 100th dyadic) and sampling check
  (fresh 100 + 100, pooled 201 + 201, no duplicates).

## Results

D = ρ(indicator, M) − 0.80 × ρ(Φ, M). Interval = 95% stratified bootstrap (2,000 resamples within each
group, numpy seed 11). p = one-sided permutation p (2,000 permutations, numpy seed 7).

| Set | Measure | ρ(Φ, M) | p | ρ(indicator, M) | D | 95% interval | triadic-only ρ(Φ, M) | p |
|---|---|---|---|---|---|---|---|---|
| fresh 200 | basin entropy | 0.2190 | 0.0020 | 0.1996 | +0.0244 | [−0.0316, +0.0782] | 0.1304 | 0.0965 |
| fresh 200 | attractor count | 0.3138 | 0.0005 | 0.3007 | +0.0497 | [−0.0068, +0.1022] | 0.1334 | 0.0815 |
| pooled 402 | basin entropy | 0.2042 | 0.0005 | 0.2093 | +0.0459 | [+0.0081, +0.0832] | 0.0397 | 0.2984 |
| pooled 402 | attractor count | 0.2844 | 0.0005 | 0.2853 | +0.0578 | [+0.0214, +0.0945] | 0.0849 | 0.1159 |

Descriptive only (full seed-71 stream, 977 forms, unbalanced): ρ(Φ, entropy) 0.1438, ρ(Φ, count) 0.1941,
ρ(indicator, entropy) 0.1054.

## Hypothesis verdicts

| | Hypothesis | Result | Verdict |
|---|---|---|---|
| H1 | fresh ρ(Φ, entropy) ≥ 0.20, p < 0.05 | 0.2190, p 0.0020 | SUPPORTED |
| H2 | fresh ρ(Φ, count) ≥ 0.20, p < 0.05 | 0.3138, p 0.0005 | SUPPORTED |
| H3 | D_entropy ≥ 0 | +0.0244 | SUPPORTED |
| H4 | D_count ≥ 0 | +0.0497 | SUPPORTED |
| H5 | entropy interval excludes 0 | [−0.0316, +0.0782] | REFUTED |
| H6 | count interval excludes 0 | [−0.0068, +0.1022] | REFUTED |
| H7 | triadic-only ρ(Φ, entropy) ≥ 0.20, p < 0.05 | 0.1304, p 0.0965 | REFUTED |
| H8 | triadic-only ρ(Φ, count) ≥ 0.20, p < 0.05 | 0.1334, p 0.0815 | REFUTED |
| H9 | pooled 402 gives same carrier calls | SPLIT_ONLY_N4 on both | SUPPORTED |

Prediction: 8/9 correct (wrong on H5; we predicted the entropy interval would exclude 0).

## What this means

1. **Balancing flips #1450's call back.** With equal groups, the yes/no split carries at least 80% of Φ's
   link on both measures: D is positive in the fresh set (+0.0244 entropy, +0.0497 count) and in the
   pooled set (+0.0459, +0.0578). In #1450's random sample D was −0.0119; the negative sign there came
   from the 1-in-12 class imbalance, not from a ladder.
2. **Decisive only at 402 forms.** The fresh 200-form intervals still touch 0 (count barely: −0.0068).
   The pooled 402-form intervals exclude 0 on both measures. The pooled set reuses the 101 dyadic forms
   of #1450, so it is not fully independent of earlier samples; the fresh set is.
3. **No ladder inside the triadic group.** Among triadic forms, Φ's rank barely tracks either measure
   (fresh 0.13, p ≈ 0.08–0.10; pooled 0.04 and 0.08, not significant). What matters is whether a form
   is triadic, not how large its Φ is.
4. **Count is the stronger link.** Attractor count beats basin entropy on every row, as in #1432–#1450.
5. Balanced-set correlations are not population estimates for random four-node forms; they answer only
   which variable carries the link once both groups are equally represented.

## Reproduce

```
python org_frontier/studies/ergodic_n4_balanced/study.py --quick
python org_frontier/studies/ergodic_n4_balanced/study.py --compute --jobs 2   # ~11 min
```
