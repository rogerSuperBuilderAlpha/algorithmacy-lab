# Pre-Registered Hypotheses: Clinical Decision Support, Physician & Patient Triad (n = 4)

- **Study path**: `org_frontier/studies/clinical_ai_diagnostic_triad_n4`
- **Branch**: `study/dec18-clinical-ai-triad-n4`
- **Date**: 2026-12-18
- **Status**: Pre-registered prior to running any experiments
- **Engine**: PyPhi 4.0 (commit `b78d0e342`, `PRECISION = 13`, stub `graphillion` disclosed)

## 1. Clinical System & Model Specification

We model a 4-node binary clinical coordination system `(Pt, Cl, AI, EHR)` at symmetric channel noise `eps = 0.05`:

- **Node 0 — `Pt` (Patient)**: Bedside clinical state / symptom presentation responding to clinician intervention.
- **Node 1 — `Cl` (Clinician)**: Physician diagnostic and treatment decision.
- **Node 2 — `AI` (Diagnostic AI)**: Clinical decision support (CDS) alert system monitoring the electronic health record.
- **Node 3 — `EHR` (Electronic Health Record / Lab Feedback)**: Shared clinical record and lab-order feedback loop.

Let `noisy(p, eps) = (1 - eps) * p + eps * (1 - p)` with `eps = 0.05`. Given current state `s = (Pt, Cl, AI, EHR) in {0, 1}^4`, the state-by-node conditional transition probabilities are:

1. **Patient (`Pt`)**: `P(Pt' = 1 | s) = noisy(Cl, eps)`.
2. **Clinician (`Cl`)**: `P(Cl' = 1 | s) = noisy(omega * R(Pt, AI, EHR) + (1 - omega) * AI, eps)`, where `omega in {0.0, 0.25, 0.5, 0.75, 1.0}` is **clinician override authority**, and `R` is one of three clinical integration rules:
   - `AND` (dual/triple confirmation): `1` iff `Pt + AI + EHR == 3`, else `0`.
   - `XOR` (diagnostic-disagreement trigger): `(Pt + AI + EHR) mod 2`.
   - `MAJ` (committee / triangulated care): `1` iff `Pt + AI + EHR >= 2`, else `0`.
3. **Diagnostic AI (`AI`)**: `P(AI' = 1 | s) = noisy(EHR, eps)`.
4. **Electronic Health Record (`EHR`)**: `P(EHR' = 1 | s) = noisy((1 - f_alert) * (Pt | Cl) + f_alert * AI, eps)`, where `f_alert in {0.0, 0.25, 0.5, 0.75, 1.0}` is **AI alert rate / false-alarm fatigue** (as `f_alert -> 1`, automated AI alert-logging saturates the EHR and crowds out bedside patient labs and clinician notes).

The exact connectivity matrix `cm` is inferred from non-degenerate causal dependence in the TPM (never left as `cm = None`, except in explicit PyPhi audit probes). The full sweep covers `5 x 5 x 3 = 75` cells across all 16 binary states per cell, computing exact IIT-4.0 `sia` for the full 4-node system and all 11 candidate complexes of size `>= 2` (100% exact complex competition, explicitly tracking ties rather than silently dropping them).

## 2. Explicit Controls

- **C1 (Decoupled `AI` standard-of-care baseline)**: `AI` is causally isolated (`P(AI' = 1) = 0.5`, no incoming or outgoing edges), `EHR` records `Pt | Cl`, `Cl` integrates `(Pt, EHR)` via 2-input `AND` (`Pt & EHR`), `XOR` (`Pt ^ EHR`), or `OR` (`Pt | EHR`), and `Pt` follows `Cl`. **Pass criterion**: `Phi_4 == 0` on all 16 states across all 3 rules, `AI` inclusion in winning complexes `== 0.0%`, and `{Pt, Cl, EHR}` achieves `Phi_3 > 0` on positive states.
- **C2 (Decoupled `Pt` chart-only loop)**: `Pt` is causally isolated (`P(Pt' = 1) = 0.5`, no incoming or outgoing edges), `EHR` mixes `0.5 * Cl + 0.5 * AI`, `AI` reads `EHR`, and `Cl` mixes `0.5 * AI + 0.5 * EHR`. **Pass criterion**: `Phi_4 == 0` on all 16 states, `Pt` inclusion `== 0.0%`, and chart-only subsets `{Cl, AI, EHR}` / `{AI, EHR}` capture 100% of positive-`Phi` states.
- **C3 (Node-relabeling invariance on positive states)**: Permute node order `(Pt, Cl, AI, EHR) -> (EHR, AI, Cl, Pt)` at `(f_alert = 0.5, omega = 0.5)` across all 3 rules (48 states). **Pass criterion**: For every state with `Phi_orig > 0`, `|Phi_orig - Phi_perm| <= 1e-12`. (Any invariance breaks on negative-`Phi` states are logged separately for H6.)

