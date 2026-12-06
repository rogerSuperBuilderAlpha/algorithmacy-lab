# Findings: the cause selectivity derivation

Hypotheses fixed in [hypotheses.md](hypotheses.md) and committed (98d0d35f, branch `study/nov28-topo-batch16`) before any k = 5 or k = 6 cause readout. PyPhi IIT 4.0 (pin `b78d0e342`).
Control passed (k = 3 AND/AND all-ones, 150 partitions, reported φ 12.0). The full run was done once, with nothing peeked. The k = 6 partition check ran because the k = 5 runs took 10 s, under the 600 s rule.

## Hypotheses

- H1 (whole-system cause repertoire is 0 on the n + 1 impossible states and 1/(2^n − n − 1) elsewhere, k = 2..6, both systems): **SUPPORTED** (10 of 10 systems).
- H2 (specified cause state is the first possible state: all zeros, or (1, 1, 0, ..., 0)): **SUPPORTED** (10 of 10).
- H3 (selectivity 1/57 at k = 5 and 1/120 at k = 6, constant over all partitions): **SUPPORTED**: 0.01754386 over all 7896 partitions of each system, 0.008333333 over all 61888 of each.
- H4 (cause = selectivity × log2 ratio in every k = 5 partition, and cause = effect in every AND/AND all-zeros partition): **REFUTED**. The first clause holds in 7896 of 7896 in both systems.
  The second clause held in only 851 of 7896 partitions, all of them partitions where both values are 0. The clause repeats a claim `cause_side_derivation` had already refuted (its H2); I should not have written it.
- H5 (OR/OR all-ones effect formula, k = 5): **SUPPORTED**, 7896 of 7896.

## The derivation, as now confirmed

The selectivity is the ordinary cause repertoire of the whole system at the specified state. A past state is impossible when some node would have been forced to a different value.
Both systems have n + 1 impossible past states, so 2^n − n − 1 possible ones, all equally likely. They all tie, and PyPhi takes the first one in its order. In the matched systems only one past state is possible.

## Post hoc (not pre-registered; `post_hoc.py`)

In AND/AND all-zeros (k = 2..5) the cause value is never larger than the effect value, and equal only where both are 0 (3, 19, 130, 851 partitions). The largest cause value falls
0.311278, 0.070053, 0.017906, 0.004821. So raw φ (the smaller of the two) is the cause value there, and it is small because the selectivity is.

## What this does and does not show

- The fit 1/(2^n − n − 1) is now an explanation, checked at two new sizes, but only for complete wiring with matching AND or OR rules.
- Why PyPhi breaks ties toward the first state is the earlier tie-order study's result; not re-derived here.
- Only the all-zeros and all-ones whole-system states were examined.
