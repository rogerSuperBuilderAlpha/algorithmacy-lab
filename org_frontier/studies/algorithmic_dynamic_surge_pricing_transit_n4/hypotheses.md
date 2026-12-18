# Pre-Registered Hypotheses: Dynamic Transit & Congestion Pricing Triad (n = 4)

**Study directory**: `org_frontier/studies/algorithmic_dynamic_surge_pricing_transit_n4/`  
**Branch**: `study/dec18-transit-surge-n4`  
**Pre-registration timestamp**: 2026-12-18 (committed BEFORE running any PyPhi code)  
**Instrument**: Exact IIT 4.0 via unmodified pinned PyPhi (`b78d0e342`) on `/workspace/obgs-venv/bin/python`.

## 1. System Definition (n = 4)

We model a 4-node binary dynamic transit and congestion pricing system with nodes:
- `0: C` — **Commuter** (`1` = shifts mode/route/trip timing; `0` = holds default travel pattern)
- `1: O` — **Public Transit Operator** (`1` = dispatches surge capacity / adjusts headways; `0` = runs baseline schedule)
- `2: A` — **Dynamic Pricing/Routing Algorithm** (`1` = triggers surge pricing / congestion rerouting; `0` = holds base fare / standard route)
- `3: R` — **Municipal Regulator** (`1` = enforces fare cap / equity override / congestion-zone intervention; `0` = passive / no intervention)

### Parameters
- **Algorithmic pricing delegation** `p in {0.0, 0.25, 0.50, 0.75, 1.0}`: share of operational pricing and commuter signaling delegated from direct public-transit coordination (`O <-> C`) to the dynamic algorithm `A`.
- **Municipal cap / override authority** `r in {0.0, 0.25, 0.50, 0.75, 1.0}`: strength of regulatory monitoring of commuter complaints and active pricing, and of municipal cap/override enforcement over `O` and `A`.
- **Combination rule** `rule in {AND, XOR, MAJ}`:
  - `AND(u, v) = 1 if (u == 1 and v == 1) else 0` (consensus / veto)
  - `XOR(u, v) = 1 if (u != v) else 0` (parity / synergistic mismatch)
  - `MAJ(u, v, s) = 1 if (u + v + s) >= 2 else 0` (3-input majority with own-state inertia `s` as tie-breaker)
- **Independent channel noise** `eps`: each node's pre-noise activation probability `q_i(state)` is transformed to `(1 - eps) * q_i + eps * (1 - q_i)`, so at `eps = 0.50` every transition probability is exactly `0.50`.

### Pre-Noise Activation Probabilities `q_i(C, O, A, R)`
For every state `(C, O, A, R) in {0, 1}^4`:
1. **Commuter `C`**:
   `q_C = (1 - p) * O + p * A`
2. **Public Transit Operator `O`**:
   `q_O = (1 - p) * ((1 - r) * C + r * rule(C, R, O)) + p * ((1 - r) * A + r * rule(A, R, O))`
3. **Dynamic Pricing/Routing Algorithm `A`**:
   `q_A = p * ((1 - r) * O + r * rule(O, R, A))`
   (When `p = 0.0`, `A` is inactive at baseline `0`.)
4. **Municipal Regulator `R`**:
   `q_R = r * ((1 - p) * rule(C, O, R) + p * rule(C, A, R))`
   (When `r = 0.0`, `R` is inactive at baseline `0`.)

