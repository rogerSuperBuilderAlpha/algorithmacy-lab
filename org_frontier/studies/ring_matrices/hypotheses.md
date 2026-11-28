# Hypotheses: what are the 13 cut matrices of the ring's tied grouping?

Fixed before the 13 matrices of any ring grouping are scored on their own. Written 2026-11-28.

## Gap

`ring_ties` and `ring_k6_ties` found that the ring AND/AND all-ones system's tied cuts at k = 3, 4, 5, 6 are the k rotations of the
grouping "P_i | P_(i+1) | A and the other platforms", that each grouping has 13 partitions (13 cut matrices) in total, and that two of
them tie at k = 3 and 4 but only one at k = 5 and 6. The tied partitions cut 8, 11, 17, 21 connections. Both studies' BACKLOGs ask why.

What I already know and so cannot predict honestly: the tied counts (2, 2, 1, 1 matrices), the cut counts 8, 11, 17, 21, raw φ 5, 5, 6, 6,
and that the k = 5 reported cut matrix (from `ring_ties/results/results.json`) has P1's row cutting all 5 other nodes, P2's row cutting
the 4 other than P1, and every other node cutting to P1 and P2 only.

## Model

For the grouping P1 | P2 | A P3..Pk of the ring AND/AND all-ones system at k = 3, 4, 5, 6 (n = 4 to 7), every partition PyPhi
(`b78d0e342`) enumerates with exactly those three node groups is scored with `new_big_phi.evaluate_partition` (13 per k, as `ring_ties`
saw), and its cut matrix, raw φ, cut count (ones) and normalized φ are recorded. PHI_EPS = 1e-9. Control: k = 3 gives 13 partitions
with 2 at the lowest normalized φ, 0.625.

## Predictions

- H1: the 13 partitions have 13 different cut matrices at every k.
- H2: their raw φ takes at least 3 distinct values at every k.
- H3: the tied partitions are the only ones at the lowest normalized φ, and the next-lowest normalized φ is more than 0.001 above it.
- H4: at k = 6 the tied matrix has the k = 5 form carried over: P1's row has n − 1 ones, P2's row has n − 2 ones, every other row has 2
  ones (total 4n − 7 = 21).
- H5: at k = 3 and 4 the two tied matrices are related by exchanging the roles of P1 and P2 (relabelling the two nodes maps one onto the other).
- H6: at k = 3 and 4 neither tied matrix has the k = 5 form (total 4n − 7 = 9 and 13 ones; the tied ones have 8 and 11).

H1–H6 are guesses; any that fail will be reported as refuted. H6 is close to known (the counts 8 and 11 differ from 9 and 13), so I treat
it as a consistency check, not a finding.
