# Findings: two different Family B partners still leave the ignore-listener cut free

Hypotheses fixed in [hypotheses.md](hypotheses.md) and committed (`077348e2`, branch `study/nov30-topo-batch29`) before any system whose two Family B listeners use different rules was built or scored. PyPhi IIT 4.0 (pin `b78d0e342`).
Controls passed (m = 2 AND-rule listeners, all-ones whole φ 2.0; S3 incoming-only cause φ 3, raw φ 0, effect φ 0). The run was done once. The S3 directed cuts reproduced and were not counted as a new test.

## Hypotheses

- H1 (all nine mixed Family B systems have whole φ = 0, to 1e-9): **SUPPORTED** (9 of 9).
- H2 (in each of those nine, the chosen cut has exactly two parts, one of which is E1+P1 and nothing else, and the incoming-only directed version has raw φ = 0, effect φ = 0, and cause φ = 3, to 1e-9): **SUPPORTED** (9 of 9). Each full scan (n = 7, 61,888 partitions) had exactly one partition at the minimum.

## What this does and does not show

- The free incoming peel of the Family A pair, whole φ = 0, and cause φ = 3, do not require the other two listeners to share a Family B rule. This held for the pairs (XOR, NAND), (XOR, not-A), and (NAND, not-A), with each of the three Family A rules at E1.
- Only this one state, AND-rule platforms, k = 3, and one Family A listener at E1. The Pi-and-not-A rule was not used as a mixed partner. After the run, the outgoing-only cut had cause φ = 3 and cutting both ways had cause φ = 6 in all nine systems, matching the already-noted post-hoc pattern; those were not predicted here.
