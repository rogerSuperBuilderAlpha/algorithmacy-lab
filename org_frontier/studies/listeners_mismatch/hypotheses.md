# Hypotheses: private listeners on the mismatched-rule triangle

Fixed before any φ of these systems is computed. Written 2026-11-28.

## Gap

`triangle_exclusive` (m = 1, 2) and `triangle_m3` (m = 3) attached private listeners (exclusive parties, which only one
platform listens to and which copy that platform) to the three-platform complete triangle, but only with matching rule
pairs (AND/AND, OR/OR, OR/XOR). The mismatched pairs (platforms use op, the shared party A uses s, with op ≠ s) were
never run with listeners. Bare, they score whole Φ 0.192645 with top φ 6.0 on the three platforms (`platform_triangle`).
Matching rules went 12.0, 2.0, 2.0, 3.0 at m = 0, 1, 2, 3. `triangle_m3` BACKLOG item 2 asked for this.

## Model

Exactly `triangle_exclusive`'s model (P1..P3, A, E1..Em; A' = s(P1..P3); Pi' = op(A, other platforms, Ei); Ei' = Pi) with
(op, s) = (AND, OR) and (OR, AND) and m = 1, 2, 3 (n = 5, 6, 7). Six systems. Exact IIT 4.0 φ over every reachable
subset in every reachable state (PyPhi `b78d0e342`). Whole Φ = largest full-group φ over reachable states; top =
largest subset φ; ties pooled at 1e-9.

Control: m = 0 reproduces `platform_triangle`'s k = 3 whole Φ (0.192645) and top φ (6.0) for both pairs.

## Predictions (threshold 1e-6)

- H1: for both pairs, whole Φ at m = 1 is at most the bare value 0.192645 (a listener cannot raise it).
- H2: for both pairs at m = 1, 2, 3, top φ is exactly 6.0 with the three platforms (P1P2P3) among the pooled top units.
- H3: AND/OR and OR/AND give identical whole Φ and top φ at every m (they did at k = 3, 4, 5, 6 with no listeners).
- H4: for AND/OR, whole Φ at m = 3 is larger than at m = 2 (the rise seen with matching rules at m = 3).
- H5: whole Φ is above 1e-6 in all six systems.

H1–H5 are guesses, not derivations; any that fail will be reported as refuted.
