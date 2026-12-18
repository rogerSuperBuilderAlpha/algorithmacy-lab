# Pre-Registered Hypotheses: Asymmetric Veto & Executive Bypass Escalation Chain (n = 4)

- **Study directory:** `org_frontier/studies/asymmetric_veto_escalation_triad_n4/`
- **Branch:** `study/dec18-asymmetric-veto-triad-n4`
- **Pre-registration rule:** This file is committed alone BEFORE any PyPhi code is written or executed.
- **Instrument:** Exact IIT 4.0 `pyphi.new_big_phi.sia()` (PyPhi pinned `b78d0e342`, unmodified on disk; combined SHA-256 verified before and after runs).

## 1. Causal Model (Asymmetric 2-Stage Escalation + Executive Bypass)

We model a 4-node organizational decision chain with genuinely asymmetric roles—distinct from the standard `(a, o)` lock-in template:

- **Node 0 (`P`, Proposer):** Originates proposals using executive policy feedback `E` and middle-manager guidance `M`, with algorithmic risk-gate feedback `A` entering at gate strength `g`.
- **Node 1 (`M`, Middle Manager):** Mediates between Proposer `P` and Executive `E` under normal hierarchy (`1 - b`); under executive bypass (`b`), `M` loses escalation mediation and retains only bureaucratic self-inertia.
- **Node 2 (`A`, Algorithmic Risk Gate):** Screens `P` and `M` at gate strength `g`; when `g = 0`, the gate is offline (uniform `0.5`).
- **Node 3 (`E`, Executive Veto):** Receives either the normal hierarchical pair `(M, A)` at `b = 0` or the direct bypass pair `(P, A)` at `b = 1`, with `A` gated by `g` so that at `g = 0`, `E` receives only the human escalation channel `(1 - b) * M + b * P`.

### Update Equations

For binary state `s = (P, M, A, E) in {0, 1}^4`, let 2-input and 3-input rules `r2(x, y)` and `r3(x, y, z)` be:
- `AND`: `r2(x, y) = x & y`, `r3(x, y, z) = x & y & z`
- `XOR`: `r2(x, y) = x ^ y`, `r3(x, y, z) = x ^ y ^ z`
- `MAJ`: `r2(x, y) = 1.0` if `x + y == 2`, `0.5` if `x + y == 1`, `0.0` if `x + y == 0`; `r3(x, y, z) = 1.0` if `x + y + z >= 2` else `0.0`

Noiseless activation probabilities `q_i(s)`:
1. `q_P(s) = (1 - g) * r2(M, E) + g * r3(M, A, E)`
2. `q_M(s) = (1 - b) * r2(P, E) + b * M`
3. `q_A(s) = g * r2(P, M) + (1 - g) * 0.5`
4. `q_E(s) = (1 - g) * ((1 - b) * M + b * P) + g * ((1 - b) * r2(M, A) + b * r2(P, A))`

With bit-flip noise `eps in [0, 0.5]`, each node's conditional probability of turning ON is:
`p_i(s) = (1 - eps) * q_i(s) + eps * (1 - q_i(s))`

The structural connectivity matrix `CM` is derived analytically from `p_i(s)`: `CM[j, i] = 1` iff varying input bit `j` changes `p_i(s)` by more than `1e-12` for at least one state.

### Parameter Sweeps
- **Main grid (45 networks):** `g in {0.0, 0.25, 0.50, 0.75, 1.0}`, `b in {0.0, 0.50, 1.0}`, `rule in {AND, XOR, MAJ}` at `eps = 0.05`.
- **Noise sweep (72 cells, 60 new unique networks):** `eps in {0.0, 0.01, 0.05, 0.15, 0.30, 0.50}` across the 4 corners `(g, b) in {(0.0, 0.0), (1.0, 0.0), (0.0, 1.0), (1.0, 1.0)}` and `rule in {AND, XOR, MAJ}`.
- **Total unique sweep networks:** 105 (evaluated over all 11 multi-node subsets × 16 states via exact `pyphi.new_big_phi.sia()`; raw negative `sia.phi` values are recorded and clamped to `max(0.0, raw_phi)` for complex selection).

