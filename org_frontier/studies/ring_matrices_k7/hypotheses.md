# Hypotheses: the ring's 13 cut matrices at k = 7 (eight nodes)

Fixed before any k = 7 matrix is scored. Written 2026-11-28.

## Gap

`ring_matrices` scored the 13 cut matrices of the tied grouping P1 | P2 | A P3..Pk (ring AND/AND all-ones) for k = 3..6, found raw φ always one of
4, 5, 6, 7 (2, 6, 3, 2 matrices) and, post hoc, best-case pair counts 2n-2, 3n-4, 4n-7, 4n-6 for raw φ 4, 5, 6, 7 (n = nodes = k + 1). Its BACKLOG asks for a
k = 7 (n = 8) prediction before scoring. What I already know and cannot predict honestly: all four k = 3..6 tables. The new ground is n = 8.

## Model

`ring_matrices.run.study(7)`: ring, AND/AND, all-ones, grouping P1 | P2 | A P3 P4 P5 P6 P7, the 13 partitions of that grouping, each scored with
`evaluate_partition`, and the reported cut from `new_big_phi.sia` over all partitions of the whole ring. PHI_EPS = 1e-9. Control: the k = 3 table (13 partitions,
2 tied, lowest normalized φ 0.625).

## Predictions (n = 8)

- H1: 13 partitions with 13 distinct cut matrices.
- H2: the raw φ values are exactly {4, 5, 6, 7}, with 2, 6, 3, 2 matrices.
- H3: the best-case pair counts are 2n-2 = 14, 3n-4 = 20, 4n-7 = 25, 4n-6 = 26 for raw φ 4, 5, 6, 7.
- H4: exactly one matrix has the lowest normalized φ: 6/25 = 0.24, raw φ 6, 25 pairs cut, in the k-form (row sums n-1, n-2, 2, 2, ...).
- H5: the next-lowest normalized φ is 5/20 = 0.25.
- H6: the cut that `new_big_phi.sia` reports for the whole ring is that single tied matrix (reported φ 6.0).
