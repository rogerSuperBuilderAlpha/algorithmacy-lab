# Principal-Agent Drift and Goodhart Proxy Misalignment (W, S, C)

Wave 181 foundations study: 3 regimes x 5 S gates (LITERACY, MAJORITY, XOR, OR, AND) x drift d in {0, 0.2, 0.4, 0.6, 0.8, 1.0} = 90 exact 3-node binary systems (IIT_4_0_2026, PyPhi 2.0 929093f0, eps = 0.05, noisy(x) = (1-2eps) x + eps). Baseline d = 0: standard mediated triad W' = S, C' = S, S' = g(W, C), as written in the brief. This differs from the 50/50 hybrid baseline of Waves 168-179. MAJORITY = MAJ(W, S, C).

- PRINCIPAL_SYCOPHANCY: S' = (1-d) g + d W.
- HARMONY_GOODHART_PROXY: S' = (1-d) g + d XNOR(W, C).
- CONTROVERSY_GOODHART_PROXY: S' = (1-d) g + d XOR(W, C).
- W and C always copy S. Row field x: d.
- cm: exact minimal connectivity matrix inferred from each TPM; sensitivity check against cm = ones on all 90 systems.
- TRUE_MACRO strict: maximal macro complex multi-node and phi_macro > phi_micro + 1e-6.
- Complexes: Substrate.complexes on all 8 states, phi > 1e-12, pi-weighted.
- Actual-causation shares: alpha of each link split equally among its mechanism nodes; alpha_H = alpha_W + alpha_C.

Files: FINDINGS.md, study.py, test_study.py, results/summary.json, results/fig125_principal_agent_drift_and_goodhart_proxy_misalignment.png.
Run: python study.py; test: pytest test_study.py.
