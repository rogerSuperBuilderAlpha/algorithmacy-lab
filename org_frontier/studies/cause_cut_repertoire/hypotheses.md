# Deriving the spare-voter cause formula from the cause repertoire, and predicting the other single-node cuts

Fixed before any computation for this study. `predictions.json` (from `laws.py`) holds every predicted value. Nothing here has been run or probed.

## Gap

`spare_cause_law` fitted cause φ = g(p)·a/D, and `cut_level_cause_law` showed it is the cause value at the cut of person 1's outgoing links. Backlog items: derive it from the repertoires, and predict the cause value at other single-person cuts and at the hub's cut.

## The derivation (done by hand, disclosed)

Using only the transition rule (no PyPhi run). With the present state all ones and a uniform prior over pasts (h', x'), the cause repertoire is π(h', x') = L_h(x')·L_p(h')/D, where L_h(x') = 1 − p if at least k people are on in x' and p otherwise, L_p(h') = a if h' = 1 and q^m if h' = 0, a = (1 − q)^m, D = 2^m·h·(a + q^m), h = r(1 − 2p) + p. The specified past is s* = (hub on, first k people on, the rest off), with π* = (1 − p)·a/D. Cutting a node's outgoing links replaces that node's influence on its targets by an unconstrained one; the cause value is π*·log2(π*/π_cut(s*)). Working out π_cut(s*) for each cut gives:

- Person j ≤ k (an "on" person): π_cut = a/(2D), so the value is π*·log2(2(1 − p)) = g(p)·a/D, the fitted formula. (Switching that person's input off moves the hub's likelihood from 1 − p to p, which averages to ½.)
- Person j > k (an "off" person): switching that person on still leaves at least k on, so the hub's likelihood stays 1 − p, π_cut = π*, and the value is 0.
- All people's links (Cut P): π_cut = a/(2^m (a + q^m)), value π*·log2((1 − p)/h).
- The hub's links (Cut H): π_cut = (1 − p)/(2·2^m·h), value π*·log2(2a/(a + q^m)).

Consistency with data I had already seen (so not evidence): the first line reproduces the fitted formula and the 40/40 match in `cut_level_cause_law`; the third line is below the first exactly when h > ½, i.e. r > ½ (what H3 of `cut_level_cause_law` found, 16/16); the second line matches the cause value of 0 found for the last person's cut and the minimum cause of 0 in `tied_cut_check`. The fourth line is new and I have not checked it against anything. It does not agree with the form of the Cut H value fitted in `conjunctive_cause_law`, which was fitted to the system's reported value (the cause at the system's minimum partition, which need not be Cut H, as `cut_level_cause_law` showed); if both are right, the system minimum in those cells is not Cut H.

## Setup

k-of-m threshold hub as in `threshold_hub_laws`, all-ones present state, PyPhi pin `b78d0e342`. For each cell I take the system state from `new_big_phi.system_intrinsic_information` and evaluate `integration_value` for the CAUSE direction at each single person's outgoing-links cut, at the hub's cut (`two_noises_conjunctive.run.cut_H`), and at Cut P (`cut_P`). Tolerance 1e-6 for equality, 1e-9 for zero.

Cells (48, none previously run: p in {0.05, 0.15}, q in {0.10, 0.25, 0.40}): (m, k) = (3,2), (4,2), (4,3), (5,3), (5,4) (spare), (3,3), (4,4) (all-yes), (4,1) ("any yes").

Example predictions (on-person cut, hub cut, Cut P): (3,2) p = 0.05, q = 0.10: 0.219624, 0.236706, 0.219624; (4,3) 0.15/0.25: 0.108944, 0.139792, 0.171459; (5,4) 0.05/0.40: 0.111048, 0.098519, 0.254072; (3,3) 0.15/0.25: 0.330245, 0.408757, 0.793559; (4,1) 0.05/0.10: 0.061508, 0.066409, 0.005849.

## Predictions

- **H1 (on-person cuts).** The cause value at each on-person's cut (persons 1..k) equals g(p)·a/D: 132 of 132 cuts over the 48 cells.
- **H2 (off-person cuts).** The cause value at each off-person's cut (persons k+1..m) is at most 1e-9: 60 of 60 cuts.
- **H3 (Cut P).** The cause value at Cut P equals π*·log2((1 − p)/h): 48 of 48.
- **H4 (Cut H).** The cause value at the hub's cut equals π*·log2(2a/(a + q^m)): 48 of 48. This is the riskiest prediction, for the reason above.
- **H5 (state).** The cause state PyPhi specifies is the hub on plus the first k people on, the rest off: 48 of 48.

## What would count as refutation

Any miss refutes that part; I report counts by rule. If H4 fails while H1–H3 hold, the repertoire picture works for cuts of people but not for the hub's cut, and I will say where. Anything worked out afterwards is post-hoc and labelled.

## Exploration disclosed

Before this file: the derivation above by hand, and the earlier studies listed (`tied_cut_check`, `cut_level_cause_law`, `spare_cause_law`, `conjunctive_cause_law`). No cell of this study has been run.
