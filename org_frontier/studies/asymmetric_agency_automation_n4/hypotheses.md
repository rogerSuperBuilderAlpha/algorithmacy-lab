# Hypotheses: Human-AI Delegation Spectrum & Automation Complacency (`n = 4`)

**Study:** `org_frontier/studies/asymmetric_agency_automation_n4`  
**Date:** 2026-12-18  
**Instrument:** Exact IIT 4.0 via PyPhi 4.0 (pinned at commit `b78d0e342`, `PRECISION = 13`, stub `graphillion`)

## 1. System Model

We model a 4-node human-AI service organization with binary nodes `(0: H, 1: A, 2: P, 3: C)`:
- **`H` (Human Operator)**: Audits the AI or independently reads client signals.
- **`A` (AI Agent)**: Processes client requests `C`.
- **`P` (Platform)**: Routes service decisions between human `H` and AI `A` and delivers the outcome.
- **`C` (Client)**: Responds to the platform's service delivery `P`.

### Parameters
1. **Delegation share `d ∈ [0, 1]`**: Fraction of decisions routed by Platform `P` through the AI pipeline `A` vs. directly through Human `H` (`d = 0` human-only routing; `d = 1` full AI delegation).
2. **Human vigilance / override rate `v ∈ [0, 1]`**: Probability/weight with which Human `H` actively inspects the client request and overrides/audits `A`'s output (`v = 1` full independent vigilance; `v → 0` rubber-stamp / complacent observer).
3. **Task-decision rule `r ∈ {AND, XOR, MAJ}`**:
   - `AND` (conjunctive safety gate): 2-input `f_AND^2(x, C) = x ∧ C`; 3-input `f_AND^3(H, A, C) = H ∧ A ∧ C`.
   - `XOR` (complementary division of labor): 2-input `f_XOR^2(x, C) = x ⊕ C`; 3-input `f_XOR^3(H, A, C) = H ⊕ A ⊕ C`.
   - `MAJ` (majority / consensus): 2-input `f_MAJ^2(x, C; P) = 1[x + P + C ≥ 2]`; 3-input `f_MAJ^3(H, A, C) = 1[H + A + C ≥ 2]`.
4. **Operational noise `ε = 0.05`**: Applied symmetrically to each node's clean update probability `p_i` via `p_i^noisy = (1 - ε) p_i + ε (1 - p_i)`.

### Node Transition Equations (before noise `ε`)
- **Client `C`**: `p_C(H, A, P, C) = P`
- **AI Agent `A`**: `p_A(H, A, P, C) = C`
- **Human Operator `H`**: `p_H(H, A, P, C) = (1 - v) A + v C`  
  *(At `v = 0`, `H` blindly rubber-stamps `A`; at `v = 1`, `H` independently inspects `C`.)*
