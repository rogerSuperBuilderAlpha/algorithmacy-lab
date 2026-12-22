# Constitutional Rate Limits and Cooldown Windows (W, S, C)

Wave 179 foundations study: 3 regimes x 5 S gates (LITERACY, MAJORITY, XOR, OR, AND) x inertia/cooldown r in {0, 0.2, 0.4, 0.6, 0.8, 1.0} = 90 exact 3-node binary systems (IIT_4_0_2026, PyPhi 2.0 929093f0, eps = 0.05, noisy(x) = (1-2eps) x + eps applied to the blended target). Baseline r = 0: W' <- 0.5 C + 0.5 S; C' <- 0.5 W + 0.5 S; S' <- g(W, C); MAJORITY = MAJ(W, S, C).

- AI_OUTPUT_RATE_LIMIT: S' target = (1-r) g + r S; W, C normal.
- HUMAN_DELIBERATION_COOLDOWN: W' target = (1-r)(0.5 C + 0.5 S) + r W; C' target = (1-r)(0.5 W + 0.5 S) + r C; S normal.
- SYNCHRONIZED_COOLING_PERIOD: all three retain own previous state with weight r.
- Row field x: r.
- cm: exact minimal connectivity matrix inferred from each TPM; sensitivity check against cm = ones on all 90 systems.
- TRUE_MACRO strict: maximal macro complex multi-node and phi_macro > phi_micro + 1e-6.
- Complexes: Substrate.complexes on all 8 states, phi > 1e-12, pi-weighted; {W, S, C}, {W, C}, {W, S}, {S, C}, singletons {W}, {S}, {C} and empty mass tracked. Several complexes can coexist in one state.
- Actual-causation shares: alpha of each link split equally among its mechanism nodes; alpha_H = alpha_W + alpha_C.

Files: FINDINGS.md, study.py, test_study.py, results/summary.json, results/fig123_constitutional_rate_limits_and_cooldown_windows.png.
Run: python study.py; test: pytest test_study.py.
