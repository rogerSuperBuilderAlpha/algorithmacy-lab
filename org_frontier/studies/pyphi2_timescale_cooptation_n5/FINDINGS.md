# Findings — Multi-Timescale Cooptation and Full Phi-Structure Persistence (n = 5)

**Study path:** `org_frontier/studies/pyphi2_timescale_cooptation_n5/`
**Date:** 2026-12-29
**PyPhi targets:**
- `wmayner/pyphi` PR #185 (`20f48af6`, `2.0.0rc5.dev1306+g20f48af6b`): completed all 288 SIA + full CES evaluations in `1647.846 s`, peak traced memory `31.518 MB`.
- `wmayner/pyphi` `main` (`bffcf18e`, `2.0.0rc5.dev338+gbffcf18ea`): blocked by PW-11 (`UnresolvedCompositionError` during state-tie escalation on `parity_ring` at `t = 2`, `eps = 0.06`, state `(0,0,0,0,0)` under both `IIT_4_0_2023` and `IIT_4_0_2026`; fixed in PR #185, regression test in `patches/0001-PW11-regression-test-parity-ring-t2-state-tie-pr185.patch`).

## Summary Tables (PR #185, Mean across 8 Stratified States)

### `parity_ring`
| Noise | `t` | CI gap | 2023 `mean_phi_s` | 2026 `mean_phi_s` | `mean_big_phi` | `mean_n_dist` | `mean_n_rel` | Positive |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `0.06` | 1 | 0.0000 | 0.4375 | 0.2232 | 1219.04 | 8.000 | 14,430.6 | 4 / 8 |
| `0.06` | 2 | 0.1193 | 0.2746 | 0.2746 | 641.04 | 10.375 | 66,910.1 | 4 / 8 |
| `0.06` | 3 | 0.1376 | 0.3819 | 0.3746 | 10.45 | 11.625 | 34,983,935.5 | 4 / 8 |
| `0.14` | 1 | 0.0000 | 0.3084 | 0.3084 | 737.31 | 8.000 | 14,430.6 | 4 / 8 |
| `0.14` | 2 | 0.0744 | 0.0693 | 0.0693 | 176.04 | 9.750 | 48,734.3 | 4 / 8 |
| `0.14` | 3 | 0.0420 | 0.0483 | 0.0483 | 1.59 | 8.875 | 337,407.5 | 4 / 8 |

### `mixed_cooptation` and `threshold_loop`
| Regime | Noise | `t` | 2023 `mean_phi_s` | 2026 `mean_phi_s` | `mean_big_phi` | `mean_n_dist` | `mean_n_rel` | Positive |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `mixed_cooptation` | `0.06` | 1 | 0.0000 | 0.0000 | 0.00 | 0.000 | 0.0 | 0 / 8 |
| `mixed_cooptation` | `0.06` | 2 | 0.0000 | 0.0000 | 0.00 | 0.000 | 0.0 | 0 / 8 |
| `mixed_cooptation` | `0.06` | 3 | 0.0031 | 0.0031 | 1015.53 | 3.750 | 666,088.1 | 1 / 8 |
| `mixed_cooptation` | `0.14` | 1 | 0.0000 | 0.0000 | 0.00 | 0.000 | 0.0 | 0 / 8 |
| `mixed_cooptation` | `0.14` | 2 | 0.0000 | 0.0000 | 0.00 | 0.000 | 0.0 | 0 / 8 |
| `mixed_cooptation` | `0.14` | 3 | 0.0012 | 0.0012 | 519.81 | 3.875 | 605,896.8 | 1 / 8 |
| `threshold_loop` | `0.06` | 1 | 0.1412 | 0.0477 | 1.35 | 0.750 | 3.8 | 1 / 8 |
| `threshold_loop` | `0.06` | 2 | 0.0144 | 0.0144 | 3.00 | 1.250 | 15.5 | 1 / 8 |
| `threshold_loop` | `0.06` | 3 | 0.0019 | 0.0019 | 0.91 | 0.875 | 3.4 | 1 / 8 |
| `threshold_loop` | `0.14` | 1 | 0.0797 | 0.0797 | 1.03 | 0.750 | 3.8 | 1 / 8 |
| `threshold_loop` | `0.14` | 2 | 0.0019 | 0.0019 | 2.03 | 1.250 | 15.5 | 1 / 8 |
| `threshold_loop` | `0.14` | 3 | 0.0000 | 0.0000 | 0.00 | 0.000 | 0.0 | 0 / 8 |

## Hypothesis Outcomes
- **H1 (Timescale Decay of Full Phi-Structure):** Partially confirmed / refined. In `parity_ring`, `mean_big_phi` decays monotonically across `t = 1, 2, 3` at both noises (`1219.04 -> 641.04 -> 10.45` at `0.06`; `737.31 -> 176.04 -> 1.59` at `0.14`), and `mean_phi_s` decays monotonically at `eps = 0.14`. However, at `eps = 0.06`, `mean_phi_s` rebounds at `t = 3` under `IIT_4_0_2023` (`0.4375 -> 0.2746 -> 0.3819`) and increases monotonically under `IIT_4_0_2026` (`0.2232 -> 0.2746 -> 0.3746`), while relation count expands to `34.98M`. Separately, `mixed_cooptation` shows timescale emergence: zero at `t = 1, 2` and positive (`mean_big_phi = 1015.53`) at `t = 3`.
- **H2 (2026 Intrinsic Differentiation vs Timescale):** Confirmed. At `eps = 0.06`, the `IIT_4_0_2023` minus `IIT_4_0_2026` gap in `parity_ring` drops from `0.2143` at `t = 1` to `0.0000` at `t = 2` and `0.0072` at `t = 3` (and in `threshold_loop` from `0.0934` at `t = 1` to `0.0000` at `t = 2, 3`).
- **H3 (Cross-Version Parity and Efficiency):** Blocked on `main` by PW-11 (`UnresolvedCompositionError` at `t = 2` state-tie escalation); PR #185 resolves all 288 full-structure evaluations cleanly in `1647.8s` and `31.5 MB` peak traced memory.
