# Findings: why PyPhi's walk never stops at position 1

Pinned PyPhi b78d0e342d37175cbd55cf35a6d52ae035b4c50f. 640 test cells and 64 control cells (grids in `hypotheses.md`). Derivation, closed form and predictions: commit c974e595, before the PyPhi run (only a two-cell quick check preceded it, disclosed there). In each cell PyPhi's `system_intrinsic_information` gave the specified states, `new_big_phi.evaluate_partition` was applied to the cut at position 1 of PyPhi's list of cuts (the code checks that it is the cut that severs exactly the people-to-hub links: 640/640), and `new_big_phi.sia` was run with a counter of how many cuts it pulls.

| | Result |
|---|---|
| H1 PyPhi's states: e* = (t(x), x0, ..., x0), t(c*) = x0, c*_0 a majority value of the people's bits | 640/640 |
| H2 phi at position 1 strictly positive | 640/640 |
| H3 phi at position 1 = closed form within 1e-6 | 640/640 (largest difference 2.7e-15) |
| H4 the walk never stops at position 1 | 640/640 |
| C1 (control) phi at position 1 = 0 within 1e-9 at p = 0.5 | 64/64 |

## The argument (full version in hypotheses.md)
1. The specified cause state has the hub's threshold bit equal to x0 (because 1-p > p) and a hub bit equal to a majority value of the people's bits; the specified effect state is (t(x), x0, ..., x0).
2. Cutting every people-to-hub link replaces the hub factor by its average over fair people bits. Each side of the cut then equals a positive weight times log2((1-p)/(p + (1-2p) f)), with f the chance that m fair bits give the hub's threshold bit. That log is positive whenever f lies strictly between 0 and 1, which holds for 1 <= k <= m.
3. So phi at position 1 is positive and cannot stop the walk. At p = 1/2 the log is zero and the cut has phi exactly 0 (the control).
Why the other positions can stop: position 0 adds the people terms (one per severed hub-to-person link), each of which is negative for a person who disagrees with the specified state; position 1 has none.

## The PyPhi lines the argument rests on (pinned commit, package-relative paths)
- `new_big_phi/__init__.py` 380-392: the walk's stop rule (`shortcircuit_func=utils.is_falsy`, line 389); `parallel/__init__.py` 68-80 `shortcircuit` (test at line 77); `utils.py` 111-125 (`is_positive`, `is_falsy`) and `new_big_phi/__init__.py` 115-117 (`bool(sia)` is `is_positive(phi)`; positive up to PyPhi's precision, 1e-6 here, and the smallest value in the grid is 1.1e-4).
- `partition.py` 769-791 and 794-800: the order of cuts, in which position 1 is the people-to-hub cut for every n >= 3.
- `subsystem.py` 1036-1051: the specified states are the largest information; `utils.py` 45-66 for the order in which ties are listed.

## What the data say
- Position 1 is not just non-stopping, it is comfortably positive: its phi ran from 1.1e-4 (p = q = 0.49) to 3.06. It is the cause side that is smaller in 410 of 640 cells.
- The cut order puts the people-to-hub cut second, and the walk stops at position 0 in 160 of the 640 cells and at a later position in 460; in 20 it never stops. (From `pulled` in results.json: 1 pull = stop at position 0.)
- The cause state's hub bit is tied between 0 and 1 in 128 cells (people split evenly); the derivation allows both and PyPhi's pick was always one of them.

## Limits
Threshold hubs with 0 < p, q < 1/2, 1 <= k <= m, 2 to 5 people. The argument uses that the specified states exist (no short circuit for a missing cause or effect; none occurred). I tested positions 1 only, not the later positions that do stop. The control tests the boundary p = 1/2 only; q = 1/2 or k = 0 are not tested. Disclosure: `--quick` was run once on two cells before the commit of the predictions.