- **Platform `P`**:
  ```
  p_P(H, A, P, C) = (1 - d) * f_r^2(H, C; P) + d * (1 - v) * f_r^2(A, C; P) + d * v * f_r^3(H, A, C)
  ```
  *(At `d = 0`, `A` has zero causal influence on `P`. At `d = 1`, `H`'s outgoing causal weight onto `P` equals `v`, vanishing smoothly as `v → 0`.)*

### Phase-Space Grid
- **Main 2D grid**: `d ∈ {0.0, 0.2, 0.4, 0.5, 0.6, 0.8, 1.0}` (7 levels) × `v ∈ {0.0, 0.1, 0.2, 0.3, 0.5, 0.75, 1.0}` (7 levels) × 3 rules (`AND, XOR, MAJ`) = **147 cells**.
- **Near-rubber-stamp audit ladder** (at `d = 1.0`, all 3 rules): `v ∈ {0.0, 1e-6, 1e-4, 1e-2}` = **12 cells** (with `v = 0.0` shared with main grid).
- For every cell, we compute exact IIT-4.0 `sia(subsystem).phi` across all **16 states** and all **11 non-trivial subsets** (`|S| ≥ 2`), tracking `Φ_4(HAPC)`, all 3-node subcore `Φ_3` values (especially `{A, P, C}` and `{H, P, C}`), maximal-complex winners (`top_ties`, `unique_winner`), and Human `H` inclusion rate across positive-`Φ` states.

---

## 2. Explicit Controls

- **C1 (Human-Only vs. Full-AI Symmetry Control):**  
  At `(d = 0.0, v = 1.0)` and `(d = 1.0, v = 0.0)`, the active triads `{H, P, C}` and `{A, P, C}` have identical `Φ_3` values across all 16 states (max absolute difference `< 1e-12` on positive states) for all 3 rules (`AND, XOR, MAJ`). In both controls, `Φ_4(HAPC) = 0.0` on all 16 states and the inactive node (`A` at `(0,1)`, `H` at `(1,0)`) has `0.0%` main-complex inclusion.
- **C2 (Decoupled Client Control):**  
  Replacing `p_C = P` with `p_C = 0.5` at `(d = 0.5, v = 0.5)` removes all incoming causal edges to `C`. Across all 3 rules, `Φ_4(HAPC) = 0.0` on all 16 states and `C` has `0.0%` main-complex inclusion.
- **C3 (Node-Relabeling Invariance Control):**  
  Relabeling `(H, A, P, C) → (P, C, H, A)` at `(d = 0.5, v = 0.5)` preserves all positive `Φ_4(HAPC)` values across all 16 states to within `1e-12` for all 3 rules.

---

## 3. Pre-Registered Falsifiable Hypotheses

- **H1 (Automation Complacency Expulsion Boundary):**  
  At full delegation (`d = 1.0`), decreasing vigilance `v` from `1.0` to `0.0` monotonically decreases Human `H`'s positive-state main-complex inclusion rate to `0.0%` at `v = 0.0`, and at `(d = 1.0, v = 0.0)` the autonomous triad `{A, P, C}` captures `100%` of positive-`Φ` states as the unique maximal complex in all 3 rules (`AND, XOR, MAJ`).

- **H2 (Complementary `XOR` Resilience vs. Conjunctive `AND` Fragility):**  
  At full delegation (`d = 1.0`), let `v*_r` be the lowest tested vigilance `v ∈ {0.0, 0.1, 0.2, 0.3, 0.5, 0.75, 1.0}` where Human `H` remains in the maximal complex on `≥ 50%` of positive-`Φ` states. Complementary division of labor (`XOR`) has a strictly lower expulsion threshold `v*_XOR < v*_AND` and strictly higher mean positive `Φ_4(HAPC)` than conjunctive safety gating (`AND`) across all four interior vigilance levels `v ∈ {0.1, 0.2, 0.3, 0.5}`.

- **H3 (Intermediate Delegation `d = 0.5` Subcore Fragility):**  
  At full vigilance (`v = 1.0`), splitting routing evenly (`d = 0.5`) does not maximize 4-node integration: full `{H, A, P, C}` wins the unique maximal complex on `< 50%` of positive-`Φ` states in at least 2 of the 3 rules (outscored by 3-node subcores `{H, P, C}` or `{A, P, C}`), AND `max_s Φ_4(d = 0.5, v = 1.0) < max_s Φ_4(d = 1.0, v = 1.0)` in all 3 rules.

- **H4 (Shadow-AI 4-Cycle at `d = 0.0, v = 0.0`):**  
  When the platform nominally routes 100% through the human (`d = 0.0`) but the human completely rubber-stamps the AI (`v = 0.0`), the resulting 4-node relay (`P → C → A → H → P`) yields strictly positive `Φ_4(HAPC) > 0` on `≥ 50%` of states across all 3 rules—producing strictly higher mean positive `Φ_4(HAPC)` than full automation with a rubber-stamping human `(d = 1.0, v = 0.0)`.

- **H5 (Majority Consensus `MAJ` Autonomous-Triad Capture):**  
  Across the high-delegation, low-vigilance interior `(d ∈ {0.6, 0.8, 1.0}, v ∈ {0.1, 0.2, 0.3})` (9 cells per rule), majority consensus (`MAJ`) yields a mean `{A, P, C}` unique-maximal-complex capture rate at least `+20` percentage points higher than complementary `XOR`.

- **H6 (PyPhi 4.0 Near-Rubber-Stamp Upstream Anomalies):**  
  Probing the near-rubber-stamp limit `v ∈ {1e-2, 1e-4, 1e-6, 0.0}` at `d = 1.0` reproduces at least **2** distinct, verifiable PyPhi 4.0 upstream issues among:
  1. `Network(tpm, cm=None)` all-ones CM defeat of `connectivity.is_strong()` causing `≥ 5×` slowdown vs. explicit `infer_cm()` at `v = 0.0`.
  2. `backward_tpm()` floating-point rounding noise or `infer_cm()` exact-inequality sensitivity shifting `sia.phi` on the `v = 0.0` read-only human node.
  3. `PRECISION = 6` vs `PRECISION = 13` relative error `> 10%` on `Φ_4(HAPC)` at `v ∈ {1e-4, 1e-6}`.
  4. Negative `sia.phi` values appearing on strongly connected near-rubber-stamp states or breaking node-permutation symmetry.
