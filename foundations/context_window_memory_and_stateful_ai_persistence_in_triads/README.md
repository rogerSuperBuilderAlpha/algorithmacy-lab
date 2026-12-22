# Context Window Memory and Stateful AI Persistence in Triads (W, S, C)

Wave 194 foundations study: 3 regimes x 5 S gates (AND, OR, XOR, XNOR, MAJORITY) x m in {0, 0.2, 0.4, 0.6, 0.8, 1.0} = 90 exact 3-node binary systems (IIT_4_0_2026, PyPhi 2.0 929093f0, eps = 0.05, noisy(x) = (1-2eps) x + eps).

- Baseline m = 0: p_W = 0.5 C + 0.5 S; p_C = 0.5 W + 0.5 S; p_S = g.
- AI_SELF_MEMORY: p_W = 0.5 C + 0.5 S; p_C = 0.5 W + 0.5 S; p_S = (1-m) g + m S.
- HUMAN_SELF_MEMORY: p_W = 0.5 C + (0.5-0.5 m) S + 0.5 m W; p_C = 0.5 W + (0.5-0.5 m) S + 0.5 m C; p_S = g.
- MATCHED_PERSISTENCE: p_W = (0.5-0.25 m) C + (0.5-0.25 m) S + 0.5 m W; p_C = (0.5-0.25 m) W + (0.5-0.25 m) S + 0.5 m C; p_S = (1-0.5 m) g + 0.5 m S.

Row field x: m.
- cm: exact minimal connectivity matrix inferred from each TPM; sensitivity check against cm = ones on all 90 systems.
- TRUE_MACRO strict: maximal macro complex multi-node and phi_macro > phi_micro + 1e-6.
- Complexes: Substrate.complexes on all 8 states, phi > 1e-12, pi-weighted. A state can hold several complexes, so complex masses can overlap.
- Actual-causation shares: alpha of each link split equally among its mechanism nodes; alpha_H = alpha_W + alpha_C.

Figure: fig138_context_window_memory_and_stateful_ai_persistence_in_triads.png.

Files: FINDINGS.md, study.py, test_study.py, results/summary.json, results/fig138_context_window_memory_and_stateful_ai_persistence_in_triads.png.
Run: python study.py; test: pytest test_study.py.
