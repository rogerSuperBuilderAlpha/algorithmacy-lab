# Hypotheses (committed before the run): the effect side at every cut is one likelihood ratio too

Setting: the threshold hub from `cause_mixed_cuts` (hub = node 0, m people copy it, hub on iff at least k people on), present state all-ones, commit noise p on the hub, people noise q on each copy.
Effect value = the effect-side integration value PyPhi computes for one named cut (all outgoing links of the named nodes removed), with the system state PyPhi picks.

What I did before writing these (exploration, disclosed): in one cell (4-of-2, p = 0.08, q = 0.15) I printed PyPhi's effect values and effect-side forward probabilities for seven cuts, and found that the effect state is all-ones and that P log2(P / P_C) reproduced all seven values to 6 digits, where P = (1-p)a is the uncut probability of the all-ones next state and P_C is the same probability with the cut nodes' outputs replaced by fair coins. Those seven cuts are the only PyPhi effect-side numbers behind the predictions; the grid below is new.

Notation: a = (1-q)^m, r = P(Bin(m,1/2) >= k), h = r(1-2p)+p, D = 2^m h (a+q^m).
For a cut set C: S = people in C (s of them), need = max(0, k-(m-s)), rho = P(Bin(s,1/2) >= need), lam = rho(1-2p)+p.
P = (1-p)a. P_C = lam times (2^-m if the hub is in C, else a). Rule: effect value(C) = P log2(P / P_C). `laws.py` computes it from the rules alone; `predictions.json` holds every value.

- **H1.** For every cut set (804 cuts), the effect value equals the rule within 1e-6.
- **H2.** Cuts without the hub: the 192 cuts with s <= m-k have effect value exactly 0 (below 1e-9), and the other 196 are strictly positive.
- **H3.** The effect state is all-ones in all 28 cells, and PyPhi's partitioned effect probability of that state equals the hand-computed P_C for every cut (804) and equals P uncut (28), within 1e-9.
- **H4.** At the hub's cut, effect value / cause value = D (the same log-ratio on both sides, weighted by P on the effect side and P/D on the cause side), within 1e-6, in all 28 cells. Cause value comes from PyPhi at the same cut.
- **H5.** For cuts with the hub: adding people to the hub never lowers the effect value (388 groups) and leaves it unchanged exactly when s <= m-k.

Grid: rules (m, k) = 3-of-1, 3-of-2, 3-of-3, 4-of-1, 4-of-2, 4-of-4, 5-of-3; p in {0.04, 0.18}; q in {0.08, 0.30}: 28 cells, 804 cuts (388 without the hub, 28 hub alone, 388 hub plus people).
Refutation: any cut off by more than the tolerance counts against the hypothesis; the post says so and gives the count.
