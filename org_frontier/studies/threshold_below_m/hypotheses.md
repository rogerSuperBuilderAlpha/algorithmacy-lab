# Hypotheses (committed before the grid ran): hubs that need only k of their m people (k < m)

**Question.** Every closed-form law so far is for a hub that needs all its people (k = m) in the all-on state. What does a hub that needs only k of its m people (1 <= k < m) do, as a whole and in its parts? The earlier `threshold_hub_laws` study found whole phi 0 in all-on k < m cells, and `system_phi_closed_form` had 3 zero cells (m, k) = (2,1), (5,3), (5,4) at one noise setting. Nothing was derived or tested beyond that.

**Claim (a twin symmetry plus a zero rule).** Rule as in `system_phi_from_links`: hub next = 1 iff at least k of the m people are on now (commit noise p); each person copies the hub (people noise q). Swapping every 0 and 1 turns "at least k on" into "at most m - k on", so the k-hub in the all-off state is the (m - k + 1)-hub in the all-on state of the mirrored system; with symmetric noise the mirror leaves phi unchanged. For k = 1 and everyone off, the mirror is the k = m hub with everyone on: **exactly the system the closed-form laws describe** (the hub fires "off" iff all people are off). For all other (k, uniform state) pairs I predict phi 0: for the whole network and for every subsystem (hub plus some people, or people only), the rest of the network held in the same uniform state.

**Predictions (from `laws.py`, stored in `predictions.json`, no PyPhi call).** Fresh grid: commit noise p in {0.04, 0.14, 0.27, 0.38} x people noise q in {0.05, 0.09, 0.16, 0.26, 0.37}: 20 cells.
- Whole network, m = 2, 3, 4, 5 and k = 1..m in both states (28 pairs per cell): phi is the closed-form value of the stand-alone law in exactly 8 pairs ((k = m, on) and (k = 1, off), for each m) and 0 in the other 20 (12 of them intermediate k with 1 < k < m, 8 extreme rules in the wrong state). Smallest positive predicted phi: 0.0317.
- Subsystems with at least two nodes, m = 3 (11 per network) and m = 4 (26): in the 4 positive pairs ((3,3,on), (3,1,off), (4,4,on), (4,1,off)): the in-context law's phi for hub-containing subsystems (class r, b = m - r held in the same state) and 0 for people-only ones; in all other pairs 0 for every subsystem.

**Disclosure of what I had seen before writing this.** An exploratory run of the whole network (not part of this study) at (p, q) = (0.13, 0.07) for m = 2..5, k = 1..m, both uniform states gave exactly the pattern above: closed-form values in the 8 positive pairs, 0 in the other 20. Also at (0.05, 0.10), (0.2, 0.05), (0.3, 0.3), (0.1, 0.02) for the all-on state, m = 2, 3, 4, k < m: 0. An exploratory sweep of m = 3 over all 16 states at (0.1, 0.1) printed negative phi values for states where the people do not all agree (states the network cannot be in after one step); those states are not tested here. I had not run any subsystem of any k < m hub, and no cell of this grid. The k = 1, off parts (the in-context laws seen through the mirror) are untested.

Systems per cell, PyPhi pinned at b78d0e342: the whole networks above (28 pairs, one full-network analysis each), and every subsystem with at least two nodes of the m = 3 and m = 4 networks (for each k, each state).

Controls (run first; any miss means stop and write no result post):
- **C1** the stand-alone closed form matches PyPhi for (k = m, on), m = 2..5, in all 20 cells (<= 1e-6).
- **C2** every people-only subsystem of the k = m, on networks (m = 3, 4) has phi 0 (<= 1e-9), all 20 cells.
- **C3** every hub-containing subsystem of the k = m, on networks (m = 3, 4) has the in-context law's phi (<= 1e-9), all 20 cells.

Hypotheses (every bar must be met in all cells; a miss is a refutation as written):
- **H1 (the mirror twin, whole).** (k = 1, off) whole phi equals the closed form for m = 2..5 (<= 1e-6), 20/20 cells each.
- **H2 (intermediate rules, whole).** For 1 < k < m, both states, m = 3, 4, 5, the whole network has |phi| <= 1e-9: 12 pairs x 20 cells.
- **H3 (extreme rules, wrong state, whole).** (k = 1, on) and (k = m, off), m = 2..5: |phi| <= 1e-9, 8 pairs x 20 cells.
- **H4 (the twin, parts).** Every subsystem (>= 2 nodes) of the (k = 1, off) networks, m = 3 and 4, has the predicted phi (in-context law for hub-containing, 0 for people-only), <= 1e-9: 11 + 26 per cell, 20 cells.
- **H5 (zero rule, parts).** Every subsystem of every other (k, state) network, m = 3 and 4 (10 pairs: m = 3: (1,on), (2,on), (2,off), (3,off); m = 4: (1,on), (2,on), (2,off), (3,on), (3,off), (4,off)), has |phi| <= 1e-9: 11 x 4 + 26 x 6 per cell, 20 cells.

Refutation: any bar missed counts as refuted as written. A failed control means I stop. Post-hoc looks are labelled.
