# Pre-Registered Hypotheses: Asymmetric Observability, Opacity & Legibility vs. Algorithmacy (n = 4)

**Study:** `org_frontier/studies/asymmetric_observability_opacity_n4`  
**Date:** 2026-12-17  
**Branch:** `study/dec17-opacity-legibility-n4`  
**Compute stack:** Exact IIT 4.0 via PyPhi `1.2.1.dev1470+gb78d0e342` (stub `graphillion` disclosed)

---

## 1. Theoretical Question

Roger Hunt's core thesis in the algorithmacy program is that **algorithmacy is not legibility**: making an opaque algorithmic intermediary transparent or explainable does not by itself dissolve triadic cooptation unless affected parties gain actionable causal recourse.

We formalize this claim in a 4-node binary mediated platform system `(U, P, C, T)`:
- `U` (node 0): User
- `P` (node 1): Algorithmic Platform / Intermediary
- `C` (node 2): Counterparty
- `T` (node 3): Transparency / Audit / Explanation Channel

---

## 2. Exact Mathematical Model

Let baseline execution noise be `ε = 0.01`, and define the noisy identity function `f_ε(x) = (1 - ε)·x + ε·(1 - x)` for `x ∈ {0, 1}`.
For every joint state `s = (U_t, P_t, C_t, T_t) ∈ {0, 1}^4`, the state-by-node TPM is conditionally independent across next-step nodes:

1. **Platform `P`:** aggregates `(U_t, C_t)` via rule `g ∈ {AND, ASYM, XOR}`:
   - `AND`: `g(U, C) = U ∧ C` (cooptive conjunctive consensus)
   - `ASYM`: `g(U, C) = U ∧ (¬C)` (asymmetric dominance gate)
   - `XOR`: `g(U, C) = U ⊕ C` (synergistic brokerage)
   - `Pr(P_{t+1} = 1 | U_t, C_t) = f_ε(g(U_t, C_t))`

2. **Transparency / Audit Channel `T`** (legibility `τ ∈ [0, 1]`):
   - `Pr(T_{t+1} = 1 | P_t) = (1 - τ)·0.5 + τ·f_ε(P_t)`
   - `T` mirrors `P`'s state with fidelity `τ` (`τ = 0`: pure noise; `τ = 1`: faithful audit up to `ε`).

3. **User `U` and Counterparty `C`** (platform opacity `ω_U, ω_C ∈ [0, 1]`; actionable recourse `r_U, r_C ∈ [0, 1]`):
   - Direct platform signal to party `i ∈ {U, C}`: `p_direct(P_t; ω_i) = (1 - ω_i)·f_ε(P_t) + ω_i·0.5`
   - Actionable recourse blends the direct signal with the audited channel `T_t`:
     - `Pr(U_{t+1} = 1 | P_t, T_t) = (1 - r_U)·p_direct(P_t; ω_U) + r_U·f_ε(T_t)`
     - `Pr(C_{t+1} = 1 | P_t, T_t) = (1 - r_C)·p_direct(P_t; ω_C) + r_C·f_ε(T_t)`

For every parameter cell and all 16 states `s ∈ {0, 1}^4`, we compute exact IIT-4.0 `Φ_4(S, s)` across all 11 non-trivial subsets `S ⊆ {U, P, C, T}` with `|S| ≥ 2` (6 dyads, 4 triads, 1 full 4-node system) and record the exact tie-preserving state-maximal complex set `top_ties(s) = argmax_{S, Φ_4(S,s) > 0} Φ_4(S, s)` (within tolerance `1e-9`).

---

## 3. Experimental Design (150 Unique Cells)

- **Sweep A — Read-only legibility (`r_U = r_C = 0`, 36 cells):**
  - 3 rules × 2 opacity profiles (symmetric `ω_U = ω_C = 0.25`; asymmetric `ω_U = 0.50, ω_C = 0.0`) × 5 legibility levels `τ ∈ {0.0, 0.25, 0.50, 0.75, 1.0}` (30 cells)
  - Plus zero-opacity baseline `ω_U = ω_C = 0.0` at `τ ∈ {0.0, 1.0}` across 3 rules (6 cells)
- **Sweep B — Bilateral recourse phase boundary (`r_U = r_C = r`, 60 new cells):**
  - 3 rules × 3 symmetric opacity levels `ω ∈ {0.0, 0.25, 0.50}` × `r ∈ {0.0, 0.2, 0.4, 0.6, 0.8, 1.0}` at `τ = 1.0` (45 new cells beyond Sweep A)
  - Partial legibility `τ = 0.5` at `ω = 0.25` × 3 rules × `r ∈ {0.2, 0.4, 0.6, 0.8, 1.0}` (15 cells)
