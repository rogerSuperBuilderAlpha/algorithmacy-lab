# Human Exit Rights and Opt-Out Thresholds in Triads (W, S, C)

Wave 178 foundations study: 3 opt-out regimes x 5 S gates (LITERACY, MAJORITY, XOR, OR, AND) x opt-out strength u in {0, 0.2, 0.4, 0.6, 0.8, 1.0} = 90 exact 3-node binary systems (IIT_4_0_2026, PyPhi 2.0 929093f0, eps = 0.05, noisy(x) = (1-2eps) x + eps). Baseline u = 0: W' <- 0.5 C + 0.5 S; C' <- 0.5 W + 0.5 S; S' <- g(W, C); MAJORITY = MAJ(W, S, C). Mixtures are of noisy channel values.

- UNILATERAL_HUMAN_OPT_OUT: W' weights w_C = 0.5 + 0.5u, w_S = 0.5 - 0.5u; C' stays 0.5 W + 0.5 S.
- BILATERAL_SYMMETRIC_EXIT: both W', C' use w_peer = 0.5 + 0.5u, w_S = 0.5 - 0.5u.
- CONDITIONAL_DISAGREEMENT_EXIT: both use w_peer = 0.5 + 0.5u, w_S = 0.5 - 0.5u only when W == C and S != W; else 0.5/0.5.
- Row field x: u.
- cm: exact minimal connectivity matrix inferred from each TPM; sensitivity check against cm = ones on all 90 systems.
- TRUE_MACRO strict: maximal macro complex multi-node and phi_macro > phi_micro + 1e-6.
- Complexes: Substrate.complexes on all 8 states, phi > 1e-12, pi-weighted; {W, C}, {W, S}, {S, C}, {W, S, C}, singleton and empty mass tracked.
- Actual-causation shares: alpha of each link split equally among its mechanism nodes; alpha_H = alpha_W + alpha_C.

Files: FINDINGS.md, study.py, test_study.py, results/summary.json, results/fig122_human_exit_rights_and_opt_out_thresholds_in_triads.png.
Run: python study.py; test: pytest test_study.py.
