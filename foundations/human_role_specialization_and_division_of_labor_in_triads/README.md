# Human Role Specialization and Division of Labor in Triads (W, S, C)

Wave 193 foundations study: 3 architectures x 5 S gates (AND, OR, XOR, XNOR, MAJORITY) x d in {0, 0.2, 0.4, 0.6, 0.8, 1.0} = 90 exact 3-node binary systems (IIT_4_0_2026, PyPhi 2.0 929093f0, eps = 0.05, noisy(x) = (1-2eps) x + eps). p_S = g(W, S, C) everywhere.

- Baseline d = 0: p_W = 0.5 C + 0.5 S; p_C = 0.5 W + 0.5 S.
- PIPELINE_HANDOFF: p_W = (0.5-0.5 d) C + (0.5-0.5 d) S + d W; p_C = (0.5-0.5 d) W + (0.5+0.5 d) S.
- AI_DRAFT_HUMAN_APPROVE: p_W = (0.5+0.5 d) C + (0.5-0.5 d) S; p_C = (0.5-0.5 d) W + (0.5+0.5 d) S.
- PARALLEL_SILOS: p_W = (0.5-0.5 d) C + 0.5 S + 0.5 d W; p_C = (0.5-0.5 d) W + 0.5 S + 0.5 d C.

Row field x: d.
- cm: exact minimal connectivity matrix inferred from each TPM; sensitivity check against cm = ones on all 90 systems.
- TRUE_MACRO strict: maximal macro complex multi-node and phi_macro > phi_micro + 1e-6.
- Complexes: Substrate.complexes on all 8 states, phi > 1e-12, pi-weighted. A state can hold several complexes, so singleton masses can overlap.
- Actual-causation shares: alpha of each link split equally among its mechanism nodes; alpha_H = alpha_W + alpha_C.

Figure: fig137_human_role_specialization_and_division_of_labor_in_triads.png.

Files: FINDINGS.md, study.py, test_study.py, results/summary.json, results/fig137_human_role_specialization_and_division_of_labor_in_triads.png.
Run: python study.py; test: pytest test_study.py.
