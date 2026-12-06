# Hypotheses (committed before the fresh grid ran): is the whole hub above its own parts? Tetrad against its best triad, pentad against its best tetrad

**Question.** With the in-context law of `triad_in_context` (PR #1170) and the whole-hub laws of `system_phi_closed_form`, every subsystem of a hub has a closed-form phi: a subsystem that contains the hub and r of its m people has the in-context law (r, b = m - r) (the whole hub is r = m, the stand-alone law); a subsystem of people only has phi 0. So the laws predict, before running, whether the four-party hub (the tetrad: hub + 3 people) is above its best triad (hub + 2), whether the five-party hub (the pentad: hub + 4) is above its best tetrad, and which subsystem has the largest phi (the main complex).
In every network I look at, the next smaller part is always the best part: for the grid below `laws.py` finds the whole above the next-smaller class exactly when it is above every part.

**Predictions (from `laws.py`, stored in `predictions.json`, no PyPhi call).** Fresh grid: commit noise p in {0.03, 0.09, 0.16, 0.22, 0.28, 0.34, 0.42} x people noise q in {0.04, 0.10, 0.14, 0.22, 0.30, 0.40}: 42 cells, all-on state, none used in earlier studies.
- Tetrad (4 nodes): the whole is above its best triad in 37 of 42 cells, below it in 5 (smallest margin 0.0110). The main complex is the whole in 37 cells, a triad in 5.
- Pentad (5 nodes): the whole is above its best tetrad in 34 of 42 cells; the main complex is the whole in 34 cells, a tetrad in 4 and a triad in 4 (smallest margin 0.0040). So more parties are not always a bigger whole: in 5 of 42 cells for the four-party hub and 8 of 42 for the five-party hub, a part has a larger phi than the whole.
- No cell has a tie (smallest margin 0.004).

**Disclosure.** Nothing of this grid has been run. The in-context law was tested on 35 other cells (`triad_in_context`, all four sub-hub classes (2,1), (2,2), (3,1), (1,3) held), the pair classes on 43 (`pair_in_context`). The comparison here uses only classes already tested on fresh cells: in the tetrad network the triad (r = 2, b = 1) and the pair (r = 1, b = 2); in the pentad network the tetrad (3, 1), the triad (2, 2) and the pair (1, 3); and the whole hubs (m = 3, 4).

Systems per cell, PyPhi pinned at b78d0e342: the tetrad network (4 nodes), all 11 subsystems with at least 2 nodes; the pentad network (5 nodes), all 26 subsystems with at least 2 nodes. (Computing every subsystem also tests the symmetry between people.)

Controls (run first; any miss means stop and write no result post):
- **C1** every people-only subsystem (hub held on) has phi 0, all 5 in the tetrad network and 11 in the pentad network, in all 42 cells (|phi| <= 1e-9).
- **C2** the whole-hub closed form matches PyPhi for m = 3 and 4 in all 42 cells each (<= 1e-6).

Hypotheses (every bar must be met in all cells; a miss is a refutation as written):
- **H1 (the parts).** Every hub-containing subsystem has the in-context law's phi for its class (1e-9): in the tetrad network 3 + 3 + 1 (pairs, triads, whole) per cell, in the pentad network 4 + 6 + 4 + 1 per cell; 42 cells each. (This includes the symmetry between the people.)
- **H2 (tetrad against its best triad).** PyPhi's whole four-party hub is above its best triad in exactly the 37 predicted cells and below it in the other 5 (42/42 signs).
- **H3 (pentad against its best tetrad).** PyPhi's whole five-party hub is above its best tetrad in exactly the 34 predicted cells and below in 8 (42/42 signs).
- **H4 (main complex).** The subsystem with the largest phi, by class, equals the predicted class in 84/84 network-cells (42 tetrad, 42 pentad). Ties between subsystems of the same class are not distinguished (they are symmetric).

Refutation: any bar missed counts as refuted as written. A failed control means I stop. Post-hoc looks are labelled.
