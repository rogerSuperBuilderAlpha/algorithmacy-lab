# Hypotheses (committed before the PyPhi run): a prospective test of the late-stop class

Two earlier studies gave a description of where PyPhi's walk over cuts stops. `early_stop_rule` (PR #1113) fitted an exact stop position (`cell_rule`, no PyPhi) on 640 cells and tested it on 768 others. `late_stop_classes` (PR #1126) described the few cells that stop late (after position 8) or never. Everything so far had up to m = 5 people (6 nodes). Model: threshold hub, node 0 is the hub, nodes 1..m are people; hub next = [at least k people on] flipped with probability p; person next = hub now flipped with probability q. "Stop position" is the position (from 0) in PyPhi's list of cuts of the first cut with phi <= 0 (PyPhi stops there, see `early_stop_rule`).

**What is new here.** Noise settings nobody fitted on, and m = 6 (7 nodes, 61,888 cuts in PyPhi's list), which neither earlier rule was fitted or tested on. The rules are frozen: `laws.py` imports `cell_rule` and `in_late_class` from those studies without change.

**Grid (1,408 predicted cells, 1,406 run).** m = 5 (k = 1..5, every present state, 64 states) at (p,q) = (.07,.33) and (.22,.18): 640 cells. m = 6 (k = 1..6, 128 states) at (p,q) = (.12,.30): 768 cells. The two tight uniform cells at m = 6 (everyone off with k = 1, everyone on with k = 6) are predicted never to stop but are NOT run: a never-stopping walk reads all 61,888 cuts, and I did not budget the time. They are counted as "not run" and excluded from every score. At m = 5 the four tight cells are run (7,896 cuts each).

**Predicted late cells (from `laws.py`, before any PyPhi run on this grid).** Cells with predicted stop above 8: 26 cells. m = 5: positions 22 (3 cells), 23 (5), 24 (3), 26 (2), 152 (2), 173 (1). m = 6: positions 23 (5), 26 (1), 173 (1), 1063 (2), 1212 (1). The m = 6 positions 173, 1063 and 1212 are extrapolations beyond the m <= 5 range in which `cell_rule` was fitted.

**Disclosure.** I ran `laws.py` on this grid (including the m = 6 setting, and with the same functions at a few other noise settings in `late_stop_classes`) and read the predicted late cells before writing these hypotheses. No PyPhi call has been made on any cell of this grid. The earlier rules were frozen before this grid was chosen: I changed neither.

- **H1 (derived in #1126, tested earlier only to m = 5).** The walk never stops in exactly the tight uniform cells: among the run cells, the 4 tight cells at m = 5 never stop, and none of the other 1,402 run cells never stops.
- **H2 (fitted in #1126).** Every run cell with an observed stop position above 8 is in the late class (hub on and k = 2 with exactly one person on, or k = m - 1 with m - 1 people on): 100%.
- **H3.** The observed stop position equals the `cell_rule` position in at least 99% of the 1,406 run cells (at most 14 misses).
- **H4.** The set of cells with observed stop above 8 is exactly the 26 predicted cells, each at its predicted position (26 of 26, and no extra cells).
- **C1 (control, stop as written if it fails).** At p = 0.5 the hub ignores its people. The four tight uniform control cells (m = 5 and 6, everyone off with k = 1 and everyone on with k = m, q = .12) must stop at position 0 or 1 (predicted 1) in 4 of 4. A failed C1 means the derived sufficiency argument is wrong at its boundary: I stop, report the control as failed and do not write the post as a confirmation.

**Run method.** `new_big_phi.sia` gets PyPhi's own `system_intrinsic_information` state and a counting generator over `system_partitions` (lazy; the list is never built at n = 7). Stop = number of cuts pulled minus one when PyPhi pulled fewer cuts than the list holds (n_cuts is 7,896 at n = 6 and 61,888 at n = 7, from earlier studies and checked from the generator for the quick cells); if all were pulled the walk never stopped when the final phi is above 1e-9.

Refutation: any miss counts against the hypothesis; the post gives the count and the cells.
