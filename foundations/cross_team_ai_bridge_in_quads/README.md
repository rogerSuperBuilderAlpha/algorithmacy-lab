# Cross-Team AI Bridge in Quads (W, S, C, D)

Wave 205 foundations study: 3 architectures x 4 S gates (AND, OR, XOR, MAJORITY) x b in {0, 0.25, 0.5, 0.75, 1.0} = 60 exact 4-node binary systems (IIT_4_0_2026, PyPhi 2.0 929093f0, eps = 0.05, noisy(p) = (1-2eps) p + eps). (W, C) = Team 1, S = shared AI, D = Team 2.

- Baseline b = 0: p_W = 0.5 C + 0.5 S; p_C = 0.5 W + 0.5 S; p_S = g; p_D = D.
- ai_only_bridge: p_D = (1-b) D + b S; p_S = (1-0.5 b) g + 0.5 b D; p_W = 0.5 C + 0.5 S; p_C = 0.5 W + 0.5 S.
- direct_human_liaison_bridge: p_D = (1-b) D + b C; p_C = (1-0.5 b)(0.5 W + 0.5 S) + 0.5 b D; p_W = 0.5 C + 0.5 S; p_S = g.
- hybrid_ai_and_liaison_bridge: p_D = (1-b) D + 0.5 b S + 0.5 b C; p_S = (1-0.25 b) g + 0.25 b D; p_C = (1-0.25 b)(0.5 W + 0.5 S) + 0.25 b D; p_W = 0.5 C + 0.5 S.

Row field x: b.
- cm: exact minimal connectivity matrix inferred from each TPM; sensitivity check against cm = ones and cm = None on all 60 systems.
- TRUE_MACRO strict: maximal macro complex multi-node and phi_macro > phi_micro + 1e-6.
- Complexes: Substrate.complexes on all 16 states, phi > 1e-12, pi-weighted. A state can hold several complexes, so complex masses can overlap.
- Actual-causation shares: alpha of each link split equally among its mechanism nodes; alpha_H = alpha_W + alpha_C + alpha_D.

Figure: fig149_cross_team_ai_bridge_in_quads.png.

Files: FINDINGS.md, study.py, test_study.py, results/summary.json, results/fig149_cross_team_ai_bridge_in_quads.png.
Run: python study.py; test: pytest test_study.py.
