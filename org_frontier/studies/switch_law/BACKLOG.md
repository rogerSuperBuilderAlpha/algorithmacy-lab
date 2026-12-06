# Backlog: switch_law

1. Derive the unconstrained values 2^(−(n+1)) and (1 − 2^(−n))/2 from PyPhi's definitions, so the formula is a proof and not a fit to output.
2. Test the predicted rate for n = 8 (0.232016) and larger; cost grows with node count.
3. The same switch for "all yes" at 1…1 (bit-flip duality predicts the same rates; checked only on φ values in `noise_formula`, not on states).
4. Other candidate states for large noise: at r above 0.5 the roles of the two states should change. Not tested.
5. Does the switch happen for people-side noise at any r < 0.5? Only r = 0.49 was tested (it did not).

Status: items 1–5 open as of 2026-11-28.

Note: item 5 refers to the r = 0.49 party-side run in results/results.json.
