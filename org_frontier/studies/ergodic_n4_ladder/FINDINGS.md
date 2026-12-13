# ergodic_n4_ladder — findings

**Verdict: RICHNESS_TRACKS_PHI_N4 / UNRESOLVED.** On a fresh sample of 400 four-node forms,
whole-form Φ_MIP rank-correlates with basin entropy (ρ = 0.2032) and attractor count (ρ = 0.2258),
both just past the 0.20 margin (permutation p = 0.0005). So #1362's link holds at four nodes, but
weaker than at three (0.3521 / 0.3750). The three-node `SPLIT_ONLY` reading from #1402 does not
carry over: at four nodes the yes/no triadic indicator correlates with basin entropy only 0.1016,
less than Φ itself, and among triadic forms ρ(Φ, entropy) = 0.1854 — just under the 0.20 bar. Neither
the ladder test (H5) nor the split test (H6) passes, so the secondary verdict is UNRESOLVED.

Prediction was `PARTIAL_N4_LINK` with H1 failing and `SPLIT_ONLY_N4`. Both parts of the prediction
failed: H1 held, and the split reading was refuted.

Hypotheses committed alone in `206f62aa` before `study.py` existed (design first written 7 Dec as
`1fe82689` with 600 forms, never run). Computation (exact PyPhi, IIT 4.0): 400 forms in 817.64 s
with 2 workers on a shared box. Gate passed (memoryless triadic Φ = 2; sticky dyadic Φ = 0).

## Results

| | value |
|---|---:|
| forms (distinct) | 400 (400) |
| triadic / dyadic | 366 / 34 |
| distinct Φ values | 27 |
| ρ(Φ, basin entropy) | **0.2032** (p 0.0005) |
| ρ(Φ, attractor count) | **0.2258** (p 0.0005) |
| mean basin entropy, triadic / dyadic | 0.5533 / 0.4033 (gap 0.1500) |
| mean attractors, triadic / dyadic | 1.9454 / 1.6176 (gap 0.3277) |
| triadic only: ρ(Φ, basin entropy) | 0.1854 (p 0.0005) |
| ρ(triadic yes/no, basin entropy) | 0.1016 (vs 0.80 × 0.2032 = 0.1626) |

## Hypotheses

| hypothesis | result |
|---|---|
| H1 ρ(Φ, entropy) ≥ 0.20, p < 0.05 | **SUPPORTED** (0.2032) |
| H2 ρ(Φ, count) ≥ 0.20, p < 0.05 | **SUPPORTED** (0.2258) |
| H3 triadic entropy ≥ 0.1 bits higher | **SUPPORTED** (0.1500) |
| H4 triadic attractors ≥ 0.5 higher | **REFUTED** (0.3277) |
| H5 triadic only, ρ(Φ, entropy) ≥ 0.20 | **REFUTED** (0.1854; p passes, size fails) |
| H6 ρ(yes/no, entropy) ≥ 0.80 × ρ(Φ, entropy) | **REFUTED** (0.1016 < 0.1626) |

## Reading

At three nodes, the Φ–richness link was entirely the triadic/dyadic split (#1402). At four nodes,
91.5% of sampled forms (366 of 400) are triadic, so the split has little room to do work, and most of
the remaining link sits inside the triadic forms (0.1854 within them vs 0.2032 overall). The link
is now carried by how much Φ a form has, not just whether it has any, though not past the
pre-set 0.20 bar. Both readings of the three-node result need a size qualifier: the link is
moderate at n = 3 and weak at n = 4.

## Limits

One random sample of 400 forms (seed 23); each node reads all three others, no self-input.
Only 34 dyadic forms, just above the floor of 30. Margins were missed or cleared by small amounts
(0.2032, 0.2258, 0.1854), so a second seed could flip H1, H2 or H5. No organization is measured.

## Reproduce

```
python org_frontier/studies/ergodic_n4_ladder/study.py --compute --jobs 2   # ~14 min on a loaded box
python org_frontier/studies/ergodic_n4_ladder/study.py --ci                 # gate, recompute 4 rows, score
```

Outputs: `results/compute_output.txt` (compute run), `results/analyze_output.txt` (`--ci` run).
