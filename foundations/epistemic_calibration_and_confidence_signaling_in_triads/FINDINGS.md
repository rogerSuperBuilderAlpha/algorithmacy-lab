# Findings: Epistemic Calibration and Confidence Signaling in Triads (Wave 177, IIT 4.0 2026)

- PyPhi commit: `929093f0d152741ae2c10ad6af809eaf34753a51` (wmayner/pyphi main); formalism IIT_4_0_2026; eps = 0.05.
- 90 systems, 4 worker processes; 0 issues, 0 warnings, 0 non-finite values; max stationary residual 1.3e-15.
- At k = 0 the three regimes are the same system for every gate: mean P(W = C) 0.765, E[phi_s] 0.1183, a_S 34.6%, a_H 65.4%, {W, S, C} 63.9%, {W, C} 28.1%.

## overconfident_ai_anchoring: does misplaced trust in a degrading AI hand causal share to S?
**Yes. Mean a_S rises at every step even though S's own noise grows from 0.05 to 0.25. The human dyad {W, C} disappears, and at k = 1 many states have no complex.**
- Mean a_S: 34.6% (k = 0) -> 36.6% -> 39.1% -> 41.8% -> 44.8% -> 47.9% (k = 1). Mean a_H falls 65.4% -> 52.1%. Every gate gains S share; at k = 1, a_S is 47.0% (LITERACY), 49.4% (MAJORITY), 49.3% (XOR), 46.9% (OR, AND).
- Mean P(W = C) rises 0.765 -> 0.905: both humans follow the same S, so they agree more while depending on each other less.
- Mean {W, C}: 28.1% -> 68.1% (k = 0.2) -> 63.7% -> 31.1% -> 26.6% -> 0% (k = 1). Mean {W, S, C}: 63.9% -> 22.6% -> 27.0% -> 46.7% -> 53.2% -> 52.0%.
- Mean EMPTY: 0% through k = 0.4, 5.8% (k = 0.6), 7.4% (k = 0.8), 42.3% (k = 1). At k = 1: OR and AND no complex 71.6%, MAJORITY 49.1%, LITERACY and XOR 9.5%.
- LITERACY and XOR at k = 1 keep {W, S, C} at 90.5%; OR and AND keep it at only 18.9%.
- Mean E[phi_s] stays high: 0.1183 -> 0.1409 (k = 0.8) -> 0.1363 (k = 1).
- At k = 1 humans stop reading their peer, so the minimal cm drops the peer links.

## calibrated_uncertainty_abstention: does selective abstention preserve {W, C} and a_H without losing agreement?
**It preserves and grows {W, C} and raises a_H, but it does not preserve agreement: P(W = C) falls sharply.**
- Mean a_H: 65.4% (k = 0) -> 67.1% -> 68.9% -> 70.9% -> 73.1% -> 75.5% (k = 1). Mean a_S: 34.6% -> 24.5%.
- Mean {W, C}: 28.1% -> 38.9% -> 42.8% -> 48.3% -> 56.7% -> 70.7%. Mean {W, S, C}: 63.9% -> 28.5%. {W, S} and {S, C} are 0% for k > 0.
- Mean P(W = C): 0.765 -> 0.732 -> 0.688 -> 0.625 -> 0.527 -> 0.358. Every gate falls; XOR falls furthest, 0.691 -> 0.299.
- At k = 1, all five gates have P(W = C) 0.373 except XOR (0.299), and E[phi_s] is 0.0696 in LITERACY, MAJORITY, OR and AND.
- When the humans disagree, abstention makes them copy each other, which swaps their states rather than settling them; agreement drops.
- Abstention adds self-dependence: for k > 0 the minimal cm gains W -> W and C -> C.

## asymmetric_trust_calibration: can one calibrated human anchor {W, C}, or is C pulled into {S, C}?
**{W, C} is not anchored. The over-trusting C gains causal share, and {S, C} grows; at k = 1 {W, C} is 0%.**
- Mean a_C: 32.7% (k = 0) -> 34.2% -> 36.0% -> 38.2% -> 40.9% -> 43.8% (k = 1). Mean a_W: 32.7% -> 25.9%. Mean a_S: 34.6% -> 30.3%. Mean a_H rises 65.4% -> 69.7%, driven by C.
- Mean {W, C}: 28.1% -> 56.8% (k = 0.2) -> 50.2% -> 33.8% -> 31.2% -> 0% (k = 1). Mean {S, C}: 4.0% -> 14.9% -> 17.4% -> 22.5% -> 23.1% -> 32.3%.
- Mean P(W = C): 0.765 -> 0.557.
- LITERACY: {S, C} 29.8%, 48.2%, 54.4%, 60.4%, 100% from k = 0.2 to 1. C is captured into {S, C}.
- XOR: {W, S, C} grows to 100% at k = 0.8 and 1, so the asymmetry is absorbed into the full triad.
- OR and AND at k = 1: no complex 65.3%; {S, C} 22.5%. MAJORITY at k = 1: no complex 45.8%.
- Mean EMPTY at k = 1: 35.3%.
- At k = 1, W stops reading S and C stops reading W; the minimal cm is a chain.

## PyPhi 2.0 audit
- Max stationary residual 1.3e-15; 0 exceptions, 0 warnings, 0 non-finite values.
- cm = ones vs minimal cm on all 90 systems: 6 differences, all with d phi_s = 0 and only Phi changed: overconfident_ai_anchoring / MAJORITY / k = 1 (d Phi 1.067), and calibrated_uncertainty_abstention / XOR / k = 0.2, 0.4, 0.6, 0.8, 1.0 (d Phi 0.460, 0.541, 0.445, 0.234, 0.107). This is the known cm over-specification pattern (Bug #28). No new bug, no new reproducer.
