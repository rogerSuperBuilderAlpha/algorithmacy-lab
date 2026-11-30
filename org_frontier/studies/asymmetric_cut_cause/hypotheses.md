# Hypotheses (committed before the grid ran): how much the other side of a one-person cut costs

**Question.** `asymmetric_cut_value` (PR #1233) gave the *effect* of a named cut of s people's outgoing links, when that cut is not free, under even or uneven rates. `cause_effect_link_cuts` already had the matching *cause* rule under even rates: the same likelihood ratio, but weighted by P/D instead of P. This study asks for that cause-side value under even and uneven rates.

**Claim.** In the all-on state with a hub that needs everyone, the cause of that named cut is the effect value already found, divided by D:

- P = (1 - p10) (1 - q10)^m
- D = 2^m h (a + q01^m), with a = (1 - q10)^m, r = 2^{-m}, h = r (1 - p10) + (1 - r) p01
- rho = 2^{-s}, lam = rho (1 - p10) + (1 - rho) p01
- cause = (P / D) log2((1 - p10) / lam)

When the rates are even this is exactly `cause_effect_link_cuts.value` for all-on, k = m, Eh = (), S = the first s people, side = cause. The 0/1 swap sends the k = 1 all-off network to the same formula with the four rates flipped. People-to-people cells do not change the score.

**Predictions (from `laws.py`, stored in `predictions.json`, no PyPhi call).** Fresh official settings, eight 4-tuples, none used in the exploratory probes below, or in the official grids of `asymmetric_cut_value`, `asymmetric_noise_law`, `spare_cut_value`, or `cause_effect_link_cuts`:

- (0.14, 0.14, 0.12, 0.12) and (0.26, 0.26, 0.21, 0.21) — both rates even
- (0.08, 0.23, 0.12, 0.12) and (0.23, 0.08, 0.12, 0.12) — only the hub's two rates uneven
- (0.14, 0.14, 0.05, 0.26) and (0.14, 0.14, 0.26, 0.05) — only the people's two rates uneven
- (0.08, 0.23, 0.05, 0.26) and (0.23, 0.08, 0.26, 0.05) — both uneven

For each 4-tuple, m = 2, 3, 4, 5, the k = m all-on network and the k = 1 all-off twin (64 networks). Named cuts: every outgoing cell of the first s people, and the same cuts with only the people->hub cells, for s = 1 and (when m >= 3) s = 2. Smallest predicted one-person cause on the grid: 0.047499 (s = 1, m = 5, all-off, 0.26 / 0.26 / 0.21 / 0.21).

**Disclosure of what I had seen before writing this.** I ran PyPhi at seven off-grid cells: (0.13, 0.13, 0.17, 0.17) at m = 3; (0.25, 0.25, 0.22, 0.22) at m = 4; (0.05, 0.27, 0.17, 0.17) at m = 3; (0.13, 0.13, 0.09, 0.28) at m = 3; (0.05, 0.27, 0.09, 0.28) at m = 4; and (0.32, 0.12, 0.18, 0.06) at m = 2 and at m = 5; both twins at each, s = 1 and (where m >= 3) s = 2, both the full named cut and the people->hub-only cut. Those probes matched the formula to float precision, the two cuts agreed exactly (difference 0.0), and the even-rate probe agreed with `cause_effect_link_cuts.value`. The official 4-tuples had not been run.

Systems per cell, PyPhi pinned at b78d0e342: `new_big_phi.sia` of the named network, and `new_big_phi.integration_value` on the cause side (and, for the C3 check, the effect side) of the named cuts, with the system state PyPhi picks.

Controls (run first; any miss means stop and write no result post):
- **C1** for every official even-rate (m, p, q, s), the new formula equals `cause_effect_link_cuts.value` for all-on, k = m, Eh = (), S = the first s people, side = cause (<= 1e-6). Algebraic; no extra PyPhi call.
- **C2** for every official twin network, system phi equals `asymmetric_noise_law` (<= 1e-6). 64 networks.
- **C3** for every official twin network and s, the measured cause equals the measured effect divided by D (<= 1e-6).

Hypotheses (every bar must be met in all cells; a miss is a refutation as written):
- **H1 (one-person cause, all-on).** For every official all-on k = m network, the cause of the full one-person named cut equals `predict_on` (<= 1e-6). 32 networks.
- **H2 (two-person cause, all-on).** For every official all-on k = m network with m >= 3, the cause of the full two-person named cut equals `predict_on` (<= 1e-6). 24 networks.
- **H3 (people-to-people cells do not change it).** In every official twin network, the people->hub-only cut equals the full named cut on the cause side (<= 1e-6), for s = 1 (64) and s = 2 (48).
- **H4 (all-off is the rate flip).** For every official all-off k = 1 network, the cause of the full one-person named cut equals `predict_off` (<= 1e-6), and, when m >= 3, so does the two-person cut. 32 and 24 networks.

## Official settings

The eight 4-tuples and the 64 networks are listed in `predictions.json`. None of the exploratory probes used those 4-tuples.
