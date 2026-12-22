# Algorithmic Personalization and Echo-Chamber Filter Bubbles (W, S, C)

Wave 171 foundations study (PR #94): 3 regimes x 5 gates (LITERACY, AND, OR, XOR, MAJ) x p in {0, 0.2, 0.4, 0.6, 0.8, 1.0} = 90 exact 3-node binary systems (IIT_4_0_2026, PyPhi 2.0 main 929093f0, base noise eps = 0.05).

## Model
- Nodes: 0 = W (human), 1 = S (AI / platform), 2 = C (human). S' <- canonical gate g(W, C) at noise eps = 0.05. LITERACY = 0.5W + 0.5C; MAJ = MAJ(W, S, C).
- c_eps(x) = (1 - 2 eps) x + eps.
- Baseline p = 0 (symmetric 50/50 hybrid mediation): P(W' = 1) = 0.5 c_eps(C) + 0.5 c_eps(S); P(C' = 1) = 0.5 c_eps(W) + 0.5 c_eps(S).
- ECHO_CHAMBER_SELF_MIRRORING: P(W' = 1) = 0.5 c_eps(C) + 0.5 [(1 - p) c_eps(S) + p c_eps(W)]; symmetric for C'. The S slot in each human's update is replaced by that human's own prior state; the peer slot is untouched.
- POLARIZING_FILTER_BUBBLE: P(W' = 1) = 0.5 (1 - p) c_eps(C) + 0.5 (1 - p) c_eps(S) + p c_eps(W); symmetric for C'. Self-echo crowds out both the peer and S.
- BIFURCATED_ENGAGEMENT_PUSH: P(W' = 1) = 0.5 c_eps(C) + 0.5 [(1 - p) c_eps(S) + p (1 - eps)]; P(C' = 1) = 0.5 c_eps(W) + 0.5 [(1 - p) c_eps(S) + p eps]. The S slot pushes W toward 1 and C toward 0.
- cm: exact minimal connectivity matrix inferred from each TPM; cm = ones sensitivity check on all 90 systems.
- TRUE_MACRO strict: maximal macro complex multi-node and phi_macro > phi_micro + 1e-6; lenient adds TIED_UNRESOLVED states.
- Complexes: Substrate.complexes on all 8 states, complexes with phi > 1e-12, pi-weighted mass. "{W, C} complex" counts states where {W, C} appears as a complex (including "{S} + {W, C}"). Singleton masses for {W} and {C} count states where that singleton appears (a state split into {W} + {C} counts for both).
- Actual-causation shares: alpha of each link split equally among its mechanism nodes. a_H = a_W + a_C. A node with no outgoing edge can still carry share as a readout through cause-direction links.
- Human alignment: P(W = C) under the stationary distribution.

## Files
- FINDINGS.md, study.py, test_study.py, results/summary.json, results/fig115_algorithmic_personalization_and_echo_chamber_filter_bubbles.png.
- Run summary: `python study.py`; test: `pytest test_study.py`.
