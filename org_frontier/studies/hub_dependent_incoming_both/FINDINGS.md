# Findings: looking forward, a hub-dependent listener costs 1 incoming and 2 both ways

Hypotheses fixed in [hypotheses.md](hypotheses.md) and committed (`a6c4231d3`, branch `study/nov30-topo-batch40`) before any new directed cut was scored for this forward-looking question, and before any one-platform NAND free-cut system, any two-platform not-A free-cut system, any three-platform platform-and-not-A free-cut system, or any four-platform not-A cut of {P2, E2} was built or scored. PyPhi IIT 4.0 (pin `b78d0e342`).
Controls passed (m = 2 AND-rule listeners, all-ones whole φ 2.0; the already-run k = 3 all-NAND system from `outgoing_effect_is_one`, incoming-only effect φ = 1, outgoing-only effect φ = 1, and both-ways effect φ = 2 to 1e-9). The run was done once. The all-NAND control was a reproduction and was not counted as a new test.

## Hypotheses

- H1 (k = 1, one NAND listener, cuts of {P1, E1}: incoming-only effect φ = 1, outgoing-only effect φ = 1, both-ways effect φ = 2, to 1e-9): **SUPPORTED**. Incoming-only effect φ = 1.0, partitioned effect Pr = 0.5. Outgoing-only effect φ = 1.0, partitioned effect Pr = 0.5. Both-ways effect φ = 2.0, partitioned effect Pr = 0.25. Specified next state (0, 1, 0). Intact calculation 0.001s; cuts 0.002s.
- H2 (k = 2, listeners (notA, XOR), cuts of {P1, E1}: same effect scores as H1): **SUPPORTED**. Incoming-only effect φ = 1.0, partitioned effect Pr = 0.5. Outgoing-only effect φ = 1.0, partitioned effect Pr = 0.5. Both-ways effect φ = 2.0, partitioned effect Pr = 0.25. Specified next state (0, 0, 1, 0, 0). Intact calculation 0.023s; cuts 0.004s.
- H3 (k = 3, listeners (Pi_and_notA, Pi_and_notA, Pi_and_notA), cuts of {P1, E1}: same effect scores as H1): **SUPPORTED**. Incoming-only effect φ = 1.0, partitioned effect Pr = 0.5. Outgoing-only effect φ = 1.0, partitioned effect Pr = 0.5. Both-ways effect φ = 2.0, partitioned effect Pr = 0.25. Specified next state (0, 0, 0, 1, 0, 0, 0). Intact calculation 0.516s; cuts 0.005s.
- H4 (k = 4, listeners (NOR, notA, XOR, XOR), cuts of {P2, E2}: same effect scores as H1): **SUPPORTED**. Incoming-only effect φ = 1.0, partitioned effect Pr = 0.5. Outgoing-only effect φ = 1.0, partitioned effect Pr = 0.5. Both-ways effect φ = 2.0, partitioned effect Pr = 0.25. Specified next state (0, 0, 0, 0, 1, 0, 0, 0, 0). Intact calculation 11.809s; cuts 0.022s.

## What this does and does not show

- When the cut listener is Family B (NAND, not-A, platform-and-not-A, or XOR as a partner), the incoming-only forward-looking score is 1 and the both-ways score is 2. The outgoing-only score stays 1. That is the dependence seen after `outgoing_effect_is_one`, now derived in advance and supported on new rules, a new size, and a later pair whose listener is not-A.
- This is still the listeners-off state, AND-rule platforms, and the three directed cuts of one listener-and-platform pair. It does not test Family A listeners, a listener whose platform reader is not an AND rule, or a full partition scan.

## Reproduce

```
python org_frontier/studies/hub_dependent_incoming_both/run.py --write
python org_frontier/studies/hub_dependent_incoming_both/run.py --quick
```
