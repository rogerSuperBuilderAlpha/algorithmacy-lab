# AI Escalation Fatigue and Alarm Desensitization in Triads (W, S, C)

Wave 215 foundations study (PR #138): 3 alert/fatigue regimes x 5 gates (AND, OR, XOR, XNOR, MAJORITY) x f in {0, 0.2, 0.4, 0.6, 0.8, 1.0} = 90 exact 3-node binary systems (IIT_4_0_2026, PyPhi 2.0 main 929093f0, eps = 0.05).

## Model
- Nodes: W (human / operator), S (AI / alert source), C (human). noisy(p) = (1 - eps) p + eps (1 - p), applied to every node after mixing.
- Gates: AND(W, C); OR(W, C); XOR(W, C); XNOR(W, C); MAJORITY = MAJ(W, S, C).
- Baseline f = 0: p_W = 0.5 S + 0.5 C; p_C = 0.5 S + 0.5 W; p_S = G(W, C).
- false_alarm_flooding: p_S = (1 - f) G + f; p_W = (1 - f)(0.5 S + 0.5 C) + f W; p_C = (1 - f)(0.5 S + 0.5 W) + f C.
- selective_operator_burnout: p_W = (1 - f)(0.5 S + 0.5 C) + f C; p_C = (1 - f)(0.5 S + 0.5 W) + f S; p_S = G.
- calibrated_alert_throttling: p_S = (1 - f) G + f AND(W, C); p_W = 0.5 S + 0.5 C; p_C = 0.5 S + 0.5 W.
- cm: exact minimal connectivity matrix inferred from each TPM; cm = ones sensitivity rerun on all 90 systems.
- Complex support: Substrate.complexes on all 8 states, main complex = largest phi with ties split equally. FULL = {W, S, C}; PURE_AI = {S}; HUMAN_ONLY = non-empty subset of {W, C}; MIXED = other; EMPTY = none.
- Actual-causation shares: alpha of each link split equally among its mechanism nodes. alpha_H = alpha_W + alpha_C.

## Files
- FINDINGS.md, study.py, test_study.py, results/summary.json, results/fig159_ai_escalation_fatigue_and_alarm_desensitization_in_triads.png.
- Run summary: `python study.py`; test: `pytest test_study.py`.
