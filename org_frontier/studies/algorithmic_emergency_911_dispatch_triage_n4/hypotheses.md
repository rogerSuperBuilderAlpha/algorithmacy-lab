# Pre-Registration: Algorithmic Emergency 911 Dispatch & AI Voice Triage Triad (n = 4)

- **Study directory:** `org_frontier/studies/algorithmic_emergency_911_dispatch_triage_n4/`
- **Branch:** `study/dec18-911-dispatch-n4`
- **Date:** 2026-12-18
- **Instrument:** Exact IIT 4.0 whole-system `pyphi.new_big_phi.sia()` on pinned PyPhi 4.0 (`b78d0e342`), Python 3.13.5, without modifying `site-packages/pyphi/` on disk.

## 1. Domain & Network Specification (n = 4)

We model an emergency 911 Public Safety Answering Point (PSAP) introducing automated AI voice and priority triage alongside human dispatchers and field first-responder units:

| Index | Label | Role | Binary State (0 / 1) |
|---:|---|---|---|
| 0 | `C` | Caller | 0 = routine/low-acuity report, 1 = critical/life-threatening emergency |
| 1 | `D` | Human Dispatcher | 0 = standard queue/hold, 1 = high-priority emergency dispatch |
| 2 | `A` | AI Voice/Priority Triage | 0 = low-priority score, 1 = high-priority automated escalation |
| 3 | `R` | First Responder Unit | 0 = standard response/standby, 1 = critical lights-and-sirens escalation |

### Aggregation Rules `f_rule(x)`

For any nonempty input tuple `x` of length `k`:
- **`AND`**: `1.0` if all `x_i == 1`, else `0.0`.
- **`XOR`**: `float(sum(x) % 2)`.
- **`MAJ`**: `1.0` if `sum(x) > k / 2`, `0.0` if `sum(x) < k / 2`, and `0.5` on exact even-`k` ties (`sum(x) == k / 2`), preserving full permutation symmetry across inputs without self-copy degeneracy.

### Parameterized State-by-Node TPM

Let `a ∈ [0, 1]` be **AI triage automation** and `o ∈ [0, 1]` be **responder field override**. For each state `(C, D, A, R) ∈ {0, 1}^4`, the noiseless next-state activation probabilities `p_raw` are:

- `p_raw(C) = (1 - o) * ((1 - a) * D + a * 0.5) + o * f_rule(D, R)`
- `p_raw(D) = (1 - a) * ((1 - o) * C + o * f_rule(C, R)) + a * ((1 - o) * 0.5 + o * f_rule(C, A, R))`
- `p_raw(A) = (1 - a) * 0.5 + a * ((1 - o) * R + o * f_rule(C, D, R))`
- `p_raw(R) = (1 - a) * ((1 - o) * 0.5 + o * f_rule(C, D)) + a * ((1 - o) * A + o * f_rule(D, A))`

With symmetric binary noise `eps ∈ [0, 0.5]`, each node's transition probability is:
`P(node' = 1 | state) = (1 - 2 * eps) * p_raw(node) + eps`.

The four corner topologies are:
1. **`(a = 0.0, o = 0.0)` (Traditional Human 911):** Isolated `C <-> D` dyad; `A` and `R` decoupled (`0.5`).
2. **`(a = 1.0, o = 0.0)` (Full AI Triage, No Field Override):** Isolated automated `A <-> R` loop; Caller `C` and Human Dispatcher `D` decoupled (`0.5`).
3. **`(a = 0.0, o = 1.0)` (Human Dispatch + Field Override, No AI):** Symmetric 3-node `{C, D, R}` triad; AI `A` decoupled (`0.5`).
4. **`(a = 1.0, o = 1.0)` (Full AI Triage + Full Field Override):** Strongly connected 4-node network with hubs `D, A` (in-degree 3) and endpoints `C, R` (in-degree 2).

The binary connectivity matrix `cm` passed to `pyphi.Network(tpm, cm=cm)` is derived directly from exact structural dependence (`cm[i, j] = 1` iff varying node `i` changes `P(j' = 1)` for at least one state).

## 2. Experimental Sweep Design

