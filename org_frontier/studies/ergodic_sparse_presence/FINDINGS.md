# ergodic_sparse_presence — findings

**Verdict: COMPLEX_PRESENCE_NOT_MEDIATOR.** On a sparse three-node family with self-input, where
forms without any major complex are common (449 of 1,500), forms that have a complex settle into
0.7211 more attractors on average than forms without one (1.7479 vs 1.0267, one-sided Mann–Whitney
p = 1.561e-83). Among forms with a complex, whether the mediator S is in it changes the attractor
count by only 0.0740. This is the test #1363 could not run (it had 13 no-complex forms), and the
reading from B4 (#1360) holds: having a complex matters, the mediator's place in it does not.

The Φ–attractor-count rank link stays under the 0.20 margin on both families: 0.1510 on the sparse
family and 0.1761 on a second seed of #1363's dense family (#1363 had 0.1955). Among the 102
triadic sparse forms, ρ(Φ, count) = 0.0966, consistent with #1402's `SPLIT_ONLY`.

Hypotheses committed alone in `b40cacb7` before `study.py` existed (first written 7 Dec as
`9304cd3f`, never run). Computation (exact PyPhi, IIT 4.0): sparse 1,500 forms in 132.99 s,
dense 1,500 forms in 560.98 s, 2 workers each on a shared box. Gate passed (memoryless triadic
Φ = 2, core WSC; sticky dyadic Φ = 0).

## Results

| | sparse (seed 29) | dense (seed 31) |
|---|---:|---:|
| forms (distinct specs) | 1,500 (1,240) | 1,500 |
| no complex | 449 | 9 |
| triadic (whole-form Φ > 0) | 102 | 847 |
| ρ(Φ, attractor count) | 0.1510 (p 0.0005) | 0.1761 (p 0.0005) |

Sparse family: has complex 1,051 (S in 477, S out 574).

| | mean attractors |
|---|---:|
| has complex / none | 1.7479 / 1.0267 (diff **0.7211**) |
| complex with S in / S out | 1.7883 / 1.7143 (diff **0.0740**) |

## Hypotheses

| hypothesis | result |
|---|---|
| H1 sparse: has-complex ≥ 0.5 more attractors, p < 0.05 | **SUPPORTED** (0.7211, p 1.561e-83) |
| H2 sparse: \|S in − S out\| < 0.25 among forms with a complex | **SUPPORTED** (0.0740) |
| H3 sparse: ρ(Φ, count) ≥ 0.20 | **REFUTED** (0.1510) |
| H4 dense seed 31: ρ(Φ, count) ≥ 0.20 | **REFUTED** (0.1761) |
| H5 sparse triadic only: ρ(Φ, count) < 0.20 | **SUPPORTED** (0.0966, n = 102) |

Prediction: `COMPLEX_PRESENCE_NOT_MEDIATOR`, H3 holds, H4 fails, H5 holds. All held except H3.

## Reading

Across #1360, #1363 and this study, the pattern is consistent: whether a form has any irreducible
complex goes with how many ways it can settle; which parties make up that complex does not. The
size of Φ adds little beyond that. With self-input, the Φ–count link is real (p 0.0005 on both
families) but sits at 0.15–0.18, under the 0.20 bar; #1363's 0.1955 was the high end.

## Limits

Three nodes. Sparse forms repeat (1,240 distinct of 1,500); only 102 sparse forms are triadic.
"Has a complex" and "number of attractors" are both properties of the same small map, so the
H1 gap is an association within the family, not a causal effect. No organization is measured.

## Reproduce

```
python org_frontier/studies/ergodic_sparse_presence/study.py --compute --jobs 2   # ~3-12 min
python org_frontier/studies/ergodic_sparse_presence/study.py --ci                 # gate, recompute 30 rows, score
```

Outputs: `results/compute_output.txt` (compute run), `results/analyze_output.txt` (`--ci` run).