- **Sweep C — Unilateral recourse & asymmetric opacity (36 cells):**
  - 3 rules × 2 opacity profiles (`sym: 0.25, 0.25`; `asym: 0.50, 0.0`) × 2 directions (`U_only`, `C_only`) × `r ∈ {0.4, 0.7, 1.0}` at `τ = 1.0`
- **Controls (18 new cells):**
  - **C1 (Zero-fidelity `T`):** `τ = 0.0`, `ω = 0.25`, bilateral `r ∈ {0.5, 1.0}`, 3 rules (6 cells)
  - **C2 (Decoupled `P`):** `ω_U = ω_C = 1.0`, `r = 0.0`, `τ ∈ {0.0, 1.0}`, 3 rules (6 cells)
  - **C3 (Mirror symmetry):** Exact `U ↔ C` state-swap verification on symmetric rules (`AND`, `XOR`) under symmetric `(ω, r)` (checked across all symmetric cells)
  - **C4 (PyPhi weak-edge audit probe):** `r_U = r_C ∈ {0.0, 1e-6, 1e-3, 1e-2}` at `ω = 0.0, τ = 1.0` for `AND` and `XOR` (6 new cells beyond Sweep A)

---

## 4. Falsifiable Quantitative Hypotheses

- **H1 (Read-Only Legibility Invariance):** Under read-only legibility (`r_U = r_C = 0`), varying `τ ∈ {0.0, 0.25, 0.50, 0.75, 1.0}` leaves `Φ_4(U, P, C, s)` and `top_ties(s)` strictly invariant (`max |Φ_4(U,P,C; τ) - Φ_4(U,P,C; 0)| ≤ 1e-9` across all 36 Sweep-A cells and all 16 states), and `T` enters `0/36` cells with `Φ_4 > 0`.
  - *Falsification:* Refuted if `T`'s passive observation of `P` alters `Φ_4(U, P, C, s)` by `> 1e-9` (e.g., via IIT-4.0 background conditioning on `T_t` in `cause_tpm`) or if any `T`-containing subset achieves `Φ_4 > 0`.

- **H2 (Zero-Fidelity Recourse Collapse):** Under Control C1 (`τ = 0.0`, bilateral `r ∈ {0.5, 1.0}`), `Φ_4(S, s) ≤ 0` for every subset `S ∋ T` in `6/6` cells, and `max_s Φ_4(U, P, C, s)` strictly decreases relative to `r = 0` in `6/6` cells.

- **H3 (Bilateral Actionable Recourse Phase Boundary):** At `τ = 1.0` across all `9/9` `(rule, ω)` series (`ω ∈ {0.0, 0.25, 0.50}`), `max_s Φ_4(U, P, C, s)` declines monotonically to `0.0` at `r = 1.0`, and at least one audited subset `S ∋ T` enters `top_ties` at or before `r = 0.8` in `9/9` series.

- **H4 (Full 4-Node Audited Governance Dominance):** At full bilateral recourse (`r = 1.0, τ = 1.0, ω = 0.0`), the full 4-node complex `{U, P, C, T}` is the unique maximal complex (strictly beating all proper subsets) on `≥ 50%` of positive-`Φ` states across the 3 rules.

- **H5 (Unilateral Recourse Asymmetry & Triad Dissolution):** Under asymmetric opacity (`ω_U = 0.50, ω_C = 0.0, τ = 1.0`), unilateral recourse for the already-legible counterparty (`r_C = 0.7, r_U = 0`) excludes `U` from `top_ties` on strictly more states than unilateral recourse for the opaque user (`r_U = 0.7, r_C = 0`) across `3/3` rules; and at unilateral `r = 1.0`, `max_s Φ_4(U, P, C, s) = 0.0` in `12/12` cells while `max_s top_phi(s) > 0` in `12/12` cells.

- **H6 (Opacity Lowers the Recourse Threshold):** Across `3/3` rule families at `τ = 1.0`, increasing platform opacity from `ω = 0.0` to `ω = 0.50` lowers (or never raises, with strict decrease on `≥ 2/3` rules) the critical bilateral recourse threshold `r*` at which a `T`-containing subset first enters `top_ties`.

---

## 5. Mandatory PyPhi Upstream Issue Audit Plan

We will systematically audit PyPhi `1.2.1.dev1470+gb78d0e342` on read-only observer nodes (`T` with `P → T` and zero outgoing edges vs weak `ε` outgoing edges in C4), inspecting:
1. `connectivity.is_strong()` behavior on `r = 0` vs `r ∈ {1e-6, 1e-3, 1e-2}`
2. `Subsystem` construction & background conditioning on `T_t` in `cause_tpm` vs `effect_tpm`
3. `sia()` precision/discontinuity, negative-`Φ` events, mirror-symmetry breaks (C3), and `maximal_complex()` silent tie-dropping
4. Structured output saved to `results/pyphi_audit.json` with exact file/line references and minimal reproducers.
