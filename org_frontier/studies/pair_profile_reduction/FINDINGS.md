# Findings: do a triad's pairs fix its Φ?

Hypotheses fixed in [hypotheses.md](hypotheses.md) and committed (`62cb1ba2`, branch `study/dec13-pair-profile-reduction`) before
`study.py` existed. PyPhi 1.2.1.dev1470+gb78d0e342, `new_big_phi.sia`, threshold 1e-6. Full run done once
(`study.py`, results/cells.csv); scored by `score.py` (results/score_output.txt). All numbers below are from those two files.

## Setup

Person A, intermediary M, person B. A' = fA(M), B' = fB(M) with fA, fB in {always 0, always 1, copy, negate};
M' = fM(A, B), any of 16 two-input rules. 256 networks x 8 states = 2,048 cells; 320 reachable, 1,728 unreachable
(dropped). For each reachable cell: Φ of the triad and of the pairs {A,M}, {M,B}, {A,B}, the left-out node held at its
current state.

## Control

- C1 PASS: copy/AND/copy, largest triad Φ over reachable states = 2.000000. (Run once before pre-registration for timing; disclosed in hypotheses.md.)

## Hypotheses

- **H1 SUPPORTED.** Only 7 distinct pair profiles occur. One of them, all three pairs at 0, holds 208 cells with two different triad values (0.0 and 0.5). The other 6 profiles each carry a single triad value.
- **H2 SUPPORTED.** 16 cells have triad Φ = 0.5 with all three pairs at 0. All 16 are the XOR (fM = 6) and XNOR (fM = 9) rules with both people non-constant (copy or negate), at every reachable state of those 8 networks.
- **H3 SUPPORTED.** Φ_AB = 0 in all 320 reachable cells.
- **H4 SUPPORTED.** 24 cells have triad Φ > 0; all 24 have an fM that reads both people and non-constant fA and fB.
- **H5 SUPPORTED.** The triad beats its best pair in 16 of 24 integrated cells (0.6667), all of them the XOR/XNOR cells above.

## Descriptive (not tests)

- The other 8 integrated cells are the 8 "one-pattern" rules (AND-like and OR-like: fM in {1, 2, 4, 7, 8, 11, 13, 14}), each at one state. There the triad Φ is 2.0 and both people-intermediary pairs are also 2.0: the triad ties its best pair and adds nothing above it.
- No pair ever beats the triad (0 of 24 integrated cells).
- Distinct triad Φ values: 0.0, 0.5, 2.0. Distinct pair values: 0.0, 0.157821, 2.0.
- 16 of 24 integrated cells share their pair profile (all zeros) with cells whose triad Φ is 0.

## Reading

In this deterministic platform triad, the three pairs fix the triad's Φ for every rule except one family. For
AND-like and OR-like intermediaries, knowing the pairs is enough: the triad scores exactly what its pairs score.
For the either-or rules (XOR, XNOR), every pair scores 0 yet the triad scores 0.5; looking at the pairs, these
systems are indistinguishable from 192 cells with no integration at all. That is the one place where the triad
does not reduce to its dyads here.

## Not tested

Noise; other topologies (people hearing each other, self-loops); four parties; pairs with the third node
marginalised instead of held fixed; IIT 3.0.
