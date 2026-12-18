# Findings — Stochastic Directional-Cut Screen & Partition Pre-Ordering (n = 4, 5, 6)

**Study:** `org_frontier/studies/dircut_screen_stochastic_n5_n6/`
**Follow-up to:** PR #1575 (`dircut_exact_screen_n6`)
**Date:** 2026-12-17
**Oracle:** Exact IIT-4.0 `pyphi.new_big_phi.sia` (PyPhi `b78d0e342`, Python 3.13.5, single-file `graphillion` stub, `SYSTEM_PARTITION_TYPE = SET_UNI/BI`, `PHI_EPS = 1e-9`).
**Total exact `sia` calls:** 5,489 (4,243 panel states + 2 × 623 paired benchmark states; 484.59s total wall time with `--jobs 2`; 0 warnings).

---

## Executive Summary & Pre-Registered Verdicts

| Check / Hypothesis | Result | Verdict | Key Numbers |
|---|---|---|---|
| **C1 (Positive triad control)** | PASS | **PASS** | Det `max_phi = 6.000000`, `max_tv = 0.750000`; `ε = 0.05`: `max_phi = 4.600235`, `max_tv = 0.652500` |
| **C2 (Negative noisy dyad-pair)** | PASS | **PASS** | `ε = 0.10`: `max_tv = 0.0`, `max_phi = 0.0` across all 16 states |
| **C3 (Positive-state order invariance)** | PASS | **PASS** | **0 / 23** mismatches (`max_abs_diff = 0.0`) on strictly positive B45 states |
| **H1 (Zero-TV exact necessity)** | 0 / 1,674 FN | **SUPPORTED** | **0.0% FN** across `n = 4` (0/767), `n = 5` (0/739), `n = 6` (0/168) |
| **H2 (Linear-in-`n` bound & Spearman `ρ`)** | Bound holds, `ρ < 0` | **REFUTED** | `Φ_4 <= 0.838036 * n * TV` holds on 100% of 4,243 states, but raw Spearman `ρ = -0.30 to -0.37` due to 65.0% negative-`Φ` states |
| **H3 (ROC-AUC & LOFO safe `τ_safe`)** | AUC >= 0.89, 1 LOFO FN | **REFUTED** | ROC-AUC `0.9001` (`n=4`), `0.9305` (`n=5`), `0.8922` (`n=6`); LOFO hit 1/2 FN on `weak_coupling` (`tv = 0.0500 < 0.0511`); envelope `τ = 0.05/n` gets **0/159 FN** |
| **H4 (Weak-coupling `O(ε)` scaling)** | `ρ = 0.979`, 28/28 low `Φ` | **SUPPORTED** | `ρ(ε, max_tv) = 0.979117` (`p = 8.84e-49`), median `max_tv = ε/2`; 28/28 (100%) `ε <= 0.01` forms have `max_phi < 0.05` |
| **H5 (Stochastic partition pre-ordering)** | 1.37x–1.42x on SC, <2.0x | **REFUTED** | On SC `Φ <= 0` states: **1.37x** (`n=4`), **1.42x** (`n=5`) wall-clock speedup; non-SC `noisy_bool` hit 0.13x slowdown because TV ran before `is_strong()`; `Φ > 0`: 1.04x |
| **H6 (Negative-`Φ` order dependence)** | 291 / 341 mismatches | **SUPPORTED** | **85.34%** of negative-`Φ` states change `sia.phi` under partition reordering (up to **7.944092 bits** at `n = 4`, **1.402595 bits** at `n = 5`) |

---

## 1. Joint Distribution of `min_dircut_tv` vs Exact IIT-4.0 `Φ_4` (H1, H2, H4)

