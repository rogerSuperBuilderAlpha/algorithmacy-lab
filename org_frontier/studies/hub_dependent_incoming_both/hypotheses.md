# Hypotheses: looking forward, a hub-dependent listener costs 1 incoming and 2 both ways

Fixed before any new directed cut is scored for this forward-looking question, and before any one-platform NAND free-cut system, any two-platform not-A free-cut system, any three-platform platform-and-not-A free-cut system, or any four-platform not-A cut of {P2, E2} is built or scored. Written 2026-11-30.

## Gap

`outgoing_effect_is_one` supported that the outgoing-only forward-looking score is 1, and refuted the claim that the incoming-only score is always 0 and the both-ways score is always 1. After that run: an incoming cut also noises the hub's link into the cut listener. A NOR listener that already sees its platform on stays off no matter what the hub does, so incoming-only still scores 0 and both-ways still scores 1. A NAND or XOR listener in the same situation is off only half the time, so incoming-only scores 1 and both-ways scores 2. That dependence was not in the pre-registered derivation, and it has not been tested on the other leftover Family B rules (not-A and platform-and-not-A), on a one-platform NAND system, or on a later pair whose listener is not-A.

## Peek (disclosed)

This peek looks only at already-run free-cut systems from `outgoing_effect_is_one`. No one-platform NAND system has been built. No not-A or platform-and-not-A system has been scored for this forward-looking question. No four-platform cut of {P2, E2} with a not-A listener at E2 has been scored.

In the already-run three-platform all-NAND system, cuts of {P1, E1} had outgoing-only effect φ = 1 and partitioned effect Pr 1/2, incoming-only effect φ = 1 and partitioned effect Pr 1/2, and both-ways effect φ = 2 and partitioned effect Pr 1/4. In the already-run four-platform system with listeners (NOR, XOR, XOR, XOR), the same three scores were seen on the cut of {P2, E2}. In the already-run one-platform NOR system, incoming-only effect φ was 0 and both-ways effect φ was 1. The six-platform free-cut intact calculation was not computable and is not used here.

## Derivation (written before any new system is scored)

The current state is listeners-off and all-ones on the platforms and the hub. Each platform is an AND of the hub, the other platforms, and its own listener. That listener is off, so every platform goes off next. The hub is the AND of the current platforms, which are all on, so the hub stays on. The specified next state is therefore all platforms off, hub on, listeners off, with probability 1.

Leftover Family B listeners (NAND, XOR, not-A, and platform-and-not-A) are off when their platform and the hub are on, and on when their platform is on and the hub is off. So while the cut listener still sees its own platform on, its next value is a NOT of the hub.

The incoming-only cut of {Pi, Ei} against the rest blocks the hub's link into Ei, and does not block Pi's link into the hub. The hub still sees every platform on, so it stays on. Ei no longer sees a certain hub, so with Pi on it is off with probability 1/2. Pi still reads its own off listener (that link is inside the pair, so it is not blocked), and an AND with an off listener is off no matter what the other inputs do, so Pi still goes off. The other platforms still go off, and the other listeners are not cut off from the hub or from their own platforms, so they stay off. The only specified-off person whose next value is noised is Ei, so the partitioned probability of the specified next state is 1/2, and the forward-looking score is 1.

Cutting both ways also blocks Pi into the hub. The hub is then on with probability 1/2, and Ei is independently off with probability 1/2, so the partitioned probability is 1/4 and the forward-looking score is 2. The outgoing-only cut blocks Pi into the hub but leaves Ei seeing the hub on, so only the hub is noised, the partitioned probability is 1/2, and the forward-looking score is 1.

This argument uses only that the platforms and the hub are AND-rules, that every platform has its own off listener in its AND, and that the cut listener is Family B, so its next value is a NOT of the hub while its platform is on. It does not use the number of platforms, which Family B rule is used, or whether the cut pair is {P1, E1} or a later pair {Pi, Ei}.

## Systems

All tests are the three directed cuts of one listener-and-platform pair against the rest (incoming-only, outgoing-only, and both ways). No new full partition scan.

(1) k = 1 platform, one NAND listener. Nodes (P1, A, E1). State (1, 1, 0). Cuts of {P1, E1} against the rest.

(2) k = 2 platforms, listeners (notA, XOR). Nodes (P1, P2, A, E1, E2). State (1, 1, 1, 0, 0). Cuts of {P1, E1} against the rest.

(3) k = 3 platforms, listeners (Pi_and_notA, Pi_and_notA, Pi_and_notA). Nodes (P1, P2, P3, A, E1, E2, E3). State (1, 1, 1, 1, 0, 0, 0). Cuts of {P1, E1} against the rest.

(4) k = 4 platforms, listeners (NOR, notA, XOR, XOR). Nodes (P1, P2, P3, P4, A, E1, E2, E3, E4). State (1, 1, 1, 1, 1, 0, 0, 0, 0). Cuts of {P2, E2} against the rest, not of {P1, E1}.

Controls: m = 2 AND-rule listeners, all-ones whole φ 2.0; the already-run k = 3 all-NAND system from `outgoing_effect_is_one`, incoming-only effect φ = 1, outgoing-only effect φ = 1, and both-ways effect φ = 2 (to 1e-9). Stop as written if either fails. The all-NAND control is a reproduction, not a new test.

## Predictions

- H1: in system (1), the incoming-only cut has effect φ = 1, the outgoing-only cut has effect φ = 1, and the both-ways cut has effect φ = 2 (to 1e-9).
- H2: in system (2), the incoming-only cut has effect φ = 1, the outgoing-only cut has effect φ = 1, and the both-ways cut has effect φ = 2 (to 1e-9).
- H3: in system (3), the incoming-only cut has effect φ = 1, the outgoing-only cut has effect φ = 1, and the both-ways cut has effect φ = 2 (to 1e-9).
- H4: in system (4), the incoming-only cut of {P2, E2} has effect φ = 1, the outgoing-only cut of that pair has effect φ = 1, and the both-ways cut of that pair has effect φ = 2 (to 1e-9).
