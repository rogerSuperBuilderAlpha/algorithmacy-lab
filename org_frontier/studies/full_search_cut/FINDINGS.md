# Findings: a full search over every cut against the cut PyPhi reports

Pinned PyPhi b78d0e342d37175cbd55cf35a6d52ae035b4c50f. Part A: the 384 cells of `specified_state_ties` (threshold hubs, m = 2..5 people). Part B: 200 random 3-node and 100 random 4-node networks (seed 20261128, fully connected, per-node probabilities uniform from 0.02 to 0.98, random present state). Predictions: `predictions.json`, commit 32dd92f9, written before any PyPhi run. For every network the system state came from `new_big_phi.system_intrinsic_information`; every cut was evaluated with PyPhi's own `new_big_phi.evaluate_partition`; the FULL SEARCH takes the smallest `sia_minimization_key` over all cuts; PyPhi's answer is `new_big_phi.sia` on the same state. The PyPhi walk (stop at the first cut that is not positive, then take the best key seen) was also replayed on the same cut values and matched `sia` in 684/684 networks.

| | Result |
|---|---|
| H1 full-search lowest score within 1e-6 of prediction, bar >= 95% (A) | 384/384 |
| H2 full-search cut inside the predicted tied set, bar >= 90% (A) | refuted as written: 329/384 = 85.7% |
| H3 cells where PyPhi's score is above the full-search minimum, predicted 316, window 300 to 332 (A) | 316 |
| H4 zero-trap cells (PyPhi reports phi exactly 0, full search strictly negative), predicted 50, window 45 to 55 (A) | 50 |
| H5 PyPhi phi > 0 implies the full search agrees, and the full search is positive nowhere else (A) | 384/384 |
| H6 full-search phi not positive implies PyPhi phi not positive (A) | 374/374 |
| R1 PyPhi phi > 0 implies same cut and phi (B) | 79/79 |
| R2 full-search score never above PyPhi's (B) | 300/300 |
| R3 networks where the full search is lower, guess 2% to 40% (B) | 103/300 = 34.3% (inside the window; the guess had no model behind it) |
| R4 every disagreement has PyPhi phi <= 0 (B) | 103/103 |

## Where PyPhi's answer comes from (pinned commit, package-relative paths)
- `new_big_phi/__init__.py` 380-392: `MapReduce(evaluate_partition, partitions, ..., shortcircuit_func=utils.is_falsy, ...)`; the stop is the argument on line 389. `parallel/__init__.py` 68-80 (`shortcircuit`, the test on line 77) is what ends the walk.
- `new_big_phi/__init__.py` 394-408: the selection loop keeps the smallest `sia_minimization_key` (290-294: `(normalized_phi, -phi)`) of the cuts that were evaluated; 115-117 and `utils.py` 111-125 make a cut with phi <= 0 (within PyPhi's precision) stop the walk.
- Comparisons of keys use `PyPhiFloat` (`data_structures/pyphi_float.py` 8-26): two normalized values closer than PyPhi's precision count as equal, and then the larger phi wins. This is not the same as comparing plain floats (see the run defect below).
- Cut order: `partition.py` 769-791 and 794-800.

## What the data say
- Part A. PyPhi stopped in 374 of 384 cells (as predicted) and read 4,937 of the 1,161,600 cuts over all 384 cells. In 316 cells its reported score is above the full-search minimum (m = 2: 16, m = 3: 68, m = 4: 112, m = 5: 120); the median gap is 0.022 in score units, the largest 0.222. In 306 cells the reported phi differs from the full-search phi.
- In 50 cells PyPhi reports phi = 0 exactly (a cut whose value is zero stops the walk) while the full search finds a strictly negative phi.
- Example: m = 3, k = 3, p = .12, q = .15, present state 1101. PyPhi stops at the third cut and reports phi = -0.0895; the full search finds a cut with phi = -0.7554 (score -0.2518 against -0.0298).
- Only 10 of the 384 cells have a positive phi; there PyPhi never stops, so it IS the full search: H5, H6, R1 and R2 only say that the early stop never changes whether phi is positive and never reports a lower score than a full search. They are consistency checks with a short proof (the walk reads a prefix of the list, so its minimum cannot be lower; a cut with phi <= 0 stops the walk, and the reported key is then at most that cut's; if nothing stops it, it read every cut), not independent tests.
- Part B. PyPhi reports phi > 0 in 79 of 300 random networks (59 of 200 with 3 nodes, 20 of 100 with 4); in all of them it never stops and equals the full search. In the other 221 it stops (positions 0, 1, 2, 7 are the most common) and in 103 of them (71 of 200 three-node, 32 of 100 four-node networks) the full search finds a lower score; the median gap is 0.032, the largest 0.218. In none of the 300 networks does the answer to "is phi positive" differ between the two.
- No zero-trap case appeared among the random networks (0 of 300): no cut in these networks had a value of exactly zero.

## H2 refuted as written, and a post-hoc cause
H2 asked that PyPhi's full-search cut sit in the tied set predicted from my specified-state pick. It missed in 55 of 384 cells (48 at m = 4, 7 at m = 2). These are exactly the 55 cells in which PyPhi's specified cause state differs from my tie pick (the last-bit float splits of `specified_state_ties`): in cells where PyPhi's state matched my pick, H2 held every time (329/329). Post-hoc (`posthoc.py`, written after the run): re-predicting the tied cut set from the link rule with PyPhi's own cause and effect states (stored by `run.py`) puts PyPhi's full-search cut inside the set in 384/384 cells. That is a post-hoc fit, not a new test.

## Run defect and peeks (disclosure)
- First run: my full search compared plain floats, but PyPhi's comparison key uses `PyPhiFloat` (above). In one cell (m = 3, k = 1, p = .02, q = .35, state 0000) three cuts have a normalized phi equal to within 1e-16 and different phi; plain floats picked a different cut from PyPhi's. That run gave H5 383/384, H2 328/384 and replay 683/684 (`results/first_run_scores.json`). I changed `run.py` to use PyPhi's own `sia_minimization_key`, re-ran everything, and report the second run. The hypotheses and predictions were not changed.
- After the first run I printed all cut values for two cells (m = 2, k = 1, p = .12, q = .15, state 001, and the m = 3 cell above) to find the cause of the misses.
- `--quick` was run once on two cells (m = 3, k = 3, p = .12, q = .15, states 1101 and 1111) before the full run.

## Limits
Threshold hubs of 2 to 5 people and random fully connected networks of 3 and 4 nodes; one partition scheme (SET_UNI/BI) and one tolerance (1e-9) for "equal" cut values in my sets. The full search here is "every cut in PyPhi's list", the same list PyPhi walks. The phi values are cut-by-cut values at the specified state; I did not search over states. Walk position is counted from 0.
