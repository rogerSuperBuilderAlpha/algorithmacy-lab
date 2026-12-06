# Hypotheses (committed before the run): one likelihood ratio explains the cause value at every cut

Setting: the threshold hub from `cause_subset_cuts` (hub = node 0, m people copy it, hub on iff at least k people on), present state all-ones, commit noise p on the hub, people noise q on each copy.

What I learned before writing these (exploration, disclosed): in `cause_cut_repertoire` my derived hub-cut value was wrong because I used the normalised cause repertoire. Reading PyPhi's `integration_value` source, the partitioned cause value for this measure uses the *forward* repertoire: the probability of the present state given the specified past state s* = (hub on, people 1..k on). I printed that probability for five cuts of one cell (4-of-2, p = 0.08, q = 0.15): uncut 0.480246 = (1-p)a, hub cut 0.0575 = (1-p)2^-m, person 1 alone 0.261003, hub plus person 1 0.03125, all nodes 0.041094 = h 2^-m. Those five checks are the only PyPhi calls behind these predictions.

Notation: a = (1-q)^m, r = P(Bin(m,1/2) >= k), h = r(1-2p)+p, D = 2^m h (a+q^m), pi* = (1-p)a/D.
For a cut set C: S = the people in C (s of them, t among people 1..k), rho = P(Bin(s,1/2) >= t), lam = rho(1-2p)+p.
Uncut likelihood of the present state: (1-p)a. Cut likelihood: lam times (2^-m if the hub is in C, else a).
Prediction rule: value(C) = pi* log2(uncut / cut). `laws.py` computes this from the rules alone (no PyPhi), `predictions.json` holds all values.

- **H1.** For every cut set C without the hub (452 cuts), the cause value equals the rule, within 1e-6.
- **H2.** For every cut set with the hub and at least one person (452 cuts), the cause value equals the rule, within 1e-6. (Not tested before: nobody has predicted these.)
- **H3.** PyPhi's partitioned forward cause probability of the present state at s* equals the hand-computed cut likelihood for every cut (932 cuts) within 1e-9, and the uncut one equals (1-p)a in all 28 cells.
- **H4.** Adding the hub to any group of people adds exactly pi* log2(a 2^m) to the cause value: value(hub + S) - value(S) = pi* log2(a 2^m) for all 452 groups S, within 1e-6.
- **H5.** The hub alone (28 cuts) and the cut of every node (28 cuts) both match the rule within 1e-6. (Both are included in H1/H2 counts; reported separately because they are the two headline cases.)

Grid: rules (m, k) = 3-of-1, 3-of-2, 3-of-3, 4-of-2, 4-of-3, 5-of-2, 5-of-4; p in {0.06, 0.25}; q in {0.12, 0.40}: 28 cells, 932 cuts (452 without the hub, 28 hub alone, 452 hub plus people).
Refutation: any cut off by more than the tolerance counts against the hypothesis; the post says so and gives the count.
