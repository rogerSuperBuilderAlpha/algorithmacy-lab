# Hierarchical Oversight and Human Supervisor Escalation (W, S, C, H)

Wave 180 foundations study (PR #103): 3 oversight architectures x 4 gates (LITERACY, MAJORITY, XOR, AND) x e in {0, 0.25, 0.5, 0.75, 1.0} = 60 exact 4-node binary systems (IIT_4_0_2026, PyPhi 2.0 main 929093f0, eps = 0.05).

## Model
- Nodes: 0 = W (human), 1 = S (AI), 2 = C (human), 3 = H (human supervisor). noisy(x) = (1 - 2 eps) x + eps, applied to every node after mixing.
- Gates of S: LITERACY = 0.5W + 0.5C; MAJORITY = MAJ(W, S, C); XOR = W xor C; AND = W and C.
- Baseline e = 0: W' = 0.5 C + 0.5 S; C' = 0.5 W + 0.5 S; S' = gate; H' = 0.5 W + 0.5 C. H is a readout: nothing reads H.
- exception_escalation_to_supervisor: when W != C, W' = 0.5 C + 0.5(1 - e) S + 0.5e H and C' = 0.5 W + 0.5(1 - e) S + 0.5e H; when W == C, baseline. H' = 0.5 W + 0.5 C.
- supervisor_overrides_ai_output: in every state, W' = 0.5 C + 0.5(1 - e) S + 0.5e H and C' = 0.5 W + 0.5(1 - e) S + 0.5e H; H' = 0.5 W + 0.5 C.
- rubber_stamp_supervisor_capture: same human updates as supervisor_overrides_ai_output; H' = (1 - e)(0.5 W + 0.5 C) + e S.
- cm: exact minimal connectivity matrix inferred from each TPM; cm = ones sensitivity check on all 60 systems.
- Complexes: Substrate.complexes on all 16 states, complexes with phi > 1e-12, pi-weighted mass. A label such as {W, C} counts states where {W, C} appears as a complex.
- Actual-causation shares: alpha of each link split equally among its mechanism nodes. alpha_humans = alpha_W + alpha_C + alpha_H_sup.

## Files
- FINDINGS.md, study.py, test_study.py, results/summary.json, results/fig124_hierarchical_oversight_and_human_supervisor_escalation.png.
- Run summary: `python study.py`; test: `pytest test_study.py`.
