# Pre-Registered Hypotheses: AI Clinical Trial Recruitment & Protocol-Matching Triad (n = 4)

**Study directory:** `org_frontier/studies/algorithmic_clinical_trial_patient_matching_n4/`  
**Branch:** `study/dec18-clinical-trial-n4` (off `contrib`)  
**Date:** 2026-12-18  
**Method:** Exact IIT 4.0 (`pyphi.new_big_phi.sia()`) across all 11 multi-node subsystems (`k = 2, 3, 4`) × 16 binary states per network, using pinned PyPhi commit `b78d0e342` in `/workspace/obgs-venv/bin/python`.

## System Definition

Four binary nodes `(0: P, 1: D, 2: A, 3: S)`:
- **P (Patient):** Clinical presentation / biomarker and trial-enrollment trajectory.
- **D (Oncologist / Investigator):** Physician clinical judgment and enrollment recommendation.
- **A (AI Eligibility Matcher):** Automated EHR/protocol pre-screening and eligibility engine.
- **S (Trial Sponsor / IRB):** Protocol criteria, slot allocation, and formal enrollment gate.

### Control Parameters
- `a in {0.0, 0.25, 0.5, 0.75, 1.0}`: Automated pre-screening weight (shifting clinical intake from direct `P <-> D` referral to automated `A <-> S` protocol gating).
- `w in {0.0, 0.25, 0.5, 0.75, 1.0}`: Investigator waiver / appeal weight (coupling `D`'s clinical override and `P`'s biomarker/enrollment state into the `A <-> S` loop).
- `r in {AND, XOR, MAJ}`: Binary two-input aggregation rule:
  - `AND(x, y) = 1` if `x = y = 1` else `0`
  - `XOR(x, y) = 1` if `x != y` else `0`
  - `MAJ(x, y) = 0.5 * (x + y)` (exact probabilistic two-input majority with symmetric tie-break)
- `eps`: Symmetric channel noise applied to each node's clean activation probability `q_i(s)`:
  `p_i(s) = (1 - 2 * eps) * q_i(s) + eps`.

### Structural Equations (Clean Activation Probabilities `q_i(s)`)
- `q_P(s) = (1 - a) * D + a * ((1 - w) * 0.5 + w * S)`
- `q_D(s) = (1 - a) * P + a * ((1 - w) * A + w * r(P, A))`
- `q_A(s) = (1 - a) * 0.5 + a * ((1 - w) * S + w * r(P, S))`
- `q_S(s) = (1 - a) * 0.5 + a * ((1 - w) * A + w * r(D, A))`

Exact analytical connectivity matrices `cm` are constructed directly from non-zero state-transition sensitivity (`max |p_j(s_{i=1}) - p_j(s_{i=0})| > 0`).

### Experimental Grid
1. **Main grid (75 cells):** `a in {0.0, 0.25, 0.5, 0.75, 1.0}` × `w in {0.0, 0.25, 0.5, 0.75, 1.0}` × `r in {AND, XOR, MAJ}` at `eps = 0.05`.
2. **Noise sweep (60 cells, 48 additional beyond main grid):** `eps in {0.01, 0.05, 0.15, 0.30, 0.50}` across 4 anchors `{(0.0, 0.0), (1.0, 0.0), (1.0, 1.0), (0.5, 0.5)}` × 3 rules (12 curves).
3. **Deterministic corners (12 cells):** `eps = 0.0` across `{(0.0, 0.0), (1.0, 0.0), (1.0, 1.0), (0.5, 0.5)}` × 3 rules.

## Pre-Registered Hypotheses (H1–H6)

- **H1 (Automated Pre-Screening Expulsion):** At full automated pre-screening without investigator waiver `(a = 1.0, w = 0.0, eps = 0.05)`, the algorithmic-protocol dyad `{A, S}` uniquely wins the maximal complex in `100.0%` (`16/16` states) across all three rules (`AND`, `XOR`, `MAJ`), expelling both Patient `P` and Oncologist `D` to `0.0%` inclusion.
- **H2 (Investigator Waiver Recovery of Clinical Actors):** Restoring full investigator waiver/appeal under full pre-screening `(a = 1.0, w = 1.0, eps = 0.05)` recovers Oncologist `D` inclusion to `>= 50.0%` across all three rules (`AND`, `XOR`, `MAJ`) and recovers Patient `P` inclusion to `>= 50.0%` under `XOR` and `AND`.
- **H3 (Rule-Dependent Whole-Triad Integration at Full Waiver):** At `(a = 1.0, w = 1.0, eps = 0.05)`, unique 4-node `{P, D, A, S}` complex wins are `>= 50.0%` under `XOR`, strictly exceed `AND`, and exceed or equal `MAJ` (`XOR > AND >= MAJ`), with mean clamped `Phi_4` strictly ordered `XOR > AND > MAJ`.
- **H4 (Baseline Clinical Dyad & Main-Grid Rule Ordering):** At zero automation `(a = 0.0, any w, eps = 0.05)`, the clinical dyad `{P, D}` uniquely wins `100.0%` (`16/16` states) across all `15/15` cells (`A = S = 0.0%`); across the 75-cell main grid, mean clamped whole-system `Phi_4 = mean(max(0, sia.phi))` strictly orders `XOR > AND > MAJ`.
- **H5 (Monotonic Noise Decay):** Across all 12 anchor noise-sweep curves (`eps in {0.01, 0.05, 0.15, 0.30, 0.50}`), mean clamped maximal-complex `Phi` is monotonically non-increasing (within `1e-9` numerical tolerance) and reaches exactly `0.0` at `eps = 0.50`.
- **H6 (Standing PyPhi 4.0 Upstream Audit):** Read-only diagnostic probes against pinned PyPhi `b78d0e342` (with all 77 `site-packages/pyphi/**/*.py` files verified unchanged via pre/post SHA-256) will reproduce at least 6 concrete upstream PyPhi 4.0 defects with exact `file:line` references and minimal reproducers logged in `results/pyphi_audit.json`.

## Pre-Registered Controls (C1–C3)

- **C1 (Decoupled / Null Network Control):** A 4-node independent `p = 0.5` null network yields `Phi = 0.0` across all 11 multi-node subsystems × 16 states (`176/176` exact `sia` calls).
- **C2 (Node-Relabeling Invariance Control):** Reversing node labels `(P, D, A, S) -> (S, A, D, P)` on the 4 anchor cells `{(0.0, 0.0), (1.0, 0.0), (1.0, 1.0), (0.5, 0.5)}` × 3 rules (12 networks × 16 states = 192 states) preserves clamped maximal-complex `Phi` within `1e-9` (any raw `sia.phi` or tie-break discrepancy under relabeling is logged explicitly in `results/pyphi_audit.json`).
- **C3 (`eps = 0.50` Maximum-Entropy Collapse Control):** At `eps = 0.50`, all 12 anchor networks yield `Phi = 0.0` across all 11 multi-node subsystems × 16 states (`2,112/2,112` exact `sia` calls).
