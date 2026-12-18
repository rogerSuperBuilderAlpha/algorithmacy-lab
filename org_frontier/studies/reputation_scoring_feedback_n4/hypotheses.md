# Hypotheses: Algorithmic Reputation & Rating-System Lock-In (n = 4)

**Study slug:** `reputation_scoring_feedback_n4`  
**Date:** 2026-12-17  
**Branch:** `study/dec17-reputation-lockin-n4` (off `contrib` at `c3601bb7b`)  
**Engine:** Exact IIT 4.0 via PyPhi (`b78d0e342`, `pyphi.config.PRECISION = 13`, stub `graphillion` disclosed)

---

## 1. System Definition

We model a 4-node two-sided reputation-mediated platform with binary nodes
`x = (W, C, P, R) ∈ {0, 1}^4`:
- `W` (node 0): **Worker** (active / high-effort vs. inactive / low-effort)
- `C` (node 1): **Customer** (active / positive-rating vs. inactive / negative-rating)
- `P` (node 2): **Platform Matcher** (matches / grants access vs. throttles / withholds)
- `R` (node 3): **Reputation Score** (high standing vs. low standing)

Let `noisy(b, ε) = (1 - ε) b + ε (1 - b)` for `b ∈ {0, 1}`, with baseline execution noise `ε = 0.05` on `W, C, P` in the main sweep (ensuring all 16 states are strictly reachable when `λ < 1`).

Two continuous parameters govern the reputation feedback loop:
- **Reputation persistence / memory `λ ∈ [0, 1)`**:
  `P(R_{t+1} = 1 | x_t) = λ · R_t + (1 - λ) · f_R(x_t)`
  At `λ = 0`, reputation is memoryless; as `λ → 1`, reputation becomes sticky/slowly-forgetting with off-diagonal transition probabilities `1 - λ ∈ {1e-2, 1e-3, 1e-4}`.
- **Rating-gating weight `w_R ∈ [0, 1]`**:
  `P(P_{t+1} = 1 | x_t) = w_R · noisy(R_t, ε) + (1 - w_R) · noisy(W_t ∧ C_t, ε)`
  At `w_R = 0`, `P` responds purely to current `(W, C)` signals; at `w_R = 1`, `P` gates purely on `R`.

### Three Asymmetric Rating Architectures

1. **`one_sided` (Customer rates Worker; Platform gates Worker on Reputation):**
   - `P(W' = 1 | x) = w_R · noisy(P ∧ R, ε) + (1 - w_R) · noisy(P, ε)`
   - `P(C' = 1 | x) = noisy(P, ε)`
   - `P(P' = 1 | x) = w_R · noisy(R, ε) + (1 - w_R) · noisy(W ∧ C, ε)`
   - `P(R' = 1 | x) = λ · R + (1 - λ) · (W ∧ C)`

2. **`mutual` (Mutual two-sided rating; Platform gates both Worker and Customer on Reputation):**
   - `P(W' = 1 | x) = w_R · noisy(P ∧ R, ε) + (1 - w_R) · noisy(P, ε)`
   - `P(C' = 1 | x) = w_R · noisy(P ∧ R, ε) + (1 - w_R) · noisy(P, ε)`
   - `P(P' = 1 | x) = w_R · noisy(R, ε) + (1 - w_R) · noisy(W ∧ C, ε)`
   - `P(R' = 1 | x) = λ · R + (1 - λ) · (W ∧ C)`
   *(Exact `W ↔ C` permutation symmetry; unconfounded structural contrast against `one_sided`.)*

3. **`platform_curated` (Algorithmic shadow-scoring: Platform directly shapes Reputation alongside Customer):**
   - `P(W' = 1 | x) = w_R · noisy(P ∧ R, ε) + (1 - w_R) · noisy(P, ε)`
   - `P(C' = 1 | x) = noisy(P, ε)`
   - `P(P' = 1 | x) = w_R · noisy(R, ε) + (1 - w_R) · noisy(W ∧ C, ε)`
   - `P(R' = 1 | x) = λ · R + (1 - λ) · [0.5 · (W ∧ C) + 0.5 · (P ∧ W)]`
   *(`WCPR` remains strongly connected for all `λ < 1`, so any exclusion of `C` is a genuine IIT-4.0 integration lock-in rather than a disconnected-sink artifact.)*

### Experimental Grid & Observables

- **Main sweep:** 3 architectures × 8 persistence levels `λ ∈ {0.0, 0.25, 0.50, 0.75, 0.90, 0.99, 0.999, 0.9999}` × 5 gating weights `w_R ∈ {0.0, 0.25, 0.50, 0.75, 1.0}` = **120 cells** (`ε = 0.05`).
- For every cell and every state `s ∈ {0, 1}^4` (16 states), compute exact IIT-4.0 `Φ_4` via `pyphi.new_big_phi.sia` on all **11 non-trivial subsets** (`|S| ≥ 2`: 6 pairs, 4 triads, 1 full 4-node system), tracking:
  - `whole_phi`: `Φ_4(WCPR)`
  - `top_phi`: `max_{|S| ≥ 2} Φ_4(S)`
  - `top_ties`: all subsets achieving `top_phi` within `1e-9` (tie-aware complex set; never relying on silent tie-dropping in `maximal_complex()`)
  - Per-subset state-max and state-mean `Φ_4(S)`, especially `WCPR`, `WPR`, `CPR`, `WCP`, `PR`.

---

## 2. Explicit Controls

