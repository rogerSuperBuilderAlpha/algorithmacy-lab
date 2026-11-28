# Findings: the ring matrices at k = 7

Hypotheses fixed in [hypotheses.md](hypotheses.md) and committed (888b18e0, branch `study/nov28-topo-batch12`) before any k = 7 matrix was scored.
PyPhi IIT 4.0 (pin `b78d0e342`). Control passed (k = 3: 13 partitions, 2 tied at 0.625). The full run was done once; nothing was seen before it.

## Hypotheses (n = 8)

- H1 (13 partitions, 13 distinct matrices): **SUPPORTED**.
- H2 (raw φ exactly {4, 5, 6, 7} with 2, 6, 3, 2 matrices): **SUPPORTED**.
- H3 (best pair counts 2n-2, 3n-4, 4n-7, 4n-6 = 14, 20, 25, 26): **SUPPORTED**.
- H4 (single lowest normalized φ 0.24, raw φ 6, 25 pairs, k-form): **SUPPORTED** (row sums 7, 6, 2, 2, 2, 2, 2, 2).
- H5 (next-lowest normalized φ 0.25): **SUPPORTED** (two matrices, raw φ 5, 20 pairs each).
- H6 (the whole-ring reported cut is the tied matrix): **SUPPORTED**.

## What this does and does not show

- The formulas 5/(3n-4) and 6/(4n-7) of `ring_matrices` were derived from k = 3..6, so this is a genuine out-of-sample check at n = 8; they predicted 0.25 and 0.24, and the run gave 0.25 and 0.24.
- Only the 13 matrices of the tied grouping P1 | P2 | A P3..P7 were scored, not all ~545 000 partitions; the whole-ring reported cut (from the full search) falls in that set.
- Why only four raw φ values appear, and why the best pair counts are linear in n, are still not explained.
