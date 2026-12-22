# Temporal Delay and Asynchronous Latency (W, S, D, C)

Wave 158 foundations study: 3 delay regimes x 5 S gates (LITERACY, AND, OR, XOR, MAJ) x lag/mix q in {0, 0.25, 0.5, 0.75, 1.0} = 75 exact 4-node binary systems (IIT_4_0_2026, PyPhi 2.0 929093f0, eps = 0.05, p = (1-2eps) x + eps on every node). Node order W, S, D, C, where D is an explicit 1-step delay register. S' <- gate(W, C); MAJ = MAJ(W, S, C).

- AI_LAG_BUFFER: S' <- gate(W, C); D' <- S; W', C' <- (1-q) S + q D.
- HUMAN_FEEDBACK_LAG: W', C' <- S; D' <- W; S' <- E[gate] with W's input replaced by eW = (1-q) W + q D (exact multilinear expectation).
- FAST_AI_VS_SLOW_HUMAN_CHANNEL: S' <- gate(W, C); D' <- W; W' <- (1-q) S + q C; C' <- (1-q) S + q D.
- Row field `x`: q.
- cm: exact minimal connectivity matrix inferred from each TPM; sensitivity check against cm = ones on all 75 systems.
- TRUE_MACRO strict: maximal macro complex multi-node and phi_macro > phi_micro + 1e-6; lenient adds TIED_UNRESOLVED states whose best record is multi-node and above micro.
- Complexes: Substrate.complexes on all 16 states, phi > 1e-12, pi-weighted; {W, D, C}, {W, S, D, C}, {S, C}, {W, S, C} complex mass and S-in-complex mass tracked explicitly.
- Actual-causation shares: alpha of each link split equally among its mechanism nodes; alpha_H = alpha_W + alpha_C (excludes D).

Files: FINDINGS.md, study.py, test_study.py, results/summary.json, results/fig102_temporal_delay_and_asynchronous_latency.png.
Run: `python study.py`; test: `pytest test_study.py`.
