# Findings: k(k + 1) as ordered node pairs

Hypotheses fixed in [hypotheses.md](hypotheses.md) and committed (981e3be8, branch `study/nov28-topo-batch7`) before the full run. All
numbers from `run.py --write` (results/results.json), PyPhi IIT 4.0 (pin `b78d0e342`), PHI_EPS = 1e-9. Control passed: k = 3 AND/AND,
150 of 150 partitions with raw φ = cut count, reported φ 12.0. Full run done once.

Disclosure: the `--quick` control, run before the full run, printed the k = 3 AND/AND identity (150 of 150), so H1 at that one point was
seen before the full run.

## Hypotheses

- H1 (every partition has raw φ = its cut-matrix count): **SUPPORTED** in all 10 system–k cells, 71,017 partitions per system, 142,034 in all (22, 150, 1061, 7896, 61888 per system).
- H2 (largest count k(k + 1) = n(n − 1), equal to the reported φ): **SUPPORTED**: 6, 12, 20, 30, 42.
- H3 (exactly one partition reaches the largest count, with every node alone): **SUPPORTED**.
- H4 (the reported cut is that all-nodes-alone partition): **SUPPORTED**, n parts in each system.
- H5 (smallest count is k, including k = 2 and 6): **SUPPORTED**.

| k | n | partitions | smallest cut count (= lowest raw φ) | largest cut count (= reported φ) | n(n − 1) |
|---:|---:|---:|---:|---:|---:|
| 2 | 3 | 22 | 2 | 6 | 6 |
| 3 | 4 | 150 | 3 | 12 | 12 |
| 4 | 5 | 1061 | 4 | 20 | 20 |
| 5 | 6 | 7896 | 5 | 30 | 30 |
| 6 | 7 | 61888 | 6 | 42 | 42 |

The table is identical for AND/AND (all-ones) and OR/OR (all-zeros).

## What this shows

Because raw φ equals the number of connections cut for every partition, every partition has normalized φ 1.0 and they all tie
(`cut_catalogue`, `cut_ties`). PyPhi's tie-break takes the largest raw φ, which is the partition that cuts the most connections, the
all-nodes-alone one, n(n − 1) of them. That derives the k(k + 1) law for these rules: it is a count of ordered pairs, not a measured
price of a cheapest cut.

## Not tested

Why raw φ equals the cut count for these two rules (a derivation of the identity itself, not only its count); other rules (for them
`cut_ties` shows the identity cannot hold); k = 7.
