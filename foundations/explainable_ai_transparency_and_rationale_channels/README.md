# Explainable-AI Transparency and Rationale Channels (W, S, R, C)

Wave 167 foundations study: 3 regimes x 5 gates (LITERACY, AND, OR, XOR, MAJ) x x in {0, 0.33, 0.67, 1.0} = 60 exact 4-node binary systems (IIT_4_0_2026, PyPhi 2.0 main 929093f0, eps = 0.05, p_noisy = (1-2eps) x + eps).

An explainable-AI rationale channel R is added beside the mediated triad (W, S, C).

## Model
- Nodes: 0 = W (human), 1 = S (AI), 2 = R (rationale channel), 3 = C (human).
- S' <- canonical gate g(W, C). LITERACY = 0.5W + 0.5C; MAJ = MAJ(W, S, C).
- FAITHFUL_RATIONALE_CHANNEL: R' <- XNOR(W, C) (1 if W == C, else 0). If R == 1, both humans follow S. If R == 0 (the rationale flags human disagreement), both humans bypass S (W' <- C, C' <- W) with probability x and follow S with probability 1 - x. At x = 0 both humans always follow S.
- POST_HOC_RATIONALIZATION: R' <- S with probability x, and XNOR(W, C) with probability 1 - x. If S == R (the explanation agrees with the AI), humans follow S; if S != R, humans bypass S (W' <- C, C' <- W). The brief fixes the human rule by S == R and lets x control only how post-hoc R is.
- COUNTERFACTUAL_CHALLENGE_EXPLANATION: R' <- 1 - S. Both humans follow S with probability 1 - x/2 and R with probability x/2. x = 0 is pure S; x = 1 is a 50/50 split between S and the counterfactual R.
- The humans' conditions use the current values of S and R, i.e. the rationale and recommendation produced at the previous step.
- cm: exact minimal connectivity matrix inferred from each TPM; cm = ones sensitivity check on all 60 systems.
- TRUE_MACRO strict: maximal macro complex multi-node and phi_macro > phi_micro + 1e-6; lenient adds TIED_UNRESOLVED states whose best record is multi-node and above micro. Bounds: max_constituents=4, max_update_grain=1, max_depth=1, FAMILIES.
- Complexes: Substrate.complexes on all 16 states, complexes with phi > 1e-12, pi-weighted mass. "WC complex" counts states where {W, C} appears as a complex.
- Actual-causation shares: alpha of each link split equally among its mechanism nodes. a_S + a_R is the combined share of the AI and its rationale channel; a_H = a_W + a_C.

## Files
- FINDINGS.md, study.py, test_study.py, results/summary.json, results/fig111_explainable_ai_transparency_and_rationale_channels.png.
- Run summary: `python study.py`; test: `pytest test_study.py`.
