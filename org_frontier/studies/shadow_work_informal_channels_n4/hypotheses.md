# Hypotheses — Formal vs. Informal Channels: Shadow Work & Backchannel Coordination (n = 4)

**Study slug:** `shadow_work_informal_channels_n4`  
**Date pre-registered:** 2026-12-18 (Commit 1, prior to running any experiments)  
**Model:** 4-node discrete-time stochastic Boolean organization `(W1, W2, P, B)` = `(Worker1, Worker2, Formal Platform, Informal Backchannel)`, evaluated with exact IIT 4.0 (`pyphi` pinned at `b78d0e342`, `PRECISION = 13`, stub `graphillion` disclosed) across all 16 states and all 11 non-trivial subsets (`|S| >= 2`).

---

## 1. System Specification

Each cell defines a conditionally independent 16 × 4 state-by-node TPM (little-endian PyPhi convention) with baseline transition noise `ε = 0.05` applied via `p_noisy = (1 - 2ε) · p_raw + ε ∈ [0.05, 0.95]` so all 16 states are strictly reachable:

- **Workers (`W1`, `W2`):** Both workers rely on formal platform `P` with weight `(1 - β)` and informal backchannel `B` with weight `β ∈ [0, 1]`:
  ```
  p_raw(W_i' = 1 | w1, w2, p, b) = (1 - β) · p + β · b    (i ∈ {1, 2})
  ```
  At `β = 0`, workers rely 100% on `P` (`B` has no outgoing edges). At `β = 1`, workers rely 100% on `B` (`P` has no outgoing edges in Modes 1–2).
- **Channels (`P`, `B`) in Mode 1 (`Aligned_Backup`, 41 cells):**
  `f_P = f_B ∈ {AND, OR, XOR}` applied to `(W1, W2)`, swept over `β ∈ {0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0}` (plus fine points `{0.35, 0.45, 0.55, 0.65}` on `AND` and `XOR`). At `β = 0.5`, the system lies on an exact `P <-> B` channel-swap symmetry plane.
- **Channels (`P`, `B`) in Mode 2 (`Override_Workaround`, 45 cells):**
  Complementary rule pairs `(f_P, f_B) ∈ {(AND, XOR), (AND, OR), (OR, XOR)}` applied to `(W1, W2)`, swept over `β ∈ {0.0, 0.1, ..., 1.0}` (plus fine points `{0.25, 0.35, 0.45, 0.55, 0.65, 0.75}` on `AND_vs_XOR` and `AND_vs_OR`).
- **Channels (`P`, `B`) in Mode 3 (`Formal_Enforcement`, 72 cells):**
  On two base pairs (`Aligned_AND`: `P=AND, B=AND` and `Workaround_AND_XOR`: `P=AND, B=XOR`), at `β ∈ {0.3, 0.5, 0.8}`, sweep enforcement coupling `μ ∈ {0.25, 0.50, 0.75, 1.0}` (with `μ = 0.0` shared from Modes 1–2) across three enforcement sub-regimes:
  1. `OneWay` (pure surveillance, `B -> P` only): `p_raw(P' = 1) = (1 - μ) · f_P(w1, w2) + μ · b`, `p_raw(B' = 1) = f_B(w1, w2)`.
  2. `TwoWay_Inhibit` (surveillance + crackdown, `B <-> P`): `p_raw(P' = 1) = (1 - μ) · f_P(w1, w2) + μ · b`, `p_raw(B' = 1) = (1 - μ) · f_B(w1, w2) + μ · (1 - p)`.
  3. `TwoWay_Align` (surveillance + co-optation, `B <-> P`): `p_raw(P' = 1) = (1 - μ) · f_P(w1, w2) + μ · b`, `p_raw(B' = 1) = (1 - μ) · f_B(w1, w2) + μ · p`.

Total primary grid: **158 cells × 16 states × 11 subsets = 27,808 exact IIT-4.0 `sia` evaluations**, plus targeted PyPhi upstream audit probes (deterministic `ε = 0` boundary checks, `PRECISION = 6` vs `13` checks, and `maximal_complex()` vs exact tie-set comparisons).

---

## 2. Explicit Controls (C1–C4)

