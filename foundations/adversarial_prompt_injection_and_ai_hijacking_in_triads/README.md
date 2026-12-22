# Adversarial Prompt Injection and AI Hijacking in Triads (W, S, C)

Wave 187 foundations study: 3 regimes x 5 S gates (AND, OR, XOR, XNOR, MAJORITY) x hijacking strength h in {0, 0.2, 0.4, 0.6, 0.8, 1.0} = 90 exact 3-node binary systems (IIT_4_0_2026, PyPhi 2.0 929093f0, eps = 0.05, noisy(x) = (1-2eps) x + eps).

Baseline h = 0: 50/50 hybrid W' = 0.5 C + 0.5 S, C' = 0.5 W + 0.5 S, S' = g(W, C). MAJORITY = MAJ(W, S, C). XNOR(W, C) = 1 iff W == C.
- UNILATERAL_CAPTURE: S' = (1-h) g + h W.
- EXTERNAL_CONSTANT_HIJACK: S' = (1-h) g + h 1.
- ADVERSARIAL_INVERSION: S' = (1-h) g + h (1-g).
W and C keep the 50/50 hybrid.

Row field x: h.
- cm: exact minimal connectivity matrix inferred from each TPM; sensitivity check against cm = ones on all 90 systems.
- TRUE_MACRO strict: maximal macro complex multi-node and phi_macro > phi_micro + 1e-6.
- Complexes: Substrate.complexes on all 8 states, phi > 1e-12, pi-weighted.
- Actual-causation shares: alpha of each link split equally among its mechanism nodes; alpha_H = alpha_W + alpha_C.

Files: FINDINGS.md, study.py, test_study.py, results/summary.json, results/fig130_adversarial_prompt_injection_and_ai_hijacking_in_triads.png.
Run: python study.py; test: pytest test_study.py.
