# Pre-Registered Hypotheses: `veto_cascade_chain_n4`

**Study:** Serial Veto Gate Cascade vs. Parallel Approval vs. Override Escalation (`n = 4`)
**Branch:** `study/dec18-veto-cascade-n4`
**Date:** 2026-12-18
**Instrument:** Exact IIT 4.0 `pyphi.new_big_phi.sia()` (pinned PyPhi `b78d0e342`, `PARALLEL = False`, `PROGRESS_BARS = False`)

---

## 1. Research Question & System Definition

Institutional approval pipelines increasingly embed an algorithmic screening or veto gate `A` alongside human reviewers `H1` and `H2` to govern an organizational outcome `O`. Does placing an AI veto midstream in a serial cascade create a causal bottleneck that expels the upstream human `H1` from the system's integrated core, how does a serial cascade compare to parallel unanimous approval, and does granting downstream human `H2` tunable override power `α ∈ [0, 1]` restore integration?

We model a 4-node binary system `V = {0: H1, 1: A, 2: H2, 3: O}` with states `s_i ∈ {0 (veto/reject), 1 (approve/pass)}` and transition noise `ε ∈ {0.02, 0.05, 0.15}` (each deterministic gate output `g ∈ {0, 1}` flips with probability `ε`, so `P(s'_i = 1) = 1 - ε` if `g = 1` else `ε`).

### Architectures (9 main + 1 null control)

1. **Serial Veto Cascade — AI Midstream (`serial_mid`):** `H1 → A → H2 → O → H1`.
   - `H1` reads `(O, H1)`
   - `A` reads `(H1, A)`
   - `H2` reads `(A, H2)`
   - `O` reads `(H2)` (pure outcome register of the final approval stage: deterministic `g_O = H2`)
2. **Serial Veto Cascade — AI Upstream (`serial_up`):** `A → H1 → H2 → O → A`.
   - `A` reads `(O, A)`, `H1` reads `(A, H1)`, `H2` reads `(H1, H2)`, `O` reads `(H2)`.
3. **Serial Veto Cascade — AI Downstream (`serial_down`):** `H1 → H2 → A → O → H1`.
   - `H1` reads `(O, H1)`, `H2` reads `(H1, H2)`, `A` reads `(H2, A)`, `O` reads `(A)`.
4. **Parallel Unanimous Approval (`parallel`):** `{H1, A, H2} → O` and `O → {H1, A, H2}`.
   - Each approver `X ∈ {H1, A, H2}` reads `(O, X)`.
   - Outcome `O` reads `(H1, A, H2)` simultaneously (3-input gate).
5. **Override-Capable Escalation (`override_mid`, `α ∈ {0.0, 0.25, 0.50, 0.75, 1.0}`):**
   - Extends `serial_mid` by adding a direct escalation link `H1 → H2` so `H2` observes `(H1, A, H2)`.
   - Whenever `H2`'s own check passes (`H2 = 1` under `AND` / `MIXED` base, or combined with `H2`'s rule), if `H1 = 1` and `A = 0` (upstream human approved, AI vetoed), `H2` overrides `A`'s veto with probability `α`:
     - Under `AND` and `MIXED` (`H2` override gate):
       - `H2(t) = 0` → `P(H2' = 1) = ε` (under `AND`) or `H2` parity-flips the effective upstream signal `u` (under `XOR` / `MIXED`), where the effective upstream signal `u` has `P(u = 1 | H1=1, A=1) = 1`, `P(u = 1 | H1=1, A=0) = α`, `P(u = 1 | H1=0, A=1) = 0`, `P(u = 1 | H1=0, A=0) = 0`.
       - Specifically, for any 2-input stage rule `r(u, s_{H2})`:
         `P(H2' = 1 | H1, A, H2) = P(u=1) * f_r(1, H2) + (1 - P(u=1)) * f_r(0, H2)`,
         where `f_r(u, s) = 1 - ε` if `r(u, s) = 1` else `ε`.
       - Check boundary cases:
         - At `α = 0.0`: `u = H1 ∧ A`, so `H2` strictly enforces both `H1` and `A`'s approval.
         - At `α = 1.0`: `u = H1`, so `A`'s veto has zero causal effect on `H2` (making `A` a dead-end sink).
6. **Feedforward Null Control (`serial_ff`, Control C1):** `H1 → A → H2 → O` with `O → H1` removed (`H1` reads only `H1`, with noise `ε`).

### Rule Families (3)

- **`AND`:** All approval stages use 2-input `AND`; `O` uses `COPY` (serial/override) or 3-input `AND` (parallel).
- **`XOR`:** All approval stages use 2-input `XOR`; `O` uses `COPY` (serial/override) or 3-input `XOR` (parallel).
- **`MIXED`:** Institutional asymmetry — human stages `H1, H2` use responsive `XOR`, while AI stage `A` uses strict conjunctive `AND`-veto; `O` uses `COPY` (serial/override) or 3-input `AND` (parallel).

### Measurements

