# Delegated Autonomy and Human Override Budget (W, S, C)

Wave 154 foundations study: 3 override regimes x 5 S gates (LITERACY, AND, OR, XOR, MAJ) x override budget u in {0, 0.1, 0.25, 0.5, 0.75, 1.0} = 90 exact 3-node binary systems (IIT_4_0_2026, PyPhi 2.0 929093f0, eps = 0.05, p = (1-2eps) x + eps). S' <- gate(W, C); MAJ = MAJ(W, S, C). u = 0 is pure algorithmic mediation in every regime; u = 1 is full exercise of the override.

- HUMAN_ON_THE_LOOP_OVERRIDE: W' <- (1-u) S + u C; C' <- (1-u) S + u W.
- ASYMMETRIC_SINGLE_APPROVER: W' <- S; C' <- (1-u) S + u W (only C overrides).
- VETO_ONLY_OVERRIDE: W', C' <- S (1-u) (humans can only veto S = 1 down to 0).
- cm: exact minimal connectivity matrix inferred from each TPM; sensitivity check against cm = ones on all 90 systems.
- TRUE_MACRO strict: maximal macro complex multi-node and phi_macro > phi_micro + 1e-6; lenient adds TIED_UNRESOLVED states whose best record is multi-node and above micro.
- Complexes: Substrate.complexes on all 8 states, phi > 1e-12, pi-weighted; {W, C}, {S, C}, {W, S} complex mass and S-in-complex mass tracked explicitly; E_phi_WC = pi-weighted phi of the {W, C} complex.
- Actual-causation shares: alpha of each link split equally among its mechanism nodes; alpha_H = alpha_W + alpha_C.

Files: FINDINGS.md, study.py, test_study.py, results/summary.json, results/fig98_delegated_autonomy_and_human_override_budget.png.
Run: `python study.py`; test: `pytest test_study.py`.