### H1 — Exact Zero-TV Necessity Holds Without Exception on Continuous Stochastic TPMs
Across 210 stochastic forms and **4,243** exact state evaluations (`S4`: 120 forms / 1,872 reachable states; `S5`: 60 forms / 1,891 reachable states; `S6`: 30 forms / 480 stratified states):
- **1,674 / 4,243** states had exact product-Bernoulli `state_min_dircut_tv <= 1e-12` (`n = 4`: 767; `n = 5`: 739; `n = 6`: 168).
- **0 / 1,674** had `state_phi > 1e-9` (**0.0% false-negative rate**). This extends PR #1575's 0/44 stochastic proof by 38× across noisy Boolean, continuous logistic, and weak-coupling TPMs up to `n = 6`.

### H2 — Tight Linear-in-`n` Upper Envelope (`C_emp = 0.838 <= 1.0`), Refuted on Raw Spearman `ρ` by Negative `Φ_4`
Across all **278** strictly positive states (`n = 4`: 166; `n = 5`: 103; `n = 6`: 9), exact IIT-4.0 `Φ_4` obeyed a tight empirical linear-in-`n` upper bound:

$$\Phi_4(s) \le C_{\text{emp}} \cdot n \cdot \text{min\_dircut\_tv}(s), \quad C_{\text{emp}} = 0.838036 < 1.0$$

| System Size / Family | Positive States | `max C = Φ / (n · TV)` | 99th pct `C` | Median `C` | Raw Spearman `ρ(TV, Φ)` | Clamped `ρ(TV, max(0, Φ))` |
|---|---:|---:|---:|---:|---:|---:|
| `n = 4` (1,872 states) | 166 | **0.838036** | 0.827456 | 0.236311 | -0.300475 | **+0.351464** (`p = 1.5e-55`) |
| `n = 5` (1,891 states) | 103 | **0.769973** | 0.714828 | 0.141770 | -0.367153 | **+0.298334** (`p = 3.6e-40`) |
| `n = 6` (480 states) | 9 | **0.288916** | 0.274734 | 0.089312 | -0.365327 | **+0.183420** (`p = 5.3e-5`) |
| `noisy_bool` | 90 | 0.838036 | 0.828620 | 0.318437 | — | — |
| `logistic` | 170 | 0.554948 | 0.494049 | 0.180672 | — | — |
| `weak_coupling` | 18 | 0.708766 | 0.638596 | 0.105572 | — | — |

The tightest ratio across all 4,243 states occurred on `n = 4, noisy_bool, ε = 0.05, form_id = 21, state = 8`: `TV = 0.450000`, `Φ_4 = 1.508465`, `Φ_4 / TV = 3.352144`, `C = 0.838036`.

**Why H2's pre-registered Spearman `ρ >= 0.70` was refuted:** **2,757 / 4,243 (65.0%)** of stochastic states had strictly negative `state_phi < -1e-9` (minimum `-16.9337` bits at `n = 4`, `-8.0129` bits at `n = 5`, `-10.3001` bits at `n = 6`). When `TV == 0`, `Φ_4 == 0.0`; when `TV > 0` on a non-integrated stochastic state, `Φ_4` is usually negative—ranking `TV == 0` states *above* `TV > 0` states and inverting raw Spearman `ρ` to `-0.30 .. -0.37`. Clamping negative `Φ` to `max(0, Φ_4)` flips `ρ` strongly positive (`+0.18 .. +0.35`, all `p <= 5.3e-5`), while confirming that `min_dircut_tv` is a **necessary upper-envelope screen**, not a monotone predictor of `Φ_4`.

### H4 — Weak-Coupling Perturbations Scale Cleanly as `TV ≈ ε/2` Without Spurious Large `Φ_4`
Across 70 `weak_coupling` forms (`n = 4, 5, 6`):
- Spearman `ρ(ε, max_state_min_dircut_tv) = 0.979117` (`p = 8.84e-49`).
- Median `max_tv` tracks `ε / 2` exactly: `0.0005` (`ε = 1e-3`), `0.005` (`ε = 1e-2`), `0.025` (`ε = 0.05`), `0.050` (`ε = 0.10`), `0.100` (`ε = 0.20`).
- **28 / 28 (100.0%)** of forms with `ε <= 0.01` had `max_phi < 0.05` bits (in fact **56 / 56 = 100%** for `ε <= 0.10`; max `0.000481` at `ε = 1e-3`, `0.014175` at `ε = 1e-2`, `0.036526` at `ε = 0.10`). Only 2 / 14 forms crossed `0.05` bits at `ε = 0.20` (max `0.086170` bits).

