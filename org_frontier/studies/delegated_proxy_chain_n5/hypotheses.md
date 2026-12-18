# Pre-Registered Hypotheses: Multi-Hop Principal–Manager–Orchestrator–Worker–Outcome Delegation Chain (n = 5)

- **Study slug:** `delegated_proxy_chain_n5`
- **Directory:** `org_frontier/studies/delegated_proxy_chain_n5/`
- **Date:** 2026-12-18
- **Status:** Pre-registered prior to executing any PyPhi computations.

## 1. Research Question

In multi-tier AI delegation, an executive Principal (`P`) delegates through a Human Manager (`M`) to an Orchestrator AI (`A1`), which dispatches a Worker AI (`A2`) acting on an Institutional Outcome (`O`). Two structural interventions are common in real deployments:
1. **Bottom-up audit feedback (`fb`):** closing the 5-hop loop by feeding Institutional Outcome `O` back to the Principal `P` (`O → P`).
2. **Direct Principal-to-Worker bypass (`bp`):** establishing a direct executive override and telemetry channel `P ↔ A2` that skips the middle tier `{M, A1}`.

Using exact IIT 4.0 whole-system integrated information (`pyphi.new_big_phi.sia()`, PyPhi pinned `b78d0e342`) over all 26 multi-node subsets and all 32 binary states of this `n = 5` system, we test when a 5-hop delegation chain forms a unified 5-node integrated complex versus suffering causal dilution or collapsing into a bypassed core.

## 2. Exact System Specification

- **Nodes (`n = 5`, binary):** `(0: P, 1: M, 2: A1, 3: A2, 4: O)`.
- **Gate rules `R ∈ {AND, XOR, MAJ}`** for `k` binary inputs `(x_1, ..., x_k)`:
  - `AND`: `1` iff all `x_i == 1`, else `0`.
  - `XOR`: `(sum(x_i)) mod 2`.
  - `MAJ`: `1` if `sum(x_i) > k/2`, `0` if `sum(x_i) < k/2`, and `0.5` (unbiased tie) if `sum(x_i) == k/2`.
- **Channel noise `eps ∈ [0.0, 0.50]`:** for pre-noise activation probability `q ∈ [0, 1]`, post-noise activation is `p(q, eps) = (1 - 2*eps)*q + eps`.
- **Node pre-noise update equations `q_i(s)`** for state `s = (P, M, A1, A2, O) ∈ {0, 1}^5`:
  - **Principal `P` (0):**
    - `q_P = fb*(1 - bp)*R(P, O) + (1 - fb)*bp*R(P, A2) + fb*bp*R(P, A2, O) + (1 - fb)*(1 - bp)*0.5`.
    - At `(fb = 0.0, bp = 0.0)`, `q_P = 0.5` (exogenous root; zero incoming edges).
  - **Human Manager `M` (1):** `q_M = R(P, M)`.
  - **Orchestrator AI `A1` (2):** `q_A1 = R(M, A1)`.
  - **Worker AI `A2` (3):** `q_A2 = (1 - bp)*R(A1, A2) + bp*R(P, A2)`.
  - **Institutional Outcome `O` (4):** `q_O = R(A2, O)`.

## 3. Experimental Grid (87 Unique `n = 5` Networks)

1. **Main grid (27 networks):** `fb ∈ {0.0, 0.50, 1.0} × bp ∈ {0.0, 0.50, 1.0} × rule ∈ {AND, XOR, MAJ}` at `eps = 0.05`.
2. **Corner noise sweep (60 additional networks; 72 corner-noise cells total, 12 overlapping at `eps = 0.05`):** 4 corners `(fb, bp) ∈ {(0.0, 0.0), (1.0, 0.0), (0.0, 1.0), (1.0, 1.0)} × 3 rules × eps ∈ {0.0, 0.01, 0.05, 0.15, 0.30, 0.50}`.
3. **Evaluation:** Exact `pyphi.new_big_phi.sia()` across all `2^5 - 5 - 1 = 26` multi-node subsets and all `2^5 = 32` states (up to `87 × 26 × 32 = 72,384` subset-state evaluations; wrapping `pyphi.Subsystem` in `try/except StateUnreachableError` at `eps = 0.0` and logging all live occurrences). Clamped `Φ = max(0.0, sia.phi)` is used for organizational complex selection (ties broken explicitly and counted as non-unique); raw `sia.phi` is preserved and audited separately.