- **C1 (`β = 0` Formal-Only Boundary):** Across all 6 rule pairs in Modes 1–2 at `β = 0` (96 states), `Φ_4(W1, W2, P, B) == 0` on 96/96 states, `B` enters 0/96 positive-`Φ` maximal complexes, and `max_s Φ_4(W1, W2, P) > 0` in 6/6 pairs.
- **C2 (`β = 1` Shadow-Only Boundary):** Across all 6 rule pairs in Modes 1–2 at `β = 1` (96 states), `Φ_4(W1, W2, P, B) == 0` on 96/96 states, `P` enters 0/96 positive-`Φ` maximal complexes, and `max_s Φ_4(W1, W2, B) > 0` in 6/6 pairs.
- **C3 (Exact `W1 <-> W2` Worker-Swap Symmetry):** Across all 158 cells and all 16 states, swapping `W1 <-> W2` preserves positive `Φ_4 > 0` to `< 1e-12` for all symmetric subsets (`{W1,W2,P,B}`, `{W1,W2,P}`, `{W1,W2,B}`, `{W1,W2}`) and swaps `{W1,P} <-> {W2,P}` and `{W1,B} <-> {W2,B}` to `< 1e-12`.
- **C4 (Exact `P <-> B` Channel-Swap Symmetry at `β = 0.5`):** On the `Aligned_Backup` `β = 0.5` symmetry plane (`AND`, `OR`, `XOR`, 48 states), `|Φ_4(W1,W2,P) - Φ_4(W1,W2,B)| < 1e-12` on every positive-`Φ` state, and `Φ_4(W1,W2,P,B)` is invariant under `(w1,w2,p,b) <-> (w1,w2,b,p)` to `< 1e-12` on every positive-`Φ` state.

---

## 3. Falsifiable Hypotheses (H1–H6)

- **H1 (Formal-to-Shadow Migration & Exact `β* = 0.5` Crossover in `Aligned_Backup`):**  
  In `Aligned_Backup` (`AND`, `OR`, `XOR`), `mean_pos_phi(W1W2P) > mean_pos_phi(W1W2B)` for all `β < 0.5`, ties at `β = 0.5`, and reverses for all `β > 0.5`; furthermore, `{W1, W2, P}` is the unique maximal complex on `>= 80%` of positive-`Φ` states at `β <= 0.3` and `{W1, W2, B}` is the unique maximal complex on `>= 80%` of positive-`Φ` states at `β >= 0.7` across all 3 rules.

- **H2 (Redundant Backup Splits Integration at `β = 0.5`):**  
  Under `Aligned_Backup` at `β = 0.5`, the 4-node dual-channel hybrid `{W1, W2, P, B}` is the unique maximal complex on `< 25%` of positive-`Φ` states in all 3 rules (`AND`, `OR`, `XOR`).

- **H3 (`Override_Workaround` Forges a Dual-Channel 4-Node Hybrid at `β = 0.5`):**  
  At `β = 0.5`, at least one `Override_Workaround` pair (`AND_vs_XOR` or `AND_vs_OR`) achieves strictly higher `max_s Φ_4(W1, W2, P, B)` than `Aligned_Backup (AND)` AND has `{W1, W2, P, B}` as the unique maximal complex on `>= 25%` of positive-`Φ` states.

- **H4 (Parity Workaround Lowers the Critical Shadow-Takeover Threshold `β*`):**  
  In `Override_Workaround (AND_vs_XOR)`, the critical bandwidth `β*` — defined as the lowest tested `β` where `mean_pos_phi(W1W2B) > mean_pos_phi(W1W2P)` — is strictly below `0.50` (`β* <= 0.45`).

- **H5 (Two-Way Formal Enforcement Triggers a `{P, B}` Governance-Only Dyad):**  
  Under `Formal_Enforcement`, at least one two-way enforcement regime (`TwoWay_Inhibit` or `TwoWay_Align`) causes the worker-excluding `{P, B}` governance dyad to become the unique maximal complex on `>= 50%` of positive-`Φ` states at `μ >= 0.75` (pooled across `β ∈ {0.3, 0.5, 0.8}` and both base pairs), whereas `OneWay` surveillance produces `0%` `{P, B}` capture across all `μ` and `β`.

- **H6 (PyPhi 4.0 Upstream Stress on the `β = 0.5` Symmetry Plane & Full Grid):**  
  Auditing PyPhi 4.0 (`b78d0e342`) across the 158-cell sweep uncovers at least three reproducible upstream defects: (i) silent tie-dropping in `maximal_complex()` on `100%` of tied `β = 0.5` `Aligned_Backup` states where `{W1,W2,P}` and `{W1,W2,B}` tie for top `Φ_4`, (ii) negative `sia.phi` values (`< -1e-12`) on `>= 50%` of cells that break `W1 <-> W2` or `P <-> B` permutation invariance on `Φ <= 0`, and (iii) `system_state` tie multiplicity (`>= 2` tied cause/effect states) on `>= 10%` of evaluated states.
