# Hypotheses (committed before the grid ran): why a hub that needs only some of its people can lose one person for free

**Question.** `threshold_below_m` (PR #1180) found that in a uniform state a threshold hub has positive system phi only for (k = m, all-on) and its twin (k = 1, all-off), and phi 0 in every other (k, uniform state) pair, including every 1 < k < m. `threshold_hub_laws` (post-hoc P1, all-on only, not tested) read the zeros as "a cut of one person's outgoing links costs nothing when the other people alone still reach the threshold." This study derives that claim and tests it on named cuts, in both uniform states, on a fresh grid.

**Claim.** A cut of s people's outgoing links leaves those s people unconstrained and leaves the other m - s people as they are.
- All-on: the remaining m - s people already meet "at least k on" iff s <= m - k, so the hub's next-state chances are unchanged and the cut's effect value is 0.
- All-off: the remaining people are off, and the unconstrained s people can meet the threshold only if s >= k; if s < k the hub's next-state chances are unchanged and the effect value is 0.
For s = 1 these are: free in the all-on state iff k < m, and free in the all-off state iff k > 1. Whenever the one-person cut is free, system phi is 0 (the cut costs nothing on the effect side). Whenever it is not free — (k = m, all-on) and (k = 1, all-off) — system phi is the closed form of `system_phi_closed_form` (they are 0/1 twins). In those two cases the one-person cut itself has a positive effect value; I do not register a closed form for that value, only that it is not zero.

The named cut matrix turns on every outgoing cell of each of the first s people, including people-to-people cells (the same counting as `system_phi_closed_form`).

**Predictions (from `laws.py`, stored in `predictions.json`, no PyPhi call).** Fresh grid: commit noise p in {0.06, 0.17, 0.26, 0.35} x people noise q in {0.07, 0.14, 0.23, 0.34}: 16 cells, none used in the exploratory probes below. For each cell, m = 2, 3, 4, 5, k = 1..m, both uniform states (28 pairs per cell). For each pair: the whole-network system phi, and the effect value of the named one-person cut; for m >= 3 also the named two-person cut. Smallest closed-form system phi on the grid: 0.0466. Of the 28 pairs, 8 are the two twin cases (one per m) and 20 have a free one-person cut.

**Disclosure of what I had seen before writing this.** `threshold_hub_laws` P1 (post-hoc, all-on, a different grid) is the prompt for the derivation; those cells are not reused here. I ran PyPhi at (p, q) = (0.10, 0.08) for m = 2, 3, 4, every k, both states (18 networks): the one-person and two-person effect values were 0 exactly when the rule above says free, and positive otherwise; system phi was 0 when the one-person cut was free and equal to the closed form in the two twin cases; in the twin cases the one-person effect value was the same in the all-on k = m network and the all-off k = 1 network. I also probed three high-noise settings off this grid, (0.32, 0.32), (0.36, 0.40) and (0.20, 0.45), for m = 4, k in {1, 3, 4}, to see that non-free one-person effect values stayed well above 0.01 (smallest 0.0295). No cell of this grid had been run.

Systems per cell, PyPhi pinned at b78d0e342: the whole network for each of the 28 (m, k, state) pairs, plus the effect value of the named one-person cut (and the named two-person cut for m >= 3), evaluated with `new_big_phi.integration_value` on that cut, not only the minimum cut PyPhi reports.

Controls (run first; any miss means stop and write no result post):
- **C1** for (k = m, all-on), m = 2..5, system phi equals the closed form in all 16 cells (<= 1e-6).
- **C2** for (k = 1, all-off), m = 2..5, system phi equals the same closed form in all 16 cells (<= 1e-6).

Hypotheses (every bar must be met in all cells; a miss is a refutation as written):
- **H1 (one-person cut, effect).** For every (m, k, state) in all 16 cells: the effect value of the named one-person cut is 0 (<= 1e-9) when the cut is free (all-on and k < m, or all-off and k > 1), and is greater than 1e-6 when it is not free (the 8 twin pairs).
- **H2 (two-person cut, effect, m = 3, 4, 5).** For every (m, k, state) in all 16 cells: the effect value of the named two-person cut is 0 (<= 1e-9) iff the cut is free (all-on and 2 <= m - k, or all-off and 2 < k), and is greater than 1e-6 otherwise.
- **H3 (system phi follows the free cut).** For every (m, k, state) in all 16 cells: system phi is 0 (<= 1e-9) when the one-person cut is free, and equals the closed form (<= 1e-6) when it is not.

Refutation: any bar missed counts as refuted as written. A failed control means I stop. Post-hoc looks are labelled.
