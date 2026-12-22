# Exogenous Environment, Sensor Gatekeeping and Performative Feedback Loops (E, W, S, C)

Wave 144 foundations study: 4 environment-access architectures x 5 gates (LITERACY, AND, OR, XOR, MAJ) x world coupling w in {0.1, 0.4, 0.8} = 60 exact 4-node binary systems (IIT_4_0_2026, PyPhi 2.0 929093f0, eps = 0.05, rho_E = 0.85).

Definitions (W, S, C: p = (1-2eps) x + eps; environment persistence persist(E) = rho_E if E = 1 else 1 - rho_E; MAJ = MAJ(W, S, C)):
- SHARED_WORLD: E exogenous; W', C' <- w E + (1-w) S; S' <- g(W, C).
- ALGO_GATEKEEPER: E exogenous; S' <- w E + (1-w) g(W, C); W', C' <- S.
- ASYMMETRIC_SENSOR: E exogenous; W' <- w E + (1-w) S; C' <- S; S' <- g(W, C).
- PERFORMATIVE_LOOP: W', C' <- S; S' <- w E + (1-w) g(W, C); E' <- (1-w) persist(E) + w ((1-2eps) S + eps).
- cm: exact minimal connectivity matrix inferred from each TPM; sensitivity check against cm = ones.
- Complexes: Substrate.complexes on all 16 states, phi > 1e-12, pi-weighted.
- TRUE_MACRO (strict): maximal macro complex is multi-node and phi_macro > phi_micro + 1e-6. Triad = (W, S, C) substrate with E marginalized by its stationary marginal.
- Actual-causation shares: alpha of each link split equally among its mechanism nodes.

Files: FINDINGS.md, study.py, test_study.py, results/summary.json.
