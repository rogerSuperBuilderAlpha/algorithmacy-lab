# Delegation vs Automation Boundary in Triads

90 exact 3-node IIT 4.0 systems on (W, S, C): 3 automation paradigms (human_in_the_loop_delegation, human_on_the_loop_supervision, human_out_of_the_loop_automation) × a ∈ {0, 0.2, 0.4, 0.6, 0.8, 1.0} × 5 gates (AND, OR, XOR, XNOR, MAJORITY), plus a cm = ones audit of every system. PyPhi 2.0 main 929093f0, IIT_4_0_2026, ε = 0.05.

## Key results (a = 1)
- Delegation: α_S = 0.423 (AND/OR), 0.459 (XOR/XNOR), 0.472 (MAJORITY); EMPTY complex 72.3% (AND/OR), {W, S, C} 84.0% (XOR/XNOR).
- Supervision: every gate equals baseline MAJORITY: φ_s = 0.1230, α_S = 0.391, {W, C} 26.0%, {W, S, C} 74.0%.
- Automation: main complex {S} 100%, φ_s = 0, α_S = 0.655, P(W = C) = 0.905.
- All three paradigms identical at a = 0; cm = ones matches minimal cm everywhere; max stationary residual 2.5e-15; no PyPhi issues.

## Reproduce
study.py summarizes results/summary.json. The full PyPhi run script is scripts/wave204_delegation_vs_automation_boundary_in_triads.py in the sprint root. Run tests with pytest foundations/delegation_vs_automation_boundary_in_triads from the repository root.

## Layout
- FINDINGS.md, study.py, test_study.py, results/summary.json, results/fig148_delegation_vs_automation_boundary_in_triads.png.
