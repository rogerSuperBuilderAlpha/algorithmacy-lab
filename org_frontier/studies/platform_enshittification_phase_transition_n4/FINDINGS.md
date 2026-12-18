# Findings: Platform Enshittification Lifecycle & Extraction Phase Transition (n = 4)

- **Study:** `org_frontier/studies/platform_enshittification_phase_transition_n4/`
- **Branch:** `study/dec18-enshittification-n4`
- **Date:** 2026-12-18
- **Pre-registration:** `hypotheses.md` (Commit 1 `de3d3190`, pushed before any experiments ran)
- **Instrument:** Exact IIT 4.0 whole-system `sia` via PyPhi 4.0 (`b78d0e342`, Python 3.13.5, `/workspace/obgs-venv/bin/python`, `PRECISION = 13`, `SHORTCIRCUIT_SIA = True`, `VALIDATE_SUBSYSTEM_STATES = True`, `PARALLEL = False`; stub `graphillion` unused by whole-system `sia`).
- **Scale & Runtime:** **294** unique `n = 4` systems × **16** states × **11** subsets (`|S| ≥ 2`) = **51,744** exact IIT 4.0 `sia` evaluations in **119.65 s** (`--jobs 2`).

## 1. Executive Summary

We formalized Cory Doctorow's three-stage *enshittification* lifecycle in an exact 4-node IIT 4.0 model `(U, B, P, A)`—Users `U`, Business Suppliers `B`, Platform Core `P`, and Ad/Extraction Engine `A`—across a 2D `(u, x)` phase diagram, a 21-point 1D lifecycle trajectory `τ ∈ [0, 1]`, an interoperability/exit elasticity sweep `e ∈ [0, 1]` under two governance mechanisms (`interop_only` vs `exit_disciplined`), and a 5-level noise sweep `ε ∈ {0.01, 0.05, 0.15, 0.30, 0.50}`.

**All 4 structural controls (C1–C4) pass.** Of 6 pre-registered hypotheses, **2 are supported (H2, H4)** and **4 are informatively refuted (H1, H3, H5, H6)** by two sharp structural mechanisms:

1. **Monotone platforms (`AND`, `MAJ`) are already dyadically split in Stage 1, whereas `XOR` forms a true 3-party `{U, B, P}` core.** Even at `(u = 1.0, x = 0.0)`, `{U, B, P}` wins **100.0%** of positive states under `XOR` (`mean Φ_4 = 0.688776` bits) but only **14.29%** under `AND` and **25.00%** under `MAJ` (where bilateral dyads—modally `{B, P}`—already dominate).
2. **Stage-2 business capture (`{B, P}`) and Stage-3 extractive closure (`{P, A}`) are razor-sharp across all 3 rule families.** At `(u = 0.0, x = 0.2)`, `{B, P}` wins **66.67% (`AND`)**, **83.33% (`MAJ`)**, and **100.00% (`XOR`)** while User `U` inclusion drops to **0.00%** in all 3 rules. Along the 1D trajectory, `{P, A}` crosses 50% dominance at **`τ_PA* = 0.65` (`x = 0.58`)** for `AND`/`MAJ` and **`τ_PA* = 0.70` (`x = 0.64`)** for `XOR`, reaching **100.0%** capture at `τ = 1.0`.
3. **Interoperability and credible exit *disintermediate* rather than *re-integrate* the platform.** Under `interop_only` at Stage 3 (`u = 0.0, x = 0.9`), raising `e` from `0 → 1` lifts direct peer `{U, B}` wins from **0.0%** to **57.14% (`AND`)**, **85.71% (`MAJ`)**, and **66.67% (`XOR`)**, while `WHOLE_4` and `{U, B, P}` stay at **0.00%**. Even under `exit_disciplined`—where `{P, A}` is driven all the way down to **0.00%** and User `U` inclusion rebounds to **100.0%**—multi-sided `{U, B, P}` never recovers (`max 7.69%` in `AND`, `0.00%` in `MAJ`/`XOR`); instead, direct peer `{U, B}` wins **100.0%** at `e = 1.0` in all 3 rules.

