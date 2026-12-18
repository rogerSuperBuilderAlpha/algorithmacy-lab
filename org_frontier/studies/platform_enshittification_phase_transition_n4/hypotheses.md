# Pre-Registered Hypotheses: Platform Enshittification Lifecycle & Extraction Phase Transition (n = 4)

- **Study path:** `org_frontier/studies/platform_enshittification_phase_transition_n4/`
- **Branch:** `study/dec18-enshittification-n4`
- **Date:** 2026-12-18 (pre-registered prior to running any experiments)
- **Instrument:** Exact IIT 4.0 whole-system `sia` via PyPhi 4.0 (`b78d0e342`, Python 3.13.5, `/workspace/obgs-venv/bin/python`, default `PRECISION = 13`, `SHORTCIRCUIT_SIA = True`, `VALIDATE_SUBSYSTEM_STATES = True`, `PARALLEL = False`; note stub `graphillion` is unused by whole-system `sia`).

## 1. Research Question

Cory Doctorow (2023) describes platform *enshittification* as a three-stage lifecycle: (1) platforms are good to end users; (2) they abuse users to lock in business suppliers; (3) they abuse both users and businesses to extract rents for the platform and its ad/extraction machinery. In IIT 4.0 terms, does this lifecycle correspond to a sharp **maximal-complex phase transition** in a 4-node organizational system `(U, B, P, A)`—where irreducible causal integration jumps from a multi-sided value-creating triad `{U, B, P}` through a business-capture dyad `{B, P}` to an extractive core `{P, A}` that excludes both users and businesses—and can interoperability or credible exit reverse it?

## 2. Formal Model (`n = 4`)

Nodes (indexed `0, 1, 2, 3`):
- `0 = U`: Users (end-user activity/engagement)
- `1 = B`: Business Suppliers (merchants, creators, publishers)
- `2 = P`: Platform Core (matching, ranking, marketplace infrastructure)
- `3 = A`: Ad / Extraction Engine (pay-to-play boost, ad-auction, rent-extraction module)

