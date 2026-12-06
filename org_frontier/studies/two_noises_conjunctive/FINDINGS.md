# For the "all yes" hub the effect of two noises at once is again the smaller of two cut values, and the formula derived from the single-noise results held in all 57 cells

All five pre-registered hypotheses were supported. With commit noise p on the hub's output and people noise q on each person's copy, the conjunctive hub's effect φ equals min(V_P, V_H), where m = n − 1, a = (1 − q)^m, h0 = 2^(−m)(1 − 2p) + p, V_P = (1 − p) · a · log2((1 − p)/h0) is the value of cutting the people's outgoing links and V_H = (1 − p) · a · log2(a · 2^m) is the value of cutting the hub's outgoing links. The formula was read off the two stored single-noise formulas (`hub_noise_laws` for commit noise, `noise_formula` for people noise) by analogy with the parity study, with no PyPhi run for this study before the hypotheses were written.

Hypotheses were committed (`7786c24a`) before any computation. Exact IIT 4.0 φ, PyPhi pin `b78d0e342`, conjunctive hub (hub plus m people, "all yes") at the all-ones state.

## Scores

- **H1 SUPPORTED, 45/45.** Effect φ equals the formula on n = 3, 4, 5, p in {0.05, 0.10, 0.20}, q in {0.02, 0.05, 0.10, 0.20, 0.30}; largest difference 4.0e-15. Cut P is the smaller value in 30 of the 45 cells and Cut H in 15.
- **H2 SUPPORTED, 12/12.** At q* − 0.01 the minimum effect cut is Cut P, at q* + 0.01 it is Cut H, with q* = 1 − ((1 − p)/h0)^(1/m)/2: n = 3: 0.133975 (p = 0.10), 0.244071 (p = 0.20); n = 4: 0.174518, 0.286234; n = 5: 0.217458, 0.322629.
- **H3 SUPPORTED, 24/24.** The separately evaluated value of Cut P equals V_P (largest difference 1.0e-15) and of Cut H equals V_H (1.6e-15), on both sides. Example n = 4, p = 0.20: at q = 0.276234 the values are 0.467267 and 0.485532 and effect φ is 0.467267; at q = 0.296234 they are 0.429592 and 0.412563 and effect φ is 0.412563.
- **H4 SUPPORTED, 12/12.** Effect φ equals the formula in the crossing cells.
- **H5 SUPPORTED, 57/57.** The specified effect state is all-ones in every cell.

Other values: n = 3, p = 0.10, q = 0.20: effect 0.781139 (Cut H branch; Cut P would be 0.912938); n = 5, p = 0.05, q = 0.02: effect 2.769356 (Cut P branch; Cut H would be 3.402841).

Source: [results/results.json](results/results.json).

## Limits

Only the effect side was predicted. System φ is the smaller of cause and effect and was recorded but not predicted; in some cells it is below the effect value (n = 5, p = 0.05, q = 0.02: system 1.766142 against effect 2.769356). Conjunctive hub only, all-ones state, n ≤ 5, p ≤ 0.20, q ≤ 0.30. The formula is derived by analogy and matched to PyPhi's output; it is not derived from PyPhi's definitions.

## Reproduce

```sh
python org_frontier/studies/two_noises_conjunctive/run.py --quick           # CI subset, ~2 s
python org_frontier/studies/two_noises_conjunctive/run.py --write --jobs 4  # full run, ~1 min
python org_frontier/studies/two_noises_conjunctive/run.py --rescore         # re-score stored results
```
