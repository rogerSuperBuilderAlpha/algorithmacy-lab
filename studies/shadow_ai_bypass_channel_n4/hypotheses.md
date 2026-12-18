# Pre-Registered Hypotheses: Shadow AI & Unauthorized Bypass Channel (`n = 4`)

**Study ID:** `shadow_ai_bypass_channel_n4`  
**Date:** 2026-12-18  
**Branch:** `study/dec18-shadow-ai-bypass-n4`  
**Instrument:** Exact IIT 4.0 `pyphi.new_big_phi.sia()` (PyPhi pinned commit `b78d0e342`, `PROGRESS_BARS = False`, `PARALLEL = False`, max `--jobs 2`).  
**Status:** Pre-registered prior to executing any PyPhi computation.

---

## 1. Research Question

When a human operator `H` inside a formal organizational triad `{H, A_official, O}` adopts an unsanctioned "shadow AI" tool `A_shadow` that feeds organizational outcomes `O` directly while bypassing `A_official`'s oversight/audit loop:

1. When does shadow AI adoption fracture institutional integrated information (`Phi_s`)?
2. At what adoption threshold is `A_official` causally expelled from the main complex?
3. Does bringing `A_shadow` under partial or full read-only audit visibility (`v in [0, 1]`) by `A_official` restore or further degrade `Phi_s`?

---

## 2. Formal Model Specification

### Nodes (4 binary units, little-endian state index `s = H + 2*A_off + 4*A_sh + 8*O`)
- `0: H` — Human operator
- `1: A_official` — Sanctioned official AI with institutional oversight/audit loop
- `2: A_shadow` — Unsanctioned shadow AI tool adopted by `H` (receives no incoming edge from `A_official`)
- `3: O` — Organizational outcome / decision node

### Logic Rules `R in {MAJ, OR, AND, XOR}`
For binary input tuple `x`:
- `AND(x) = 1` iff all inputs are `1`
- `OR(x) = 1` iff at least one input is `1`
- `XOR(x) = sum(x) mod 2`
- `MAJ(x)`: for 3 inputs, `1` iff `sum(x) >= 2`; for 2 inputs `(a, b)`, exact symmetric voter rule `(a + b) / 2` (`0` on `(0,0)`, `1` on `(1,1)`, `0.5` on ties)

### Parameter Sweep
- Shadow bypass adoption strength: `p_shadow in {0.0, 0.25, 0.5, 0.75, 1.0}` (5 levels)
- Official audit visibility into `A_shadow`: `v in {0.0, 0.25, 0.5, 0.75, 1.0}` (5 levels)
- Logic rule: `R in {MAJ, OR, AND, XOR}` (4 rules)
- Symmetric channel flip noise: `eps in {0.0, 0.05, 0.15}` (3 levels)
- **Total unique networks:** `5 x 5 x 4 x 3 = 300` networks, evaluated across all `16` states and all `11` multi-node candidate complexes (`300 x 16 x 11 = 52,800` exact `sia()` calls in the primary sweep, plus controls).

### Exact State-by-Node Transition Probabilities
Pre-noise activation probabilities `q_i(H, A_off, A_sh, O)`:
1. `q_H    = (1 - p_shadow) * R(A_off, O) + p_shadow * R(A_sh, O)`
2. `q_Aoff = (1 - v) * R(H, O) + v * R(H, O, A_sh)`
3. `q_Ash  = p_shadow * R(H, O)`
4. `q_O    = (1 - p_shadow) * R(H, A_off) + p_shadow * R(H, A_sh)`

Uniform symmetric flip noise `eps` applied to each node independently:
`P(X_i(t+1) = 1 | x(t)) = (1 - eps) * q_i(x(t)) + eps * (1 - q_i(x(t)))`.

### Primary Observables
- **Clamped full-system integration:** `Phi_4 = max(0.0, sia(full_4_node).phi)`, averaged over all 16 states (excluding `StateUnreachableError` states at `eps = 0.0`, which are logged separately).
- **Winning complex & `Phi_win`:** For each reachable state `s`, the multi-node subset `S subseteq {0,1,2,3}` (`|S| >= 2`) maximizing clamped `Phi_s(S, s)` (ties broken deterministically by largest cardinality, then lexicographic node tuple; ties logged).
- **Node inclusion probabilities:** `P(node in complex)` = fraction of reachable states with `Phi_win > 0` in which `node` belongs to the winning complex.
- **MIP cut profile:** Distribution of minimum information partition (MIP) cuts on the full 4-node system.

---

## 3. Pre-Registered Falsifiable Hypotheses (H1–H6)

- **H1 (Boundary Decoupling & Full Bypass Expulsion):**
  At `p_shadow = 0.0, v = 0.0`, `Phi_4 = 0.0` across all rules and noise levels, and `P(A_shadow in complex) = 0.0%`. Conversely, at `p_shadow = 1.0` (for every `v in [0, 1]`), `A_official` has zero outgoing causal effect, so `Phi_4 = 0.0` and `P(A_official in complex) = 0.0%` across all rules and noise levels.