- **C1 (Ungated baseline, `w_R = 0.0`):** When `w_R = 0`, `R` has zero outgoing edges. Every subset `S ∋ R` (`|S| ≥ 2`) must satisfy `Φ_4(S) ≤ 0` (exact zero irreducibility) across all 3 architectures and all 8 `λ` values (24 cells, 384 states).
- **C2 (Decoupled-`R` control):** `P(R' = 1 | x) = λ · R + (1 - λ) · 0.5` (autonomous `R` with no incoming edges from `W, C, P`), tested at `w_R = 0.75`, `λ ∈ {0.0, 0.50, 0.99}` across all 3 architectures (9 cells). Every subset `S ∋ R` (`|S| ≥ 2`) must satisfy `Φ_4(S) ≤ 0`.
- **C3 (Memoryless baseline, `λ = 0.0`):** Included directly in the main sweep (15 cells) as the zero-persistence reference.
- **C4 (Frozen-reputation limit, `λ = 1.0`):** `P(R' = 1 | x) = R` (exact identity), tested at `w_R ∈ {0.50, 1.0}` across all 3 architectures (6 cells). Every subset `S ∋ R` (`|S| ≥ 2`) must satisfy `Φ_4(S) ≤ 0`.
- **C5 (Exact `W ↔ C` symmetry in `mutual`):** For every `mutual` cell and mirror state pair `(w, c, p, r) ↔ (c, w, p, r)`, all positive `Φ_4 > 0` subset scores must match within `1e-9`. Any discrepancy on `Φ_4 ≤ 0` is logged as a PyPhi upstream symmetry-breaking event.
- **C6 (Deterministic endpoint / unreachable-state slice, `ε = 0.0`):** 3 architectures × `λ ∈ {0.0, 0.50, 0.99}` × `w_R ∈ {0.50, 1.0}` = 18 cells to audit PyPhi's handling of unreachable states, `StateUnreachableError`, and `maximal_complex()`.

---

## 3. Pre-Registered Quantitative Hypotheses

- **H1 (One-sided reputation lock-in excludes Customer `C`):**  
  In `one_sided` across the 6 high-gating, moderate-to-high-persistence cells (`w_R ∈ {0.75, 1.0}`, `λ ∈ {0.50, 0.75, 0.90}`), the `C`-excluding subsystems (`WPR` or `PR`) achieve strictly higher state-max `Φ_4` than full `WCPR` in **at least 5/6 cells**, and `C` is excluded from `top_ties` (every winning subset in `top_ties` is a subset of `{W, P, R}`) in **at least 50% of positive-`Φ` states** across those 6 cells.

- **H2 (Mutual two-sided rating preserves `C` and resists `{W, P, R}` lock-in):**  
  Across the same 6 high-gating, moderate-to-high-persistence cells (`w_R ∈ {0.75, 1.0}`, `λ ∈ {0.50, 0.75, 0.90}`), `mutual` achieves strictly higher state-mean `max(0, Φ_4(WCPR))` than `one_sided` in **at least 5/6 cells**, produces **0% unique `WPR` states** (by `W ↔ C` symmetry), and achieves a strictly higher fraction of positive-`Φ` states where `WCPR ∈ top_ties` than `one_sided`.

- **H3 (Platform-curated shadow scoring amplifies `C`-excluding lock-in):**  
  Across the 8 high-gating cells (`w_R ∈ {0.75, 1.0}`, `λ ∈ {0.25, 0.50, 0.75, 0.90}`), `platform_curated` achieves strictly higher peak `C`-excluding integration (`max_s max(Φ_4(WPR), Φ_4(PR))`) than `one_sided` in **at least 6/8 cells**, and reaches `C`-exclusion (`max_s max(Φ(WPR), Φ(PR)) > max_s Φ(WCPR)`) at an equal or lower `w_R` threshold than `one_sided`.

- **H4 (Near-identity freeze and linear `1 - λ` decay as `λ → 1`):**  
  At fixed `w_R ∈ {0.50, 0.75, 1.0}` across all 3 architectures (9 series), state-max `Φ_4(WCPR)` and `Φ_4(WPR)` both decay below **`0.05` bits by `λ = 0.999`** and below **`0.005` bits by `λ = 0.9999`** (converging to `0` at `λ = 1.0`), with Spearman rank correlation `ρ(1 - λ, max_s max(0, Φ_4(WCPR))) ≥ 0.95` across the near-identity tail `λ ∈ {0.90, 0.99, 0.999, 0.9999}` for every series that is positive at `λ = 0.90`.

- **H5 (Non-monotone gating `w_R`: activation at intermediate `w_R`, collapse of `WCPR` at `w_R = 1.0`):**  
  At `λ = 0.50`, increasing `w_R` from `0.0` to `0.50` activates `R`-bearing integration (`max_s Φ_4(WCPR) > 0` in **at least 2/3 architectures**), whereas pushing `w_R` from `0.50` to `1.0` reduces `max_s Φ_4(WCPR)` by **at least 30%** in both `one_sided` and `platform_curated` as direct `(W, C) → P` responsiveness is severed.

- **H6 (PyPhi near-identity numerical / algorithmic audit):**  
  On the near-identity tail (`λ ∈ {0.99, 0.999, 0.9999}`, off-diagonal `1 - λ ∈ {1e-2, 1e-3, 1e-4}`) and deterministic endpoint slice (`ε = 0.0`), exact IIT-4.0 evaluation in PyPhi `b78d0e342` will trigger at least two distinct upstream-reportable pathologies among: (a) `PRECISION`-sensitive `sia.phi` / MIP jumps across `PRECISION ∈ {6, 9, 13}`, (b) negative-`Φ` `W ↔ C` symmetry breaks in `mutual`, (c) silent tie-dropping in `maximal_complex()` or tied `system_state` spreads, or (d) `StateUnreachableError` / `VALIDATE_SUBSYSTEM_STATES` issues on `ε = 0.0`.
