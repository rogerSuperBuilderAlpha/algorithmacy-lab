# Hypotheses: two Family A listeners leave the same directed scores

Fixed before any new directed cut is scored for this forward-looking question, and before any system with two Family A listeners is built or scored for these three directed effect scores. Written 2026-11-30.

## Gap

`later_a_and_swapped_b` supported that a later Family A pair among two different Family B partners has incoming-only effect φ = 0, outgoing-only effect φ = 1, and both-ways effect φ = 1, and that a Family B pair, after swapping rules or in a later place, still has scores 1, 1, and 2. Every official system in that study, and in `hub_dependent_incoming_both`, had at most one Family A listener. This study tests whether those same scores still hold when two Family A listeners are present.

## Peek (disclosed)

This peek looks only at already-run systems. No system with two Family A listeners has been built or scored for these three directed effect scores. In `later_a_and_swapped_b`, a later NOR pair among XOR and NAND, and a last-place not-Pi pair among NAND and not-A, each had incoming-only effect φ = 0 and the other two cuts effect φ = 1. A swapped (XOR, notA) first pair, and a later XOR pair among not-A and NAND, each had scores 1, 1, and 2.

## Derivation (written before any new system is scored)

The current state is listeners-off and all-ones on the platforms and the hub. Each platform is an AND of the hub, the other platforms, and its own listener. That listener is off, so every platform goes off next. The hub is the AND of the current platforms, which are all on, so the hub stays on. The specified next state is therefore all platforms off, hub on, listeners off, with probability 1.

The `later_a_and_swapped_b` argument for a Family A cut said only that the cut listener is Family A (off whenever its own platform is on, no matter what the hub does) and that the platforms and the hub are AND-rules. It did not use how many of the other listeners are Family A. So with two Family A listeners present, the incoming-only cut of one Family A pair still noises nobody (that listener still sees its platform on and stays off; the hub still sees every platform on and stays on), so the forward-looking score is 0. The outgoing-only cut and the both-ways cut each noise only the hub, so each has partitioned probability 1/2 and forward-looking score 1.

The argument for a Family B cut said only that the cut listener is Family B (a NOT of the hub while its platform is on) and that the platforms and the hub are AND-rules. It did not use how many of the other listeners are Family A. So with two Family A listeners present, a Family B pair should still have incoming-only effect φ = 1 (partitioned probability 1/2), outgoing-only effect φ = 1 (partitioned probability 1/2), and both-ways effect φ = 2 (partitioned probability 1/4).

## Systems

All tests are the three directed cuts of one listener-and-platform pair against the rest (incoming-only, outgoing-only, and both ways). No new full partition scan.

(1) k = 3 platforms, listeners (NOR, notPi, XOR). Nodes (P1, P2, P3, A, E1, E2, E3). State (1, 1, 1, 1, 0, 0, 0). Cuts of {P2, E2} against the rest. The later cut listener is Family A (not-Pi); the other Family A listener is NOR at E1; the remaining listener is Family B (XOR).

(2) k = 3 platforms, listeners (NAND, A_and_notPi, NOR). Nodes (P1, P2, P3, A, E1, E2, E3). State (1, 1, 1, 1, 0, 0, 0). Cuts of {P3, E3} against the rest. The later cut listener is a different Family A rule (NOR); the other Family A listener is A-and-not-Pi at E2; the remaining listener is Family B (NAND).

(3) k = 3 platforms, listeners (NOR, XOR, notPi). Nodes (P1, P2, P3, A, E1, E2, E3). State (1, 1, 1, 1, 0, 0, 0). Cuts of {P2, E2} against the rest. The later cut listener is Family B (XOR) among two Family A listeners (NOR and not-Pi).

(4) k = 3 platforms, listeners (notA, NOR, A_and_notPi). Nodes (P1, P2, P3, A, E1, E2, E3). State (1, 1, 1, 1, 0, 0, 0). Cuts of {P1, E1} against the rest. The first-pair cut listener is Family B (not-A) among two later Family A listeners (NOR and A-and-not-Pi).

Controls: m = 2 AND-rule listeners, all-ones whole φ 2.0; the already-run k = 3 system (XOR, NOR, NAND) from `later_a_and_swapped_b`, cuts of {P2, E2}, incoming-only effect φ = 0, outgoing-only effect φ = 1, and both-ways effect φ = 1 (to 1e-9). Stop as written if either fails. The (XOR, NOR, NAND) control is a reproduction, not a new test.

## Predictions

- H1: in system (1), the incoming-only cut of {P2, E2} has effect φ = 0, the outgoing-only cut of that pair has effect φ = 1, and the both-ways cut of that pair has effect φ = 1 (to 1e-9).
- H2: in system (2), the incoming-only cut of {P3, E3} has effect φ = 0, the outgoing-only cut of that pair has effect φ = 1, and the both-ways cut of that pair has effect φ = 1 (to 1e-9).
- H3: in system (3), the incoming-only cut of {P2, E2} has effect φ = 1, the outgoing-only cut of that pair has effect φ = 1, and the both-ways cut of that pair has effect φ = 2 (to 1e-9).
- H4: in system (4), the incoming-only cut of {P1, E1} has effect φ = 1, the outgoing-only cut of that pair has effect φ = 1, and the both-ways cut of that pair has effect φ = 2 (to 1e-9).
