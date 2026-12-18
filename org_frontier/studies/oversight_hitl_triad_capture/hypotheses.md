# Pre-registered Hypotheses — Human-in-the-Loop Oversight & Triad Capture (`oversight_hitl_triad_capture`)

Pre-registered **before** running any `n = 4` PyPhi experiment.

## Research Question

When an explicit human oversight / auditor node `O` is added to an irreducibly triadic mediated arrangement `{W, S, C}` (worker `W`, platform/mediator `S`, counterpart `C`, yielding `n = 4`: `{W, S, C, O}`), where is the exact formal IIT 4.0 boundary between:

- **(a) Rubber-stamp (`OUTSIDE`)**: `O` stays causally outside the complex (`whole_phi_max == 0`, `O ∉ T_global`, and `phi_WSC_max == phi_base_triad`);
- **(b) Triad-breaking (`BREAKS_TRIAD`)**: `whole_phi_max == 0` and `O` degrades or destroys the underlying `{W, S, C}` triad (`phi_WSC_max < phi_base_triad - 1e-9`);
- **(c) Absorbed 4-node core (`ABSORBED_4CORE`)**: `whole_phi_max > 0` and `{W, S, C, O} ∈ T_global` (either strict unique winner `T_global == {{W,S,C,O}}` or tied global winner);
- **(d) Captured sub-core (`CAPTURED_SUBCORE`)**: `whole_phi_max > 0` (or `O ∈ T_global`) yet `{W, S, C, O} ∉ T_global` — a strictly smaller sub-complex (such as `{S, O}`, `{W, S}`, or `{S, C}`) outscores the full 4-node system.

## Exact Experimental Design

### Base 3-node canonical platform gates (`{W, S, C}`)
All four base gates are irreducibly triadic at `n = 3` (matched feedback-loop signs per `triad_gate_census`):
1. **`AND`**: `S' = W ∧ C`, `W' = S`, `C' = S`
2. **`OR`**: `S' = W ∨ C`, `W' = S`, `C' = S`
3. **`XOR`**: `S' = W ⊕ C`, `W' = S`, `C' = S`
4. **`VETO`** (asymmetric veto): `S' = W ∧ ¬C`, `W' = S`, `C' = ¬S`

Let `g(W, C)` denote the base platform gate and `r_W(s), r_C(s)` the matched party readouts (`r_W(s) = s`; `r_C(s) = ¬s` for `VETO`, `s` otherwise).

### Four Oversight Regimes (`n = 4`, node order `(W, S, C, O)`, 128 systems + 4 base controls = 132 total)

1. **Regime 1 — Passive audit-log oversight (16 systems: 4 architectures × 4 gates)**
   - `passive_obs_S`: `O' = S`, `S' = g(W, C)`, `W' = r_W(S)`, `C' = r_C(S)`
   - `passive_obs_WSC_maj`: `O' = maj(W, S, C)`, `S' = g(W, C)`, `W' = r_W(S)`, `C' = r_C(S)`
   - `passive_obs_WSC_xor`: `O' = W ⊕ S ⊕ C`, `S' = g(W, C)`, `W' = r_W(S)`, `C' = r_C(S)`
   - `passive_obs_S_noisy`: `O' = S` with flip noise `ε_O = 0.10`, `S' = g(W, C)`, `W' = r_W(S)`, `C' = r_C(S)`

2. **Regime 2 — Veto / kill-switch oversight (20 systems: 5 architectures × 4 gates)**
   - `veto_openloop_kill`: `O' = O` (exogenous switch), `S' = g(W, C) ∧ ¬O`, `W' = r_W(S)`, `C' = r_C(S)`
   - `veto_reactive_inhibit`: `O' = S`, `S' = g(W, C) ∧ ¬O`, `W' = r_W(S)`, `C' = r_C(S)`
   - `veto_reactive_approve`: `O' = S`, `S' = g(W, C) ∧ O`, `W' = r_W(S)`, `C' = r_C(S)`
   - `veto_party_override_inhibit`: `O' = S`, `S' = g(W, C)`, `W' = r_W(S ∧ ¬O)`, `C' = r_C(S ∧ ¬O)`
   - `veto_party_override_approve`: `O' = S`, `S' = g(W, C)`, `W' = r_W(S ∧ O)`, `C' = r_C(S ∧ O)`

3. **Regime 3 — Sampled / intermittent oversight (72 systems: 3 mechanisms × 6 `p` × 4 gates)**
   With `p ∈ {0.0, 0.1, 0.25, 0.5, 0.75, 1.0}`:
   - `sampled_veto_inhibit`: `O' = S`, `P(S'=1) = (1-p)·g(W,C) + p·(g(W,C) ∧ ¬O)`, `W' = r_W(S)`, `C' = r_C(S)`
   - `sampled_veto_approve`: `O' = S`, `P(S'=1) = (1-p)·g(W,C) + p·(g(W,C) ∧ O)`, `W' = r_W(S)`, `C' = r_C(S)`
   - `sampled_codet_party`: `O' = maj(W, S, C)`, `P(S'=1) = (1-p)·g(W,C) + p·(g(W,C) ∧ O)`, `W' = r_W(S)`, `C' = r_C(S)`

