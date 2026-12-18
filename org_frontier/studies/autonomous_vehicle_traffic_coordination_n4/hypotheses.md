# Pre-Registered Hypotheses: Autonomous Vehicle Fleet & Smart-City Traffic Coordination (n = 4)

**Study**: `org_frontier/studies/autonomous_vehicle_traffic_coordination_n4`  
**Branch**: `study/dec18-av-traffic-n4`  
**Date**: 2026-12-18  
**Instrument**: Exact IIT 4.0 via pinned PyPhi (`1.2.1.dev1470+gb78d0e342`, `PRECISION = 13`; the unused `graphillion` helper is replaced by a stub on this box, disclosed in study artifacts).

---

## 1. System Definition

We model a 4-node traffic-coordination system with binary nodes `(H, V, R, T)` indexed `(0, 1, 2, 3)`:

- `H` (node 0): **Human Driver** (`0` = holding / yielding, `1` = proceeding)
- `V` (node 1): **Autonomous Vehicle** (`0` = holding, `1` = proceeding)
- `R` (node 2): **Fleet Router** (`0` = route plan unchanged, `1` = reroutes / releases the vehicle into the corridor)
- `T` (node 3): **Municipal Traffic Controller** (`0` = corridor signal held, `1` = corridor signal released)

Channel noise (sensor / communication noise) is applied symmetrically by the affine map `clip_eps(p) = eps + (1 - 2 * eps) * p`. The main grid uses `eps = 0.05`; the noise sweep uses `eps in {0.01, 0.05, 0.15, 0.30, 0.50}`.

### Parameters

- **Fleet routing autonomy / proprietary override**: `a in {0.0, 0.25, 0.5, 0.75, 1.0}`. `a` is the share of the fleet router's and vehicle's update that follows the fleet's own proprietary plan instead of the shared corridor. At `a = 1` the router reads only the vehicle and itself.
- **Municipal V2I coupling / shared corridor feedback**: `m in {0.0, 0.25, 0.5, 0.75, 1.0}`. `m` is the weight of shared vehicle-to-infrastructure corridor signals between the municipal controller and the vehicle, driver, and router. At `m = 0` the municipal controller sees only the human driver and itself, and the driver follows the vehicle alone.
- **Coordination rule** `f_r` on 3 inputs, `r in {AND, XOR, MAJ}`:
  - `AND`: strict gate, `1` iff all three inputs are `1`.
  - `XOR`: conflict-sensitive parity, `x XOR y XOR z`.
  - `MAJ`: quorum, `1` iff at least two of the three inputs are `1`.

### Transition Equations (State-by-Node TPM, little-endian order)

For each current state `(h, v, r, t) in {0, 1}^4`:

1. **Fleet Router `R`**: `P(R' = 1) = clip_eps((1 - a) * f_r(v, t, r) + a * f_r(v, r, v))`  
   *(At `a = 0` the router coordinates the vehicle, the municipal signal, and its own plan; at `a = 1` it uses only the vehicle and its own proprietary plan.)*
2. **Autonomous Vehicle `V`**: `P(V' = 1) = clip_eps((1 - m) * ((1 - a) * f_r(h, r, v) + a * r) + m * f_r(t, r, v))`  
   *(Without V2I, the vehicle follows the driver and router when autonomy is low and the fleet router alone when autonomy is full; with full V2I it follows the municipal signal, the router, and itself.)*
