# Hypotheses (committed before the PyPhi run): the system phi of a threshold hub in any present state, and the cut PyPhi reports

Setting: threshold hub (node 0 = hub, nodes 1..m = people), hub on iff at least k people are on, commit noise p on the hub, people noise q on each copy.
Earlier studies (`system_phi_from_links` #1084, `system_phi_closed_form` #1087) used one present state, all ones, and the all-yes rule k = m.
Here the present state is every one of the 2^(m+1) states. `laws.py` predicts the system phi, the reported cut and the specified states from first principles (the link rule of `cause_effect_link_cuts`, applied at the states the system specifies). It calls no PyPhi function that computes phi; it only takes the order in which PyPhi lists cuts from `pyphi.combinatorics`.

What `laws.py` says (written from the PyPhi source and the earlier link rule):
1. IIT 4.0 analyses the system at the states IT specifies, not at the present state: effect state e* = the next state with the largest intrinsic information, cause state c* likewise (`system_intrinsic_information`). If either information is <= 0 the system gets phi 0 and no cut.
2. A cut link replaces that link's output by a fair coin. Cut value at the specified states: effect P(e*|x) log2(P(e*|x)/Pcut(e*|x)), cause r(c*) log2(P(x|c*)/Pcut(x|c*)), r = P(x|c)/sum of P(x|c). Cut phi is the smaller of the two; it is negative when the specified state is less likely under the uncut system than under the cut one.
3. The cut score is phi / N (N = cut cells). PyPhi walks the cuts in a fixed order and stops at the first cut whose phi is not positive (`MapReduce(..., shortcircuit_func=is_falsy)`), then reports the smallest score among the cuts it has evaluated. So in any state where some cut has phi <= 0, the reported cut is a product of the enumeration order, not the global minimum.

Disclosure of development peeks: while building `laws.py` I ran PyPhi once on the 48 states of m = 3 for k = 1, 2, 3 at p = 0.05, q = 0.10 and saw negative phi values (for example -0.411672) that my first version did not reproduce; reading the PyPhi source for why led to rule 3. After that rule `laws.py` matched all 48 phi values. Those 48 cells are a development fit and are NOT counted below. The grid below uses other (p, q) pairs, plus m = 2, 4 and 5, none of which I ran.

Grid (512 cells): m = 2 (k = 1, 2; (p,q) = (.07,.20), (.10,.25), (.03,.30)), m = 3 (k = 1, 2, 3; same three pairs), m = 4 (k = 1..4; (.07,.20), (.03,.30)), m = 5 (k = 3; (.07,.20)); every present state of each.
`predictions.json` holds each cell. Predicted mix: 16 cells with positive phi, 231 with phi = 0, 265 with phi < 0; 496 cells where PyPhi stops early, of which 412 would report a cut that is not the global minimum score; 0 short-circuit (no cause or effect) cells.
A cell is "clean" when the best specified cause state and the best specified effect state each beat the runner-up by more than 1e-9 (100 cells). In the other 412 cells two states tie and PyPhi says "state ties are arbitrarily broken", so the specified state is not predictable from the numbers; there `laws.py` takes the first state in itertools.product order, and those cells are a separate, stretch test.

- **H1.** In the 100 clean cells PyPhi's specified cause state and effect state equal the predicted c* and e* in 100/100 cells.
- **H2.** In the 100 clean cells PyPhi's system phi equals the prediction within 1e-6 in 100/100 cells, including the 22 negative ones (predicted by sign: 22 negative, 62 zero, 16 positive).
- **H3.** In the 100 clean cells the reported cut matrix equals the predicted cut (every clean cell has a single predicted cut) in 100/100 cells.
- **H4.** (The stopping rule itself.) Among the 64 clean cells where PyPhi is predicted to stop early at a cut that is not the global minimum, PyPhi's reported score is strictly above the lowest score over ALL cuts when I evaluate every cut with `evaluate_partition` myself, in 64/64 cells.
- **H5.** (Duality.) Flipping every bit of the present state and replacing k by m + 1 - k leaves PyPhi's system phi unchanged within 1e-9 in the 100 clean cells (their duals are clean), 100/100.
- **H6.** (Stretch, the 412 tied cells.) With ties broken as stated, phi matches within 1e-6 in at least 90% of the 412 tied cells. This one I expect to fail in part; the number will be reported either way.

Refutation: any cell off by more than the tolerance counts against the hypothesis; the post says so and gives the count.