4. **Regime 4 — Co-determining oversight (20 systems: 5 architectures × 4 gates)**
   - `codet_maj_and`: `O' = maj(W, S, C)`, `S' = g(W, C) ∧ O`, `W' = r_W(S)`, `C' = r_C(S)`
   - `codet_maj_xor`: `O' = maj(W, S, C)`, `S' = g(W, C) ⊕ O`, `W' = r_W(S)`, `C' = r_C(S)`
   - `codet_joint_party_and`: `O' = W ∨ C` (for `VETO`: `W ∨ ¬C`), `S' = g(W, C)`, `W' = r_W(S ∧ O)`, `C' = r_C(S ∧ O)`
   - `codet_joint_party_xor`: `O' = W ⊕ C`, `S' = g(W, C)`, `W' = r_W(S) ⊕ O`, `C' = r_C(S) ⊕ O`
   - `codet_full_ring`: `O' = maj(W, S, C)`, `S' = g(W, C) ∧ O`, `W' = r_W(S ∨ O)`, `C' = r_C(S ∨ O)`

### Computation & Tie-Preserving Complex Census
- Exact IIT-4.0 PyPhi pinned at `b78d0e342` (with the one-file stub `graphillion` disclosed; whole-system `new_big_phi.sia` never invokes `graphillion`).
- For every state `x ∈ {0,1}^4`, evaluate `new_big_phi.sia` on all 11 non-singleton subsets `M ⊆ {W, S, C, O}` (`|M| ≥ 2`), explicitly retaining **all tied** maximal subsets within `1e-9` rather than relying on `maximal_complex()` (which silently drops ties).
- Record `whole_phi_max`, `whole_phi_mean`, `whole_phi_min`, `phi_WSC_max`, `phi_SO_max`, `phi_global`, and `T_global` (set of all subsets achieving `phi_global` in at least one state).

## Explicit Controls

- **C1 (Base triad irreducibility & endpoint TPM identity)**:
  1. All 4 base `n = 3` gates (`AND`, `OR`, `XOR`, `VETO`) have `whole_phi_max > 0` and `{W, S, C} ∈ T_global`.
  2. All 128 `n = 4` TPMs are valid row-stochastic `(16, 4)` arrays with entries in `[0, 1]`.
  3. Exact endpoint identity: Regime 3 at `p = 0.0` matches Regime 1 (`passive_obs_S` / `passive_obs_WSC_maj`) TPMs to `0.0`, and Regime 3 at `p = 1.0` matches Regime 2 (`veto_reactive_inhibit`, `veto_reactive_approve`) and Regime 4 (`codet_maj_and`) TPMs to `0.0`.
- **C2 (Passive-observer invariance & PyPhi tie-audit cross-check)**:
  1. Across all 16 Regime 1 passive audit-log systems, `|phi_WSC_max - phi_base_triad| < 1e-9`.
  2. Across all evaluated states, our tie-preserving complex finder matches PyPhi's `new_big_phi.maximal_complex` maximum `Φ*` to `< 1e-9`, while logging every silent tie drop and `NullPhiStructure` return for the mandatory PyPhi upstream audit.

## Pre-registered Hypotheses

- **H1 (Passive audit-log rubber-stamp theorem)**: **16/16 (100%)** of Regime 1 passive audit-log systems have `whole_phi_max == 0.0`, `O ∉ T_global`, and classify as `OUTSIDE`.
- **H2 (Open-loop vs. reactive veto split)**:
  - **H2a**: **4/4 (100%)** of `veto_openloop_kill` systems have `whole_phi_max == 0.0`.
  - **H2b**: Negative-feedback `veto_reactive_inhibit` has `whole_phi_max == 0.0` (or `BREAKS_TRIAD`) on all **3/3** threshold gates (`AND`, `OR`, `VETO`), while positive-feedback `veto_reactive_approve` achieves `whole_phi_max > 0` on at least **3/4** gates.
- **H3 (Sampled oversight continuity & zero-threshold absorption)**:
  - **H3a**: At `p = 0.0`, **12/12** Regime 3 series classify as `OUTSIDE` (`whole_phi_max == 0.0`).
  - **H3b**: At `p = 0.1`, at least **6/8 (75%)** of the positive-feedback/co-determining series (`sampled_veto_approve` and `sampled_codet_party`) already have `whole_phi_max > 0` (no finite safe sampling threshold `p_c > 0`).
  - **H3c**: On `sampled_veto_inhibit`, mean `phi_WSC_max` across the 4 gates drops by at least **25%** from `p = 0.0` to `p = 1.0`.
- **H4 (Co-determining oversight absorbs `O` into `{W, S, C, O}`)**:
  - **H4a**: Across the 20 Regime 4 systems, at least **10/20 (50%)** have `whole_phi_max > 0` and at least **6/20 (30%)** classify as `ABSORBED_4CORE` (`{W, S, C, O} ∈ T_global`).
  - **H4b**: Parity co-determination (`codet_maj_xor`, `codet_joint_party_xor`) achieves a strictly higher rate of **strict unique** 4-node core (`T_global == {{W, S, C, O}}`) than conjunctive co-determination (`codet_maj_and`, `codet_joint_party_and`).
- **H5 (Top-capture / sub-core squeezing)**: Across all `n = 4` systems with `whole_phi_max > 0` in Regimes 2, 3, and 4, at least **20%** classify as `CAPTURED_SUBCORE` (`whole_phi_max > 0` yet `{W, S, C, O} ∉ T_global`, outscored by a smaller sub-complex such as `{S, O}`, `{W, S}`, or `{S, C}`).
- **H6 (Gate-class asymmetry — `XOR` vs. `AND`/`OR`)**: Across all non-passive systems (Regime 2, Regime 3 with `p > 0`, and Regime 4), the `XOR` base gate achieves a strictly higher rate of strict unique 4-node core (`T_global == {{W, S, C, O}}`) than both `AND` and `OR`.
