# Pre-Registered Hypotheses: Stubborn Minority / Dissenting Anchor in a 5-Node Committee (`minority_dissent_anchor_n5`)

- **Study ID:** `minority_dissent_anchor_n5`
- **Branch:** `study/dec18-minority-dissent-n5`
- **Instrument:** Exact IIT 4.0 `pyphi.new_big_phi.sia()` (PyPhi `1.2.1.dev1470+gb78d0e342`, `PROGRESS_BARS = False`, `PARALLEL = False`)
- **Pre-registration rule:** Committed to `study/dec18-minority-dissent-n5` before executing any PyPhi computation for this study.

---

## 1. Research Question

In a 5-node human–AI–outcome committee `(H1, H2, A, O, D)` where `{H1, H2, A, O}` are four adaptive committee nodes and `D` is a fifth dissenting or anchor member, does a stubborn or contrarian minority raise whole-system integrated information `Φ_s` (breaking groupthink), or does stubbornness cause `D` to be causally partitioned out of the main complex as a detached singleton `{D}`?

---

## 2. Exact Formal Model (`n = 5`)

Five binary nodes ordered `(0, 1, 2, 3, 4) = (H1, H2, A, O, D)`, evaluated over all `2^5 = 32` full states `x = (x_H1, x_H2, x_A, x_O, x_D) ∈ {0, 1}^5` in PyPhi LOLI state indexing (`idx = x_0 + 2 x_1 + 4 x_2 + 8 x_3 + 16 x_4`).

### 2.1 Base Boolean Rules `r ∈ {MAJ, XOR, AND}`
For any non-empty bit tuple `b`:
- `MAJ(b)`: `1.0` if `sum(b) > len(b)/2`, `0.0` if `sum(b) < len(b)/2`, `0.5` on exact tie.
- `XOR(b)`: `float(sum(b) % 2)`.
- `AND(b)`: `1.0` if `all(b)` else `0.0`.

### 2.2 Adaptive Committee Core `{H1, H2, A, O}` and Outgoing Influence `w ∈ {0.0, 0.5, 1.0}`
Base committee neighborhoods:
- `N_core(H1) = {H2, O}`
- `N_core(H2) = {H1, O}`
- `N_core(A)  = {H1, H2}`
- `N_core(O)  = {H1, H2, A}`

For each adaptive node `i ∈ {H1, H2, A, O}`, outgoing influence `w ∈ {0.0, 0.5, 1.0}` mixes the committee-only update with the `D`-inclusive update:
```
g_i(x) = (1 - w) * f_r(x[N_core(i)]) + w * f_r(x[N_core(i) ∪ {D}])
```
- At `w = 0.0`, `D` has zero outgoing causal edges into `{H1, H2, A, O}`.
- At `w = 1.0`, `D` participates fully in every adaptive node's rule evaluation.

### 2.3 Fifth Node `D`: Three Dissent Modes × Stubbornness `s ∈ {0.0, 0.5, 1.0}`
Let `m_comm(x) = f_r(x_H1, x_H2, x_A)` be the committee consensus signal observed by `D`.
1. **`self_loop_anchor`** (stubborn self-loop / inertial anchor):
   `g_D(x) = s * x_D + (1 - s) * m_comm(x)`
   (At `s = 0.0`: adaptive conformist; at `s = 1.0`: pure self-loop `D' = D` with zero incoming committee edges.)
2. **`constant_anchor`** (stubborn constant-pole anchor):
   `g_D(x) = s * 1.0 + (1 - s) * m_comm(x)`
   (At `s = 0.0`: adaptive conformist; at `s = 1.0`: fixed constant `D' = 1` with zero incoming edges from committee or self.)
3. **`contrarian`** (anti-majority / inverted red-teamer):
   `g_D(x) = s * (1.0 - m_comm(x)) + (1 - s) * m_comm(x)`
   (At `s = 0.0`: adaptive conformist; at `s = 0.5`: maximally noisy `0.5` coin; at `s = 1.0`: deterministic red-teamer `D' = NOT m_comm(x)`.)

At `s = 0.0`, all three modes coincide with the **adaptive conformist baseline** (`D' = m_comm(x)`).

