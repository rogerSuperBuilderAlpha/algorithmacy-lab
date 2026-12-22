# Strategic Gaming, Goodhart's Law and Signal Inflation in Mediated Triads (W, S, C)

Wave 150 foundations study: 3 gaming regimes x 5 gates (LITERACY, AND, OR, XOR, MAJ) x gaming intensity g in {0, 0.1, 0.25, 0.5, 0.75, 1.0} = 90 exact 3-node binary systems (IIT_4_0_2026, PyPhi 2.0 929093f0, eps = 0.05, p = (1-2eps) x + eps). S' <- gate(W, C); MAJ = MAJ(W, S, C). g = 0 is the sincere baseline in every regime.

- UNILATERAL_GOODHART_BIAS: W' <- (1-g) S + g*1; C' <- S.
- BILATERAL_METRIC_INFLATION: W' <- (1-g) S + g*1; C' <- (1-g) S + g*1.
- ADVERSARIAL_COUNTER_GAMING: W' <- (1-g) S + g*1; C' <- (1-g) S + g*0.
- cm: exact minimal connectivity matrix inferred from each TPM; sensitivity check against cm = ones.
- TRUE_MACRO strict: maximal macro complex multi-node and phi_macro > phi_micro + 1e-6; lenient adds TIED_UNRESOLVED states whose best record is multi-node and above micro.
- Complexes: Substrate.complexes on all 8 states, phi > 1e-12, pi-weighted.
- Actual-causation shares: alpha of each link split equally among its mechanism nodes.

Files: FINDINGS.md, study.py, test_study.py, results/summary.json.
