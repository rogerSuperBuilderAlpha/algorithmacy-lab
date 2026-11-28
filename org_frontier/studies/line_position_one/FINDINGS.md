# Findings: why line networks stop at position 0 or 1

Pinned PyPhi b78d0e342d37175cbd55cf35a6d52ae035b4c50f (`results.json` records 1.2.1.dev1470+gb78d0e342). 1,700 cells (grids in `hypotheses.md`). Derivation, hypotheses and the control: commit fcfc9ed5, before any PyPhi run on this grid (a two-cell `--quick` check of line cells at n = 3 and 4 ran after it and before the full run; both matched; earlier I also looked at PyPhi's states and position-0 phi for 3-node line networks at other noise levels, disclosed in `hypotheses.md`). In each cell PyPhi's `system_intrinsic_information` gave the specified states, `new_big_phi.evaluate_partition` was applied to positions 0 and 1 of PyPhi's list of cuts, and `new_big_phi.sia` ran on a counting generator to record where the walk stops.

| | Result |
|---|---|
| H1 phi at position 1 = 0 in all line cells, cut at position 1 = links into node 0 | 744/744 (largest abs phi 3.7e-15) |
| H2 the walk stops at position 0 or 1 in all line cells | 744/744 |
| H3 phi at position 0 below -1e-9 exactly when PyPhi's c*_0 != x1, above 1e-9 otherwise | 744/744 (smallest abs phi at position 0: 0.0083) |
| H4 every line cell with x0 = x1 stops at position 1 | 372/372 |
| H5 node-0-independent random networks: abs phi < 1e-9 at position 1 and stop at 0 or 1 | 450/450 (largest abs phi 9.0e-16); hub cells with p = 0.5: abs phi at position 1 < 1e-9 | 56/56 |
| C1 (control) networks where node 0 reads every node: abs phi > 1e-9 at position 1 (bar 446 of 450) | 450/450 (smallest abs phi 1.6e-4) |

Line stop positions by size (position 0 / position 1): 3 nodes 6 / 18, 4 nodes 12 / 36, 5 nodes 24 / 72, 6 nodes 48 / 144, 7 nodes 96 / 288. PyPhi pulled 2,199 cuts in the 1,250 cells where the walk was run (all but the 450 dependent control networks, where only phi at position 1 was computed).

## The argument
1. Position 1 in the list (n >= 3) is the cut of every link from nodes 1..n-1 into node 0 (checked by the cut matrix in the 744 line, 450 independent and 450 dependent random cells: 1,644 of 1,644; not checked in the hub cells). Node 0's transition probability in a line network depends on node 0 only, so replacing the severed inputs by fair coins changes nothing: the partitioned and the unpartitioned repertoires are identical, phi is 0 up to floating point (at most 3.7e-15 here), and PyPhi's stop test (phi not positive) fires at position 1 unless position 0 stopped first.
2. Position 0 severs the links from node 0 to the others; only 0 -> 1 is read. The cut replaces node 1's factor by 1/2. If PyPhi's cause state has c*_0 equal to x1, that factor was 1 - q > 1/2 and the cut lowers the probability of c* (positive phi); if c*_0 differs from x1 the factor was q < 1/2 and the cut raises it (negative phi, stop at 0). When x0 = x1, c*_0 = x0 = x1, so the walk always passes position 0 (H4).
3. The same step 1 applies to any network whose node-0 column depends only on node 0 (H5, 450/450) and to a hub with p = 0.5. It does not apply when node 0 reads other nodes (C1, 450/450 nonzero).

## What was not predicted
When x0 differs from x1 both values of c*_0 give exactly the same likelihood, so PyPhi's pick decides. In 372 such cells 186 stop at position 0 and 186 at position 1, and the 186 stops are exactly the cells where PyPhi picked c*_0 = x0 (the same 186; H3 holds with PyPhi's own c*). Post-hoc (not predicted): in this grid the pick is c*_0 = 0, the first value, in all but 2 of the 372 cells. At every q (.08, .22, .37) the 62 cells with (x0, x1) = (0, 1) stop at position 0 and the 62 with (1, 0) stop at position 1, except one cell in each group at q = .08. It is not simply "the first value" in general: in the 3-node line networks of PR #1145 (q = .05, .15, .30) the pick was c*_0 = 1 for x = (1, 0, *) at q = .05 and for (1, 0, 0) and (0, 1, 1) at q = .30 (stops at position 0 in those cells). I believe this is floating-point tie-breaking in PyPhi's choice of the specified state (`subsystem.py` 1036-1051 takes the first of the states whose information equals the maximum), but I did not test that.

## Hub cells with p = 0.5
40 of the 56 hub cells stopped at position 1 as in `position_one_proof`'s control; in the other 16 the walk pulled no cut at all (PyPhi returned before reading the list; I did not investigate why, and none of them affects H5, which only uses phi at position 1).

## Correction to `disagreement_predictor_v2` (PR #1145)
While preparing this study I found that 28 of the 70 line networks that PR #1145 counted as "scored with a negative reported score, disagree" had a reported score of about -1e-16 (the position-1 cut with phi exactly 0), and their "disagree" came from differences of that size. The truly negative line networks are the 42 that stop at position 0. Corrected structured numbers: 174 scored (132 parity hub, 42 line), v2 right in 154 (88.5%), always-disagree right in 166 (95.4%), 126 line networks with reported phi 0 or about 1e-16 (not 98). H6 still passes on its 60% bar; no random-network result is affected (none of the 717 scored random networks has a score below 1e-9 in magnitude). The text of that study's FINDINGS, README and post is corrected in this PR; its `results.json` is unchanged.

## The PyPhi lines the argument rests on (pinned commit, package-relative paths)
- `new_big_phi/__init__.py` 380-392: the walk's stop rule (`shortcircuit_func=utils.is_falsy`, line 389); `parallel/__init__.py` 68-80 `shortcircuit` (test at line 77); `utils.py` 111-125 (`is_positive`, `is_falsy`) and `new_big_phi/__init__.py` 115-117 (`bool(sia)` is `is_positive(phi)`; positive up to PyPhi's precision). This is the sequential walk (`config.PARALLEL` false).
- `partition.py` 769-791 and 794-800: the order of cuts, in which position 1 is the cut of all links into node 0 for every n >= 3 (checked here by the cut matrix).
- `subsystem.py` 1036-1051: the specified states (first of the ties); `utils.py` 45-66 the order in which ties are listed.

## Limits
One line wiring (self-loop at node 0), noise .08, .22, .37, 3 to 7 nodes; random networks with node 0 independent of the rest at 3 to 5 nodes. The argument says where the walk stops at the first two positions only; it does not say what happens in networks where another node, whose cut is later in the list, ignores its inputs. The tie pick is described, not explained. No cell here used a state for which PyPhi short-circuits for a missing cause or effect except the 16 hub cells above.
