# Hypotheses: listeners with a rule of their own on the mismatched triangle

Fixed before any φ of these systems is computed. Written 2026-11-28.

## Gap

With private listeners that simply copy their platform (Ei' = Pi), the mismatched triangle (k = 3, AND/OR) keeps whole Φ
exactly 0.192645 for m = 1, 2, 3 (`listeners_mismatch`). `listeners_mismatch` BACKLOG item 2 asks what happens when a
listener has a rule of its own and so stops being a pure copy.

## Model

`platform_triangle` complete wiring, k = 3, rule pair AND/OR (platforms AND, shared party A is OR of the platforms), plus
m = 1, 2, 3 listeners E1..Em. Platform Pi also reads Ei (as in `triangle_exclusive`). Each listener now reads **its platform
and the shared party A**: Ei' = AND(Pi, A) in one family and Ei' = OR(Pi, A) in the other. n = 5, 6, 7; six systems. Exact
IIT 4.0 over all reachable states and subsets via `mutual_core.run.analyse` (PyPhi `b78d0e342`). Control: the copy-listener
m = 1 AND/OR value 0.19264507794239583 (from `listeners_mismatch`) and the bare m = 0 triangle.

## Predictions (threshold 1e-6 unless stated)

- H1: whole Φ differs from the copy-listener value 0.192645 in at least one of the six systems (a listener with its own rule
  is not invisible).
- H2: top φ is exactly 6.0 with P1P2P3 among the pooled top units in all six systems.
- H3: whole Φ is above 1e-6 in all six systems.
- H4: at each m, the AND-rule family and the OR-rule family have equal whole Φ.
- H5: whole Φ at m = 3 is no larger than 12.0 in both families.

H1–H5 are guesses; any that fail will be reported as refuted.
