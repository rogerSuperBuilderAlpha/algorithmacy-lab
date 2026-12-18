# Pre-registered Hypotheses: Rosas Ψ, ΦID Synergy, and Directional-Cut TV vs. Exact IIT-4.0 Φ across the n = 3, 4 Construct Boundary

Locked **before** running the experiment (Commit 1 on `study/dec17-psi-phiid-vs-phi`).

## Research Question

Across a structured `n = 3` and `n = 4` Boolean coordination panel spanning directive hubs (`D2` / `D3`), non-directive multi-party forms (`ND-Auto`, `ND-Peer`, `ND-Cycle`), and strongly-connected reducible systems (`SC-Dyad`, exact `Φ = 0` despite strong connectivity), how well do:
1. **Rosas et al. (2020) causal emergence `Ψ`** (and downward causation `Δ`, plus Kearney MaxCal `ψ` / `ϕ_ψ` from `foundations/psi_vs_phi` and Hoel `EI_micro` from `foundations/emergence_vs_phi`),
2. **Exact Integrated Information Decomposition (`ΦID` with CCS redundancy)** (`Φ_R`, `Φ_WMS`, persistent synergy `STS`, and total past-synergy from `foundations/phiid_vs_phi`), and
3. **Wave 1/2 zero-PyPhi directional-cut feature `max_state_min_dircut_tv`**

predict exact IIT-4.0 whole-system irreducibility (`whole_phi > 1e-9`) and the full-core algorithmacy verdict (`whole_phi > 1e-9` and full `n`-node system in `maximal_complex` ties)?

## Experimental Design

- **Compute environment**: `/workspace/obgs-venv/bin/python` with exact IIT-4.0 PyPhi pinned at commit `b78d0e342` (with the one-file stub `graphillion` on Python 3.13, disclosed in `FINDINGS.md`).
- **Panel (234 deterministic Boolean systems, zero label leakage in sampling)**:
  - `n = 3` (114 systems):
    - `D2` (16): all 16 two-argument directive command hubs `S' = f(W, C), W' = S, C' = S`.
    - `ND-Auto` (20): `S' = f(W, C), W' = g(W, S), C' = g(C, S)` over `f ∈ {AND, OR, XOR, XNOR, A_AND_NOT_B}` × `g ∈ {AND, OR, XOR, A_AND_NOT_B}`.
    - `ND-Peer` (20): `S' = f(W, C), W' = g(C, S), C' = g(W, S)` on the same 5 × 4 grid.
    - `ND-Cycle` (18): 8 pure polarity 3-cycles + 10 joint-determination 3-cycles (`W'=C, C'=S, S'=f(W,C)`).
    - `SC-Rand-n3` (40): seeded (`seed = 20261217`) unconstrained `k = 2` Boolean networks filtered **only** by `is_strong(cm) == True`.
  - `n = 4` (120 systems):
    - `D3` (12): canonical 12 three-argument directive hubs `S' = f(P1, P2, P3), P1' = P2' = P3' = S`.
    - `A-ND-Auto` (24): `S' = f(P1, P2, P3), Pi' = g(Pi, S)` over `f ∈ {AND3, OR3, MAJ3, XOR3, XNOR3, VETO_12_NOT3}` × `g ∈ {AND, OR, XOR, A_AND_NOT_B}`.
    - `A-ND-Peer` (24): `S' = f(P1, P2, P3), P1' = g(P2, S), P2' = g(P3, S), P3' = g(P1, S)` on the same 6 × 4 grid.
    - `A-ND-Cycle` (12): 4 pure polarity 4-cycles + 8 joint-determination 4-cycles (`P1'=P2, P2'=P3, P3'=S, S'=f(P1,P2,P3)`).
    - `SC-Rand-n4` (48): seeded (`seed = 20261217`) unconstrained `k = 2` Boolean networks filtered **only** by `is_strong(cm) == True`.
- **Strongly-connected dyads (`SC-Dyad`)**: defined strictly ex post by the ground-truth condition `is_strong(cm) == True` AND `whole_phi <= 1e-9` across the entire 234-system panel (and separately within `SC-Rand-n3` / `SC-Rand-n4`).
- **Information-theoretic evaluation prior**: All exact interventional measures (Rosas `Ψ`, `Δ`, exact 16-atom CCS-`ΦID`, Hoel `EI_micro`) are computed directly from the exact uniform-intervention joint distribution `P(X_t, X_{t+1}) = 2^{-n} P(X_{t+1} | X_t)` (matching IIT 4.0 and `foundations/emergence_vs_phi`, with zero trajectory-sampling noise). Kearney MaxCal `ψ` and partitioned `ϕ_ψ` (`foundations/psi_vs_phi`) are evaluated on the `ε = 0.01` ergodic regularization of each TPM.

## Explicit Controls

