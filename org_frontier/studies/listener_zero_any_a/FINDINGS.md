# Findings: one Family A listener in the listeners-off state

Hypotheses fixed in [hypotheses.md](hypotheses.md) and committed (9177e195, branch `study/nov30-topo-batch25`) before any new one-A-plus-two-B system was built or scored. PyPhi IIT 4.0 (pin `b78d0e342`).
Controls passed (m = 2 AND-rule listeners, all-ones whole φ 2.0; three XOR listeners in the listeners-off state, whole φ 0.279328213). The run was done once. The already-reported S3 (XOR, XOR, NOR) is one of the nine and reproduced exactly.

## Hypotheses

- H1 (all nine systems have whole φ = 0): **SUPPORTED** (9 of 9).
- H2 (chosen cut is the Family A listener with its own platform): **SUPPORTED** (9 of 9).

| Family A rule | placement | whole φ | chosen cut | ties |
|---|---|---:|---|---:|
| NOR | E1 | 0 | E1+P1 | 1 |
| not Pi | E1 | 0 | E1+P1 | 1 |
| A and not Pi | E1 | 0 | E1+P1 | 1 |
| NOR | E2 | 0 | E2+P2 | 1 |
| not Pi | E2 | 0 | E2+P2 | 1 |
| A and not Pi | E2 | 0 | E2+P2 | 1 |
| NOR | E3 | 0 | E3+P3 | 1 |
| not Pi | E3 | 0 | E3+P3 | 1 |
| A and not Pi | E3 | 0 | E3+P3 | 1 |

Each scored system has n = 7 and 61,888 partitions. The two Family B listeners were XOR in every system.

## What this does and does not show

- One Family A listener is enough for whole φ = 0 in this state, for every Family A rule and every listener slot, when the other two listeners are XOR.
- In every case the cheapest cut is exactly that Family A listener together with its own platform, and only one partition ties at the minimum.
- Only this one state, AND-rule platforms, k = 3, and XOR as the Family B partner. Other Family B rules, and a derivation of why the cut is free, are not tested here.
