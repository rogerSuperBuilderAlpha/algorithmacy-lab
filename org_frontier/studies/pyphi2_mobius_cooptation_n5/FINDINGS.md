# Findings — 5-Node Möbius Cooptation Architecture under PyPhi 2.0 (n = 5)

**Study path:** `org_frontier/studies/pyphi2_mobius_cooptation_n5/`
**Date:** 2026-12-28
**Environment:** Python 3.13, `wmayner/pyphi` `main` at `bffcf18ead745db4f426e7589983766f750c9760` (`2.0.0rc5.dev338+gbffcf18ea`), cross-checked against upstream PR #185 (`review/package-2.0`, `20f48af6b5337cfb85e4a90da89530ff1ab0e550`, `2.0.0rc5.dev1306+g20f48af6b`).
**Run command:** `python -m org_frontier.studies.pyphi2_mobius_cooptation_n5.study`

---

## 1. Executive Summary

- **Scale:** 20 unique 5-node networks (4 cooptation regimes x 5 noise levels `eps in {0.0, 0.05, 0.10, 0.20, 0.35}`), all 32 states per network under both `IIT_4_0_2023` and `IIT_4_0_2026`, plus 64 unit-permutation checks and 64 state-relabeling checks at `eps = 0.05`. Runtime: **22.63 s** on `bffcf18e` and **12.92 s** on PR #185 (`20f48af6`, 1.75x speedup).

## 2. Regime Comparison at `eps = 0.10` (Mean `phi_s` across all 32 states)

| Regime | `bffcf18e` 2023 | `bffcf18e` 2026 | PR #185 2023 | PR #185 2026 | 2026 / 2023 Retention (PR #185) |
|---|---:|---:|---:|---:|---:|
| `threat_and` | 0.031296 | 0.002373 | 0.031296 | 0.002373 | 7.6% |
| `blackmail_asym` | 0.014155 | 0.014155 | 0.014155 | 0.014155 | 100.0% |
| `inspiration_maj` | 0.025416 | 0.025416 | 0.031611 | 0.031611 | 100.0% |
| `reason_xor` | 0.154319 | 0.154319 | 0.154319 | 0.154319 | 100.0% |

Two results stand out:
1. **Severe conjunctive collapse at n = 5 under `IIT_4_0_2026`:** `threat_and` loses 92.4% of its system integration (`0.031296 -> 0.002373`), while `reason_xor` (`0.154319`) retains 100% and leads `threat_and` by 65x, `blackmail_asym` by 10.9x, and `inspiration_maj` by 4.9x.
2. **Upstream `bffcf18e` vs PR #185 divergence on `inspiration_maj`:** At `eps = 0.10` (`0.025416` vs `0.031611`) and `eps = 0.20` (`0.010918` vs `0.013657`), PR #185 reports higher mean `phi_s` for `inspiration_maj` under both 2023 and 2026, reflecting upstream PR #185 fixes to IIT 4.0 search and state-tie handling.

## 3. Hypothesis Verdicts

- **H1 (2026 deterministic collapse at n = 5) — SUPPORTED:** Max `mean phi_s` at `eps = 0.0` under `IIT_4_0_2026` is `0.000000` across all 4 regimes on both builds.
- **H2 (2026 regime ordering at `eps = 0.10`) — SUPPORTED:** `reason_xor` (`0.154319`) leads all other regimes by a wide margin on both builds.
- **H3 (2026 compression) — SUPPORTED:** `0/20` violations of `mean phi_s(2026) <= mean phi_s(2023) + 1e-6` on both builds.
- **H4 (Invariance controls) — SUPPORTED:** `0/64` unit-permutation failures and `0/64` state-relabeling failures on both `bffcf18e` and PR #185 (`20f48af6`).
