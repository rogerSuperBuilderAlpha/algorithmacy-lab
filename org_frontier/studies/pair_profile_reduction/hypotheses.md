# Hypotheses: do a triad's pairs fix its Φ? (pair_profile_reduction)

Pre-registered 13 December 2026, before any study script exists. Branch `study/dec13-pair-profile-reduction`.

## Question

If a three-party exchange reduced to its two-party parts, then knowing how integrated each pair is should be
enough to know how integrated the whole is. We test that directly with exact IIT 4.0 Φ (PyPhi).

## Systems (fixed now)

Three binary nodes: person A (0), intermediary M (1), person B (2). The people only hear the intermediary and the
intermediary only hears the people, as in the lab's platform triad.

- A' = fA(M), B' = fB(M), with fA, fB each one of {always 0, always 1, copy, negate} (4 x 4 = 16 choices).
- M' = fM(A, B), with fM any of the 16 two-input rules.
- 256 networks x 8 current states = 2,048 cells. Deterministic, no noise.

For each cell: Φ of the triad {A, M, B} and Φ of the three pairs {A, M}, {M, B}, {A, B}, each as a PyPhi subsystem
with the left-out node held at its current state (PyPhi's standard background). Φ is `new_big_phi.sia(...).phi`.
Cells whose state PyPhi rejects as unreachable are recorded as unreachable and dropped from every count (reported).
The **pair profile** of a cell is the triple (Φ_AM, Φ_MB, Φ_AB) rounded to 6 decimals.

## Control (must pass, or the study stops and only the control is reported)

- C1: for fA = fB = copy and fM = AND, the largest triad Φ over the reachable states is 2.0 (to 1e-6), matching the
  lab's faithful-triad value (q168, q164 checks). Disclosure: I ran this one network once before writing this file
  to time the computation, so C1 is not blind.

## Hypotheses

- **H1 (the pairs do not fix the whole).** At least one pair profile is shared by two reachable cells whose triad Φ
  differs by more than 1e-6.
- **H2 (integrated triad, unintegrated pairs).** At least one reachable cell has triad Φ > 0 while all three pairs have Φ = 0.
- **H3 (the two people alone are never a unit).** Φ_AB = 0 in every reachable cell.
- **H4 (when the triad can be integrated).** Triad Φ > 0 occurs only when fM depends on both A and B and neither fA nor
  fB is constant.
- **H5 (the whole beats its best part).** Among reachable cells with triad Φ > 0, triad Φ > max(Φ_AM, Φ_MB, Φ_AB)
  in at least half.

Outcome reporting: each hypothesis is SUPPORTED or REFUTED on the full run, by `score.py`, as written here. No
hypothesis will be changed after the run. Also reported (not tests): how many distinct profiles there are, how many
profiles carry more than one triad Φ value, and the share of cells with triad Φ > 0 whose triad Φ is matched by some
cell with the same profile and triad Φ = 0.
