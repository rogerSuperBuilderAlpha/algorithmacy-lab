# Error Correction and Human Verification Loops in Triads (W, S, C)

Wave 198 foundations study: 3 protocols x 5 S gates (AND, OR, XOR, XNOR, MAJORITY) x c in {0, 0.2, 0.4, 0.6, 0.8, 1.0} = 90 exact 3-node binary systems (IIT_4_0_2026, PyPhi 2.0 929093f0). Per-node noise (1-eps_i) p + eps_i (1-p), eps_W = eps_C = 0.05, eps_S = 0.20 except AI quality improvement, where eps_S = 0.20 - 0.19 c.

- Baseline c = 0: p_W = 0.5 C + 0.5 S; p_C = 0.5 W + 0.5 S; p_S = g.
- AI_QUALITY_IMPROVEMENT: same p as baseline; eps_S = 0.20 - 0.19 c.
- HUMAN_PEER_DOUBLE_CHECK: p_W = (0.5+0.5 c) C + (0.5-0.5 c) S; p_C = (0.5+0.5 c) W + (0.5-0.5 c) S; p_S = g.
- MAJORITY_VOTE_GATING: maj = 1 if W+S+C >= 2 else 0; p_W = (1-c)(0.5 C + 0.5 S) + c maj; p_C = (1-c)(0.5 W + 0.5 S) + c maj; p_S = g.

Row field x: c.
- cm: exact minimal connectivity matrix inferred from each TPM; sensitivity check against cm = ones on all 90 systems.
- TRUE_MACRO strict: maximal macro complex multi-node and phi_macro > phi_micro + 1e-6.
- Complexes: Substrate.complexes on all 8 states, phi > 1e-12, pi-weighted. A state can hold several complexes, so complex masses can overlap.
- Actual-causation shares: alpha of each link split equally among its mechanism nodes; alpha_H = alpha_W + alpha_C.

Figure: fig142_error_correction_and_human_verification_loops_in_triads.png.

Files: FINDINGS.md, study.py, test_study.py, results/summary.json, results/fig142_error_correction_and_human_verification_loops_in_triads.png.
Run: python study.py; test: pytest test_study.py.
