# Epistemic Calibration and Confidence Signaling in Triads (W, S, C)

Wave 177 foundations study (PR #100): 3 regimes x 5 gates (LITERACY, MAJORITY, XOR, OR, AND) x k in {0, 0.2, 0.4, 0.6, 0.8, 1.0} = 90 exact 3-node binary systems (IIT_4_0_2026, PyPhi 2.0 main 929093f0, eps = 0.05).

## Model
- Nodes: 0 = W (human), 1 = S (AI), 2 = C (human). A channel with noise e delivers n(v; e) = (1 - 2e) v + e.
- Baseline k = 0, as in Waves 168-174: P(W' = 1) = 0.5 n(C; eps) + 0.5 n(S; eps); P(C' = 1) = 0.5 n(W; eps) + 0.5 n(S; eps); S' <- n(gate; eps).
- Gates: LITERACY = 0.5W + 0.5C; MAJORITY = MAJ(W, S, C); XOR = W xor C; OR = W or C; AND = W and C.
- overconfident_ai_anchoring: both humans P(H' = 1) = (0.5 - 0.5k) n(peer; eps) + (0.5 + 0.5k) n(S; eps); S' <- n(gate; eps_S), eps_S = 0.05 + 0.20k (0.25 at k = 1).
- calibrated_uncertainty_abstention: when W != C, P(H' = 1) = 0.5(1 + k) n(peer; eps) + 0.5(1 - k) n(S; eps); when W == C, baseline 0.5 / 0.5. S' <- n(gate; eps).
- asymmetric_trust_calibration: P(W' = 1) = (0.5 + 0.5k) n(C; eps) + 0.5(1 - k) n(S; eps); P(C' = 1) = (0.5 - 0.5k) n(W; eps) + 0.5(1 + k) n(S; eps); S' <- n(gate; eps_S), eps_S = 0.05 + 0.20k. Peer weights are 1 - w_S.
- Modelling choice: eps_S degrades S's own update only; the humans read S's current state through the baseline channel n(S; eps).
- cm: exact minimal connectivity matrix inferred from each TPM; cm = ones sensitivity check on all 90 systems.
- Complexes: Substrate.complexes on all 8 states, complexes with phi > 1e-12, pi-weighted mass. Singleton mass sums {W}, {S}, {C}. EMPTY = states with no complex.
- Actual-causation shares: alpha of each link split equally among its mechanism nodes. a_H = a_W + a_C.

## Files
- FINDINGS.md, study.py, test_study.py, results/summary.json, results/fig121_epistemic_calibration_and_confidence_signaling_in_triads.png.
- Run summary: `python study.py`; test: `pytest test_study.py`.
