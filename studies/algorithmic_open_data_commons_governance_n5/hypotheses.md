# Pre-Registered Hypotheses: Algorithmic Data Commons & Federated Stewardship (n = 5)

**Study directory:** `studies/algorithmic_open_data_commons_governance_n5/`  
**Date pre-registered:** 2026-12-18 (committed prior to any PyPhi execution)  
**Instrument:** Exact IIT 4.0 (`pyphi.new_big_phi.sia`), PyPhi pinned commit `b78d0e342` (Python 3.13, `/workspace/obgs-venv/bin/python`).  
**Environment disclosure:** `graphillion` is stubbed in this environment (unused by whole-system `sia`, which never invokes `relations`/`setset`). `site-packages/pyphi/` is never modified; SHA-256 of all 77 `pyphi/**/*.py` files is verified before and after all runs.

---

## 1. System Definition (`n = 5`)

We model an algorithmic data commons with five binary nodes `x = (C1, C2, S, A, R) ∈ {0, 1}^5`:

| Index | Label | Role | State `1` meaning |
|---:|---|---|---|
| 0 | `C1` | Data Contributor 1 | Active deposit / consent signal |
| 1 | `C2` | Data Contributor 2 | Active deposit / consent signal |
| 2 | `S` | Human Steward | Commons trustee oversight / endorsement |
| 3 | `A` | Automated Access/Privacy Gatekeeper | Algorithmic policy / differential-privacy API grant |
| 4 | `R` | Downstream Researcher | Validated research output / usage feedback |

### Coordination Rules (`rule ∈ {AND, XOR, MAJ}`)

For a set of `k ∈ {2, 3}` binary inputs `b_1, ..., b_k`:
- `AND`: `1` iff `sum(b) == k`
- `XOR`: `sum(b) mod 2`
- `MAJ`: `1` iff `sum(b) >= k / 2` (weak majority `OR` for `k = 2`; standard majority `>= 2` for `k = 3`)

### Parameterized Transition Equations

Two continuous governance parameters control the network:
- **Gatekeeper centralization** `g ∈ [0, 1]`: shifts access authority and feedback loops from human steward `S` to automated gatekeeper `A`.
- **Contributor peer-federation** `f ∈ [0, 1]`: activates peer-to-peer contributor coordination (`C1 ↔ C2`) and federated cross-coupling with `R`, `S`, and `A`.

For each node `i`, the noiseless activation probability `mu_i(x) ∈ [0, 1]` is:

- `mu_C1(x) = (1 - g)(1 - f) * S + g(1 - f) * C1 + (1 - g)f * op3(C2, S, R) + g*f * op2(C2, R)`
- `mu_C2(x) = (1 - g)(1 - f) * S + g(1 - f) * C2 + (1 - g)f * op3(C1, S, R) + g*f * op2(C1, R)`
- `mu_S(x)  = (1 - g) * op3(C1, C2, R) + g(1 - f) * S + g*f * op3(C1, C2, A)`
- `mu_A(x)  = g(1 - f) * R + g*f * op3(C1, C2, R) + (1 - g) * op2(S, A)`
- `mu_R(x)  = g(1 - f) * A + g*f * op3(C1, C2, A) + (1 - g)(1 - f) * S + (1 - g)f * op3(C1, C2, S)`

With symmetric bit-flip noise `eps ∈ (0, 0.5]`, each node's conditional state-by-node transition probability is:
`P(X_i(t+1) = 1 | X(t) = x) = (1 - eps) * mu_i(x) + eps * (1 - mu_i(x))`.

By construction, every network in this family is **strictly invariant under the mirror permutation `C1 ↔ C2`** (`(1, 0, 2, 3, 4)`). Every `pyphi.Network` is constructed with its exact analytically derived minimal connectivity matrix `cm` (an edge `i -> j` is present iff `mu_j` depends on `x_i`).

---

## 2. Experimental Grid & Controls

1. **Main 2D grid (`eps = 0.05`)**:
   - Full `3 × 3` grid `g ∈ {0.0, 0.5, 1.0} × f ∈ {0.0, 0.5, 1.0}` (9 points)
   - Plus 4 intermediate slices: `(g, f) ∈ {(0.25, 0.5), (0.75, 0.5), (0.5, 0.25), (0.5, 0.75)}`
   - Total: **13 `(g, f)` points × 3 rules (`AND`, `XOR`, `MAJ`) = 39 main-grid networks**, evaluated across all `2^5 = 32` binary states for exact whole-system `Φ_5`, and across all 26 non-singleton subsystems (sizes `2..5`) on the 9 core `3 × 3` grid points (27 networks × 32 states × 26 subsystems = 22,464 exact `sia` evaluations) to identify maximal complexes and node inclusion rates.
