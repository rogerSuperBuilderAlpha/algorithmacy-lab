# adversarial_gaming_goodhart_n4 — Pre-Registered Hypotheses

**Study:** Goodhart's Law & Metric Gaming in Algorithmic Coordination (`n = 4`)  
**Branch:** `study/dec17-goodhart-gaming-n4`  
**Instrument:** Exact IIT 4.0, PyPhi `1.2.1.dev1470+gb78d0e342` (pin `b78d0e342`), `/workspace/obgs-venv/bin/python`, `--jobs 2`.  
**Pre-registration date:** 2026-12-17 (committed prior to running any experiments).

---

## 1. System Definition

We model a 4-node organizational coordination system with binary nodes `(W, M, P, O)` at indices `(0, 1, 2, 3)`:

- **`W` (Worker, index 0):** chooses effort/action in response to platform incentives `P`.
- **`M` (Metric / Proxy, index 1):** measures true outcome `O` when un-gamed (`g = 0`), and is directly gamed by `W` as gaming intensity `g ∈ [0, 1]` increases.
- **`P` (Platform Optimizer, index 2):** sets incentives from `M` and (under principal oversight `γ ∈ [0, 1]`) from `O`, scaled by optimizer gain `κ ∈ [0, 1]`.
- **`O` (Outcome / Principal, index 3):** true organizational outcome, coupled to `W` at `g = 0` and degraded or inverted as `g → 1`.

All transitions are conditionally independent given `x_t = (w, m, p, o) ∈ {0, 1}^4`, with baseline execution noise `ε = 0.02` in the main grid (ensuring all 16 states are strictly reachable) and `ε ∈ {0.0, 1e-6}` in the boundary audit slice.

### Three Mechanism Families

1. **`F1_copy_cycle` (Decoupling Goodhart — Linear Mixture):**
   - `P(W' = 1) = (1 - ε) * p + ε * 0.5`
   - `P(O' = 1) = (1 - ε) * [(1 - g) * w + g * 0.5] + ε * 0.5`
   - `P(M' = 1) = (1 - ε) * [(1 - g) * o + g * w] + ε * 0.5`
   - `P(P' = 1) = (1 - ε) * [κ * ((1 - γ) * m + γ * o) + (1 - κ) * 0.5] + ε * 0.5`