## 2. Structural Controls (C1–C4)

| Control | Specification | Measured Result | Verdict |
|---|---|---|---|
| **C1** | Stage-1 `A`-decoupling at `(u=1, x=0, e=0, ε=0.05)` | Max positive-`Φ_4` states in any subset containing `A` = **0** across all 3 rules | **PASS** |
| **C2** | Exact `U ↔ B` permutation symmetry on `Φ_4 > 0` at `(1,0)` and `(0,1)` | `max_tpm_err = 0.0`, `pos_breaks = 0`, `max_pos_diff = 3.33e-16` | **PASS** |
| **C3** | Stage-3 extractive closure at `(u=0, x=1, e=0, ε=0.05)` | `0` positive states in `WHOLE_4, UBP, UPA, BPA`; `min_PA_win_share = 1.0000` | **PASS** |
| **C4** | High-noise null collapse at `ε = 0.50` | `0` positive-`Φ_4` states across all 9 anchor × rule systems | **PASS** |

*(Note: while C2 passes on the 6 anchor systems at `(1,0)` and `(0,1)`, extending the exact `U ↔ B` symmetry audit across all 69 `U ↔ B`-symmetric systems in the full study uncovered a **critical `0.881713`-bit positive-`Φ` PyPhi 4.0 bug** on `MAJ` at `e = 1.0, exit_disciplined`; see Section 5.)*

## 3. Pre-Registered Hypothesis Verdicts (H1–H6)

| ID | Hypothesis | Pre-Registered Bar | Measured Result | Verdict |
|---|---|---|---|---|
| **H1** | Sharp Stage-1 → Stage-3 core flip | `{U,B,P} ≥ 75%` at `τ=0` (all 3 rules), `{P,A} = 100%` at `τ=1`, `τ_PA* ∈ [0.50, 0.85]` | `τ=0` `UBP`: `AND 14.29%`, `MAJ 25.00%`, `XOR 100.00%`; `τ=1` `PA`: `100.0%` (3/3); `τ_PA*`: `AND 0.65`, `MAJ 0.65`, `XOR 0.70` | **REFUTED** (Stage-1 dyadic split in `AND`/`MAJ`) |
| **H2** | Stage-2 business capture `{B, P}` | `BP > 50%` and `U_incl < 25%` at `(u=0, x=0.2)` in `≥ 2/3` rules | `BP`: `AND 66.67%`, `MAJ 83.33%`, `XOR 100.00%` (**3/3**); `U_incl = 0.00%` (**3/3**) | **SUPPORTED** |
| **H3** | `XOR` extraction resistance | `mean Φ(UBP)` on `τ ∈ [0, 0.4]` beats `AND` and `MAJ` by `≥ +0.10` bits AND `τ_PA*(XOR) ≥ τ_PA*(AND, MAJ)` | `XOR 0.147508 > AND 0.131386 (+0.016121) > MAJ 0.047973 (+0.099535)`; `τ_PA*`: `0.70 > 0.65` (later holds, margin misses `+0.10`) | **REFUTED** (margin `+0.0161` vs `AND`, `+0.0995` vs `MAJ`) |
| **H4** | `interop_only` escapes rather than re-integrates | At Stage 3 `(u=0, x=0.9)`: `UB` rises `0% → ≥ 50%` (3/3); `WHOLE_4, UBP < 10%` for all `e` | `UB`: `0% → AND 57.14%, MAJ 85.71%, XOR 66.67%` (3/3); `max(WHOLE_4, UBP) = 0.00%` | **SUPPORTED** |
| **H5** | `exit_disciplined` restores multi-sided core | `PA` drops `>80% → <10%`; `UBP + WHOLE_4 ≥ 50%` at `e ∈ {0.6, 0.8}` in `≥ 2/3` rules | `PA` drops `100%/66.7%/88.9% → 0.0%` (3/3), but `max(UBP+WHOLE_4)` is `7.69% (AND)`, `0.0% (MAJ, XOR)` (**0/3**); `{U, B}` takes over `100%` | **REFUTED** (disintermediation into `{U, B}`, not `{U, B, P}`) |
| **H6** | Monotonic noise decay + invariant modal phase | Strict decay in `9/9` series AND Stage-1 modal `= UBP`, Stage-3 modal `= PA` across `ε ∈ {0.01, 0.05, 0.15}` | Strict decay in **9/9 (100%)** series; Stage-3 modal `= PA` (3/3), but Stage-1 modal is `BP` (not `UBP`) for `AND` and `MAJ` across all 3 `ε` levels | **REFUTED** (Stage-1 `AND`/`MAJ` modal is `BP`, though invariant) |

