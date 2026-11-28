# Hypotheses: why does the mutual-read core score 6.0?

Fixed before any φ of these systems is computed. Written 2026-11-28.

## Gap

`platforms_read_each_other` (merged, PR #986) found that two platforms that read each other, plus a shared
party A2 and one exclusive party each (A1, A3), have whole Φ 2.0 when the rules match, but the three-member
unit P1P2A2 scores φ 6.0 inside that five-member system. Its BACKLOG item 1 asked which dependency produces the
6.0: drop A1 and A3 one at a time.

## Model

Same wiring as `platforms_read_each_other` with mutual reads: P1' = op(A1, A2, P2), P2' = op(A2, A3, P1),
A1' = P1, A3' = P2, A2' = s(P1, P2); op in {AND, OR}, s in {AND, OR, XOR}. Four variants per rule pair:
`full` (five nodes), `noA1` (A1 removed, so P1' = op(A2, P2)), `noA3` (A3 removed, P2' = op(A2, P1)) and
`core` (both removed: P1' = op(A2, P2), P2' = op(A2, P1), A2' = s(P1, P2); three nodes).
Exact IIT 4.0 φ over every reachable subset in every reachable state (PyPhi `b78d0e342`). Whole Φ = largest
full-group φ over reachable states; top = largest subset φ, ties pooled over the states that attain it (1e-9).

Controls: conjunctive triad whole Φ 2.0; the `full` variant reproduces `platforms_read_each_other` for all six
rule pairs (whole Φ and top φ).

## Predictions (threshold 1e-6 unless stated)

- H1: `core` with (AND, AND) has whole Φ exactly 6.0 (the number the same three nodes score inside the
  five-node system).
- H2: `core` with (OR, OR) has the same whole Φ as `core` with (AND, AND) (AND/OR duality).
- H3: `noA1` with (AND, AND) has top φ 6.0 with P1P2A2 among the pooled top ties (dropping one exclusive party
  does not change the core).
- H4: `noA1` and `noA3` agree on whole Φ and top φ for all six rule pairs (the wiring is symmetric).
- H5: `core` with (OR, XOR) has whole Φ greater than 0 (the XOR gain seen in the five-node system does not
  depend on the exclusive parties).

H1–H5 are guesses, not derivations; any that fail will be reported as refuted.
