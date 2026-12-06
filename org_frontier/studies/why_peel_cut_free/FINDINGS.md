# Findings: why peeling an ignore-listener off with its platform costs nothing

Hypotheses fixed in [hypotheses.md](hypotheses.md) and committed (`b2668767`, branch `study/nov30-topo-batch26`) before any new directed-cut measurement or any non-XOR Family B system was scored. PyPhi IIT 4.0 (pin `b78d0e342`).
Controls passed (m = 2 AND-rule listeners, all-ones whole φ 2.0; S3 incoming-only raw φ 0, the other two directions raw φ 1). The run was done once. The already-inspected S3 directed cuts reproduced and were not counted as a new H1 test.

## Hypotheses

- H1 (in each of the eight remaining one-A-plus-two-XOR systems, only the incoming-only directed cut of {Pi, Ei} | rest has raw φ = 0 and effect φ = 0; the other two have raw φ > 0): **SUPPORTED** (8 of 8).
- H2 (nine new systems with Family B partners NAND, not-A, or Pi-and-not-A have whole φ = 0): **SUPPORTED** (9 of 9).
- H3 (in each of those nine, the chosen parts are E1+P1 | rest, and the incoming-only directed version has raw φ = 0): **SUPPORTED** (9 of 9).

Each new system in (2) has n = 7 and 61,888 partitions. In every H1 and H2/H3 case the incoming-only raw φ and effect φ were 0, and each of the other two directed versions had raw φ = 1. Each full scan had exactly one partition at the minimum.

## What this does and does not show

- The free cut is one-way: it blocks what the rest writes to the Family A listener and its platform, and leaves what that pair writes to the rest.
- That is free because, in this state, the pair's next values do not use anyone else, so the whole next state is unchanged (effect φ = 0).
- The same free incoming cut, and whole φ = 0, also holds when the other two listeners are NAND, not-A, or Pi-and-not-A, not only XOR.
- Only this one state, AND-rule platforms, k = 3, and one Family A listener at a time. The backward-looking (cause) part of the free cut was 3 in the S3 peek and was not predicted.
