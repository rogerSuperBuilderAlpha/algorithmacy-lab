# Pre-Registered Hypotheses: Algorithmic River-Basin Water Allocation & Compact Governance (n = 5)

- **Study directory:** `org_frontier/studies/algorithmic_water_basin_allocation_n5/`
- **Date:** 2026-12-18
- **System size:** `n = 5` binary nodes (`2^5 = 32` states, `26` multi-node candidate complexes `|S| >= 2`)
- **Pinned software:** PyPhi `b78d0e342` (IIT 4.0 `pyphi.new_big_phi.sia`), `77` package `.py` files untouched on disk (SHA-256 recorded before and after execution).

## 1. Institutional Model Specification

We model a five-actor river-basin water allocation and interstate compact governance system:

| Index | Label | Institutional Role |
|---|---|---|
| `0` | `U` | Upstream Farmers (upstream irrigation demand / withdrawal) |
| `1` | `D` | Downstream Cities (downstream municipal demand / intake) |
| `2` | `A` | Automated Hydrologic Allocation Model (sensor-and-dispatch engine) |
| `3` | `B` | Basin Compact Authority (legal compact commission and enforcement) |
| `4` | `E` | Environmental Trust / Steward (instream-flow holder with ecological veto) |

### Control Parameters
- **`g in [0, 1]` (algorithmic allocation weight):** Extent to which automated model `A` mediates and gates water allocation between basin users (`U`, `D`), compact authority `B`, and environmental steward `E`.
- **`f in [0, 1]` (compact/steward veto):** Extent to which the Basin Compact Authority `B` and Environmental Trust `E` can override or constrain `A`'s allocations using user and ecological feedback.
- **`rule in {AND, XOR, MAJ}`:** Local integration gate `op(rule, bits)`:
  - `AND`: `1.0` iff all input bits are `1`, else `0.0`.
  - `XOR`: parity (`sum(bits) % 2`).
  - `MAJ`: for 3 inputs, `1.0` iff `sum(bits) >= 2` else `0.0`; for 2 inputs, unbiased linear average `0.5 * (b0 + b1)`.
- **`eps in (0, 0.5]` (channel noise):** Applied symmetrically to every node's raw activation `q_i(s)`:
  `P(X_i' = 1 | s) = eps + (1 - 2 * eps) * q_i(s)`.

### State-by-Node Transition Equations
For state `s = (U, D, A, B, E) in {0, 1}^5`:
- `q_U(s) = (1 - g) * op(D, B) + g * ((1 - f) * A + f * op(A, B))`
- `q_D(s) = (1 - g) * op(U, B) + g * ((1 - f) * A + f * op(A, B))`
- `q_A(s) = g * ((1 - f) * op(A, B) + f * op(U, D, E)) + (1 - g) * 0.5`
- `q_B(s) = g * ((1 - f) * op(A, B) + f * op(A, E)) + (1 - g) * op(U, D, E)`
- `q_E(s) = (1 - g) * op(U, D) + g * ((1 - f) * B + f * op(U, D, B))`

By construction, the TPM is exactly invariant under the user-mirror permutation `U <-> D` for all `(g, f, rule, eps)`.

## 2. Experimental Grid & Exact IIT-4.0 Protocol

- **Main `(g, f)` grid at `eps = 0.05`:** 13 points × 3 rules = **39 networks**:
  - Corners (4): `(0.0, 0.0)`, `(0.0, 1.0)`, `(1.0, 0.0)`, `(1.0, 1.0)`
  - Boundary midpoints (4): `(0.0, 0.5)`, `(0.5, 0.0)`, `(1.0, 0.5)`, `(0.5, 1.0)`
  - Lock-in path along `f = 0.0` (2): `(0.25, 0.0)`, `(0.75, 0.0)`
  - Veto recovery path along `g = 1.0` (2): `(1.0, 0.25)`, `(1.0, 0.75)`
  - Interior center (1): `(0.5, 0.5)`
- **Noise sweep:** 2 anchors `(1.0, 1.0)` and `(0.5, 1.0)` × 3 rules × 5 noise levels `eps in {0.01, 0.05, 0.15, 0.30, 0.50}` = **30 cells** (24 additional unique networks beyond `eps = 0.05`).
- **Exact computation:** For every network, construct an explicit structural connectivity matrix `cm` from the non-constant TPM dependencies, and evaluate exact `pyphi.new_big_phi.sia(Subsystem(net, state, subset))` across all `32` states and all `26` multi-node subsets (`|S| >= 2`) — **832 exact `sia()` calls per network**. Clamped `Phi = max(0.0, float(sia.phi))` is used for complex competition (with `1e-12` tie tolerance); raw negative `sia.phi` values are logged separately for the PyPhi 4.0 upstream audit.