---

## 2. ROC-AUC & Calibrated Safe Screening Thresholds `τ(ε)` and `τ_bound(n)` (H3)

Restricting strictly to non-zero-TV stochastic states (`state_min_dircut_tv > 1e-12`, N = 2,569):
- **Strong ROC-AUC for meaningful integration (`Φ_4 > 0.05` bits) at every `n` and every `ε`:**
  - `n = 4`: **0.900118** (91 / 1,105 states)
  - `n = 5`: **0.930525** (63 / 1,152 states)
  - `n = 6`: **0.892182** (5 / 312 states)
- **Per-`ε` 0%-FN calibrated screening table `τ(ε)`:**

| Noise / Coupling `ε` | Non-zero-TV States | Meaningful (`Φ > 0.05`) | 0%-FN `τ(ε)` | Non-integrated Screened | ROC-AUC (`Φ > 0.05`) |
|---:|---:|---:|---:|---:|---:|
| `0.001` | 551 | 42 | `0.056204` | **80.16%** | 0.916503 |
| `0.010` | 497 | 24 | `0.083057` | **85.41%** | 0.944811 |
| `0.050` | 508 | 33 | `0.072065` | **73.26%** | 0.901180 |
| `0.100` | 512 | 29 | `0.051061` | **63.35%** | 0.910009 |
| `0.200` | 501 | 31 | `0.050000` | **42.55%** | 0.891215 |

- **Why H3 was technically refuted on LOFO:** Leave-one-family-out `τ_safe` gave **0 / 90 FN** on `noisy_bool` and **0 / 67 FN** (68.4% screened) on `logistic`, but on `weak_coupling` (which had only **2** meaningful states in the entire dataset) `τ_safe = 0.051061` missed **1 / 2** states (which sat at `TV = 0.050000`, `0.00106` below the threshold), while screening 89.7% of non-integrated states.
- **Recommended zero-FN analytical screen:** Using the empirical envelope `Φ_4 <= n · TV` (`C_emp = 0.838 < 1.0`), setting `τ_bound(n, Φ_0) = Φ_0 / n` (for `Φ_0 = 0.05`: `0.0125` at `n = 4`, `0.0100` at `n = 5`, `0.0083` at `n = 6`) achieves **0 / 159 (0.0%) FN** across all three families and all `n`, screening **35.81%** (863 / 2,410) of non-zero-TV non-integrated states and **62.12%** (2,537 / 4,084) of all non-integrated states.

---

## 3. Ascending-TV Partition Pre-Ordering Benchmark & Negative-`Φ` Audit (H5, H6)

In Benchmark Panel B45 (**623** paired states: 316 at `n = 4`, 307 at `n = 5`):

| Regime | `n = 4` Median Speedup | `n = 4` Wall-Clock Speedup | `n = 5` Median Speedup | `n = 5` Wall-Clock Speedup | Exact Mismatches |
|---|---:|---:|---:|---:|---:|
| **Strictly positive (`Φ_4 > 1e-9`)** | 1.0417x (N=16) | 1.0156x (3.12s→3.07s) | 1.0399x (N=7) | 1.1087x (12.17s→10.98s) | **0 / 23 (0.0%)** |
| **SC reducible/neg (`Φ_4 <= 1e-9, sc=1`)** | 1.2772x (N=220) | **1.3728x** | 1.1044x (N=172) | **1.4234x** | — |
| **Non-SC (`Φ_4 == 0, sc=0`)** | 0.2594x (N=80) | 0.2799x | 0.1333x (N=128) | 0.1357x | 0 / 208 |
| **All `Φ_4 <= 1e-9` combined** | 1.1378x (N=300) | 1.3318x (2.92s→2.19s) | 0.9920x (N=300) | 1.3881x (8.67s→6.24s) | — |
| **Negative-`Φ` states (`Φ_4 < -1e-9`)** | — | — | — | — | **291 / 341 (85.34%)** |