## 3. Pre-Registered Hypotheses (H1–H6)

- **H1 (Alert-fatigue collapse into `{AI, EHR}` loop)**:
  At `(f_alert = 1.0, omega = 0.0)`, `Phi_4 == 0` on 100% of states, `Pt` and `Cl` inclusion both equal `0.0%`, and `{AI, EHR}` captures `100%` of positive-`Phi` states across all 3 rules. Moreover, across the high-fatigue, low-override quadrant (`f_alert >= 0.75, omega <= 0.25`, 4 cells per rule), mean `{AI, EHR}` capture rate exceeds `50%` of positive states in every rule.

- **H2 (Override authority rescues bedside `{Pt, Cl}` at maximum fatigue)**:
  At `(f_alert = 1.0, omega = 1.0)`, `Phi_4 == 0` in all 3 rules (no feedback from bedside to EHR), yet full clinician override restores bedside `{Pt, Cl}` participation so that `Pt` and `Cl` inclusion exceed `0%` in at least two of the three rules, with `XOR` achieving strictly higher `{Pt, Cl}` capture than both `AND` and `MAJ`.

- **H3 (Diagnostic-disagreement `XOR` outperforms `AND` and `MAJ` on 4-node integration)**:
  Across the strongly-connected interior regime (`f_alert in {0.0, 0.25, 0.5, 0.75}`, `omega in {0.25, 0.5, 0.75, 1.0}`, 16 cells per rule), `XOR` achieves strictly higher mean `max(0, Phi_4)` AND a strictly higher unique 4-node core win rate than both `AND` and `MAJ`.

- **H4 (Mid-override integration trough at zero alert fatigue)**:
  At `f_alert = 0.0`, half-override (`omega = 0.5`) produces strictly lower mean `max(0, Phi_4)` than both `omega = 0.0` (rubber-stamping 4-cycle) and `omega = 1.0` (full clinician authority) in at least two of the three rules.

- **H5 (Monotonic degradation of `Phi_4` with rising alert fatigue at full override)**:
  At `omega = 1.0`, mean `max(0, Phi_4)` decreases monotonically across `f_alert in {0.0, 0.25, 0.5, 0.75, 1.0}` (i.e., `Phi_4(0.0) >= Phi_4(0.25) >= Phi_4(0.5) >= Phi_4(0.75) >= Phi_4(1.0)` with strict drop from `0.0` to `1.0`) in all three clinical rules.

- **H6 (PyPhi 4.0 upstream audit)**:
  Exact IIT-4.0 execution across the 75-cell clinical sweep, controls, and targeted diagnostic probes surfaces at least 3 distinct, reproducible PyPhi 4.0 upstream issues (with exact source file/line references and minimal reproducers), testing:
  1. `Network(tpm, cm=None)` all-ones default bypassing `is_strong()` at `f_alert = 1.0` and decoupled controls (slowdown & spurious negative `sia.phi`).
  2. Negative `sia.phi` prevalence and node-relabeling invariance breaks on negative-`Phi` states.
  3. `maximal_complex()` silent tie-dropping and/or `NullPhiStructure` returns lacking `.node_indices`.
  4. Ghost-edge / `PRECISION` sensitivity at `f_alert = 1.0 - 1e-6` comparing `PRECISION = 13` vs `PRECISION = 6`.
