# Hypotheses: an exclusive party on every platform (m = 3)

Fixed before any φ of a seven-node system is computed. Written 2026-11-28.

## Gap

`triangle_exclusive` (PR #1022) attached one or two exclusive parties (a party that only one platform listens to,
and that copies that platform) to the three-platform complete triangle. Whole Φ fell from 12.0 to 2.0 for AND/AND
and OR/OR, at both m = 1 and m = 2, while the triangle with A stayed at 12.0 inside. For OR/XOR it climbed 1.0,
2.0, 3.0 at m = 0, 1, 2. Its BACKLOG item 1 asked for m = 3, an exclusive party on every platform.

## Model

Exactly `triangle_exclusive`'s model with m = 3 (n = 7 nodes: P1, P2, P3, A, E1, E2, E3): A' = s(P1, P2, P3);
Pi' = op(A, the other two platforms, Ei); Ei' = Pi. Rule pairs (op, s): AND/AND, OR/OR, OR/XOR. Three systems.
Exact IIT 4.0 φ over every reachable subset in every reachable state (PyPhi `b78d0e342`). Whole Φ = largest
full-group φ over reachable states; top = largest subset φ; ties pooled at 1e-9.

Control: m = 0 reproduces `platform_triangle`'s k = 3 whole Φ and top φ for the same three rule pairs.

## Predictions (threshold 1e-6)

- H1: m = 3, AND/AND has whole Φ exactly 2.0 (the m = 1 and m = 2 value).
- H2: m = 3, AND/AND has top φ exactly 12.0 with the three platforms and A (P1P2P3A) among the pooled top units.
- H3: OR/OR equals AND/AND in whole Φ and top φ.
- H4: m = 3, OR/XOR has whole Φ exactly 4.0 (the step of 1.0 per exclusive party continues).
- H5: m = 3, OR/XOR has top φ exactly 6.0 with the three platforms (P1P2P3) among the pooled top units.
- H6: in all three m = 3 systems the full group is not among the pooled top units (`full_bound` is false).

H1–H6 are guesses, not derivations; any that fail will be reported as refuted.
