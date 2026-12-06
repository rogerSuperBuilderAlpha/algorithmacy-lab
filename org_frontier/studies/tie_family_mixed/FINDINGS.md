# Findings: the tie-family rule on mixed listener rules

Hypotheses fixed in [hypotheses.md](hypotheses.md) and committed (9156cfd5, branch `study/nov28-topo-batch18`) before any mixed-rule system was scored. PyPhi IIT 4.0 (pin `b78d0e342`).
Control passed (m = 2 AND-rule listeners, all-ones whole φ 2.0). The run was done once; nothing was seen before it. As a builder check, the all-OR case of the new system builder gives the same TPM as `a_copy_listener_cuts` with and without E4.

## Hypotheses

- H1 (whole φ = 0.415037 × number of OR listeners): **SUPPORTED** in all five systems.
- H2 (number of partitions at the minimum normalized φ is 2^r − 1): **SUPPORTED** in all five systems.
- H3 (chosen cut isolates exactly the OR listeners): **SUPPORTED** in all five systems.

| listener rules (E1, E2, E3) | A-copy E4 | nodes | partitions | at the minimum | min normalized φ | whole φ |
|---|---|---:|---:|---:|---:|---:|
| AND, AND, OR | no | 7 | 61888 | 1 | 0.069173 | 0.415037 |
| OR, AND, AND | no | 7 | 61888 | 1 | 0.069173 | 0.415037 |
| AND, OR, OR | no | 7 | 61888 | 3 | 0.069173 | 0.830075 |
| AND, AND, OR | yes | 8 | 510313 | 1 | 0.059291 | 0.415037 |
| AND, OR, OR | yes | 8 | 510313 | 3 | 0.059291 | 0.830075 |

## What this does and does not show

- The rule survives five systems it was not fitted on, including the position of the OR listener (E3 first or E1 first) and the A-copying listener.
- Every system tested has at least one OR-rule listener, so the winning family was always the OR listeners. The other branch (no OR listener, E4 ties with the AND listeners at cost 1) is only supported by the earlier four-system fit, not by this study.
- Only the all-ones state, reader P1, and two rules. Still not derived from first principles: why an AND listener's cheapest cut costs 1 and an OR listener's costs log2(4/3).
