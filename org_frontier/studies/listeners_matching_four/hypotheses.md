# Hypotheses: does each own-rule listener keep adding the same fixed step at a fourth listener?

Fixed before any eight-node system is analysed. Written 2026-11-28.

## Gap

`listeners_matching_own_rule` found, for the k = 3 AND/AND triangle with listeners Ei' = AND/OR(Pi, A), i = 1..m, m = 1, 2, 3 (each platform Pi also reads Ei):
whole Φ = m with AND-rule listeners and m·log2(4/3) = m × 0.415037 with OR-rule listeners, and the maximum over reachable states was in the all-ones
state in all six systems. The step was noticed after the run (post hoc), so a fourth listener is the first out-of-sample test. There are only three platforms, so
a fourth listener cannot go on a new platform. I test two places for it, and I do not know which (if either) keeps the step.

What I already know and cannot predict honestly: whole Φ for m = 1, 2, 3 and that its maximum is in the all-ones state. I did not look at any m = 4 value.

## Model

The `listeners_matching_own_rule` system for m = 3 plus a fourth listener E4:
- placement "P1": a second listener of P1, E4' = rule(P1, A), and P1 reads E4 as well as E1 (so P1's AND gets one more input);
- placement "A": a listener of the shared party, E4' = rule(A, A) = A (identical for AND and OR), read by nobody.
E1..E3 use the same rule as in the study (AND or OR). Four systems, 8 nodes. The measured quantity is the whole-system φ (`new_big_phi.sia` on all
eight nodes) in the all-ones state only, not the maximum over all reachable states: full state sweeps at 8 nodes are too slow. Control (quick): the m = 2 AND-rule system
(6 nodes) in the all-ones state gives 2.0. PHI_EPS = 1e-9, comparisons to 1e-6.

## Predictions

- H1: P1 placement, AND-rule listeners: whole φ in the all-ones state = 4.0.
- H2: P1 placement, OR-rule listeners: whole φ = 4 × log2(4/3) = 1.660150.
- H3: A placement: the extra listener adds the same step as an AND-rule listener (1.0), so whole φ = 4.0 with AND-rule E1..E3 and
  3 × log2(4/3) + 1 = 2.245112 with OR-rule E1..E3.
