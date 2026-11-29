# Hypotheses: cause selectivity at k = 7 (1/247) and k = 8 (1/502)

Fixed before any k = 7 or k = 8 cause readout. Written 2026-11-28.

## Gap

`cause_selectivity_derivation` explained the cause selectivity 1/(2^n − n − 1) of AND/AND all-zeros and OR/OR all-ones (n = k + 1 nodes): n + 1 impossible past states, every other past state equally likely, ties broken
toward the first state in PyPhi's order. It checked n = 3..7 in the repertoire and n = 6, 7 in every partition. This tests the next sizes.

## Predictions (all follow from the derivation; none has been run)

- H1: the whole-system cause repertoire is exactly 0 on the n + 1 impossible states and exactly 1/(2^n − n − 1) on the rest, for k = 7 (n = 8, 1/247) and k = 8 (n = 9, 1/502), in both systems.
- H2: the specified cause state is all zeros (AND/AND all-zeros) and (1, 1, 0, ..., 0) (OR/OR all-ones) at k = 7 and k = 8.
- H3: the cause selectivity is 1/247 = 0.004048583 in all 510313 partitions of each k = 7 system.
- H4: in every k = 7 partition the cause value equals selectivity × log2(unpartitioned / partitioned probability) to 1e-9, and in AND/AND all-zeros the cause value never exceeds the effect value, being equal only where both are 0.
  (The second clause is a post hoc finding of `cause_selectivity_derivation`, now tested ahead of the data.)
- H5: in OR/OR all-ones the effect value follows the mirrored formula of `cause_side_derivation` in every k = 7 partition.

## Model and budget

`cut_ties.build(k, "complete", op, op, bit)`. Repertoire checks (no partitions) at k = 7 and 8. Partition checks at k = 7 only (510313 partitions per system, with the k = 6 time of 40 s for 61888 partitions
this is an estimated 6 to 12 minutes per system with six processes). A k = 8 partition check (n = 9, millions of partitions) is not run; the estimate is over an hour and a half. PHI_EPS = 1e-9.
Control: k = 3 AND/AND all-ones, 150 partitions, reported φ 12.0. Stop as written if it fails.
