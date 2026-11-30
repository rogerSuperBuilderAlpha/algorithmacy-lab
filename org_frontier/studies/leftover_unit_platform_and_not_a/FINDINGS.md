# Findings: the leftover unit holds for platform-and-not-A at four platforms, but not at one

Hypotheses fixed in [hypotheses.md](hypotheses.md) and committed (`9475ca67`, branch `study/nov30-topo-batch33`) before any platform-and-not-A listeners-off system was built or scored for this leftover-unit question. PyPhi IIT 4.0 (pin `b78d0e342`).
Controls passed (m = 2 AND-rule listeners, all-ones whole φ 2.0; the already-published k = 3, one-XOR-listener listeners-off system, whole φ = log2(16/15) = 0.09310940439148145 to 1e-9, with P1 a singleton and P2, P3 not singletons). The run was done once. The XOR reproduction was a control and was not counted as a new test.

## Hypotheses

- H1 (k = 1, m = 1 platform-and-not-A, r = 2: whole φ = log2(4/3) to 1e-9, and the chosen cut has P1 as a singleton part and does not have A or E1 as a singleton part): **REFUTED**. The chosen cut isolated all three people as singletons: {P1}, {A}, {E1}. Whole φ = 0.8300749985576875, which is 2 × log2(4/3), not log2(4/3). One partition at the minimum.
- H2 (k = 4, m = 1 platform-and-not-A on P1, r = 5: whole φ = log2(32/31) to 1e-9, and the chosen cut has P1 as a singleton part and does not have P2, P3, or P4 as a singleton part): **SUPPORTED**. Whole φ = 0.045803689613124754. Chosen parts: {P1}, {A, E1, P2, P3, P4}. One partition at the minimum.

## What this does and does not show

- At four platforms, platform-and-not-A matches the leftover unit and the cut already found for XOR, NAND, and not-A.
- At one platform, that prediction failed: the cheapest cut does not leave the hub and the listener together, and the score is twice the predicted unit. After the run, that score equals 2 × log2(4/3) exactly (to 1e-9). That was not predicted.
- Only this one state and AND-rule platforms. Why the one-platform case splits all three people was not derived here.

## Reproduce

```
python org_frontier/studies/leftover_unit_platform_and_not_a/run.py --write
python org_frontier/studies/leftover_unit_platform_and_not_a/run.py --quick
```