Two sharp mechanistic lessons explain why stochastic pre-ordering behaves differently from deterministic pre-ordering (PR #1575's 19.3x–113.0x):
1. **Must guard TV pre-ordering behind `connectivity.is_strong()`:** On non-strongly-connected forms (`sc = 0`), PyPhi already exits in ~0.15 ms via `NO_STRONG_CONNECTIVITY`; computing TV (`0.50 ms` at `n=4`, `1.17 ms` at `n=5`) *before* that check creates a 4×–7× slowdown.
2. **Negative-`Φ` short-circuiting compresses default-order runtime AND breaks order invariance:** On strongly connected stochastic `Φ <= 0` states, many partitions yield negative `φ_s < 0`, so PyPhi's default order already short-circuits after a median of **4.0 partitions** (vs **1.0** with ascending-TV ordering at `n = 5`), yielding a modest **1.37x–1.42x** speedup rather than 19x–113x.

---

## 4. Standing PyPhi Upstream Issue Audit (`results/pyphi_audit.json`)

1. **[HIGH — `PYPHI-AUDIT-01`] Negative-`Φ` short-circuiting makes `new_big_phi.sia()` partition-order dependent (`pyphi/new_big_phi/__init__.py:385-395`):**
   - `MapReduce(evaluate_partition, partitions, ..., shortcircuit_func=utils.is_falsy)` stops on the *first* partition whose `SystemIrreducibilityAnalysis` evaluates falsy (`phi <= 0`). Because generic stochastic TPMs produce `phi < 0` on **65.0%** of states (2,757 / 4,243) and multiple partitions have distinct negative `phi`, reordering partitions changes the returned `sia.phi` on **291 / 341 (85.34%)** of negative-`Φ` states (`n = 4`: 142/172 = 82.56%, max diff **7.944092 bits**; `n = 5`: 149/169 = 88.17%, max diff **1.402595 bits**).
   - **Minimal reproducer** (logged in `results/pyphi_audit.json`): `n = 4, logistic, ε = 0.001, form_id = 40, state = [1, 1, 0, 0]` returns `phi_default = -0.00427731` (partition `{n0n1,n2n3}`) vs `phi_ordered = -0.00002467` (partition `{[0, 1],[2, 3]}`).
   - **Upstream fix direction:** Either clamp `sia.phi` to `0.0` when short-circuiting on `utils.is_falsy` (consistent with IIT 4.0's non-negative `φ_s = max(0, ...)`), or document explicitly that negative `sia.phi` values are arbitrary first-hit witnesses rather than global MIP minima.
2. **[MEDIUM — `PYPHI-AUDIT-02`] Scope & placement of `PYPHI-PR-07` (ascending-TV partition pre-ordering):**
   - Safe on strictly positive states (**0 / 23** mismatches, `max_abs_diff = 0.0`).
   - Must be placed **inside** `sia()` *after* `connectivity.is_strong()` and `_has_no_cause_or_effect()`, where it delivers 19.3x–113.0x on deterministic `Φ = 0` states and 1.37x–1.42x on strongly connected stochastic `Φ <= 0` states with negligible overhead (~1.04x) on `Φ > 0` states.
3. **[LOW — `PYPHI-AUDIT-03`] System intrinsic-information ties persist on continuous stochastic TPMs (`pyphi/new_big_phi/__init__.py:52-63`):**
   - Even with continuous noise, **1,566 / 4,243 (36.9%)** of stochastic states exhibited tied maximal cause/effect states (`n = 4`: 703/1,872; `n = 5`: 684/1,891; `n = 6`: 179/480).
