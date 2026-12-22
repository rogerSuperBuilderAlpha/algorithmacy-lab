# Human Training and Algorithmic-Literacy Skill Decay (W, S, C)

Wave 168 foundations study: 3 regimes x 5 gates (LITERACY, AND, OR, XOR, MAJ) x s in {0, 0.2, 0.4, 0.6, 0.8, 1.0} = 90 exact 3-node binary systems (IIT_4_0_2026, PyPhi 2.0 main 929093f0, AI noise eps_S = 0.05).

## Model
- Nodes: 0 = W (human), 1 = S (AI), 2 = C (human). S' <- canonical gate g(W, C) at noise eps_S = 0.05: P(S' = 1) = (1 - 2 eps_S) g + eps_S. LITERACY = 0.5W + 0.5C; MAJ = MAJ(W, S, C).
- A channel with noise e delivers n(v; e) = (1 - 2e) v + e. The noise is applied inside each channel before mixing, as in the deskilling equation given in the brief.
- DESKILLING_ASYMMETRIC_NOISE: P(W' = 1) = 0.5 n(C; eps_H) + 0.5 n(S; eps_S), with eps_H = 0.05 + 0.40 s (0.45 at s = 1); symmetric for C'. The peer/AI weight stays 50/50.
- EXPERT_NOVICE_SKILL_GAP: W is the expert: P(W' = 1) = 0.5 n(C; 0.05) + 0.5 n(S; 0.05). C is the novice: P(C' = 1) = 0.5(1 - s) n(W; eps_C) + (0.5 + 0.5 s) n(S; 0.05), with eps_C = 0.05 + 0.40 s.
- MANUAL_DRILL_RECOVERY: both humans: P(H' = 1) = w_peer n(peer; eps_H) + (1 - w_peer) n(S; 0.05), with eps_H = 0.35 - 0.30 s and w_peer = 0.2 + 0.6 s (peer 0.2 / AI 0.8 at s = 0; peer 0.8 / AI 0.2 at s = 1).
- cm: exact minimal connectivity matrix inferred from each TPM; cm = ones sensitivity check on all 90 systems.
- TRUE_MACRO strict: maximal macro complex multi-node and phi_macro > phi_micro + 1e-6; lenient adds TIED_UNRESOLVED states.
- Complexes: Substrate.complexes on all 8 states, complexes with phi > 1e-12, pi-weighted mass. "{W, C} complex" counts states where {W, C} appears as a complex (including "{S} + {W, C}").
- Actual-causation shares: alpha of each link split equally among its mechanism nodes. a_H = a_W + a_C.

## Files
- FINDINGS.md, study.py, test_study.py, results/summary.json, results/fig112_human_training_and_algorithmic_literacy_skill_decay.png.
- Run summary: `python study.py`; test: `pytest test_study.py`.
