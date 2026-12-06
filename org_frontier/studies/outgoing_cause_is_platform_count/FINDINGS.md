# Findings: the outgoing cut's backward-looking score is also the number of platforms

Hypotheses fixed in [hypotheses.md](hypotheses.md) and committed (`2d9a1b88`, branch `study/nov30-topo-batch36`) before any five-platform free-cut system was built or scored, and before any outgoing or both-ways cut was scored on a system that uses a platform-and-not-A partner or a NAND or not-A partner at a size other than three platforms. PyPhi IIT 4.0 (pin `b78d0e342`).
Controls passed (m = 2 AND-rule listeners, all-ones whole φ 2.0; the already-run k = 3 S3 system (XOR, XOR, NOR) incoming-only cause φ = 3, raw φ = 0, and effect φ = 0, to 1e-9). The run was done once. The S3 incoming-only control is a reproduction of the already-run system and was not counted as a new test. All tests were the three directed cuts of {P1, E1} against the rest; there was no new full partition scan.

A disclosed peek of already-run two-, three-, and four-platform NOR+XOR systems, written into the hypotheses before the new runs, found that the outgoing-only cut has the same partitioned cause Pr 2^{-k} as the incoming-only cut, and that cutting both ways has partitioned cause Pr 2^{-2k}.

## Hypotheses

- H1 (k = 5, three Family A rules at E1 with XOR partners: outgoing-only cause φ = 5 and both-ways cause φ = 10, to 1e-9): **SUPPORTED** (3 of 3). In each system, incoming-only cause φ was also 5 and effect φ was 0; outgoing-only and both-ways effect φ were 1. Nodes n = 11.
- H2 (k = 3, listeners (NOR, Pi_and_notA, XOR): outgoing-only cause φ = 3 and both-ways cause φ = 6, to 1e-9): **SUPPORTED**. Incoming-only cause φ was also 3; outgoing-only and both-ways effect φ were 1. n = 7.
- H3 (k = 2, listeners (NOR, NAND) and (NOR, notA): outgoing-only cause φ = 2 and both-ways cause φ = 4, to 1e-9): **SUPPORTED** (2 of 2). Incoming-only cause φ was also 2; outgoing-only and both-ways effect φ were 1. n = 5.

## What this does and does not show

- The outgoing-only backward-looking score equals the number of platforms, and cutting both ways doubles that, at five platforms, with a platform-and-not-A partner, and with NAND or not-A partners at two platforms. That matches the derivation: the outgoing cut noises P1 as an input into the other k − 1 platforms and the hub, so k unconstrained inputs and cause φ = k; both ways noises two independent sets of k inputs.
- Only this one state, AND-rule platforms, and the three directed cuts of the Family A pair against the rest. The effect-side score of 1 on the outgoing and both-ways cuts was observed here and in the peek; it was not a registered prediction.

## Reproduce

```
python org_frontier/studies/outgoing_cause_is_platform_count/run.py --write
python org_frontier/studies/outgoing_cause_is_platform_count/run.py --quick
```
