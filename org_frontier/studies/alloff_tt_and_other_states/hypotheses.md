# alloff_tt_and_other_states: all-off of (3,2,1,1,1), and one light off of the two later-jumping rules

Written and committed before any Phi was computed for the all-off state of (3,2,1,1,1), or for a one-light-off state of (2,2,1,1) or of (2,2,2,1,1). Status: pre-registered.

## Background

The all-on state of (3,2,1,1,1), quota 5, jumped later than the ones-class place, from a joint cut of the three light voters (`three_two_joint_cut` #1267, jump 5/3). All-off of F1 and of (2,2,2,1,1), whose all-on jumps were also later, instead jumped at the usual zeros-class place (`all_off_f1_and_five` #1273). This study tests all-off of (3,2,1,1,1), and two other starting states: one light voter off of F1 (state 11110) and of (2,2,2,1,1) (state 111110).

## Derivation (from the table, no new Φ)

**All-off of (3,2,1,1,1).** As in #1273, a joint outgoing cut of k parties has uncut/cut ratio r = (1 − g(off)) / (1 − mean g over the configurations in which the uncut parties stay off), and crosses the full split at 2(1 − ε) = r^{1/k}, with raw-score jump n/k. The three-light and two-light joint-cut places both sit earlier than the zeros-class place (by about 0.006 and 0.004 at η = 0.15, and by about 0.004 and 0.002 at η = 0.30). The one-light place equals the zeros-class place, with jump 5. So the observed jump should be the usual zeros-class place, not a later joint-cut place.

**One light off.** The all-on ones-class formula is 2(1 − ε) = g(all) / g′, with g′ the mean of g(all) and g(all minus a light voter). The same ratio written at the one-light-off party pattern is r = g(pattern) / mean(g(pattern), g(pattern with the remaining on-light flipped off)), and 2(1 − ε) = r, with jump n (4 for F1, 5 for (2,2,2,1,1)). For F1 at η = 0.20 that place is 0.4857142857, earlier than the zeros-class place 0.4896551724 and later than ones-class 0.4500000000. For (2,2,2,1,1) at η = 0.20 it is 0.4968197880, later than both the ones-class and zeros-class places. The 11110 party-pattern jump of a different rule, (3,1,1,1), did not appear (#1261); that prior failure is why confidence is lower here.

Those score comparisons are not scored. The solver is `derivation.predict_case`.

## Cases (new states; these are the scored tests)

Setup: `dummy_party_noise.noisy_tpm`, PyPhi pin b78d0e342, per-state Φ from `new_big_phi.sia`. Starting windows contain the predicted place and not the excluded comparison places below. Bisect to 10^{-6} on the MIP type. Predicted ε* from `derivation.predict_case`.

- T15: (3,2,1,1,1), quota 5, state 000000, η = 0.15, window (0.49253, 0.49453], predicted ε* = 0.4935296730139344 (zeros-class). Ones-class is 0.4751287332646756; the three-light joint-cut place is 0.4870624973106150, both outside the window.
- T30: (3,2,1,1,1), quota 5, state 000000, η = 0.30, window (0.48621, 0.48821], predicted ε* = 0.4872127037191810. Ones-class is 0.4722419928825623; the three-light joint-cut place is 0.4833893957766852, both outside the window.
- FL20: (2,2,1,1), quota 4, state 11110, η = 0.20, window (0.48471, 0.48671], predicted ε* = 0.4857142857142857. Ones-class is 0.4500000000000000; zeros-class is 0.4896551724137931, both outside the window.
- GL20: (2,2,2,1,1), quota 4, state 111110, η = 0.20, window (0.49582, 0.49782], predicted ε* = 0.4968197879858657. Ones-class is 0.4876712328767124; zeros-class is 0.4865671641791045, both outside the window.

Control (stop as written if it fails): MAJ4 η = 0.25, whole Φ at ε = 0.4165 is 0.019033 and at ε = 0.4168 is 0.075863 (1e-6).

## Hypotheses (confidence)

A predicted place "lies in the bracket" when the tight bracket (lo, hi] of width ≤ 10^{-6} satisfies lo − 10^{-7} ≤ ε* ≤ hi + 10^{-7}.

- H1 (65%): T15 has an up-step in its window with jump factor 5 within 2%, the predicted place 0.4935296730139344 lies in the bracket, and neither the ones-class place nor the three-light joint-cut place does.
- H2 (65%): T30 has an up-step in its window with jump factor 5 within 2%, the predicted place 0.4872127037191810 lies in the bracket, and neither the ones-class place nor the three-light joint-cut place does.
- H3 (45%): FL20 has an up-step in its window with jump factor 4 within 2%, the predicted place 0.4857142857142857 lies in the bracket, and neither the ones-class place nor the zeros-class place does.
- H4 (45%): GL20 has an up-step in its window with jump factor 5 within 2%, the predicted place 0.4968197879858657 lies in the bracket, and neither the ones-class place nor the zeros-class place does.
- H5 (60%): for T15 and T30, the partition just below the bracket is a 2-part cut of one light voter (row 3, 4 or 5) and just above is the 6-part full partition; for FL20, just below is a 2-part cut of the remaining on-light (row 3) and just above is the 5-part full partition; for GL20, just below is a 2-part cut of the remaining on-light (row 4) and just above is the 6-part full partition.

## Scoring rule

SUPPORTED only if the named test holds. A missing up-step in the starting window counts as refuted for that hypothesis. Post-hoc findings are labelled and not scored.

## Limits written first

Three rules, four cases. I will not search outside each case's starting window before scoring. Heavy-off patterns and the other one-light-off sisters are left to the backlog. The one-light-off formula is a table-ratio generalization; a similar prediction failed for 11110 of (3,1,1,1).
