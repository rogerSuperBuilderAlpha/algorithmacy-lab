# five_party_two_light_joint: where the all-on state of (2,2,2,1,1) q=4 jumps from a joint cut of the two light voters to the full split

Written and committed before any Phi was computed for this rule. Status: pre-registered.

## Background

`five_party_joint_cut` (#1234) confirmed a table formula for when a joint cut of several light voters gives way to the full split, on the five-party rule (3,1,1,1,1), quota 4, in the all-on state. `f1_joint_cut` writes the same kind of formula for the four-party rule (2,2,1,1). This study tests whether that formula extends to another five-party weighted rule: (2,2,2,1,1), quota 4, whose two weight-1 parties are the equally least-pivotal voters in the all-on state. Nothing here has been computed with PyPhi for this rule.

## Derivation

The joint cut of P4 and P5 is a 3-part partition {S P1 P2 P3, P4, P5} with 10 severed connections (normalization 1/10). The 6-part full partition has 25 (normalization 1/25). At a crossing of equal normalized scores, the raw jump factor is 25/10 = 5/2.

For the joint cut, S still hears only the three weight-2 parties, all currently on, so the uncut/cut forward-probability ratio is r = g(all-on) / g_marg, where g_marg is the mean of g over the 4 party states with those three on. r does not depend on ε. Informativeness is log2(r).

For the full partition, informativeness is 5 log2(2(1 − ε)), the usual all-on formula with five parties.

Both cuts are assumed to share the same selectivities, as they did in #1234 and in the F1 derivation checks. Equating normalized scores, log2(r)/10 = 5 log2(2(1 − ε))/25, so 2(1 − ε) = r^{1/2}, and ε* = 1 − (1/2) r^{1/2}. This is `derivation.predict_allon`. It sits later than the ones-class place at every η below, which is the same pattern as in the two rules where a joint cut was already seen to hide the ones-class jump.

## Cases

Setup: `dummy_party_noise.noisy_tpm`, PyPhi pin b78d0e342, per-state Φ from `new_big_phi.sia` for state 111111. I bisect on the MIP type (3-part vs 6-part) to width ≤ 10⁻⁶. I will not search outside a case's window before scoring. Predictions from `derivation.predict_case`:

- B10: η = 0.10, window (0.49561, 0.49671], predicted ε* = 0.4961527325016863. Ones-class is 0.4950617284, outside the window.
- B15: η = 0.15, window (0.49214, 0.49374], predicted ε* = 0.4929425650482651. Ones-class is 0.4911433927, outside the window.
- B20: η = 0.20, window (0.48893, 0.49093], predicted ε* = 0.4899275413791897. Ones-class is 0.4876712329, outside the window.
- B30: η = 0.30, window (0.48554, 0.48754], predicted ε* = 0.4865390908129831. Ones-class is 0.4844380403, outside the window.

Control (stop as written if it fails): MAJ4 η = 0.25, whole Φ at ε = 0.4165 is 0.019033 and at 0.4168 is 0.075863 (1e-6).

## Hypotheses (confidence)

A predicted place "lies in the bracket" when the tight bracket (lo, hi] of width ≤ 10⁻⁶ satisfies lo − 10⁻⁷ ≤ ε* ≤ hi + 10⁻⁷.

Confidence is lower than in `f1_joint_cut` and #1234 because this rule has not been measured at all, so I have not seen its cheapest cut.

- H1 (55%): B10 has a MIP-type change in its window, the predicted place 0.4961527325016863 lies in the bracket, and the jump factor is 5/2 within 2%.
- H2 (55%): B15, predicted place 0.4929425650482651, same jump requirement.
- H3 (55%): B20, predicted place 0.4899275413791897, same jump requirement.
- H4 (55%): B30, predicted place 0.4865390908129831, same jump requirement.
- H5 (50%): for each of the four cases, the partition just below the bracket is a 3-part joint cut of the two light voters (rows 4 and 5) and just above it is the 6-part full partition.

## Scoring rule

SUPPORTED only if the named test holds. A missing MIP-type change in the starting window counts as refuted for that hypothesis. Post-hoc findings are labelled and not scored.

## Limits written first

One rule, one state, four η. I will not search outside each case's starting window before scoring. I skipped η = 0.40, where the predicted place and the ones-class place sit only about 0.0009 apart. Six-node Φ is slower than the four-party work.
