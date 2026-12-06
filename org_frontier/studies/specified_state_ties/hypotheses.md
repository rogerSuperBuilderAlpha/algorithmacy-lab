# Hypotheses (committed before the PyPhi run): the exact tie-break for the states PyPhi specifies

Open item 1 of `system_phi_any_state` (PR #1101, BACKLOG): in 412 of 512 cells two or more states tie for the most informative cause or effect state, and my guess at PyPhi's pick (first in itertools order) failed often enough that phi matched in only 369 of 412 tied cells. A post-hoc look there found that the rule "node 0 varies fastest, first of the tied states" matched 355 of 412 tie instances.

What the PyPhi source says (pinned b78d0e342, `subsystem.py` `intrinsic_information`): it evaluates every state in `utils.all_states` order (little-endian: node 0 varies fastest), computes `max_information = max(values)`, keeps the states whose float value EQUALS the maximum, and returns the first. So the exact rule is "the first state, in that order, among those whose float equals the float maximum". My formulas give each state's information only up to rounding, so two states tied in exact arithmetic can differ in the last bits of the float PyPhi computes; where they do, PyPhi's pick is whichever float is larger.

`laws.py` predicts the pick as: tied set = states whose formula information is within 1e-9 of the best, pick = first in that order (node 0 fastest); the rest of the chain (cut values, early stop, reported cut) is the rule of `system_phi_any_state`, evaluated at the picked states. It calls no PyPhi function.

Grid (384 cells, none of these (p, q) pairs was used before): m = 2 (k = 1, 2; (p,q) = (.05,.40), (.12,.15)), m = 3 (k = 1, 2, 3; (.12,.15), (.02,.35)), m = 4 (k = 1..4; (.12,.15)), m = 5 (k = 2, 4; (.07,.20)); every present state.
Predicted from `laws.py` (`predictions.json`): 324 cells have a tied cause state, 0 have a tied effect state, 60 have no tie; phi is negative in 270 cells, zero in 104, positive in 10.

Disclosure: the rule's 355/412 on the earlier grid was seen post-hoc; the grid above was not run. I read PyPhi's tie code before writing these predictions.

- **H1.** PyPhi's cause state and effect state are inside the predicted tied sets in 384/384 cells.
- **H2.** (The exact rule.) For every cell, PyPhi's picked cause state equals the first state in PyPhi's order among those whose float information equals the float maximum, using PyPhi's own per-state floats: 384/384 for the cause state and 384/384 for the effect state.
- **H3.** My predicted pick (first tied state, node 0 fastest) equals PyPhi's cause state in at least 80% of the 324 cells with a cause tie. (Earlier grid: 355/412 = 86%.)
- **H4.** Every miss of H3 is float noise: PyPhi's picked state has a float information strictly above the predicted pick's, by less than 1e-12, and PyPhi's exact tie set has exactly one member. 100% of misses.
- **H5.** With this pick rule, PyPhi's system phi equals the prediction within 1e-6 in at least 95% of the 384 cells. (Previous pick rule: 369/412 = 89.6% of tied cells.)
- **H6.** In every cell where H3 holds (the cause state was predicted right), phi and the reported cut both match: 100%.

Refutation: any cell off by more than the tolerance counts against the hypothesis; the post says so and gives the count.
