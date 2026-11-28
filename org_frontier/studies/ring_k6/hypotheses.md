# Hypotheses: the ring at six platforms (why 5.0, 5.0, 6.0?)

Fixed before any φ of a seven-node ring is computed. Written 2026-11-28.

## Gap

In the ring wiring each platform reads the shared party A and only the next platform (Pi' = op(A, P(i+1 mod k)),
A' = s(P1..Pk)). With matching rules the whole-group Φ was 5.0 at k = 3 and k = 4 and 6.0 at k = 5
(`platform_triangle`, `triangle_k5`), while the complete wiring gave k(k + 1). At k = 2 the ring and the complete
wiring are the same system (6.0, `mutual_core`). In all four earlier rings the only reachable state with a positive
full-group φ was the all-ones state (AND/AND) or the all-zeros state (OR/OR). `triangle_k5` BACKLOG item 2 asked why
the ring reads 5.0, 5.0, 6.0. This study does not explain it; it adds the k = 6 point, predicted ahead of time.

## Model

`platform_triangle`'s ring with k = 6 (n = 7 nodes: P1..P6 and A), rule pairs (op, s): AND/AND and OR/OR. The
full-group φ (all seven nodes) is computed exactly (IIT 4.0, PyPhi `b78d0e342`) in every one of the 65 reachable
states of each system. Whole Φ = the largest of those. Subset φ values are not computed (too expensive at n = 7 for
65 states), so this study makes no claim about the top unit.

Control: the k = 3 AND/AND ring recomputed with this study's code must give whole Φ 5.0.

## Predictions (threshold 1e-6)

- H1: AND/AND ring, k = 6, whole Φ is exactly 7.0 (the ring climbs again after the 5.0, 5.0, 6.0 dip).
- H2: AND/AND ring, k = 6, whole Φ is at least 6.0 (it does not fall back).
- H3: exactly one of the 65 reachable states of each system has a positive full-group φ.
- H4: OR/OR ring, k = 6, has the same whole Φ as AND/AND.
- H5: in OR/OR the positive state is all-zeros, in AND/AND it is all-ones.

H1–H5 are guesses, not derivations; any that fail will be reported as refuted. H1 in particular rests on no theory.
