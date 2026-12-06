# Hypotheses (committed before the PyPhi run): why line networks stop at position 0 or 1

In `disagreement_predictor_v2` (PR #1145) all 168 line networks stopped the walk, 42 at position 0 and 126 at position 1 (`position_one_proof` explained why threshold hubs never stop at position 1; line networks are outside it). **Line network:** n nodes, node 0 copies itself, node i copies node i - 1, each flipped with probability q (0 < q < 1/2). Node 0's next state does not depend on nodes 1..n-1.

**Derivation, written before any run on this grid** (full version in `laws.py`).
1. Position 1 in PyPhi's list of cuts (n >= 3) is the cut that severs every link from nodes 1..n-1 into node 0. Node 0's transition probability ignores those inputs, so replacing them by fair coins changes no probability, so no cause or effect value: phi at position 1 is exactly 0 (to floating point). PyPhi's stop test is "phi not positive", so the walk stops at position 0 or 1. The same holds for any network whose node-0 column depends only on node 0, and for a hub with p = 0.5 (the control of `position_one_proof`).
2. Position 0 severs the links from node 0 to nodes 1..n-1; only 0 -> 1 is read. It replaces node 1's factor P(x1 | c0) by 1/2. With c* the specified cause state, the factor is 1 - q if c*_0 = x1 and q if not, so the cut raises the probability of c* (cause value below 0, the walk stops at position 0) exactly when c*_0 != x1. When x0 = x1, c*_0 = x0 = x1 and the walk goes on to position 1. When x0 != x1 the two values of c*_0 tie exactly in likelihood and PyPhi's pick (floating-point comparison) decides: I do not predict it.

**Disclosure.** Before writing this I looked at the stored line results of PR #1145 (noise .05, .15, .30; 3 to 5 nodes: stop positions, reported phi) and I printed PyPhi's specified states and the position-0 phi for the 3-node line networks at those noise levels and for a few 4-node states. In those, phi at position 0 was negative exactly in states where c*_0 != x1, which is how I arrived at step 2 (the sign rule is therefore a fit to what I saw plus the argument above, tested here on new noise levels and sizes). I also found while looking that 28 of the 70 line networks that PR #1145 "scored" had a reported score of about 1e-16 (floating-point noise at position 1) and were counted there as disagreements; that is a flaw in PR #1145's H6 description of the line family, and this study's PR corrects its text.

**Test grid** (`laws.py`, seed 20261203, hash in `predictions.json`): line networks with n = 3..7 nodes (7 nodes: 61,888 cuts, never read beyond the second), q = .08, .22, .37, every present state: 744 cells (372 with x0 = x1). Hub cells with p = 0.5 (hub ignores its people; m = 2, 3, 4, k = 1, 2, 3, q = .2, every state): 56 cells. Random networks with node 0 depending only on node 0 (transition entries uniform on [0.02, 0.98], node 0's column from two random values): 450 (150 each at 3, 4, 5 nodes). Control: 450 random networks in which node 0 depends on every node (same distribution as `disagreement_predictor`).

For each cell PyPhi's `system_intrinsic_information` gives the state; `new_big_phi.evaluate_partition` is applied to positions 0 and 1 of PyPhi's list; `new_big_phi.sia` runs on a counting generator to record where the walk stops.

- **H1 (derived).** |phi| < 1e-9 at position 1 in 744 of 744 line cells, and the cut at position 1 severs exactly the links from nodes 1..n-1 into node 0.
- **H2 (derived).** The walk stops at position 0 or 1 in 744 of 744 line cells.
- **H3 (derived, with PyPhi's own c*).** In every line cell, phi at position 0 is below -1e-9 exactly when c*_0 != x1, and above 1e-9 otherwise: 744 of 744.
- **H4 (derived).** Every line cell with x0 = x1 stops at position 1: 372 of 372.
- **H5 (derived, general).** Every node-0-independent random network has |phi| < 1e-9 at position 1 and stops at position 0 or 1: 450 of 450; and the 56 hub cells with p = 0.5 have |phi| < 1e-9 at position 1: 56 of 56.
- **C1 (control, stop as written if it fails).** In the 450 networks where node 0 reads every node, |phi| > 1e-9 at position 1 in at least 99% (at most 4 exceptions). If more than 4 show |phi| <= 1e-9 the "exactly 0" in step 1 is not specific to node 0 ignoring its inputs: I stop and do not write the post as a confirmation.
- **Not predicted:** which value of c*_0 PyPhi picks when x0 != x1, and the share of those cells that stop at 0. Reported as counts.

Refutation: any miss counts against the hypothesis; the post says so and gives the count.
