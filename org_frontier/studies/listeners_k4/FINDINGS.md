# Findings: listeners on the four-platform mismatched triangle

Hypotheses fixed in [hypotheses.md](hypotheses.md) and committed (ec261a80) before the full run. All numbers from
`run.py --write` (results/results.json), PyPhi IIT 4.0 (pin `b78d0e342`), PHI_EPS = 1e-9. Control passed: m = 0 reproduces
`platform_triangle`'s k = 4 whole Φ (0.093109) and top φ (12.0) for both pairs.

**Disclosed peek:** before the hypotheses commit was pushed (but after hypotheses.md was written), I ran `--quick`, which
printed the m = 1 AND/OR row (whole 0.093109, top 12.0). The other three systems were not seen until the full run.

## Hypotheses

- H1 (whole Φ equals the bare 0.093109 for m = 1, 2, both pairs): **SUPPORTED**.
- H2 (top φ exactly 12.0 with P1P2P3P4 among the pooled top units): **SUPPORTED**, all four systems.
- H3 (AND/OR equals OR/AND at each m): **SUPPORTED**, identical.
- H4 (no top unit contains a listener): **SUPPORTED**.
- H5 (whole Φ above 1e-6 in all four): **SUPPORTED**.

| listeners m | AND/OR whole Φ | OR/AND whole Φ | reachable states |
|---|---:|---:|---:|
| 0 (bare) | 0.0931094044 | 0.0931094044 | |
| 1 | 0.0931094044 | 0.0931094044 | 9 |
| 2 | 0.0931094044 | 0.0931094044 | 13 |

Values agree to the last digit (0.09310940439148145).

## Post hoc (not pre-registered)

- Mismatched triangles at k = 3 and k = 4 now both ignore listeners (one and two at k = 4, one to three at k = 3), while
  matching-rule triangles are cut by them. Two triangle sizes; no mechanism is claimed.

## Not tested

Three or more listeners at k = 4, k = 5, listeners with rules of their own (see `listeners_own_rule`).
