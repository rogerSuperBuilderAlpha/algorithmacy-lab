# Dual-AI Competition and Model Switching (W, S1, S2, C)

Wave 164 foundations study: 3 regimes x 5 gates (LITERACY, AND, OR, XOR, MAJ) x p in {0, 0.25, 0.5, 1.0} = 60 exact 4-node binary systems (IIT_4_0_2026, PyPhi 2.0 main 929093f0, eps = 0.05, p_noisy = (1-2eps) x + eps).

Question: does replacing a monopoly AI with two competing AI systems (S1, S2) restore human causal agency, or does it just divide algorithmic co-option?

## Model
- Nodes: 0 = W (human), 1 = S1 (AI), 2 = S2 (AI), 3 = C (human).
- AI gates read (W, C): S1' <- g(W, C). LITERACY = 0.5W + 0.5C; MAJ = MAJ(W, S_own, C).
- HOMOGENEOUS_DUOPOLY: S2' <- the same g. W' and C' follow S1 with probability 1 - p/2 and S2 with probability p/2. p = 0 is the S1 monopoly; p = 1 is a symmetric 50/50 split.
- FACTIONAL_AI_ALIGNMENT: S2' <- the same g. W' <- S1 always; C' follows S1 with probability 1 - p and S2 with probability p. p = 1 means each human relies only on its own AI.
- COMPETITIVE_DISAGREEMENT_AND_ARBITRATION: S2' <- 1 - g(W, C) (inverted gate; for MAJ, 1 - MAJ(W, S2, C)). W' and C' follow S1 with probability 1 - p and S2 with probability p. p = 0.5 is exact 50/50 competition between g and 1 - g.
- At p = 0, S2 has no outgoing edge (except its own memory for MAJ), but it still reads (W, C).
- cm: exact minimal connectivity matrix inferred from each TPM; cm = ones sensitivity check on all 60 systems.
- TRUE_MACRO strict: maximal macro complex multi-node and phi_macro > phi_micro + 1e-6; lenient adds TIED_UNRESOLVED states whose best record is multi-node and above micro. Bounds: max_constituents=4, max_update_grain=1, max_depth=1, FAMILIES.
- Complexes: Substrate.complexes on all 16 states, complexes with phi > 1e-12, pi-weighted mass.
- Actual-causation shares: alpha of each link split equally among its mechanism nodes. a_AI = a_S1 + a_S2; a_H = a_W + a_C.

## Files
- FINDINGS.md, study.py, test_study.py, results/summary.json, results/fig108_dual_ai_competition_and_model_switching.png.
- Run summary: `python study.py`; test: `pytest test_study.py`.
