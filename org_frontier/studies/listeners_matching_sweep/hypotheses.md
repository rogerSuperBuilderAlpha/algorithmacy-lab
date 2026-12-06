# Hypotheses: the eight-node state sweep for the four-listener case

Fixed before any state other than all-ones has been analysed at eight nodes. Written 2026-11-28.

## Gap

`listeners_matching_four` measured the whole-system φ of the k = 3 AND/AND triangle with a second listener on P1 (four listeners in all) in the all-ones state only: 4.000000 (AND-rule listeners)
and 1.660150 (OR-rule). Its FINDINGS says that state was the maximizer for m = 1, 2, 3 and was not checked at m = 4. In the m = 1..3 data
(`listeners_matching_own_rule`, 8 to 19 reachable states) the whole φ was positive in the all-ones state only, except m = 1 with AND-rule listeners (one extra state at 0.0931).
What I already know and cannot predict honestly: those m = 1..3 tables and the all-ones values at m = 4. The new ground is the other reachable states at eight nodes.

## Model

The `listeners_matching_four` system with placement "P1" (`lm4.system(4, rule, "P1")`), rule of E1..E3 = AND or OR. Every reachable state (19 for each rule, from
`foundations.proxy_audit.exact_phi.reachable_states`) is analysed with `new_big_phi.sia` on all eight nodes (whole-system φ only; the subsystem search is not run). PHI_EPS = 1e-9.
Control (quick): the m = 2 AND-rule system, all-ones whole φ 2.0.

## Predictions

- H1: with each rule, the all-ones state is the state with the largest whole φ (4.000000 and 1.660150).
- H2: with each rule, the all-ones state is the only reachable state with whole φ > 0 (1 of 19).
