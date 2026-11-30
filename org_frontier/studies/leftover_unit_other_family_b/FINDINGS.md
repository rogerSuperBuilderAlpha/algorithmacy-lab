# Findings: the leftover unit also holds for NAND and not-A listeners

Hypotheses fixed in [hypotheses.md](hypotheses.md) and committed (`9eb42f13`, branch `study/nov30-topo-batch32`) before any NAND or not-A listeners-off system was built or scored for this leftover-unit question. PyPhi IIT 4.0 (pin `b78d0e342`).
Controls passed (m = 2 AND-rule listeners, all-ones whole φ 2.0; the already-published k = 3, one-XOR-listener listeners-off system, whole φ = log2(16/15) = 0.09310940439148145 to 1e-9, with P1 a singleton and P2, P3 not singletons). The run was done once. The XOR reproduction was a control and was not counted as a new test.

## Hypotheses

- H1 (k = 1, m = 1 NAND, r = 2: whole φ = log2(4/3) to 1e-9, chosen cut has P1 as a singleton and does not have A or E1 as a singleton): **SUPPORTED**. Whole φ = 0.41503749927884376. Chosen parts: {P1}, {A, E1}. One partition at the minimum.
- H2 (k = 1, m = 1 not-A, r = 2: whole φ = log2(4/3) to 1e-9, same cut condition as H1): **SUPPORTED**. Whole φ = 0.41503749927884376. Chosen parts: {P1}, {A, E1}. One partition at the minimum.
- H3 (k = 4, m = 1 NAND on P1, r = 5: whole φ = log2(32/31) to 1e-9, chosen cut has P1 as a singleton and does not have P2, P3, or P4 as a singleton): **SUPPORTED**. Whole φ = 0.045803689613124754. Chosen parts: {P1}, {A, E1, P2, P3, P4}. One partition at the minimum.
- H4 (k = 4, m = 1 not-A on P1, r = 5: whole φ = log2(32/31) to 1e-9, same cut condition as H3): **SUPPORTED**. Whole φ = 0.045803689613124754. Chosen parts: {P1}, {A, E1, P2, P3, P4}. One partition at the minimum.

## What this does and does not show

- The leftover unit m × log2(2^r / (2^r − 1)), and the cut that isolates only the platform that has a listener, do not require the XOR rule. They held for NAND and for not-A, at leftover sizes r = 2 and r = 5.
- Only one listener in each system, AND-rule platforms, and this one state. Platform-and-not-A was not tested. Two-listener mixes of Family B rules were not tested here.

## Reproduce

```
python org_frontier/studies/leftover_unit_other_family_b/run.py --write
python org_frontier/studies/leftover_unit_other_family_b/run.py --quick
```
