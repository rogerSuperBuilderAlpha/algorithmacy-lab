# ergodic_n4_seed2 — findings

**Verdict: N4_LINK_PARTIAL / SPLIT_ONLY_N4.** A second independent sample of 400 four-node forms
(seed 37), pooled with #1432's 400 (seed 23), settles the three borderline numbers from #1432.
Pooled over 800 forms, Φ tracks the **number** of attractors (Spearman ρ = 0.2175, permutation
p = 0.0005, above the 0.20 bar) but not the **basin entropy** (ρ = 0.1717, p = 0.0005, below the bar).
Among triadic forms only, the entropy link is 0.1237 (p = 0.0010): small, and below the bar. The yes/no
fact of being triadic carries almost all of it (ρ = 0.1400 against 0.80 × 0.1717 = 0.1373).

The written prediction was right on H1 to H5 and wrong on the carrier: it said `WEAK_LADDER_N4`;
the split-only test (H7) held, by 0.0027.

Hypotheses committed alone in `7bff8687` before `study.py` existed (script `2126452a`).
Computation (exact PyPhi, IIT 4.0): 400 new forms in 2663.01 s with 2 workers. Gate passed
(memoryless triadic Φ = 2; sticky dyadic Φ = 0).

## Results

| sample | forms | triadic | dyadic | ρ(Φ, entropy) | ρ(Φ, count) | triadic-only ρ(Φ, entropy) | ρ(triadic yes/no, entropy) |
|---|---:|---:|---:|---:|---:|---:|---:|
| seed 37 (new) | 400 | 364 | 36 | 0.1442 (p 0.0035) | 0.2113 (p 0.0005) | 0.0665 (p 0.1044) | 0.1782 |
| pooled (seeds 23 + 37) | 800 | 730 | 70 | 0.1717 (p 0.0005) | 0.2175 (p 0.0005) | 0.1237 (p 0.0010) | 0.1400 |

For reference, #1432 (seed 23 alone) had ρ(Φ, entropy) 0.2032, ρ(Φ, count) 0.2258 and triadic-only
ρ(Φ, entropy) 0.1854. A permutation p of 0.0005 is the smallest this test can give (1 in 2,001).

## Hypotheses

| hypothesis | result |
|---|---|
| H1 seed 37: ρ(Φ, entropy) ≥ 0.20, p < 0.05 | **REFUTED** (0.1442) |
| H2 seed 37: ρ(Φ, count) ≥ 0.20, p < 0.05 | **SUPPORTED** (0.2113, p 0.0005) |
| H3 seed 37, triadic only: ρ(Φ, entropy) ≥ 0.20, p < 0.05 | **REFUTED** (0.0665, p 0.1044) |
| H4 pooled: ρ(Φ, entropy) ≥ 0.20, p < 0.05 | **REFUTED** (0.1717) |
| H5 pooled: ρ(Φ, count) ≥ 0.20, p < 0.05 | **SUPPORTED** (0.2175, p 0.0005) |
| H6 pooled, triadic only: ρ(Φ, entropy) ≥ 0.20, p < 0.05 | **REFUTED** (0.1237, p 0.0010) |
| H7 pooled: ρ(triadic yes/no, entropy) ≥ 0.80 × ρ(Φ, entropy) | **SUPPORTED** (0.1400 vs 0.1373) |

## Reading

The count link is stable across both samples (0.2258 and 0.2113; pooled 0.2175). The entropy link is
not: #1432's 0.2032 was the high end of a spread, and the new sample gives 0.1442. Pooled, it sits
below the bar. So at four nodes, "more integrated forms have more ways to settle" holds for the number
of attractors and is weaker for how evenly the starting states divide among them.

Whether the size of Φ matters beyond having it: the triadic-only entropy link is positive and
significant pooled (0.1237, p 0.0010) but below the bar, and it was 0.0665 (p 0.1044) in the new sample
alone. The yes/no indicator clears the 80% test only barely (0.1400 vs 0.1373), so "split only" is the
reading with the thinnest margin in this study; it could flip with a third sample.

## Limits

Four nodes; one family (every node reads the other three, no self-input); two samples of 400 forms
from two seeds. Entropy is over the 16-state synchronous map. The 0.20 bar and the 0.80 split-only
ratio were fixed in advance and are not tuned. No organization is measured.

## Reproduce

```
python org_frontier/studies/ergodic_n4_seed2/study.py --compute --jobs 2   # ~45 min on a loaded box; writes results/forms.csv
python org_frontier/studies/ergodic_n4_seed2/study.py --ci                 # gate, recompute 6 rows (4 seed 37, 2 seed 23), score
```

Outputs: `results/compute_output.txt` (compute run), `results/analyze_output.txt` (`--ci` run).
`results/seed23_forms.csv` is #1432's `forms.csv`, copied unchanged.
