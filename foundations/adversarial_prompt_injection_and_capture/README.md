# Adversarial Prompt Injection and Capture (W, S, C)

Wave 159 foundations study: 3 attacks x 5 S gates (LITERACY, AND, OR, XOR, MAJ) x attack strength c in {0, 0.2, 0.4, 0.6, 0.8, 1.0} = 90 exact 3-node binary systems (IIT_4_0_2026, PyPhi 2.0 929093f0, eps = 0.05, p_noisy = (1-2eps) x + eps).

- Humans keep following S: W' <- S, C' <- S.
- Normal S: S' <- gate(W, C); LITERACY = 0.5W+0.5C; MAJ = MAJ(W, S, C).
- UNILATERAL_CAPTURE_BY_W: S' <- (1-c) gate + c W.
- CONSTANT_INJECTION_HIJACK: S' <- (1-c) gate + c * 1.
- INVERSION_POISONING: S' <- (1-c) gate + c (1 - gate).
- cm: exact minimal connectivity matrix inferred from each TPM; cm = ones sensitivity check on all 90 systems.
- TRUE_MACRO strict: maximal macro complex multi-node and phi_macro > phi_micro + 1e-6; lenient adds TIED_UNRESOLVED states whose best record is multi-node and above micro.
- Complexes: Substrate.complexes on all 8 states, phi > 1e-12, pi-weighted.
- Actual-causation shares: alpha of each link split equally among its mechanism nodes.

Files: FINDINGS.md, study.py, test_study.py, results/summary.json, results/fig103_adversarial_prompt_injection_and_capture.png.
Run: `python study.py`; test: `pytest test_study.py`.
