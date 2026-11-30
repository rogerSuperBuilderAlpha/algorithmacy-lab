# Findings: mixed listener rules in the listeners-off state

Hypotheses fixed in [hypotheses.md](hypotheses.md) and committed (ca9abe51, branch `study/nov30-topo-batch24`) before any mixed-rule system was built or scored. PyPhi IIT 4.0 (pin `b78d0e342`).
Controls passed (m = 2 AND-rule listeners, all-ones whole φ 2.0; three XOR listeners in the listeners-off state, whole φ 0.279328213). The run was done once. Nothing about the mixed systems was looked at before the hypotheses commit.

## Hypotheses

- H1 (mixed Family A, S1: NOR / notPi / A-and-not-Pi): **SUPPORTED**. Whole φ = 0; chosen cut isolates A.
- H2 (mixed Family B, S2: XOR / NAND / notA): **SUPPORTED**. Whole φ = 0.279328213 = 3 × log2(16/15); chosen cut isolates P1, P2, and P3.
- H3 (cross-family S3 and S4 both have whole φ > 0): **REFUTED**. Both scored exactly 0.

| system | rules | whole φ | predicted | chosen cut | tied at the minimum |
|---|---|---:|---|---|---:|
| XOR control | XOR, XOR, XOR | 0.279328 | (control) 0.279328 | isolate P1, P2, P3 | 7 |
| S1 | NOR, notPi, A and not Pi | 0.000000 | 0, isolate A | isolate A | 14 |
| S2 | XOR, NAND, not A | 0.279328 | 0.279328, isolate P1, P2, P3 | isolate P1, P2, P3 | 7 |
| S3 | XOR, XOR, NOR | 0.000000 | > 0 | (A, E1, E2, P1, P2) vs (E3, P3) | 1 |
| S4 | NOR, NOR, XOR | 0.000000 | > 0 | (A, E2, E3, P2, P3) vs (E1, P1) | 4 |

Each scored system has n = 7 and 61,888 partitions. E3 in S3 is the NOR listener; E1 in S4 is a NOR listener.

## After the run (not predicted)

The guess that a Family B listener would stop isolating A from being free was not enough: whole φ was still 0. In both cross-family systems the cheapest cut peeled off a Family A listener together with its own platform (E3+P3 in S3; E1+P1 in S4). S3 (one Family A listener) had a single such cut at the minimum; S4 (two Family A listeners) had four ties. No derivation of that cut, and no claim that every mix containing a Family A listener must score 0, is made here. That is the next study.

## What this does and does not show

- Within one family, mixing the rules does not change the score or the cheapest cut. That part of the f(1,0) split holds on these two mixed systems.
- Across families, the "greater than 0" prediction fails. A zero-cost cut still exists; it is not the isolation of A.
- Only this one state, three listeners, AND-rule platforms, k = 3. Four mixed systems plus the XOR control.
