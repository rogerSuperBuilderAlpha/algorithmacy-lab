# Findings: a later Family A pair stays free incoming, and swapping Family B rules keeps the 1-1-2 scores

Hypotheses fixed in [hypotheses.md](hypotheses.md) and committed (`29de472d3`, branch `study/nov30-topo-batch42`) before any new directed cut was scored for this forward-looking question, and before any system with a Family A listener in a later pair among two different Family B partners was built or scored, and before any swapped-order Family B pair from `hub_dependent_incoming_both` was built or scored. PyPhi IIT 4.0 (pin `b78d0e342`).
Controls passed (m = 2 AND-rule listeners, all-ones whole φ 2.0; the already-run k = 2 system (notA, XOR) from `hub_dependent_incoming_both`, incoming-only effect φ = 1, outgoing-only effect φ = 1, and both-ways effect φ = 2 to 1e-9). The run was done once. The (notA, XOR) control was a reproduction and was not counted as a new test.

## Hypotheses

- H1 (k = 3, listeners (XOR, NOR, NAND), cuts of {P2, E2}: incoming-only effect φ = 0, outgoing-only effect φ = 1, both-ways effect φ = 1, to 1e-9): **SUPPORTED**. Incoming-only effect φ = 0.0, partitioned effect Pr = 1.0. Outgoing-only effect φ = 1.0, partitioned effect Pr = 0.5. Both-ways effect φ = 1.0, partitioned effect Pr = 0.5. Specified next state (0, 0, 0, 1, 0, 0, 0). Intact calculation 0.525s; cuts 0.006s.
- H2 (k = 3, listeners (NAND, notA, notPi), cuts of {P3, E3}: same effect scores as H1): **SUPPORTED**. Incoming-only effect φ = 0.0, partitioned effect Pr = 1.0. Outgoing-only effect φ = 1.0, partitioned effect Pr = 0.5. Both-ways effect φ = 1.0, partitioned effect Pr = 0.5. Specified next state (0, 0, 0, 1, 0, 0, 0). Intact calculation 0.506s; cuts 0.006s.
- H3 (k = 2, listeners (XOR, notA), cuts of {P1, E1}: incoming-only effect φ = 1, outgoing-only effect φ = 1, both-ways effect φ = 2, to 1e-9): **SUPPORTED**. Incoming-only effect φ = 1.0, partitioned effect Pr = 0.5. Outgoing-only effect φ = 1.0, partitioned effect Pr = 0.5. Both-ways effect φ = 2.0, partitioned effect Pr = 0.25. Specified next state (0, 0, 1, 0, 0). Intact calculation 0.024s; cuts 0.004s.
- H4 (k = 3, listeners (notA, XOR, NAND), cuts of {P2, E2}: same effect scores as H3): **SUPPORTED**. Incoming-only effect φ = 1.0, partitioned effect Pr = 0.5. Outgoing-only effect φ = 1.0, partitioned effect Pr = 0.5. Both-ways effect φ = 2.0, partitioned effect Pr = 0.25. Specified next state (0, 0, 0, 1, 0, 0, 0). Intact calculation 0.506s; cuts 0.006s.

## What this does and does not show

- A later Family A pair among two different Family B partners is still free to cut incoming, looking forward: incoming-only effect φ = 0, outgoing-only effect φ = 1, and both-ways effect φ = 1. That held for a middle NOR pair and for a last-place not-Pi pair.
- Swapping two Family B rules, or cutting a later Family B pair among two other different Family B rules, still gives the 1-1-2 scores from `hub_dependent_incoming_both`.
- This is still the listeners-off state, AND-rule platforms, and the three directed cuts of one listener-and-platform pair. It does not test a listener whose platform reader is not an AND rule, the all-zeros fixed point, or a full partition scan.

## Reproduce

```
python org_frontier/studies/later_a_and_swapped_b/run.py --write
python org_frontier/studies/later_a_and_swapped_b/run.py --quick
```