- **C1 (Independent / Factoring Control)**: `n = 3` and `n = 4` independent identity chains (`X_i' = X_i`). Must yield `whole_phi == 0.0`, `max_state_min_dircut_tv == 0.0`, `psi_rosas_whole == 0.0`, `psi_rosas_max_bin <= 1e-12`, `phiid_phi_r_min == 0.0`, `phiid_phi_wms_min == 0.0`, and `phiid_sts_min == 0.0`.
- **C2 (Irreducible Triad & ΦID Bookkeeping Controls)**:
  - **C2a**: `D2:AND` (`W'=S, C'=S, S'=W&C`) must yield exact IIT-4.0 `whole_phi == 2.000000` and `max_state_min_dircut_tv > 0`.
  - **C2b**: `D2:XOR` (`W'=S, C'=S, S'=W^C`) must yield exact IIT-4.0 `whole_phi == 0.500000`, `full_core_strict == True`, `max_state_min_dircut_tv > 0`, and `delta_downward == 1.000000`.
  - **C2c**: On every system and every bipartition, the exact 16-atom CCS-`ΦID` decomposition must satisfy `|sum(atoms) - TDMI| < 1e-11`, `|I_A - (rtr+rtx+xtr+xtx)| < 1e-11`, and `|I_B - (rtr+rty+ytr+yty)| < 1e-11`.

## Pre-registered Hypotheses

- **H1 (Overall Irreducibility Prediction)**: Across the full 234-system panel (`n = 3, 4`), `max_state_min_dircut_tv` achieves `AUC(Φ > 0) >= 0.95` and `Spearman ρ(Φ) >= 0.70`, whereas both Rosas `Ψ` (`psi_rosas_whole`, `psi_rosas_max_bin`) and `ΦID` (`phiid_phi_r_min`, `phiid_sts_min`) remain strictly weaker (`AUC < 0.85`).
- **H2 (Dominance Across System Sizes)**: On BOTH the `n = 3` (114 systems) and `n = 4` (120 systems) subpanels separately, `max_state_min_dircut_tv` outperforms EVERY `Ψ` measure (`psi_rosas_whole`, `psi_rosas_max_bin`, `psi_rosas_parity`, `delta_downward`, `kearney_psi`, `kearney_phi_psi`) and EVERY `ΦID` measure (`phiid_phi_r_min`, `phiid_phi_wms_min`, `phiid_sts_min`, `phiid_syn_total_min`) on `AUC(Φ > 0)` by at least `+0.08`, with **0 false negatives** at `max_state_min_dircut_tv == 0`.
- **H3 (False Positives on Strongly-Connected Dyads)**: Among strongly-connected reducible systems (`SC-Dyad`: `is_strong(cm) == True` and `whole_phi == 0`), BOTH Rosas `Ψ` (`psi_rosas_whole > 1e-9`) and `ΦID` (`phiid_phi_r_min > 1e-9`) exhibit a false-positive rate `>= 30%`, whereas `max_state_min_dircut_tv > 0` achieves a false-positive rate at least `20` percentage points lower than both.
- **H4 (False Negatives on Irreducible Systems)**: Among all irreducibly integrated systems (`whole_phi > 1e-9`), Rosas binary causal emergence (`psi_rosas_max_bin > 1e-9`) and `ΦID` persistent synergy (`phiid_sts_min > 1e-9`) each produce a false-negative rate `>= 20%` (missing non-synergistic / monotone directive or pure-cycle forms), whereas `max_state_min_dircut_tv > 0` achieves **0%** false negatives.
- **H5 (Parity vs. Monotone Inversion on Directive Hubs)**: On directive hubs (`D2` at `n = 3`, `D3` at `n = 4`), Rosas `Ψ` (`psi_rosas_whole`, `delta_downward`) and `ΦID` synergy (`phiid_sts_min`, `phiid_syn_total_min`) rank parity hubs (`XOR`, `XNOR`, `XOR3`, `XNOR3`) strictly above monotone conjunctive/disjunctive hubs (`AND`, `OR`, `AND3`, `OR3`), inverting exact IIT-4.0 `whole_phi` (where `AND`/`OR` reach `2.0` at `n = 3` and `3.0` at `n = 4` vs. `0.5` for parity hubs).
- **H6 (Full-Core Boundary Attenuation)**: Sharpening the target from whole-system irreducibility (`Φ > 0`) to full-core algorithmacy (`Φ > 0` and full `n`-node system in `maximal_complex` ties) reduces `AUC` for all three proxy families (`AUC(full_core) < AUC(Φ > 0)`), with `max_state_min_dircut_tv` remaining the strongest single predictor (`AUC(full_core) >= 0.80`).

## Standing PyPhi Upstream Audit

Every live PyPhi 4.0 run will be audited for runtime bottlenecks, warnings, tie-breaking anomalies, and edge cases in `/workspace/obgs-venv/lib/python3.13/site-packages/pyphi/`, logged with exact file/line references and minimal reproducers in `FINDINGS.md` and `results/pyphi_audit.json`.
