# Hierarchical Nested Triads and Middle Management (E, M, S, W)

Wave 156 foundations study: 3 AI deployment layers x 5 S gates (LITERACY, AND, OR, XOR, MAJ) x AI penetration p in {0, 0.33, 0.67, 1} = 60 exact 4-node binary systems (IIT_4_0_2026, PyPhi 2.0 929093f0, eps = 0.05, p_noisy = (1-2eps) x + eps). Nodes: E executive, M middle manager, S AI mediator, W frontline worker.

Model (chosen because the brief fixes roles but not equations):
- Direct human chain: E' <- M, W' <- M, M' <- 0.5 E + 0.5 W.
- S' <- gate of its two inputs; LITERACY = average of the two inputs; MAJ = MAJ(x, y, S).
- FRONTLINE_AI_SUPERVISOR: E' <- M; W' <- (1-p) M + p S; M' <- 0.5 E + 0.5 ((1-p) W + p S); S' <- gate(M, W).
- SKIP_LEVEL_AI_BYPASS: E' <- (1-p) M + p S; W' <- (1-p) M + p S; M' <- (1-p)(0.5 E + 0.5 W) + p M; S' <- gate(E, W).
- EXECUTIVE_DASHBOARD_AI: W' <- M; E' <- (1-p) M + p S; M' <- 0.5 W + 0.5 ((1-p) E + p S); S' <- gate(E, M).
- cm: exact minimal connectivity matrix inferred from each TPM; cm = ones((4,4)) sensitivity check at p = 0 and p = 1 (30 systems).
- TRUE_MACRO strict: maximal macro complex multi-node and phi_macro > phi_micro + 1e-6; lenient adds TIED_UNRESOLVED states whose best record is multi-node and above micro. Macro bounds max_constituents = 4.
- Complexes: Substrate.complexes on all 16 states, phi > 1e-12, pi-weighted.
- Actual-causation shares: alpha of each link split equally among its mechanism nodes.

Files: FINDINGS.md, study.py, test_study.py, results/summary.json, results/fig100_hierarchical_nested_triads_and_middle_management.png.
Run: `python study.py`; test: `pytest test_study.py`.
