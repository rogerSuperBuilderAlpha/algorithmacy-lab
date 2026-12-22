# Intent Specification and Idempotent Integration in Triads (W, S, C)

Wave 190 foundations study: 3 regimes x 5 S gates (AND, OR, XOR, XNOR, MAJORITY) x competency c in {0, 0.2, 0.4, 0.6, 0.8, 1.0} = 90 exact 3-node binary systems (IIT_4_0_2026, PyPhi 2.0 929093f0). Per-node noise p_noisy = (1-eps_i) p + eps_i (1-p); human noise eps_H = 0.05; ambiguous baseline AI noise eps_S0 = 0.25.

Formalizes the two core algorithmacy competencies, intent specification and idempotent integration, on a 50/50 hybrid triad.

Baseline c = 0: W' = 0.5 C + 0.5 S, C' = 0.5 W + 0.5 S (eps_H 0.05); S' = g (eps_S 0.25). MAJORITY = MAJ(W, S, C).
- INTENT_SPECIFICATION: eps_S(c) = 0.25 - 0.24 c; W, C hybrid.
- IDEMPOTENT_INTEGRATION: if W == C: W' = (1-c) hw + c W, C' = (1-c) hc + c C; else hybrid; eps_S = 0.25.
- JOINT_ALGORITHMACY: both.

Row field x: c.
- cm: exact minimal connectivity matrix inferred from each TPM; sensitivity check against cm = ones on all 90 systems.
- TRUE_MACRO strict: maximal macro complex multi-node and phi_macro > phi_micro + 1e-6.
- Complexes: Substrate.complexes on all 8 states, phi > 1e-12, pi-weighted.
- Actual-causation shares: alpha of each link split equally among its mechanism nodes; alpha_H = alpha_W + alpha_C.

Files: FINDINGS.md, study.py, test_study.py, results/summary.json, results/fig133_intent_specification_and_idempotent_integration_in_triads.png.
Run: python study.py; test: pytest test_study.py.
