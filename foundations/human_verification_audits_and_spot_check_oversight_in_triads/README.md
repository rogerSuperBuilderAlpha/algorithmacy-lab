# Human Verification Audits and Spot-Check Oversight in Triads (W, S, C)

Wave 182 foundations study: 3 regimes x 5 S gates (LITERACY, MAJORITY, XOR, OR, AND) x audit intensity a in {0, 0.2, 0.4, 0.6, 0.8, 1.0} = 90 exact 3-node binary systems (IIT_4_0_2026, PyPhi 2.0 929093f0, eps = 0.05, noisy(x) = (1-2eps) x + eps).

Baseline a = 0: Wave 179 50/50 hybrid W' <- 0.5 C + 0.5 S, C' <- 0.5 W + 0.5 S, S' <- g(W, C). MAJORITY = MAJ(W, S, C). With hw = 0.5 C + 0.5 S, hc = 0.5 W + 0.5 S:
- UNILATERAL_AUDIT: W' = (1-a) hw + a C; C' = hc.
- MUTUAL_SPOT_CHECK: W' = (1-a) hw + a C; C' = (1-a) hc + a W.
- DISAGREEMENT_TRIGGERED_AUDIT: W' = (1-a) hw + a C if S != C else hw; C' = (1-a) hc + a W if S != W else hc.

Row field x: a.
- cm: exact minimal connectivity matrix inferred from each TPM; sensitivity check against cm = ones on all 90 systems.
- TRUE_MACRO strict: maximal macro complex multi-node and phi_macro > phi_micro + 1e-6.
- Complexes: Substrate.complexes on all 8 states, phi > 1e-12, pi-weighted.
- Actual-causation shares: alpha of each link split equally among its mechanism nodes; alpha_H = alpha_W + alpha_C.

Files: FINDINGS.md, study.py, test_study.py, results/summary.json, results/fig126_human_verification_audits_and_spot_check_oversight_in_triads.png.
Run: python study.py; test: pytest test_study.py.
