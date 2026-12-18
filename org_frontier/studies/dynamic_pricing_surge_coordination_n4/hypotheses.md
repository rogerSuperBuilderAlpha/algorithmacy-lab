# Pre-Registered Hypotheses: Dynamic Pricing Surge Coordination (n = 4)

**Study**: `org_frontier/studies/dynamic_pricing_surge_coordination_n4`  
**Branch**: `study/dec18-surge-pricing-n4`  
**Date**: 2026-12-18  
**Instrument**: Exact IIT 4.0 via pinned PyPhi (`1.2.1.dev1470+gb78d0e342`, `PRECISION = 13`; unused `graphillion` helper replaced by a stub, disclosed in study artifacts).

---

## 1. System Definition

We model a 4-node two-sided marketplace with binary nodes `(W, B, S, D)` indexed `(0, 1, 2, 3)`:

- `W` (node 0): **Driver / Worker** (`0` = offline / refusing dispatch, `1` = active / accepting dispatch)
- `B` (node 1): **Rider / Buyer** (`0` = waiting / opting out, `1` = requesting / riding)
- `S` (node 2): **Surge Pricing Algorithm** (`0` = base fare, `1` = surge active)
- `D` (node 3): **External Demand Shock** (`0` = baseline demand, `1` = demand surge)

Channel noise is fixed at `eps = 0.05` via the affine noise map `clip_eps(p) = eps + (1 - 2 * eps) * p`.

### Parameters

- **Surge price sensitivity**: `kappa in {0.0, 0.25, 0.5, 0.75, 1.0}`
- **Worker refusal / exit elasticity**: `rho in {0.0, 0.25, 0.5, 0.75, 1.0}`
- **Dispatch / matching rule** `f_rule(w, b, d)`: `AND`, `XOR`, `MAJ` on `(W, B, D)`
- **Pricing transparency regime**:
  - `opaque`: No direct `W <-> B` link; workers and riders coordinate only through `S` (and `D`).
  - `transparent`: Direct `W <-> B` link enabled alongside `S`.

### Transition Equations (State-by-Node TPM, LOLI order)

For each current state `(w, b, s, d) in {0, 1}^4`:

1. **Surge Algorithm `S`**:
   `P(S' = 1) = clip_eps(kappa * f_rule(w, b, d))`
   At `kappa = 0.0`, `P(S' = 1) = eps = 0.05` identically (static flat-rate pricing; no incoming causal edges to `S`).
2. **Driver / Worker `W`**:
   - `opaque`: `P(W' = 1) = clip_eps((1 - rho) * s)`
   - `transparent`: `P(W' = 1) = clip_eps(0.5 * (1 - rho) * s + 0.5 * b)`
3. **Rider / Buyer `B`**:
   - `opaque`: `P(B' = 1) = clip_eps(d * (1 - 0.5 * s))`
   - `transparent`: `P(B' = 1) = clip_eps(0.5 * d * (1 - 0.5 * s) + 0.5 * w)`
4. **Demand Shock `D`**:
   - Endogenous market feedback (main grid): `P(D' = 1) = clip_eps(0.5 * b + 0.5 * s)`
   - Exogenous control (C1): `P(D' = 1) = 0.5` identically (no incoming causal edges to `D`).

### Design Size

- Main grid: `5 (kappa) x 5 (rho) x 3 (rules) x 2 (modes) = 150` cells, each evaluated across all `16` binary states and all `11` multi-node candidate subsystems (`|M| >= 2`) using exact IIT 4.0 `sia` with inferred connectivity matrix `cm = pyphi.tpm.infer_cm(tpm)`.
- Controls: C1 (12 exogenous-`D` cells), C2 (30 `kappa = 0.0` cells in main grid), C3 (12 relabeled cells under cyclic permutation `(W, B, S, D) -> (B, S, D, W)`).
- PyPhi 4.0 upstream audit probes (H6).

---

## 2. Explicit Controls (Pre-Registered)

- **C1 (Exogenous `D` without feedback)**: At `(kappa=1.0, rho=0.0)` and `(kappa=0.5, rho=0.5)` across all 3 rules and 2 modes (12 cells, 192 states), `cm[:, 3]` is identically zero, `max(0, Phi_4) == 0.0`, and `D` inclusion in maximal complexes is `0.0%`.
- **C2 (Static price `kappa = 0.0`)**: Across all 30 `kappa = 0.0` cells in the main grid (480 states), `cm[:, 2]` is identically zero, `max(0, Phi_4) == 0.0`, and `S` inclusion in maximal complexes is `0.0%`.
- **C3 (Relabeling invariance on positive states)**: Under cyclic node relabeling `perm = (1, 2, 3, 0)` across all 3 rules x 2 modes at `(kappa=0.5, rho=0.5)` and `(kappa=1.0, rho=0.25)` (12 networks, 192 state pairs), every state with `Phi_4 > 0` satisfies `|Phi_4(orig) - Phi_4(perm)| <= 1e-12`.

