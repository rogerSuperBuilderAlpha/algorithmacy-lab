# Human Override and Kill-Switch Governance in Triads (W, S, C)

Wave 196 foundations study (PR #119): 3 governance mechanisms x 5 gates (AND, OR, XOR, XNOR, MAJORITY) x v in {0, 0.2, 0.4, 0.6, 0.8, 1.0} = 90 exact 3-node binary systems (IIT_4_0_2026, PyPhi 2.0 main 929093f0, eps = 0.05).

## Model
- Nodes: W (human), S (AI mediator), C (human). noisy(p) = (1 - eps) p + eps (1 - p), applied to every node after mixing.
- Gates: AND(W, C); OR(W, C); XOR(W, C); XNOR(W, C); MAJORITY(W, S, C).
- Baseline v = 0: p_W = 0.5 C + 0.5 S; p_C = 0.5 W + 0.5 S; p_S = g(W, S, C).
- unanimous_human_veto: if W == C, p_W = (1 - v)(0.5 C + 0.5 S) + v C and p_C = (1 - v)(0.5 W + 0.5 S) + v W; otherwise baseline. p_S = g.
- unilateral_kill_switch: humans baseline; p_S = (1 - v) g if W == 0, else g.
- mutual_veto_gate: humans baseline; p_S = (1 - v) g + v (g * W * C).
- cm: exact minimal connectivity matrix inferred from each TPM; cm = ones sensitivity rerun on all 90 systems.
- Complexes: Substrate.complexes on all 8 states, complexes with phi > 1e-12. "present" = stationary mass of states in which the named complex appears.
- Actual-causation shares: alpha of each link split equally among its mechanism nodes. alpha_H = alpha_W + alpha_C.

## Files
- FINDINGS.md, study.py, test_study.py, results/summary.json, results/fig140_human_override_and_kill_switch_governance_in_triads.png.
- Run summary: `python study.py`; test: `pytest test_study.py`.
