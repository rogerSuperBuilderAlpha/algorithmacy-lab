# Explainability Disclosures and the Legibility Illusion in Triads (W, S, C)

Wave 183 foundations study: 3 regimes x 5 S gates (LITERACY, MAJORITY, XOR, OR, AND) x legibility l in {0, 0.2, 0.4, 0.6, 0.8, 1.0} = 90 exact 3-node binary systems (IIT_4_0_2026, PyPhi 2.0 929093f0, eps = 0.05, noisy(x) = (1-2eps) x + eps).

Research question: Roger's thesis that algorithmacy is not legibility. Does making an AI mediator "legible" preserve human agency alpha_H and {W, C} integration, or is structural human-to-human coupling required?

Baseline l = 0: Wave 179/182 50/50 hybrid W' <- 0.5 C + 0.5 S, C' <- 0.5 W + 0.5 S, S' <- g(W, C). MAJORITY = MAJ(W, S, C).
- PERFORMATIVE_LEGIBILITY: S' = g; W' = 0.5(1-l) C + (0.5+0.5l) S; C' = 0.5(1-l) W + (0.5+0.5l) S.
- MECHANISM_SIMPLIFICATION: S' = (1-l) g + l (0.5 W + 0.5 C); W', C' 50/50 hybrid.
- LEGIBILITY_PLUS_DIRECT_COUPLING: S' = (1-l) g + l (0.5 W + 0.5 C); W' = (0.5+0.5l) C + 0.5(1-l) S; C' = (0.5+0.5l) W + 0.5(1-l) S.

Row field x: l.
- cm: exact minimal connectivity matrix inferred from each TPM; sensitivity check against cm = ones on all 90 systems.
- TRUE_MACRO strict: maximal macro complex multi-node and phi_macro > phi_micro + 1e-6.
- Complexes: Substrate.complexes on all 8 states, phi > 1e-12, pi-weighted.
- Actual-causation shares: alpha of each link split equally among its mechanism nodes; alpha_H = alpha_W + alpha_C.

Files: FINDINGS.md, study.py, test_study.py, results/summary.json, results/fig127_explainability_disclosures_and_legibility_illusion_in_triads.png.
Run: python study.py; test: pytest test_study.py.
