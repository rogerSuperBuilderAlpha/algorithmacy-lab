# Pre-Registered Hypotheses: Coupled Oscillator Alternation (`n = 4`)

**Study:** `studies/coupled_oscillator_alternation_n4`  
**Branch:** `study/dec18-oscillator-alternation-n4`  
**Date:** 2026-12-18  
**Instrument:** Exact IIT 4.0 via `pyphi.new_big_phi.sia()` and `pyphi.new_big_phi.phi_structure()` (pinned PyPhi `b78d0e342`, `PROGRESS_BARS = False`, `PARALLEL = False`, `--jobs 2`).

---

## 1. Research Question

Does **phase-locked alternation / dynamic turn-taking** (`NOT`, `XOR`, `XNOR`) on a 4-node coordination ring generate strictly higher integrated information (`Φ_s`) and richer Φ-structure (distinctions `|D|`, relations `|R|`) than **synchronous lockstep** (`COPY`, `MAJ`, `AND`) across bidirectional cross-coupling strengths, self-inertia, and channel noise?

---

## 2. Formal System Specification (`n = 4`)

- **Nodes:** `N = (0, 1, 2, 3)` labeled `("H1", "A", "H2", "O")`.
- **Primary Directed Turn-Taking Ring:** `H1 → A → H2 → O → H1`. For each node `i ∈ {0, 1, 2, 3}`, let:
  - `u = x[(i - 1) mod 4]` (upstream ring predecessor),
  - `v = x[(i + 1) mod 4]` (downstream / reverse-ring neighbor),
  - `s = x[i]` (node's own current state).
- **Rules (6 total, 2 families):**
  - **Alternating / Inverting Family (`ALT`):**
    1. `NOT`: `f_uni(u, s) = 1 - u`, `f_bi(u, v, s) = 0.5*(1 - u) + 0.5*(1 - v)`
    2. `XOR`: `f_uni(u, s) = u XOR s`, `f_bi(u, v, s) = u XOR v`
    3. `XNOR`: `f_uni(u, s) = 1 - (u XOR s)`, `f_bi(u, v, s) = 1 - (u XOR v)`
  - **Synchronous Lockstep Family (`SYNC`):**
    4. `COPY`: `f_uni(u, s) = u`, `f_bi(u, v, s) = 0.5*u + 0.5*v`
    5. `MAJ`: `f_uni(u, s) = 0.5*u + 0.5*s`, `f_bi(u, v, s) = 1 if (u + v + s) >= 2 else 0`
    6. `AND`: `f_uni(u, s) = u AND s`, `f_bi(u, v, s) = u AND v`
- **Coupling, Inertia, and Noise Parameterization:**
  - Bidirectional cross-coupling `b ∈ {0.0, 0.5, 1.0}`: `p_drive = (1 - b) * f_uni(u, s) + b * f_bi(u, v, s)`
  - Self-inertia `m ∈ {0.0, 0.25, 0.50}`: `p_clean = (1 - m) * p_drive + m * s`
  - Symmetric bit-flip noise `eps ∈ {0.0, 0.05, 0.15}`: `P(X_i(t+1) = 1 | x(t)) = (1 - 2*eps) * p_clean + eps`
  - Conditional independence holds exactly across all 4 nodes given `x(t)` (state-by-node TPM of shape `(16, 4)`).
- **Grid Size:** `6 rules × 3 b × 3 m × 3 eps = 162` networks, evaluated exhaustively over all `16` states (`2,592` full-system `sia()` evaluations and `28,512` subset `sia()` evaluations across all `11` candidate subsets of size `>= 2` for winning-complex identification).
- **Exact Φ-Structure Slice (`|D|`, `|R|`):** Full 4-node `pyphi.new_big_phi.phi_structure()` evaluated across all `16` states on:
  - Primary noisy slice: `6 rules × b ∈ {0.0, 0.5, 1.0} × m ∈ {0.0, 0.25} × eps = 0.05` (`36` networks, `576` states), plus
  - Deterministic comparison slice: `6 rules × b ∈ {0.0, 1.0} × m = 0.0 × eps = 0.0` (`12` networks, `192` states; total `48` networks, `768` exact `phi_structure()` evaluations).
- **Clamping Convention:** Primary `Φ_s` metrics use clamped `max(0.0, sia.phi)` in accordance with IIT 4.0 non-negativity, while raw signed `sia.phi` values are recorded separately for the PyPhi defect audit.

---

## 3. Pre-Registered Falsifiable Hypotheses (H1–H6)

- **H1 (Alternating vs. Lockstep Full-System Integration):** Across the full 162-network grid, the alternating/inverting family (`ALT = {NOT, XOR, XNOR}`) achieves strictly higher grand-mean full-system `Φ_4` than the synchronous lockstep family (`SYNC = {COPY, MAJ, AND}`), with ratio `mean(Φ_4 | ALT) / mean(Φ_4 | SYNC) >= 1.25`.
- **H2 (Zero-Inertia Duality vs. Inertia Symmetry Breaking):** At `b = 0.0, m = 0.0`, `NOT` and `COPY` are bit-flip dual bijections and yield identical state-averaged `Φ_4` (`|Φ_4(NOT) - Φ_4(COPY)| < 1e-9` at all three noise levels `eps ∈ {0.0, 0.05, 0.15}`); introducing self-inertia (`m ∈ {0.25, 0.50}` at `b = 0.0, eps = 0.05`) breaks this duality so that `NOT` and `COPY` diverge by at least `10%` relative difference (`|Φ_4(NOT) - Φ_4(COPY)| / max(Φ_4(NOT), Φ_4(COPY)) >= 0.10`).
- **H3 (State-by-State Variance & Phase-Locked State Peak):** At `eps = 0.05` (averaged over all `b, m`), `ALT` rules exhibit strictly lower state-by-state coefficient of variation (`CV = std(Φ_4) / mean(Φ_4)`) across the 16 states than `SYNC` rules, AND under `NOT` with self-inertia (`b = 0.0, m = 0.25, eps = 0.05`), the spatially alternating states `(0,1,0,1)` and `(1,0,1,0)` achieve strictly higher `Φ_4` than the homogeneous lockstep states `(0,0,0,0)` and `(1,1,1,1)`.
- **H4 (Richer Φ-Structure in Turn-Taking Oscillators):** On the primary `eps = 0.05` Φ-structure slice (`36` networks, `576` states), `ALT` rules produce both strictly higher mean distinction count `|D|` and strictly higher mean relation count `|R|` than `SYNC` rules (`mean(|D| | ALT) > mean(|D| | SYNC)` and `mean(|R| | ALT) > mean(|R| | SYNC)`).
- **H5 (Bidirectional Cross-Coupling Monotonicity):** At `m = 0.0, eps = 0.05`, increasing cross-coupling from `b = 0.0` to `b = 1.0` strictly increases state-averaged `Φ_4` for multi-input parity/consensus rules (`XOR`, `XNOR`, `MAJ`) while strictly decreasing `Φ_4` for 1-input ring rules (`NOT`, `COPY`).
- **H6 (MIP Cut Topology & Rotational Inclusion Balance):** Across the 162-network grid, balanced 2-vs-2 MIP cuts account for a strictly larger fraction of full-system positive-`Φ_4` MIPs in `ALT` than in `SYNC` (where 1-vs-3 singleton cuts dominate more frequently), and winning-complex inclusion rates of humans `{H1, H2}` and AI/output `{A, O}` remain balanced within `±5.0` percentage points across all 6 rules due to rotational symmetry.

---

## 4. Controls (C1–C3)

- **C1 (Disconnected / Null Baselines):** Both an independent-noise 4-node network (`P = 0.5`) and a disconnected self-copy 4-node network (`eps = 0.05`) yield `max Φ_4 < 1e-12` across all 16 states.
- **C2 (Node-Relabeling Invariance):** Cyclic rotation `(0,1,2,3) → (1,2,3,0)` and orientation reversal `(0,1,2,3) → (3,2,1,0)` on `18` representative networks (`6 rules × b ∈ {0.0, 1.0} × m = 0.25 × eps = 0.05`, `16` states = `288` paired checks per transform) preserve clamped `Φ_4` within `1e-9` (while raw signed `sia.phi` asymmetries are separately logged).
- **C3 (PyPhi On-Disk Integrity):** Pre-run and post-run SHA-256 digests of all `.py` files under `/workspace/obgs-venv/lib/python3.13/site-packages/pyphi/` match `100%` (`0` files modified). The unused `graphillion.py` stub in `site-packages` is verified and disclosed in `FINDINGS.md`.

---

## 5. PyPhi 4.0 Upstream Defect Audit Plan

Read-only inspection of `/workspace/obgs-venv/lib/python3.13/site-packages/pyphi/` plus minimal reproducers logged with exact `file:line` citations:
1. **D1:** Bijective-subset `StateUnreachableError` on exact permutation TPMs (`NOT` and `COPY` at `b = 0.0, m = 0.0, eps = 0.0`).
2. **D2:** Negative raw `sia.phi` values returned by `pyphi.new_big_phi.sia()`.
3. **D3:** Raw signed `sia.phi` node-relabeling asymmetries under cyclic rotation / reversal (C2).
4. **D4:** `_cut_matrices(4, symmetric=True)` returning asymmetric cut matrices.
5. **D5:** `StateUnreachableError` message doubling on `pickle.loads(pickle.dumps(err))`.
6. **D6:** `VALIDATE_SUBSYSTEM_STATES = False` bypassed by `_backward_tpm` inside `sia()`.
7. **D7:** `NullSystemIrreducibilityAnalysis.to_json()` / `jsonify.dumps()` / `copy.deepcopy(Subsystem)` / `phi_structure()` edge cases.
8. **D8:** Any additional bugs, edge cases, or performance/ergonomics friction encountered during exact `phi_structure()` or oscillating-TPM runs.
