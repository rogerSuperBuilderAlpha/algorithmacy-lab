# Incentive Misalignment and Principal-Agent Drift (W, S, C)

Wave 169 foundations study: 3 regimes x 5 S gates (LITERACY, AND, OR, XOR, MAJ) x drift d in {0, 0.2, 0.4, 0.6, 0.8, 1.0} = 90 exact 3-node binary systems (IIT_4_0_2026, PyPhi 2.0 929093f0, eps = 0.05, noisy(x) = (1-2eps) x + eps). Baseline d = 0 is symmetric 50/50 hybrid mediation: W' <- 0.5 C + 0.5 S; C' <- 0.5 W + 0.5 S; S' <- g(W, C) (MAJ includes S's own state).

- AI_OBJECTIVE_BIAS_DRIFT: P(S'=1) = (1-d) g_eps(W, C) + d (1-eps); W, C at 50/50.
- AI_SYCOPHANCY_TOWARD_PRINCIPAL: P(S'=1) = (1-d) g_eps(W, C) + d noisy(W); W, C at 50/50.
- MISALIGNED_HUMAN_INCENTIVES_WITH_AI_MEDIATOR: S' <- g_eps; W' baseline; P(C'=1) = 0.5 [(1-d) noisy(W) + d noisy(1-W)] + 0.5 noisy(S).
- Row field x: d.
- cm: exact minimal connectivity matrix inferred from each TPM; sensitivity check against cm = ones on all 90 systems.
- TRUE_MACRO strict: maximal macro complex multi-node and phi_macro > phi_micro + 1e-6; lenient adds TIED_UNRESOLVED states whose best record is multi-node and above micro.
- Complexes: Substrate.complexes on all 8 states, phi > 1e-12, pi-weighted; {W, C}, {W, S}, {S, C}, {W, S, C} complex mass and S-in-complex mass tracked.
- Stationary states: P(W=1), P(C=1), P(S=1), P(W=C).
- Actual-causation shares: alpha of each link split equally among its mechanism nodes; alpha_H = alpha_W + alpha_C.

Files: FINDINGS.md, study.py, test_study.py, results/summary.json, results/fig113_incentive_misalignment_and_principal_agent_drift.png.
Run: python study.py; test: pytest test_study.py.