## 4. Detailed Quantitative Results

### 4.1 1D Enshittification Trajectory (`results/grid2_trajectory_1d.csv`)
- **Stage 1 (`τ = 0.00, u = 1.0, x = 0.0`):** `XOR` integrates as `UBP` on **100.0%** of positive states (`Φ_UBP = 0.688776`, `U_incl = 1.0000`). `AND` (`Φ_UBP = 0.575029`, `win_UBP = 14.29%`, `win_BP = 42.86%`, `U_incl = 71.43%`) and `MAJ` (`Φ_UBP = 0.103991`, `win_UBP = 25.00%`, `win_BP = 25.00%`, `U_incl = 75.00%`) already show dyadic fragmentation.
- **Stage 2 (`τ = 0.50, u = 0.0, x = 0.4`):** `Φ_UBP = 0.000000` and `U_incl = 0.0000` across all 3 rules. `BP` captures **66.67% (`AND`)**, **83.33% (`MAJ`)**, and **100.00% (`XOR`)** of positive states.
- **Phase Transition (`τ = 0.60 → 0.70`):**
  - `AND`: `PA` jumps from **33.33%** (`τ = 0.60, x = 0.52`) → **66.67%** (`τ = 0.65, x = 0.58`) → **100.00%** (`τ = 0.70, x = 0.64`).
  - `MAJ`: `PA` jumps from **50.00%** (`τ = 0.60`) → **66.67%** (`τ = 0.65`) → **100.00%** (`τ = 1.00`).
  - `XOR`: `PA` jumps from **25.00%** (`τ = 0.60`) → **50.00%** (`τ = 0.65`) → **66.67%** (`τ = 0.70, x = 0.64`) → **100.00%** (`τ = 1.00`).

### 4.2 Interoperability vs Competitive Exit (`results/grid3_exit_interop.csv`)
At `Stage3_Extract (u = 0.0, x = 0.9)`:
- **`interop_only` (`e = 0.0 → 1.0`):** Direct peer `{U, B}` rises from **0.0%** to **57.14% (`AND`)**, **85.71% (`MAJ`)**, and **66.67% (`XOR`)**, while `{P, A}` persists at **42.86% / 14.29% / 33.33%** (a bifurcated two-dyad world: users and businesses coordinate directly while the platform remains an isolated extractive husk).
- **`exit_disciplined` (`e = 0.0 → 1.0`):** `{P, A}` collapses from **100.0% / 66.67% / 88.89%** to **0.00%** in all 3 rules, and `{U, B}` wins **100.00%** at `e = 1.0` in all 3 rules. Multi-sided `{U, B, P}` reaches only a brief peak of **7.69%** (`AND, e = 0.6`) and **12.50%** (`MAJ, e = 0.4`), and `WHOLE_4` stays at **0.00%** everywhere.

### 4.3 Noise Sweep (`results/grid4_noise_sweep.csv`)
Mean best `Φ_4` decays strictly monotonically across `ε ∈ {0.01, 0.05, 0.15, 0.30}` in **9 / 9** series (e.g., `Stage1_XOR`: `0.7389 → 0.6888 → 0.5251 → 0.2535`; `Stage3_XOR`: `0.4927 → 0.4617 → 0.3712 → 0.2051`), collapsing to exactly `0.000000` at `ε = 0.50`.

