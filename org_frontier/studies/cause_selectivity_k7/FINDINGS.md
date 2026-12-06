# Findings: cause selectivity at k = 7 and k = 8

Hypotheses fixed in [hypotheses.md](hypotheses.md) and committed (ad634ab8, branch `study/nov28-topo-batch20`) before any k = 7 or k = 8 cause readout. PyPhi IIT 4.0 (pin `b78d0e342`).
Control passed (k = 3 AND/AND all-ones, 150 partitions, reported φ 12.0). The run was done once; nothing was seen before it.

## Hypotheses

- H1 (repertoire 0 on n + 1 states, 1/(2^n − n − 1) elsewhere, k = 7 and 8, both systems): **SUPPORTED** (4 of 4 systems).
- H2 (specified cause state all zeros / (1, 1, 0, ..., 0)): **SUPPORTED** (4 of 4).
- H3 (selectivity 1/247 = 0.004048583 in all 510313 partitions of each k = 7 system): **SUPPORTED**.
- H4 (cause = selectivity × log2 ratio in every partition; in AND/AND all-zeros cause ≤ effect, equal only where both are 0): **SUPPORTED**: 510313 of 510313 for the formula in both systems; in AND/AND all-zeros cause ≤ effect in 510313 of 510313 and no positive equal case.
- H5 (OR/OR all-ones effect formula, k = 7): **SUPPORTED**, 510313 of 510313.

| system | n | partitions | selectivity (all partitions) | cause > effect |
|---|---:|---:|---:|---:|
| AND/AND all-zeros, k = 7 | 8 | 510313 | 0.004048583 | 0 |
| OR/OR all-ones, k = 7 | 8 | 510313 | 0.004048583 | 44990 |

k = 8 (n = 9): repertoire and specified state only; 1/502 in both systems.

## What this does and does not show

- The derivation holds for two more sizes, prospectively. The fit is now an explanation checked at n = 3 to 9 in the repertoire and n = 6, 7, 8 in every partition.
- No claim was made about cause versus effect in OR/OR all-ones, and the run shows that cause exceeds effect in 44990 partitions there. Not explained.
- Still only complete wiring with matching AND or OR rules, all-zeros and all-ones whole-system states.
