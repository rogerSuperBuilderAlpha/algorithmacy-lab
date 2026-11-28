# The cause side of the parity hub with both noises: a prospective test of a borrowed formula

Fixed before any PyPhi run in this study. `predictions.json` (from `laws.py`) holds every predicted value. Nothing here has been run or probed with PyPhi.

## Gap

`two_noises_parity_hub` (backlog item 3 of `conjunctive_cause_law`) tested a cause formula for the parity hub with both noises. It held in 35 of 47 cells and failed in the 12 cells above the people-noise crossing. `two_noises_repair` then fixed the effect side with a two-cut rule, and `conjunctive_cause_law` showed for the all-yes hub that cause φ = (the two-cut effect value) / D with D the normaliser of the cause repertoire. Nobody has combined these for the parity hub.

## The formula, and how it was obtained (disclosed)

Notation: m = n − 1 people, g(x) = (1 − x)(1 + log2(1 − x)), a = (1 − q)^m, F = m·a·(1 + log2(1 − q)), D = 2^(m−1)·(a + q^m).

- Cut P value = g(p)·a and Cut H value = (1 − p)·F, from the effect-side repair already tested in `two_noises_repair` (51 of 51 cells).
- Effect φ = min(Cut P, Cut H).
- Cause φ = min(Cut P, Cut H) / D. D is the probability normaliser of the cause repertoire: with the present state all ones and a uniform past, the probability of the most likely past (hub on, an odd number of people on) is (1 − p)·a / D, which I derived on paper from the transition rule (no PyPhi run). That the cause value is "that probability times the same log ratio as the effect side" is an analogy with the all-yes hub, not a derivation; it is a guess.
- System φ = min(cause, effect). Since D ≥ 1 for q ≤ 0.5 (minimum 1 at q = 0.5), cause ≤ effect, so system φ = cause φ.

Compared with the old, failed parity cause formula g(p)·2^(2−n)·min(a, F)/(a + q^m): the two formulas differ by more than 1e-6 in 24 of the 60 cells below (all 20 cells on the Cut H side and 4 Cut P cells where the g(p) factor changes which cut is smaller).

## Setup

Parity hub (node 0 = XOR of the m people, people copy the hub), all-ones present state, exact IIT 4.0 φ, PyPhi pin `b78d0e342`, `new_big_phi.sia`. Tolerance 1e-6 (1e-9 for strict inequalities).

Cells (60, none previously run: earlier parity studies used p in {0.05, 0.10, 0.20}): n in {3, 4, 5, 6}, p in {0.04, 0.12, 0.25}, q in {0.10, 0.25, 0.35, 0.42, 0.47}. By the formula, 40 cells have Cut P smaller and 20 have Cut H smaller (n = 3: 8, n = 4: 5, n = 5: 4, n = 6: 3).

Example predictions (cause, effect): n = 3, p = 0.04, q = 0.10: 0.446222, 0.731804; n = 4, p = 0.12, q = 0.35: 0.155197, 0.197100; n = 5, p = 0.25, q = 0.47 (Cut H side): 0.019478, 0.019899; n = 6, p = 0.04, q = 0.47 (Cut H side): 0.016287, 0.016875; n = 6, p = 0.12, q = 0.25: 0.044673, 0.170315.

## Predictions

- **H1 (cause).** Cause φ = min(Cut P, Cut H) / D in all 60 cells, including the 20 cells on the Cut H side. 60 of 60.
- **H2 (effect).** Effect φ = min(Cut P, Cut H) in all 60 cells. 60 of 60.
- **H3 (system).** System φ equals cause φ in all 60 cells. 60 of 60.
- **H4 (better than the old formula).** In the 24 cells where the old and new cause formulas differ, the new one is closer to PyPhi in every cell. 24 of 24.
- **H5 (cause below effect).** Cause φ is strictly below effect φ in all 60 cells. 60 of 60.
- **H6 (cause state).** In all 60 cells the cause state has the hub on and an odd number of people on. 60 of 60.

## What would count as refutation

Any miss refutes that hypothesis; I report the misses by n and by side (Cut P / Cut H). If H1 held only on the Cut P side, the borrowed two-cut structure would not carry over to the parity cause side. Anything worked out afterwards is post-hoc and labelled.

## Exploration disclosed

Before this file I read the findings of `two_noises_parity_hub`, `two_noises_repair` and `conjunctive_cause_law` and derived D and the most likely past by hand. The quick check at the end of `tied_cut_check` and its full run involved the all-yes hub and threshold hubs only, not the parity hub. No parity cell of this study has been run.
