# Hypotheses (committed before the grid ran): how much a one-person cut costs, when it is not free

**Question.** `spare_person_cut` (PR #1210) derived when a cut of s people's outgoing links is free (effect 0), and showed that in the two twin cases where it is not free — all-on and k = m, and all-off and k = 1 — the effect is positive, but registered no formula for that value. System phi in those cases is the cheaper family cut, a different cut. This study asks for the value of the named people-outgoing cut itself.

**Claim.** In the all-on state with a hub that needs everyone, that named cut is the people->hub link set of size s, plus people-to-people cells that do not change the score (people do not listen to each other). The effect-side rule of `cause_effect_link_cuts` then gives:
- a = (1-q)^m, P = (1-p) a, rho = 2^{-s}, lam = rho(1-2p)+p,
- effect = P log2((1-p)/lam).
For s = 1 this is P log2(2(1-p)). The 0/1 swap sends the k = 1 all-off network to the same formula at the same (p, q). This is exactly `cause_effect_link_cuts.value` for all-on, k = m, Eh = (), S = the first s people, side = effect.

**Predictions (from `laws.py`, stored in `predictions.json`, no PyPhi call).** Fresh official settings, p in {0.09, 0.18, 0.28, 0.38} and q in {0.11, 0.16, 0.24, 0.33}, sixteen pairings, none used in the exploratory probes below, or in `spare_person_cut`, or in `cause_effect_link_cuts`. For each pairing, m = 2, 3, 4, 5, the k = m all-on network and the k = 1 all-off twin (128 networks). Named cuts: every outgoing cell of the first s people, including people-to-people cells, for s = 1 and (when m >= 3) s = 2; and the same cuts with only the people->hub cells, as a check that the people-to-people cells do not change the score. Smallest predicted effect on the grid: 0.025978 (s = 1, m = 5, p = 0.38, q = 0.33).

**Disclosure of what I had seen before writing this.** The formula matches the already-published `spare_person_cut` results on that study's official grid, to float precision (128 one-person twin cuts, max difference 6.7e-16; 96 two-person, max 1.4e-15). That is a post-hoc reading of a published file, not a new run, and those (p, q) cells are not on this grid. I also ran PyPhi at four (p, q) that are *not* on this grid: (0.12, 0.21) for m = 2, 3, 4; (0.31, 0.09) for m = 3; (0.22, 0.27) for m = 4; and (0.40, 0.30) for m = 3 and m = 5; both twins at each, s = 1 and (where m >= 3) s = 2, both the full named cut and the people->hub-only cut. Those probes matched the formula to float precision, and the two cuts agreed exactly. The official pairings had not been run.

Systems per cell, PyPhi pinned at b78d0e342: `new_big_phi.sia` of the named network, and `new_big_phi.integration_value` on the effect side of the named cuts, with the system state PyPhi picks.

Controls (run first; any miss means stop and write no result post):
- **C1** for every official twin network, system phi equals `system_phi_closed_form` (<= 1e-6). 128 networks.
- **C2** for every official (m, p, q) and s in {1} or {1, 2}, the new formula equals `cause_effect_link_cuts.value` for all-on k = m, Eh = (), S = the first s people, side = effect (<= 1e-6). 112 algebraic checks, no extra PyPhi call.

Hypotheses (every bar must be met in all cells; a miss is a refutation as written):
- **H1 (one-person value).** For every official twin network, the effect of the full one-person named cut equals the formula (<= 1e-6). 128 networks.
- **H2 (two-person value).** For every official twin network with m >= 3, the effect of the full two-person named cut equals the formula (<= 1e-6). 96 networks.
- **H3 (people-to-people cells do not change it).** In those same networks, the people->hub-only cut equals the full named cut (<= 1e-6), for s = 1 (128) and s = 2 (96).
- **H4 (twins).** In every official (m, p, q) pair, the all-on k = m and all-off k = 1 networks have the same one-person effect (<= 1e-6), and, when m >= 3, the same two-person effect. 64 and 48 pairs.

Refutation: any bar missed counts as refuted as written. A failed control means I stop. Post-hoc looks are labelled.
