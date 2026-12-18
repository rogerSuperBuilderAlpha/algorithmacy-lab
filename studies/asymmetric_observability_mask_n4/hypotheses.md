# Pre-Registered Hypotheses: `asymmetric_observability_mask_n4`

- **Study ID:** `asymmetric_observability_mask_n4`
- **Branch:** `study/dec18-asymmetric-obs-n4`
- **Date:** 2026-12-18
- **Status:** Pre-registered prior to executing any PyPhi computation.
- **Instrument:** Exact IIT 4.0 via pinned PyPhi (`b78d0e342`, `pyphi.new_big_phi.sia()`), `PROGRESS_BARS = False`, `PARALLEL = False`.

## 1. Research Question

How does **partial observability and asymmetric information masking** reshape exact IIT-4.0 integrated information (`Φ_s`), minimum information partition (MIP) cuts, and winning-complex membership in a 4-node human–AI–outcome–regulator system `{H, A, O, R}`?

Specifically, we compare **one-sided algorithmic omniscience** (where `A` and `O` observe all 3 other nodes while human `H` and regulator `R` are progressively masked from full 3-input visibility down to 2-input partial visibility and 1-input summary-only or AI-mediated opacity) against **symmetric partial observability** (where every node has identical in-degree `k ∈ {3, 2, 1}`), plus a **regulator-rescue** architecture where `R` retains full 3-input visibility while `H` is masked to 1-input outcome-summary visibility.

## 2. Formal Model Specification

- **Nodes (`n = 4`):** `0 = H` (Human), `1 = A` (Algorithmic intermediary), `2 = O` (Outcome/environment), `3 = R` (Regulator). No self-loops (`i ∉ M_i`).
- **Architectures (7 total):**
  1. `sym_k3` — Full symmetric transparency (`k = 3` for all nodes; complete loopless directed clique `K_4`).
  2. `sym_k2` — Symmetric partial observability (`k = 2` for all nodes; vertex-transitive 2-regular graph `M_H = {A, R}, M_A = {H, O}, M_O = {A, R}, M_R = {H, O}`).
  3. `sym_k1` — Symmetric 1-input observability (`k = 1` for all nodes; directed 4-cycle `M_H = {R}, M_A = {H}, M_O = {A}, M_R = {O}`).
  4. `asym_k2` — Asymmetric omniscience, partial human/regulator visibility (`M_A = {H, O, R}, M_O = {H, A, R}, M_H = {A, O}, M_R = {A, O}`).
  5. `asym_k1_O` — Asymmetric omniscience, outcome-summary-only opacity (`M_A = {H, O, R}, M_O = {H, A, R}, M_H = {O}, M_R = {O}`).
  6. `asym_k1_A` — Asymmetric omniscience, AI-mediated-only opacity (`M_A = {H, O, R}, M_O = {H, A, R}, M_H = {A}, M_R = {A}`).
  7. `asym_H_masked_R_full` — Regulator rescue (`M_A = {H, O, R}, M_O = {H, A, R}, M_R = {H, A, O}, M_H = {O}`).
- **Update Rules (4 total):** `MAJ`, `OR`, `AND`, `XOR`, defined on each node's non-empty input mask `M_i` of size `k = |M_i|`:
  - `MAJ`: for `k = 3`, `1` iff `sum >= 2`; for `k = 2`, `1` if `sum == 2`, `0` if `sum == 0`, and `0.5` (unbiased tie) if `sum == 1`; for `k = 1`, `COPY` (`x`).
  - `OR`: `1` iff `sum >= 1`.
  - `AND`: `1` iff `sum == k`.
  - `XOR`: `sum % 2`.
- **Noise Sweep (5 levels):** `eps ∈ {0.0, 0.05, 0.10, 0.20, 0.30}`, applied independently per node as `P(X_i' = 1 | x) = (1 - eps) * p_det(x) + eps * (1 - p_det(x))`.
- **Exact IIT-4.0 Evaluation:** For all `7 × 4 × 5 = 140` networks and all `16` binary states, evaluate exact `pyphi.new_big_phi.sia()` across all `11` candidate subsystems of size `|S| ≥ 2` (6 pairs, 4 triples, 1 full 4-node system) = `24,640` exact `sia()` evaluations. Winning complex `C*` in each state is the subsystem maximizing clamped `Φ_s = max(0.0, sia.phi)` (ties broken by larger cardinality, then lexicographically; ties also logged).

## 3. Pre-Registered Falsifiable Hypotheses (H1–H6)

