# Findings: which tied state PyPhi specifies

Pinned PyPhi b78d0e342d37175cbd55cf35a6d52ae035b4c50f. 384 cells: m = 2 (k = 1, 2; (p,q) = (.05,.40), (.12,.15)), m = 3 (k = 1, 2, 3; (.12,.15), (.02,.35)), m = 4 (k = 1..4; (.12,.15)), m = 5 (k = 2, 4; (.07,.20)); every present state. Predictions: `predictions.json`, commit 12e475fd. PyPhi's own `sia` and `system_intrinsic_information` were run on each cell; every state's float information was also read from PyPhi (`subsystem.intrinsic_information(..., states=[s])`).

| | Held |
|---|---|
| H1 PyPhi's cause and effect states are inside the predicted tied sets | 384/384 |
| H2 PyPhi's pick = first state in PyPhi's order among those whose float equals the float maximum | 384/384 (cause), 384/384 (effect) |
| H3 predicted pick (first tied state, node 0 fastest) = PyPhi's cause state, bar >= 80% of the 324 cause-tie cells | 269/324 = 83% |
| H4 every H3 miss is float noise with an exact tie set of one member | refuted as written: 15/55 (all 55 gaps are positive and below 1e-12, but the exact tie set had several members in 40 of them) |
| H5 system phi within 1e-6, bar >= 95% | 384/384 |
| H6 where the cause state was predicted right, phi and the reported cut both match | 329/329 |

## The rule, with the PyPhi lines (pinned commit, package-relative paths)
- `subsystem.py` 1036-1051, `Subsystem.intrinsic_information`: `state_to_information = {state: evaluate_state(state) for state in states}`; `max_information = max(state_to_information.values())`; `ties = [... for state, information in state_to_information.items() if information == max_information]`; `return ties[0]`. Exact float equality, first in iteration order.
- `utils.py` 45-66, `all_states`: with `big_endian=False` it yields `state[::-1]` of `itertools.product((0, 1), repeat=n)`, so node 0 varies fastest (`0000, 1000, 0100, 1100, ...`).
- `new_big_phi/__init__.py` 369-370: `system_state = system_intrinsic_information(subsystem, ...)`, which calls the method above for each direction; its own docstring says state ties are "arbitrarily broken (for now)".
So PyPhi's rule is exact and simple: of the states whose floating-point information equals the largest float, the first in that order. What looks like an arbitrary pick comes from last-bit rounding.

## What the data say
- The 384 cells had 324 with a tied cause state and none with a tied effect state; 60 had no tie.
- PyPhi's pick equalled the rule in every cell (768 checks, cause and effect), taking PyPhi's own floats.
- Computed from formulas, the tied states agree to better than 1e-9 but not bit for bit. In 55 of the 324 tied cases (17%) the floats PyPhi computed split the tied set; the largest spread was 1.94e-15, and the pick was the largest float every time (post-hoc, `posthoc.py`). In the other 269 the first tied state in order was PyPhi's pick.
- All 55 misses happen at m = 4 (48) and m = 2 (7); none at m = 3 or m = 5 in this grid.
- The tie choice did not change phi anywhere here: phi matched in 384/384 and the reported cut in all 329 cells where the cause state was predicted right. (On the earlier grid, with a worse pick rule, 43 of 412 tied cells did change phi.)

## Limits
Threshold hubs only, 2 to 5 people. Predicting which float wins would need PyPhi's own arithmetic; I did not try to reproduce its rounding. Disclosure: I read PyPhi's tie code before writing the predictions, and `--quick` was run once on 2 cells (3-of-3, p=.12, q=.15, states 1101 and 1111) before the full run.
