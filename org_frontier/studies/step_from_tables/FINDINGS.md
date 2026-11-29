# The step position and its size can be read off the transition table: five of six predictions at never-computed settings held, to the last digit

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), whole Φ = largest Φ over reachable states, `noisy_tpm`. Hypotheses and the derivation committed first (`7c4ba664bd4783cb384f1513a53a7602b48094dd`).
Results: `results/results.json` (pre-registered), `results/posthoc.json` (post-hoc). Control passed: MAJ4 at η = 0.25 gives 0.0190329 at ε = 0.4165 and 0.0758625 at ε = 0.4168 (stored 0.019033, 0.075863).
Disclosure: the derivation was made after I had seen the earlier brackets (listed in `hypotheses.md`), so those are retrodiction. I computed no whole Φ at any of the seven new settings before writing the predictions.

**Scores: H1, H2, H4, H5, H6 supported; H3 refuted (5 of 6 supported).**

| case | n, quota, η | class | predicted ε* | bracket (width ≤ 10⁻⁶) | jump factor |
|---|---|---|---|---|---|
| A1 | 4, 3, 0.10 | ones | 0.4428571 | (0.4428564, 0.4428571] | 4.0000 |
| A2 | 4, 3, 0.35 | ones | 0.4329787 | (0.4329779, 0.4329787] | 4.0000 |
| B1 | 5, 3, 0.10 | ones | 0.4900000 | (0.4899992, 0.4900000] | 5.0000 |
| B2 | 5, 3, 0.35 | ones | 0.4675735 | (0.4675727, 0.4675735] | 5.0000 |
| C1 | 4, 3, 0.10 | zeros | 0.4945205 | none (window ratio 1.012 < 1.02) | |
| C2 | 4, 3, 0.35 | zeros | 0.4786130 | (0.4786122, 0.4786130] | 1.5515 |
| D1 | 5, 4, 0.25 | ones | 0.4000000 | (0.3999992, 0.4000000] | 5.0000 |

- **H1 SUPPORTED.** MAJ4's first step is inside its bracket at both new η, with the bracket's upper end at the predicted value to seven digits.
- **H2 SUPPORTED.** The same for MAJ5 at η = 0.10 (ε = 0.49, among the decay steps) and 0.35.
- **H3 REFUTED as pre-registered.** C2 (MAJ4 second step, η = 0.35) is inside its bracket; C1 failed my own screening rule: the window ends differ by a factor of only 1.012 (I required > 1.02), so no bracket was made. See post-hoc.
- **H4 SUPPORTED.** MAJ5 with quota 4 (four of five) at η = 0.25 steps at 0.4000000, a different rule from the ones the formula was derived on (low confidence beforehand).
- **H5 SUPPORTED.** The jump factor is n to five digits: 3.99998 and 3.99998 (n = 4), 4.99996 and 4.99997 (n = 5).
- **H6 SUPPORTED.** At all four cases the minimum-information partition just below the step cuts the outputs of exactly one party (2 parts, one party's row of the cut matrix), and just above it is the full partition (n + 1 parts).

## Post-hoc (after results.json; not scored)

- **Retrodiction.** The derivation's formula lies inside all eight brackets I had seen before deriving it (MAJ3 at η = 0.25; MAJ4 first and second steps at η = 0.25 and 0.30; MAJ5 at η = 0.15, 0.25, 0.30). This replaces the fitted "(n−1)" divisor, which `maj5_formula_test` refuted.
- **C1 with the screening rule removed.** Bisecting the C1 window anyway gives the bracket (0.4945198, 0.4945205], which contains the prediction 0.4945205; the step is small (factor 1.051). So the derivation was right at C1; my threshold was too strict for a step this small, and H3 stays refuted as written.
- **Why the brackets end exactly on the prediction.** At ε = ε* the two one-party cuts score exactly the same and PyPhi's tie-break takes the larger Φ, so whole Φ jumps at the predicted value itself, not just near it.
- **The second class (C2, factor 1.55).** The jump factor is not n here. A likely reason is that whole Φ at that step is the maximum over two classes of states, so the dual class takes over from a class whose Φ is already higher than the dual class's own pre-step value; I did not test this.

## Limits

Equal-weight parties only (weighted rules such as R3/R4 need a separate derivation: the least pivotal party sets the out-cut), the two equal-party states only (all on, all off); n = 4 and 5; two η per rule; one non-majority quota. Where PyPhi's tie handling or reachable states differ, the derivation would not apply. No claim about parties with different noise.

## Reproduce

`python org_frontier/studies/step_from_tables/run.py --quick`, then `run.py --write` and `posthoc.py --write`.
