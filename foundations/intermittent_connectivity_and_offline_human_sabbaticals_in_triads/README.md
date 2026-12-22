# Intermittent Connectivity and Offline Human Sabbaticals in Triads (W, S, C)

Wave 185 foundations study: 3 regimes x 5 S gates (LITERACY, MAJORITY, XOR, OR, AND) x outage fraction q in {0, 0.2, 0.4, 0.6, 0.8, 1.0} = 90 exact 3-node binary systems (IIT_4_0_2026, PyPhi 2.0 929093f0, eps = 0.05, noisy(x) = (1-2eps) x + eps).

Baseline q = 0: Wave 179/182/183 50/50 hybrid W' <- 0.5 C + 0.5 S, C' <- 0.5 W + 0.5 S, S' <- g(W, C). MAJORITY = MAJ(W, S, C).
- CLEAN_AI_OUTAGE: S' = (1-q) g + q 0.5; W', C' 50/50 hybrid.
- FALLBACK_TO_HUMAN_PEER: S' = (1-q) g + q 0.5; W' = (0.5+0.5q) C + 0.5(1-q) S; C' = (0.5+0.5q) W + 0.5(1-q) S.
- STALE_CACHE_OUTAGE: S' = (1-q) g + q S; W', C' 50/50 hybrid.

Row field x: q.
- cm: exact minimal connectivity matrix inferred from each TPM; sensitivity check against cm = ones on all 90 systems.
- TRUE_MACRO strict: maximal macro complex multi-node and phi_macro > phi_micro + 1e-6.
- Complexes: Substrate.complexes on all 8 states, phi > 1e-12, pi-weighted. A state can have more than one complex (for example S and WC).
- Actual-causation shares: alpha of each link split equally among its mechanism nodes; alpha_H = alpha_W + alpha_C.

Files: FINDINGS.md, study.py, test_study.py, results/summary.json, results/fig129_intermittent_connectivity_and_offline_human_sabbaticals_in_triads.png.
Run: python study.py; test: pytest test_study.py.
