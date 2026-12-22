# Findings: Hierarchical Oversight and Human Supervisor Escalation (Wave 180, IIT 4.0 2026)

- PyPhi commit: `929093f0d152741ae2c10ad6af809eaf34753a51` (wmayner/pyphi main); formalism IIT_4_0_2026; eps = 0.05.
- 60 systems, 4 worker processes; 0 issues, 0 warnings, 0 non-finite values; max stationary residual 1.4e-15.
- At e = 0 the three architectures are the same system for every gate: mean P(W = C) 0.760, E[phi_s] 0, E[Phi] 10.23, alpha_S 26.9%, alpha_H_sup 12.4%, alpha_humans 73.1%, {W, S, C} 62.1%, {W, C} 24.1%. The whole 4-node system has phi_s = 0 because H is a readout.

## exception_escalation_to_supervisor: does escalation on disagreement build {W, C, H} and reduce alpha_S?
**alpha_S falls modestly, but {W, C, H} never appears and the whole system stays reducible (phi_s = 0).**
- Mean alpha_S: 26.9% (e = 0) -> 25.7% -> 24.6% -> 23.6% -> 22.6% (e = 1). Mean alpha_H_sup: 12.4% -> 19.4%. Mean alpha_humans: 73.1% -> 77.4%.
- Mean {W, C, H}: 0% at every e. Mean {W, S, C}: 62.1% -> 60.7% -> 59.7% -> 57.7% -> 57.7%. Mean {W, C}: 24.1% -> 33.1% -> 38.3% (e = 0.5) -> 25.2% -> 25.4%.
- Mean E[phi_s] = 0 at every e. Mean E[Phi] rises 10.23 -> 75.45.
- Mean P(W = C): 0.760 -> 0.747.
- At e = 1, H is read only when W != C, and the supervisor's influence shows up as small {W, H} / {C, H} pieces (AND: 3.5% each) rather than a {W, C, H} complex.

## supervisor_overrides_ai_output: does continuous supervisory co-gating shift share from S to H and expand {W, C, H}?
**Yes. Causal share moves from S to H, and {W, C, H} becomes the dominant complex.**
- Mean alpha_S: 26.9% -> 24.4% -> 22.2% -> 18.6% -> 14.8% (e = 1). Mean alpha_H_sup: 12.4% -> 16.5% -> 20.2% -> 22.4% -> 24.8%. Mean alpha_humans: 73.1% -> 85.2%.
- Mean {W, C, H}: 0% -> 0% -> 27.4% (e = 0.5) -> 51.0% -> 63.7% (e = 1). Mean {W, S, C}: 62.1% -> 52.0% -> 10.0% -> 0% -> 0%.
- At e = 1 every gate has {W, C, H} as the dominant complex at 63.7%, with {W, C}, {W, H}, {C, H} at 12.1% each.
- Mean E[phi_s] of the whole system peaks at the intermediate blend: 0 -> 0.0291 -> 0.0598 (e = 0.5) -> 0.0291 -> 0.
- Mean P(W = C): 0.760 -> 0.712 (e = 0.5) -> 0.758 (e = 1).
- At e = 1, LITERACY with H in place of S reproduces the baseline structure: P(W = C) 0.758 and {W, C, H} 63.7%, matching baseline {W, S, C} 63.7%.

## rubber_stamp_supervisor_capture: does a rubber-stamp supervisor create an {S, H} bottleneck or hide AI co-option?
**No {S, H} complex appears. Instead the rubber stamp pulls S and H into the full complex {W, S, C, H}, and S keeps its causal share: co-option through H is hidden inside the whole system, not isolated in {S, H}.**
- {S, H}: 0% at every e and gate.
- Mean {W, S, C, H}: 0% through e = 0.5, 20.7% (e = 0.75), 46.4% (e = 1). At e = 1, {W, S, C, H} is dominant for LITERACY (42.0%), MAJORITY (58.2%) and AND (54.7%); XOR stays {W, C} dominant (52.6%, {W, S, C, H} 30.8%).
- Mean alpha_S: 26.9% -> 27.1% -> 27.3% -> 25.9% -> 24.2%. Mean alpha_H_sup: 12.4% -> 24.5%. Mean alpha_W = alpha_C: 30.4% -> 25.6%.
- Mean {W, C, H}: 0% at every e. Mean {W, C}: 24.1% -> 45.2% -> 62.3% -> 78.2% (e = 0.75) -> 39.7%.
- Mean E[phi_s]: 0 -> 0.0296 -> 0.0639 -> 0.0939 -> 0.0993.
- Mean P(W = C): 0.760 -> 0.716.
- At e = 1, LITERACY also shows {W, S, H} and {S, C, H} at 14.9% each.
- Mean E[Phi] is very large at intermediate e (559.49 at e = 0.5; MAJORITY 1668.89 at e = 0.5).

## PyPhi 2.0 audit
- Max stationary residual 1.4e-15; 0 exceptions, 0 warnings, 0 non-finite values.
- cm = ones vs minimal cm on all 60 systems: 11 differences, all with |d phi_s| < 1e-12 and only Phi changed. Largest: exception_escalation_to_supervisor / XOR / e = 1, d Phi 9.078. This is the known cm over-specification pattern (Bug #28). No new bug, no new reproducer.
