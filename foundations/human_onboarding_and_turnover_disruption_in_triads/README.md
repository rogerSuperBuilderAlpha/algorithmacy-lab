# Human Onboarding and Turnover Disruption in Triads (W, S, C)

Wave 202 foundations study: 3 regimes x 5 S gates (AND, OR, XOR, XNOR, MAJORITY) x t in {0, 0.2, 0.4, 0.6, 0.8, 1.0} = 90 exact 3-node binary systems (IIT_4_0_2026, PyPhi 2.0 929093f0). Per-node noise (1-eps_i) p + eps_i (1-p), eps = 0.05 except unassisted turnover, where eps_C = 0.05 + 0.45 t. W is the veteran, C is the newcomer.

- Baseline t = 0: p_W = 0.5 C + 0.5 S; p_C = 0.5 W + 0.5 S; p_S = g.
- UNASSISTED_TURNOVER_NOISE: same p as baseline; eps_C = 0.05 + 0.45 t.
- AI_GUIDED_ONBOARDING: p_W = 0.5 C + 0.5 S; p_C = (0.5-0.5 t) W + (0.5+0.5 t) S; p_S = g.
- PEER_MENTORSHIP_ONBOARDING: p_W = 0.5 C + 0.5 S; p_C = (0.5+0.5 t) W + (0.5-0.5 t) S; p_S = g.

Row field x: t.
- cm: exact minimal connectivity matrix inferred from each TPM; sensitivity check against cm = ones on all 90 systems.
- TRUE_MACRO strict: maximal macro complex multi-node and phi_macro > phi_micro + 1e-6.
- Complexes: Substrate.complexes on all 8 states, phi > 1e-12, pi-weighted. A state can hold several complexes, so complex masses can overlap.
- Actual-causation shares: alpha of each link split equally among its mechanism nodes; alpha_H = alpha_W + alpha_C.

Figure: fig146_human_onboarding_and_turnover_disruption_in_triads.png.

Files: FINDINGS.md, study.py, test_study.py, results/summary.json, results/fig146_human_onboarding_and_turnover_disruption_in_triads.png.
Run: python study.py; test: pytest test_study.py.
