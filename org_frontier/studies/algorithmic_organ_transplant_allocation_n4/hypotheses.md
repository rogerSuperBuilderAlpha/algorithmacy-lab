# Pre-Registered Hypotheses: Algorithmic Organ Transplant Allocation & Clinical Exception Triad (n = 4)

**Study directory:** `org_frontier/studies/algorithmic_organ_transplant_allocation_n4/`  
**Branch:** `study/dec18-organ-transplant-n4` (off `contrib`)  
**Date:** 2026-12-18  
**Method:** Exact IIT 4.0 (`pyphi.new_big_phi.sia()`) across all 11 multi-node subsystems (`k = 2, 3, 4`) × 16 binary states per network, using pinned PyPhi commit `b78d0e342` in `/workspace/obgs-venv/bin/python`.

This file is committed before any PyPhi code for this study is run.

## System Definition

Four binary nodes `(0: P, 1: S, 2: A, 3: R)`:
- **P (Transplant Patient):** Candidate clinical status / urgency trajectory and exception request.
- **S (Surgeon / Transplant Committee):** Clinical judgment, listing recommendation, and clinical exception request.
- **A (Allocation Algorithm):** Automated match-run / allocation score that ranks candidates for each offered organ.
- **R (Organ Procurement Registry):** Donor-organ offer registry and formal acceptance/allocation gate.

### Control Parameters
- `a in {0.0, 0.25, 0.5, 0.75, 1.0}`: Allocation automation weight (shifting allocation from direct `P <-> S` clinical listing to automated `A <-> R` match-run allocation).
- `e in {0.0, 0.25, 0.5, 0.75, 1.0}`: Clinical exception override weight (coupling the committee's `S` exception and the patient's `P` status back into the `A <-> R` loop).
- `r in {AND, XOR, MAJ}`: Two-input aggregation rule:
  - `AND(x, y) = 1` if `x = y = 1` else `0`
  - `XOR(x, y) = 1` if `x != y` else `0`
  - `MAJ(x, y) = 0.5 * (x + y)` (probabilistic two-input majority with symmetric tie-break)
- `eps`: Symmetric channel noise applied to each node's clean activation probability `q_i(s)`:
  `p_i(s) = (1 - 2 * eps) * q_i(s) + eps`.

### Structural Equations (Clean Activation Probabilities `q_i(s)`)
- `q_P(s) = (1 - a) * S + a * ((1 - e) * 0.5 + e * R)`
- `q_S(s) = (1 - a) * P + a * ((1 - e) * A + e * r(P, A))`
- `q_A(s) = (1 - a) * 0.5 + a * ((1 - e) * R + e * r(P, R))`
- `q_R(s) = (1 - a) * 0.5 + a * ((1 - e) * A + e * r(S, A))`

The connectivity matrix `cm` is built analytically from non-zero state-transition sensitivity (`max |p_j(s_{i=1}) - p_j(s_{i=0})| > 0`); the main sweep never relies on `cm=None`.

**Model-family disclosure:** These equations have the same algebraic form (with nodes relabeled) as the lab's `algorithmic_clinical_trial_patient_matching_n4` model. This study therefore tests whether that automation/override pattern carries over to the transplant-allocation setting; it is not a structurally new dynamical system. Results will be compared against that sibling study where relevant.

### Experimental Grid
1. **Main grid (75 cells):** `a in {0.0, 0.25, 0.5, 0.75, 1.0}` × `e in {0.0, 0.25, 0.5, 0.75, 1.0}` × `r in {AND, XOR, MAJ}` at `eps = 0.05`.
2. **Noise sweep (60 cells, 48 additional beyond main grid):** `eps in {0.01, 0.05, 0.15, 0.30, 0.50}` across 4 anchors `{(0.0, 0.0), (1.0, 0.0), (1.0, 1.0), (0.5, 0.5)}` × 3 rules (12 curves).
3. **Deterministic corners (12 cells):** `eps = 0.0` across `{(0.0, 0.0), (1.0, 0.0), (1.0, 1.0), (0.5, 0.5)}` × 3 rules.

