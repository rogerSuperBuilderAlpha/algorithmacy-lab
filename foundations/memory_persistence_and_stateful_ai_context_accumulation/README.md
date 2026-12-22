# Memory Persistence and Stateful AI Context Accumulation (W, S, C, M)

Wave 175 foundations study: 3 memory architectures x 4 S gates (LITERACY, MAJORITY, XOR, COOPTIVE) x retention m in {0, 0.25, 0.5, 0.75, 1.0} = 60 exact 4-node binary systems (IIT_4_0_2026, PyPhi 2.0 929093f0, eps = 0.05, noisy(x) = (1-2eps) x + eps). Node order W, S, C, M. Base mediated triad: W' = S, C' = S, S' = g. LITERACY g = 0.5W+0.5C; MAJORITY g = MAJ(W, S, C); XOR; COOPTIVE g = AND(W, C) (COOPTIVE is not defined elsewhere in the lab; implemented as AND).

- SELF_PERSISTING_AI_MEMORY: M' = m M + (1-m) S; S' = (1-m) g + m M; W' = C' = S.
- SHARED_HUMAN_AI_CONTEXT_LOG: M' = m M + (1-m) MAJ(W, S, C); W' = C' = (1-m) S + m M; S' = g.
- HUMAN_OWNED_PRIVATE_MEMORY: M' = m M + (1-m) (0.5 W + 0.5 C); W' = C' = (1-m) S + m M; S' = g.
- Row field x: m.
- cm: exact minimal connectivity matrix inferred from each TPM; sensitivity checks against cm = ones and cm = None (PyPhi default, Bug #28) on all 60 systems.
- TRUE_MACRO strict: maximal macro complex multi-node and phi_macro > phi_micro + 1e-6 (SearchBounds max_constituents=4).
- Complexes: Substrate.complexes on all 16 states, phi > 1e-12, pi-weighted; mass of states containing each complex.
- Actual-causation shares: alpha of each link split equally among its mechanism nodes; alpha_H = alpha_W + alpha_C.

Files: FINDINGS.md, study.py, test_study.py, results/summary.json, results/fig119_memory_persistence_and_stateful_ai_context_accumulation.png.
Run: python study.py; test: pytest test_study.py.
