# Pre-Registered Hypotheses: Hierarchical Two-Tier Governance & Middle-Management Bypass (n = 5)

**Study directory:** `org_frontier/studies/hierarchical_two_tier_governance_n5/`  
**Branch:** `study/dec18-hierarchical-board-n5`  
**Date:** 2026-12-18  
**PyPhi pin:** `b78d0e342` (IIT 4.0 `pyphi.new_big_phi.sia()`)  
**Pre-registration rule:** Committed before any PyPhi experiment code is written or executed.

---

## 1. Causal Model (3-Layer Organizational Hierarchy, n = 5)

Five binary nodes in canonical order `(0, 1, 2, 3, 4) = (W1, W2, A, M, B)`:

- `W1` (index 0): Frontline Worker 1
- `W2` (index 1): Frontline Worker 2
- `A` (index 2): Algorithmic Coordinator
- `M` (index 3): Middle Manager
- `B` (index 4): Oversight Board

Let the current state be `s = (w1, w2, a, m, bd) ∈ {0, 1}^5`. For any non-empty input tuple `x = (x_1, ..., x_k)` and aggregation rule `rule ∈ {AND, XOR, MAJ}`:

- `AND(x) = 1.0` if `sum(x) == k` else `0.0`
- `XOR(x) = float(sum(x) % 2)`
- `MAJ(x) = 1.0` if `sum(x) > k / 2`, `0.0` if `sum(x) < k / 2`, `0.5` if `sum(x) == k / 2`

Two structural governance parameters:

- **Middle-management bypass** `b ∈ {0.0, 0.50, 1.0}`: at `b = 0.0`, the organization operates as a tiered 3-layer hierarchy `{W1, W2} ↔ A ↔ M ↔ B` (with peer link `W1 ↔ W2`). As `b → 1.0`, `A` reports directly to `B` and receives directives directly from `B`, bypassing `M` (which is sidelined to self-inertia `m`).
- **Board escalation coupling** `e ∈ {0.0, 0.50, 1.0}`: at `e = 0.0`, `B` is passive (absorbs upward reports without issuing downward directives). As `e → 1.0`, `B` actively feeds back downward directives to `M` (or directly to `A` under bypass) and directly to frontline workers `W1, W2`.

Exact noiseless next-state activation probabilities `p_i_raw(s)`:

1. `p_W1_raw(s) = (1 - e) * agg(rule, (w2, a)) + e * agg(rule, (w2, a, bd))`
2. `p_W2_raw(s) = (1 - e) * agg(rule, (w1, a)) + e * agg(rule, (w1, a, bd))`
3. `p_A_raw(s)  = (1 - b) * agg(rule, (w1, w2, m)) + b * ((1 - e) * agg(rule, (w1, w2)) + e * agg(rule, (w1, w2, bd)))`
4. `p_M_raw(s)  = (1 - b) * ((1 - e) * a + e * agg(rule, (a, bd))) + b * m`
5. `p_B_raw(s)  = (1 - b) * m + b * a`

With symmetric channel noise `eps ∈ [0.0, 0.5]`:

`P(X_i(t+1) = 1 | s) = (1 - 2 * eps) * p_i_raw(s) + eps`

