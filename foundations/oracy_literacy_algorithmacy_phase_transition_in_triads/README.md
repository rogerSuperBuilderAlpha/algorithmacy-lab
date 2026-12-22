# Oracy, Literacy, Algorithmacy Phase Transition in Triads (W, S, C)

Wave 191 foundations study: 3 paths x 5 S gates (AND, OR, XOR, XNOR, MAJORITY) x tau in {0, 0.2, 0.4, 0.6, 0.8, 1.0} = 90 exact 3-node binary systems (IIT_4_0_2026, PyPhi 2.0 929093f0, eps = 0.05, noisy(x) = (1-2eps) x + eps).

- ORACY_TO_ALGORITHMACY_DIRECT: p_W = (1-tau) C + tau S; p_C = (1-tau) W + tau S; p_S = (1-tau) 0.5 + tau g.
- LITERACY_TO_ALGORITHMACY_COOPTATION: p_W = (0.5-0.5 tau) C + (0.5+0.5 tau) S; p_C = (0.5-0.5 tau) W + (0.5+0.5 tau) S; p_S = (1-tau)(0.5 W + 0.5 C) + tau g.
- LITERACY_TO_HYBRID_MEDIATION: p_W = 0.5 C + 0.5 S; p_C = 0.5 W + 0.5 S; p_S = (1-tau)(0.5 W + 0.5 C) + tau g.
MAJORITY = MAJ(W, S, C).

Row field x: tau.
- cm: exact minimal connectivity matrix inferred from each TPM; sensitivity check against cm = ones on all 90 systems.
- TRUE_MACRO strict: maximal macro complex multi-node and phi_macro > phi_micro + 1e-6.
- Complexes: Substrate.complexes on all 8 states, phi > 1e-12, pi-weighted.
- Actual-causation shares: alpha of each link split equally among its mechanism nodes; alpha_H = alpha_W + alpha_C.

Figure: fig135 (the brief named fig134, which already belongs to Wave 184).

Files: FINDINGS.md, study.py, test_study.py, results/summary.json, results/fig135_oracy_literacy_algorithmacy_phase_transition_in_triads.png.
Run: python study.py; test: pytest test_study.py.
