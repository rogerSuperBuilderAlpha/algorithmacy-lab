# AI Sycophancy and Confirmation Bias in Triads

90 exact 3-node IIT 4.0 systems on (W, S, C): 3 sycophancy regimes (single_user_sycophancy, consensus_sycophancy, mutual_flattery_echo_chamber) × s ∈ {0, 0.2, 0.4, 0.6, 0.8, 1.0} × 5 gates (AND, OR, XOR, XNOR, MAJORITY), plus a cm = ones audit of every system.

## Key results
- Single-user sycophancy at s = 1: α_W = 0.394, α_S = 0.350, α_C = 0.256 for every gate; {W, C} main complex 34.0%.
- Consensus sycophancy at s = 1: equal shares 0.3333 each; {W, S, C} 63.7%.
- Mutual flattery at s = 1: α_S = 0.454, {W, C} = 0%, {W, S, C} = 90.5%, P(W = C) = 0.905.
- cm = ones matches minimal cm everywhere; max stationary residual 1.6e-15; no PyPhi issues.

## Layout
- FINDINGS.md, study.py, test_study.py, results/summary.json, results/fig144_ai_sycophancy_and_confirmation_bias_in_triads.png.