- **H1 (Symmetric Transparency Dominance):** Pooled across `eps > 0` (and specifically at `eps = 0.05`), full symmetric transparency (`sym_k3`) achieves strictly higher mean full-system `Φ_4` than all three `H,R`-masked asymmetric architectures (`asym_k2`, `asym_k1_O`, `asym_k1_A`), AND symmetric partial observability (`sym_k2`) achieves strictly higher mean `Φ_4` than `asym_k2`.
- **H2 (Algorithmic Concentration & Human/Regulator Expulsion):** Moving from full symmetric transparency (`sym_k3`) to `k = 1` asymmetric opacity (`asym_k1_O` and `asym_k1_A`) keeps algorithmic node `A`'s winning-complex inclusion rate `P(A ∈ C*) ≥ 75%` while reducing mean human/regulator inclusion `(P(H ∈ C*) + P(R ∈ C*)) / 2` by at least `20` percentage points (pooled across rules and `eps`).
- **H3 (Outcome-Summary vs. AI-Mediated Opacity):** Under `k = 1` asymmetric opacity, outcome-summary masking (`asym_k1_O`) yields strictly higher pooled mean winning-complex `Φ*` AND strictly higher pooled mean full-system `Φ_4` than AI-report-only masking (`asym_k1_A`).
- **H4 (Regulator Rescue Asymmetry):** Restoring full 3-input observability to the regulator alone (`asym_H_masked_R_full`) increases pooled mean full-system `Φ_4` by at least `25%` over `asym_k1_O` AND raises `R`'s winning-complex inclusion rate above `H`'s by at least `15` percentage points.
- **H5 (Rule Hierarchy & Bit-Flip Duality under Asymmetric Observability):** Pooled across the four asymmetric architectures (`asym_k2`, `asym_k1_O`, `asym_k1_A`, `asym_H_masked_R_full`) and all noise levels, mean full-system `Φ_4` satisfies `XOR > MAJ > AND ≈ OR`, with `|Φ_4(AND) - Φ_4(OR)| < 1e-6` by `0 ↔ 1` duality.
- **H6 (Monotonic Noise Decay):** Increasing `eps` from `0.0` to `0.30` monotonically decreases mean winning-complex `Φ*` for every architecture–rule pair (no interior stochastic resonance peak at `eps ∈ {0.05, 0.10, 0.20}` exceeding `eps = 0.0` by `> 0.005` bits).

## 4. Controls (C1–C3)

- **C1 (TPM & Mask Exactness):** Verify all 140 TPMs have probabilities in `[0, 1]`, exact invariance (`max_diff == 0.0`) of `P(X_i' = 1 | x)` under flipping any masked node `j ∉ M_i`, and exact `{0, 1}` entries at `eps = 0.0` (except `0.5` on `MAJ` `k = 2` ties).
- **C2 (Node-Relabeling Invariance Audit):** Under `H ↔ R` permutation on `{H, R}`-symmetric architectures (`sym_k3`, `asym_k2`, `asym_k1_O`, `asym_k1_A`), test invariance of clamped `Φ_s` (`max |ΔΦ_clamped| < 1e-6`) while logging any raw `sia.phi` asymmetries.
- **C3 (Bit-Flip Duality & Maximum-Entropy Null):** (a) Verify `AND(x) ↔ OR(~x)` clamped `Φ_s` equality across complementary states (`max |ΔΦ_clamped| < 1e-6`), logging any raw PyPhi duality breaks; (b) verify that an independent `eps = 0.5` 4-node null network yields `Φ_4 = 0.0` in all 16 states.

## 5. PyPhi 4.0 Upstream Defect Audit Plan

During and after the experiment, inspect `/workspace/obgs-venv/lib/python3.13/site-packages/pyphi/` read-only (never modifying any file on disk; verifying `0/77` PyPhi files modified) and log exact `file:line` references and minimal reproducers for:
1. Negative raw `sia.phi` values emitted by `pyphi.new_big_phi.sia()`.
2. Raw node-relabeling asymmetries and `AND/OR` bit-flip duality breaks.
3. Live `StateUnreachableError` occurrences, `exceptions.py` pickle-doubling behavior, and `VALIDATE_SUBSYSTEM_STATES = False` bypass via `backward_tpm`.
4. `partition.py` `_cut_matrices(4, symmetric=True)` asymmetry and `k_partitions` empty-part edge cases.
5. `NullSystemIrreducibilityAnalysis.to_json()` (`KeyError: '_ties'`) and `jsonify.dumps(sia)` tie-dropping warnings.
6. `copy.deepcopy(Subsystem)` `ExplicitTPM` subclass stripping and `1e-9` TPM perturbation ghost-edge sensitivity.
7. Explicit disclosure of the unused `/workspace/obgs-venv/lib/python3.13/site-packages/graphillion.py` stub.