2. **`F2_inverted_gaming` (Antagonistic / Inverted Goodhart — Campbell's Law Tradeoff):**
   - `W', M', P'` identical to `F1_copy_cycle`.
   - `P(O' = 1) = (1 - ε) * [(1 - g) * w + g * (1 - w)] + ε * 0.5`
   - At `g = 0`, `O` aligns with `W`; at `g = 0.5`, `O` is completely decoupled (`0.5`); at `g = 1.0`, gaming actively inverts `O` (`O' = NOT W`), keeping `W → O` causally active while `O → M` is severed.

3. **`F3_synergy_gate` (Synergistic Principal Evaluation & Logistic Optimizer):**
   - `P(W' = 1) = (1 - ε) * p + ε * 0.5`
   - `P(O' = 1) = (1 - ε) * [(1 - g) * (w AND p) + g * 0.5] + ε * 0.5`
   - `P(M' = 1) = (1 - ε) * [(1 - g) * o + g * w] + ε * 0.5`
   - `P(P' = 1) = σ(6 * κ * [((1 - γ) * m + γ * o) - 0.5])`, where `σ(z) = 1 / (1 + exp(-z))` (note: at `κ = 0`, `P(P' = 1) = 0.5` exactly).

---

## 2. Experimental Grid (192 Unique Parameter Cells)

For every cell, we compute exact IIT-4.0 `sia.phi` on the full 4-node system `WMPO` **and** all 10 proper subsets with `|S| ≥ 2` (11 subsets total) across all 16 states (`33,792` exact subset evaluations). For each state `s`, we define:
- `whole_phi(s) = max(0, Φ_4(WMPO, s))` (while also logging raw signed `sia.phi` for the PyPhi audit),
- `top_phi(s) = max_{|S| ≥ 2} Φ_4(S, s)`,
- `top_ties(s) = {S : |S| ≥ 2, Φ_4(S, s) > 1e-9, |Φ_4(S, s) - top_phi(s)| ≤ 1e-9}` (explicitly preserving ties that PyPhi's `maximal_complex()` drops).

1. **`S1_main_grid` (150 cells):** `3 families × g ∈ {0.0, 0.25, 0.50, 0.75, 1.0} × κ ∈ {0.5, 1.0} × γ ∈ {0.0, 0.25, 0.50, 0.75, 1.0}` at `ε = 0.02`.
2. **`S2_oversight_fine` (+18 new cells):** `3 families × g = 0.75 × κ = 1.0 × γ ∈ {0.1, 0.2, 0.3, 0.4, 0.6, 0.8, 0.9}` (Wait: 7 new values -> 21 new cells; combined with `γ ∈ {0.0, 0.25, 0.50, 0.75, 1.0}` gives a 12-point fine grid on `[0, 1]`).
3. **`S3_controls` (+24 new cells):**
   - **C1 (Deterministic Aligned Benchmark, 3 cells):** `3 families × (g = 0.0, κ = 1.0, γ = 0.0, ε = 0.0)`.
   - **C2 (Passive Optimizer Null Control, 9 cells):** `3 families × g ∈ {0.0, 0.5, 1.0} × κ = 0.0 × γ = 0.0 × ε = 0.02`.
   - **C3 (Near-Decoupled PyPhi Boundary Audit, 12 cells):** `{F1_copy_cycle, F2_inverted_gaming} × g ∈ {0.0, 0.999999, 1.0} × κ = 1.0 × γ ∈ {0.0, 0.5} × ε = 1e-6`.

Total unique cells: `150 + 21 + 3 + 9 + 12 = 195` cells.

---

## 3. Pre-Registered Quantitative Hypotheses

- **H1 (Goodhart Severance & "Integrated Mirage"):**  
  In both `F1_copy_cycle` and `F3_synergy_gate` at `γ = 0.0, κ = 1.0, ε = 0.02`:
  1. Moving `g: 0.0 → 1.0` collapses `max_s Φ_4(WMPO, s)` from `> 0.0` at `g = 0.0` to `0.0` at `g = 1.0`.
  2. Simultaneously, the pathological 3-node gaming triad `WMP` inflates from `max_s Φ_4(WMP, s) = 0.0` at `g = 0.0` to `> 0.50` bits at `g = 1.0`, capturing **100%** of positive-`Φ` states in `top_ties` at `g = 1.0` (0% inclusion of `O`).
  3. At `g = 1.0`, `max_s Φ_4(WMP, s)` is **strictly greater** than the aligned baseline `max_s Φ_4(WMPO, s)` at `g = 0.0` in both `F1_copy_cycle` and `F3_synergy_gate`.

- **H2 (Optimizer Gain Amplifies the Mirage):**  
  At `g = 1.0, γ = 0.0, ε = 0.02`, raising optimizer gain from `κ = 0.5` to `κ = 1.0` strictly increases `max_s Φ_4(WMP, s)` by at least **+0.50 bits** and by at least **2.0×** in all 3 families (`F1, F2, F3`).

- **H3 (Principal Oversight Re-Anchoring Threshold `γ* ≤ 0.50` at `g = 0.75`):**  
  On the fine `γ` sweep at `g = 0.75, κ = 1.0, ε = 0.02`, increasing principal oversight `γ` crosses a finite threshold `γ* ∈ (0.0, 0.50]` in at least **2 of 3** families where subsets containing `O` enter `top_ties` on `≥ 50%` of positive-`Φ` states.

- **H4 (Decoupling vs Antagonistic Goodhart Split at `g = 1.0`):**  
  At complete gaming `g = 1.0, κ = 1.0, ε = 0.02`:
  1. In Decoupling Goodhart (`F1_copy_cycle` and `F3_synergy_gate`), **no** level of oversight `γ ∈ [0, 1]` can re-anchor `O`: `O` appears in `top_ties` on **0.0%** of states and `max_s Φ_4(WMPO) = 0.0` across all `γ`.
  2. In Antagonistic Goodhart (`F2_inverted_gaming`), full oversight `γ = 1.0` **succeeds** in re-anchoring `O`: `WPO` dominates `top_ties` on `≥ 50%` of positive-`Φ` states with `max_s Φ_4(WPO) > 0.50` bits.

- **H5 (Full Oversight `γ = 1.0` Severs Metric `M` Even at `g = 0.0`):**  
  At `g = 0.0, κ = 1.0, γ = 1.0, ε = 0.02`, ignoring `M` completely turns `M` into a causal sink: `max_s Φ_4(WMPO) = 0.0` and `WPO` is the unique maximal complex on **100%** of positive-`Φ` states across all 3 families (`F1, F2, F3`).

- **H6 (PyPhi Negative-`Φ` Prevalence & Near-Decoupled Boundary Instability):**  
  1. Across the 150-cell `S1_main_grid` (`ε = 0.02`), PyPhi 4.0 returns raw `sia.phi < -1e-9` on at least **25%** of cells (`≥ 38 / 150`).
  2. Across the `S3` boundary audit (`ε = 1e-6, g = 0.999999` and `ε = 0.0`), PyPhi exhibits at least one verifiable upstream issue (e.g., `StateUnreachableError` mismatch, `PRECISION`-sensitive cut jump, or `0 ↔ 1` bit-flip symmetry violation on `F1_copy_cycle`).

---

## 4. Explicit Controls

- **C1 (Aligned Benchmark):** At `g = 0.0, κ = 1.0, γ = 0.0`, `max_s Φ_4(WMPO) > 0` in all 3 families at both `ε = 0.02` and `ε = 0.0`.
- **C2 (Passive Optimizer Null Control, `κ = 0.0`):** Across all 9 `κ = 0.0` cells, `max_s Φ_4(WMPO) = 0.0` and `max_s Φ_4(WMP) = 0.0` in **9 / 9** cells (0% false positives).
- **C3 (Exact `0 ↔ 1` Bit-Flip Symmetry Check on `F1_copy_cycle`):** Because `F1_copy_cycle` is exactly symmetric under `x ↦ 1 - x` for every `(g, κ, γ)`, true IIT-4.0 `Φ_4(S, s)` must equal `Φ_4(S, 1 - s)` for all subsets `S` and states `s`. We verify this across all 50 `F1_copy_cycle` cells in `S1` and log any PyPhi symmetry violations (expected only on negative-`Φ` or tie-breaking states) in `results/pyphi_audit.json`.
