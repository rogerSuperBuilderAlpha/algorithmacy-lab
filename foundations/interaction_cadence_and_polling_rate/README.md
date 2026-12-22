# Interaction Cadence, Batch vs Real-Time Polling and the Continuous-Time Lazy-Chain Limit (W, S, C)

Wave 147 foundations study: 3 cadence regimes x 5 gates (LITERACY, AND, OR, XOR, MAJ) x rate f in {0.05, 0.1, 0.25, 0.5, 0.75, 1.0} = 90 exact 3-node binary systems (IIT_4_0_2026, PyPhi 2.0 929093f0, eps = 0.05, p = (1-2eps) x + eps). MAJ = MAJ(W, S, C). f = 1 is the synchronous baseline in every regime.

- HUMAN_POLLING_CADENCE: W' <- f S + (1-f) W; C' <- f S + (1-f) C; S' <- g(W, C).
- ALGO_INGESTION_CADENCE: W' <- S; C' <- S; S' <- f g(W, C) + (1-f) S.
- SYNCHRONIZED_SLOW_CADENCE: W' <- f S + (1-f) W; C' <- f S + (1-f) C; S' <- f g(W, C) + (1-f) S.
- cm: exact minimal connectivity matrix inferred from each TPM; sensitivity check against cm = ones.
- TRUE_MACRO strict: maximal macro complex multi-node and phi_macro > phi_micro + 1e-6; lenient adds TIED_UNRESOLVED states whose best record is multi-node and above micro.
- Complexes: Substrate.complexes on all 8 states, phi > 1e-12, pi-weighted.
- Actual-causation shares: alpha of each link split equally among its mechanism nodes.

Files: FINDINGS.md, study.py, test_study.py, results/summary.json.