### 2.4 Symmetric Noise and Parameter Grid
Symmetric bit-flip noise `eps` maps every node activation probability to:
```
P(X_i' = 1 | x) = eps + (1 - 2 * eps) * g_i(x)
```
- **Primary grid (`eps = 0.05`):**
  - Adaptive conformist baseline (`s = 0.0`): `3 rules × 3 w = 9` unique networks.
  - Dissenting modes (`3 modes × s ∈ {0.5, 1.0} × 3 rules × 3 w`): `54` unique networks.
  - Total primary grid: **63 unique `n = 5` networks** (`63 × 32 × 26 = 52,416` exact `sia()` calls across all 26 subsets of size `k ∈ {2, 3, 4, 5}`).
- **Deterministic corner slice (`eps = 0.0, w = 1.0`):**
  - `s = 0.0` conformist (3 rules) + `s = 1.0` across 3 modes (9 networks) = **12 deterministic `n = 5` networks** (`up to 9,984` `sia()` calls, capturing `StateUnreachableError` behavior at `eps = 0.0`).
- **Grand total:** **75 unique `n = 5` networks**.

### 2.5 Primary Observables
All primary metrics use clamped `Φ = max(0.0, float(sia.phi))` (while recording raw unclamped `sia.phi` for the PyPhi defect audit):
- `Φ_5`: mean whole-system `Φ` of `{H1, H2, A, O, D}` across all 32 states.
- `Φ*`: mean winning-complex `Φ` across all 32 states, where `C*(x) = argmax_{S, |S|≥2} Φ(S, x)` (tie-broken by largest `|S|`, then lexicographically smallest tuple `S`; `C*(x) = ∅` if `max Φ ≤ 1e-12`).
- `P(D ∈ C*)`: fraction of states with `Φ* > 0` in which `D` belongs to the winning complex `C*(x)`.
- `P(|C*| = 5)`: fraction of all 32 states in which the full 5-node committee is the winning complex.
- `MIP_D_isolated`: fraction of positive-`Φ_5` (or zero-`Φ_5`) states whose minimum information partition separates singleton `{D}` from `{H1, H2, A, O}`.

---

## 3. Six Falsifiable Pre-Registered Hypotheses (H1–H6)

- **H1 (Unidirectional Isolation Law):** Whenever `w = 0.0` (any mode, any `s`, any rule), OR `s = 1.0` under `constant_anchor` or `self_loop_anchor` (any `w`, any rule), OR `s = 0.5` under `contrarian` (any `w`, any rule) at `eps = 0.05` (36 isolated networks total), whole-system integration collapses to `max Φ_5 ≤ 1e-9` and `D` is strictly excluded from every positive-`Φ` winning complex (`P(D ∈ C*) = 0.0`).
  - *Falsification:* Refuted if any isolated network has `max Φ_5 > 1e-9` or any state has `Φ* > 0` with `D ∈ C*`.

- **H2 (Contrarian Red-Teamer Preserves Whole-System Integration):** At full coupling `(w = 1.0, s = 1.0, eps = 0.05)`, the deterministic `contrarian` red-teamer achieves pooled `mean Φ_5 > 0.01` bits across `{MAJ, XOR, AND}` AND retains at least `90%` of the adaptive conformist baseline `mean Φ_5(w = 1.0, s = 0.0, eps = 0.05)`.
  - *Falsification:* Refuted if pooled `contrarian` `mean Φ_5 ≤ 0.01` bits OR `mean Φ_5(contrarian, s=1) < 0.90 × mean Φ_5(conformist, s=0)`.

- **H3 (V-Shaped Contrarian Dip vs. Monotonic Stubborn Decay):** At `(w = 1.0, eps = 0.05)` pooled across `{MAJ, XOR, AND}`:
  1. `contrarian` exhibits a strict V-shape in `mean Φ_5` across `s ∈ {0.0, 0.5, 1.0}`: `Φ_5(0.5) = 0.0 < min(Φ_5(0.0), Φ_5(1.0))`.
  2. Both `constant_anchor` and `self_loop_anchor` decay strictly monotonically: `Φ_5(0.0) > Φ_5(0.5) > Φ_5(1.0) = 0.0`.
  - *Falsification:* Refuted if either (1) or (2) fails on pooled `mean Φ_5`.

