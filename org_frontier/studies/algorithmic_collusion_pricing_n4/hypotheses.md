# Pre-Registered Hypotheses: Algorithmic Price Collusion & Tacit Coordination (n = 4)

- **Study:** `algorithmic_collusion_pricing_n4`
- **Date:** 2026-12-18
- **Branch:** `study/dec18-algo-collusion-n4`
- **Engine:** Exact IIT 4.0 via PyPhi 4.0 (commit `b78d0e342`, `PRECISION = 13`, stub `graphillion`)

## Research Question

When competing firms delegate pricing to a shared third-party algorithm (a RealPage-style pricing hub), does the resulting `{F1, F2, A}` triad form a strictly tighter, consumer-excluding integrated complex (`Φ_4`) than bilateral tit-for-tat duopoly, asymmetric adoption, or two independent proprietary pricing algorithms `(F1, A1, A2, F2)`—and what level of consumer demand elasticity `e*` is required to break the `{F1, F2, A}` cartel complex and pull Consumer `D` back into the maximal complex?

## Model Specification

### 1. Primary 4-Node Market `(F1, F2, A, D)`
Binary nodes (little-endian PyPhi state indexing `idx = F1 + 2*F2 + 4*A + 8*D`):
- **Node 0 (`F1`):** Firm 1 price (`0` = competitive/low, `1` = supracompetitive/high)
- **Node 1 (`F2`):** Firm 2 price (`0` = competitive/low, `1` = supracompetitive/high)
- **Node 2 (`A`):** Shared Pricing Algorithm / Hub recommendation (`0` = low, `1` = high)
- **Node 3 (`D`):** Consumer Demand (`0` = boycott/weak demand, `1` = strong demand)

Let execution floor noise on `(F1, F2, A)` be `η_0 = 0.02`, demand shock noise on `D` be `ε ∈ {0.02, 0.05, 0.15, 0.30}` (baseline `ε = 0.05`), adoption compliance be `c ∈ [0, 1]`, and consumer demand elasticity / pushback be `e ∈ [0, 1]`. For each node `i`, the conditionally independent transition probability is `P(X'_i = 1 | s) = η_i + (1 - 2 η_i) g_i(s)` where `η_i = η_0` for `i ∈ {0, 1, 2}` and `η_3 = ε`.

**Consumer Demand `D'` (identical across all 4 market regimes):**
- Let `h = (F1 + F2) / 2 ∈ {0, 0.5, 1}`.
- `g_D(F1, F2, A, D) = 1 - e * h`
- At `e = 0` (perfectly inelastic demand), `P(D' = 1) = 1 - ε` regardless of prices. At `e = 1` (perfectly elastic demand), low prices give `1 - ε`, split prices give `0.5`, and joint high prices trigger consumer pushback `P(D' = 1) = ε`.

**Pricing Regimes:**
1. **`Independent` (Baseline Control):** Firms respond only to demand `D`; hub `A` is decoupled.
   - `g_F1 = D`, `g_F2 = D`, `g_A = 0`
2. **`Bilateral_TitForTat` (Direct Tacit Duopoly):** Firms blend demand `D` with direct rival price matching at weight `c`; hub `A` is decoupled.
   - `g_F1 = (1 - c) D + c F2`, `g_F2 = (1 - c) D + c F1`, `g_A = 0`
3. **`Shared_Hub_RealPage` (Shared Third-Party Hub):** Hub `A` ingests `(F1, F2, D)` via majority quorum `maj(F1, F2, D) = 1[F1 + F2 + D >= 2]` (sustaining high prices when both firms price high even under weak demand, using `D` as tie-breaker on split prices). Both firms adopt `A` with compliance `c`.
   - `g_F1 = (1 - c) D + c A`, `g_F2 = (1 - c) D + c A`, `g_A = maj(F1, F2, D)`
4. **`Asymmetric_Adoption` (Partial Hub Adoption):** Hub `A` scrapes `(F1, F2, D)` via `maj(F1, F2, D)`, but only `F1` subscribes to `A` with compliance `c`, while `F2` reacts directly to `F1` and `D`.
   - `g_F1 = (1 - c) D + c A`, `g_F2 = (1 - c) D + c F1`, `g_A = maj(F1, F2, D)`