### Parameters
- `u ∈ [0, 1]`: user-serving weight
- `x ∈ [0, 1]`: extraction / ad-engine coupling rate
- `e ∈ [0, 1]`: exit / interoperability elasticity
- `exit_mode ∈ {interop_only, exit_disciplined}`:
  - `interop_only`: `u_eff = u`, `x_eff = x` (opens direct `U ↔ B` peer interoperability without changing `P`'s internal weights)
  - `exit_disciplined`: `u_eff = u + e * (1 - u)`, `x_eff = x * (1 - e)` (credible exit opens `U ↔ B` interoperability and competitively disciplines `P`)
- `R ∈ {AND, MAJ, XOR}`: 2-input binary rule family `g_R(a, b)`:
  - `AND`: `1.0` if `a == 1 and b == 1` else `0.0`
  - `MAJ`: `0.5 * (a + b)` (exact 2-input linear voter)
  - `XOR`: `1.0` if `a != b` else `0.0`
- `ε ∈ (0, 0.5]`: symmetric bit-flip noise via `noisy(q, ε) = (1 - 2ε) * q + ε`

### Conditional-Independence State-by-Node TPM
For state `s = (s_U, s_B, s_P, s_A) ∈ {0, 1}^4`, let `w_UB = (1 - x_eff) * u_eff`, `w_B = (1 - x_eff) * (1 - u_eff)`, `w_PA = x_eff`. Each node updates independently with `P(S_i^{t+1} = 1 | S^t = s) = noisy(q_i(s), ε)`, where:

- **Platform Core `P`:**
  `q_P(s) = w_UB * g_R(s_U, s_B) + w_B * g_R(s_B, s_P) + w_PA * g_R(s_P, s_A)`
- **Ad / Extraction Engine `A`:**
  `q_A(s) = w_PA * g_R(s_P, s_A) + (1 - w_PA) * 0.5`
- **Business Suppliers `B`:**
  `q_B(s) = e * g_R(s_U, s_B) + (1 - e) * [w_UB * g_R(s_U, s_P) + w_B * g_R(s_B, s_P) + w_PA * g_R(s_P, s_A)]`
- **Users `U`:**
  `q_U(s) = e * g_R(s_U, s_B) + (1 - e) * [w_UB * g_R(s_B, s_P) + w_B * s_P + w_PA * g_R(s_P, s_A)]`

### Exact Computation Protocol
- For every unique system, compute exact IIT 4.0 `sia` across all `16` states × all `11` subsets of size `|S| ≥ 2`.
- Maximal complex identity is evaluated with explicit tie detection (tolerance `1e-9`): both unique wins and exact ties are tracked rather than relying solely on PyPhi's silent `maximal_complex()` tie-drop.
- Connectivity matrices are inferred with `atol = 1e-12` to eliminate floating-point spurious edges (with `cm = None` and raw `infer_cm` explicitly benchmarked in `results/pyphi_audit.json`).

### Experimental Grids
1. **Grid 1 (2D Lifecycle Phase Diagram):** `u ∈ {0.0, 0.2, 0.4, 0.6, 0.8, 1.0}` × `x ∈ {0.0, 0.2, 0.4, 0.6, 0.8, 1.0}` × `R ∈ {AND, MAJ, XOR}` at `e = 0, ε = 0.05` (108 systems).
2. **Grid 2 (1D Lifecycle Trajectory):** `τ ∈ {0.00, 0.05, ..., 1.00}` (21 points: `τ ∈ [0, 0.5]` linearly moves `(u=1, x=0) → (u=0, x=0.4)`; `τ ∈ [0.5, 1.0]` linearly moves `(u=0, x=0.4) → (u=0, x=1.0)`) × `R ∈ {AND, MAJ, XOR}` at `e = 0, ε = 0.05` (63 cells; 59 new unique systems).
3. **Grid 3 (Interoperability & Exit Elasticity Sweep):** 3 anchors—`Stage2_Capture (u=0.0, x=0.4)`, `Stage25_Late (u=0.1, x=0.6)`, `Stage3_Extract (u=0.0, x=0.9)`—× `e ∈ {0.0, 0.2, 0.4, 0.6, 0.8, 1.0}` × `exit_mode ∈ {interop_only, exit_disciplined}` × `R ∈ {AND, MAJ, XOR}` at `ε = 0.05` (108 cells; 99 unique systems).
4. **Grid 4 (Noise Sweep):** 3 anchors—`Stage1 (u=1.0, x=0.0)`, `Stage2 (u=0.0, x=0.4)`, `Stage3 (u=0.0, x=1.0)`—× `ε ∈ {0.01, 0.05, 0.15, 0.30, 0.50}` × `R ∈ {AND, MAJ, XOR}` at `e = 0` (45 cells; 36 new unique systems).

## 3. Structural Controls (C1–C4)

- **C1 (Stage-1 `A`-Decoupling):** At `(u = 1.0, x = 0.0, e = 0.0, ε = 0.05)` across all 3 rules, `A` has zero causal edges to/from `{U, B, P}`. Every subset containing `A` must yield `0` positive-`Φ_4` states (`Φ_4 ≤ 1e-12`) and `0%` maximal-complex wins.
- **C2 (Exact `U ↔ B` Permutation Symmetry):** At `(u = 1.0, x = 0.0, e = 0.0)` and `(u = 0.0, x = 1.0, e = 0.0)`, swapping `U ↔ B` leaves the TPM bit-for-bit identical (`max_tpm_sym_err == 0.0`). For all mirrored states with positive `Φ_4 > 1e-9`, `|Φ_4(s) - Φ_4(swap_UB(s))| ≤ 1e-9`. Any violation (on `Φ > 0` or `Φ ≤ 0`) is flagged and audited as a PyPhi symmetry bug.
- **C3 (Stage-3 Extractive Closure):** At `(u = 0.0, x = 1.0, e = 0.0, ε = 0.05)` across all 3 rules, `{U, B}` have zero outgoing edges into `{P, A}`. Therefore `WHOLE_4`, `{U, B, P}`, `{U, P, A}`, and `{B, P, A}` must have `0` positive-`Φ_4` states, and `{P, A}` must win `100%` of positive maximal-complex states.
- **C4 (High-Noise Null Collapse):** At `ε = 0.50` across all 3 stage anchors and 3 rules, every TPM entry is `0.5`, so `Φ_4 ≤ 1e-12` across 100% of states and subsets.

## 4. Falsifiable Pre-Registered Hypotheses (H1–H6)

- **H1 (Sharp Stage-1 → Stage-3 Core Flip):** Along the 1D trajectory `τ ∈ [0, 1]`, at `τ = 0.0` the multi-sided triad `{U, B, P}` wins `≥ 75%` of positive maximal-complex states in all 3 rule families, while at `τ = 1.0` the extractive dyad `{P, A}` wins `100%` of positive maximal-complex states in all 3 rule families, with a sharp crossover `τ_PA* ∈ [0.50, 0.85]` where `{P, A}` first exceeds `50%` of positive maximal-complex wins.
- **H2 (Stage-2 Business-Capture Regime `{B, P}`):** In the Stage-2 window (`u = 0.0, x ∈ [0.0, 0.4]`), the business-platform dyad `{B, P}` becomes the modal maximal complex (winning `> 50%` of positive maximal-complex states in at least 2 of 3 rule families at `(u = 0.0, x = 0.2)`), while User `U` inclusion in the winning maximal complex drops below `25%` before `{P, A}` takes over.
- **H3 (Rule-Family Extraction Resistance):** `XOR` resists enshittification longer than monotone `AND` and `MAJ`: on the 1D trajectory, `XOR` maintains higher mean `Φ_4({U, B, P})` than both `AND` and `MAJ` across `τ ∈ [0.0, 0.4]` by at least `+0.10` bits, and exhibits a later or equal `{P, A}` takeover threshold (`τ_PA*(XOR) ≥ τ_PA*(AND)` and `τ_PA*(XOR) ≥ τ_PA*(MAJ)`).
- **H4 (Structural Interoperability Escapes Rather Than Re-Integrates):** Under `interop_only` at `Stage3_Extract (u = 0.0, x = 0.9)`, raising `e` from `0.0 → 1.0` lifts direct peer `{U, B}` wins (including exact ties with `{P, A}`) from `0%` to `≥ 50%` of positive maximal-complex states, while `WHOLE_4` and `{U, B, P}` each remain `< 10%` across all `e ∈ [0, 1]`.
- **H5 (Competitive Exit Discipline Restores Multi-Sided Integration):** Under `exit_disciplined` at `Stage3_Extract (u = 0.0, x = 0.9)`, raising `e` from `0.0 → 1.0` reduces `{P, A}` maximal-complex wins from `> 80%` to `< 10%` and restores multi-sided integration (`{U, B, P}` or `WHOLE_4` winning `≥ 50%` of positive states at `e = 0.6` or `e = 0.8` in at least 2 of 3 rule families).
- **H6 (Monotonic Noise Decay Without Phase-Order Reversal):** Across `ε ∈ {0.01, 0.05, 0.15, 0.30}`, mean positive `Φ_4` of the dominant complex decays strictly monotonically with `ε` in `9 / 9` `(stage × rule)` series, while the modal winning complex identity (`{U, B, P}` in Stage 1, `{P, A}` in Stage 3) remains invariant across `ε ∈ {0.01, 0.05, 0.15}`.

## 5. Mandatory PyPhi 4.0 Upstream Audit Plan

Every run will log PyPhi 4.0 runtime behavior into `results/pyphi_audit.json` with exact source file/line references and minimal reproducers:
1. `infer_cm` floating-point spurious edges vs `atol = 1e-12` (`pyphi/tpm.py`).
2. Default `cm = None` (all-ones CM) slowdown vs sparse exact CM (`pyphi/network.py`).
3. Negative `sia.phi < -1e-12` frequency and `U ↔ B` permutation symmetry breaks on both `Φ > 0` and `Φ ≤ 0` (`pyphi/new_big_phi/__init__.py`).
4. Silent `maximal_complex()` tie-drops, especially disjoint `{U, B}` vs `{P, A}` exact ties under `interop_only` (`pyphi/new_big_phi/__init__.py`).
5. `system_state` tie-induced `Φ` spread (`pyphi/new_big_phi/__init__.py`).
6. `PRECISION ∈ {6, 9, 13}` sensitivity near phase boundaries (`x = 0.001`, `x = 0.999`).
7. Any exceptions (`StateUnreachableError`, `conditionally_independent` errors, etc.) encountered during the study.
