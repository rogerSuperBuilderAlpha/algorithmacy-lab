# Hypotheses (committed before the grid ran): how much a cut from the hub to its people costs when the two kinds of noise are uneven

**Question.** The earlier named-cut studies measured cuts of people's outgoing links to the hub. The other family of links is the hub's outgoing links to its people. `cause_effect_link_cuts` already gave both the cause and the effect of any set of those links under even rates. `asymmetric_noise_law` replaced the even-rate people term with q_cut = ((1-q10)+q01)/2. This study asks for the cost of cutting e of those hub-to-people links under even and uneven rates.

**Claim.** In the all-on state with a hub that needs everyone, cutting e of the hub's links to people has:

- P = (1 - p10) (1 - q10)^m
- q_cut = ((1 - q10) + q01) / 2
- Lh = log2((1 - q10) / q_cut)
- D as in `asymmetric_noise_law`
- effect = P e Lh
- cause = (P / D) e Lh

When the rates are even, Lh = log2(2(1-q)), and the effect value is `cause_effect_link_cuts.value` for all-on, k = m, Eh = the first e people, S = (), side = effect. The 0/1 swap sends the k = 1 all-off network to the same formula with the four rates flipped. The two sides differ only by the factor D.

**Predictions (from `laws.py`, stored in `predictions.json`, no PyPhi call).** Fresh official settings, eight 4-tuples, none used in the exploratory probes below, or in the official grids of `asymmetric_cut_value`, `asymmetric_cut_cause`, `asymmetric_noise_law`, `spare_cut_value`, or `cause_effect_link_cuts`:

- (0.16, 0.16, 0.14, 0.14) and (0.30, 0.30, 0.20, 0.20) — both rates even
- (0.09, 0.21, 0.18, 0.18) and (0.21, 0.09, 0.18, 0.18) — only the hub's two rates uneven
- (0.16, 0.16, 0.06, 0.27) and (0.16, 0.16, 0.27, 0.06) — only the people's two rates uneven
- (0.09, 0.21, 0.06, 0.27) and (0.21, 0.09, 0.27, 0.06) — both uneven

For each 4-tuple, m = 2, 3, 4, 5, the k = m all-on network and the k = 1 all-off twin (64 networks). Named cuts: the first e of the hub's links to people, for e = 1 and (when m >= 3) e = 2. Smallest predicted one-link effect on the grid: 0.145110 (e = 1, m = 5, all-off, 0.09 / 0.21 / 0.06 / 0.27). Smallest predicted one-link cause: 0.047419 (e = 1, m = 5, all-off, 0.30 / 0.30 / 0.20 / 0.20).

**Disclosure of what I had seen before writing this.** I ran PyPhi at the same seven off-grid cells used to explore the cause of a people-outgoing cut: (0.13, 0.13, 0.17, 0.17) at m = 3; (0.25, 0.25, 0.22, 0.22) at m = 4; (0.05, 0.27, 0.17, 0.17) at m = 3; (0.13, 0.13, 0.09, 0.28) at m = 3; (0.05, 0.27, 0.09, 0.28) at m = 4; and (0.32, 0.12, 0.18, 0.06) at m = 2 and at m = 5; both twins at each, e = 1 and (where m >= 3) e = 2. Those probes matched both the effect formula and the cause formula to float precision. The official 4-tuples had not been run. The even-rate algebra against `cause_effect_link_cuts` is a control, not a new run.

Systems per cell, PyPhi pinned at b78d0e342: `new_big_phi.sia` of the named network, and `new_big_phi.integration_value` on both the effect side and the cause side of the named cuts, with the system state PyPhi picks.

Controls (run first; any miss means stop and write no result post):
- **C1** for every official even-rate (m, p, q, e), the new effect formula equals `cause_effect_link_cuts.value` for all-on, k = m, Eh = the first e people, S = (), side = effect, and the new cause formula equals the same function on the cause side (<= 1e-6). Algebraic; no extra PyPhi call.
- **C2** for every official twin network, system phi equals `asymmetric_noise_law` (<= 1e-6). 64 networks.

Hypotheses (every bar must be met in all cells; a miss is a refutation as written):
- **H1 (one-link effect).** For every official all-on k = m network, the effect of cutting one hub-to-person link equals `predict_effect_on` (<= 1e-6). 32 networks.
- **H2 (one-link cause).** For every official all-on k = m network, the cause of that same cut equals `predict_cause_on` (<= 1e-6). 32 networks.
- **H3 (two-link values).** For every official all-on k = m network with m >= 3, the effect and the cause of cutting two hub-to-person links equal the formulas (<= 1e-6). 24 and 24 networks.
- **H4 (all-off is the rate flip).** For every official all-off k = 1 network, the effect and the cause of the one-link cut equal the rate-flipped formulas (<= 1e-6), and, when m >= 3, so do the two-link cuts. 32 + 32 and 24 + 24 networks.

## Official settings

The eight 4-tuples and the 64 networks are listed in `predictions.json`. None of the exploratory probes used those 4-tuples.
