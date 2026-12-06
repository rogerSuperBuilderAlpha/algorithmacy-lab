# five_party_joint_cut: where the all-on state of a heavier-voter five-party rule jumps from a joint cut of three light voters to the full split

Written and committed before any new Phi was computed in the windows below. Status: pre-registered.

## Background

In `five_party_weighted` (#1214), the ones-class table formula failed for weights (3,1,1,1,1), quota 4, in the all-on state 111111. At both η = 0.15 and η = 0.30, there was no jump in the ones-class window. Throughout those already-measured windows the cheapest cut was a 4-part joint cut of three of the four light voters (rows 3, 4 and 5), leaving the weight-3 voter and one light voter with the source.

This study writes a closed formula, read from the transition table, for when that joint cut gives way to the 6-part full partition, and tests it at four η, including the two already used and two new ones (0.10 and 0.20).

## Derivation

The joint cut of P3, P4 and P5 is a 4-part partition {S P1 P2, P3, P4, P5} with 15 severed connections (normalization 1/15). The 6-part full partition has 25 (normalization 1/25). At a crossing of equal normalized scores, the raw jump factor is 25/15 = 5/3.

State 111111 specifies itself on both the cause and effect sides. Effect selectivity is g(all-on) (1 − ε)⁵. Cause selectivity is slightly smaller, so cause is the tighter side. Both cuts share the same selectivities; they differ only in informativeness.

For the joint cut, S still hears only the weight-3 party and P2, both currently on, so the uncut/cut forward-probability ratio is r = g(all-on) / g_marg, where g_marg is the mean of g over the 8 party states with those two on. r does not depend on ε. Informativeness is log2(r).

For the full partition, informativeness is 5 log2(2(1 − ε)), the usual all-on formula with five parties.

As a derivation check, not a scored test, I evaluated both partitions at two already-measured ones-class window ends from #1214:

- A15-lo (η = 0.15, ε = 0.4813192): joint cause Φ = 0.0043442995 = sel_c × log2(r) with r = 1.0916125; full cause Φ = 0.0090895911 = sel_c × 5 log2(2(1 − ε)), with 25 ones. The full partition's normalized score was larger, so the joint cut stayed cheapest, as observed.
- A30-lo (η = 0.30, ε = 0.4834849): the same pattern, with r = 1.0948.

Equating normalized scores, log2(r)/15 = 5 log2(2(1 − ε))/25, so 2(1 − ε) = r^{1/3}, and ε* = 1 − (1/2) r^{1/3}. This is `derivation.predict_allon`. It sits later than the ones-class place at every η below.

## Cases

Setup: `dummy_party_noise.noisy_tpm`, PyPhi pin b78d0e342, per-state Φ from `new_big_phi.sia` for state 111111. I bisect on the MIP type (4-part vs 6-part) to width ≤ 10⁻⁶. I will not search outside a case's window before scoring. Predictions from `derivation.predict_case`:

- A10: η = 0.10, window (0.48715, 0.48915], predicted ε* = 0.4881497426836302. Ones-class is 0.4842307692, outside the window.
- A15: η = 0.15, window (0.48417, 0.48617], predicted ε* = 0.4851751467491626. Ones-class is 0.4814192399, outside the window.
- A20: η = 0.20, window (0.48273, 0.48473], predicted ε* = 0.4837348477303870. Ones-class is 0.4807547170, outside the window.
- A30: η = 0.30, window (0.48417, 0.48517], predicted ε* = 0.4846745388362732. Ones-class is 0.4835849057, outside the window.

Control (stop as written if it fails): MAJ4 η = 0.25, whole Φ at ε = 0.4165 is 0.019033 and at 0.4168 is 0.075863 (1e-6).

## Hypotheses (confidence)

A predicted place "lies in the bracket" when the tight bracket (lo, hi] of width ≤ 10⁻⁶ satisfies lo − 10⁻⁷ ≤ ε* ≤ hi + 10⁻⁷.

- H1 (75%): A10 has a MIP-type change in its window, the predicted place 0.4881497426836302 lies in the bracket, and the jump factor is 5/3 within 2%.
- H2 (75%): A15, predicted place 0.4851751467491626, same jump requirement.
- H3 (75%): A20, predicted place 0.4837348477303870, same jump requirement.
- H4 (75%): A30, predicted place 0.4846745388362732, same jump requirement.
- H5 (70%): for each of the four cases, the partition just below the bracket is a 4-part joint cut of three of the four light voters (three of rows 2, 3, 4, 5; not the weight-3 party, row 1) and just above it is the 6-part full partition.

## Scoring rule

SUPPORTED only if the named test holds. A missing MIP-type change in the starting window counts as refuted for that hypothesis. The already-measured window-end evaluations are derivation checks, not scored. Post-hoc findings are labelled and not scored.

## Limits written first

One rule, one state, four η. I will not search outside each case's starting window before scoring. Six-node Φ is slower than the four-party work; this study is only the all-on state of this one heavier-voter rule.
