# Findings — Cooptation Regimes in a 4-Node Mediated Triad under PyPhi 2.0 (n = 4)

**Study path:** `org_frontier/studies/pyphi2_cooptation_triad_2026_n4/`
**Date:** 2026-12-28
**Environment:** Python 3.13, `wmayner/pyphi` `main` at `bffcf18e` (`2.0.0rc5.dev338+gbffcf18e`), cross-checked against upstream PR #185 (`20f48af6`, `2.0.0rc5.dev1306+g20f48af6b`).
**Run command:** `python -m org_frontier.studies.pyphi2_cooptation_triad_2026_n4.study`

---

## 1. Executive Summary

- **Scale:** 28 unique 4-node networks across 4 cooptation regimes (`coercive_and`, `blackmail_asym`, `inspirational_maj`, `reasoned_xor`) and 7 noise levels (`eps in {0.0, 0.01, 0.05, 0.10, 0.20, 0.35, 0.50}`), all 16 states for `phi_s` plus full Phi-structure (`big_phi`, distinctions, relations) on engaged states `(1,1,1,1)` and `(1,0,1,0)` under both `IIT_4_0_2023` and `IIT_4_0_2026`. Runtime: **18.56 s** on `bffcf18e`, **11.58 s** on PR #185 (`20f48af6`).

## 2. Regime Comparison at `eps = 0.10` (Mean `phi_s` across all 16 states)

| Regime | `IIT_4_0_2023` mean `phi_s` | `IIT_4_0_2026` mean `phi_s` | Retention (`2026 / 2023`) |
|---|---:|---:|---:|
| `coercive_and` | 0.042522 | 0.019666 | 46.2% |
| `blackmail_asym` | 0.087244 | 0.087244 | 100.0% |
| `inspirational_maj` | 0.356823 | 0.086322 | 24.2% |
| `reasoned_xor` | 0.339250 | 0.304006 | 89.6% |

All four figures agree to 6 decimals between `bffcf18e` and PR #185 (`20f48af6`). Under `IIT_4_0_2026`, `inspirational_maj` loses 75.8% of its system integration while `reasoned_xor` retains 89.6% and leads by 3.5x; `blackmail_asym` retains 100.0% and overtakes `inspirational_maj`.

## 3. Hypothesis Verdicts & Invariance Audit

- **H1 (System vs structure decoupling at `eps = 0.0` under 2026) — SUPPORTED:** `phi_s = 0` across all 4 regimes at `eps = 0.0` under `IIT_4_0_2026` while engaged states retain positive `big_phi`.
- **H2 (Regime separation at `eps = 0.10` under 2026) — SUPPORTED:** `reasoned_xor` (`0.304006`) exceeds `blackmail_asym` (`0.087244`), `inspirational_maj` (`0.086322`), and `coercive_and` (`0.019666`).
- **H3 (`big_phi == sum_phi_d + sum_phi_r` and `ANALYTICAL == CONCRETE`) — SUPPORTED:** `0` identity violations and `0` `ANALYTICAL` vs `CONCRETE` violations on both builds.
- **H4 (Invariance) — SUPPORTED for unit permutation (`0` violations on both builds); REFUTED for state relabeling on `bffcf18e` (`8` violations), SUPPORTED on PR #185 (`0` violations):**
  - On `bffcf18e`, relabeling Principal `P` (`0 <-> 1`) on `coercive_and` (`eps = 0.05`, `state = (1,1,1,1)`) changed `big_phi` from `427.296805` to `456.578529` (+29.28 bits) at `phi_s = 0.754232 > 0` (`2023`) and `phi_s = 0.082264 > 0` (`2026`). PR #185 (`20f48af6`) had `0` violations across all checks.
