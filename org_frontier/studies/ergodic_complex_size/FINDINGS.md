# ergodic_complex_size — findings

**Verdict: ANY_COMPLEX_NOT_SIZE.** On a fresh sparse three-node sample with self-input (1,500
forms, seed 41), forms whose major complex is a pair of nodes settle into 0.8581 more attractors than
forms with no complex (1.9121 vs 1.0540, one-sided Mann–Whitney p = 8.412e-62). Forms whose complex
holds all three nodes do **not** settle into more: 1.8333 attractors, 0.0787 *fewer* than the pairs
(p = 0.5244). The step from no complex to a pair is more than ten times the step from a pair to all
three. This matches the written prediction.

The #1431 result replicates on the new seed: forms with any complex have 0.7067 more attractors than
forms with none (p = 5.042e-73; #1431 had 0.7211).

Hypotheses committed alone in `964ff0ef` before `study.py` existed. Computation (exact PyPhi,
IIT 4.0): 1,500 forms in 33.26 s with 2 workers. Gate passed (memoryless triadic Φ = 2, core WSC;
sticky dyadic Φ = 0).

## Results

| complex size | forms | mean attractors |
|---:|---:|---:|
| none | 426 | 1.0540 |
| 1 node | 713 | 1.6900 |
| 2 nodes | 307 | 1.9121 |
| 3 nodes | 54 | 1.8333 |

(1,232 distinct specs among the 1,500 forms.)

## Hypotheses

| hypothesis | result |
|---|---|
| H1 has-complex ≥ 0.5 more attractors than none | **SUPPORTED** (0.7067, p 5.042e-73) |
| H2 2-node complex ≥ 0.5 more than none | **SUPPORTED** (0.8581, p 8.412e-62) |
| H3 3-node complex ≥ 0.25 more than 2-node | **REFUTED** (−0.0787, p 0.5244) |
| H4 \|3-node − 2-node\| < 0.5 × (2-node − none) | **SUPPORTED** (0.0787 < 0.4290) |

## Reading

Having an irreducible complex goes with more ways to settle; making that complex bigger does not
add to it. With #1360 (the mediator's place in the complex does not matter), #1402 (the size of Φ
does not matter at three nodes) and #1431 (having a complex does matter), the three-node picture is
now consistent: the yes/no fact of irreducibility tracks ergodic richness; its size, membership and
strength do not.

Not pre-registered, descriptive only: 713 forms have a one-node complex (a node feeding back on
itself), averaging 1.6900 attractors, between no complex and a pair.

## Limits

Three nodes; one sparse family; 54 three-node complexes, above the floor of 30 but the smallest
group. Specs repeat (1,232 distinct). The major complex is the one `major_complex` returns; ties
between complexes are not enumerated. No organization is measured.

## Reproduce

```
python org_frontier/studies/ergodic_complex_size/study.py --compute --jobs 2   # ~1 min
python org_frontier/studies/ergodic_complex_size/study.py --ci                 # gate, recompute 15 rows, score
```

Outputs: `results/compute_output.txt` (compute run), `results/analyze_output.txt` (`--ci` run).
