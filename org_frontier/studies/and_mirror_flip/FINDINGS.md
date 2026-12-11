# and_mirror_flip — findings

Exact IIT 4.0 Φ, PyPhi pin `b78d0e342`. Hypotheses committed first (`21ef3f2f`). Results:
`results/run_output.txt`, `results/results.json`. The scored run was the first run.

**Scores: H1, H2, H3 supported (3 of 3), as predicted.** C1 passed.

- **H1 SUPPORTED.** For n = 2, 3, 4 and η = 0.30, 0.34, 0.36, 0.40, the AND hub's all-on Φ equals
  the OR hub's all-off Φ to all six printed digits (12 of 12 pairs). The negative values match too,
  e.g. n = 3, η = 0.36: −0.181471 for both.
- **H2 SUPPORTED.** At the OR flip points from #1386, the AND hub's specified effect state from
  all-on switches from all-on (1111, 11111) to "hub off, parties on" (0111, 01111).
- **H3 SUPPORTED.** AND3's whole Φ matches OR3's from #1381 at all seven η: 0.499504, 0.418452,
  0.345459, 0.026429, 0.025231, 0.023283, 0.014689.

## What this means

PyPhi's Φ on this pin is symmetric under swapping 0 and 1 for these hubs. Everything found for OR
hubs in #1380–#1386 (the tie rule, the sign flip and the flip-point formula) carries over to AND
hubs, with "off" and "on" swapped. No separate AND study is needed.

## Limits

Symmetric hubs only, n ≤ 4, a few η. The symmetry was checked numerically, not proved.
