# Findings: the leftover unit does not depend on which platform is listened to first

Hypotheses fixed in [hypotheses.md](hypotheses.md) and committed (`14964b2f`, branch `study/nov30-topo-batch37c`) before any leftover-unit system whose only listeners sit on a later platform (not P1, or not the first m platforms in label order) was built or scored. PyPhi IIT 4.0 (pin `b78d0e342`).
Controls passed (m = 2 AND-rule listeners, all-ones whole φ 2.0; the already-published k = 3, one-XOR-listener-on-P1 leftover-unit system, whole φ = log2(16/15) = 0.09310940439148145 to 1e-9, with P1 a singleton and P2, P3 not singletons). The run was done once. The P1 reproduction was a control and was not counted as a new test.

## Hypotheses

- H1 (k = 3, m = 1, XOR listener on P2, r = 4: whole φ = log2(16/15) to 1e-9, and the chosen cut has P2 as a singleton part and does not have P1 or P3 as a singleton part): **SUPPORTED**. Whole φ = 0.09310940439148145. Chosen parts: {P2}, {A, E2, P1, P3}. One partition at the minimum. 1,061 partitions, 1.337s.
- H2 (k = 4, m = 1, XOR listener on P3, r = 5: whole φ = log2(32/31) to 1e-9, P3 a singleton, P1, P2, and P4 not singletons): **SUPPORTED**. Whole φ = 0.045803689613124754. Chosen parts: {P3}, {A, E3, P1, P2, P4}. One partition at the minimum. 7,896 partitions, 11.537s.
- H3 (k = 4, m = 2, XOR listeners on P2 and P4, r = 5: whole φ = 2 × log2(32/31) to 1e-9, P2 and P4 singletons, P1 and P3 not singletons): **SUPPORTED**. Whole φ = 0.09160737922624972. Chosen parts: {P2}, {P4}, {A, E2, E4, P1, P3}. Three partitions at the minimum. 61,888 partitions, 105.75s.

## What this does and does not show

- The leftover unit names the isolated platforms only as the ones with off listeners. It does not need those platforms to be first in the label list. Putting the only listener on P2 or on P3, or putting two listeners on P2 and P4, leaves the score and the cheapest-cut pattern unchanged.
- Only this one state, XOR listeners, and AND-rule platforms.

## Reproduce

```
python org_frontier/studies/leftover_unit_isolating_a_later_platform/run.py --write
python org_frontier/studies/leftover_unit_isolating_a_later_platform/run.py --quick
```
