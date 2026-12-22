# Dual-AI Competition and Multi-Vendor Mediation in Quads (W, S1, S2, C)

Wave 184 foundations study (PR #107): 3 architectures x 4 gates (LITERACY, MAJORITY, XOR, AND) x c in {0, 0.25, 0.5, 0.75, 1.0} = 60 exact 4-node binary systems (IIT_4_0_2026, PyPhi 2.0 main 929093f0, eps = 0.05).

## Model
- Nodes: 0 = W (human), 1 = S1 (AI), 2 = S2 (second AI), 3 = C (human). noisy(x) = (1 - 2 eps) x + eps, applied to every node after mixing.
- Gates: LITERACY g = 0.5 W + 0.5 C; MAJORITY g = MAJ(W, S1, C); XOR g = W xor C; AND g = W and C.
- split_vendor_mediation: W' = 0.5 C + 0.5 S1; C' = 0.5 W + 0.5 ((1 - c) S1 + c S2); S1' = g; S2' = g. At c = 0, S2 is a passive parallel model; as c -> 1, C moves its AI channel from S1 to S2.
- contrarian_red_team_ai: S1' = g; S2' = 1 - g; W' = 0.5 C + 0.5 ai; C' = 0.5 W + 0.5 ai, with ai = (1 - c) S1 + c (0.5 S1 + 0.5 S2).
- ai_to_ai_crosscheck: W' = 0.5 C + 0.5 (0.5 S1 + 0.5 S2); C' = 0.5 W + 0.5 (0.5 S1 + 0.5 S2); S1' = (1 - c) g + c S2; S2' = (1 - c) g + c S1. The brief fixes the c = 0 baseline only for split_vendor_mediation; here the humans read the S1/S2 average at every c.
- cm: exact minimal connectivity matrix inferred from each TPM; cm = ones and cm = None sensitivity checks on all 60 systems.
- Complexes: Substrate.complexes on all 16 states, complexes with phi > 1e-12, pi-weighted mass. A label such as {W, C} counts states where {W, C} appears as a complex.
- Actual-causation shares: alpha of each link split equally among its mechanism nodes. alpha_AI = alpha_S1 + alpha_S2; alpha_H = alpha_W + alpha_C.

## Files
- FINDINGS.md, study.py, test_study.py, results/summary.json, results/fig134_dual_ai_competition_and_multi_vendor_mediation_in_quads.png.
- Run summary: `python study.py`; test: `pytest test_study.py`.