---

## 3. Pre-Registered Hypotheses (H1–H6)

- **H1 (Opaque surge-pricing integration)**: Under `opaque` pricing at `rho = 0.0`, increasing surge sensitivity from `kappa = 0.25` to `kappa = 1.0` strictly increases `mean_pos_phi_4 = mean(max(0, Phi_4))` in all 3 rules (`AND`, `XOR`, `MAJ`), and at `(opaque, kappa = 1.0, rho = 0.0)` the full 4-node market `{W, B, S, D}` is the unique maximal complex on at least `50%` of states in every rule.
  - *Falsification*: Refuted if `mean_pos_phi_4(1.0, 0.0) <= mean_pos_phi_4(0.25, 0.0)` for any rule, or if unique 4-node complex capture at `(opaque, 1.0, 0.0)` is `< 50%` in any rule.

- **H2 (Worker refusal expels `W` under opaque pricing)**: Under `opaque` pricing at `kappa = 1.0`, increasing `rho` from `0.0` to `1.0` monotonically decreases `mean_pos_phi_4` (non-increasing at every step, strictly lower at `rho = 1.0` than `rho = 0.0`) in all 3 rules, drives `W` inclusion in maximal complexes to `0.0%` at `rho = 1.0`, and causes `{B, S, D}` + `{S, D}` combined to capture at least `75%` of positive-`Phi` states at `(opaque, kappa = 1.0, rho = 1.0)` in every rule.
  - *Falsification*: Refuted if `mean_pos_phi_4` increases at any step of `rho` in any rule, if `W` inclusion at `rho = 1.0` exceeds `0%`, or if `{B, S, D}` + `{S, D}` capture is `< 75%` of positive-`Phi` states in any rule.

- **H3 (Price transparency rescues 4-node integration under worker refusal)**: Enabling the direct `W <-> B` link (`transparent` vs `opaque`) strictly increases `mean_pos_phi_4` averaged over active refusal cells (`kappa > 0, rho > 0`) in all 3 rules, AND keeps `W` inclusion in maximal complexes strictly above `50%` at `(transparent, kappa = 1.0, rho = 1.0)` in all 3 rules.
  - *Falsification*: Refuted if `mean_pos_phi_4(transparent) <= mean_pos_phi_4(opaque)` over `kappa > 0, rho > 0` in any rule, or if `W` inclusion at `(transparent, 1.0, 1.0)` is `<= 50%` in any rule.

- **H4 (XOR parity dispatch dominance)**: Across the active grid (`kappa > 0`), `XOR` achieves strictly higher grand-mean `mean_pos_phi_4` and strictly higher unique 4-node maximal-complex win rate than both `AND` and `MAJ` in both `opaque` and `transparent` pricing regimes.
  - *Falsification*: Refuted if either `AND` or `MAJ` equals or exceeds `XOR` on either metric in either regime.

- **H5 (Interior opaque decoupling into asymmetric 2-node loops)**: Across the opaque interior (`kappa in {0.25, 0.5, 0.75}`, `rho in {0.25, 0.5, 0.75}`), combined 2-node algorithmic loops (`{S, D}`, `{W, S}`, `{B, S}`) capture a strictly larger share of maximal-complex states than the full 4-node market `{W, B, S, D}` in at least 2 of the 3 dispatch rules.
  - *Falsification*: Refuted if `{W, B, S, D}` captures a greater or equal share than `{S, D} + {W, S} + {B, S}` in 2 or more rules over the opaque interior.

- **H6 (PyPhi 4.0 upstream audit — standing rule)**: Instrumenting these exact marketplace experiments against pinned PyPhi 4.0 (`1.2.1.dev1470+gb78d0e342`) will document at least 3 distinct, reproducible upstream PyPhi issues with exact file/line citations and quantitative measurements across: (a) `cm=None` default bypassing `is_strong()` on decoupled boundary regimes, (b) negative `sia.phi` values and relabeling-invariance breakdown, (c) `maximal_complex()` silent tie-dropping / `NullPhiStructure` API friction, (d) `infer_edge()` ghost-edge slowdown at `1e-6`, and (e) `PRECISION = 6` vs `13` sensitivity.
  - *Falsification*: Refuted if fewer than 3 reproducible upstream issues are empirically observed and documented with exact file/line references.
