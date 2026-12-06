# Hypotheses: private listeners on the four-platform mismatched triangle

Fixed before any φ of these systems is computed. Written 2026-11-28.

## Gap

At k = 3 the mismatched pairs AND/OR and OR/AND kept whole Φ exactly 0.192645 with one, two and three private listeners
(`listeners_mismatch`), while matching rules were cut from 12.0 to 2.0, 2.0, 3.0. That was one triangle size. `listeners_mismatch`
BACKLOG item 3 asks whether the invariance holds at k = 4 (bare whole Φ 0.093109, top φ 12.0 on P1P2P3P4).

## Model

`platform_triangle`'s complete wiring with k = 4 (P1..P4 and A) plus m private listeners E1..Em (Ei' = Pi; Pi also reads
Ei, as in `triangle_exclusive`), m = 1, 2; rule pairs AND/OR and OR/AND (op for platforms, then rule for A). n = 6 and 7.
Exact IIT 4.0 over all reachable states and all subsets via `mutual_core.run.analyse` (PyPhi `b78d0e342`). Control: m = 0
reproduces `platform_triangle` k = 4 (whole Φ 0.093109, top 12.0) for both pairs.

## Predictions (threshold 1e-6 unless stated)

- H1: whole Φ equals the bare k = 4 value 0.09310940439148145 for m = 1 and m = 2, both pairs (invariance holds at k = 4).
- H2: top φ is exactly 12.0, with P1P2P3P4 among the pooled top units, in all four systems.
- H3: AND/OR equals OR/AND in whole Φ and top φ at each m.
- H4: no pooled top unit contains a listener (E1 or E2).
- H5: whole Φ is above 1e-6 in all four systems.

H1–H5 are guesses extending the k = 3 result; any that fail will be reported as refuted.
