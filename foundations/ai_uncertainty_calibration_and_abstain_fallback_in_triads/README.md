# AI Uncertainty Calibration and Abstain Fallback in Triads

90 exact 3-node IIT 4.0 systems on (W, S, C): 3 regimes (calibrated_disagreement_abstention, overconfident_disagreement_override, selective_human_escalation) × q ∈ {0, 0.2, 0.4, 0.6, 0.8, 1.0} × 5 gates (AND, OR, XOR, XNOR, MAJORITY), plus a cm = ones audit of every system. PyPhi 2.0 main 929093f0, IIT_4_0_2026, ε = 0.05.

## Key results (q = 1)
- Calibrated abstention: φ_s = 0.1625 (AND/OR/MAJORITY), 0.0948 (XOR/XNOR); α_S = 0.280 (AND/OR/MAJORITY).
- Overconfident override: φ_s = 0.0229 (AND/OR/MAJORITY), 0.1112 (XOR), 0.0000 (XNOR); EMPTY 66.3% (AND/OR/MAJORITY).
- Selective escalation: φ_s = 0.1832 (AND/OR/MAJORITY), 0.1711 (XOR/XNOR); α_W = 0.412 > α_C = 0.300 (AND/OR/MAJORITY); α_W = 0.363, α_C = 0.367 (XOR/XNOR).
- All three regimes identical at q = 0; max stationary residual 6.7e-16; no PyPhi errors or warnings.
- cm = ones differs from minimal cm only in Φ, in 13 XOR/XNOR systems (known Bug #28, cm overspecification).

## Reproduce
study.py summarizes results/summary.json. The full PyPhi run script is scripts/wave214_ai_uncertainty_calibration_and_abstain_fallback_in_triads.py in the sprint root. Run tests with PYTHONPATH=. pytest -q foundations/ai_uncertainty_calibration_and_abstain_fallback_in_triads/test_study.py from the repository root.

## Layout
- FINDINGS.md, study.py, test_study.py, results/summary.json, results/fig158_ai_uncertainty_calibration_and_abstain_fallback_in_triads.png.
