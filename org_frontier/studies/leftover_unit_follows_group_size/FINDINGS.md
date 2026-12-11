# Findings: the leftover unit is log2(2^r / (2^r − 1)) when the leftover group has r people

Hypotheses fixed in [hypotheses.md](hypotheses.md) and committed (`d69aada8`, branch `study/nov30-topo-batch31`) before any system with a leftover group of size other than 3 or 4 was built or scored in the listeners-off state. PyPhi IIT 4.0 (pin `b78d0e342`).
Controls passed (m = 2 AND-rule listeners, all-ones whole φ 2.0; the already-published k = 2, two-XOR-listener listeners-off system, whole φ = 2 × log2(8/7) = 0.38529015588479165 to 1e-9, with P1 and P2 each a singleton; the already-published k = 3, one-XOR-listener system, whole φ = log2(16/15) = 0.09310940439148145 to 1e-9, with P1 a singleton and P2, P3 not singletons). The run was done once. The two published reproductions were controls and were not counted as new tests.

The derivation, written from a re-reading of those published cuts' forward-looking probabilities (disclosed in the hypotheses), is that the whole-system score is the forward-looking half of the cut that isolates the m listened platforms; the partitioned probability of the specified next state is ((2^r − 1) / 2^r)^m; and the score is therefore m × log2(2^r / (2^r − 1)).

## Hypotheses

- H1 (k = 1 platform, m = 1 XOR listener, r = 2: whole φ = log2(4/3) to 1e-9, and the chosen cut has P1 as a singleton part and does not have A or E1 as a singleton part): **SUPPORTED**. Whole φ = 0.41503749927884376. Chosen parts: {P1}, {A, E1}. One partition at the minimum.
- H2 (k = 4 platforms, m = 1 XOR listener on P1, r = 5: whole φ = log2(32/31) to 1e-9, and the chosen cut has P1 as a singleton part and does not have P2, P3, or P4 as a singleton part): **SUPPORTED**. Whole φ = 0.045803689613124754. Chosen parts: {P1}, {A, E1, P2, P3, P4}. One partition at the minimum.
- H3 (k = 4 platforms, m = 2 XOR listeners on P1 and P2, r = 5: whole φ = 2 × log2(32/31) to 1e-9, and the chosen cut has P1 and P2 as singleton parts and does not have P3 or P4 as a singleton part): **SUPPORTED**. Whole φ = 0.09160737922624972. Chosen parts: {P1}, {P2}, {A, E1, E2, P3, P4}. Three partitions tied at the minimum; PyPhi reported this one.

## What this does and does not show

- The leftover unit log2(2^r / (2^r − 1)) holds at leftover sizes r = 2 and r = 5, in addition to the already-published r = 3 and r = 4. With two listeners at r = 5, the score is two times that unit, as predicted.
- Only XOR listeners, AND-rule platforms, and this one state. NAND, not-A, and platform-and-not-A were not tested here.

## Reproduce

```
python org_frontier/studies/leftover_unit_follows_group_size/run.py --write
python org_frontier/studies/leftover_unit_follows_group_size/run.py --quick
```