## 5. Mandatory PyPhi 4.0 Upstream Audit (`results/pyphi_audit.json`)

Across **51,744** exact `sia` calls on **294** systems:

1. **CRITICAL — Positive-`Φ` `U ↔ B` Permutation Symmetry Break (`PYPHI-ENSH-02 / 07`, `pyphi/new_big_phi/__init__.py:35-65, 297-413`):**
   Across 69 bit-for-bit `U ↔ B` symmetric systems (`tpm_ub_sym_err = 0.0`), **12** mirrored state pairs broke exact symmetry on **positive `Φ_4 > 0`** by **`0.881713` bits**—flipping binary irreducibility (`Φ > 0` vs `Φ ≤ 0`)!
   - Minimal reproducer: `MAJ` at `e = 1.0, exit_disciplined, ε = 0.05` (e.g., `u = 0.0, x = 0.4`), subset `{U, B} = (0, 1)`: `sia(sub, state=(0,1,0,0)).phi = +0.431248` vs mirrored `sia(sub, state=(1,0,0,0)).phi = -0.450465` (`|Δ| = 0.881713` bits).
   - Additionally, **13,120 / 51,744 (25.36%)** calls returned negative `sia.phi < -1e-12` (worst **`-1.589800` bits** at `u=0, x=0.94, AND, BPA, (0,0,1,1)`), driving **82** non-positive symmetry breaks (up to `0.536450` bits).
2. **HIGH — Silent `maximal_complex()` Tie-Drops & Relabeling Flips (`PYPHI-ENSH-01`, `pyphi/new_big_phi/__init__.py:578-582`):**
   At `(u=0, x=1, e=1, interop_only)`, disjoint dyads `{U, B}` and `{P, A}` have bit-for-bit identical `Φ_4`. `maximal_complex()` silently dropped ties on **10 / 10 (100%)** tested tied states (`1 AND` at `1.671429`, `5 MAJ` at `0.500963`, `4 XOR` at `0.923441`) and flipped the returned winner from `('A', 'P')` to `('B', 'U')` on **10 / 10 (100%)** states under `{U, B} ↔ {P, A}` node relabeling. (42 tied positive states occurred across the full study.)
3. **MEDIUM — Default `cm = None` All-Ones CM Slowdown (`PYPHI-ENSH-03`, `pyphi/network.py:93-105`):**
   Omitting `cm` slows `sia()` by **17.98×** on `Stage1_XOR` (`111.53 ms` vs `6.20 ms`), **15.79×** on `Stage3_XOR` (`37.37 ms` vs `2.37 ms`), and **17.04×** on `InteropExit_AND` (`41.35 ms` vs `2.43 ms`).
4. **LOW — `ExplicitTPM.conditionally_independent()` 2D SBN Crash (`PYPHI-ENSH-05`, `pyphi/tpm.py:329-347`):**
   Calling `ExplicitTPM(tpm).conditionally_independent()` on a valid `(16, 4)` 2D state-by-node TPM raises `ValueError: operands could not be broadcast together with shapes (16,4) (2,2,2,2,4)`.
5. **Clean Negative Audits (`PYPHI-ENSH-04`, `PYPHI-ENSH-06`):**
   `ExplicitTPM.infer_cm()` produced **0** spurious edges across all 294 systems here, `StateUnreachableError` count was **0**, and `PRECISION = 6` vs `13` showed **0.0** difference and **0** false positives near `x ∈ {0.001, 0.999}`.

## 6. Reproducibility

- Full study: `PYPHI_WELCOME_OFF=1 /workspace/obgs-venv/bin/python org_frontier/studies/platform_enshittification_phase_transition_n4/run.py --jobs 2` (~120 s).
- Quick CI verification: `PYPHI_WELCOME_OFF=1 /workspace/obgs-venv/bin/python org_frontier/studies/platform_enshittification_phase_transition_n4/run.py --quick --jobs 2` (~7 s).
