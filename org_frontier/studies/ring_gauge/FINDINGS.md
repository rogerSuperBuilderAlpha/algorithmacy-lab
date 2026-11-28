# Findings: why ring phi is the same in every present state

Pinned PyPhi b78d0e342d37175cbd55cf35a6d52ae035b4c50f. 46 test networks (seed 20261201; 30 invertible with 312 tested cells, 16 singular with 176 cells) and 8 control hubs. The derivation, predictions and bars: commit 19cb145a, before any of these networks ran (two earlier looks are disclosed in `hypotheses.md`). For each network and tested state PyPhi's `system_intrinsic_information` gave the specified states, `new_big_phi.sia` the system phi, and for networks of 3 or 4 nodes `evaluate_partition` every cut value.

| | Result |
|---|---|
| H1 invertible networks: phi identical across states (1e-9) | 30/30 (23 with phi > 0, 7 with phi = 0 in every state) |
| H2 c* = A^-1 (x XOR b), e* = A x XOR b in every cell | 312/312 |
| H3 whole cut list identical across states (3 and 4 nodes) | 20/20 |
| H4 singular networks: states in the image share one phi | 16/16 |
| H5 singular networks: phi differs across states, bar >= 90% | 8/16 = 50% (REFUTED as written) |
| C1 (control) threshold hubs: phi varies with the state | 8/8 |

## The argument (full version in hypotheses.md)
Each node is a noisy parity of the past state. For an invertible A the shift c -> c XOR A^-1 (x XOR b) is a one-to-one map of past states that keeps the uniform distribution (what a cut puts in place of a severed input) and makes the evidence for state x look exactly like the evidence for the all-off state. So the specified states are the shifted/rotated copies of x, every cut value is unchanged, and phi does not depend on x. A ring of copies is the cyclic shift, which is invertible for every size; nothing about rings beyond that is used.

## Numbers
- Copy rings (2 each at 3, 4, 5, 6 nodes, unequal noise per node): phi 0.60849, 0.64189 (3 nodes), 0.51263, 0.08522 (4), 0.2714, 0.11634 (5), 0.04622, 0.08491 (6); each identical in every tested state (8 states at 3 nodes, 16 at 4, 8 at 5, 4 at 6).
- Rings with random offsets (some links invert): 0.12403, 0.09153 (3), 0.61701, 0.16961 (4), 0.02267, 0.03022 (5); also state-independent. Random invertible networks: phi 0.358 down to 0.035 where positive; 7 of the 16 have phi = 0 in every state (the system is reducible; the claim holds trivially there).
- Control hubs: phi ranges from -0.2414 to 0.7811 across the states of the (2,1) hub, -0.2897 to 0.9374 for (3,1), and so on; every hub varies.

## H5 refuted, and a post-hoc look
H5 expected a state outside the image of A XOR b to change phi. In 8 of 16 singular networks it did not: every state, inside or outside the image, has phi exactly 0 there (sing3.1, 3.2, 3.3, 4.0, 4.1, 4.3, 4.4, 4.5). Post-hoc (not pre-registered): in the 5 singular networks with positive phi inside the image (sing3.4, 3.5, 5.0, 5.1, 5.3) the out-of-image states had lower, negative phi in 5/5 (for example 0.53009 inside and -0.08594 outside for sing3.4); in the 11 with phi = 0 inside the image, 3 had negative phi outside (sing3.0, 4.2, 5.2) and 8 had 0 everywhere. So the claim that out-of-image states differ holds when the system is integrated inside the image and fails when it is reducible anyway. This is a description of 16 networks, not a test.

## The PyPhi lines the argument rests on (pinned commit, package-relative paths)
- `subsystem.py` 1036-1051 and `utils.py` 45-66: the specified state is the state of largest information, ties go to the first state in little-endian order. With q_i < 1/2 the shifted state is the unique maximum when A is invertible (H2 confirms: 312/312).
- `new_big_phi/__init__.py` 369-375 (specified states from `system_intrinsic_information`), 251-253 (`phi = min(...)` of the cause and effect values) and 380-392 (the walk): the quantities that the shift leaves unchanged.

## Limits
Parity networks with 3 to 6 nodes (6 nodes only for rings, 4 states each; 5 nodes with 8 sampled states); noise strictly between 0 and 1/2. Seven invertible networks have phi = 0 everywhere, so H1 there is not informative. The argument covers noisy parity (affine over two states) only; it says nothing about majority or threshold nodes, which the control confirms are state dependent.
