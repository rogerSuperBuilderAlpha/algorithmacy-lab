# Hypotheses (committed before the run): the likelihood ratio holds for any set of links, cause and effect

Setting: the threshold hub (hub = node 0, m people copy it, hub on iff at least k people on), present state all-ones, commit noise p on the hub, people noise q on each copy.
Until now every cut removed *all* outgoing links of a set of nodes. Here a cut is any non-empty set of the 2m links hub->j and j->hub (j = 1..m). The cut value is PyPhi's cause-side or effect-side integration value for that cut matrix, with the system state PyPhi picks.

Basis (disclosed): `cause_mixed_cuts` and `effect_group_cuts` showed value = weight * log2(uncut / cut likelihood) for node cuts. I extended it link by link on paper: a cut link hub->j makes person j a fair coin, so person j's factor goes from (1-q) to 1/2; a cut link j->hub makes the hub average over person j. No new PyPhi call was made to form these predictions beyond those two studies.

Notation: a = (1-q)^m, D = 2^m h (a+q^m), h = r(1-2p)+p, r = P(Bin(m,1/2) >= k), P = (1-p)a.
For a link set: Eh = people whose hub->j link is cut (e of them); S = people whose j->hub link is cut (s of them, t among people 1..k); people factor = (1/2)^e (1-q)^(m-e).
Cause side: rho = P(Bin(s,1/2) >= t); effect side: rho = P(Bin(s,1/2) >= max(0, k-(m-s))); lam = rho(1-2p)+p; cut likelihood = lam * people factor.
Cause value = (P/D) log2(P / cut), effect value = P log2(P / cut). `laws.py` computes them from the rules alone; `predictions.json` holds every value.

- **H1.** For every link set (2796 cuts), the cause value equals the rule within 1e-6.
- **H2.** For every link set (2796 cuts), the effect value equals the rule within 1e-6.
- **H3.** PyPhi's partitioned forward probability equals the hand-computed cut likelihood within 1e-9 for every link set, on both sides (5592 checks).
- **H4.** (Surprising on the cause side.) Cutting the single link hub->j gives the same positive value for every person j, including people who are off in the past: cause (P/D) log2(2(1-q)), effect P log2(2(1-q)); cutting the single link j->hub gives 0 for an off person j on the cause side. Checked for every person j of every cell (hub->j on both sides), plus every off person (j > k) for the j->hub zero.
- **H5.** The cut value is additive across the two link families: value(Eh, S) = value(Eh, none) + value(none, S) on both sides, for every pair with both non-empty, within 1e-6.

Grid: rules (m, k) = 3-of-1, 3-of-2, 3-of-3, 4-of-2, 4-of-3; p in {0.07, 0.20}; q in {0.10, 0.35}: 20 cells, 2796 link sets (63 per 3-person cell, 255 per 4-person cell).
Refutation: any cut off by more than the tolerance counts against the hypothesis; the post says so and gives the count.
