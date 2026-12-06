# Hypotheses: seven platforms (k = 7, eight nodes)

Fixed before any φ of an eight-node system is computed. Written 2026-11-28.

## Gap

The complete wiring (every platform reads the shared party A and every other platform) scored whole Φ 6.0, 12.0, 20.0,
30.0, 42.0 at k = 2..6 (k(k + 1)); the last two were predicted ahead of time (`triangle_k5`, `triangle_k6`). The mismatched
pair AND/OR fell 0.192645, 0.093109, 0.045804, 0.022720 at k = 3..6, ratios 0.4833, 0.4919, 0.4960 (distance below one half 0.0167, 0.0081, 0.0040). `triangle_k6` BACKLOG items 2 and 3 asked for k = 7.

## Model

`platform_triangle`'s complete wiring with k = 7 (n = 8 nodes: P1..P7 and A): A' = s(P1..P7); Pi' = op(A, all other
platforms). Rule pairs (op, s): AND/AND, OR/OR, AND/OR. At k = 3..6 the full-group φ was positive in exactly one reachable
state per system: all-ones for AND/AND and AND/OR, all-zeros for OR/OR. An eight-node full analysis of every subset in
every state is too expensive, so this study computes **only the full-group φ in that one state per system** (exact IIT
4.0, PyPhi `b78d0e342`). It therefore reports the full-group φ in those states, not the maximum over all states, and
says nothing about other states or about subsets.

Control: the k = 3 AND/AND complete system's full-group φ in the all-ones state must be 12.0.

## Predictions (threshold 1e-6 unless a range is given)

- H1: AND/AND, k = 7, all-ones, full-group φ is exactly 56.0 (7 × 8).
- H2: OR/OR, k = 7, all-zeros, full-group φ is exactly 56.0.
- H3 (loose halving): AND/OR, k = 7, all-ones, full-group φ is between 0.0112 and 0.0114.
- H4 (sharp halving): AND/OR, k = 7, all-ones, full-group φ is above 0.011290 and at most 0.011340 (the distance of the
  ratio below one half halves again, to about 0.0020).

H1–H4 are guesses, not derivations; any that fail will be reported as refuted. k(k + 1) is a five-point fit and a miss at
H1 refutes it.
