# Study 32 Findings: Möbius Cooptation Escalation and Platform Absorption vs Splintering (n = 7)

**Completed:** 2026-12-29 03:00 EST
**Targets:** PyPhi 2.0 `main` (`bffcf18e`) vs PR #185 (`20f48af6`)

## Verification & Performance
- **Differential agreement:** 120/120 exact within `1e-12` (`max_diff_7 = 1.11e-16`, `max_diff_6 = 1.11e-16`).
- **Bit-flip invariance:** 5/5 passed on both `main` (`max_diff = 0.00e+0`) and PR #185 (`max_diff = 0.00e+0`).
- **Runtime & memory:** PR #185 ran in `74.367s` vs `main` `482.369s` (**6.49x faster**); peak memory `22.047 MB` vs `45.594 MB` (**2.07x lower**).

## Mean phi_s(7) vs phi_s(6) under IIT_4_0_2026 (PR #185 = main)
| eps | kappa=0.0 (p7 / p6) | kappa=0.25 (p7 / p6) | kappa=0.50 (p7 / p6) | kappa=0.75 (p7 / p6) | kappa=1.0 (p7 / p6) |
|---|---|---|---|---|---|
| 0.06 | 0.1562 / 0.0701 | 0.1512 / 0.0661 | 0.0210 / 0.0659 | 0.0088 / 0.0713 | 0.0000 / 0.0887 |
| 0.12 | 0.1628 / 0.0434 | 0.1091 / 0.0415 | 0.0155 / 0.0420 | 0.0064 / 0.0454 | 0.0000 / 0.0539 |
| 0.2 | 0.0861 / 0.0198 | 0.0601 / 0.0200 | 0.0089 / 0.0211 | 0.0037 / 0.0231 | 0.0000 / 0.0263 |

## Hypothesis Verdicts
- **H1:** Confirmed: at `kappa = 0.0`, `mean phi_s(7) > mean phi_s(6)` at all three noise levels (`0.1562 > 0.0701`, `0.1628 > 0.0434`, `0.0861 > 0.0198`; 2.2x–4.3x unification bonus).
- **H2:** Confirmed: `mean phi_s(7)` decreases monotonically with `kappa` across all noise levels, crossing below `mean phi_s(6)` between `kappa = 0.25` and `kappa = 0.50` and collapsing to `0.0000` at `kappa = 1.0` while the 6-unit sub-org rises (`0.0701 -> 0.0887` at `eps=0.06`).
- **H3:** Confirmed: 0/120 diffs (`max_diff = 1.11e-16`), 0/5 invariance failures, **6.49x speedup**, **2.07x lower peak memory**.
