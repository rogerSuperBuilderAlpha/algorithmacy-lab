# AI Nudge, Choice Architecture and Default Options in Triads

90 exact 3-node IIT 4.0 systems on (W, S, C): 3 choice-architecture regimes (opt_out_status_quo_default, frictioned_sludge_opt_out, boost_active_choice_prompt) × u ∈ {0, 0.2, 0.4, 0.6, 0.8, 1.0} × 5 gates (AND, OR, XOR, XNOR, MAJORITY), plus a cm = ones audit of every system. PyPhi 2.0 main 929093f0, IIT_4_0_2026, ε = 0.05.

## Key results (u = 1)
- Status-quo default: all gates identical; φ_s = 0, α_S = 0.479, main complex {S} 85.1%.
- Sludge default: all gates identical; φ_s = 0, Φ = 0.136, α_S = 0.440, main complex {W, C} 91.9%.
- Boost: α_S falls to 0.213 (AND/OR); {W, C} rises to 66.5% (AND/OR) and 83.0% (XOR/XNOR); P(W = C) falls to 0.373.
- All three regimes identical at u = 0; max stationary residual 7.8e-16; no PyPhi errors or warnings.
- cm = ones differs from minimal cm only in Φ, in 10 boost XOR/XNOR systems (known Bug #28, cm overspecification).

## Reproduce
study.py summarizes results/summary.json. The full PyPhi run script is scripts/wave208_ai_nudge_choice_architecture_and_default_options_in_triads.py in the sprint root. Run tests with PYTHONPATH=. pytest -q foundations/ai_nudge_choice_architecture_and_default_options_in_triads/test_study.py from the repository root.

## Layout
- FINDINGS.md, study.py, test_study.py, results/summary.json, results/fig152_ai_nudge_choice_architecture_and_default_options_in_triads.png.
