# Hypotheses: looking forward, the outgoing and both-ways cuts cost 1

Fixed before any new directed cut is scored for this forward-looking question, and before any one-platform free-cut system, any all-NAND three-platform free-cut system, any four-platform cut of {P2, E2}, or any six-platform free-cut system is built or scored. Written 2026-11-30.

## Gap

`outgoing_cause_is_platform_count` derived the backward-looking scores of the outgoing-only and both-ways cuts (k and 2k). After those runs, and after the already-run two-, three-, four-, and five-platform free-cut systems, the same outgoing-only and both-ways cuts had effect φ = 1 and partitioned effect Pr 1/2, and the incoming-only cut had effect φ = 0. Those forward-looking numbers were not predicted, and they have not been tested at one or six platforms, with all-NAND listeners, or on the cut of a later pair {P2, E2}.

## Peek (disclosed)

This peek looks only at already-run free-cut systems: two, three, and four platforms, with a NOR listener at E1 and XOR partners, already scored in `cause_scale_with_platforms` and `outgoing_cause_is_platform_count`. No one-platform or six-platform free-cut system has been built. No all-NAND three-platform system has been built. The cut of {P2, E2} has not been scored for this question.

In each of those already-run systems, the specified next state has every platform off, the hub on, and every listener off. The intact effect Forward Pr of that state is 1. The outgoing-only cut of {P1, E1} against the rest has partitioned effect Pr 1/2 and effect φ = 1. Cutting both ways has the same partitioned effect Pr 1/2 and the same effect φ = 1. The incoming-only cut has partitioned effect Pr 1 and effect φ = 0.

## Derivation (written before any new system is scored)

The current state is listeners-off and all-ones on the platforms and the hub. Each platform is an AND of the hub, the other platforms, and its own listener. That listener is off, so every platform goes off next, no matter what the other inputs do. The hub is the AND of the current platforms, which are all on, so the hub stays on. Each listener reads only its own platform and the hub, both currently on, so each leftover Family A or Family B rule in this family stays off. The specified next state is therefore all platforms off, hub on, listeners off, with probability 1.

The outgoing-only cut of {P1, E1} against the rest blocks the links from P1 into the hub and the other platforms. The hub is the AND of all k platforms. After the cut, the hub's input from P1 is unconstrained, and the other k − 1 platforms are still seen as on, so the hub is on with probability 1/2. Every platform still goes off, because each still reads its own off listener (or, for P1, its own off listener, whose incoming links are not blocked by an outgoing-only cut). The other listeners do not read P1, so they stay off. The only specified-on person whose next value is noised is the hub, so the partitioned probability of the specified next state is 1/2, and the forward-looking score is 1.

Cutting both ways also blocks P1 into the hub, so the same 1/2 and the same score of 1. The incoming-only cut does not block P1 into the hub, so the hub stays certain and the forward-looking score is 0.

This argument uses only that the platforms and the hub are AND-rules, that every platform has its own off listener in its AND, and that listeners read only their own platform and the hub. It does not use the number of platforms, which listener rule is used, or whether the cut pair is {P1, E1} or a later pair {Pi, Ei}: cutting the outgoing links of any one platform still noises exactly one input into the hub. So it should hold at one platform, at six platforms if that system is computable, with all-NAND listeners, and on the cut of {P2, E2}.

## Computability

A six-platform free-cut system has 13 people. Only the three directed cuts are scored, but the intact system information may be slow. If that intact calculation does not return in 30 minutes, H3 is marked not computable and is not counted as a test. The one-platform, all-NAND, and {P2, E2} systems are small and are scored in any case.

## Systems

All tests are the three directed cuts of one listener-and-platform pair against the rest (incoming-only, outgoing-only, and both ways). No new full partition scan.

(1) k = 1 platform, one NOR listener. Nodes (P1, A, E1). State (1, 1, 0). Cuts of {P1, E1} against the rest.

(2) k = 3 platforms, listeners (NAND, NAND, NAND). Nodes (P1, P2, P3, A, E1, E2, E3). State (1, 1, 1, 1, 0, 0, 0). Cuts of {P1, E1} against the rest.

(3) k = 4 platforms, listeners (NOR, XOR, XOR, XOR). Nodes (P1, P2, P3, P4, A, E1, E2, E3, E4). State (1, 1, 1, 1, 1, 0, 0, 0, 0). Cuts of {P2, E2} against the rest, not of {P1, E1}.

(4) k = 6 platforms, listeners (NOR, XOR, XOR, XOR, XOR, XOR). Nodes (P1..P6, A, E1..E6). State (1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0). Cuts of {P1, E1} against the rest, if computable as above.

Controls: m = 2 AND-rule listeners, all-ones whole φ 2.0; the already-run k = 3 S3 system (XOR, XOR, NOR) incoming-only cause φ = 3, raw φ = 0, and effect φ = 0 (to 1e-9). Stop as written if either fails. The S3 incoming-only control is a reproduction, not a new test.

## Predictions

- H1: in system (1), the outgoing-only and both-ways cuts have effect φ = 1, and the incoming-only cut has effect φ = 0 (to 1e-9).
- H2: in system (2), the outgoing-only and both-ways cuts have effect φ = 1, and the incoming-only cut has effect φ = 0 (to 1e-9).
- H3: in system (3), the outgoing-only and both-ways cuts of {P2, E2} have effect φ = 1, and the incoming-only cut of that pair has effect φ = 0 (to 1e-9).
- H4: if system (4) is computable, the outgoing-only and both-ways cuts have effect φ = 1, and the incoming-only cut has effect φ = 0 (to 1e-9). If it is not computable, H4 is not counted as a test.
