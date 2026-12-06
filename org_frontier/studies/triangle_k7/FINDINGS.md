# Findings: seven platforms

Hypotheses fixed in [hypotheses.md](hypotheses.md) and committed (ded70af6) before any φ of an eight-node system was
computed. All numbers are in results/results.json (`run.py --write`), PyPhi IIT 4.0 (pin `b78d0e342`), PHI_EPS = 1e-9.
Control passed: k = 3 AND/AND all-ones full-group φ = 12.000000.

Scope: **only the full-group φ in one state per system** (all-ones for AND/AND and AND/OR, all-zeros for OR/OR, the one
positive state at k = 3..6). This is not the maximum over states and says nothing about subsets, so "whole Φ" is not
claimed here.

## Hypotheses

- H1 (AND/AND all-ones full-group φ = 56.0): **SUPPORTED**, 56.000000.
- H2 (OR/OR all-zeros full-group φ = 56.0): **SUPPORTED**, 56.000000.
- H3 (AND/OR all-ones between 0.0112 and 0.0114): **SUPPORTED**, 0.011315.
- H4 (AND/OR above 0.011290 and at most 0.011340): **SUPPORTED**, 0.011315313.

| system | state | full-group φ |
|---|---|---:|
| AND/AND | 11111111 | 56.0 |
| OR/OR | 00000000 | 56.0 |
| AND/OR | 11111111 | 0.011315313 |

## Post hoc (not pre-registered)

- k(k + 1) now has six points (k = 2..7) with the last three predicted ahead of time and all three right.
- AND/OR ratio to the previous size is 0.49803 (k = 6 value 0.022720077), a distance of 0.00197 below one half. The
  distances at k = 4, 5, 6, 7 are 0.0167, 0.0081, 0.0040, 0.0020, each about half the one before. This is a pattern in
  four numbers, not a derivation.
- The first copy of `run.py` was deleted by a file-cleanup accident while the run was in progress; the process kept running
  and wrote results.json, and the script in this directory was rewritten with the same logic and output format. **Recomputed
  2026-11-28 14:25 ET with the committed script** (`python org_frontier/studies/triangle_k7/run.py --write --procs 3`, about 35
  minutes wall-clock on a loaded machine): 56.000000, 56.000000 and 0.011315 again, H1-H4 all SUPPORTED, and the rewritten
  results.json is identical to the committed one (every row, to full float precision).

## Not tested

Other states and subsets at n = 8, whether the full group is the top unit at k = 7, k = 8 and above.
