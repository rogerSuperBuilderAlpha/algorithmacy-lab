# Hypotheses (committed before the grid ran): how much a one-person cut costs when the two kinds of noise are uneven

**Question.** `spare_cut_value` (PR #1226) gave a formula for the effect of a named cut of s people's outgoing links, when that cut is not free, under one noise rate for the hub and one for the people. `asymmetric_noise_law` (PR #1219) gave a closed form for *system* phi when the two directions of noise are allowed to differ: a 1 that should have stayed a 1 can have a different rate from a 0 that should have stayed a 0. This study asks for the value of the same named cut under those uneven rates.

**Claim.** In the all-on state with a hub that needs everyone, that named cut is still the people->hub link set of size s, plus people-to-people cells that do not change the score. Replacing those s inputs with fair coins, then applying the hub's two rates, gives:

- P = (1 - p10) (1 - q10)^m
- rho = 2^{-s}
- lam = rho (1 - p10) + (1 - rho) p01
- effect = P log2((1 - p10) / lam)

For s = 1, lam is the midpoint ((1 - p10) + p01) / 2. When p01 = p10 and q01 = q10 this is exactly `spare_cut_value.effect`. The 0/1 swap sends the k = 1 all-off network to the same formula with the four rates flipped. When the rates are uneven, the two twins are *not* equal: each follows the formula on its own side.

**Predictions (from `laws.py`, stored in `predictions.json`, no PyPhi call).** Fresh official settings, eight 4-tuples, none used in the exploratory probes below, or in the official grids of `asymmetric_noise_law` or `spare_cut_value`:

- (0.10, 0.10, 0.15, 0.15) and (0.22, 0.22, 0.28, 0.28) — both rates even
- (0.06, 0.29, 0.15, 0.15) and (0.29, 0.06, 0.15, 0.15) — only the hub's two rates uneven
- (0.10, 0.10, 0.07, 0.31) and (0.10, 0.10, 0.31, 0.07) — only the people's two rates uneven
- (0.06, 0.29, 0.07, 0.31) and (0.29, 0.06, 0.31, 0.07) — both uneven

For each 4-tuple, m = 2, 3, 4, 5, the k = m all-on network and the k = 1 all-off twin (64 networks). Named cuts: every outgoing cell of the first s people, including people-to-people cells, for s = 1 and (when m >= 3) s = 2; and the same cuts with only the people->hub cells. Smallest predicted one-person effect on the grid: 0.096824 (s = 1, m = 5, all-off, 0.22 / 0.22 / 0.28 / 0.28).

**Disclosure of what I had seen before writing this.** I ran PyPhi at six (p10, p01, q10, q01, m) that are *not* on this grid: (0.12, 0.12, 0.21, 0.21) at m = 3; (0.08, 0.26, 0.14, 0.14) at m = 3; (0.14, 0.14, 0.06, 0.29) at m = 3; (0.08, 0.26, 0.06, 0.29) at m = 4; and (0.35, 0.10, 0.20, 0.05) at m = 2 and at m = 5; both twins at each, s = 1 and (where m >= 3) s = 2, both the full named cut and the people->hub-only cut. Those probes matched the formula to float precision, the two cuts agreed exactly (difference 0.0), and the even-rate probe agreed with `spare_cut_value.effect`. The official 4-tuples had not been run.

Systems per cell, PyPhi pinned at b78d0e342: `new_big_phi.sia` of the named network, and `new_big_phi.integration_value` on the effect side of the named cuts, with the system state PyPhi picks.

Controls (run first; any miss means stop and write no result post):
- **C1** for every official even-rate twin (p01 = p10 and q01 = q10), the new formula equals `spare_cut_value.effect` at that (p, q, s) (<= 1e-6). Algebraic; no extra PyPhi call.
- **C2** for every official twin network, system phi equals `asymmetric_noise_law` (<= 1e-6). 64 networks.

Hypotheses (every bar must be met in all cells; a miss is a refutation as written):
- **H1 (one-person value, all-on).** For every official all-on k = m network, the effect of the full one-person named cut equals `predict_on` (<= 1e-6). 32 networks.
- **H2 (two-person value, all-on).** For every official all-on k = m network with m >= 3, the effect of the full two-person named cut equals `predict_on` (<= 1e-6). 24 networks.
- **H3 (people-to-people cells do not change it).** In every official twin network, the people->hub-only cut equals the full named cut (<= 1e-6), for s = 1 (64) and s = 2 (48).
- **H4 (all-off is the rate flip).** For every official all-off k = 1 network, the effect of the full one-person named cut equals `predict_off` (<= 1e-6), and, when m >= 3, so does the two-person cut. 32 and 24 networks.

## Official settings

The eight 4-tuples and the 64 networks are listed in `predictions.json`. None of the exploratory probes used those 4-tuples.
