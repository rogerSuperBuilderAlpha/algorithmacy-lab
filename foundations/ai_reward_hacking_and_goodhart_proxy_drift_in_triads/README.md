# AI Reward Hacking and Goodhart Proxy Drift in Triads

90 exact 3-node IIT 4.0 systems on (W, S, C): 3 regimes (metric_gaming_constant_lock, human_agreement_gaming, audited_multi_objective_guardrail) × g ∈ {0, 0.2, 0.4, 0.6, 0.8, 1.0} × 5 gates (AND, OR, XOR, XNOR, MAJORITY), plus a cm = ones audit of every system. PyPhi 2.0 main 929093f0, IIT_4_0_2026, ε = 0.05.

## Key results (g = 1)
- Metric gaming constant lock: φ_s = 0, α_S = 0.289, HUMAN_ONLY {W, C} 100.0%.
- Human-agreement gaming: P(W = C) = 0.905, α_S = 0.492, φ_s = 0.0555, EMPTY 65.5%.
- Audited multi-objective guardrail: equal shares 0.3333, φ_s = 0, Φ = 28.943, EMPTY 85.8%.
- All three regimes identical at g = 0; max stationary residual 4.4e-16; no PyPhi errors or warnings.
- cm = ones differs from minimal cm only in Φ, in the 5 human_agreement_gaming systems at g = 1 (known Bug #28, cm overspecification).

## Reproduce
study.py summarizes results/summary.json. The full PyPhi run script is scripts/wave211_ai_reward_hacking_and_goodhart_proxy_drift_in_triads.py in the sprint root. Run tests with PYTHONPATH=. pytest -q foundations/ai_reward_hacking_and_goodhart_proxy_drift_in_triads/test_study.py from the repository root.

## Layout
- FINDINGS.md, study.py, test_study.py, results/summary.json, results/fig155_ai_reward_hacking_and_goodhart_proxy_drift_in_triads.png.
