# Findings: two Family A listeners leave the same directed scores

Hypotheses fixed in [hypotheses.md](hypotheses.md) and committed (`ba3bd494e`, branch `study/nov30-topo-batch43`) before any new directed cut was scored for this forward-looking question, and before any system with two Family A listeners was built or scored for these three directed effect scores. PyPhi IIT 4.0 (pin `b78d0e342`).
Controls passed (m = 2 AND-rule listeners, all-ones whole φ 2.0; the already-run k = 3 system (XOR, NOR, NAND) from `later_a_and_swapped_b`, incoming-only effect φ = 0, outgoing-only effect φ = 1, and both-ways effect φ = 1 to 1e-9). The run was done once. The (XOR, NOR, NAND) control was a reproduction and was not counted as a new test.

## Hypotheses

- H1 (k = 3, listeners (NOR, notPi, XOR), cuts of {P2, E2}: incoming-only effect φ = 0, outgoing-only effect φ = 1, both-ways effect φ = 1, to 1e-9): **SUPPORTED**. Incoming-only effect φ = 0.0, partitioned effect Pr = 1.0. Outgoing-only effect φ = 1.0, partitioned effect Pr = 0.5. Both-ways effect φ = 1.0, partitioned effect Pr = 0.5. Specified next state (0, 0, 0, 1, 0, 0, 0). Intact calculation 0.521s; cuts 0.005s.
- H2 (k = 3, listeners (NAND, A_and_notPi, NOR), cuts of {P3, E3}: same effect scores as H1): **SUPPORTED**. Incoming-only effect φ = 0.0, partitioned effect Pr = 1.0. Outgoing-only effect φ = 1.0, partitioned effect Pr = 0.5. Both-ways effect φ = 1.0, partitioned effect Pr = 0.5. Specified next state (0, 0, 0, 1, 0, 0, 0). Intact calculation 0.532s; cuts 0.006s.
- H3 (k = 3, listeners (NOR, XOR, notPi), cuts of {P2, E2}: incoming-only effect φ = 1, outgoing-only effect φ = 1, both-ways effect φ = 2, to 1e-9): **SUPPORTED**. Incoming-only effect φ = 1.0, partitioned effect Pr = 0.5. Outgoing-only effect φ = 1.0, partitioned effect Pr = 0.5. Both-ways effect φ = 2.0, partitioned effect Pr = 0.25. Specified next state (0, 0, 0, 1, 0, 0, 0). Intact calculation 0.532s; cuts 0.006s.
- H4 (k = 3, listeners (notA, NOR, A_and_notPi), cuts of {P1, E1}: same effect scores as H3): **SUPPORTED**. Incoming-only effect φ = 1.0, partitioned effect Pr = 0.5. Outgoing-only effect φ = 1.0, partitioned effect Pr = 0.5. Both-ways effect φ = 2.0, partitioned effect Pr = 0.25. Specified next state (0, 0, 0, 1, 0, 0, 0). Intact calculation 0.544s; cuts 0.005s.

## What this does and does not show

- With two Family A listeners present, a later Family A pair is still free to cut incoming, looking forward: incoming-only effect φ = 0, outgoing-only effect φ = 1, and both-ways effect φ = 1. That held for a middle not-Pi pair next to NOR and XOR, and for a last-place NOR pair next to NAND and A-and-not-Pi.
- A Family B pair among two Family A listeners still has the 1-1-2 scores: a later XOR pair, and a first-pair not-A listener.
- This is still the listeners-off state, AND-rule platforms, and the three directed cuts of one listener-and-platform pair. It does not test three Family A listeners, a listener whose platform reader is not an AND rule, or a full partition scan.

## Reproduce

```
python org_frontier/studies/two_a_listeners_directed/run.py --write
python org_frontier/studies/two_a_listeners_directed/run.py --quick
```
