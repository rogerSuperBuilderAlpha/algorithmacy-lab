# Findings: ring at six platforms

Hypotheses fixed in [hypotheses.md](hypotheses.md) and committed (b6f3f41d) before any φ of a seven-node ring was
computed; the first run of the full script is the one reported. All numbers from `run.py --write`
(results/results.json), PyPhi IIT 4.0 (pin `b78d0e342`), PHI_EPS = 1e-9. Control passed: the k = 3 AND/AND ring
all-ones full-group φ is 5.0. Only the full-group φ is computed per state; no subset φ, so nothing here says which
unit is strongest.

## Hypotheses

- H1 (AND/AND whole Φ = 7.0): **REFUTED**, whole Φ is 6.0.
- H2 (AND/AND whole Φ at least 6.0): **SUPPORTED**, 6.0.
- H3 (exactly one reachable state with positive full-group φ in each system): **SUPPORTED**, one of 65 each.
- H4 (OR/OR equals AND/AND): **SUPPORTED**, 6.0 and 6.0.
- H5 (positive state all-zeros for OR/OR, all-ones for AND/AND): **SUPPORTED**.

## Ring whole Φ across k (matching rules)

| platforms k | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|
| ring whole Φ | 6.0 | 5.0 | 5.0 | 6.0 | **6.0** |
| reachable states | | 9 | 17 | 33 | 65 |
| complete wiring, for comparison | 6.0 | 12.0 | 20.0 | 30.0 | 42.0 |

The k = 2 value is the two-platform core from `mutual_core` (the ring and the complete wiring coincide there). The
k = 3 to 5 ring values and the complete-wiring row are from `platform_triangle`, `triangle_k5` and `triangle_k6`.

## Post hoc (not pre-registered)

- At k = 3, 4, 5 and now 6 every state except one has full-group φ 0. The 65 states at k = 6 follow the same
  pattern, so the ring's whole Φ is the φ of one fully agreeing state.
- The sequence 6.0, 5.0, 5.0, 6.0, 6.0 has no formula behind it. Five points do not support one, and my own
  guess (7.0) failed.

## Not tested

Why the ring dips at k = 3 and 4, k = 7 (n = 8), other ring-like wirings (each platform reading the next two), and any
subset φ at k = 6.