3. **Human Driver `H`**: `P(H' = 1) = clip_eps((1 - m) * v + m * f_r(v, t, h))`  
   *(Without V2I the driver follows the vehicle ahead; with V2I the driver integrates the vehicle, the municipal signal, and the driver's own state.)*
4. **Municipal Traffic Controller `T`**: `P(T' = 1) = clip_eps((1 - m) * f_r(h, t, h) + m * f_r(h, v, r))`  
   *(Without V2I the controller tracks human traffic and its own signal; with V2I it reads the driver, the vehicle, and the fleet router.)*

### Design Size

- **Main grid**: `5 (a) x 5 (m) x 3 (rules) = 75` cells at `eps = 0.05`.
- **Noise sweep**: `eps in {0.01, 0.05, 0.15, 0.30, 0.50}` at `(a, m) in {(0.5, 0.5), (1.0, 0.0), (1.0, 1.0), (0.0, 1.0)}` x 3 rules = `60` cells (`12` overlap the main grid).
- Each cell is evaluated across all `16` binary states and all `11` multi-node candidate subsystems (`|S| >= 2`) with exact IIT 4.0 `new_big_phi.sia`, using the inferred connectivity matrix `cm = ExplicitTPM(tpm).infer_cm()`. A subsystem that is not strongly connected under `cm` is assigned `Phi = 0`.
- For each state, the maximal complex is the subset(s) attaining `max(0, Phi)` over the 11 subsets (ties within `1e-12` are kept as ties). Node inclusion counts a node if it belongs to any tied maximal complex of a positive state. "Unique win" means the subset is the only maximal complex of that state.
- **Quick mode** (`--quick`, CI): main grid restricted to `a, m in {0.0, 0.5, 1.0}` (27 cells), noise sweep at `(0.5, 0.5)` only, C2 on one network per rule, and reduced audit probes. Hypotheses whose evaluation needs omitted cells are reported as `N` (not evaluated) in quick mode.

---

## 2. Explicit Controls (Pre-Registered)

- **C1 (No-V2I decoupling of the municipal controller, `m = 0, a = 1`)**: In all 3 rules at `(a = 1, m = 0)`, the vehicle `V` does not depend on `T` and `T` does not depend on `V` or `R` (the inferred `cm` has `cm[T, V] = cm[V, T] = cm[R, T] = 0` with rows = sources), the full 4-node system is not strongly connected, `max(0, Phi_4) = 0`, and `{H, V, R, T}` never wins.
- **C2 (Relabeling invariance on untied positive states)**: Under the cyclic relabeling `perm = (1, 2, 3, 0)` for all 3 rules at `(a, m) in {(0.5, 0.5), (1.0, 1.0), (0.25, 0.75)}` (9 networks, 144 state pairs), every state pair in which `Phi_4 > 0` on either side and the original system state has no cause/effect tie satisfies `|Phi_4(orig) - Phi_4(perm)| <= 1e-12`. Positive pairs with a system-state tie, and negative-`Phi` pairs, are recorded separately for the audit.
- **C3 (Noise collapse at `eps = 0.50`)**: Across all `eps = 0.50` sweep cells, every TPM entry equals `0.5`, `cm` is all zeros, no state has a positive-`Phi` maximal complex, and `max |sia.phi|` over the evaluated subsystems is `0`.

---

## 3. Pre-Registered Hypotheses (H1–H6)

- **H1 (Full proprietary override without V2I closes a commercial routing dyad and expels the driver and the city)**: At `a = 1.0, m = 0.0`, in all 3 rules, human driver `H` inclusion and municipal controller `T` inclusion in maximal complexes are both `0.0%`, AND `{V, R}` is the unique maximal complex on at least `50%` of positive-`Phi` states.
  - *Falsification*: Refuted if `H` or `T` inclusion exceeds `0%` in any rule, or if the unique `{V, R}` share of positive states is `< 50%` in any rule.

- **H2 (Critical autonomy `a*` at which proprietary routing captures the corridor)**: At `m = 0`, define capture as the unique `{V, R}` share of positive-`Phi` states reaching at least `50%`. For each rule, `a*` is the smallest grid `a` at which capture holds. H2 holds if `a*` exists and lies in `{0.25, 0.5, 0.75}` for every rule, and the unique `{V, R}` share is non-decreasing in `a` at `m = 0`.
  - *Falsification*: Refuted if any rule never reaches capture on the grid, if capture first occurs only at `a = 1.0` (or already at `a = 0`) in any rule, or if the unique `{V, R}` share decreases at any `a` step in any rule.

- **H3 (Shared municipal V2I coupling restores 4-node corridor integration under full proprietary override)**: At `a = 1.0`, raising `m` from `0.0` to `1.0` strictly increases the unique 4-node win rate (share of all 16 states where `{H, V, R, T}` is the unique maximal complex) in all 3 rules, AND at `(a = 1.0, m = 1.0)` the unique 4-node win rate is at least `50%` and strictly exceeds the unique `{V, R}` win rate in at least 2 of the 3 rules.
  - *Falsification*: Refuted if the unique 4-node win rate at `(1, 1)` is not strictly above `(1, 0)` in any rule, or if the `>= 50%` and `> {V, R}` condition fails in 2 or more rules.

- **H4 (Rule ordering: `XOR` conflict sensitivity integrates the four nodes best)**: Over the interior main grid (`a in {0.25, 0.5, 0.75}`, `m in {0.25, 0.5, 0.75}`), `XOR` has a strictly higher mean `mean_pos_phi_4 = mean(max(0, Phi_4))` and a strictly higher mean unique 4-node win rate than both `AND` and `MAJ`.
  - *Falsification*: Refuted if `AND` or `MAJ` equals or exceeds `XOR` on either metric.

- **H5 (Sensor/communication noise monotonically erodes integration)**: At `(a, m) = (0.5, 0.5)`, for each rule, `mean_pos_phi_4` is non-increasing at every step of `eps` over `{0.01, 0.05, 0.15, 0.30, 0.50}`, strictly lower at `eps = 0.50` than at `eps = 0.01`, and equal to `0` at `eps = 0.50`.
  - *Falsification*: Refuted if `mean_pos_phi_4` increases at any `eps` step in any rule, or is not `0` at `eps = 0.50`.

- **H6 (PyPhi 4.0 upstream audit — standing rule)**: Instrumenting these exact experiments against pinned PyPhi 4.0 will document at least 3 distinct, reproducible upstream PyPhi issues with exact `file:line` citations and quantitative measurements, drawn from: (a) `Network(tpm, cm=None)` all-ones default bypassing `is_strong()` at decoupled boundaries and `eps = 0.50`; (b) negative `sia.phi` values and relabeling-invariance breakdown; (c) `maximal_complex()` silent tie-dropping / `NullPhiStructure` API friction; (d) `infer_edge()` exact-inequality ghost-edge slowdown at `a = 1e-6` or `m = 1e-6`; (e) `PRECISION = 6` vs `13` sensitivity; (f) any other bug, edge case, warning, or ergonomics friction met while running the study.
  - *Falsification*: Refuted if fewer than 3 reproducible upstream issues are empirically observed and documented with exact `file:line` references.