For each state, the maximal complex is the multi-node subsystem with the highest clamped `Phi = max(0, sia.phi)`; a win is unique only if exactly one subsystem attains that maximum (tolerance `1e-9`). Inclusion of an actor is measured over positive-`Phi` states, tie-averaged across tied winners.

## Pre-Registered Hypotheses (H1–H6)

- **H1 (Automated Allocation Expulsion):** At full allocation automation without clinical exception `(a = 1.0, e = 0.0, eps = 0.05)`, the algorithm–registry dyad `{A, R}` uniquely wins the maximal complex in `100.0%` (`16/16` states) across all three rules (`AND`, `XOR`, `MAJ`), expelling both Transplant Patient `P` and Surgeon/Committee `S` to `0.0%` inclusion.
- **H2 (Clinical Exception Recovery of Clinical Actors):** Restoring full clinical exception override under full automation `(a = 1.0, e = 1.0, eps = 0.05)` recovers Surgeon/Committee `S` inclusion to `>= 50.0%` across all three rules and recovers Transplant Patient `P` inclusion to `>= 50.0%` under `XOR` and `AND`.
- **H3 (Rule-Dependent Four-Party Integration at Full Exception):** At `(a = 1.0, e = 1.0, eps = 0.05)`, unique 4-node `{P, S, A, R}` complex wins (share of all 16 states) are `>= 50.0%` under `XOR`, strictly exceed `AND`, and exceed or equal `MAJ` (`XOR > AND >= MAJ`), with mean clamped `Phi_4` strictly ordered `XOR > AND > MAJ`.
- **H4 (Clinical Baseline Dyad & Main-Grid Rule Ordering):** At zero automation `(a = 0.0, any e, eps = 0.05)`, the clinical dyad `{P, S}` uniquely wins `100.0%` (`16/16` states) across all `15/15` cells (`A = R = 0.0%`); across the 75-cell main grid, mean clamped whole-system `Phi_4 = mean(max(0, sia.phi))` strictly orders `XOR > AND > MAJ`.
- **H5 (Monotonic Noise Decay):** Across all 12 anchor noise-sweep curves (`eps in {0.01, 0.05, 0.15, 0.30, 0.50}`), mean clamped maximal-complex `Phi` is monotonically non-increasing (within `1e-9` tolerance) and reaches exactly `0.0` at `eps = 0.50`.
- **H6 (Standing PyPhi 4.0 Upstream Audit):** Read-only diagnostic probes against pinned PyPhi `b78d0e342` (all 77 `site-packages/pyphi/**/*.py` files verified unchanged by pre/post combined SHA-256) will reproduce at least 6 concrete upstream PyPhi 4.0 defects, with exact `file:line` references and minimal reproducers logged in `results/pyphi_audit.json`. Target probes: negative `sia.phi`; `sbn2sbs -> sbs2sbn` round-trip drift mutating `ExplicitTPM.infer_cm()`; `cm=None` slowdown/drift; `1e-9` ghost edge; `NullPhiStructure` missing `.node_indices`; `maximal_complex()` singletons/ties; `ExplicitTPM.conditionally_independent()`; `StateUnreachableError` pickle message doubling; `_cut_matrices(4, symmetric=True)` asymmetry; and C2 raw/clamped node-relabeling asymmetries.

## Pre-Registered Controls (C1–C3)

- **C1 (Decoupled Null Network Control):** A 4-node independent `p = 0.5` null network (`cm = 0`) yields `Phi = 0.0` across all 11 multi-node subsystems × 16 states (`176/176` exact `sia` calls).
- **C2 (Node-Relabeling Invariance Control):** Reversing node labels `(P, S, A, R) -> (R, A, S, P)` on the 4 anchor cells × 3 rules (12 networks × 16 states = 192 states) preserves clamped maximal-complex `Phi` within `1e-9`; any raw `sia.phi` or tie-break discrepancy under relabeling is logged in `results/pyphi_audit.json`.
- **C3 (`eps = 0.50` Maximum-Entropy Collapse Control):** At `eps = 0.50`, all 12 anchor networks yield `Phi = 0.0` across all 11 multi-node subsystems × 16 states (`2,112/2,112` exact `sia` calls).
