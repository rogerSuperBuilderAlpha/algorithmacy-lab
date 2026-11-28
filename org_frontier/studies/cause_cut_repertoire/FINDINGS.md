# Findings: cause_cut_repertoire

Hypotheses and predictions were committed first (commit `798ace81`: `hypotheses.md`, `laws.py`, `predictions.json`). All 48 cells were then run with PyPhi pin `b78d0e342` (the cause value at each single-node cut and at Cut P, using the system state from `system_intrinsic_information`). Numbers are in `results/results.json`.

**Result: the hand derivation from the cause repertoire was right for the people's cuts and wrong for the hub's cut (H4 refuted, 0/48).**

| | Hypothesis | Held |
|---|---|---|
| H1 | cause at each on-person's cut = g(p)·a/D (derived) | 132/132 |
| H2 | cause at each off-person's cut = 0 (derived) | 60/60 |
| H3 | cause at Cut P = π*·log2((1 − p)/h) (derived) | 48/48 |
| H4 | cause at the hub's cut = π*·log2(2a/(a + q^m)) (derived) | **0/48 (refuted)** |
| H5 | cause state = hub on + first k people on | 48/48 |

Here π* = (1 − p)·a/D, D = 2^m·h·(a + q^m), h = r(1 − 2p) + p, a = (1 − q)^m, g(p) = (1 − p)(1 + log2(1 − p)). Every H1–H3 value equals the prediction to the 1e-6 tolerance; the derivation is in `hypotheses.md`.

Examples (observed = predicted): on-person cut (3,2) p = 0.05, q = 0.10: 0.219624; (4,3) 0.15/0.25: 0.108944; (5,4) 0.05/0.40: 0.111048. Cut P: (4,3) 0.15/0.25: 0.171459; (5,4) 0.05/0.40: 0.254072; (3,3) 0.15/0.25: 0.793559. Off-person cuts: exactly 0.

## The refuted part

At the hub's cut the observed values were 1.26 to 4.24 times my prediction: (3,2) p = 0.05, q = 0.10: observed 0.603370, predicted 0.236706; (4,3) 0.15/0.25: observed 0.332986, predicted 0.139792. In all 48 cells observed > predicted.

## Post-hoc (found after the run, fitted by inspection)

After seeing the first miss I noticed that 0.603370 / π* = 2.5437 = log2(a·2^m) for (3,2) at p = 0.05, q = 0.10. I then checked the candidate hub-cut value π*·log2(a·2^m) on all 48 cells (including that first one): it matches in 48/48, with largest difference 8.9e-16. This is the same form as the Cut H value fitted in `conjunctive_cause_law` (V_H/D). Because it was identified after seeing results, it is a fit, not a test of this study. I have not derived it: the hub's cut changes the people's present-state likelihoods, and my hand derivation of that step was wrong (it treated the cut input as marginalised to ½ for each person, which gives a ratio 2a/(a + q^m); the observed ratio is a·2^m).

## Limits

- 48 cells, up to 5 people, all-ones state, six noise combinations per rule; single-node cuts and Cut P only (no other subsets of people).
- The derivation assumes the cause value is π·log2(π/π_cut) for the specified state, which is what the matches support but this study does not independently show.
- No run defects; no cell rerun or dropped. The quick check printed two cells (3-of-2 at p = 0.05, q = 0.10 and 4-of-3 at p = 0.15, q = 0.25) before the full run, including the first hub-cut miss; nothing was changed afterwards in the hypotheses or code.
