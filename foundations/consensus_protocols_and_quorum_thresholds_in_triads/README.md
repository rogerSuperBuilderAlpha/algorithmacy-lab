# Consensus Protocols and Quorum Thresholds in Triads (W, S, C)

Wave 172 foundations study: 3 regimes x 5 S gates (LITERACY, AND, OR, XOR, MAJ) x quorum adoption q in {0, 0.2, 0.4, 0.6, 0.8, 1.0} = 90 exact 3-node binary systems (IIT_4_0_2026, PyPhi 2.0 929093f0, eps = 0.05, c_eps(x) = (1-2eps) x + eps). Baseline q = 0 is symmetric 50/50 hybrid mediation: W' <- 0.5 c_eps(C) + 0.5 c_eps(S); C' <- 0.5 c_eps(W) + 0.5 c_eps(S); S' <- gate_eps(W, C) (MAJ includes S's own state). At adoption q both humans update as (1-q) hybrid + q c_eps(quorum target).

- UNANIMOUS_CONSENSUS_GATE: quorum = AND(W, S, C).
- TRIADIC_MAJORITY_RULE: quorum = MAJ(W, S, C).
- AI_VETO_SUPERMAJORITY: quorum = S AND (W OR C).
- Row field x: q.
- cm: exact minimal connectivity matrix inferred from each TPM; sensitivity check against cm = ones on all 90 systems.
- TRUE_MACRO strict: maximal macro complex multi-node and phi_macro > phi_micro + 1e-6; lenient adds TIED_UNRESOLVED states whose best record is multi-node and above micro.
- Complexes: Substrate.complexes on all 8 states, phi > 1e-12, pi-weighted; {W, C}, {W, S}, {S, C}, {W, S, C} complex mass, S-in-complex mass and empty-complex mass tracked.
- Stationary states: pi(0,0,0), pi(1,1,1), P(W=1), P(C=1), P(S=1), P(W=C).
- Actual-causation shares: alpha of each link split equally among its mechanism nodes; alpha_H = alpha_W + alpha_C.

Files: FINDINGS.md, study.py, test_study.py, results/summary.json, results/fig116_consensus_protocols_and_quorum_thresholds_in_triads.png.
Run: python study.py; test: pytest test_study.py.
