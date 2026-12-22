# Algorithmically Mediated 2x2 Coordination Games under IIT 4.0

Wave 129 foundations study: 5 canonical 2x2 games (Stag Hunt, Prisoner's Dilemma, Hawk-Dove, Battle of the Sexes, Matching Pennies) x 3 architectures (DIRECT, RECOMMENDER, ENFORCER) x beta in {1, 2, 4} = 45 exact 3-node systems (`IIT_4_0_2026`, PyPhi 2.0 `929093f0`). Measures stationary welfare, coordination rates, phi_s, Phi, TRUE_MACRO (strict and lenient), CG*, actual-causation shares, and the welfare-vs-autonomy Pareto structure.

- `FINDINGS.md` - full table, classes, Pareto fronts, answers, audit.
- `study.py` - loads `results/summary.json` and computes checks.
- `test_study.py` - pytest checks.
- `results/summary.json` - exact results.
