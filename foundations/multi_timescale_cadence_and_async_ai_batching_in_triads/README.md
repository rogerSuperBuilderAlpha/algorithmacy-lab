# Multi-Timescale Cadence and Async AI Batching in Triads (W, S, C)

Wave 197 foundations study: 3 regimes x 5 S gates (AND, OR, XOR, XNOR, MAJORITY) x a in {0, 0.2, 0.4, 0.6, 0.8, 1.0} = 90 exact 3-node binary systems (IIT_4_0_2026, PyPhi 2.0 929093f0, eps = 0.05, noisy(x) = (1-2eps) x + eps).

- Baseline a = 0: p_W = 0.5 C + 0.5 S; p_C = 0.5 W + 0.5 S; p_S = g.
- FAST_AI_SLOW_HUMANS: p_W = (1-a)(0.5 C + 0.5 S) + a W; p_C = (1-a)(0.5 W + 0.5 S) + a C; p_S = g.
- ASYMMETRIC_HUMAN_CADENCE: p_W = 0.5 C + 0.5 S; p_C = (1-a)(0.5 W + 0.5 S) + a C; p_S = g.
- SYNCHRONIZED_SLOW_CADENCE: p_W = (1-a)(0.5 C + 0.5 S) + a W; p_C = (1-a)(0.5 W + 0.5 S) + a C; p_S = (1-a) g + a S.

Row field x: a.
- cm: exact minimal connectivity matrix inferred from each TPM; sensitivity check against cm = ones on all 90 systems.
- TRUE_MACRO strict: maximal macro complex multi-node and phi_macro > phi_micro + 1e-6.
- Complexes: Substrate.complexes on all 8 states, phi > 1e-12, pi-weighted. A state can hold several complexes, so complex masses can overlap.
- Actual-causation shares: alpha of each link split equally among its mechanism nodes; alpha_H = alpha_W + alpha_C.

Figure: fig141_multi_timescale_cadence_and_async_ai_batching_in_triads.png.

Files: FINDINGS.md, study.py, test_study.py, results/summary.json, results/fig141_multi_timescale_cadence_and_async_ai_batching_in_triads.png.
Run: python study.py; test: pytest test_study.py.
