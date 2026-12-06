# Hypotheses: do exclusive parties lower the three-platform triangle the way they lowered the two-platform core?

Fixed before any φ of these systems is computed. Written 2026-11-28.

## Gap

`mutual_core` (PR #999) found that for two platforms that read each other plus the shared party A, the bare core
scores whole Φ 6.0 (AND/AND, OR/OR) and attaching an exclusive party to either platform drops the whole to 2.0
while the core inside it stays at 6.0. For OR/XOR it found, post hoc, whole Φ 1.0 (core), 2.0 (one exclusive
party), 3.0 (two). `platform_triangle` found that the three-platform complete wiring scores 12.0. Nothing tests
whether the exclusive-party effect carries over to three platforms (`platform_triangle` BACKLOG item 4, and
`mutual_core` BACKLOG item 3 in spirit).

## Model

`platform_triangle`'s complete wiring with k = 3 (P1, P2, P3, A; A' = s(P1, P2, P3); Pi' = op(A, the other two
platforms)), plus m exclusive parties: E1 attached to P1 (m = 1) or E1 on P1 and E2 on P2 (m = 2). Ei' = Pi
(a copy of its platform) and Pi additionally reads Ei in op. n = 5 (m = 1) and n = 6 (m = 2). Rule pairs (op, s):
AND/AND, OR/OR, OR/XOR. Plus the m = 0 bare triangle as the baseline (12.0, 12.0, 1.0 from `platform_triangle`).
Nine systems. Exact IIT 4.0 φ over every reachable subset in every reachable state (PyPhi `b78d0e342`). Whole Φ
= largest full-group φ over reachable states; top = largest subset φ; ties pooled at 1e-9.

Control: m = 0 reproduces `platform_triangle`'s k = 3 triangle whole Φ and top φ for the three rule pairs.

## Predictions (threshold 1e-6)

- H1: m = 1, AND/AND has whole Φ exactly 2.0 (the k = 2 value).
- H2: m = 1, AND/AND has top φ exactly 12.0 with the three platforms and A (P1P2P3A) among the pooled top units.
- H3: m = 2, AND/AND has whole Φ exactly 2.0.
- H4: OR/OR equals AND/AND in whole Φ and top φ for both m = 1 and m = 2.
- H5: OR/XOR has whole Φ 2.0 at m = 1 and 3.0 at m = 2 (the k = 2 step of 1.0 per exclusive party).

H1–H5 are guesses, not derivations; any that fail will be reported as refuted.