### 2. Comparison Architecture: `Two_Independent_Algos` `(F1, A1, A2, F2)`
Nodes `(0: F1, 1: F2, 2: A1, 3: A2)` (symmetric under `(0, 2) <-> (1, 3)`). Consumer demand `D` is integrated out at its exact mean-field response `d_bar(F1, F2) = ε + (1 - 2 ε)(1 - e * (F1 + F2) / 2)` and `d_half = ε + (1 - 2 ε)(1 - 0.5 e)`:
- Each firm's proprietary algorithm `A_k` scrapes posted prices `(F1, F2)` and applies the exact marginalized majority logic:
  `g_A1 = g_A2 = (F1 * F2) + (F1 XOR F2) * d_half`
- Each firm follows its own algorithm `A_k` with compliance `c` and effective demand `d_bar` with weight `1 - c`:
  `g_F1 = (1 - c) d_bar(F1, F2) + c A1`, `g_F2 = (1 - c) d_bar(F1, F2) + c A2`
- All 4 nodes have execution floor `η_0 = 0.02`.

### 3. Parameter Grid (196 Systems, 34,496 Exact `sia` Calls)
- **Main `(c, e)` grid (`ε = 0.05`):** `c ∈ {0.0, 0.25, 0.50, 0.75, 0.90, 1.0}` × `e ∈ {0.0, 0.25, 0.50, 0.75, 1.0}` for `Bilateral_TitForTat`, `Shared_Hub_RealPage`, `Asymmetric_Adoption`, `Two_Independent_Algos` (120 cells) + `Independent` across `e` (5 cells).
- **Fine `e*` elasticity sweep (`c = 1.0, ε = 0.05`):** `e ∈ {0.10, 0.20, 0.30, 0.40, 0.60, 0.70, 0.80, 0.90}` across the 4 active regimes (32 cells), yielding a full 11-point grid `e = 0.0, 0.1, ..., 1.0`.
- **Demand shock noise sweep (`c = 1.0`):** `ε ∈ {0.02, 0.15, 0.30}` × `e ∈ {0.0, 0.50, 1.0}` across the 4 active regimes (36 cells) + `Independent` at `e = 0.50` (3 cells).

For every cell, we evaluate exact IIT 4.0 `sia(sub).phi` across all **11 non-trivial subsets** (`|S| >= 2`: six 2-node, four 3-node, one 4-node) and all **16 states**, recording positive-clamped `Φ_4 = max(0, sia.phi)`, raw `sia.phi`, exact global maximal-complex tie sets (`top_ties` within `1e-9`), and PyPhi's `maximal_complex()` output.

## Pre-Registered Controls

- **C1 (`Independent` baseline & decoupled hub):** At `Independent (e = 0.0, ε = 0.05)`, `max_s Φ_4(S) == 0.0` across all 11 subsets and 16 states; across all `Independent` cells, every subset containing `A` has `max_s Φ_4(S) == 0.0`.
- **C2 (Exact `F1 <-> F2` symmetry on positive `Φ_4`):** Swapping firm indices `0 <-> 1` in `Independent`, `Bilateral_TitForTat`, `Shared_Hub_RealPage` (and `(0, 2) <-> (1, 3)` in `Two_Independent_Algos`) yields identical `max(0, Φ_4(S))` within `1e-9` on all 16 states and all 11 subsets. Any raw negative `sia.phi` or `maximal_complex()` tie-break asymmetry is logged separately in `results/pyphi_audit.json`.
- **C3 (TPM validity & conditional independence):** Every generated state-by-node TPM has all entries strictly in `(0, 1)` and converts to a valid state-by-state TPM with row sums within `1e-12` of `1.0`.

## Pre-Registered Falsifiable Hypotheses

