# Hypotheses: do three platforms that all read each other bind tighter than two?

Fixed before any φ of these systems is computed. Written 2026-11-28.

## Gap

`mutual_core` (merged work, PR #999) found that two platforms that read each other plus a shared party A form a
three-node core with whole Φ exactly 6.0 for matching AND/AND and OR/OR rules. Its BACKLOG item 4 asked whether
the core extends to a triangle of platforms. Nothing in the repo has more than two mutually reading platforms.

## Model

k platforms P1..Pk and one shared party A (n = k + 1 nodes). A' = s(P1..Pk), with s in {AND, OR, XOR (parity)}.
Two wirings:

- `triangle` (complete): Pi' = op(A, all Pj with j ≠ i), op in {AND, OR}.
- `ring`: Pi' = op(A, P(i+1 mod k)).

For k = 2 the triangle wiring is exactly the `core` variant of `mutual_core`. Rule pairs (op, s): AND/AND,
OR/OR, AND/OR, OR/AND, AND/XOR, OR/XOR (the six of `mutual_core`). Systems: k = 3 and k = 4, both wirings, all
six pairs: 24 systems. Exact IIT 4.0 φ over every reachable subset in every reachable state (PyPhi `b78d0e342`).
Whole Φ = largest full-group φ over reachable states; top = largest subset φ; ties pooled (1e-9).

Control: k = 2 triangle reproduces `mutual_core` core whole Φ and top φ for all six pairs.

## Predictions (threshold 1e-6)

- H1: triangle, k = 3, (AND, AND) has whole Φ greater than 6.0.
- H2: for both k = 3 and k = 4, triangle (OR, OR) has the same whole Φ as triangle (AND, AND).
- H3: for k = 3, the full group is among the pooled top units (`full_bound`) for triangle (AND, AND) and
  (OR, OR).
- H4: ring, k = 3, (AND, AND) has whole Φ below triangle, k = 3, (AND, AND).
- H5: triangle, k = 3, has non-zero whole Φ for at least 4 of the 6 rule pairs.
- H6: whole Φ of triangle (AND, AND) at k = 4 is at least its value at k = 3.

H1–H6 are guesses, not derivations; any that fail will be reported as refuted.
