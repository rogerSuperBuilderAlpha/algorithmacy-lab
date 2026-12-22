# Human Institutional Memory and Shared Artifacts in Quads (W, S, M, C)

Wave 192 foundations study (PR #115): 3 institutional-memory regimes x 4 gates (AND, OR, XOR, MAJORITY) x k in {0, 0.25, 0.5, 0.75, 1.0} = 60 exact 4-node binary systems (IIT_4_0_2026, PyPhi 2.0 main 929093f0, eps = 0.05).

## Model
- Nodes: 0 = W (human), 1 = S (AI mediator), 2 = M (shared institutional artifact / written record), 3 = C (human). noisy(p) = (1 - eps) p + eps (1 - p), applied to every node after mixing.
- Gates: AND = W and C; OR = W or C; XOR = W xor C; MAJORITY = MAJ(W, S, C).
- Baseline k = 0: p_W = 0.5 C + 0.5 S; p_C = 0.5 W + 0.5 S; p_S = g; p_M = 0.5 W + 0.5 C (passive write-only human log).
- human_authored_shared_artifact: p_W = 0.5 C + (0.5 - 0.5 k) S + 0.5 k M; p_C = 0.5 W + (0.5 - 0.5 k) S + 0.5 k M; p_S = g; p_M = 0.5 W + 0.5 C.
- rag_grounded_ai: p_W = 0.5 C + 0.5 S; p_C = 0.5 W + 0.5 S; p_S = (1 - k) g + k M; p_M = 0.5 W + 0.5 C.
- ai_authored_documentation: p_W = 0.5 C + (0.5 - 0.5 k) S + 0.5 k M; p_C = 0.5 W + (0.5 - 0.5 k) S + 0.5 k M; p_S = g; p_M = (1 - k)(0.5 W + 0.5 C) + k S.
- cm: exact minimal connectivity matrix inferred from each TPM; cm = ones and cm = None sensitivity checks on all 60 systems.
- Complexes: Substrate.complexes on all 16 states, complexes with phi > 1e-12, pi-weighted mass. A label such as {W, M, C} counts states where {W, M, C} appears as a complex.
- Actual-causation shares: alpha of each link split equally among its mechanism nodes. alpha_H = alpha_W + alpha_C.

## Files
- FINDINGS.md, study.py, test_study.py, results/summary.json, results/fig136_human_institutional_memory_and_shared_artifacts_in_quads.png.
- Figure index: fig135 was already used by another study, so this study uses fig136.
- Run summary: `python study.py`; test: `pytest test_study.py`.
