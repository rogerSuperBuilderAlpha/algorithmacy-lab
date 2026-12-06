# Findings: the per-listener cost derivation

Hypotheses fixed in [hypotheses.md](hypotheses.md) and committed (f60c06df, branch `study/nov28-topo-batch19`) before any system with a new listener rule was scored. PyPhi IIT 4.0 (pin `b78d0e342`).
Control passed (m = 2 AND-rule listeners, all-ones whole φ 2.0). The run was done once; nothing was seen before it.

## Hypotheses

- H1 (no-OR branch: 3.0, 3.0, 4.0): **SUPPORTED**.
- H2 (three-input OR listener: log2(8/7) = 0.192645): **SUPPORTED**; the run gives 0.192645078.
- H3 (the chosen cut isolates every listener in S1, S2, S3 and only E1 in S4): **SUPPORTED**.

| system | listener rules (E1, E2, E3) | copy | nodes | at the minimum | min normalized φ | whole φ |
|---|---|---|---:|---:|---:|---:|
| S1 | AND, AND, XNOR | no | 7 | 9 | 0.166667 | 3.000000 |
| S2 | XNOR, XNOR, XNOR | no | 7 | 17 | 0.166667 | 3.000000 |
| S3 | AND, XNOR, XNOR | yes | 8 | 25 | 0.142857 | 4.000000 |
| S4 | OR3 (reads P1, A, P2), AND, AND | no | 7 | 1 | 0.032108 | 0.192645 |

(No prediction was made about the number of tied partitions; it is listed for the record.)

## What this does and does not show

- The costs have a derivation, and it made three kinds of correct prediction: the XNOR cost (1, same as AND), the copy cost (1), and a new quantitative value (log2(8/7) for a three-input OR) that no earlier run contained.
- It does not prove the derivation: the argument is the effect side of a cut that isolates a listener, and I did not read the individual cut values to check each step. The match is on whole φ and on the chosen cut.
- Only the all-ones state, listeners reading P_i and A (or P_i, A, P2), reader P1 for the copy, and AND-rule platforms.
