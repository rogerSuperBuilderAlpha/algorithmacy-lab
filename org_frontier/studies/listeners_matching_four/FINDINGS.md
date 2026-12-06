# Findings: a fourth listener

Hypotheses fixed in [hypotheses.md](hypotheses.md) and committed (ce6d4729, branch `study/nov28-topo-batch11`) before the eight-node runs. PyPhi IIT 4.0
(pin `b78d0e342`). Control passed (m = 2 AND-rule listeners, all-ones whole φ 2.0). The full run was done once; nothing was seen before it.

## Hypotheses

- H1 (second listener on P1, AND rule: 4.0): **SUPPORTED**, 4.000000.
- H2 (second listener on P1, OR rule: 4·log2(4/3) = 1.660150): **SUPPORTED**, 1.660150.
- H3 (listener of A adds the AND-rule step 1.0: 4.0 with AND-rule E1..E3, 2.245112 with OR-rule E1..E3): **REFUTED**, both are 0.000000.

| fourth listener | E1..E3 rule | whole φ, all-ones state |
|---|---|---:|
| second listener on P1 (P1 reads it) | AND | 4.000000 |
| second listener on P1 (P1 reads it) | OR | 1.660150 |
| listener of A (nobody reads it) | AND | 0.000000 |
| listener of A (nobody reads it) | OR | 0.000000 |

## Scope and caveats

- Only the all-ones state at eight nodes. For m = 1, 2, 3 the maximum over reachable states was in the all-ones state, but I did not check that at m = 4. The
  quantity is the all-ones whole φ, not "whole Φ" as a maximum over states.
- In both placements the listener rule for E4 is AND/OR(P1, A) or A; for the A placement AND and OR are the same function, so the two A rows differ only in E1..E3.
- The listener of A is read by no node, while every other listener is read by its platform. That wiring difference is a likely reason for the zero, **not tested here**:
  I did not run a variant in which something reads the A listener. This is an untested explanation, not a finding.
- Wiring note (applies to `listeners_matching_own_rule` too): in these systems each platform Pi also reads its own listener Ei, so the listeners
  are part of the platforms' rules, not passive watchers. The merged post for that study did not say so.