## 3. Pre-Registered Hypotheses (H1–H6)

- **H1 (Algorithmic Lock-In & Stakeholder Expulsion at `g = 1.0, f = 0.0`):** Under full algorithmic allocation without compact/steward veto `(g = 1.0, f = 0.0)`, the algorithmic-authority dyad `{A, B}` uniquely wins the complex competition in `>= 80%` of positive-`Phi` states across all three rules (`AND`, `XOR`, `MAJ`), expelling upstream farmers `U`, downstream cities `D`, and environmental steward `E` to `0.0%` inclusion, with whole-system clamped `mean Phi_5 = 0.0` bits.
- **H2 (Stakeholder Recovery Under Full Compact/Steward Veto at `g = 1.0, f = 1.0`):** Restoring full compact/steward veto `(g = 1.0, f = 1.0)` recovers water-user (`U`, `D`) and environmental steward (`E`) inclusion to `>= 50%` of positive-`Phi` states across all three rules (`AND`, `XOR`, `MAJ`).
- **H3 (Decoupled Boundary & Rule-Dependent 5-Node Integration):** At `g = 0.0`, `A` inclusion is `0.0%` and `mean Phi_5 = 0.0` bits across all rules; under full veto `(g = 1.0, f = 1.0)` and in the hybrid interior `(g = 0.5, f = 1.0)`, `XOR` achieves strictly positive whole-system `mean Phi_5 > 0.05` bits and a strictly higher unique 5-node `{U, D, A, B, E}` complex win rate than both `AND` and `MAJ`.
- **H4 (Rule Ordering of Whole-System Integration `Phi_5`):** Across the 13-point main `(g, f)` grid at `eps = 0.05`, main-grid mean clamped `Phi_5` strictly orders `XOR > AND > MAJ`.
- **H5 (Monotonic Noise Decay to Zero):** Across both noise-sweep anchors `(1.0, 1.0)` and `(0.5, 1.0)` and all three rules (`AND`, `XOR`, `MAJ`), mean clamped `Phi_5` is monotonically non-increasing (within `1e-9` numerical tolerance) as `eps` increases over `{0.01, 0.05, 0.15, 0.30, 0.50}`, collapsing to `0.000000` bits at `eps = 0.50`.
- **H6 (PyPhi 4.0 Upstream Audit on `n = 5` Networks):** Systematic probing of pinned PyPhi `b78d0e342` on this study's `n = 5` networks reproduces at least 6 concrete upstream defects with exact `file:line` references and minimal reproducers, including: (1) `cm=None` slowdown on `n = 5`, (2) negative raw `sia.phi` values, (3) `sbn2sbs -> sbs2sbn` round-trip drift mutating `infer_cm()`, (4) `_cut_matrices(5, symmetric=True)` yielding asymmetric cut matrices, (5) `NullPhiStructure` missing `.node_indices`, (6) `maximal_complex()` singletons and/or `U <-> D` symmetry breaks, and (7) `conditionally_independent()` `ValueError` / `StateUnreachableError` pickle message doubling.

## 4. Controls (C1–C3)

- **C1 (Decoupled Node Control):** At `g = 0.0`, `A` has zero edges in `cm`; verify `A` inclusion is `0.0%` and whole-system `Phi_5 = 0.0` across all 32 states and all 3 rules.
- **C2 (Permutation / Mirror Symmetry Control):** Verify exact TPM invariance under `U <-> D` swap (`max |TPM - TPM_swapped| == 0.0`) and test invariance of `sia.phi` and complex winners under `U <-> D` swap and full index reversal `(0,1,2,3,4) -> (4,3,2,1,0)` on anchors `(1.0, 1.0)` and `(0.5, 1.0)` across all 3 rules (reporting any PyPhi tie-breaker symmetry breaks honestly).
- **C3 (Maximum Noise Collapse Control):** At `eps = 0.50`, verify `Phi_5 = 0.0` and all 26 multi-node subsystem `Phi = 0.0` across all 32 states and all 3 rules.
