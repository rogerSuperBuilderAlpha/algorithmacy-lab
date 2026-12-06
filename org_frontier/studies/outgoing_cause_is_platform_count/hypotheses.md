# Hypotheses: the outgoing cut's backward-looking score is also the number of platforms

Fixed before any five-platform free-cut system is built or scored, and before any outgoing or both-ways cut is scored on a system that uses a platform-and-not-A partner or a NAND or not-A partner at a size other than three platforms. Written 2026-11-30.

## Gap

`cause_scale_with_platforms` derived the incoming-only cause score as the number of platforms, and tested that at two and four platforms. After those runs, and after `mixed_family_b_partners`, the outgoing-only cut had the same cause score and cutting both ways had twice that score. Those outgoing and both-ways numbers were not predicted. They were also not tested at five platforms, or with a platform-and-not-A partner, or with NAND or not-A partners at a size other than three.

## Peek (disclosed)

This peek looks only at already-run free-cut systems: two, three, and four platforms, with a NOR listener at E1 and XOR partners. No five-platform system has been built. No outgoing or both-ways cut has been scored for this question on a platform-and-not-A, NAND, or not-A partner except the already-published post-hoc k = 3 mixed Family B cases, which are not re-used as tests.

In each of those already-run systems, the specified previous state is all-ones, and the intact cause Forward Pr of that state is 1. The incoming-only cut of {P1, E1} against the rest has partitioned cause Pr 2^{-k} and cause φ = k, as already published. The outgoing-only cut of the same parts has the same partitioned cause Pr 2^{-k} and the same cause φ = k. Cutting both ways has partitioned cause Pr 2^{-2k} and cause φ = 2k. The outgoing and both-ways cuts have effect φ = 1 (partitioned effect Pr 1/2); the incoming-only cut has effect φ = 0.

## Derivation (written before any new system is scored)

The specified previous state is all-ones, so every platform and the hub were on. Each of the other k − 1 platforms, and the hub, is an AND that reads P1. The outgoing-only cut blocks the links from P1 into those k people, so each of those k AND-rules has an unconstrained input. The chance that all k of those unconstrained inputs were on is 2^{-k}, and the cause score is k. The incoming-only cut already noised k unconstrained inputs the other way (the k rest inputs into P1), with the same 2^{-k}. Cutting both ways noises both sets of k inputs, and those two sets are independent, so the partitioned cause Pr is 2^{-2k} and the cause score is 2k.

This argument uses only that the platforms are AND-rules and that the hub is the AND of the platforms. It does not use which Family A rule sits at E1, or which Family B rule the other listeners use. So it should hold at five platforms, with a platform-and-not-A partner, and with NAND or not-A partners at two platforms.

## Systems

All tests are the three directed cuts of {P1, E1} against the rest (incoming-only, outgoing-only, and both ways). No new full partition scan.

(1) k = 5 platforms, listeners (NOR, XOR, XOR, XOR, XOR), (notPi, XOR, XOR, XOR, XOR), and (A_and_notPi, XOR, XOR, XOR, XOR). Nodes (P1..P5, A, E1..E5). State (1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0). r, in the leftover-unit sense, is not used here. Each of the three systems is evaluated on the three directed cuts only.

(2) k = 3 platforms, listeners (NOR, Pi_and_notA, XOR). Nodes (P1, P2, P3, A, E1, E2, E3). State (1, 1, 1, 1, 0, 0, 0). Three directed cuts only.

(3) k = 2 platforms, listeners (NOR, NAND) and (NOR, notA). Nodes (P1, P2, A, E1, E2). State (1, 1, 1, 0, 0). Three directed cuts only.

Controls: m = 2 AND-rule listeners, all-ones whole φ 2.0; the already-run k = 3 S3 system (XOR, XOR, NOR) incoming-only cause φ = 3, raw φ = 0, and effect φ = 0 (to 1e-9). Stop as written if either fails. The S3 incoming-only control is a reproduction, not a new test.

## Predictions

- H1: in each of the three systems in (1), the outgoing-only directed cut has cause φ = 5 and the both-ways cut has cause φ = 10 (to 1e-9).
- H2: in system (2), the outgoing-only directed cut has cause φ = 3 and the both-ways cut has cause φ = 6 (to 1e-9).
- H3: in each of the two systems in (3), the outgoing-only directed cut has cause φ = 2 and the both-ways cut has cause φ = 4 (to 1e-9).
