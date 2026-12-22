# Regulatory Auditing and Human Oversight in Quads (W, S, C, R)

Wave 201 foundations study (PR #124): 3 oversight architectures x 4 gates (AND, OR, XOR, MAJORITY) x r in {0, 0.25, 0.5, 0.75, 1.0} = 60 exact 4-node binary systems (IIT_4_0_2026, PyPhi 2.0 main 929093f0, eps = 0.05).

## Model
- Nodes: 0 = W (human), 1 = S (AI mediator), 2 = C (human), 3 = R (oversight / regulatory node). noisy(p) = (1 - eps) p + eps (1 - p), applied to every node after mixing.
- Gates: AND(W, C); OR(W, C); XOR(W, C); MAJORITY(W, S, C).
- Baseline r = 0: p_W = 0.5 C + 0.5 S; p_C = 0.5 W + 0.5 S; p_S = g; p_R = S (passive logging of the AI output).
- audit_the_ai_only: p_R = (1 - r) S + r (0.5 W + 0.5 C); p_S = (1 - r) g + r R; humans baseline.
- human_governance_board: p_R = (1 - r) S + r (0.5 W + 0.5 C); p_W = (1 - 0.5 r)(0.5 C + 0.5 S) + 0.5 r R; p_C = (1 - 0.5 r)(0.5 W + 0.5 S) + 0.5 r R; p_S = g.
- full_triadic_audit_loop: maj = 1 if W + S + C >= 2 else 0; p_R = (1 - r) S + r maj; p_S = (1 - 0.5 r) g + 0.5 r R; p_W = (1 - 0.25 r)(0.5 C + 0.5 S) + 0.25 r R; p_C = (1 - 0.25 r)(0.5 W + 0.5 S) + 0.25 r R.
- cm: exact minimal connectivity matrix inferred from each TPM; cm = ones and cm = None sensitivity checks on all 60 systems.
- Complexes: Substrate.complexes on all 16 states, complexes with phi > 1e-12, pi-weighted mass. A label such as {W, C, R} counts states where {W, C, R} appears as a complex.
- Actual-causation shares: alpha of each link split equally among its mechanism nodes. alpha_H = alpha_W + alpha_C.

## Files
- FINDINGS.md, study.py, test_study.py, results/summary.json, results/fig145_regulatory_auditing_and_human_oversight_in_quads.png.
- Run summary: `python study.py`; test: `pytest test_study.py`.
