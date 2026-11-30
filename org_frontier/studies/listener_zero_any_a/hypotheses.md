# Hypotheses: is one Family A listener enough to make the listeners-off score zero?

Fixed before any new one-A-plus-two-B system is scored. Written 2026-11-30.

## Gap

`listener_zero_families` supported the within-family half of the f(1,0) split and refuted the claim that a cross-family mix must score greater than 0. After that run, both cross-family systems (XOR/XOR/NOR and NOR/NOR/XOR) scored 0, and the cheapest cut peeled a Family A listener off with its own platform. That cut was not predicted. This study is the first test of it: one Family A listener and two Family B (XOR) listeners, with the Family A rule and its position varied. No system below, other than the two already reported, was built or scored before these predictions were written.

## Derivation (written before any run)

Same model and listeners-off state as `listener_zero_families`. Family A (f(1,0) = 0): while its platform is on, the listener ignores A and stays off. Family B (f(1,0) = 1): while its platform is on, the listener is a NOT of A. In the two cross-family systems already scored, a free cut existed that set off one Family A listener together with its own platform, leaving the Family B listeners with A and the other platforms. If that cut is available whenever a Family A listener is present, then one such listener is enough for whole φ = 0, regardless of which Family A rule it uses and which of the three listener slots it occupies.

This extends an after-the-fact cut from two systems. It can fail if some Family A rules or placements do not admit that cut, or if a cheaper positive cut appears.

## Systems

Nine systems of three listeners in the listeners-off state, all 61,888 partitions scored with `new_big_phi.evaluate_partition`; reported value = PyPhi's choice. The two Family B listeners are always XOR. The Family A listener is NOR, notPi, or A_and_notPi, placed as E1, E2, or E3 (the other two slots are XOR).

Controls, neither of which is a new one-A system: m = 2 AND-rule listeners, all-ones whole φ 2.0; three XOR listeners in the listeners-off state, whole φ 0.279328213 (to 1e-9). Stop as written if either fails. The already-reported S3 (XOR, XOR, NOR) is one of the nine (A = NOR at E3) and is included as a reproduction, not as a new test.

## Predictions

- H1: all nine systems have whole φ = 0 (to 1e-9).
- H2: in each of the nine, the chosen cut has exactly two parts, one of which is the Family A listener together with its own platform (E1+P1, E2+P2, or E3+P3 according to placement) and nothing else.
- No prediction about the number of tied partitions.
