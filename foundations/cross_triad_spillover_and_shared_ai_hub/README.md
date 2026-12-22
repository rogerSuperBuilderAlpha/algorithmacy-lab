# Cross-Triad Spillover and Shared AI Hub (W1, C1, S, W2)

Wave 163 foundations study: 3 regimes x 5 S gates (LITERACY, AND, OR, XOR, MAJ) x coupling p in {0, 0.33, 0.67, 1.0} = 60 exact 4-node binary systems (IIT_4_0_2026, PyPhi 2.0 929093f0, eps = 0.05, p_noisy = (1-2eps) x + eps on every node). Node order W1, C1, S, W2: internal human dyad (W1, C1), shared AI hub S, external stakeholder W2. MAJ includes S's own state.

- SHARED_MODEL_CROSS_TRAINING: W1' <- (1-p) C1 + p S; C1' <- (1-p) W1 + p S; W2' <- S; S' <- E[gate] on (W1, (1-p) C1 + p W2).
- SILOED_TEAM_VS_SHARED_AI_BRIDGE: W1' <- (1-p) C1 + p S; C1' <- (1-p) W1 + p S; W2' <- S; S' <- E[gate] on ((1-p) W1 + p C1, (1-p) C1 + p W2).
- EXTERNAL_CAPTURE_VIA_SHARED_HUB: W1', C1' <- S; W2' <- 0.8 W2 + 0.2 S; S' <- (1-p) gate(W1, C1) + p W2.
- Mixed gate inputs use the exact multilinear expectation of the gate. Row field x: p.
- cm: exact minimal connectivity matrix inferred from each TPM; sensitivity check against cm = ones on all 60 systems.
- TRUE_MACRO strict: maximal macro complex multi-node and phi_macro > phi_micro + 1e-6; lenient adds TIED_UNRESOLVED states whose best record is multi-node and above micro.
- Complexes: Substrate.complexes on all 16 states, phi > 1e-12, pi-weighted; {W1, C1}, {W1, C1, S}, {S, W2}, {W1, C1, S, W2} complex mass and S-in-complex mass tracked; E_phi_W1C1 = pi-weighted phi of the {W1, C1} complex.
- Alignment: stationary P(W1 = C1) and P(W1 = W2).
- Actual-causation shares: alpha of each link split equally among its mechanism nodes; internal share = alpha_W1 + alpha_C1.

Files: FINDINGS.md, study.py, test_study.py, results/summary.json, results/fig107_cross_triad_spillover_and_shared_ai_hub.png.
Run: python study.py; test: pytest test_study.py.
