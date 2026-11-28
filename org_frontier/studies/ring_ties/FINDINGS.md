# Findings: which cuts tie in the ring

Hypotheses fixed in [hypotheses.md](hypotheses.md) and committed (6a613a51, branch `study/nov28-topo-batch5`) before any per-cut
list for the ring was produced. All numbers from `run.py --write` (results/results.json), PyPhi IIT 4.0 (pin `b78d0e342`),
PHI_EPS = 1e-9. Control passed: ring AND/AND all-ones k = 3 has 6 tied partitions and reported φ 5.0.

## Disclosure of runs (read this first)

Three completed runs; the numbers below come from the last.
1. First run: my analysis keyed partitions by their node grouping alone (for example "P1 | P2 | A P3"). I did not know that one
   grouping is several different partitions (different cut matrices). That run printed H5 REFUTED, and it was wrong: it mixed the
   raw φ of different partitions that share a grouping, and it matched the reported cut by grouping, not by cut matrix. It scored
   H1–H4 and H6 as SUPPORTED. Its output is kept in [results/first_run_output.txt](results/first_run_output.txt).
2. Fix, made after seeing that output (so post hoc, though the hypotheses and thresholds are unchanged): each partition is now
   identified by its cut matrix, and the reported cut is matched to a partition by its cut matrix. Two attempts of this fix
   crashed on a PyPhi call (no output); the next run completed and gave the numbers below.
3. Final run: the same, except H4 is labelled VACUOUS instead of SUPPORTED (see below). Nothing else differed.

## Hypotheses

- H1 (every tied partition has three parts, sizes 1, 1, k − 1): **SUPPORTED**, k = 3, 4, 5.
- H2 (the tied set contains all k rotations of the reported cut): **SUPPORTED**.
- H3 (at k = 5 the tied set is exactly those 5 rotations): **SUPPORTED**.
- H4 (at k = 3 and 4 the tied partitions that are not rotations have raw φ below the reported φ): **VACUOUS**. There are no such
  partitions: every tied partition is a rotation grouping, so the prediction has nothing to check. I do not count it as supported.
- H5 (all rotations have the same raw φ, and the reported cut is the first of the largest-φ tied partitions in enumeration
  order): **SUPPORTED**. Raw φ is 5.0, 5.0, 6.0 for every tied partition at k = 3, 4, 5, so the tie-break by largest raw φ changes
  nothing here; the reported cut is the one PyPhi enumerates first (order 14, 14, 17).
- H6 (the lowest-raw-φ cut P1 | rest is not tied): **SUPPORTED**.

| k | partitions | tied | groupings (rotations) | partitions per grouping, tied | all partitions per grouping | min normalized φ | raw φ of tied | cut pairs |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 150 | 6 | 3 | 2 | 13 | 0.625 | 5.0 | 8 |
| 4 | 1061 | 8 | 4 | 2 | 13 | 0.454545 | 5.0 | 11 |
| 5 | 7896 | 5 | 5 | 1 | 13 | 0.352941 | 6.0 | 17 |

"Cut pairs" is the number of ones in the cut matrix, which is raw φ divided by the minimum normalized φ (8, 11, 17).

## Post hoc (not pre-registered)

- Two partitions that look the same as a grouping can differ in which directed connections they cut (cut matrix). At k = 3 and 4 two
  such matrices tie for each grouping; at k = 5 only one does.
- The reported cut's matrix cuts 8, 11 and 17 connections at k = 3, 4, 5, and the ring's reported φ over those counts gives its
  normalized φ. I did not explain why the counts are 8, 11, 17 or why the tied variant count drops to one at k = 5.
- In the earlier cut_shapes and cut_ties wording "the cut P1 | P2 | rest" is one of k tied rotations, and (at k = 3, 4) one of
  two matrices for its grouping.

## Not tested

k = 6 (done in `ring_k6_ties`: the same six rotations, one matrix each); why only one matrix per grouping ties at k = 5; XOR rules; other states.
