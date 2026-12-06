# Hypotheses: do the two listeners-off families depend only on f(1,0)?

Fixed before any mixed-rule system is scored in the listeners-off state. Written 2026-11-30.

## Gap

`listener_zero_sweep` supported reachability of the listeners-off state exactly when f(1,1) = 0, and refuted the all-ones price rule there. After that run, the seven non-constant rules split on a single cell, f(1,0): the three rules with f(1,0) = 0 had whole φ = 0 and the cheapest cut isolated A; the four with f(1,0) = 1 had whole φ = 3 × log2(16/15) and the cheapest cut isolated P1, P2, and P3. That split was not predicted. This study is the first test of it, on mixed rules. No mixed-rule system below was built or scored before these predictions were written.

## Derivation (written before any run)

Same model as `listener_zero_sweep`: k = 3 AND/AND triangle, Ei' = f(Pi, A), Pi reads Ei (AND), state (1, 1, 1, 1, 0, 0, 0). All rules here have f(1,1) = 0, so the state is reachable.

In this state every platform is on, so each listener's next value is f(1, A). Combined with f(1,1) = 0:
- if f(1,0) = 0, then Ei' is 0 for either value of A: the listener ignores A while its platform is on;
- if f(1,0) = 1, then Ei' = not A: the listener is a NOT of A while its platform is on.

Call the first Family A (NOR, A-and-not-Pi, not-Pi) and the second Family B (NAND, XOR, not-A, Pi-and-not-A). The first study's two outcomes line up exactly with these two behaviors. If that is the reason for the split, the score and the cheapest cut should depend only on which family each listener is in, not on the rest of the truth table.

This extends an after-the-fact split from the previous study. The wiring argument is new; it was not checked on any mixed system.

## Systems

Four systems of three listeners in the listeners-off state, all 61,888 partitions scored with `new_big_phi.evaluate_partition`; reported value = PyPhi's choice.
- S1: (NOR, notPi, A_and_notPi) — Family A, three different rules.
- S2: (XOR, NAND, notA) — Family B, three different rules.
- S3: (XOR, XOR, NOR) — two Family B, one Family A.
- S4: (NOR, NOR, XOR) — two Family A, one Family B.

Controls, neither of which scores a mixed system: m = 2 AND-rule listeners, all-ones whole φ 2.0; three XOR listeners in the listeners-off state, whole φ 0.279328213 (to 1e-9), reproducing `listener_zero_sweep`. Stop as written if either fails.

## Predictions

- H1: S1 whole φ = 0, and the chosen cut isolates A as a single-node part (the other six nodes together).
- H2: S2 whole φ = 3 × log2(16/15) = 0.279328213 (to 1e-6), and the chosen cut isolates P1, P2, and P3 as single-node parts.
- H3: S3 and S4 both have whole φ > 0 (to 1e-9). Isolating A is no longer free, because at least one listener is a NOT of A. No prediction for the exact scores or for which cut is chosen.