For every network (`81` main + `3` C1 controls = `84` networks) and every state `s ∈ {0,1}^4` (`16` states), we compute exact `pyphi.new_big_phi.sia(Subsystem(net, s, nodes))` for all `11` candidate subsets `S ⊆ V` with `|S| ≥ 2` (`14,784` exact `sia()` calls total). We record:
- Clamped `Φ_s(S) = max(0.0, sia.phi)` and raw unclamped `sia.phi`.
- Full-system `Φ_4 = Φ_s(V)` and its MIP cut.
- Winning complex `S*(s) = argmax_{|S|≥2} Φ_s(S)` (ties broken by larger `|S|`, then lexicographically; empty if max `Φ_s ≤ 1e-12`), winning `Φ*(s)`, and per-node inclusion rates `P(i ∈ S*)` over states with `Φ* > 0`.

---

## 2. Pre-Registered Falsifiable Hypotheses

- **H1 (Parallel > Serial Veto Integration):** Pooled across `ε ∈ {0.02, 0.05, 0.15}`, `parallel` achieves strictly higher mean full-system `Φ_4` than `serial_mid` under both `AND` and `MIXED`.
- **H2 (Midstream AI Bottleneck Expels Upstream Human `H1`):** In `serial_mid` pooled across `ε`, upstream human `H1` has strictly lower winning-complex inclusion `P(H1 ∈ S*)` than both downstream human `H2` and AI `A` under both `AND` and `MIXED`.
- **H3 (AI Position Permutation Effect under `MIXED`):** Under `MIXED` pooled across `ε`, permuting `A` across `serial_up`, `serial_mid`, and `serial_down` produces a relative spread `(max - min) / max > 0.15` in mean `Φ_4`, with `serial_mid` achieving the lowest mean `Φ_4`.
- **H4 (Override Escalation Restores `Φ_4` and `H1` Inclusion):** In `override_mid` pooled across `ε`, increasing override probability from `α = 0.0` to `α = 0.50` strictly increases both mean `Φ_4` and `P(H1 ∈ S*)` under both `AND` and `MIXED`.
- **H5 (Full Override `α = 1.0` Severs `A` and Collapses `Φ_4`):** At `α = 1.0`, full-system `Φ_4 = 0.000000` (`max Φ_4 < 1e-12`) across all 3 rules and all 3 noise levels, and `P(A ∈ S*) = 0.0%` (leaving `{H1, H2, O}` or its subsets as the only winning complexes).
- **H6 (Rule Ordering & Monotonic Noise Attenuation):** Pooled across connected main architectures (`α < 1.0`), mean `Φ_4` strictly follows `XOR > MIXED > AND`, and mean `Φ_4` decreases strictly monotonically with noise `ε = 0.02 > 0.05 > 0.15` in every rule family.

---

## 3. Controls

- **C1 (Feedforward Null Control):** `serial_ff` at `ε = 0.05` across `{AND, XOR, MIXED}` must produce `Φ_4 = 0.000000` (`max |Φ_4| < 1e-12`) across all 16 states.
- **C2 (Node-Relabeling Invariance):** Under permutation `π = (2, 0, 3, 1)` on `{serial_mid, parallel, override_mid(α=0.50)}` at `ε = 0.05` across `{AND, XOR, MIXED}` (9 networks × 16 states × 11 subsets = 1,584 evaluations), clamped `Φ_s` must agree within `1e-6`. Raw unclamped `sia.phi` discrepancies are logged for the PyPhi audit.
- **C3 (Exact TPM Verification):** Every constructed `16 × 4` state-by-node TPM must lie in `[0, 1]`, match the analytical transition formulas to `< 1e-12`, and expand to a row-stochastic `16 × 16` TPM with zero conditional-independence residual.

---

## 4. PyPhi 4.0 Upstream Defect Audit Plan

During and after the exact study sweep, we inspect `/workspace/obgs-venv/lib/python3.13/site-packages/pyphi/` read-only (never modifying any file on disk) and log exact `file:line` citations plus minimal reproducers for:
1. Negative raw `sia.phi` values returned by `pyphi.new_big_phi.sia()`.
2. Raw `sia.phi` node-relabeling asymmetries under C2.
3. `_cut_matrices(4, symmetric=True)` returning asymmetric cut matrices.
4. `StateUnreachableError` at `ε = 0.0` and `StateUnreachableError` pickle message doubling.
5. `VALIDATE_SUBSYSTEM_STATES = False` bypassed by `_backward_tpm`.
6. `NullSystemIrreducibilityAnalysis.to_json()` `KeyError: '_ties'` and `jsonify.dumps(sia)` tie-dropping warnings.
7. Dead-code `GENERAL` partition filtering in `new_big_phi/__init__.py`.
8. `copy.deepcopy(Subsystem)` stripping `ExplicitTPM` subclassing.
9. `conf.py` import-time side effect creating `__pyphi_cache__/config` in CWD (which fails on inode-exhausted filesystems).
10. Read-only integrity check (`0` PyPhi files modified) and disclosure of the unused `graphillion.py` stub in `site-packages`.
