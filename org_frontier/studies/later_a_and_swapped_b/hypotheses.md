# Hypotheses: a later Family A pair stays free incoming, and swapping Family B rules keeps the 1-1-2 scores

Fixed before any new directed cut is scored for this forward-looking question, and before any system with a Family A listener in a later pair among two different Family B partners is built or scored, and before any swapped-order Family B pair from `hub_dependent_incoming_both` is built or scored. Written 2026-11-30.

## Gap

`hub_dependent_incoming_both` supported that, looking forward, a Family B cut listener has incoming-only effect φ = 1, outgoing-only effect φ = 1, and both-ways effect φ = 2. Its official systems cut a first-pair not-A listener next to XOR, or a later not-A pair next to NOR and XOR, but they did not swap the order of two Family B rules, and they did not cut a later Family A pair. `why_peel_cut_free` already found that a Family A pair is free to cut incoming when the other two listeners share one Family B rule, including later placements next to two XOR partners. `mixed_family_b_partners` put the Family A listener only at E1. So a later Family A pair among two *different* Family B partners has not been scored, and the 1-1-2 Family B scores have not been tested after swapping the two Family B rules.

## Peek (disclosed)

This peek looks only at already-run systems. No later Family A pair among two different Family B partners has been built. No swapped-order two-platform (XOR, notA) system has been scored for this forward-looking question. No three-platform later-pair cut of a Family B listener among two other different Family B rules has been scored for these three directed effect scores.

In `hub_dependent_incoming_both`, every official Family B cut had incoming-only effect φ = 1, outgoing-only effect φ = 1, and both-ways effect φ = 2. In `why_peel_cut_free`, a Family A pair (including later placements next to two XOR partners) had incoming-only effect φ = 0, and the other two directed cuts had raw φ > 0. Those peels were not scored here as new tests.

## Derivation (written before any new system is scored)

The current state is listeners-off and all-ones on the platforms and the hub. Each platform is an AND of the hub, the other platforms, and its own listener. That listener is off, so every platform goes off next. The hub is the AND of the current platforms, which are all on, so the hub stays on. The specified next state is therefore all platforms off, hub on, listeners off, with probability 1.

Family A listeners (NOR, not-Pi, and A-and-not-Pi) are off whenever their own platform is on, no matter what the hub does. The incoming-only cut of a later Family A pair {Pi, Ei} blocks the hub's link into Ei and does not block Pi's link into the hub. The hub still sees every platform on, so it stays on. Ei still sees its own platform on (that link is inside the pair), so it stays off for sure. Pi still reads its own off listener, so it still goes off. The other platforms still go off, and the other listeners are not cut off from the hub or from their own platforms. Nobody specified-off is noised, so the partitioned probability of the specified next state is 1, and the forward-looking score is 0.

The outgoing-only cut of that same Family A pair blocks Pi into the hub but leaves Ei seeing the hub and its platform. The hub is then on with probability 1/2, and Ei still stays off because its platform is on. Only the hub is noised, so the partitioned probability is 1/2 and the forward-looking score is 1. Cutting both ways also blocks the hub into Ei, but Ei still sees its platform on and stays off, so the partitioned probability is still 1/2 and the both-ways score is 1. This argument uses only that the cut listener is Family A and that the platforms and the hub are AND-rules. It does not use which Family A rule is used, which Family B rules the other listeners use, or whether those other two Family B rules are the same as each other.

Family B listeners (NAND, XOR, not-A, and platform-and-not-A) are off when their platform and the hub are on, and on when their platform is on and the hub is off. So while the cut listener still sees its own platform on, its next value is a NOT of the hub. The `hub_dependent_incoming_both` argument already said that this does not use which Family B rule is used, or whether the cut pair is the first one or a later one. Swapping the order of two Family B rules, or cutting a later Family B pair among two other different Family B rules, should therefore still have incoming-only effect φ = 1 (partitioned probability 1/2), outgoing-only effect φ = 1 (partitioned probability 1/2), and both-ways effect φ = 2 (partitioned probability 1/4).

## Systems

All tests are the three directed cuts of one listener-and-platform pair against the rest (incoming-only, outgoing-only, and both ways). No new full partition scan.

(1) k = 3 platforms, listeners (XOR, NOR, NAND). Nodes (P1, P2, P3, A, E1, E2, E3). State (1, 1, 1, 1, 0, 0, 0). Cuts of {P2, E2} against the rest. The later cut listener is Family A (NOR); the other two listeners are two different Family B rules.

(2) k = 3 platforms, listeners (NAND, notA, notPi). Nodes (P1, P2, P3, A, E1, E2, E3). State (1, 1, 1, 1, 0, 0, 0). Cuts of {P3, E3} against the rest. The later cut listener is a different Family A rule (not-Pi); the other two listeners are two different Family B rules.

(3) k = 2 platforms, listeners (XOR, notA). Nodes (P1, P2, A, E1, E2). State (1, 1, 1, 0, 0). Cuts of {P1, E1} against the rest. This swaps the two Family B rules from official system (2) of `hub_dependent_incoming_both`, which was (notA, XOR) with cuts of {P1, E1}.

(4) k = 3 platforms, listeners (notA, XOR, NAND). Nodes (P1, P2, P3, A, E1, E2, E3). State (1, 1, 1, 1, 0, 0, 0). Cuts of {P2, E2} against the rest. The later cut listener is Family B (XOR), among two other different Family B rules.

Controls: m = 2 AND-rule listeners, all-ones whole φ 2.0; the already-run k = 2 system (notA, XOR) from `hub_dependent_incoming_both`, cuts of {P1, E1}, incoming-only effect φ = 1, outgoing-only effect φ = 1, and both-ways effect φ = 2 (to 1e-9). Stop as written if either fails. The (notA, XOR) control is a reproduction, not a new test.

## Predictions

- H1: in system (1), the incoming-only cut of {P2, E2} has effect φ = 0, the outgoing-only cut of that pair has effect φ = 1, and the both-ways cut of that pair has effect φ = 1 (to 1e-9).
- H2: in system (2), the incoming-only cut of {P3, E3} has effect φ = 0, the outgoing-only cut of that pair has effect φ = 1, and the both-ways cut of that pair has effect φ = 1 (to 1e-9).
- H3: in system (3), the incoming-only cut of {P1, E1} has effect φ = 1, the outgoing-only cut of that pair has effect φ = 1, and the both-ways cut of that pair has effect φ = 2 (to 1e-9).
- H4: in system (4), the incoming-only cut of {P2, E2} has effect φ = 1, the outgoing-only cut of that pair has effect φ = 1, and the both-ways cut of that pair has effect φ = 2 (to 1e-9).
