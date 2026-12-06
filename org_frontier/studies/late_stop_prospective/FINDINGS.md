# Findings: a prospective test of the late-stop class

Pinned PyPhi b78d0e342d37175cbd55cf35a6d52ae035b4c50f (`results.json` records 1.2.1.dev1470+gb78d0e342). 1,406 run cells and 4 control cells (grids in `hypotheses.md`). Predictions, the frozen rules and the hypotheses: commit bf3aa9ec, before any PyPhi run of this study (the 4-cell `--quick` check ran after that commit and before the full run; all four cells matched their prediction, so I had seen four results before the full run). In each cell PyPhi's `system_intrinsic_information` gave the specified states and `new_big_phi.sia` was run on a lazy generator over `system_partitions` that counts how many cuts PyPhi pulls; stop position = pulled - 1 when fewer cuts were pulled than the list holds, "never" when all were pulled and phi > 1e-9. The list was never built in memory (61,888 cuts at n = 7).

| | Result |
|---|---|
| H1 never-stop set = tight-uniform set, among run cells (derived in #1126) | 1,406/1,406 (4 never, 1,402 stop) |
| H2 every stop after position 8 is in the late class (fitted in #1126) | 26/26 |
| H3 observed stop position = frozen `cell_rule` position (bar 99%) | 1,406/1,406 |
| H4 the stops after position 8 are exactly the 26 predicted cells at the predicted positions | 26/26, no extra cell |
| C1 (control) tight-uniform cells at p = 0.5 stop at position 0 or 1 | 4/4 (all at position 1, 2 cuts pulled) |

Observed stop positions. m = 5 (640 cells): 0: 120, 2: 80, 3: 48, 4: 108, 5: 60, 6: 44, 7: 40, 8: 120, 22: 3, 23: 5, 24: 3, 26: 2, 152: 2, 173: 1, never: 4. m = 6 (766 cells): 0: 120, 2: 120, 3: 40, 4: 92, 5: 180, 6: 48, 7: 60, 8: 96, 23: 5, 26: 1, 173: 1, 1,063: 2, 1,212: 1. Position 1 does not occur outside the control (see `position_one_proof`). PyPhi pulled 43,064 cuts of the 52,459,648 in the lists of the run cells (0.08%): 35,542 at m = 5 (of which 31,584 are the four never-stopping cells) and 7,522 at m = 6.

## What was extrapolated and held
- The four m = 5 never-stop cells read all 7,896 cuts and ended with phi = 0.2651 (p = .07, q = .33) and 0.1760 (p = .22, q = .18), for both everyone-off with k = 1 and everyone-on with k = 5; so the two members of each pair have the same phi to 14 digits (a symmetry I did not use in the prediction).
- At m = 6 the rule predicted ten cells after position 8 and all ten stopped there: k = 2 with one person on at position 23 (5 cells) and k = 5 with one person off at 26, 173, 1,063, 1,063 and 1,212. The last three positions are far beyond anything `cell_rule` had been fitted on (largest earlier position: 173).
- The late class has 32 cells in this grid (m = 5: 20, m = 6: 12); 26 stop after position 8 and 6 stop earlier (positions 6 and 7: x = 110000 and 101111 at m = 5, x = 1100000 and 1011111 at m = 6). So the class is necessary and not sufficient, as in #1126.

## What this does not show
- Never-stopping at m = 6 was not tested: the two tight-uniform cells at m = 6 were not run, so H1 at m = 6 says only that no run cell failed to stop. 
- Two noise settings at m = 5 and one at m = 6, all with 0 < p, q < 1/2 and the threshold hub. The positions come from a fitted rule and a different structure (non-threshold hubs, other cut lists, other partition schemes) may not follow it.
- The stop position is a property of PyPhi's list of cuts and this code version, not of the system.

## The PyPhi lines the argument rests on (pinned commit, package-relative paths)
- `new_big_phi/__init__.py` 380-392: the walk's stop rule (`shortcircuit_func=utils.is_falsy`, line 389); `parallel/__init__.py` 68-80 `shortcircuit` (test at line 77); `utils.py` 111-125 (`is_positive`, `is_falsy`) and `new_big_phi/__init__.py` 115-117 (`bool(sia)` is `is_positive(phi)`). This holds for the sequential walk (`config.PARALLEL` false in every run here).
- `partition.py` 769-791 and 794-800: the order of cuts, which fixes where in the list the small-group cuts sit.
- `subsystem.py` 1036-1051: the specified states; `utils.py` 45-66 the order in which ties are listed.
- A walk that pulls every cut returns the minimum over all of them, i.e. the full search; so in the never-stop cells PyPhi's reported cut equals the full-search cut (see `full_search_cut`).

## Disclosure
Before registration I ran `laws.py` (no PyPhi) on this grid, including at m = 6, and read the predicted late cells; the rules were not changed after reading them. The first version of `gen_predictions.py` was slow (it walked the full 61,888-cut list for the tight cells and recomputed the cut order on each call); I fixed that before registration by skipping the position walk for tight cells (predicted never) and caching the order, which did not change any prediction. No hypothesis, cell, bar or prediction was changed after the commit.
