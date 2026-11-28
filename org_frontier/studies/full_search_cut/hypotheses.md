# Hypotheses (committed before the PyPhi run): a full-search cut against the cut PyPhi reports

Open item 4 of `system_phi_any_state` (PR #1101): PyPhi walks its list of cuts and stops at the first cut whose phi is not positive (`new_big_phi/__init__.py` 380-392, `shortcircuit_func=utils.is_falsy`), then reports the best cut among those it has seen. The FULL-SEARCH variant defined here evaluates every cut with PyPhi's own `evaluate_partition` and reports the smallest `(normalized phi, -phi)`, the rule PyPhi states for the minimum. This study asks how often the two differ and checks that `laws.py` predicts both.

Part A, threshold hubs (the 384 cells of `specified_state_ties`, same grid, same pick rule for tied states). `laws.py` gives both answers from the link rule, with no PyPhi call; `predictions.json` holds each cell.
Predicted from `laws.py`: the two disagree on the lowest score in 316 of 384 cells, on phi in 306, in 50 cells PyPhi reports phi exactly 0 while the full search finds a strictly negative phi (the "zero trap"); full-search phi is positive in 10 cells (the same 10 where PyPhi reports positive), negative in 320, zero in 54; PyPhi's early stop happens in 374 cells.

Part B, random networks (no hub structure): 200 random 3-node and 100 random 4-node networks, each node's probability of being on drawn uniformly from 0.02 to 0.98 for every past state, fully connected, random present state (seed 20261128, generator in `laws.random_cases`). No numbers come from a model here; these are structural claims plus one range guess.

Disclosure: nothing in this study has been run in PyPhi yet. The 50-cell zero-trap count and the 316/306 counts come from `laws.py` on the grid and I did not look at them in PyPhi. The range guess in R3 has no model behind it.

- **H1.** (Part A) The lowest score PyPhi finds when I evaluate every cut equals the predicted full-search score within 1e-6 in at least 95% of the 384 cells.
- **H2.** (Part A) PyPhi's full-search cut matrix is in the predicted set of tied cuts in at least 90% of the 384 cells.
- **H3.** (Part A) The number of cells where PyPhi's reported score is above the full-search minimum by more than 1e-9 is within 5% of 316 (300 to 332).
- **H4.** (Part A) The number of zero-trap cells (PyPhi reports exactly 0, full search strictly negative) is within 10% of 50 (45 to 55).
- **H5.** (Part A) In every cell where PyPhi reports phi > 0 the full search agrees on cut and phi, and the full search is positive in no other cell: 100%.
- **H6.** (Part A) Wherever the full-search phi is not positive, PyPhi's reported phi is not positive either: 100% of the cells.
- **R1.** (Part B) Whenever PyPhi reports phi > 0, the full search gives the same phi and the same cut: 100% of those networks.
- **R2.** (Part B) The full-search minimum score is never above PyPhi's reported score: 100% of the 300 networks.
- **R3.** (Part B, a guess) Between 2% and 40% of the 300 random networks have a full-search score below PyPhi's reported score by more than 1e-9.
- **R4.** (Part B) Every network where the two disagree is one where PyPhi reports phi <= 0: 100% of the disagreements.

Refutation: any cell off by more than the tolerance counts against the hypothesis; the post says so and gives the count.
