# Pre-Registered Hypotheses — Stateful Mediator Memory Sweep

**Study:** `org_frontier/studies/stateful_mediator_memory_sweep/`
**Date:** 2026-12-17
**Branch:** `study/dec17-stateful-memory`
**Engine:** Exact IIT-4.0 PyPhi pinned at `b78d0e342` (`/workspace/obgs-venv/bin/python`; discloses one-file `graphillion` stub since `sia` and `irreducible_complexes` never invoke `graphillion`).

## 1. Scientific Question

Prior threads (`org_frontier/threads/memory`, `org_frontier/threads/position_of_memory`) modeled memory as a 1-node self-loop inside an `n = 3` strict star `{W, S, C}` and measured Shapley credit share. Here we model memory as an **explicit 1-bit state register** (`n = 4`) placed in three distinct organizational positions on a 2-party + 1-platform coordination arrangement:

1. **Platform-side memory (`{W, S, M, C}`)**:
   - `P_plat_SM` (platform-internal history): `W' = f_W(S)`, `S' = f_S(W, C, M)`, `M' = g_M(S, M)`, `C' = f_C(S)`.
   - `P_plat_WCM` (platform user-profile memory): `W' = f_W(S)`, `S' = f_S(W, C, M)`, `M' = g_M(W, C, M)`, `C' = f_C(S)`.
2. **Party-side memory (`{W, M_W, S, C}`)**:
   - `P_party_WM` (party-internal diary): `W' = f_W(S, M_W)`, `M_W' = g_M(W, M_W)`, `S' = f_S(W, C)`, `C' = f_C(S)`.
   - `P_party_WSM` (party signal/outcome log): `W' = f_W(S, M_W)`, `M_W' = g_M(W, S, M_W)`, `S' = f_S(W, C)`, `C' = f_C(S)`.
3. **Shared ledger / institutional memory (`{W, S, L, C}`)**:
   - `P_ledger` (shared institutional record): `W' = f_W(S, L)`, `S' = f_S(W, C, L)`, `L' = g_L(W, S, C, L)`, `C' = f_C(S, L)`.

All five `n = 4` architectures are compared against the **exact complete census** of memoryless `n = 3` strict stars (`B0`: `W' = f_W(S)`, `S' = f_S(W, C)`, `C' = f_C(S)`, with non-constant `f_W, f_C ∈ {ID, NOT}` and all 16 Boolean `f_S`; `N = 64`).

## 2. Experimental Design & Exact Metrics

- **Part 1 (Random-rule architectural ensemble, seed `20261217`)**:
  - `B0`: exact census of all `64` memoryless `n = 3` strict stars with non-constant party rules.
  - `N = 60` random deterministic systems for each of the five `n = 4` architectures (`300` systems total). Every node's truth table is sampled uniformly from non-constant Boolean functions on its declared input set (preventing trivial disconnected constant nodes).
- **Part 2 (Paired canonical rule sweep, `72` systems)**:
  - `4` canonical mediator gates `S_base(W, C) ∈ {AND, OR, XOR, VETO(W & ~C)}` × `3` canonical memory update rules `{DELAY, STICKY_OR, PARITY_XOR}` × `2` readout couplings `{GATED_AND, MODULATED_XOR}` × `3` primary placements `{P_plat_SM, P_party_WM, P_ledger}`, with aligned party base rules `W_base = S`, `C_base = S`.
- **Part 3 (Explicit controls, `36` systems / `20` pairs)**:
  - `C1` (`16` systems): `8` write-only sink memory registers (`M' = S`, unread) + `8` constant inert registers (`M' = 0`) appended to `B0` systems.
  - `C2` (`20` mirrored pairs = `40` systems): `P_party_WM` (`{W, M_W, S, C}`) paired with its exact `W ↔ C` mirror (`{W, S, C, M_C}`).

For every system, exact IIT-4.0 `pyphi.new_big_phi.irreducible_complexes(net, state)` is evaluated across **all reachable states** `R` (exact image of the deterministic TPM, `VALIDATE_SUBSYSTEM_STATES = True`):
- `whole_phi_max = max_{s ∈ R} sia(net, s).phi`, `whole_phi_mean = mean_{s ∈ R} sia(net, s).phi`, `is_whole_integrated = (whole_phi_max > 1e-9)`.
- `phi_peak = max_{s ∈ R, c ∈ complexes(s)} c.phi`, and `Core_global` = exact set of all node subsets achieving `phi_peak` within `1e-9` (tie-aware, avoiding `maximal_complex()` silent tie-dropping).
- **Self-capture**: a subsystem `A` captures the global core (tied or strict) iff `A ∈ Core_global`, and **strictly captures** it iff `Core_global == {A}`.

