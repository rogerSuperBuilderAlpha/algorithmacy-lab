# Findings — Macro Coarse-Graining and Timescale Emergence in Cooptation Regimes (n = 4)

**Study path:** `org_frontier/studies/pyphi2_macro_timescale_cooptation_n4/`
**Date:** 2026-12-28
**Environment:** Python 3.13, `wmayner/pyphi` `main` at `bffcf18ead745db4f426e7589983766f750c9760` (`2.0.0rc5.dev338+gbffcf18ea`), cross-checked against upstream PR #185 (`review/package-2.0`, `20f48af6b5337cfb85e4a90da89530ff1ab0e550`, `2.0.0rc5.dev1306+g20f48af6b`).
**Run command:** `python -m org_frontier.studies.pyphi2_macro_timescale_cooptation_n4.study`

---

## 1. Executive Summary

- **Scale:** 12 unique 4-node cooptation networks (4 regimes x 3 noise levels `eps in {0.05, 0.15, 0.30}`), 24 state evaluations under `pyphi.timescale` (`t = 2`) and `pyphi.macro.complexes` (`mappings="FAMILIES"` across all 24 states; `mappings="EXHAUSTIVE"` across the 8 states at `eps = 0.15`, capped at 3 micro units per macro unit). Runtime: **13.18 s** on `bffcf18e` and **7.14 s** on PR #185 (`20f48af6`, 1.85x speedup).

## 2. Macro vs Micro Complex Emergence at `eps = 0.15` (`IIT_4_0_2026`)

| Regime | State | Micro `phi_s` | `FAMILIES` Complex `phi_s` | `EXHAUSTIVE` Complex `phi_s` | `EXHAUSTIVE` Relabeling (`main` / PR #185) |
|---|---|---:|---|---|---|
| `coercive_and` | `(1,1,1,1)` | 0.337962 | `[0.663709]` | `[0.663709]` | PASS / PASS |
| `coercive_and` | `(1,0,1,0)` | 0.000000 | `[0.282427]` | `[0.282427]` | PASS / PASS |
| `blackmail_asym` | `(1,1,1,1)` | 0.000000 | `[0.468931]` | `[0.468931]` | PASS / PASS |
| `blackmail_asym` | `(1,0,1,0)` | 0.000000 | `[0.111168]` | `[0.340585]` | PASS / PASS |
| `inspirational_maj` | `(1,1,1,1)` | 0.000000 | `[]` | `[]` | PASS / PASS |
| `inspirational_maj` | `(1,0,1,0)` | 0.000000 | `[]` | `[]` | PASS / PASS |
| `reasoned_xor` | `(1,1,1,1)` | 0.536395 | `[0.536395]` | `[0.536395]` | PASS / PASS |
| `reasoned_xor` | `(1,0,1,0)` | 0.536395 | `[0.536395]` | `[0.536395]` | FAIL / PASS |

Macro coarse-graining produces strictly larger `phi_s` than the full 4-node micro system in 12/24 state evaluations under `FAMILIES` (including `coercive_and` at `(1,1,1,1)`, jumping from `0.337962` to `0.663709`, and `blackmail_asym` emerging from `0.000000` to `0.468931`), while `reasoned_xor` remains irreducible at the micro scale (`0.536395`).

## 3. Hypothesis Verdicts

- **H1 (Conditional dependence at `t = 2`) — SUPPORTED:** `12/12` networks raise `ConditionallyDependentError` in `run_tpm(tpm, 2)` while `dense_time(sbs, 2)` remains a valid stochastic matrix (`12/12`) on both builds.
- **H2 (Macro complex `phi_s >= micro_phi`) — SUPPORTED:** `0/8` violations under `EXHAUSTIVE` mappings on both builds.
- **H3 (`FAMILIES` vs `EXHAUSTIVE` relabeling sensitivity) — SUPPORTED:** `FAMILIES` differs under single-unit `0 <-> 1` relabeling in `3/24` cases on `bffcf18e` and `2/24` on PR #185 because count/threshold families break single-unit label symmetry. Under `EXHAUSTIVE`, `bffcf18e` still fails `1/8` (`reasoned_xor` at `(1,0,1,0)`, reflecting the `main` relabeling bug PW-02), while PR #185 achieves `0/8` failures.
