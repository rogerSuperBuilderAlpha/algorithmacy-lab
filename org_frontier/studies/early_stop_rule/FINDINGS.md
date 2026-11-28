# Findings: where PyPhi's walk over cuts stops

Pinned PyPhi b78d0e342d37175cbd55cf35a6d52ae035b4c50f. 640 fresh cells (noise settings not used in an earlier study): m = 2 (k = 1, 2; (p,q) = (.03,.25), (.10,.30), (.20,.10), (.15,.45)), m = 3 (k = 1..3; the same four), m = 4 (k = 1..4; (.03,.25), (.20,.10)), m = 5 (k = 2, 4; (.10,.30)); every present state. Predictions: `predictions.json`, commit 48e4b740, written before any PyPhi run. In each cell `new_big_phi.sia` was called with `system_state` from `system_intrinsic_information` and with the cuts passed as a generator that counts how many cuts `sia` pulls.

| | Held |
|---|---|
| H1 stop position PyPhi shows (or "never") = the closed form's, bar >= 99% | 640/640 |
| H2 PyPhi never stops at position 1 | 640/640 |
| H3 PyPhi reports phi > 0 exactly where the closed form says the walk never stops | 640/640 |
| H4 PyPhi stops within the first nine cuts (position <= 8), bar >= 90% | 606/640 = 94.7% |

## Where the early stop is implemented (pinned commit, package-relative paths)
- `new_big_phi/__init__.py` 380-392: `sias = MapReduce(evaluate_partition, partitions, ..., shortcircuit_func=utils.is_falsy, ...).run()`; the stop rule is the argument on line 389.
- `parallel/__init__.py` 68-80, `shortcircuit`: yields each result and returns as soon as `shortcircuit_func(result)` is true (the test is on line 77); `get` (110-136) wraps it. This is why `sia` stops pulling from the generator: a lazy generator of cuts is never asked for the rest. Holds with `config.PARALLEL = False`, as in every run of this stream.
- `utils.py` 123-125 `is_falsy(x)` = `not x`; `new_big_phi/__init__.py` 115-117 `SystemIrreducibilityAnalysis.__bool__` = `utils.is_positive(self.phi)`; `utils.py` 111-114 `is_positive(x)` = `not eq(x, 0) and bool(x > 0)`. So a cut stops the walk when its phi is zero (within PyPhi's tolerance) or negative.
- `new_big_phi/__init__.py` 394-408: the selection loop then keeps the smallest `sia_minimization_key` (290-294: `(normalized_phi, -phi)`) among the cuts that were actually evaluated.
- Cut order: `partition.py` 769-791 `_unidirectional_set_partitions`, 794-800 for SET_UNI/BI. In that order the first three cuts are: position 0 cut everything between the hub and the people, position 1 cut only the people-to-hub links, position 2 cut only the hub-to-people links; positions 3 to 5 and 6 to 8 are the three cuts each of the next two partitions in the list (checked for m = 2 and 3 by printing the order).

## The closed form (laws.py)
For a cut that severs the hub's output to the people in Eh and the people's output to the hub for the people in S, the cause side has the sign of `sum_{j in Eh} t(x_j equals c*_0) + log2 R` and the effect side the sign of `sum_{j in Eh} t(e*_j equals x_0) + log2 R'`, where `t` is `log2(2(1-q))` for an agreeing person and `log2(2q)` for a disagreeing one, and `R` compares the hub link's probability with its average over fair bits for the people in S (a binomial count). The walk stops at the first cut where either side is not positive. No likelihood tables are needed. The specified states `c*`, `e*` use the first tied state in PyPhi's order (the pick from `specified_state_ties`).

## What the data say
- The closed form named PyPhi's stop position in all 640 cells: 20 cells never stop; the rest stop at position 0 (96 cells), 2 (148), 3 (56), 4 (126), 5 (46), 6 (34), 7 (12), 8 (88), 22 (4), 23 (5), 26 (2), 152 (2) and 173 (1). Position 1 never occurs.
- Across all cells PyPhi pulled 9,162 of 1,312,512 cuts (0.70%). Cut counts: 22 (m = 2), 150 (m = 3), 1,061 (m = 4), 7,896 (m = 5).
- 244 of 640 cells (38%) stop at the first or third cut, 426 (67%) within the first five positions (0, 2, 3, 4 only).
- The 34 cells outside H4's first nine: 20 never stop and 14 stop late (positions 22, 23, 26, 152, 173).
- The check on the 384 old cells (closed form against the earlier link formulas, 384/384, no PyPhi) is described in hypotheses.md; the PyPhi readout above is on fresh cells only.

## Limits
Threshold hubs, 2 to 5 people, five noise settings. The closed form uses the specified states picked by my tie rule; in the earlier study that rule matched PyPhi in 269 of 324 tie cases, yet the stop position was right in every cell here, so a wrong tied state did not move the stop in this grid. "Position 1 never" has no derivation: I only know it held in 640 of 640 cells. The count-the-pulls readout assumes sequential evaluation; with parallel evaluation PyPhi's completion order is not fixed. Disclosure: `--quick` was run once on two cells (3-of-3 and 1-of-3 at p = .10, q = .30, states 1101 and 1111) before the full run, and the PyPhi source of the stop rule was read before the hypotheses were written.
