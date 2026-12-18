# Pre-Registered Hypotheses: Algorithmic Gig-Delivery Dispatch & Multi-Sided Labor Coordination (n = 4)

**Study**: `org_frontier/studies/gig_dispatch_rider_restaurant_n4`  
**Branch**: `study/dec18-gig-dispatch-n4`  
**Date**: 2026-12-18  
**Instrument**: Exact IIT 4.0 via pinned PyPhi (`1.2.1.dev1470+gb78d0e342`, `PRECISION = 13`; the unused `graphillion` helper is replaced by a stub on this box, disclosed in study artifacts).

---

## 1. System Definition

We model a 4-node gig-delivery platform with binary nodes `(C, M, W, D)` indexed `(0, 1, 2, 3)`:

- `C` (node 0): **Customer** (`0` = idle / not ordering, `1` = actively ordering and tracking)
- `M` (node 1): **Merchant / Kitchen** (`0` = idle, `1` = actively preparing an order)
- `W` (node 2): **Delivery Worker** (`0` = idle / unavailable, `1` = actively accepting and delivering)
- `D` (node 3): **Dispatch Algorithm** (`0` = no active assignment, `1` = active assignment / batch)

Channel noise (dropped pings, GPS and app errors) is applied symmetrically by the affine map `clip_eps(p) = eps + (1 - 2 * eps) * p`. The main grid uses `eps = 0.05`; the noise sweep uses `eps in {0.01, 0.05, 0.15, 0.30, 0.50}`.

### Parameters

- **Algorithmic opacity / batching control**: `b in {0.0, 0.25, 0.5, 0.75, 1.0}`. `b` is the weight with which the dispatch algorithm batches on its own prior assignment and on the worker, instead of matching the order to the kitchen. At `b = 0` dispatch is transparent and matches customer order, kitchen readiness and worker availability. At `b = 1` dispatch is fully opaque and batched: it reads the customer and the worker and its own prior batch, and no longer reads the kitchen.
- **Direct merchant–worker–customer coordination**: `h in {0.0, 0.25, 0.5, 0.75, 1.0}`. `h` is the weight of direct human coordination among kitchen, worker and customer (calls, pickup counter, in-person handover, direct messages) relative to simply following the dispatch signal. Every human node keeps reading `D`, so direct coordination adds links without cutting the platform out by construction.
- **Coordination rule** `f_r` on 3 inputs, `r in {AND, XOR, MAJ}`:
  - `AND`: strict joint readiness, `1` iff all three inputs are `1`.
  - `XOR`: parity / mismatch-sensitive coordination, `x XOR y XOR z`.
  - `MAJ`: quorum, `1` iff at least two of the three inputs are `1`.

### Transition Equations (State-by-Node TPM, little-endian order)

For each current state `(c, m, w, d) in {0, 1}^4`:

1. **Dispatch Algorithm `D`**: `P(D' = 1) = clip_eps((1 - b) * f_r(c, m, w) + b * f_r(c, w, d))`
   *(Transparent dispatch matches the order to kitchen and worker; opaque batched dispatch matches customer and worker to its own prior batch and ignores the kitchen.)*
2. **Delivery Worker `W`**: `P(W' = 1) = clip_eps((1 - h) * d + h * f_r(m, c, d))`
   *(At `h = 0` the worker follows the dispatch assignment alone; as `h` grows the worker also coordinates directly with the kitchen and the customer.)*
3. **Merchant / Kitchen `M`**: `P(M' = 1) = clip_eps((1 - h) * d + h * f_r(w, c, d))`
   *(At `h = 0` the kitchen prepares on the dispatch signal alone; as `h` grows it also coordinates directly with the worker and the customer.)*