## 3. Pre-Registered Hypotheses

- **H1 (Platform-memory regime expansion vs. `n = 3` baseline):**
  In Part 1, giving the platform user-profile memory (`P_plat_WCM`) increases the whole-system irreducibility rate (`whole_phi_max > 0`) relative to the `n = 3` memoryless census `B0` by at least **+10 percentage points** (`rate(P_plat_WCM) - rate(B0) >= 0.10`). (We also measure `P_plat_SM` vs. `B0` to distinguish internal state from party-profiling memory.)
- **H2 (Platform-memory `{S, M}` self-capture):**
  In Part 1 `P_plat_SM`, among systems with `phi_peak > 0`, the platform-memory dyad `{S, M}` enters `Core_global` (strict or tied) in at least **30%** of systems and strictly captures `Core_global == {{S, M}}` in at least **15%** of systems—mirroring the `{S1, S2}` coupled-mediator capture observed in Wave 2 O03.
- **H3 (Party-profiling `P_plat_WCM` reduces `{S, M}` self-capture and raises full-core rate vs. `P_plat_SM`):**
  In Part 1 (among `phi_peak > 0` systems), `P_plat_WCM` achieves a **higher** full 4-node core rate (`{W, S, M, C} ∈ Core_global`) than `P_plat_SM` by at least **+10 percentage points**, and a **lower** strict `{S, M}` self-capture rate than `P_plat_SM`.
- **H4 (Platform-side vs. party-side memory asymmetry):**
  Comparing matched local-memory architectures `P_plat_SM` vs. `P_party_WM` in Part 1:
  - **H4a (Peripheral dyad capture > hub dyad capture):** Among `phi_peak > 0` systems, peripheral party-memory dyad capture (`{W, M_W} ∈ Core_global` in `P_party_WM`) exceeds hub platform-memory dyad capture (`{S, M} ∈ Core_global` in `P_plat_SM`) by at least **+10 percentage points**, because `{W, M_W}` has only one external input (`S → W`) whereas `{S, M}` is disrupted by two external inputs (`W, C → S`).
  - **H4b (Hub memory preserves whole-system integration better than peripheral memory):** The whole-system irreducibility rate (`whole_phi_max > 0`) is higher in `P_plat_SM` than in `P_party_WM` by at least **+10 percentage points**.
- **H5 (Shared ledger `P_ledger` maximizes whole-system integration and full-core attainment):**
  In Part 1, `P_ledger` achieves the highest `whole_phi_max > 0` rate of all five `n = 4` architectures—exceeding both `P_plat_SM` and `P_party_WM` by at least **+15 percentage points**—and the highest full 4-node global core rate (`{W, S, L, C} ∈ Core_global`, exceeding both `P_plat_SM` and `P_party_WM` by at least **+15 percentage points**).
- **H6 (Memory dynamics in paired canonical sweep):**
  In Part 2 (`72` paired canonical systems), `PARITY_XOR` memory yields strictly higher mean `whole_phi_max` than `STICKY_OR` latch memory across **all three** placements (`P_plat_SM`, `P_party_WM`, `P_ledger`).

## 4. Controls

- **C1 (Inert memory register):** All `16/16` inert-memory controls (`8` write-only sink `M' = S`, `8` constant `M' = 0`) yield `whole_phi_max == 0.0` (`< 1e-12`) and reproduce the exact `n = 3` baseline `phi_peak` (`max |ΔΦ| < 1e-12`) and `Core_global`.
- **C2 (Party-symmetry invariance):** All `20/20` mirrored `P_party_WM` pairs (`{W, M_W, S, C}` vs. `{W, S, C, M_C}`) match in `whole_phi_max`, `whole_phi_mean`, and `phi_peak` to `< 1e-12`, and their tie-aware `Core_global` sets are exact `W ↔ C` mirrors. (Any symmetry break in PyPhi's raw `maximal_complex()` is logged in the PyPhi upstream audit.)

## 5. Mandatory PyPhi Upstream Issue Audit

During and after execution, all PyPhi warnings, exceptions, tie-breaking anomalies (`maximal_complex()` tie-drops and symmetry breaks, `NullPhiStructure` returns), performance bottlenecks, and API friction encountered in `/workspace/obgs-venv/lib/python3.13/site-packages/pyphi/` will be logged with exact file/line references and minimal reproducers in `FINDINGS.md` and `results/pyphi_audit.json`.
