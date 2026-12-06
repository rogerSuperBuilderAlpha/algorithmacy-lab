# Findings: a mixed Family B pair that includes platform-and-not-A still uses the leftover unit

Hypotheses fixed in [hypotheses.md](hypotheses.md) and committed (`89c4cba2`, branch `study/nov30-topo-batch35`) before any listeners-off system with two different Family B listener rules, one of them platform-and-not-A, was built or scored. PyPhi IIT 4.0 (pin `b78d0e342`).
Controls passed (m = 2 AND-rule listeners, all-ones whole φ 2.0; the already-published k = 3, one-XOR-listener leftover-unit system, whole φ = log2(16/15) = 0.09310940439148145 to 1e-9, with P1 a singleton and P2, P3 not singletons). The run was done once. The XOR reproduction was a control and was not counted as a new test.

## Hypotheses

- H1 (k = 2, m = 2, E1 platform-and-not-A and E2 XOR, r = 3: whole φ = 2 × log2(8/7) to 1e-9, and the chosen cut has P1 and P2 as singleton parts): **SUPPORTED**. Whole φ = 0.38529015588479165. Chosen parts: {P1}, {P2}, {A, E1, E2}. Three partitions at the minimum. 1,061 partitions, 1.738s.
- H2 (k = 3, m = 2, E1 platform-and-not-A and E2 XOR, r = 4: whole φ = 2 × log2(16/15) to 1e-9, P1 and P2 singletons, P3 not a singleton): **SUPPORTED**. Whole φ = 0.18621880878296293. Chosen parts: {P1}, {P2}, {A, E1, E2, P3}. Three partitions at the minimum. 7,896 partitions, 14.049s.
- H3 (k = 3, m = 2, E1 platform-and-not-A and E2 NAND, same predictions as H2): **SUPPORTED**. Whole φ = 0.18621880878296293. Chosen parts: {P1}, {P2}, {A, E1, E2, P3}. Three partitions at the minimum. 7,896 partitions, 12.746s.
- H4 (k = 3, m = 2, E1 platform-and-not-A and E2 not-A, same predictions as H2): **SUPPORTED**. Whole φ = 0.18621880878296293. Chosen parts: {P1}, {P2}, {A, E1, E2, P3}. Three partitions at the minimum. 7,896 partitions, 14.538s.

## What this does and does not show

- The leftover unit does not need the two listeners to share a rule, including when one of them is platform-and-not-A. The cheapest cut isolates only the listened platforms, and the score is m × log2(2^r / (2^r − 1)).
- Only this one state and AND-rule platforms. The one-platform single-listener exception was already isolated to that smallest group and was not re-tested here.

## Reproduce

```
python org_frontier/studies/leftover_unit_mixed_pi_and_not_a/run.py --write
python org_frontier/studies/leftover_unit_mixed_pi_and_not_a/run.py --quick
```