- **H4 (Self-Loop Memory Out-Integrates Constant Anchor at Intermediate Stubbornness):** At `(s = 0.5, w = 1.0, eps = 0.05)` pooled across `{MAJ, XOR, AND}`, `self_loop_anchor` achieves strictly higher `mean Φ_5` AND strictly higher `P(D ∈ C*)` than `constant_anchor`.
  - *Falsification:* Refuted if either `mean Φ_5(self_loop_anchor) ≤ mean Φ_5(constant_anchor)` OR `P(D ∈ C*)(self_loop_anchor) ≤ P(D ∈ C*)(constant_anchor)`.

- **H5 (Loud Stubborn External Anchor Degrades Committee Winning `Φ*`):** When `D` is fully stubborn (`s = 1.0, eps = 0.05`) and causally excluded from the committee complex, raising its outgoing influence from `w = 0.0` to `w = 1.0` strictly lowers pooled committee winning `mean Φ*` for BOTH `constant_anchor` and `self_loop_anchor`.
  - *Falsification:* Refuted if `mean Φ*(w = 1.0) ≥ mean Φ*(w = 0.0)` for either `constant_anchor` or `self_loop_anchor` at `(s = 1.0, eps = 0.05)`.

- **H6 (Rule Ordering on Whole-System Integration):** Pooled across all 27 non-isolated networks at `eps = 0.05` (where `w > 0` and `D` has non-zero incoming coupling), whole-system integration obeys `mean Φ_5(XOR) > mean Φ_5(AND) > mean Φ_5(MAJ)`.
  - *Falsification:* Refuted if this strict inequality fails.

---

## 4. Controls (C1–C3)

- **C1 (TPM Bounds & Zero-Edge Structural Invariance):** Every generated `(32, 5)` TPM has exact shape `(32, 5)`, finite entries in `[0, 1]` (`[eps, 1 - eps]` for `eps > 0`); at `w = 0.0` all adaptive nodes have `max |P(i'|x_D=1) - P(i'|x_D=0)| == 0.0`; at `s = 1.0` for `constant_anchor` and `self_loop_anchor`, `P(D'=1|x)` is invariant to `(x_H1, x_H2, x_A, x_O)`.
- **C2 (`H1 ↔ H2` Relabeling Symmetry):** Swapping node indices `0 ↔ 1` in TPM and state preserves clamped `Φ_5` within `1e-9` across all 32 states on a representative set of non-isolated networks (raw unclamped asymmetries are logged separately for the PyPhi defect audit).
- **C3 (Determinism & Read-Only PyPhi Integrity):** Repeated exact `sia()` evaluation reproduces bit-identical `Φ_5` and `Φ*` (`max |Δ| == 0.0`), and SHA-256 checksums of all 77 `.py` files in `/workspace/obgs-venv/lib/python3.13/site-packages/pyphi/` are unchanged before and after execution (`0/77` modified).

---

## 5. PyPhi 4.0 Upstream Defect Audit Plan (Read-Only)

During and after the experiment, inspect `/workspace/obgs-venv/lib/python3.13/site-packages/pyphi/` strictly read-only (never modifying any file on disk) and log exact `file:line` references, empirical counts, and minimal reproducers for:
1. Negative raw `sia.phi` values returned by `pyphi.new_big_phi.sia()`.
2. Raw unclamped `sia.phi` relabeling asymmetries under exact `H1 ↔ H2` permutation.
3. `StateUnreachableError` occurrences on the `eps = 0.0` slice + pickle/unpickle argument doubling (`pyphi/exceptions.py`).
4. `_cut_matrices(5, symmetric=True)` asymmetry rate (`pyphi/partition.py`).
5. `VALIDATE_SUBSYSTEM_STATES = False` bypass in `Subsystem._backward_tpm` / `tpm.py` on unreachable `eps = 0.0` states.
6. `NullSystemIrreducibilityAnalysis.to_json()` (`KeyError: '_ties'`) and `jsonify.dumps(sia)` tie-dropping warnings.
7. Dead-code `GENERAL` partition filtering (`pyphi/new_big_phi/__init__.py`) and `copy.deepcopy(Subsystem)` `ExplicitTPM` subclass stripping.
8. Any newly observed `n = 5` defects encountered during execution, plus explicit disclosure of the unused `/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py` stub.
