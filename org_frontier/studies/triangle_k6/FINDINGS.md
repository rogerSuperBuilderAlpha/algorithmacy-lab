# Findings: six platforms

Hypotheses fixed in [hypotheses.md](hypotheses.md) and committed (6857b51c) before any φ of a seven-node system was
computed; the first run of the full script is the one reported. All numbers from `run.py --write`
(results/results.json), PyPhi IIT 4.0 (pin `b78d0e342`), PHI_EPS = 1e-9. Control passed: k = 3 complete AND/AND
whole Φ = 12.0.

## Hypotheses

- H1 (AND/AND whole Φ = 42.0): **SUPPORTED**, 42.0.
- H2 (OR/OR whole Φ = 42.0): **SUPPORTED**, 42.0.
- H3 (full group among the top units in both): **SUPPORTED**, tie `P1P2P3P4P5P6A`.
- H4 (AND/OR whole Φ in 0.0215–0.0235): **SUPPORTED**, 0.022720.
- H5 (AND/OR whole Φ in (0.022533, 0.022902]): **SUPPORTED**, 0.022720.
- H6 (AND/OR top φ = 30.0 with P1..P6 among the top units): **SUPPORTED**, 30.0, tie `P1P2P3P4P5P6`.

## Complete wiring across k

| platforms k | AND/AND, OR/OR whole Φ | AND/OR whole Φ | ratio to previous | AND/OR top φ |
|---|---:|---:|---:|---:|
| 3 | 12.0 | 0.192645 | | 6.0 |
| 4 | 20.0 | 0.093109 | 0.4833 | 12.0 |
| 5 | 30.0 | 0.045804 | 0.4919 | 20.0 |
| 6 | **42.0** | **0.022720** | 0.4960 | 30.0 |

Each k = 6 system reaches 9 states. All the maxima are in the all-ones state (AND/AND, AND/OR) or all-zeros (OR/OR).

## Post hoc (not pre-registered)

- The ratio's distance below one half is 0.0167, 0.0081, 0.0040 at k = 4, 5, 6: each is about half the one before
  (0.484, 0.492). That would put the k = 7 ratio near 0.498, but it is three points, found after the fact, and k = 7
  (n = 8) has not been run.
- The predictions H4 and H5 were ranges, not a formula; no closed form for the mismatched value is claimed.

## Not tested

k = 7 (n = 8), the ring wiring at k = 6, and why the ring reads 5.0, 5.0, 6.0 at k = 3, 4, 5.