*(In `AND` and `XOR`, `rule(u, v, s)` depends only on `(u, v)`; in `MAJ`, `rule(u, v, s)` uses the node's own state `s` as the third majority input.)*

### Experimental Grid
- **Main grid**: 5 x 5 `(p, r)` grid x 3 rules (`AND`, `XOR`, `MAJ`) at `eps = 0.05` = **75 cells** (16 states per cell, all 11 non-singleton subsets of size >= 2 evaluated per state via exact IIT 4.0 `sia()`).
- **Noise sweep**: `eps in {0.01, 0.05, 0.15, 0.30, 0.50}` across 4 anchor regimes — pure public transit `(0.0, 0.0)`, full surge lock-in `(1.0, 0.0)`, full regulated surge `(1.0, 1.0)`, and hybrid `(0.50, 0.50)` — x 3 rules = **60 cells** (including 12 overlapping with main grid; 48 unique additional cells).
- **Deterministic anchors**: `eps = 0.0` on the 4 anchor regimes x 3 rules = **12 cells**.
- **Total unique cells**: **135 cells**.

## 2. Pre-Registered Hypotheses (H1–H6)

- **H1 (Algorithmic Lock-In & Commuter/Regulator Exclusion)**: At full algorithmic pricing delegation with no municipal cap (`p = 1.0, r = 0.0, eps = 0.05`), the operator–algorithm dyad `{O, A}` uniquely wins 100% of positive-`Phi` states across all three rules (`AND`, `XOR`, `MAJ`), while Commuter `C` and Municipal Regulator `R` both have `0.0%` winner inclusion.
- **H2 (Municipal Cap Restores Commuter Inclusion)**: Turning on full municipal cap/override (`p = 1.0, r = 1.0, eps = 0.05`) restores Commuter `C` any-winner inclusion to strictly greater than `50.0%` of positive-`Phi` states across all three rules (`AND`, `XOR`, `MAJ`).
- **H3 (Rule-Dependent Whole-System 4-Node Integration)**: At full delegation with full municipal override (`p = 1.0, r = 1.0, eps = 0.05`), synergistic `XOR` achieves a strictly higher unique 4-node `{C, O, A, R}` complex win rate AND strictly higher mean clamped `Phi_4` than both `AND` and `MAJ`, while `MAJ` produces a unique 4-node complex on fewer than `50.0%` of positive-`Phi` states.
- **H4 (Global Rule Ordering on the 5x5 Main Grid)**: Across all 25 `(p, r)` cells of the main grid (`eps = 0.05`, 400 cell-states per rule), mean clamped 4-node `Phi_4` strictly orders `XOR > AND > MAJ`.
- **H5 (Monotonic Noise Decay & Finite-Noise Collapse)**: Across `eps in {0.01, 0.05, 0.15, 0.30, 0.50}` on all 4 anchor regimes x 3 rules (12 curves), mean clamped `Phi_4` is monotonically non-increasing with `eps` (within `1e-9` numerical tolerance) on every curve and equals `0.0` at `eps = 0.50`.
- **H6 (PyPhi 4.0 Upstream Software-Engineering Audit)**: Running this exact `n = 4` IIT 4.0 study against unmodified pinned PyPhi (`b78d0e342`) reproduces at least 6 distinct upstream PyPhi 4.0 issues — documented with exact `file:line` references, quantitative counts, and minimal reproducers in `results/pyphi_audit.json` — spanning negative `sia.phi` values, `cm=None` / ghost-edge slowdowns (`> 2x`), `sbn2sbs -> sbs2sbn` round-trip drift injecting false edges into `infer_cm()`, `PRECISION=6` vs `13` sensitivity, `maximal_complex()` singletons or relabeling tie-break flips, `ExplicitTPM.conditionally_independent()` 2D `ValueError`, `NullPhiStructure` missing `.node_indices`, `StateUnreachableError` pickle duplication, and lossy `jsonify` warnings.

## 3. Pre-Registered Controls (C1–C3)

- **C1 (Decoupled Node Control)**: At `(p = 0.0, r = 0.0, eps = 0.05)`, `A` and `R` have zero incoming and zero outgoing edges in `cm`, achieve `0.0%` winner inclusion across all 16 states and all 3 rules, and `{C, O}` uniquely wins `100.0%` of positive-`Phi` states.
- **C2 (Node Relabeling Invariance Control)**: Reversing the node order `(C, O, A, R) -> (R, A, O, C)` at `(p = 0.50, r = 0.50, eps = 0.05)` and `(p = 1.0, r = 1.0, eps = 0.05)` across all 3 rules preserves exact maximum `Phi` (`max |Delta Phi_max| < 1e-6`) and the exact set of tied winning subsets (under permutation).
- **C3 (Noise Collapse Control)**: At `eps = 0.50` across all 4 anchor regimes and all 3 rules (12 cells, 192 cell-states), every state has clamped `Phi_4 == 0.0` and `max_complex_phi == 0.0`.
