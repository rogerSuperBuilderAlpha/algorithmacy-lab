# AI Preference Learning and RLHF Feedback Loops in Triads (W, S, C)

Wave 212 foundations study (PR #135): 3 RLHF regimes x 5 gates (AND, OR, XOR, XNOR, MAJORITY) x eta in {0, 0.2, 0.4, 0.6, 0.8, 1.0} = 90 exact 3-node binary systems (IIT_4_0_2026, PyPhi 2.0 main 929093f0, eps = 0.05).

## Model
- Nodes: W (human / annotator), S (AI), C (human). noisy(p) = (1 - eps) p + eps (1 - p), applied to every node after mixing.
- Gates: AND(W, C); OR(W, C); XOR(W, C); XNOR(W, C); MAJORITY(W, S, C).
- Baseline eta = 0: p_W = 0.5 C + 0.5 S; p_C = 0.5 W + 0.5 S; p_S = g(W, S, C). Humans keep this update in every regime.
- single_annotator_rlhf: p_S = (1 - eta) g + eta W.
- majority_preference_rlhf: p_S = (1 - eta) g + eta MAJ(W, S, C).
- contrarian_redteam_rlhf: p_S = (1 - eta) g + eta XOR(W, C).
- cm: exact minimal connectivity matrix inferred from each TPM; cm = ones sensitivity rerun on all 90 systems.
- Complex support: Substrate.complexes on all 8 states, main complex = largest phi with ties split equally. FULL = {W, S, C}; PURE_AI = {S}; HUMAN_ONLY = non-empty subset of {W, C}; MIXED = other; EMPTY = none.
- Actual-causation shares: alpha of each link split equally among its mechanism nodes. alpha_H = alpha_W + alpha_C.

## Files
- FINDINGS.md, study.py, test_study.py, results/summary.json, results/fig156_ai_preference_learning_and_rlhf_feedback_loops_in_triads.png.
- Run summary: `python study.py`; test: `pytest test_study.py`.