## 2. Falsifiable Hypotheses (H1–H6)

- **H1 (Executive Bypass Expels Middle Management `M`):** At full executive bypass `(g, b) in {(0.0, 1.0), (1.0, 1.0)}` and `eps = 0.05`, Middle Manager `M` has `0.0%` inclusion in winning multi-node complexes across all three rules (`AND`, `XOR`, `MAJ`); at `(0.0, 1.0)`, `{P, E}` uniquely wins `100%` of positive-`Phi` states across all rules; and at `(1.0, 1.0)`, `{P, A, E}` uniquely wins `100%` of positive-`Phi` states under `XOR`.
- **H2 (Algorithmic Gate Activates 4-Node Gated Hierarchy at `(g = 1.0, b = 0.0)`):** Comparing `(0.0, 0.0)` to `(1.0, 0.0)` at `eps = 0.05`, `A` inclusion rises from `0.0%` across all rules at `(0.0, 0.0)` to `>= 80%` across all rules at `(1.0, 0.0)`, and under `XOR` at `(1.0, 0.0)` the 4-node complex `{P, M, A, E}` uniquely wins `>= 80%` of positive-`Phi` states with strictly higher `mean clamped Phi_4` than `AND` and `MAJ`.
- **H3 (Main-Grid Rule Ordering):** Across the 45-cell main grid (`eps = 0.05`), mean clamped 4-node `Phi_4` strictly orders `XOR > AND > MAJ`.
- **H4 (Partial Bypass `b = 0.50` Weakens Integration Without Full `M` Expulsion):** At `(g = 1.0, b = 0.50, eps = 0.05)`, `M` retains positive winning-complex inclusion (`> 0%`) under `XOR`, while `mean clamped Phi_4` is strictly lower than at full hierarchy `(g = 1.0, b = 0.0, eps = 0.05)` for all three rules (`AND`, `XOR`, `MAJ`).
- **H5 (Monotonic Noise Decay):** Across all 12 corner noise curves (`4 corners x 3 rules`, `eps in {0.0, 0.01, 0.05, 0.15, 0.30, 0.50}`), mean clamped winning `Phi` over reachable states decays monotonically (non-increasing within `1e-9`) to `0.0` at `eps = 0.50`.
- **H6 (PyPhi 4.0 Upstream Defect Audit):** Auditing unmodified PyPhi 4.0 (`b78d0e342`) on the study's exact networks reproduces at least 7 of 9 upstream software-engineering defects: (1) negative raw `sia.phi`, (2) C2 node-relabeling asymmetry, (3) `infer_cm()` round-trip mutation, (4) `cm=None` slowdown/drift, (5) `NullPhiStructure` friction, (6) `conditionally_independent()` edge behavior, (7) `StateUnreachableError` pickle doubling, (8) `_cut_matrices(4, symmetric=True)` asymmetry, and (9) `maximal_complex()` singletons or relabeling flips.

## 3. Controls (C1–C3)

- **C1 (Decoupled Null):** A 4-node self-loop network (`CM = I_4`, `eps = 0.05`) yields `max clamped Phi = 0.0` across all 11 multi-node subsets × 16 states (176 `sia()` calls).
- **C2 (Node-Relabeling Invariance):** Reversing node labels `(P, M, A, E) -> (E, A, M, P)` across all 12 corner networks at `eps = 0.05` (2,112 subset-state pairs) tests invariance of clamped and raw `sia.phi` within `1e-6` bits; any violations are recorded both as C2 diagnostics and as H6 PyPhi upstream evidence.
- **C3 (Maximum Noise Collapse):** At `eps = 0.50`, all 12 corner networks yield `max clamped Phi = 0.0` across all 11 multi-node subsets × 16 states (2,112 `sia()` calls).
