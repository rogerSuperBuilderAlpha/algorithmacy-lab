# five_party_weighted: does the ones-class table formula hold for five-party weighted rules?

Written and committed before any new Phi was computed for these weighted five-party rules. Status: pre-registered.

## Background

The ones-class step formula ε* = g(all minus i*) / (g(all) + g(all minus i*)), with i* a least-pivotal party, has held for equal-weight majority rules including MAJ5 (`step_from_tables`, #1173) and for four-party weighted rules in the all-on state (`weighted_step_test`, #1179; `weighted_state_step`, #1181). I have not measured any uneven five-party weighted rule (five parties plus the source: a six-node system).

This study tests the same table formula, prospectively, on the all-on state of three new rules, at η already used in the four-party work. The jump factor, if the cheapest cut switches from a single least-pivotal party's outputs to the 6-part full partition, should be 5: the single-party cut has 5 severed connections (normalization 1/5) and the full partition has 25 (normalization 1/25), matching the 4-party pattern that gave a jump of 4.

## Cases

Setup: `dummy_party_noise.noisy_tpm`, PyPhi pin b78d0e342, per-state Φ from `new_big_phi.sia` for the all-on state 111111. Predictions from `weighted_step_test.derivation.step` (table only; no new Phi), also printed by `derivation.predict_case`. Starting windows are the predicted place ± 10⁻⁴. I bisect to width ≤ 10⁻⁶ on the geometric-mean level when the window ratio is above 2.0. I will not search outside a case's window before scoring.

- A15: weights (3,1,1,1,1), quota 4, η = 0.15, window (0.4813192, 0.4815192], predicted ε* = 0.4814192399049881. The zeros-class place equals the ones-class place at this rule (a table identity). Least-pivotal parties are the four weight-1 parties.
- A30: same rule, η = 0.30, window (0.4834849, 0.4836849], predicted ε* = 0.4835849056603773. Zeros-class again equals ones-class.
- B15: weights (2,2,1,1,1), quota 4, η = 0.15, window (0.4877846, 0.4879846], predicted ε* = 0.4878846153846154. Zeros-class equals ones-class. Least-pivotal parties are the three weight-1 parties.
- C15: weights (2,1,1,1,1), quota 3, η = 0.15, window (0.4905364, 0.4907364], predicted ε* = 0.4906363536276561. The zeros-class place is 0.4716216216, well outside this window, so a hit here cannot be a zeros-class coincidence. Least-pivotal parties are the four weight-1 parties.

Control (stop as written if it fails): MAJ4 η = 0.25, whole Φ at ε = 0.4165 is 0.019033 and at 0.4168 is 0.075863 (1e-6).

A timing check of one already-measured equal-weight MAJ5 all-on sia (η = 0.25, ε = 0.46875, from #1173) took 15 seconds; I used that only to size the run, not as a new result.

## Hypotheses (confidence)

A predicted place "lies in the bracket" when the tight bracket (lo, hi] of width ≤ 10⁻⁶ satisfies lo − 10⁻⁷ ≤ ε* ≤ hi + 10⁻⁷.

- H1 (75%): A15 has an up-step in its window with jump factor 5 within 2%, and the predicted place 0.4814192399049881 lies in the bracket.
- H2 (75%): A30 has an up-step in its window with jump factor 5 within 2%, and the predicted place 0.4835849056603773 lies in the bracket.
- H3 (75%): B15 has an up-step in its window with jump factor 5 within 2%, and the predicted place 0.4878846153846154 lies in the bracket.
- H4 (75%): C15 has an up-step in its window with jump factor 5 within 2%, and the predicted place 0.4906363536276561 lies in the bracket. The zeros-class place 0.4716216216 does not lie in the bracket.
- H5 (70%): for each of the four cases, the partition just below the bracket is a 2-part cut of one weight-1 party's outputs (A15/A30/C15: rows 2, 3, 4 or 5; B15: rows 3, 4 or 5) and just above it is the 6-part full partition.

## Scoring rule

SUPPORTED only if the named test holds. A missing up-step in the starting window counts as refuted for that hypothesis. Post-hoc findings, including any early-offset of the kind seen for some four-party non-all-on states, are labelled and not scored.

## Limits written first

Three new rules, all-on state only, two η on one rule and one η on the other two. I will not search outside each case's starting window before scoring. Six-node Φ is slower than the four-party work; this study is only the all-on state.