The connectivity matrix `CM(b, e)` is derived analytically from exact functional dependence (`CM[j, i] = 1` iff node `i`'s transition probability depends on node `j` at the given `(b, e)`).

### Four Corner Regimes

- `(b = 0.0, e = 0.0)`: Tiered hierarchy with passive board (`B` is a pure sink; active core `{W1, W2, A, M}`).
- `(b = 1.0, e = 0.0)`: Full middle-management bypass with passive board (`M` isolated, `B` pure sink; active core `{W1, W2, A}`).
- `(b = 0.0, e = 1.0)`: Full 3-layer hierarchy with active board escalation (all 5 nodes `{W1, W2, A, M, B}` strongly connected).
- `(b = 1.0, e = 1.0)`: Full middle-management bypass with active board escalation (`M` isolated; flat 4-node strongly connected loop `{W1, W2, A, B}`).

---

## 2. Experimental Grid

- **Main grid:** `b ∈ {0.0, 0.50, 1.0} × e ∈ {0.0, 0.50, 1.0} × rule ∈ {AND, XOR, MAJ}` at `eps = 0.05` = **27 networks**.
- **Noise sweep:** `eps ∈ {0.0, 0.01, 0.05, 0.15, 0.30, 0.50}` on the 4 corners `(0, 0), (1, 0), (0, 1), (1, 1) × 3 rules` = 72 cells (12 overlap with main grid → **60 additional networks**).
- **Total unique n = 5 networks:** **87 networks**.
- **Exact IIT 4.0 evaluation:** `pyphi.new_big_phi.sia()` over all **26 multi-node subsets** (`|S| >= 2`) × **32 full states** per network. Clamped `Φ = max(0.0, raw sia.phi)`; raw values are retained for the PyPhi 4.0 audit. For each state, the winning complex(es) are the subset(s) maximizing clamped `Φ` (within `1e-9`) among states with `max clamped Φ > 1e-9`. Node inclusion rate is the fraction of positive-`Φ` states where a node belongs to a winning complex (weighted equally across ties).

---

## 3. Pre-Registered Hypotheses (H1–H6)

- **H1 (Full bypass + passive board expels M and B):** At `(b = 1.0, e = 0.0, eps = 0.05)`, both Middle Manager `M` and Oversight Board `B` have `0.0%` winning-complex inclusion across all three rules (`AND`, `XOR`, `MAJ`), and the frontline-algorithmic triad `{W1, W2, A}` uniquely wins `>= 80%` of positive-`Φ` states under `XOR`.
- **H2 (Full bypass + active board fuses {W1, W2, A, B} while keeping M expelled):** At `(b = 1.0, e = 1.0, eps = 0.05)`, `M` retains `0.0%` inclusion across all three rules, `B` achieves `>= 50.0%` inclusion across all three rules (`AND`, `XOR`, `MAJ`), and `{W1, W2, A, B}` uniquely wins `>= 80%` of positive-`Φ` states under `XOR`.
- **H3 (Full 5-node hierarchical integration requires non-bypassed M, active board, and XOR):** At `(b = 0.0, e = 1.0, eps = 0.05)`, `XOR` achieves `>= 50.0%` unique 5-node `{W1, W2, A, M, B}` wins on positive-`Φ` states and strictly greater mean clamped `Φ_5` than both `AND` and `MAJ`, while `AND` and `MAJ` each achieve `< 50.0%` unique 5-node wins.
- **H4 (Main-grid rule ordering & partial-bypass retention):** Averaged over the 9 `(b, e)` main-grid cells at `eps = 0.05`, mean clamped `Φ_5` strictly orders `XOR > AND > MAJ`, and at partial bypass `(b = 0.50, e = 1.0, eps = 0.05)`, `M` retains `>= 25.0%` winning-complex inclusion under `XOR`.
- **H5 (Monotonic noise decay of Φ_5):** Across all 12 corner-rule noise curves (`4 corners × 3 rules`, `eps ∈ {0.0, 0.01, 0.05, 0.15, 0.30, 0.50}`), mean clamped `Φ_5` is monotonically non-increasing (within `1e-9`) with `eps` and reaches `0.0` at `eps = 0.50`.
- **H6 (PyPhi 4.0 n = 5 upstream defect audit):** Running the `n = 5` sweep and targeted upstream probes reproduces `>= 8` distinct PyPhi 4.0 (`b78d0e342`) defects with exact `file:line` references (negative raw `sia.phi`, node-relabeling asymmetry, `infer_cm()` false-edge mutations, `cm=None` slowdown/drift, `1e-9` ghost-edge slowdown, `maximal_complex()` singleton/relabeling/`NullPhiStructure` issues, `conditionally_independent()` edge cases, `StateUnreachableError` multiprocessing pickle-doubling on `eps = 0.0` unreachable states, `_cut_matrices(5, symmetric=True)` asymmetry, and `NullPhiStructure` attribute errors).

---

## 4. Controls (C1–C3)

- **C1 (Maximal noise floor):** At `eps = 0.50`, all 12 corner-rule networks yield `max clamped Φ <= 1e-12` across all 26 multi-node subsets and 32 states.
- **C2 (Node-relabeling invariance audit):** Reversing node order `(W1, W2, A, M, B) → (B, M, A, W2, W1)` on all 12 corner-rule main-grid networks (`eps = 0.05`, all 32 states on the full 5-node system and key subsystems) tests exact clamped and raw `Φ` invariance within `1e-9`, logging any raw or clamped asymmetry as an upstream PyPhi 4.0 defect.
- **C3 (Analytic CM exactness & PyPhi disk integrity):** Every network's explicit `CM` matches the exact empirical functional dependence of its TPM (`0` mismatches across all 87 networks), and the combined SHA-256 across all 77 `site-packages/pyphi/**/*.py` files is unchanged before and after execution.
