# Hypotheses: why the cause selectivity is 1/(2^n − n − 1), and why the OR/OR all-ones cause state is (1, 1, 0, ...)

Fixed before any k = 5 or k = 6 run of the cause readout. Written 2026-11-28.

## Gap

`cause_side_derivation` found, for k = 2, 3, 4 (n = k + 1 nodes, complete wiring, matching rules), that the cause selectivity in AND/AND all-zeros and OR/OR all-ones is
constant per system and equals 1/4, 1/11, 1/26. That is 1/(2^n − n − 1) for n = 3, 4, 5, a fit to three points. It also found that the specified cause state in OR/OR all-ones
is (1, 1, 0, ...) and left both unexplained.

## Derivation (written from the PyPhi source at `b78d0e342`, before any new run)

In `subsystem.py` the selectivity of a cause is `self.repertoire(CAUSE, mechanism, purview)[specified_state]`: the ordinary cause repertoire of the whole system, read at the specified
cause state. That repertoire is, over past states s, proportional to the product over nodes j of P(node j shows its current value | s), normalised over a uniform prior.

- AND/AND, current state all zeros. Node j reads all other n − 1 nodes. It can show 0 unless all of them are 1. So a past state is impossible exactly when, for some node, all other
  nodes were 1: that is the all-ones state and the n states with a single 0. Every other past state has likelihood 1. There are 2^n − n − 1 of them, so the repertoire is uniform on them with
  probability 1/(2^n − n − 1) each.
- OR/OR, current state all ones. Node j shows 1 if any other node was 1. A past state is impossible when some node has all others at 0: the all-zeros state and the n states with a single 1.
  Again 2^n − n − 1 possible states, each with probability 1/(2^n − n − 1).
- In the matched systems (AND/AND all-ones, OR/OR all-zeros) only one past state is possible, so the selectivity is 1. This is what was seen.
- All possible states tie. If PyPhi takes the first tied state in its own state order (first coordinate varies fastest), the specified state is the first possible one: the all-zeros
  state for AND/AND all-zeros, and the first state with at least two 1s for OR/OR all-ones, which is (1, 1, 0, ..., 0).

## Model

`cut_ties.build(k, "complete", op, op, bit)`, n = k + 1. Systems: AND/AND all-zeros and OR/OR all-ones, k = 2..6 for the repertoire checks (cheap, no partitions).
Partition checks (`new_big_phi.evaluate_partition` on every partition): k = 5 (7896 partitions) for both systems. k = 6 (61888 partitions) only if both k = 5 partition runs together
take under 10 minutes; otherwise the k = 6 partition check is dropped and says so. PHI_EPS = 1e-9.
Control: k = 3 AND/AND all-ones, 150 partitions, reported φ 12.0. Stop as written if it fails.

## Predictions

- H1 (prospective at k = 5, 6): the whole-system cause repertoire is exactly 0 on the n + 1 impossible states named above and exactly 1/(2^n − n − 1) on every other state,
  for both systems at k = 2..6.
- H2 (prospective at k = 5, 6): the specified cause state is all zeros for AND/AND all-zeros, and (1, 1, 0, ..., 0) for OR/OR all-ones, at k = 2..6.
- H3 (prospective): the reported cause selectivity is 1/57 at k = 5 and 1/120 at k = 6 in both systems, and constant over all partitions run.
- H4 (prospective at k = 5): in every k = 5 partition of both systems the cause value equals selectivity × log2(unpartitioned probability / partitioned probability) to 1e-9,
  and in AND/AND all-zeros the cause value equals the effect value in every partition.
- H5: in OR/OR all-ones the effect value follows the mirrored formula from `cause_side_derivation` (minus the sum over nodes with every input cut of log2(1 − 2^-(n−1))) in every k = 5 partition.
