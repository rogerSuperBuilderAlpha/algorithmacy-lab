# Explicit Human Protocols, Constitutional Rules and Peer Norms vs Algorithmic Mediation (W, S, C)

Wave 151 foundations study: 3 protocol regimes x 5 S gates (LITERACY, AND, OR, XOR, MAJ) x protocol adherence r in {0, 0.1, 0.25, 0.5, 0.75, 1.0} = 90 exact 3-node binary systems (IIT_4_0_2026, PyPhi 2.0 929093f0, eps = 0.05, p = (1-2eps) x + eps). S' <- gate(W, C); MAJ = MAJ(W, S, C). r = 0 is pure algorithmic mediation in every regime; r = 1 is full adherence to the human protocol.

- CONSENSUS_VETO_PROTOCOL (two-key unanimity): W', C' <- (1-r) S + r (W and C).
- TURN_TAKING_ALTERNATION (red-team / devil's advocate): W' <- (1-r) S + r C; C' <- (1-r) S + r (1 - W).
- MAJORITY_CHARTER_RULE (AI gets one vote out of three): W', C' <- (1-r) S + r MAJ(W, S, C).
- cm: exact minimal connectivity matrix inferred from each TPM; sensitivity check against cm = ones.
- TRUE_MACRO strict: maximal macro complex multi-node and phi_macro > phi_micro + 1e-6; lenient adds TIED_UNRESOLVED states whose best record is multi-node and above micro.
- Complexes: Substrate.complexes on all 8 states, phi > 1e-12, pi-weighted; {W, C} complex mass and S-in-complex mass tracked explicitly.
- Actual-causation shares: alpha of each link split equally among its mechanism nodes; alpha_H = alpha_W + alpha_C.

Files: FINDINGS.md, study.py, test_study.py, results/summary.json, results/wc_complex_phi.json (phi of the {W, C} complex), results/fig95_human_protocol_and_norm_codification.png.
Run: `python study.py`; test: `pytest test_study.py`.
