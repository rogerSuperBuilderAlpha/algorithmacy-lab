# Hypotheses: does k(k + 1) hold at five platforms? (prospective test of a post-hoc pattern)

Fixed before any φ of a six-node system is computed. Written 2026-11-28.

## Gap

`platform_triangle` found that with matching rules (AND/AND or OR/OR) the complete wiring, where every
platform reads the shared party A and every other platform, has whole Φ 6.0 (k = 2, from `mutual_core`),
12.0 (k = 3) and 20.0 (k = 4). That is k(k + 1) at three points. It was noticed after the fact (post hoc), so
it has never been tested ahead of time. The ring wiring (each platform reads A and the next platform) scored
5.0 at both k = 3 and k = 4. The mismatched pairs AND/OR and OR/AND fell from 0.192645 (k = 3) to 0.093109
(k = 4). BACKLOG item 1 of `platform_triangle` asked for exactly this test at k = 5.

## Model

Exactly `platform_triangle`'s model with k = 5 (n = 6 nodes: P1..P5 and A): A' = s(P1..P5); Pi' = op(A, all other
platforms) for the complete wiring and op(A, P(i+1 mod 5)) for the ring. Systems: complete and ring wirings with
rule pairs (op, s) in AND/AND, OR/OR, AND/OR, OR/AND, OR/XOR (s = XOR is parity). Ten systems. Exact IIT 4.0 φ
over every reachable subset in every reachable state (PyPhi `b78d0e342`). Whole Φ = largest full-group φ over
reachable states; top = largest subset φ; ties pooled at 1e-9.

Control: `platform_triangle`'s k = 4 AND/AND complete system is recomputed with this study's code and must give
whole Φ 20.0.

## Predictions (threshold 1e-6)

- H1: complete wiring, k = 5, AND/AND has whole Φ exactly 30.0.
- H2: complete wiring, k = 5, OR/OR has whole Φ exactly 30.0.
- H3: in both of those systems the full group is among the pooled top units (`full_bound`).
- H4: ring, k = 5, AND/AND has whole Φ exactly 5.0.
- H5: complete wiring, k = 5, AND/OR has whole Φ below 0.093109 (the k = 4 value) and above 0.
- H6: complete wiring, k = 5, OR/XOR has whole Φ at most 1.0.

H1–H6 are guesses, not derivations; any that fail will be reported as refuted. The k(k + 1) pattern is only a
three-point fit, and a miss at H1 refutes it.
