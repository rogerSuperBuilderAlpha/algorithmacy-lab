# Hypotheses: does the candidate step formula for R3 and R4 hold at reading noise it was not fitted on? (written before any new Φ was computed)

## What is being tested

In `maj3_other_rules` (after the results were in, so post-hoc) the whole-Φ step of the two rules R3 = weights (2,1,1) quota 2 and R4 = weights (2,1,1) quota 3 sat at flip noise ε* for reading noise η = 0.10, 0.15, …, 0.40. A formula fitted all seven by eye and algebra: **ε\* = 0.5 − η(1 − 2η) / (4 − 2η)**. That formula was found after the data, so it has not been tested. This study tests it at three η that were never computed for R3 or R4: η = 0.05, 0.12 and 0.45 (0.45 is outside the fitted range 0.10 to 0.40; 0.05 is also outside it).

Predicted step positions from the formula (computed by hand now, before running):
- η = 0.05: ε* = 0.5 − 0.05·0.90 / 3.90 = **0.4884615**
- η = 0.12: ε* = 0.5 − 0.12·0.76 / 3.76 = **0.4757447**
- η = 0.45: ε* = 0.5 − 0.45·0.10 / 3.10 = **0.4854839**

Method: exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), whole Φ = largest Φ over reachable states, `dummy_party_noise.noisy_tpm`, as in `maj3_other_rules` (same `whole()`). For each rule and each η: compute whole Φ at ε* − 0.01 and ε* + 0.01, find where whole Φ crosses the geometric mean of those two values by bisection on ε down to a bracket of width 1e-6 (the same bisection `maj3_other_rules/posthoc.py` used), and compute whole Φ at ε* ± 0.002.

## What I already saw (disclosed)

All the R3/R4 numbers in `maj3_other_rules` (η = 0.10 to 0.40, and η = 0.15, 0.25, 0.30 on the 0.005 grid). I computed no Φ for R3 or R4 at η = 0.05, 0.12 or 0.45 before writing this.

## Predictions (each scored per rule, R3 and R4, so 6 cases per hypothesis unless stated)

- **H1.** The bracket (width 1e-6) found by bisection contains the formula's ε* for η = 0.05. Predicted: yes for both rules (2 of 2). "Contains" means bracket low − 1e-6 ≤ ε* ≤ bracket high + 1e-6.
- **H2.** Same at η = 0.12: yes for both rules (2 of 2).
- **H3.** Same at η = 0.45 (outside the fitted range): yes for both rules (2 of 2).
- **H4.** There is a real step at each of the 6 cases: whole Φ at ε* + 0.002 divided by whole Φ at ε* − 0.002 is above 1.3 or below 1/1.3. Predicted: yes in 6 of 6.
- **H5.** The step goes up with ε (whole Φ at ε* + 0.002 above whole Φ at ε* − 0.002), as in all seven earlier cases. Predicted: 6 of 6.
- **H6.** R3 and R4 give the same whole Φ (to within 1e-9) at every point evaluated (ε* ± 0.002 and ε* ± 0.01 at each η, 12 points per rule). Predicted: 12 of 12 equal.

## Control (stop as written if it fails)

The control gate passes, and R3 at η = 0.25 bisected the same way from ε = 0.46 to 0.465 gives a bracket within 2e-6 of the stored `maj3_other_rules` bracket (0.4642853, 0.4642859). If it fails the run stops and reports it; nothing else is scored.

## Scoring rules

Computed from `results/results.json` by `run.py --write`; each hypothesis SUPPORTED if every case in it holds, else REFUTED (with the count that held). If the formula misses, I report the miss and the actual bracket; any better formula is post-hoc and labelled.
