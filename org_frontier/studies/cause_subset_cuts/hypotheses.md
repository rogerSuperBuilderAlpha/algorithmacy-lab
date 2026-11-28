# Hypotheses (committed before the run): cause value at the cut of any group of people

Setting: the threshold hub from `cause_cut_repertoire` (hub plus m people who copy it, hub on iff at least k people on), present state all-ones,
commit noise p on the hub, people noise q on each copy. Cause value = the cause-side integration value that PyPhi computes for one named cut
(the cut removes all outgoing links of the named nodes), with the system state PyPhi picks. Not the reported minimum over cuts.

Notation: a = (1-q)^m, r = P(Bin(m,1/2) >= k), h = r(1-2p)+p, D = 2^m h (a + q^m), pi* = (1-p) a / D.
For a group S of s people, t of whom are among the k "on" people in the specified past (people 1..k): rho = P(Bin(s,1/2) >= t), lam = rho(1-2p)+p.

Derivation (by hand, from the cause repertoire, as in cause_cut_repertoire where the single-person and all-people cases held 240/240):

- **H1.** For every group S with t >= 1, the cause value at the cut of S equals pi* log2((1-p)/lam), within 1e-6.
- **H2.** For every group S with t = 0 (only off people), the cause value is exactly 0 (below 1e-9).
- **H3.** (Out of sample, on a new grid.) The hub's cut gives pi* log2(a 2^m), within 1e-6. This was a post-hoc fit in cause_cut_repertoire (48/48), not a derivation, so a pass here only shows the fit is not an accident of that grid; it does not explain it.
- **H4.** Every group value with t >= 1 is strictly positive.
- **H5.** Adding one on person to a group never lowers its cause value, and adding one off person never raises it, at every such pair of groups in every cell.
- **H6.** The largest value over all groups of people is at the group of exactly the on people {1..k}, with value pi* log2((1-p)/(2^-k (1-2p)+p)).

Grid: rules (m,k) = 4-of-1, 4-of-2, 4-of-3, 4-of-4, 5-of-2, 5-of-3, 5-of-4 (m people, threshold k); p in {0.08, 0.20}; q in {0.15, 0.33}. 28 cells, 612 groups
(524 with t >= 1, 88 with t = 0), plus 28 hub cuts.
Predictions are in predictions.json (written by laws.py before any run).

Refutation: a hypothesis is refuted if any cell breaks it by more than the tolerance; the post will say so and give the count.
