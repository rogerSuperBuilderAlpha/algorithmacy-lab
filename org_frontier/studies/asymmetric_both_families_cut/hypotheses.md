# Hypotheses (committed before the grid ran): how much a cut of both kinds of links costs when the two kinds of noise are uneven

**Question.** `asymmetric_cut_value` and `asymmetric_cut_cause` gave the cost of cutting people's outgoing links. `asymmetric_hub_cut` gave the cost of cutting the hub's outgoing links to its people. `cause_effect_link_cuts` already combined both families under even rates. This study asks for the cost of a mixed cut — e of the hub's links to people and s of the people's outgoing links — under even and uneven rates.

**Claim.** In the all-on state with a hub that needs everyone, that mixed cut has:

- effect = (hub-to-people effect of e) + (people-outgoing effect of s)
- cause = effect / D

with the two summands and D taken from `asymmetric_hub_cut` and `asymmetric_cut_value` / `asymmetric_noise_law`. When the rates are even, this is `cause_effect_link_cuts.value` for all-on, k = m, Eh = the first e people, S = the first s people, on the matching side. The 0/1 swap sends the k = 1 all-off network to the same formula with the four rates flipped. People-to-people cells do not change the value.

**Predictions (from `laws.py`, stored in `predictions.json`, no PyPhi call).** Fresh official settings, eight 4-tuples, none used in the exploratory probes below, or in the official grids of `asymmetric_cut_value`, `asymmetric_cut_cause`, `asymmetric_hub_cut`, `asymmetric_noise_law`, `spare_cut_value`, or `cause_effect_link_cuts`:

- (0.12, 0.12, 0.17, 0.17) and (0.28, 0.28, 0.19, 0.19) — both rates even
- (0.07, 0.25, 0.16, 0.16) and (0.25, 0.07, 0.16, 0.16) — only the hub's two rates uneven
- (0.12, 0.12, 0.08, 0.29) and (0.12, 0.12, 0.29, 0.08) — only the people's two rates uneven
- (0.07, 0.25, 0.08, 0.29) and (0.25, 0.07, 0.29, 0.08) — both uneven

For each 4-tuple, m = 2, 3, 4, 5, the k = m all-on network and the k = 1 all-off twin (64 networks). Named cuts: (e, s) = (1, 1), and when m >= 3 also (2, 1) and (1, 2), taking the first e people for the hub-to-people links and the first s people for the people-outgoing links. Smallest predicted one-and-one effect on the grid: 0.232371 (m = 5, all-off, 0.07 / 0.25 / 0.08 / 0.29). Smallest predicted one-and-one cause: 0.093538 (m = 5, all-on, 0.28 / 0.28 / 0.19 / 0.19).

**Disclosure of what I had seen before writing this.** I ran PyPhi at ten off-grid cells, none of them official: (0.13, 0.13, 0.11, 0.11) at m = 3, (e, s) = (1, 1); (0.18, 0.18, 0.22, 0.22) at m = 4, (e, s) = (1, 1), (2, 1), and (1, 2); (0.05, 0.28, 0.17, 0.17) at m = 3, (e, s) = (1, 1); (0.13, 0.13, 0.09, 0.30) at m = 3, (e, s) = (1, 1); (0.05, 0.28, 0.09, 0.30) at m = 4, (e, s) = (1, 2); (0.32, 0.11, 0.18, 0.07) at m = 2, (e, s) = (1, 1); and the all-off twins of (0.05, 0.28, 0.09, 0.30) at m = 3 and of (0.32, 0.11, 0.18, 0.07) at m = 2. Those probes matched the effect formula and the cause formula to float precision (largest difference 6.7e-16), including full versus hub-only people-outgoing cells (exact match in every probe). The official 4-tuples had not been run. The even-rate algebra against `cause_effect_link_cuts` is a control, not a new run.

Systems per cell, PyPhi pinned at b78d0e342: `new_big_phi.sia` of the named network, and `new_big_phi.integration_value` on both the effect side and the cause side of the named cuts, with the system state PyPhi picks.

Controls (run first; any miss means stop and write no result post):
- **C1** for every official even-rate (m, p, q, e, s), the new effect formula equals `cause_effect_link_cuts.value` for all-on, k = m, Eh = the first e people, S = the first s people, side = effect, and the new cause formula equals the same function on the cause side (<= 1e-6). Algebraic; no extra PyPhi call.
- **C2** for every official twin network, system phi equals `asymmetric_noise_law` (<= 1e-6). 64 networks.

Hypotheses (every bar must be met in all cells; a miss is a refutation as written):
- **H1 (one-and-one effect).** For every official all-on k = m network, the effect of the (e, s) = (1, 1) mixed cut equals `predict_effect` (<= 1e-6). 32 networks.
- **H2 (one-and-one cause).** For every official all-on k = m network, the cause of that same cut equals `predict_cause` (<= 1e-6). 32 networks.
- **H3 (the other mixed pairs).** For every official all-on k = m network with m >= 3, the effect and the cause of the (2, 1) and (1, 2) mixed cuts equal the formulas (<= 1e-6). 24 networks × 2 pairs × 2 sides.
- **H4 (all-off is the rate flip).** For every official all-off k = 1 network, the effect and the cause of the (1, 1) mixed cut equal the rate-flipped formulas (<= 1e-6), and, when m >= 3, so do the (2, 1) and (1, 2) cuts.
- **H5 (people-to-people cells do not change the value).** For every official named mixed cut on every official twin, the full people-outgoing cells and the hub-only people-outgoing cells have the same effect and the same cause (exact 0.0, or <= 1e-6).

## Official settings

The eight 4-tuples and the 64 networks are listed in `predictions.json`. None of the exploratory probes used those 4-tuples.