## 4. Pre-Registered Hypotheses (H1–H6)

- **H1 (Pure Top-Down Chain Collapse):** At `(fb = 0.0, bp = 0.0, eps = 0.05)`, the open 5-hop chain `P → M → A1 → A2 → O` yields `max Φ = 0.000000` bits across all 26 subsets, all 32 states, and all three rules `{AND, XOR, MAJ}`.
- **H2 (Closed 5-Hop Audit Loop vs. Causal Dilution):** At `(fb = 1.0, bp = 0.0, eps = 0.05)`, closing the 5-hop loop yields positive full 5-node integration under `XOR` (`mean Φ_5 > 0.05` bits and `{P, M, A1, A2, O}` winning ≥ 50% of reachable states), whereas `AND` and `MAJ` suffer causal dilution (failing to reach ≥ 50% 5-node wins).
- **H3 (Direct Principal-to-Worker Bypass Expels Middle Tier):** At full bypass `(bp = 1.0, eps = 0.05)`, both `M` and `A1` drop to `0.00%` winning-complex inclusion across all `fb ∈ {0.0, 0.50, 1.0}` and all three rules; winning complexes collapse into `{P, A2}` at `fb = 0.0` and into `{P, A2, O}` (achieving ≥ 50% unique 3-node wins under `XOR`) at `fb = 1.0`.
- **H4 (Logic Rule Ordering):** Across the 27-cell main grid (`eps = 0.05`), grand mean full-system `Φ_5` and grand mean winning-complex `Φ*` strictly order `XOR > AND > MAJ`.
- **H5 (Monotonic Noise Decay):** Across the 9 active corner-rule noise curves (`(fb, bp) ≠ (0.0, 0.0)`) over `eps ∈ {0.0, 0.01, 0.05, 0.15, 0.30, 0.50}`, mean winning-complex `Φ*` decays monotonically (non-increasing with `eps`, tolerance `1e-9`) to `0.000000` at `eps = 0.50`.
- **H6 (PyPhi 4.0 `n = 5` Upstream Defect Audit):** Systematic instrumentation of exact `n = 5` runs reproduces ≥ 6 distinct upstream PyPhi 4.0 defects (pinned `b78d0e342`) with exact `file:line` references, including negative raw `sia.phi`, raw C2 relabeling asymmetry, `Network(tpm, cm=None)` slowdown/drift, `infer_cm()` `1e-9` ghost-edge slowdown/drift, `_cut_matrices(5, symmetric=True)` asymmetry, 2D `ExplicitTPM.conditionally_independent()` crash, `NullPhiStructure` `AttributeError`, `StateUnreachableError` pickle message doubling, and `backward_tpm` ignoring `VALIDATE_SUBSYSTEM_STATES = False`.

## 5. Pre-Registered Controls (C1–C3)

- **C1 (Null & Open-Chain Controls):** `max Φ ≤ 1e-12` for all `(fb = 0.0, bp = 0.0)` networks across all `eps` and for all `eps = 0.50` networks across all corners and rules.
- **C2 (Node-Relabeling Invariance):** Under reverse `(4, 3, 2, 1, 0)` and cyclic `(1, 2, 3, 4, 0)` node permutations on focal `eps = 0.05` networks, clamped `max(0, sia.phi)` is compared across all 26 subsets × 32 states (reporting both clamped and raw asymmetries).
- **C3 (Analytic CM Exactness & PyPhi Immutability):** Analytic `CM` matches `pyphi.tpm.infer_cm(tpm)` bit-for-bit on all 87/87 networks, and SHA-256 digests of all 77 files in `site-packages/pyphi/**/*.py` are verified unchanged before and after execution.