1. **Main grid (75 cells):** `a ∈ {0.0, 0.25, 0.50, 0.75, 1.0}` × `o ∈ {0.0, 0.25, 0.50, 0.75, 1.0}` × `{AND, XOR, MAJ}` at `eps = 0.05`.
2. **Noise sweeps (48 additional cells; 12 curves of 5 points):** `(a, o) ∈ {(0.0, 0.0), (1.0, 0.0), (0.0, 1.0), (1.0, 1.0)}` × `{AND, XOR, MAJ}` × `eps ∈ {0.01, 0.05, 0.15, 0.30, 0.50}`.
3. **Deterministic corners (12 additional cells):** `(a, o) ∈ {(0.0, 0.0), (1.0, 0.0), (0.0, 1.0), (1.0, 1.0)}` × `{AND, XOR, MAJ}` at `eps = 0.0`.

Total: **135 unique 4-node networks**. For every reachable state of every network, we evaluate all **11 multi-node candidate subsystems** (`|S| >= 2`) with exact `pyphi.new_big_phi.sia()`, clamping negative raw `sia.phi` to `0.0` for complex selection (tolerance `1e-9` bits) while logging all raw values for the PyPhi 4.0 audit.

## 3. Pre-Registered Hypotheses (H1–H6)

- **H1 (Automation Expulsion):** At `(a = 1.0, o = 0.0, eps = 0.05)`, `{A, R}` uniquely wins the maximal complex in 100% (16/16) of states across `AND`, `XOR`, and `MAJ`, expelling `C` and `D` to `0.0%` inclusion and yielding `mean clamped Φ_4 = 0.000000` bits. Along `o = 0.0`, `C` and `D` inclusion decreases monotonically from `100.0%` at `a = 0.0` to `0.0%` at `a = 1.0` in all three rules.
- **H2 (Field-Override Human Recovery):** At `(a = 1.0, o = 1.0, eps = 0.05)`, both Caller `C` and Human Dispatcher `D` recover to `>= 50.0%` maximal-complex inclusion (over positive-`Φ` states) across all three rules (`AND`, `XOR`, `MAJ`).
- **H3 (Rule-Dependent 4-Node Integration):** At `(a = 1.0, o = 1.0, eps = 0.05)`, `XOR` achieves `>= 80.0%` unique 4-node `{C, D, A, R}` maximal-complex wins (over positive-`Φ` states) with `mean clamped Φ_4 >= 0.30` bits, whereas `AND` and `MAJ` each achieve `< 25.0%` unique 4-node wins.
- **H4 (Global Rule Ordering & Manual-Override Triad):** Across the 75-cell main grid (`eps = 0.05`), mean clamped 4-node `Φ_4` strictly orders `XOR > AND > MAJ`. At `(a = 0.0, o = 1.0, eps = 0.05)`, AI `A` has `0.0%` inclusion across all rules and `{C, D, R}` uniquely wins `>= 80.0%` of positive-`Φ` states under `XOR`.
- **H5 (Monotonic Noise Decay):** Across all 12 anchor noise curves (`eps ∈ {0.01, 0.05, 0.15, 0.30, 0.50}`), mean clamped maximal-complex `Φ` is monotonically non-increasing (within `1e-9` bits) and collapses to `0.000000` bits at `eps = 0.50`.
- **H6 (PyPhi 4.0 Upstream Defect Audit):** Executing this exact IIT 4.0 study and targeted audit probes on pinned PyPhi 4.0 (`b78d0e342`) reproduces at least 6 distinct upstream PyPhi 4.0 defects with exact `file:line` references (including negative raw `sia.phi`, C2 raw relabeling asymmetry, `sbn2sbs -> sbs2sbn` float drift mutating `ExplicitTPM.infer_cm()`, `cm=None` dense-CM slowdown, `NullPhiStructure` missing `.node_indices`, `ExplicitTPM.conditionally_independent()` `ValueError`, `StateUnreachableError` pickle message doubling, and `_cut_matrices(4, symmetric=True)` asymmetry).

## 4. Controls (C1–C3)

- **C1 (Decoupled Null):** A 4-node independent `0.5` TPM with zero CM yields `max clamped Φ = 0.000000` bits across all `11 × 16 = 176` subsystem-state evaluations.
- **C2 (Node-Relabeling Invariance):** Reversing node order `(C, D, A, R) -> (R, A, D, C)` across the 12 anchor networks (`4 corners × 3 rules`, `eps = 0.05`) preserves exact TPM isomorphism (`max |ΔTPM| = 0.0`) and checks clamped and raw `sia.phi` invariance across all `12 × 11 × 16 = 2,112` paired evaluations.
- **C3 (High-Noise Collapse):** At `eps = 0.50`, all 12 anchor networks yield `max clamped Φ = 0.000000` bits across all `2,112` subsystem-state evaluations.
