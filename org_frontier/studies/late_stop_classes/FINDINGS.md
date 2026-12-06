# Findings: which cells make PyPhi's walk stop late, or never

Pinned PyPhi b78d0e342d37175cbd55cf35a6d52ae035b4c50f. 768 test cells and 6 control cells (grids in `hypotheses.md`). Predictions and the rule: commit 1f25bc0e, before any PyPhi run of this study (the two-cell `--quick` check ran after that commit and before the full run). In each cell PyPhi's `system_intrinsic_information` gave the specified states and `new_big_phi.sia` was run with a counter of how many cuts it pulls; stop position = pulled - 1 when fewer cuts were pulled than the list holds, "never" when all were pulled and phi > 1e-9.

| | Result |
|---|---|
| H1 never-stop set = tight-uniform set (derived, both directions) | 768/768 (18 never, 750 stop) |
| H2 every stop after position 8 is in the fitted late class | 14/14 |
| H3 PyPhi's stop position = `cell_rule` position | 768/768 |
| H4 the late stops are exactly the 14 predicted, at the predicted positions | 14/14 |
| C1 (control) tight-uniform cells at p = 0.5 stop at position 0 or 1 | 6/6 (all at position 1, 2 cuts pulled) |

Observed stop positions over the 768 cells: 0: 104, 2: 52, 3: 96, 4: 176, 5: 94, 6: 58, 7: 44, 8: 112, 22: 4, 23: 5, 26: 2, 152: 2, 173: 1, never: 18. Position 1 does not occur (see `position_one_proof`). PyPhi pulled 25,668 of the 2,820,992 cuts in the lists (0.9%).

## Never stops (derived, then tested)
The 18 never-stop cells are all tight-uniform: for m = 2, 3, 4, 5 they are x = 0...0 with k = 1 and x = 1...1 with k = m, at every noise setting tried (m = 2: 3 settings x 2; m = 3: 3 x 2; m = 4: 2 x 2; m = 5: 1 x 2). Their final phi is positive in every case (0.084 to 1.43), and PyPhi pulled the whole list (22, 150, 1,061 and 7,896 cuts for m = 2..5). Sufficiency is the argument in `hypotheses.md` (every cut has a positive cause and effect side, because every person agrees with the hub and every non-empty set of people is pivotal). The test confirms it in 18/18 cells and confirms the other direction in 750/750 cells: no other cell, including non-tight uniform ones (for example, at m = 3, everyone off with k = 2 or everyone on with k = 2) and hub-opposed ones, ran the whole list. Necessity is therefore tested on 750 cells, not proved.

## Late stops (a fit, then tested)
14 cells stopped after position 8: m = 4, k = 2 and k = 3 (6 cells at p = .35, q = .22; positions 22, 22, 23, 26, 22, 22) and m = 5, k = 2 and k = 4 (8 cells at p = .18, q = .40; positions 23, 23, 23, 23, 26, 173, 152, 152). All 14 are in the class "hub on, and either k = 2 with one person on or k = m - 1 with m - 1 people on". The class holds 56 cells; the other 42 stop early (positions 0 to 7), so the class is necessary for a late stop and not sufficient, and who is on decides (m = 4, k = 2, x = 10001 and 10010 stop at 22, 10100 at 23; m = 5, k = 4, x = 111011 stops at 173, 111101 and 111110 at 152). The class was fitted to `cell_rule` output on other noise settings before this commit; here it held on new settings (14 of 14 cells inside it, and the stop positions from `cell_rule` matched PyPhi in all 768 cells). The late stops appear only at m = 4 and m = 5 in this grid; m = 2 and 3 have none.

Post-hoc (not pre-registered, from PyPhi's list of cuts after the run, 14 cells): the cut where each late walk stops severs links of only two or three people. m = 4, k = 2: x = 10100 stops at position 23 on a cut of the people-to-hub links of persons 3 and 4; x = 10001 and 10010 stop at 22 on a cut of both link directions of persons 3 and 4. m = 5, k = 2: all four cells stop at 23 on a cut of the people-to-hub links of persons 3, 4 and 5. For k = m - 1: m = 4, x = 11101 and 11110 stop at 22 on both directions of persons 3 and 4, x = 11011 at 26 on the hub-to-people links of persons 1 and 2; m = 5, x = 110111 at 26 on the hub-to-people links of persons 1 and 2, x = 111011 at 173 on those of persons 2 and 3, x = 111101 and 111110 at 152 on those of persons 4 and 5. So a late stop is a cut of a small group of people, and the list reaches it only after the cuts at positions 0 to 8 all passed. I did not check which side (cause or effect) fails at each.

## The PyPhi lines the argument rests on (pinned commit, package-relative paths)
- `new_big_phi/__init__.py` 380-392: the walk's stop rule (`shortcircuit_func=utils.is_falsy`, line 389); `parallel/__init__.py` 68-80 `shortcircuit` (test at line 77); `utils.py` 111-125 (`is_positive`, `is_falsy`) and `new_big_phi/__init__.py` 115-117 (`bool(sia)` is `is_positive(phi)`).
- `new_big_phi/__init__.py` 394-408 and 290-294: the selection loop over the (truncated) results and `sia_minimization_key`.
- `partition.py` 769-791 and 794-800: the order of cuts, which fixes where in the list the small-group cuts sit.
- `subsystem.py` 1036-1051: the specified states; `utils.py` 45-66 the order in which ties are listed.
- A walk that pulls every cut returns the minimum over all of them, i.e. the full search; so in the 18 never-stop cells PyPhi's reported cut equals the full-search cut (see `full_search_cut`).

## Limits
Threshold hubs with 0 < p, q < 1/2 (plus the p = 0.5 control), 1 <= k <= m, 2 to 5 people, a few noise settings per size (the larger m have fewer). The late class is an empirical description from m <= 5; for m >= 6 I did not run PyPhi (the list for m = 6 has 140,000+ cuts) and do not know whether the class stays the same. The post-hoc description of the late cuts is from 14 cells and not tested.