4. **Customer `C`**: `P(C' = 1) = clip_eps((1 - h) * d + h * f_r(m, w, d))`
   *(At `h = 0` the customer tracks the app's dispatch signal alone; as `h` grows the customer also coordinates directly with the kitchen and the worker.)*

Structural consequences fixed by the equations (checked as controls, not results): at `h = 0`, `C`, `M` and `W` depend only on `d`; at `b = 1` and `h = 0`, nothing reads `M`.

### Design Size

- **Main grid**: `5 (b) x 5 (h) x 3 (rules) = 75` cells at `eps = 0.05`.
- **Noise sweep**: `eps in {0.01, 0.05, 0.15, 0.30, 0.50}` at `(b, h) in {(0.5, 0.5), (1.0, 0.0), (1.0, 1.0)}` x 3 rules = `45` cells (`9` overlap the main grid).
- Each cell is evaluated across all `16` binary states and all `11` multi-node candidate subsystems (`|S| >= 2`) with exact IIT 4.0 `new_big_phi.sia`, using the inferred connectivity matrix `cm = ExplicitTPM(tpm).infer_cm()`. A subsystem that is not strongly connected under `cm` is assigned `Phi = 0`.
- For each state, the maximal complex is the subset(s) attaining `max(0, Phi)` over the 11 subsets (ties within `1e-12` are kept as ties). Node inclusion counts a node if it belongs to any tied maximal complex of a positive state. Rates are shares of all 16 states unless stated as shares of positive-`Phi` states.
- **Quick mode** (`--quick`, CI): main grid restricted to `b, h in {0.0, 0.5, 1.0}` (27 cells), noise sweep at `(0.5, 0.5)` only, and reduced audit probes. Hypotheses whose evaluation needs omitted cells are reported as `N` (not evaluated) in quick mode.

---

## 2. Explicit Controls (Pre-Registered)

- **C1 (Dispatch-following baseline, `h = 0`)**: Across all 15 `h = 0` main-grid cells (5 `b` x 3 rules), the next-state probabilities of `C`, `M` and `W` are invariant to flipping `c`, `m` or `w` (each human follows `D` alone), so `cm` has no edges into `C`, `M` or `W` from `C`, `M` or `W`. In the 3 cells with `b = 1, h = 0`, the `M` column of `cm` (edges out of `M`) is zero.
- **C2 (Relabeling invariance on untied positive states)**: Under the cyclic relabeling `perm = (1, 2, 3, 0)` for all 3 rules at `(b, h) in {(0.5, 0.5), (1.0, 1.0), (0.25, 0.75)}` (9 networks, 144 state pairs), every state pair in which `Phi_4 > 0` on either side and the original system state has no cause/effect tie satisfies `|Phi_4(orig) - Phi_4(perm)| <= 1e-12`. Positive pairs with a system-state tie, and negative-`Phi` pairs, are recorded separately for the audit.
- **C3 (Noise collapse at `eps = 0.50`)**: Across all 9 `eps = 0.50` sweep cells, every TPM entry equals `0.5`, `cm` is all zeros, no state has a positive-`Phi` maximal complex, and `max |sia.phi|` over the evaluated subsystems is `0`.

---

## 3. Pre-Registered Hypotheses (H1–H6)

- **H1 (Opaque batched dispatch locks platform-captured dyads and severs the kitchen)**: At `b = 1.0` and `h = 0.0`, kitchen `M` inclusion in maximal complexes is `0.0%` in all 3 rules, AND the platform dyads `{W, D}` and `{C, D}` together are the unique maximal complex on at least `50%` of positive-`Phi` states in at least 2 of the 3 rules.
  - *Falsification*: Refuted if `M` inclusion at `(b = 1, h = 0)` exceeds `0%` in any rule, or if `{W, D} + {C, D}` unique capture is `< 50%` of positive states in 2 or more rules.

- **H2 (Critical opacity `b*` for severing kitchen–worker–customer coordination)**: Define the joint kitchen–worker–customer coordination share at `h = 0.0` as the share of positive-`Phi` states whose maximal complex contains all of `C`, `M` and `W`. For each rule the critical value `b*` is the smallest grid `b > 0` at which this share falls to at most half of its `b = 0` value. H2 holds if `b*` exists and lies in `{0.25, 0.5, 0.75}` for every rule, and the joint share is non-increasing in `b` at `h = 0`.
  - *Falsification*: Refuted if any rule never halves on the grid, if halving first occurs only at `b = 1.0` in any rule, or if the joint share increases at any `b` step in any rule.

- **H3 (Direct human coordination restores 4-node integration rather than splitting into `{C, M, W}` vs `D`)**: At `b = 1.0`, raising `h` from `0.0` to `1.0` strictly increases the unique 4-node win rate (share of all 16 states where `{C, M, W, D}` is the unique maximal complex) in all 3 rules, AND at `(b = 1.0, h = 1.0)` the unique 4-node win rate is at least `50%` and strictly exceeds the unique `{C, M, W}` win rate in at least 2 of the 3 rules.
  - *Falsification*: Refuted if the unique 4-node win rate at `(1, 1)` is not strictly above `(1, 0)` in any rule, or if the `>= 50%` and `> {C, M, W}` condition fails in 2 or more rules.

- **H4 (Rule ordering: parity coordination `XOR` integrates the four nodes best)**: Over the interior main grid (`b in {0.25, 0.5, 0.75}`, `h in {0.25, 0.5, 0.75}`), `XOR` has a strictly higher mean `mean_pos_phi_4 = mean(max(0, Phi_4))` and a strictly higher mean unique 4-node win rate than both `AND` and `MAJ`.
  - *Falsification*: Refuted if `AND` or `MAJ` equals or exceeds `XOR` on either metric.

- **H5 (Noise monotonically erodes integration)**: At `(b, h) = (0.5, 0.5)`, for each rule, `mean_pos_phi_4` is non-increasing at every step of `eps` over `{0.01, 0.05, 0.15, 0.30, 0.50}`, strictly lower at `eps = 0.50` than at `eps = 0.01`, and equal to `0` at `eps = 0.50`.
  - *Falsification*: Refuted if `mean_pos_phi_4` increases at any `eps` step in any rule, or is not strictly lower at `eps = 0.50` than at `eps = 0.01`, or is not `0` at `eps = 0.50`.

- **H6 (PyPhi 4.0 upstream audit — standing rule)**: Instrumenting these exact experiments against pinned PyPhi 4.0 will document at least 3 distinct, reproducible upstream PyPhi issues with exact `file:line` citations and quantitative measurements, drawn from: (a) `Network(tpm, cm=None)` all-ones default bypassing `is_strong()` on kitchen-unread (`b = 1, h = 0`) and fully noisy (`eps = 0.50`) systems; (b) negative `sia.phi` values and relabeling-invariance breakdown; (c) `maximal_complex()` silent tie-dropping / `NullPhiStructure` API friction; (d) `infer_edge()` exact-inequality ghost-edge slowdown at `b = 1e-6` or `h = 1e-6`; (e) `PRECISION = 6` vs `13` sensitivity; (f) any other bug, edge case, warning, performance bottleneck, or ergonomics friction met while running the study.
  - *Falsification*: Refuted if fewer than 3 reproducible upstream issues are empirically observed and documented with exact `file:line` references.
