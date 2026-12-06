# Hypotheses: six platforms (k = 6): do k(k + 1) and the halving of the mismatched value continue?

Fixed before any φ of a seven-node system is computed. Written 2026-11-28.

## Gap

With the complete wiring (every platform reads the shared party A and every other platform) whole Φ was 6.0, 12.0,
20.0 and then, predicted ahead of time, exactly 30.0 at k = 2, 3, 4, 5: k(k + 1) (`platform_triangle`,
`triangle_k5`). The mismatched pairs AND/OR and OR/AND fell from 0.192645 (k = 3) to 0.093109 (k = 4) to 0.045804
(k = 5): ratios 0.4833 and 0.4919, looking like halving. The top φ of those mismatched systems was 6.0, 12.0, 20.0,
which is k(k − 1). `triangle_k5` BACKLOG items 1 and 3 asked for k = 6 predicted ahead of time.

## Model

Exactly `platform_triangle`'s complete wiring with k = 6 (n = 7 nodes: P1..P6 and A): A' = s(P1..P6);
Pi' = op(A, all other platforms). Rule pairs (op, s): AND/AND, OR/OR, AND/OR. Three systems. Exact IIT 4.0 φ over
every reachable subset in every reachable state (PyPhi `b78d0e342`). Whole Φ = largest full-group φ over reachable
states; top = largest subset φ; ties pooled at 1e-9.

Control: `platform_triangle`'s k = 3 AND/AND complete system recomputed with this study's code must give whole Φ 12.0.

## Predictions (threshold 1e-6 unless a range is given)

- H1: AND/AND, k = 6, has whole Φ exactly 42.0.
- H2: OR/OR, k = 6, has whole Φ exactly 42.0.
- H3: in both of those systems the full group is among the pooled top units (`full_bound`).
- H4 (loose halving): AND/OR, k = 6, has whole Φ between 0.0215 and 0.0235 (a ratio to the k = 5 value of 0.47 to 0.51).
- H5 (sharp halving): AND/OR, k = 6, has whole Φ above 0.022533 and at most 0.022902, i.e. the ratio keeps climbing
  from 0.4919 but stays at or below one half.
- H6: AND/OR, k = 6, has top φ exactly 30.0 (k(k − 1)) with the six platforms (P1P2P3P4P5P6) among the pooled top units.

H1–H6 are guesses, not derivations; any that fail will be reported as refuted. k(k + 1) is a four-point fit and a
miss at H1 refutes it.
