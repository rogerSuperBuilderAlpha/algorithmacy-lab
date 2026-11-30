# f1_joint_cut: where the all-on state of (2,2,1,1) q=4 jumps from a joint cut of the two light voters to the full split

Written and committed before any new Phi was computed in the windows below. Status: pre-registered.

## Background

In `weighted_step_test` (F1), the ones-class table formula failed for weights (2,2,1,1), quota 4, at η = 0.15. There was no jump in the ones-class window. Throughout that already-measured window the cheapest cut of the all-on state 11111 was a 3-part joint cut of the two weight-1 parties (rows 3 and 4), leaving the two weight-2 voters with the source.

This study writes a closed formula, read from the transition table, for when that joint cut gives way to the 5-part full partition, and tests it at four η, including the already used 0.15 and three new ones (0.10, 0.20, 0.30).

## Derivation

The joint cut of P3 and P4 is a 3-part partition {S P1 P2, P3, P4} with 8 severed connections (normalization 1/8). The 5-part full partition has 16 (normalization 1/16). At a crossing of equal normalized scores, the raw jump factor is 16/8 = 2.

State 11111 specifies itself on both the cause and effect sides. Both cuts share the same selectivities; they differ only in informativeness. Effect is the tighter side at the already-measured window ends below, but the informativeness of each cut is the same on both sides, so the crossing does not depend on which side is tighter.

For the joint cut, S still hears only the two weight-2 parties, both currently on, so the uncut/cut forward-probability ratio is r = g(all-on) / g_marg, where g_marg is the mean of g over the 4 party states with those two on. r does not depend on ε. Informativeness is log2(r).

For the full partition, informativeness is 4 log2(2(1 − ε)), the usual all-on formula with four parties.

As a derivation check, not a scored test, I evaluated both partitions at the already-measured F1 ones-class window ends from `weighted_step_test` (η = 0.15):

- F1-lo (ε = 0.4542478260869566): joint cause Φ = 0.0210045315 = sel_c × log2(r) and joint effect Φ = 0.0165459266 = sel_e × log2(r), with r = 1.1532432432 matching the measured repertoire ratio exactly; full effect Φ = 0.0406432365 = sel_e × 4 log2(2(1 − ε)), with 16 ones. The joint cut's raw score 0.0165459266 matches the already-reported all-on Φ at this point. The full partition's normalized score (0.00254020) was larger than the joint cut's (0.00206824), so the joint cut stayed cheapest, as observed.
- F1-hi (ε = 0.45444782608695655): the same pattern, same r, joint effect Φ = 0.0165216858 matching the already-reported all-on Φ.

Equating normalized scores, log2(r)/8 = 4 log2(2(1 − ε))/16, so 2(1 − ε) = r^{1/2}, and ε* = 1 − (1/2) r^{1/2}. This is `derivation.predict_allon`. It sits later than the ones-class place at every η below.

## Cases

Setup: `dummy_party_noise.noisy_tpm`, PyPhi pin b78d0e342, per-state Φ from `new_big_phi.sia` for state 11111. I bisect on the MIP type (3-part vs 5-part) to width ≤ 10⁻⁶. I will not search outside a case's window before scoring. Predictions from `derivation.predict_case`:

- A10: η = 0.10, window (0.47035, 0.47235], predicted ε* = 0.4713472933857935. Ones-class is 0.4636363636, outside the window.
- A15: η = 0.15, window (0.46205, 0.46405], predicted ε* = 0.4630541826116803. Ones-class is 0.4543478261, outside the window.
- A20: η = 0.20, window (0.45740, 0.45940], predicted ε* = 0.4583974396909359. Ones-class is 0.4500000000, outside the window.
- A30: η = 0.30, window (0.45830, 0.46030], predicted ε* = 0.4593032817036240. Ones-class is 0.4538461538, outside the window.

Control (stop as written if it fails): MAJ4 η = 0.25, whole Φ at ε = 0.4165 is 0.019033 and at 0.4168 is 0.075863 (1e-6).

## Hypotheses (confidence)

A predicted place "lies in the bracket" when the tight bracket (lo, hi] of width ≤ 10⁻⁶ satisfies lo − 10⁻⁷ ≤ ε* ≤ hi + 10⁻⁷.

- H1 (75%): A10 has a MIP-type change in its window, the predicted place 0.4713472933857935 lies in the bracket, and the jump factor is 2 within 2%.
- H2 (80%): A15, predicted place 0.4630541826116803, same jump requirement. Confidence is a little higher because the derivation checks were at this η.
- H3 (75%): A20, predicted place 0.4583974396909359, same jump requirement.
- H4 (75%): A30, predicted place 0.4593032817036240, same jump requirement.
- H5 (70%): for each of the four cases, the partition just below the bracket is a 3-part joint cut of the two light voters (rows 3 and 4) and just above it is the 5-part full partition.

## Scoring rule

SUPPORTED only if the named test holds. A missing MIP-type change in the starting window counts as refuted for that hypothesis. The already-measured window-end evaluations are derivation checks, not scored. Post-hoc findings are labelled and not scored.

## Limits written first

One rule, one state, four η. I will not search outside each case's starting window before scoring. I skipped η = 0.40, where the predicted place and the ones-class place sit only about 0.0018 apart.