2. **Noise sweep**:
   - 4 anchor regimes `(g, f) ∈ {(1.0, 0.0), (0.0, 0.0), (0.5, 0.5), (0.5, 1.0)}` × 3 rules × 5 noise levels `eps ∈ {0.01, 0.05, 0.15, 0.30, 0.50}` (48 additional networks beyond `eps = 0.05`, all 32 states for whole-system `Φ_5`).
3. **Controls**:
   - **C1 (Decoupled node)**: At `(g = 1.0, f = 0.0, eps = 0.05)` across all 3 rules, `C1`, `C2`, and `S` are decoupled self-loops; whole-system clamped `Φ_5` must equal `0.0` bits on all 32 states.
   - **C2 (Mirror / node-relabeling symmetry `C1 ↔ C2`)**: Verify exact TPM invariance (`max |TPM - TPM_swapped| == 0.0`) on all interior and corner anchor networks, and test whether PyPhi 4.0's `sia.phi` and `maximal_complex()` preserve `C1 ↔ C2` mirror symmetry on `n = 5`.
   - **C3 (`eps = 0.50` noise collapse)**: At `eps = 0.50`, all 4 anchor regimes × 3 rules × 32 states must collapse to `Φ_5 = 0.0` bits.

---

## 3. Pre-Registered Falsifiable Hypotheses

- **H1 (Centralized Gatekeeper Exclusion of Commons):** At `(g = 1.0, f = 0.0, eps = 0.05)`, across all 3 rules (`AND`, `XOR`, `MAJ`), the automated gatekeeper–researcher dyad `{A, R}` uniquely wins `100%` of positive-`Φ` states, while `C1`, `C2`, and `S` each have `0.0%` maximal-complex inclusion and whole-system `Φ_5 = 0.0` bits on all 32 states.
- **H2 (Federation Under Full Gatekeeper Still Excludes Human Steward `S`):** At `(g = 1.0, f = 1.0, eps = 0.05)`, across all 3 rules (`AND`, `XOR`, `MAJ`), contributors `C1` and `C2` each recover to `>= 50%` any-winner maximal-complex inclusion, while human steward `S` remains excluded (`0.0%` inclusion) and whole-system `Φ_5 = 0.0` bits on all 32 states.
- **H3 (Hybrid Interior Peak for 5-Node Integration `Φ_5`):** Across the 13-point main grid at `eps = 0.05`, for all 3 rules (`AND`, `XOR`, `MAJ`), mean clamped `Φ_5 = 0.0` bits at all boundary points `g ∈ {0.0, 1.0}`, and achieves its global maximum strictly in the hybrid interior (`0 < g < 1, f > 0`), with `max Φ_5 > 0.01` bits in at least 2 of 3 rules.
- **H4 (Rule Ordering of 5-Node Integration):** Averaged over the 13-point main grid at `eps = 0.05`, mean clamped whole-system `Φ_5` strictly obeys `XOR > AND > MAJ`.
- **H5 (Monotonic Noise Decay to Zero):** Across `eps ∈ {0.01, 0.05, 0.15, 0.30, 0.50}` on both interior anchor regimes `(0.5, 0.5)` and `(0.5, 1.0)`, mean clamped `Φ_5` is monotonically non-increasing (within `1e-9` tolerance) and reaches `0.0` bits at `eps = 0.50` for all 3 rules (`AND`, `XOR`, `MAJ`).
- **H6 (`n = 5` PyPhi 4.0 Upstream Audit):** Auditing pinned PyPhi `b78d0e342` during this `n = 5` study will empirically reproduce at least 5 distinct upstream PyPhi 4.0 issues (logged in `results/pyphi_audit.json` with exact `file:line` and minimal reproducers), including:
  1. `cm=None` vs exact minimal `cm` slowdown `>= 10×` on `n = 5`,
  2. negative raw `sia.phi` values (`< 0.0`) on `n = 5` subsystems,
  3. `C2` mirror-symmetry (`C1 ↔ C2`) or relabeling discrepancies in `sia.phi` / `maximal_complex()`,
  4. `sbn2sbs -> sbs2sbn` round-trip floating-point drift injecting false edges into `infer_cm()`,
  5. additional API/edge-case bugs (`ExplicitTPM.conditionally_independent()`, `maximal_complex()` 1-node singletons, `NullPhiStructure` missing `.node_indices`, etc.).
