# Findings: parity_cause_law

Hypotheses and predictions were committed first (commit `19071da0`: `hypotheses.md`, `laws.py`, `predictions.json`). All 60 cells were then run with PyPhi pin `b78d0e342`, parity hub, all-ones present state. Numbers are in `results/results.json`.

**Result: six of six hypotheses supported, no misses.**

| | Hypothesis | Held |
|---|---|---|
| H1 | cause φ = min(Cut P, Cut H) / D, D = 2^(m−1)(a + q^m) | 60/60 (Cut P side 40/40, Cut H side 20/20; largest difference 2.2e-16) |
| H2 | effect φ = min(Cut P, Cut H) | 60/60 (largest difference 1.8e-15) |
| H3 | system φ = cause φ | 60/60 (exactly equal) |
| H4 | new cause formula closer to PyPhi than the old one in the cells where they differ | 24/24 (20 Cut H, 4 Cut P) |
| H5 | cause φ strictly below effect φ | 60/60 (smallest gap 0.000127, at q = 0.47) |
| H6 | cause state: hub on, odd number of people on | 60/60 (reported state is the hub plus the first person on) |

Here g(x) = (1 − x)(1 + log2(1 − x)), a = (1 − q)^m, F = m·a·(1 + log2(1 − q)), Cut P = g(p)·a, Cut H = (1 − p)·F, m = n − 1. By the formula 40 cells are on the Cut P side and 20 on the Cut H side (n = 3: 8, n = 4: 5, n = 5: 4, n = 6: 3).

Example values (cause, effect, all equal to the prediction): n = 3, p = 0.04, q = 0.10: 0.446222, 0.731804; n = 4, p = 0.12, q = 0.35: 0.155197, 0.197100; n = 5, p = 0.25, q = 0.47 (Cut H side): 0.019478, 0.019899; n = 6, p = 0.04, q = 0.47 (Cut H side): 0.016287, 0.016875; n = 6, p = 0.12, q = 0.25: 0.044673, 0.170315; n = 3, p = 0.25, q = 0.42 (Cut H side): 0.105350, 0.108047.

## What this does and does not show

- The old parity cause formula (`two_noises_parity_hub`) failed above its people-noise crossing; the two-cut formula with the parity normaliser D replaces it and held in every one of 60 new cells on both sides of the crossing, including the 20 where the old one was wrong.
- The step "cause value = most likely past's probability × the same log ratio as the effect side" is an analogy with the all-yes hub that is now supported by 60 cells; it is not derived from PyPhi's repertoires.
- No claim is made about which cut PyPhi returns for the cause (see `tied_cut_check`: many partitions can tie); only values are tested here. H6 checks the state PyPhi returns among tied states.
- Parity hub only, n = 3..6, all-ones state, p up to 0.25, q up to 0.47; q at 0.5 or above is outside the formula (D ≥ 1 needs q ≤ 0.5).
- No run defects; no cell was rerun or dropped. The quick check ran two cells (n = 3, p = 0.04, q = 0.10 and 0.47) before the full run; nothing was changed afterwards.