- **H2 (U-Shaped Integration Valley under Intermediate Shadow Adoption):**
  At `v = 0.0` and positive noise (`eps in {0.05, 0.15}`), intermediate shadow adoption (`p_shadow = 0.5`) produces strictly lower mean winning-complex `Phi_win` than both `p_shadow = 0.0` and `p_shadow = 1.0` for all four logic rules (`MAJ, OR, AND, XOR`).

- **H3 (Rule Hierarchy of 4-Node Institutional Integration):**
  Pooled over the interior coupled regime (`p_shadow in {0.25, 0.5, 0.75}`, `v in [0, 1]`, `eps in {0.05, 0.15}`), mean full-system `Phi_4` satisfies the strict ordering `XOR > AND > OR > MAJ`, with `XOR >= 2.0 * MAJ`.

- **H4 (Audit Visibility Diverges by Logic Rule):**
  In the partial-adoption regime (`p_shadow in {0.25, 0.5, 0.75}`, `eps in {0.05, 0.15}`), raising official audit visibility from `v = 0.0` to `v = 1.0` increases mean `Phi_4` for `XOR` by at least `+20%` (by closing the 4-node `A_shadow -> A_official -> {H, O}` parity loop), while failing to increase (`<= 0%` change) mean `Phi_4` for both `MAJ` and `OR`.

- **H5 (Official AI Expulsion Threshold & Partial Audit Rescue):**
  At `v = 0.0, eps = 0.05`, `P(A_official in complex)` decreases monotonically with `p_shadow` and drops below `50%` by `p_shadow = 0.5` across all four rules; raising visibility to `v = 1.0` at `p_shadow = 0.5, eps = 0.05` increases mean `P(A_official in complex)` (averaged across the 4 rules) by at least `+10` percentage points.

- **H6 (Read-Only Audit Insufficiency at Full Bypass & Zero-Noise Unreachability):**
  At `p_shadow = 1.0`, increasing `v` from `0.0` to `1.0` produces `0.0` change in `Phi_4` (remains `0.0`) and `0.0` change in `P(A_official in complex)` across all rules and noise levels. Additionally, `eps = 0.0` produces `StateUnreachableError`s in PyPhi on boundary/deterministic networks, whereas `eps = 0.05` eliminates `StateUnreachableError`s completely (`0` errors).

---

## 4. Controls (C1–C3)

- **C1 (TPM, Symmetry, and Connectivity Exactness):** All 300 TPMs have valid probabilities in `[0, 1]` with zero NaNs/Infs; the `(p_shadow=0, v=0)` triad `{H, A_official, O}` is exactly isomorphic to the `(p_shadow=1, v=0)` triad `{H, A_shadow, O}`; and inferred connectivity matrices match the theoretical wiring (`A_shadow -> A_official` iff `v > 0`; `A_official -> {H, O}` iff `p_shadow < 1`).
- **C2 (Node-Relabeling Invariance):** On a stratified 16-network coupled sample (4 rules x 2 noise levels x 2 `(p_shadow, v)` points), permuting node labels `(0,1,2,3) -> (2,0,3,1)` preserves clamped `max(0, sia.phi)` within `1e-9` across all 16 states (256 state checks). Raw unclamped `sia.phi` asymmetries are logged separately for the PyPhi audit.
- **C3 (Null Independence & Read-Only PyPhi Integrity):** A 4-node fully independent network (`P = 0.5`) yields `Phi_s = 0.0` on all 16 states and all 11 multi-node subsets. SHA-256 digests of all 77 `.py` files in `site-packages/pyphi/` are recorded before and after the run to verify `0/77` files modified.

---

## 5. PyPhi 4.0 Upstream Defect Audit Plan

During and after the experiment, we will inspect `/workspace/obgs-venv/lib/python3.13/site-packages/pyphi/` (strictly read-only) and record exact `file:line` references and minimal standalone reproducers for:
1. Negative raw `sia.phi` values returned by `pyphi.new_big_phi.sia()`.
2. Raw (unclamped) `sia.phi` node-relabeling asymmetries under identical permuted TPMs.
3. `StateUnreachableError` occurrences at `eps = 0.0`, `StateUnreachableError` pickle-doubling (`exceptions.py`), and whether `VALIDATE_SUBSYSTEM_STATES = False` is bypassed by `_backward_tpm` (`subsystem.py`, `tpm.py`).
4. `_cut_matrices(4, symmetric=True)` returning asymmetric cut matrices (`partition.py`).
5. `NullSystemIrreducibilityAnalysis.to_json()` and `jsonify.dumps(sia)` tie-dropping behavior (`new_big_phi/__init__.py`, `jsonify.py`).
6. Dead-code `GENERAL` partition filtering (`new_big_phi/__init__.py`).
7. `copy.deepcopy(Subsystem)` stripping `ExplicitTPM` subclassing.
8. Disclosure of the unused `/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py` stub in `FINDINGS.md`.
