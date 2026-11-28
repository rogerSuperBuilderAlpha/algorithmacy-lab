# Findings: normalized-φ ties outside AND/AND

Hypotheses fixed in [hypotheses.md](hypotheses.md) and committed (4e749c8a) before any per-cut φ of these systems was computed.
All numbers from `run.py --write` (results/results.json), PyPhi IIT 4.0 (pin `b78d0e342`), PHI_EPS = 1e-9. Control passed: the
complete AND/AND k = 3 system has 150 of 150 partitions at normalized φ 1.0 and reported φ 12.0. Run once; no peek beforehand.

## Hypotheses

- H1 (complete OR/OR: every partition ties; reported φ = k(k + 1)): **SUPPORTED**, k = 3, 4, 5.
- H2 (complete AND/OR: not every partition ties): **SUPPORTED**, one partition is the minimum at each k.
- H3 (ring AND/AND: not every partition ties): **SUPPORTED**, 6, 8 and 5 tie.
- H4 (reported φ is the largest raw φ among the minimum-normalized-φ partitions, all nine systems): **SUPPORTED**.
- H5 (ring k = 3: reported 5.0, some partition has raw φ below 5.0): **SUPPORTED**, the lowest raw φ is 2.0.

| system | k | partitions | at minimum normalized φ | minimum normalized φ | reported φ | lowest raw φ |
|---|---:|---:|---:|---:|---:|---:|
| complete OR/OR | 3 | 150 | 150 | 1.0 | 12.0 | 3.0 |
| complete OR/OR | 4 | 1061 | 1061 | 1.0 | 20.0 | 4.0 |
| complete OR/OR | 5 | 7896 | 7896 | 1.0 | 30.0 | 5.0 |
| complete AND/OR | 3 | 150 | 1 | 0.064215 | 0.192645 | 0.192645 |
| complete AND/OR | 4 | 1061 | 1 | 0.023277 | 0.093109 | 0.093109 |
| complete AND/OR | 5 | 7896 | 1 | 0.009161 | 0.045804 | 0.045804 |
| ring AND/AND | 3 | 150 | 6 | 0.625 | 5.0 | 2.0 |
| ring AND/AND | 4 | 1061 | 8 | 0.454545 | 5.0 | 2.0 |
| ring AND/AND | 5 | 7896 | 5 | 0.352941 | 6.0 | 2.0 |

Reported cuts: complete OR/OR all nodes alone; complete AND/OR `A | P1..Pk` (the unique minimum, so its φ is a genuine minimum);
ring `P1 | P2 | A P3..Pk`. The lowest-raw-φ cut of the complete OR/OR and the ring is `P1 | rest`.

## Post hoc (not pre-registered)

- Normalized ties are not a quirk of AND/AND: they cover the whole partition set for the matching-rule complete triangle (AND/AND and
  OR/OR), and a handful of partitions in the ring. They are absent for the mismatched complete triangle, where its small whole Φ
  (0.192645, 0.093109, 0.045804) is the true minimum.
- So "the cut" quoted in `cut_shapes` is the largest-φ member of a tie for the ring and for matching-rule complete triangles. The
  shape P1 | P2 | rest is one of several tied cuts at the ring's minimum. `ring_ties` lists them: the k rotations of that grouping, two cut matrices each at k = 3 and 4, one at k = 5.

## Not tested

Which partitions tie in the ring and whether their shapes change with k, k = 6, XOR rules, other states.
