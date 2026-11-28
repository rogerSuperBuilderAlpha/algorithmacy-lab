# Findings: the eight-node sweep

Hypotheses fixed in [hypotheses.md](hypotheses.md) and committed (31553972, branch `study/nov28-topo-batch15`) before any non-all-ones eight-node state was analysed.
PyPhi IIT 4.0 (pin `b78d0e342`). Control passed (m = 2 AND-rule listeners, all-ones whole φ 2.0). The full run was done once; nothing was seen before it.

## Hypotheses

- H1 (all-ones is the largest, 4.000000 and 1.660150): **SUPPORTED**.
- H2 (all-ones is the only state with whole φ > 0, 1 of 19, for each rule): **SUPPORTED**; the other 18 states of each rule give exactly 0.000000.

| listener rule | reachable states | positive states | largest whole φ | state |
|---|---:|---:|---:|---|
| AND | 19 | 1 | 4.000000 | 11111111 |
| OR | 19 | 1 | 1.660150 | 11111111 |

## What this does and does not show

- It closes the caveat in `listeners_matching_four`: for the second-listener-on-P1 placement the all-ones value is the whole-system maximum over reachable states, so "whole Φ" there is 4.0 and 1.660150.
- Whole φ here is the full eight-node system only; the subsystem search (is the whole system the strongest part?) was not run at eight nodes.
- The A-placed listener (zero) and the reader variants were measured in the all-ones state only; they are not swept.
