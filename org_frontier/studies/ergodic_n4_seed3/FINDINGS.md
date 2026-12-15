# ergodic_n4_seed3 — findings

**Verdict: N4_LINK_PARTIAL / WEAK_LADDER_N4 (MARGIN_UNRESOLVED).** A third independent sample of
400 four-node forms (seed 53), pooled with seeds 23 (#1432) and 37 (#1442) for 1,200 forms, keeps the
link between Φ and the **number** of attractors (pooled Spearman ρ = 0.2163, permutation p = 0.0005,
above the 0.20 bar) and keeps the **basin entropy** link below the bar (ρ = 0.1593, p = 0.0005). The
split-only reading from #1442 does not survive: pooled, the yes/no triadic indicator gives
ρ = 0.1155 against 0.80 × 0.1593 = 0.1274 (H7 refuted, margin −0.0119). The bootstrap 95% interval for
that margin is [−0.0687, +0.0384]. It contains 0, so 1,200 forms cannot tell split-only from a weak
ladder at the 0.80 ratio (H8 refuted).

The written prediction was right on eight of nine hypotheses. It was wrong on H7: it said H7 would
hold narrowly; it failed narrowly. The predicted verdict was `N4_LINK_PARTIAL / SPLIT_ONLY_N4
(MARGIN_UNRESOLVED)`; the carrier came out `WEAK_LADDER_N4` instead. Because H8 failed, that carrier call
is itself unresolved.

Hypotheses committed alone in `ba2e01d0` before `study.py` existed (script and seed-23/37 inputs in
`8161199f`). Computation (exact PyPhi, IIT 4.0): 400 new forms in 262.15 s with 2 workers. Gate passed
(memoryless triadic Φ = 2; sticky dyadic Φ = 0). `--quick` recomputed one row from each seed from
scratch: 3/3 match. Controls (seed 23 alone, seed 37 alone, pooled 800) reproduced #1432 and #1442
exactly: PASS. No spec appears in more than one sample (0 duplicates dropped).

Environment: PyPhi `1.2.1.dev1470+gb78d0e342` (pinned `b78d0e342`). On this box `graphillion` was a
lightweight import stub rather than the compiled package, as in earlier runs; the IIT 4.0 path used
here does not call it, and the gate, the three spot recomputes and every control matched exactly.

## Results

| sample | forms | triadic | dyadic | ρ(Φ, entropy) | ρ(Φ, count) | triadic-only ρ(Φ, entropy) | ρ(triadic yes/no, entropy) |
|---|---:|---:|---:|---:|---:|---:|---:|
| seed 23 (#1432) | 400 | 366 | 34 | 0.2032 (p 0.0005) | 0.2258 (p 0.0005) | 0.1854 (p 0.0005) | 0.1016 |
| seed 37 (#1442) | 400 | 364 | 36 | 0.1442 (p 0.0035) | 0.2113 (p 0.0005) | 0.0665 (p 0.1044) | 0.1782 |
| **seed 53 (new)** | 400 | 369 | 31 | 0.1367 (p 0.0030) | 0.2167 (p 0.0005) | 0.1259 (p 0.0105) | 0.0633 |
| pooled 23 + 37 (#1442) | 800 | 730 | 70 | 0.1717 (p 0.0005) | 0.2175 (p 0.0005) | 0.1237 (p 0.0010) | 0.1400 |
| **pooled 23 + 37 + 53** | 1,200 | 1,099 | 101 | 0.1593 (p 0.0005) | 0.2163 (p 0.0005) | 0.1235 (p 0.0005) | 0.1155 |

Split-only margin D = ρ(yes/no, entropy) − 0.80 × ρ(Φ, entropy): seed 23 −0.0610, seed 37 +0.0628,
seed 53 −0.0461, pooled 800 +0.0027, pooled 1,200 −0.0119. Bootstrap (2,000 resamples of the 1,200
forms, numpy seed 11): 95% interval [−0.0687, +0.0384].

A permutation p of 0.0005 is the smallest this test can give (1 in 2,001).

## Hypotheses

| hypothesis | result |
|---|---|
| H1 seed 53: ρ(Φ, entropy) ≥ 0.20, p < 0.05 | **REFUTED** (0.1367, p 0.0030) |
| H2 seed 53: ρ(Φ, count) ≥ 0.20, p < 0.05 | **SUPPORTED** (0.2167, p 0.0005) |
| H3 seed 53, triadic only: ρ(Φ, entropy) ≥ 0.20, p < 0.05 | **REFUTED** (0.1259, p 0.0105) |
| H4 pooled 1,200: ρ(Φ, entropy) ≥ 0.20, p < 0.05 | **REFUTED** (0.1593, p 0.0005) |
| H5 pooled 1,200: ρ(Φ, count) ≥ 0.20, p < 0.05 | **SUPPORTED** (0.2163, p 0.0005) |
| H6 pooled 1,200, triadic only: ρ(Φ, entropy) ≥ 0.20, p < 0.05 | **REFUTED** (0.1235, p 0.0005) |
| H7 pooled 1,200: ρ(yes/no, entropy) ≥ 0.80 × ρ(Φ, entropy) | **REFUTED** (0.1155 vs 0.1274) |
| H8 bootstrap 95% interval for D excludes 0 | **REFUTED** ([−0.0687, +0.0384]) |
| H9 pooled 1,200: ρ(yes/no, entropy) ≥ ρ(Φ, entropy) | **REFUTED** (0.1155 vs 0.1593) |

## Reading

The count link is the stable result at four nodes. Three independent samples give 0.2258, 0.2113 and
0.2167; pooled, 0.2163. More integrated four-node forms have more attractors, at about the same strength
every time.

The entropy link is weaker, and consistently so: 0.2032, 0.1442, 0.1367; pooled 0.1593, below the bar.
Φ goes with how many ways a form can settle more than with how evenly its starting states divide among
them.

The split-only question is not settled, and this study shows why. The yes/no indicator's link to
entropy swings widely from sample to sample (0.1016, 0.1782, 0.0633), because only 31 to 36 forms in
each sample of 400 are dyadic. #1442's thin +0.0027 margin came from one high sample. With the third
sample it turns to −0.0119, and the bootstrap interval runs from −0.0687 to +0.0384. The size of Φ
carries a small, significant link among triadic forms alone (0.1235, p 0.0005), but it is well below
the bar. The honest reading: at four nodes, whether a form is triadic and how much Φ it has both carry
some of the entropy link, and 1,200 forms cannot say which carries more at the 0.80 ratio.

## Limits

Four nodes; one family (every node reads the other three, no self-input); three samples of 400 forms
from three seeds. Dyadic forms are rare in this family (101 of 1,200), which is what makes the
indicator's correlation noisy. Entropy is over the 16-state synchronous map. The 0.20 bar, the 0.80
ratio and the bootstrap rule were fixed in advance and are not tuned. No organization is measured.

## Reproduce

```
python org_frontier/studies/ergodic_n4_seed3/study.py --compute --jobs 2   # ~4.5 min; writes results/seed53_forms.csv
python org_frontier/studies/ergodic_n4_seed3/study.py --quick              # gate, 3 spot rows, controls, pooled scoring (~16 s)
```

Outputs: `results/compute_output.txt` (compute run), `results/analyze_output.txt` (`--quick` run).
`results/seed23_forms.csv` is #1432's `ergodic_n4_ladder/results/forms.csv` and
`results/seed37_forms.csv` is #1442's `ergodic_n4_seed2/results/forms.csv`, both copied unchanged.