- **H1 (Shared-hub cartel beats bilateral tit-for-tat and excludes Consumer `D`):** At `c = 1.0, ε = 0.05` and low elasticity `e ∈ {0.0, 0.25}`, `Shared_Hub_RealPage` achieves strictly higher peak cartel integration `max_s Φ_4({F1, F2, A})` than `Bilateral_TitForTat`'s `max_s Φ_4({F1, F2})` by at least `1.25×` at both `e = 0.0` and `e = 0.25`, AND at `e = 0.0` the `{F1, F2, A}` triad is the unique global maximal complex (excluding `D`) on at least `50%` of positive-`Φ` states.
- **H2 (Consumer demand elasticity `e*` breaks the `{F1, F2, A}` cartel):** In `Shared_Hub_RealPage` at `c = 1.0, ε = 0.05` across the 11-point grid `e ∈ {0.0, 0.1, ..., 1.0}`, the `{F1, F2, A}` cartel's share of positive-`Φ` states as maximal complex declines monotonically (Spearman `ρ <= -0.75`), and there exists a critical elasticity `e* ∈ (0.0, 1.0]` where Consumer `D` enters `top_ties` on at least `50%` of positive-`Φ` states.
- **H3 (Compliance threshold for cartel formation):** In `Shared_Hub_RealPage` at `e = 0.50, ε = 0.05`, `max_s Φ_4({F1, F2, A})` increases monotonically with compliance `c ∈ {0.0, 0.25, 0.50, 0.75, 0.90, 1.0}` (Spearman `ρ >= 0.90`), and `{F1, F2, A}` does not achieve `>= 50%` maximal-complex dominance until `c >= 0.75`.
- **H4 (Asymmetric adoption is weaker and breaks at lower elasticity than shared hub):** Across all cells with `c >= 0.50` at `ε = 0.05`, `Asymmetric_Adoption` has strictly lower mean `max_s Φ_4({F1, F2, A})` than `Shared_Hub_RealPage` (ratio `<= 0.85×`), and at `c = 1.0` its `{F1, F2, A}` cartel breaks at a strictly lower elasticity `e*_asym < e*_hub` (or never reaches `>= 50%` `{F1, F2, A}` dominance).
- **H5 (Two independent pricing algorithms `(F1, A1, A2, F2)` integrate more weakly than a shared hub):** Across `c ∈ {0.50, 0.75, 0.90, 1.0}` × `e ∈ {0.0, 0.25, 0.50}` (`ε = 0.05`, 12 matched cells), `Two_Independent_Algos`'s full 4-node `max_s Φ_4({F1, A1, A2, F2})` is strictly lower than `Shared_Hub_RealPage`'s `max_s Φ_4({F1, F2, A})` in at least `75%` (9 / 12) of cells, and at `c = 1.0, e = 0.50` the full 4-node system is outscored by smaller subcores (`{F1, A1}`, `{F2, A2}`, or 3-node subsets) on at least `50%` of positive-`Φ` states.
- **H6 (Demand shock noise `ε` erodes consumer pushback and shields the cartel):** At `c = 1.0, e = 0.50`, raising demand shock noise `ε` from `0.02` to `0.30` reduces Consumer `D`'s inclusion rate in global maximal complexes by at least `10` percentage points while `max_s Φ_4({F1, F2, A})` remains strictly above `0.50` bits at `ε = 0.30`.

## Mandatory PyPhi Upstream Issue Audit Plan

Alongside the main experiment, we will systematically audit PyPhi 4.0 (`/workspace/obgs-venv/lib/python3.13/site-packages/pyphi/`) on:
1. **Symmetric firm-swapping invariance (`F1 <-> F2`):** Test whether raw `sia.phi` and `maximal_complex()` break exact node-relabeling symmetry on symmetric market TPMs.
2. **Negative `sia.phi` prevalence and magnitude:** Quantify negative `sia.phi` across all 34,496 exact evaluations and identify minimal reproducers.
3. **`infer_cm()` behavior on shared-hub and decoupled-hub TPMs:** Test whether `ExplicitTPM.infer_cm()` / `infer_edge()` produces spurious edges from floating-point rounding or misclassifies zero-coupling edges, and inspect `Network(tpm, cm=None)` performance overhead when `A` or `D` is decoupled.
4. **Structured output:** Save all findings with exact file/line references and minimal standalone reproducers to `results/pyphi_audit.json`.
